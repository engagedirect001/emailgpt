import { Router, Request, Response } from 'express';
import fs from 'fs';
import path from 'path';
import { spawn } from 'child_process';
import { v4 as uuidv4 } from 'uuid';
import { pool, query, queryOne } from '../db';
import { Agent, Email, Webhook } from '../types';
import crypto from 'crypto';
import multer from 'multer';

const router = Router();
const SUPPORTED_DOMAINS = ['emailgpt.io', 'hireagentops.com'];
const RESEND_EVENT_PATH = process.env.RESEND_EVENT_PATH || '/root/emailgpt-openclaw/state/resend_inbound_events.json';
const resendUpload = multer({ storage: multer.memoryStorage(), limits: { fileSize: 25 * 1024 * 1024, files: 20 } });

function ensureEventStore() {
  const dir = path.dirname(RESEND_EVENT_PATH);
  fs.mkdirSync(dir, { recursive: true });
  if (!fs.existsSync(RESEND_EVENT_PATH)) {
    fs.writeFileSync(RESEND_EVENT_PATH, '[]\n');
  }
}

function withFileLock<T>(lockPath: string, fn: () => T): T {
  fs.mkdirSync(path.dirname(lockPath), { recursive: true });
  const start = Date.now();
  while (true) {
    try {
      const fd = fs.openSync(lockPath, 'wx');
      try {
        return fn();
      } finally {
        fs.closeSync(fd);
        fs.unlinkSync(lockPath);
      }
    } catch (error: any) {
      if (error?.code !== 'EEXIST') throw error;
      if (Date.now() - start > 5000) {
        throw new Error(`Timed out waiting for lock ${lockPath}`);
      }
      Atomics.wait(new Int32Array(new SharedArrayBuffer(4)), 0, 0, 50);
    }
  }
}

function appendResendEvent(event: any): { appended: boolean; queueLength: number } {
  ensureEventStore();
  const lockPath = `${RESEND_EVENT_PATH}.lock`;
  return withFileLock(lockPath, () => {
    const current = JSON.parse(fs.readFileSync(RESEND_EVENT_PATH, 'utf8')) as any[];
    const triggerKey = event?.emailId || event?.email_id || null;
    if (triggerKey) {
      const alreadyQueued = current.some((item) => (item?.emailId || item?.email_id || null) === triggerKey);
      if (alreadyQueued) {
        appendDebugLog({
          message: 'backend:resend_route:skip_append_duplicate_email_id',
          subject: event?.subject || null,
          emailId: triggerKey,
        });
        return { appended: false, queueLength: current.length };
      }
    }
    current.push(event);
    fs.writeFileSync(RESEND_EVENT_PATH, JSON.stringify(current, null, 2));
    return { appended: true, queueLength: current.length };
  });
}

function shouldAppendLegacyResendQueue() {
  const value = (process.env.RESEND_APPEND_JSON_FALLBACK || 'false').toLowerCase();
  return value === '1' || value === 'true' || value === 'yes';
}

function appendDebugLog(record: any) {
  const logPath = '/root/emailgpt-openclaw/dedicated_agent_mail_debug.log';
  fs.appendFileSync(logPath, JSON.stringify({ ts: new Date().toISOString(), ...record }) + '\n');
}

async function enqueueInboundJob(job: {
  provider: string;
  providerEmailId: string | null;
  senderEmail: string;
  recipientEmail: string;
  subject: string;
  payload: any;
}) {
  const result = await pool.query(
    `INSERT INTO inbound_jobs (
       provider,
       provider_email_id,
       sender_email,
       recipient_email,
       subject,
       status,
       payload
     )
     VALUES ($1, $2, $3, $4, $5, 'queued', $6)
     ON CONFLICT (provider, provider_email_id)
     WHERE provider_email_id IS NOT NULL
     DO UPDATE SET
       sender_email = EXCLUDED.sender_email,
       recipient_email = EXCLUDED.recipient_email,
       subject = EXCLUDED.subject,
       payload = EXCLUDED.payload,
       updated_at = NOW()
     RETURNING id, status, provider_email_id`,
    [
      job.provider,
      job.providerEmailId,
      job.senderEmail,
      job.recipientEmail,
      job.subject,
      job.payload,
    ]
  );
  return result.rows[0];
}

function triggerImmediateResendProcessing(eventMeta?: { subject?: string; fromEmail?: string; toEmail?: string }) {
  const mode = (process.env.RESEND_IMMEDIATE_TRIGGER_MODE || 'host-script').toLowerCase();

  if (mode === 'disabled' || mode === 'off' || mode === 'false' || mode === '0') {
    appendDebugLog({
      message: 'backend:trigger_immediate_resend_processing:skipped_disabled',
      subject: eventMeta?.subject || null,
      from: eventMeta?.fromEmail || null,
      to: eventMeta?.toEmail || null,
      mode,
    });
    return;
  }

  appendDebugLog({
    message: 'backend:trigger_immediate_resend_processing:before_spawn',
    subject: eventMeta?.subject || null,
    from: eventMeta?.fromEmail || null,
    to: eventMeta?.toEmail || null,
    mode,
  });

  try {
    if (mode === 'host-script') {
      const requestPath = '/root/emailgpt-openclaw/state/resend_host_trigger.requested';
      fs.mkdirSync(path.dirname(requestPath), { recursive: true });
      fs.writeFileSync(requestPath, `${new Date().toISOString()}\n`);
      appendDebugLog({
        message: 'backend:trigger_immediate_resend_processing:request_written',
        subject: eventMeta?.subject || null,
        from: eventMeta?.fromEmail || null,
        to: eventMeta?.toEmail || null,
        mode,
        requestPath,
      });
      return;
    }

    const logPath = '/root/emailgpt-openclaw/state/resend_trigger_runner.log';
    const shellCmd = `python3 /root/emailgpt-openclaw/dedicated_agent_mail_router.py resend-only >> ${logPath} 2>&1`;
    const child = spawn('sh', ['-lc', shellCmd], {
      cwd: '/root/emailgpt-openclaw',
      detached: true,
      stdio: 'ignore',
    });

    child.on('error', (error) => {
      appendDebugLog({
        message: 'backend:trigger_immediate_resend_processing:spawn_error',
        subject: eventMeta?.subject || null,
        from: eventMeta?.fromEmail || null,
        to: eventMeta?.toEmail || null,
        error: String(error),
        mode,
      });
    });

    appendDebugLog({
      message: 'backend:trigger_immediate_resend_processing:after_spawn',
      pid: child.pid,
      subject: eventMeta?.subject || null,
      from: eventMeta?.fromEmail || null,
      to: eventMeta?.toEmail || null,
      logPath,
      mode,
    });

    child.unref();
  } catch (error) {
    appendDebugLog({
      message: 'backend:trigger_immediate_resend_processing:spawn_throw',
      subject: eventMeta?.subject || null,
      from: eventMeta?.fromEmail || null,
      to: eventMeta?.toEmail || null,
      error: String(error),
      mode,
    });
  }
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

function stripHtml(html: string): string {
  return html
    .replace(/<style[\s\S]*?<\/style>/gi, ' ')
    .replace(/<script[\s\S]*?<\/script>/gi, ' ')
    .replace(/<br\s*\/?>/gi, '\n')
    .replace(/<\/p>/gi, '\n\n')
    .replace(/<\/div>/gi, '\n')
    .replace(/<[^>]+>/g, ' ')
    .replace(/&nbsp;/gi, ' ')
    .replace(/&amp;/gi, '&')
    .replace(/\r/g, '')
    .replace(/\n[ \t]+/g, '\n')
    .replace(/[ \t]+\n/g, '\n')
    .replace(/[ \t]{2,}/g, ' ')
    .replace(/\n{3,}/g, '\n\n')
    .trim();
}

function looksLikeGmailChromeText(text: string | null): boolean {
  if (!text) return true;
  const normalized = text.replace(/\s+/g, ' ').trim();
  if (!normalized) return true;

  const weakSignals = [
    /\[image:\s*attachments?\]/i,
    /\bto\s+emailgpt\b/i,
    /\bsend\b/i,
    /\b\d{1,2}:\d{2}\s*(am|pm)\b/i,
    /\b\(\d+\s+(minute|minutes|hour|hours|day|days)\s+ago\)\b/i,
    /gmail-/i,
  ];

  const hitCount = weakSignals.filter((re) => re.test(normalized)).length;
  const hasVeryLittleStructure = normalized.split(/\n|\.|\?|!/).filter(Boolean).length <= 2;

  return hitCount >= 2 || (hitCount >= 1 && hasVeryLittleStructure);
}

function coerceBodyValue(value: any): any {
  if (Array.isArray(value)) {
    return value.length === 1 ? coerceBodyValue(value[0]) : value.map(coerceBodyValue);
  }
  if (typeof value !== 'string') return value;
  const trimmed = value.trim();
  if (!trimmed) return value;
  if ((trimmed.startsWith('{') && trimmed.endsWith('}')) || (trimmed.startsWith('[') && trimmed.endsWith(']'))) {
    try {
      return JSON.parse(trimmed);
    } catch {
      return value;
    }
  }
  return value;
}

function normalizeInboundBody(body: any): any {
  if (!body || typeof body !== 'object') return body || {};
  const normalized: any = {};
  for (const [key, value] of Object.entries(body)) {
    normalized[key] = coerceBodyValue(value);
  }
  return normalized;
}

function flattenAddressCandidates(value: any): string[] {
  if (!value) return [];
  if (Array.isArray(value)) {
    return value.flatMap((item) => flattenAddressCandidates(item));
  }
  if (typeof value === 'string') {
    return value
      .split(',')
      .map((part) => part.trim())
      .filter(Boolean);
  }
  if (typeof value === 'object') {
    return [
      ...flattenAddressCandidates(value.email),
      ...flattenAddressCandidates(value.address),
      ...flattenAddressCandidates(value.value),
      ...flattenAddressCandidates(value.raw),
      ...flattenAddressCandidates(value.text),
      ...flattenAddressCandidates(value.name ? `${value.name} <${value.email || value.address || ''}>` : ''),
    ];
  }
  return [];
}

function normalizeUploadedAttachments(files: Express.Multer.File[] = []) {
  return files.map((file) => ({
    filename: file.originalname,
    content_type: file.mimetype,
    size: file.size,
    content: file.buffer.toString('base64'),
    content_transfer_encoding: 'base64',
  }));
}

function extractResendBody(payload: any): { textBody: string | null; htmlBody: string | null; debug: any } {
  const rawTextBody = firstString(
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

  const htmlTextFallback = htmlBody ? stripHtml(htmlBody) : null;
  const textBody = rawTextBody || htmlTextFallback;

  return {
    textBody,
    htmlBody,
    debug: {
      topLevelKeys: Object.keys(payload || {}).slice(0, 50),
      payloadSample: JSON.stringify(payload || {}).slice(0, 4000),
      hasMessageObject: !!payload?.message,
      hasContentObject: !!payload?.content,
      hasEmailObject: !!payload?.email,
      rawTextLength: rawTextBody?.length || 0,
      textLength: textBody?.length || 0,
      htmlLength: htmlBody?.length || 0,
      usedHtmlFallback: !rawTextBody && !!htmlTextFallback,
      rawTextLooksLikeChrome: looksLikeGmailChromeText(rawTextBody),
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

router.post('/resend', resendUpload.any(), async (req: Request, res: Response) => {
  try {
    const multipartFiles = ((req.files as Express.Multer.File[] | undefined) || []);
    const rawBody = normalizeInboundBody(req.body || {});
    const payload = normalizeInboundBody(rawBody?.data || rawBody);
    const fromEmail = extractEmail(payload?.from || payload?.from_email || payload?.message?.from || payload?.email?.from || '');
    const toHeader = payload?.to || payload?.recipient || payload?.to_email || payload?.message?.to || payload?.email?.to || '';
    const ccHeader = payload?.cc || payload?.cc_email || payload?.cc_emails || payload?.message?.cc || payload?.email?.cc || payload?.headers?.cc || payload?.message?.headers?.cc || payload?.email?.headers?.cc || [];
    const toCandidates = flattenAddressCandidates(toHeader);
    const ccCandidates = flattenAddressCandidates(ccHeader);
    const toEmail = extractEmail(toCandidates[0] || (Array.isArray(toHeader) ? toHeader[0] || '' : toHeader));
    const ccEmails = Array.from(new Set(ccCandidates.map((value) => extractEmail(String(value || ''))).filter(Boolean).filter((value) => value !== toEmail)));
    const subject = payload?.subject || payload?.message?.subject || payload?.email?.subject || '(no subject)';
    const { textBody, htmlBody, debug } = extractResendBody(payload);
    const headers = payload?.headers || payload?.message?.headers || payload?.email?.headers || null;
    const attachments = payload?.attachments || payload?.message?.attachments || payload?.email?.attachments || normalizeUploadedAttachments(multipartFiles) || [];

    appendDebugLog({
      message: 'backend:resend_route:start',
      subject,
      from: fromEmail,
      to: toEmail,
      cc: ccEmails,
      rawTopLevelKeys: Object.keys(rawBody || {}).slice(0, 50),
      payloadTopLevelKeys: Object.keys(payload || {}).slice(0, 50),
      rawHasDataWrapper: !!rawBody?.data,
      rawTextLength: typeof rawBody?.text === 'string' ? rawBody.text.length : 0,
      payloadTextLength: typeof payload?.text === 'string' ? payload.text.length : 0,
      extractedTextLength: textBody?.length || 0,
      rawHtmlLength: typeof rawBody?.html === 'string' ? rawBody.html.length : 0,
      payloadHtmlLength: typeof payload?.html === 'string' ? payload.html.length : 0,
      extractedHtmlLength: htmlBody?.length || 0,
      contentType: req.headers['content-type'] || null,
      multipartFileCount: multipartFiles.length,
      multipartFieldKeys: Object.keys(req.body || {}).slice(0, 50),
    });

    const emailId = payload?.email_id || payload?.emailId || payload?.id || null;
    const eventRecord = {
      provider: 'resend',
      from: fromEmail,
      to: toEmail,
      subject,
      emailId,
      text: textBody,
      html: htmlBody,
      headers,
      attachments,
      cc: ccEmails,
      debug,
      rawPayload: rawBody,
      normalizedPayload: payload,
      receivedAt: new Date().toISOString(),
    };

    const appendResult = shouldAppendLegacyResendQueue()
      ? appendResendEvent(eventRecord)
      : { appended: false, queueLength: -1 };
    const jobRecord = await enqueueInboundJob({
      provider: 'resend',
      providerEmailId: emailId,
      senderEmail: fromEmail,
      recipientEmail: toEmail,
      subject,
      payload: eventRecord,
    });

    appendDebugLog({ message: 'backend:resend_route:after_append', subject, from: fromEmail, to: toEmail, emailId, appendResult, jobRecord });

    try {
      triggerImmediateResendProcessing({ subject, fromEmail, toEmail });
    } catch (error) {
      appendDebugLog({ message: 'backend:trigger_immediate_resend_processing:error', subject, error: String(error) });
      console.error('Failed to trigger immediate resend processing:', error);
    }

    res.status(202).json({
      accepted: true,
      provider: 'resend',
      queued: true,
      appended: appendResult.appended,
      jobId: jobRecord?.id || null,
      emailId,
    });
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
