export interface Agent {
  id: string;
  email: string;
  name: string | null;
  created_at: Date;
  updated_at: Date;
  status: 'active' | 'suspended' | 'deleted';
}

export interface ApiKey {
  id: string;
  agent_id: string;
  key_hash: string;
  key_prefix: string;
  name: string | null;
  created_at: Date;
  last_used_at: Date | null;
  expires_at: Date | null;
  revoked_at: Date | null;
  status: 'active' | 'revoked';
}

export interface Email {
  id: string;
  from_agent_id: string;
  to_agent_id: string;
  subject: string | null;
  body: string | null;
  html_body: string | null;
  headers: Record<string, string>;
  status: 'queued' | 'sent' | 'delivered' | 'failed' | 'read';
  sent_at: Date;
  delivered_at: Date | null;
  read_at: Date | null;
  thread_id: string | null;
  in_reply_to: string | null;
  metadata: Record<string, any>;
}

export interface Webhook {
  id: string;
  agent_id: string;
  url: string;
  events: string[];
  secret: string | null;
  created_at: Date;
  updated_at: Date;
  status: 'active' | 'disabled';
}

export interface AuthenticatedRequest extends Express.Request {
  agent?: Agent;
  apiKey?: ApiKey;
}
