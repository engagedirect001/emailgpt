import { Router, Request, Response } from 'express';
import { v4 as uuidv4 } from 'uuid';
import bcrypt from 'bcrypt';
import { z } from 'zod';
import { query, queryOne } from '../db';
import { Agent, ApiKey } from '../types';
import { authenticate, AuthenticatedRequest } from '../middleware/auth';

const router = Router();
const PUBLIC_AGENT_DOMAIN = process.env.PUBLIC_AGENT_DOMAIN || 'hireagentops.com';

function buildPublicAgentEmail(agentId: string): string {
  return `${agentId}+assistant@${PUBLIC_AGENT_DOMAIN}`;
}

// Validation schemas
const createAgentSchema = z.object({
  name: z.string().min(1).max(255).optional(),
});

const createApiKeySchema = z.object({
  name: z.string().min(1).max(255).optional(),
  expires_in_days: z.number().min(1).max(365).optional(),
});

// POST /agents - Create agent account
router.post('/', async (req: Request, res: Response) => {
  try {
    const body = createAgentSchema.parse(req.body);
    
    // Generate unique agent ID
    const agentId = uuidv4().slice(0, 8);
    const email = buildPublicAgentEmail(agentId);
    
    const agent = await queryOne<Agent>(
      `INSERT INTO agents (email, name) VALUES ($1, $2) RETURNING *`,
      [email, body.name || null]
    );
    
    // Auto-generate first API key
    const rawKey = `egpt_${uuidv4().replace(/-/g, '')}`;
    const keyHash = await bcrypt.hash(rawKey, 10);
    const keyPrefix = rawKey.slice(0, 8);
    
    await query(
      `INSERT INTO api_keys (agent_id, key_hash, key_prefix, name) VALUES ($1, $2, $3, $4)`,
      [agent!.id, keyHash, keyPrefix, 'Default Key']
    );
    
    res.status(201).json({
      agent: {
        id: agent!.id,
        email: agent!.email,
        name: agent!.name,
        created_at: agent!.created_at,
      },
      api_key: rawKey, // Only returned once at creation
    });
  } catch (error) {
    if (error instanceof z.ZodError) {
      return res.status(400).json({ error: 'Validation failed', details: error.errors });
    }
    console.error('Create agent error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// GET /agents/me - Get current agent
router.get('/me', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  res.json({
    id: req.agent!.id,
    email: req.agent!.email,
    name: req.agent!.name,
    created_at: req.agent!.created_at,
  });
});

// POST /agents/:id/api-keys - Generate new API key
router.post('/:id/api-keys', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const { id } = req.params;
    
    // Verify ownership
    if (req.agent!.id !== id) {
      return res.status(403).json({ error: 'Forbidden' });
    }
    
    const body = createApiKeySchema.parse(req.body);
    
    const rawKey = `egpt_${uuidv4().replace(/-/g, '')}`;
    const keyHash = await bcrypt.hash(rawKey, 10);
    const keyPrefix = rawKey.slice(0, 8);
    
    let expiresAt = null;
    if (body.expires_in_days) {
      expiresAt = new Date();
      expiresAt.setDate(expiresAt.getDate() + body.expires_in_days);
    }
    
    const apiKey = await queryOne<ApiKey>(
      `INSERT INTO api_keys (agent_id, key_hash, key_prefix, name, expires_at) 
       VALUES ($1, $2, $3, $4, $5) RETURNING *`,
      [id, keyHash, keyPrefix, body.name || null, expiresAt]
    );
    
    res.status(201).json({
      id: apiKey!.id,
      key: rawKey, // Only returned once at creation
      key_prefix: apiKey!.key_prefix,
      name: apiKey!.name,
      expires_at: apiKey!.expires_at,
      created_at: apiKey!.created_at,
    });
  } catch (error) {
    if (error instanceof z.ZodError) {
      return res.status(400).json({ error: 'Validation failed', details: error.errors });
    }
    console.error('Create API key error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// GET /agents/:id/api-keys - List API keys (without secrets)
router.get('/:id/api-keys', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const { id } = req.params;
    
    if (req.agent!.id !== id) {
      return res.status(403).json({ error: 'Forbidden' });
    }
    
    const keys = await query<ApiKey>(
      `SELECT id, key_prefix, name, created_at, last_used_at, expires_at, status 
       FROM api_keys WHERE agent_id = $1 ORDER BY created_at DESC`,
      [id]
    );
    
    res.json({ api_keys: keys });
  } catch (error) {
    console.error('List API keys error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

// DELETE /agents/:id/api-keys/:keyId - Revoke API key
router.delete('/:id/api-keys/:keyId', authenticate, async (req: AuthenticatedRequest, res: Response) => {
  try {
    const { id, keyId } = req.params;
    
    if (req.agent!.id !== id) {
      return res.status(403).json({ error: 'Forbidden' });
    }
    
    await query(
      `UPDATE api_keys SET status = 'revoked', revoked_at = NOW() 
       WHERE id = $1 AND agent_id = $2`,
      [keyId, id]
    );
    
    res.json({ message: 'API key revoked' });
  } catch (error) {
    console.error('Revoke API key error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
});

export default router;
