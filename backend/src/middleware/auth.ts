import { Request, Response, NextFunction } from 'express';
import bcrypt from 'bcrypt';
import { query, queryOne } from '../db';
import { Agent, ApiKey } from '../types';

export interface AuthenticatedRequest extends Request {
  agent?: Agent;
  apiKey?: ApiKey;
}

export async function authenticate(
  req: AuthenticatedRequest,
  res: Response,
  next: NextFunction
) {
  const authHeader = req.headers.authorization;
  
  if (!authHeader || !authHeader.startsWith('Bearer ')) {
    return res.status(401).json({ error: 'Missing or invalid Authorization header' });
  }
  
  const token = authHeader.slice(7); // Remove 'Bearer '
  const keyPrefix = token.slice(0, 8);
  
  // Find API key by prefix
  const apiKey = await queryOne<ApiKey>(
    `SELECT * FROM api_keys WHERE key_prefix = $1 AND status = 'active'`,
    [keyPrefix]
  );
  
  if (!apiKey) {
    return res.status(401).json({ error: 'Invalid API key' });
  }
  
  // Verify the full key
  const isValid = await bcrypt.compare(token, apiKey.key_hash);
  if (!isValid) {
    return res.status(401).json({ error: 'Invalid API key' });
  }
  
  // Check expiration
  if (apiKey.expires_at && new Date(apiKey.expires_at) < new Date()) {
    return res.status(401).json({ error: 'API key expired' });
  }
  
  // Get agent
  const agent = await queryOne<Agent>(
    `SELECT * FROM agents WHERE id = $1 AND status = 'active'`,
    [apiKey.agent_id]
  );
  
  if (!agent) {
    return res.status(401).json({ error: 'Agent not found or inactive' });
  }
  
  // Update last used
  await query(
    `UPDATE api_keys SET last_used_at = NOW() WHERE id = $1`,
    [apiKey.id]
  );
  
  req.agent = agent;
  req.apiKey = apiKey;
  next();
}
