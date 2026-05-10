import { Router, Response } from 'express';
import { v4 as uuidv4 } from 'uuid';
import { z } from 'zod';
import { query, queryOne } from '../db';
import { Webhook } from '../types';
import { authenticate, AuthenticatedRequest } from '../middleware/auth';

const router = Router();

// Validation schemas
const createWebhookSchema = z.object({
  url: z.string().url().max(2048),
  events: z.array(z.enum(['email.received', 'email.read', 'email.failed'])).optional(),
  secret: z.string().max(255).optional(),
});

const updateWebhookSchema = z.object({
  url: z.string().url().max(2048).optional(),
  events: z.array(z.enum(['email.received', 'email.read', 'email.failed'])).optional(),
  secret: z.string().max(255).optional(),
  status: z.enum(['active', 'disabled']).optional(),
});

// POST /webhooks - Register delivery webhook
router.post('/', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const body = createWebhookSchema.parse(req.body);
    
    const webhook = await queryOne<Webhook>(
      `INSERT INTO webhooks (agent_id, url, events, secret)
       VALUES ($1, $2, $3, $4) RETURNING *`,
      [
        req.agent!.id,
        body.url,
        body.events || ['email.received'],
        body.secret || null,
      ]
    );
    
    res.status(201).json({
      id: webhook!.id,
      url: webhook!.url,
      events: webhook!.events,
      status: webhook!.status,
      created_at: webhook!.created_at,
    });
  } catch (error) {
    if (error instanceof z.ZodError) {
      return res.status(400).json({ error: 'Validation failed', details: error.errors });
    }
    console.error('Create webhook error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// GET /webhooks - List webhooks
router.get('/', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const webhooks = await query<Webhook>(
      `SELECT id, url, events, status, created_at, updated_at 
       FROM webhooks WHERE agent_id = $1 ORDER BY created_at DESC`,
      [req.agent!.id]
    );
    
    res.json({ webhooks });
  } catch (error) {
    console.error('List webhooks error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// GET /webhooks/:id - Get webhook
router.get('/:id', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const { id } = req.params;
    
    const webhook = await queryOne<Webhook>(
      `SELECT * FROM webhooks WHERE id = $1 AND agent_id = $2`,
      [id, req.agent!.id]
    );
    
    if (!webhook) {
      return res.status(404).json({ error: 'Webhook not found' });
    }
    
    res.json({
      id: webhook.id,
      url: webhook.url,
      events: webhook.events,
      status: webhook.status,
      created_at: webhook.created_at,
      updated_at: webhook.updated_at,
    });
  } catch (error) {
    console.error('Get webhook error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// PATCH /webhooks/:id - Update webhook
router.patch('/:id', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const { id } = req.params;
    const body = updateWebhookSchema.parse(req.body);
    
    // Verify ownership
    const existing = await queryOne<Webhook>(
      `SELECT * FROM webhooks WHERE id = $1 AND agent_id = $2`,
      [id, req.agent!.id]
    );
    
    if (!existing) {
      return res.status(404).json({ error: 'Webhook not found' });
    }
    
    const updates: string[] = [];
    const params: any[] = [];
    let paramIndex = 1;
    
    if (body.url !== undefined) {
      updates.push(`url = $${paramIndex++}`);
      params.push(body.url);
    }
    if (body.events !== undefined) {
      updates.push(`events = $${paramIndex++}`);
      params.push(body.events);
    }
    if (body.secret !== undefined) {
      updates.push(`secret = $${paramIndex++}`);
      params.push(body.secret);
    }
    if (body.status !== undefined) {
      updates.push(`status = $${paramIndex++}`);
      params.push(body.status);
    }
    
    if (updates.length === 0) {
      return res.status(400).json({ error: 'No updates provided' });
    }
    
    params.push(id);
    
    const webhook = await queryOne<Webhook>(
      `UPDATE webhooks SET ${updates.join(', ')} WHERE id = $${paramIndex} RETURNING *`,
      params
    );
    
    res.json({
      id: webhook!.id,
      url: webhook!.url,
      events: webhook!.events,
      status: webhook!.status,
      updated_at: webhook!.updated_at,
    });
  } catch (error) {
    if (error instanceof z.ZodError) {
      return res.status(400).json({ error: 'Validation failed', details: error.errors });
    }
    console.error('Update webhook error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// DELETE /webhooks/:id - Delete webhook
router.delete('/:id', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const { id } = req.params;
    
    const result = await query(
      `DELETE FROM webhooks WHERE id = $1 AND agent_id = $2 RETURNING id`,
      [id, req.agent!.id]
    );
    
    if (result.length === 0) {
      return res.status(404).json({ error: 'Webhook not found' });
    }
    
    res.json({ message: 'Webhook deleted' });
  } catch (error) {
    console.error('Delete webhook error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

export default router;
