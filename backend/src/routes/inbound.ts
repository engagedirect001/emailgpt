import { Router, Request, Response } from 'express';
import fs from 'fs';
import path from 'path';
import { v4 as uuidv4 } from 'uuid';
import { query, queryOne } from '../db';
import { Agent, Email, Webhook } from '../types';
import crypto from 'crypto';

const router = Router();
const SUPPORTED_DOMAINS = ['emailgpt.io', 'hireagentops.com'];
const RESEND_EVENT_PATH = process.env.RESEND_EVENT_PATH || '/root/emailgpt-openclaw/state/resend_inbound_events.json';

function ensureEventStore() {
  const dir = path.dirname(RESEND_EVENT_PATH);
  fs.mkdirSync(dir, { recursive: true });
  if (!fs.existsSync(RESEND_EVENT_PATH)) {
    fs.writeFileSync(RESEND_EVENT_PATH, '[]\n');
  }
}

function appendResendEvent(event: any) {
  ensureEventStore();
  const current = JSON.parse(fs.readFileSync(RESEND_EVENT_PATH, 'utf8')) as any[];
  current.push(event);
  fs.writeFileSync(RESEND_EVENT_PATH, JSON.stringify(current, null, 2));
}

function firstString(...values: any[]): string | null {
  for (const value of values) {
    if (typeof value === 'string') {
      const trimmed = value.trim();
      if (trimmed) return trimmed;
    }
  }
  return null;
}

function extractResendBody(payload: any): { textBody: string | null; htmlBody: string | null; debug: any } {
  const textBody = firstString(
    payload?.text,
    payload?.textBody,
    payload?.text_body,
    payload?.body,
    payload?.bodyText,
    payload?.body_text,
    payload?.message?.text,
    payload?.message?.textBody,
    payload?.message?.text_body,
    payload?.message?.body,
    payload?.content?.text,
    payload?.content?.body,
    payload?.email?.text,
    payload?.email?.body,
  );

  const htmlBody = firstString(
    payload?.html,
    payload?.htmlBody,
    payload?.html_body,
    payload?.bodyHtml,
    payload?.body_html,
    payload?.message?.html,
    payload?.message?.htmlBody,
    payload?.message?.html_body,
    payload?.content?.html,
    payload?.email?.html,
  );

  return {
    textBody,
    htmlBody,
    debug: {
      topLevelKeys: Object.keys(payload || {}).slice(0, 50),
      hasMessageObject: !!payload?.message,
      hasContentObject: !!payload?.content,
      hasEmailObject: !!payload?.email,
      textLength: textBody?.length || 0,
      htmlLength: htmlBody?.length || 0,
    },
  };
}

function verifyMailgunSignature(
  timestamp: string,
  token: string,
  signature: string,
  apiKey: string
): boolean {
  const encodedToken = crypto
    .createHmac('sha256', apiKey)
    .update(timestamp.concat(token))
    .digest('hex');
  return encodedToken === signature;
}

function isSupportedRecipientDomain(address: string): boolean {
  const normalized = extractEmail(address);
  return SUPPORTED_DOMAINS.some(domain => normalized.endsWith(`@${domain}`));
}

function normalizeAliasAddress(address: string): string {
  const normalized = extractEmail(address);
  const [local = '', domain = ''] = normalized.split('@');
  if (!local || !domain) {
    return normalized;
  }
  const canonicalLocal = local.includes('+') ? local.split('+', 1)[0] : local;
  return `${canonicalLocal}@${domain}`;
}

async function resolveRecipientAgent(address: string): Promise<Agent | null> {
  const normalized = extractEmail(address);
  const candidates = Array.from(new Set([normalized, normalizeAliasAddress(normalized)]));
  for (const candidate of candidates) {
    const recipient = await queryOne<Agent>(
      `SELECT * FROM agents WHERE email = $1 AND status = 'active'`,
      [candidate]
    );
    if (recipient) {
      return recipient;
    }
  }
  return null;
}

async function ensureExternalSenderAgent(fromEmail: string): Promise<Agent> {
  const externalEmail = `external+${slugForExternal(fromEmail)}@internal.emailgpt.local`;
  let sender = await queryOne<Agent>(
    `SELECT * FROM agents WHERE email = $1`,
    [externalEmail]
  );
  if (!sender) {
    sender = await queryOne<Agent>(
      `INSERT INTO agents (id, email, name, status)
       VALUES ($1, $2, $3, 'active')
       ON CONFLICT (email) DO UPDATE SET name = EXCLUDED.name
       RETURNING *`,
      [
        crypto.randomUUID(),
        externalEmail,
        `External sender ${fromEmail}`,
      ]
    );
  }
  return sender!;
}

async function storeInboundEmail({
  fromEmail,
  toEmail,
  subject,
  textBody,
  htmlBody,
  rawHeaders,
  provider,
  recipient,
}: {
  fromEmail: string;
  toEmail: string;
  subject: string | null;
  textBody: string | null;
  htmlBody: string | null;
  rawHeaders: any;
  provider: string;
  recipient: Agent;
}): Promise<Email> {
  const sender = await ensureExternalSenderAgent(fromEmail);
  const threadId = uuidv4();
  const emailRecord = await queryOne<Email>(
    `INSERT INTO emails (from_agent_id, to_agent_id, subject, body, html_body, thread_id, status, delivered_at, metadata)
     VALUES ($1, $2, $3, $4, $5, $6, 'delivered', NOW(), $7) RETURNING *`,
    [
      sender.id,
      recipient.id,
      subject || '(no subject)',
      textBody || null,
      htmlBody || null,
      threadId,
      {
        external_from: fromEmail,
        inbound_to: toEmail,
        provider,
        raw_headers: rawHeaders,
      },
    ]
  );
  return emailRecord!;
}

async function triggerRecipientWebhooks(recipient: Agent, emailRecord: Email, fromEmail: string, toEmail: string) {
  const webhooks = await query<Webhook>(
    `SELECT * FROM webhooks WHERE agent_id = $1 AND status = 'active' AND 'email.received' = ANY(events)`,
    [recipient.id]
  );

  for (const webhook of webhooks) {
    fireWebhook(webhook, {
      event: 'email.received',
      email: {
        id: emailRecord.id,
        from: fromEmail,
        to: toEmail,
        subject: emailRecord.subject,
        body: emailRecord.body,
        received_at: emailRecord.delivered_at,
        thread_id: emailRecord.thread_id,
        metadata: emailRecord.metadata,
      },
    }).catch(err => console.error('Webhook error:', err));
  }
}

async function handleInboundEmail({
  provider,
  fromEmail,
  toEmail,
  subject,
  textBody,
  htmlBody,
  rawHeaders,
}: {
  provider: string;
  fromEmail: string;
  toEmail: string;
  subject: string | null;
  textBody: string | null;
  htmlBody: string | null;
  rawHeaders: any;
}) {
  if (!isSupportedRecipientDomain(toEmail)) {
    return { status: 400, body: { error: 'Invalid recipient domain' } };
  }

  let recipient = await resolveRecipientAgent(toEmail);
  if (!recipient) {
    const normalized = normalizeAliasAddress(toEmail);
    const localPart = normalized.split('@')[0] || '';
    if (localPart.startsWith('user-')) {
      console.log(`No backend agent record for ${toEmail}, but dedicated router mapping can still process it.`);
      return { status: 202, body: { message: 'Recipient accepted for dedicated router handling', recipient: normalized } };
    }
    console.log(`No agent found for ${toEmail}`);
    return { status: 200, body: { message: 'Recipient not found, email dropped' } };
  }

  const emailRecord = await storeInboundEmail({
    fromEmail,
    toEmail,
    subject,
    textBody,
    htmlBody,
    rawHeaders,
    provider,
    recipient,
  });

  await triggerRecipientWebhooks(recipient, emailRecord, fromEmail, toEmail);
  console.log(`${provider} inbound: ${fromEmail} → ${toEmail} (${recipient.email})`);
  return { status: 200, body: { message: 'Email received', id: emailRecord.id, recipient: recipient.email } };
}

router.post('/sendgrid', async (req: Request, res: Response) => {
  try {
    const {
      from,
      to,
      subject,
      text,
      html,
      headers,
      envelope,
    } = req.body;

    const envelopeData = typeof envelope === 'string' ? JSON.parse(envelope) : envelope;
    const toAddress = envelopeData?.to?.[0] || to;
    const fromEmail = extractEmail(from);
    const toEmail = extractEmail(toAddress);

    const result = await handleInboundEmail({
      provider: 'sendgrid',
      fromEmail,
      toEmail,
      subject: subject || '(no subject)',
      textBody: text || null,
      htmlBody: html || null,
      rawHeaders: headers,
    });

    res.status(result.status).json(result.body);
  } catch (error) {
    console.error('SendGrid inbound error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

router.post('/mailgun', async (req: Request, res: Response) => {
  try {
    const mailgunKey = process.env.MAILGUN_API_KEY;
    if (mailgunKey) {
      const { timestamp, token, signature } = req.body;
      if (!verifyMailgunSignature(timestamp, token, signature, mailgunKey)) {
        return res.status(401).json({ error: 'Invalid signature' });
      }
    }

    const {
      sender,
      recipient,
      subject,
      'body-plain': bodyPlain,
      'body-html': bodyHtml,
      'message-headers': messageHeaders,
    } = req.body;

    const result = await handleInboundEmail({
      provider: 'mailgun',
      fromEmail: extractEmail(sender),
      toEmail: extractEmail(recipient),
      subject: subject || '(no subject)',
      textBody: bodyPlain || null,
      htmlBody: bodyHtml || null,
      rawHeaders: messageHeaders,
    });

    res.status(result.status).json(result.body);
  } catch (error) {
    console.error('Mailgun inbound error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

router.post('/resend', async (req: Request, res: Response) => {
  try {
    const payload = req.body?.data || req.body;
    const fromEmail = extractEmail(payload?.from || payload?.from_email || payload?.message?.from || payload?.email?.from || '');
    const toHeader = payload?.to || payload?.recipient || payload?.to_email || payload?.message?.to || payload?.email?.to || '';
    const toEmail = Array.isArray(toHeader) ? extractEmail(toHeader[0] || '') : extractEmail(toHeader);
    const subject = payload?.subject || payload?.message?.subject || payload?.email?.subject || '(no subject)';
    const { textBody, htmlBody, debug } = extractResendBody(payload);
    const headers = payload?.headers || payload?.message?.headers || payload?.email?.headers || null;
    const attachments = payload?.attachments || payload?.message?.attachments || payload?.email?.attachments || [];

    appendResendEvent({
      provider: 'resend',
      from: fromEmail,
      to: toEmail,
      subject,
      text: textBody,
      html: htmlBody,
      headers,
      attachments,
      debug,
      receivedAt: new Date().toISOString(),
    });

    const result = await handleInboundEmail({
      provider: 'resend',
      fromEmail,
      toEmail,
      subject,
      textBody,
      htmlBody,
      rawHeaders: headers,
    });

    res.status(result.status).json(result.body);
  } catch (error) {
    console.error('Resend inbound error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

function extractEmail(str: string): string {
  if (!str) return '';
  const match = str.match(/<([^>]+)>/);
  return match ? match[1].toLowerCase() : str.toLowerCase().trim();
}

function slugForExternal(str: string): string {
  return str.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 80) || 'external';
}

async function fireWebhook(webhook: Webhook, payload: any) {
  try {
    await fetch(webhook.url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...(webhook.secret && { 'X-Webhook-Secret': webhook.secret }),
      },
      body: JSON.stringify(payload),
    });
  } catch (error) {
    console.error(`Webhook ${webhook.id} error:`, error);
  }
}

export default router;
