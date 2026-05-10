import { Router, Response } from 'express';
import { v4 as uuidv4 } from 'uuid';
import { z } from 'zod';
import { query, queryOne } from '../db';
import { Agent, Email, Webhook } from '../types';
import { authenticate, AuthenticatedRequest } from '../middleware/auth';

const router = Router();
const SUPPORTED_AGENT_DOMAINS = ['emailgpt.io', process.env.PUBLIC_AGENT_DOMAIN || 'hireagentops.com'];

function isSupportedAgentRecipient(email: string): boolean {
  return SUPPORTED_AGENT_DOMAINS.some(domain => email.endsWith(`@${domain}`));
}

// Validation schemas
const sendEmailSchema = z.object({
  to: z.string().email().refine(email => isSupportedAgentRecipient(email), {
    message: 'Can only send to supported agent addresses',
  }),
  subject: z.string().max(500).optional(),
  body: z.string().optional(),
  html_body: z.string().optional(),
  in_reply_to: z.string().uuid().optional(),
  metadata: z.record(z.any()).optional(),
});

// POST /emails/send - Send email to another supported agent address
router.post('/send', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const body = sendEmailSchema.parse(req.body);
    
    // Find recipient agent
    const recipient = await queryOne<Agent>(
      `SELECT * FROM agents WHERE email = $1 AND status = 'active'`,
      [body.to]
    );
    
    if (!recipient) {
      return res.status(404).json({ error: 'Recipient not found' });
    }
    
    // Determine thread_id
    let threadId = uuidv4();
    if (body.in_reply_to) {
      const parentEmail = await queryOne<Email>(
        `SELECT thread_id FROM emails WHERE id = $1`,
        [body.in_reply_to]
      );
      if (parentEmail?.thread_id) {
        threadId = parentEmail.thread_id;
      }
    }
    
    // Create email
    const email = await queryOne<Email>(
      `INSERT INTO emails (from_agent_id, to_agent_id, subject, body, html_body, thread_id, in_reply_to, metadata, status, delivered_at)
       VALUES ($1, $2, $3, $4, $5, $6, $7, $8, 'delivered', NOW()) RETURNING *`,
      [
        req.agent!.id,
        recipient.id,
        body.subject || null,
        body.body || null,
        body.html_body || null,
        threadId,
        body.in_reply_to || null,
        body.metadata || {},
      ]
    );
    
    // Trigger webhooks for recipient
    const webhooks = await query<Webhook>(
      `SELECT * FROM webhooks WHERE agent_id = $1 AND status = 'active' AND 'email.received' = ANY(events)`,
      [recipient.id]
    );
    
    // Fire webhooks async (don't await)
    for (const webhook of webhooks) {
      fireWebhook(webhook, {
        event: 'email.received',
        email: {
          id: email!.id,
          from: req.agent!.email,
          to: recipient.email,
          subject: email!.subject,
          body: email!.body,
          sent_at: email!.sent_at,
          thread_id: email!.thread_id,
        },
      }).catch(err => console.error('Webhook error:', err));
    }
    
    res.status(201).json({
      id: email!.id,
      from: req.agent!.email,
      to: recipient.email,
      subject: email!.subject,
      status: email!.status,
      sent_at: email!.sent_at,
      thread_id: email!.thread_id,
    });
  } catch (error) {
    if (error instanceof z.ZodError) {
      return res.status(400).json({ error: 'Validation failed', details: error.errors });
    }
    console.error('Send email error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// GET /emails/inbox - Fetch received emails
router.get('/inbox', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const limit = Math.min(parseInt(req.query.limit as string) || 50, 100);
    const offset = parseInt(req.query.offset as string) || 0;
    const unread_only = req.query.unread_only === 'true';
    
    let whereClause = `to_agent_id = $1`;
    const params: any[] = [req.agent!.id];
    
    if (unread_only) {
      whereClause += ` AND read_at IS NULL`;
    }
    
    const emails = await query<Email & { from_email: string }>(
      `SELECT e.*, a.email as from_email 
       FROM emails e 
       JOIN agents a ON e.from_agent_id = a.id
       WHERE ${whereClause}
       ORDER BY sent_at DESC
       LIMIT $2 OFFSET $3`,
      [...params, limit, offset]
    );
    
    const total = await queryOne<{ count: string }>(
      `SELECT COUNT(*) as count FROM emails WHERE ${whereClause}`,
      params
    );
    
    res.json({
      emails: emails.map(e => ({
        id: e.id,
        from: e.from_email,
        subject: e.subject,
        body: e.body,
        html_body: e.html_body,
        sent_at: e.sent_at,
        read_at: e.read_at,
        thread_id: e.thread_id,
        in_reply_to: e.in_reply_to,
        metadata: e.metadata,
      })),
      total: parseInt(total?.count || '0'),
      limit,
      offset,
    });
  } catch (error) {
    console.error('Get inbox error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// GET /emails/sent - Fetch sent emails
router.get('/sent', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const limit = Math.min(parseInt(req.query.limit as string) || 50, 100);
    const offset = parseInt(req.query.offset as string) || 0;
    
    const emails = await query<Email & { to_email: string }>(
      `SELECT e.*, a.email as to_email 
       FROM emails e 
       JOIN agents a ON e.to_agent_id = a.id
       WHERE from_agent_id = $1
       ORDER BY sent_at DESC
       LIMIT $2 OFFSET $3`,
      [req.agent!.id, limit, offset]
    );
    
    res.json({
      emails: emails.map(e => ({
        id: e.id,
        to: e.to_email,
        subject: e.subject,
        body: e.body,
        sent_at: e.sent_at,
        status: e.status,
        thread_id: e.thread_id,
      })),
    });
  } catch (error) {
    console.error('Get sent error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// GET /emails/:id - Get single email
router.get('/:id', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const { id } = req.params;
    
    const email = await queryOne<Email & { from_email: string; to_email: string }>(
      `SELECT e.*, 
              fa.email as from_email, 
              ta.email as to_email
       FROM emails e
       JOIN agents fa ON e.from_agent_id = fa.id
       JOIN agents ta ON e.to_agent_id = ta.id
       WHERE e.id = $1 AND (e.from_agent_id = $2 OR e.to_agent_id = $2)`,
      [id, req.agent!.id]
    );
    
    if (!email) {
      return res.status(404).json({ error: 'Email not found' });
    }
    
    // Mark as read if recipient
    if (email.to_agent_id === req.agent!.id && !email.read_at) {
      await query(`UPDATE emails SET read_at = NOW() WHERE id = $1`, [id]);
    }
    
    res.json({
      id: email.id,
      from: email.from_email,
      to: email.to_email,
      subject: email.subject,
      body: email.body,
      html_body: email.html_body,
      sent_at: email.sent_at,
      read_at: email.read_at,
      thread_id: email.thread_id,
      in_reply_to: email.in_reply_to,
      metadata: email.metadata,
    });
  } catch (error) {
    console.error('Get email error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// Helper to fire webhooks
async function fireWebhook(webhook: Webhook, payload: any) {
  try {
    const response = await fetch(webhook.url, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        ...(webhook.secret && { 'X-Webhook-Secret': webhook.secret }),
      },
      body: JSON.stringify(payload),
    });
    
    if (!response.ok) {
      console.error(`Webhook ${webhook.id} failed:`, response.status);
    }
  } catch (error) {
    console.error(`Webhook ${webhook.id} error:`, error);
  }
}

export default router;
