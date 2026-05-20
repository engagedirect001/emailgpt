CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE TABLE IF NOT EXISTS inbound_jobs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  provider VARCHAR(64) NOT NULL,
  provider_email_id VARCHAR(255),
  sender_email VARCHAR(320),
  recipient_email VARCHAR(320),
  subject VARCHAR(998),
  status VARCHAR(64) NOT NULL DEFAULT 'queued',
  attempts_count INTEGER NOT NULL DEFAULT 0,
  max_attempts INTEGER NOT NULL DEFAULT 10,
  available_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  claimed_at TIMESTAMPTZ,
  claim_token UUID,
  claimed_by VARCHAR(255),
  phase VARCHAR(64),
  phase_started_at TIMESTAMPTZ,
  last_error TEXT,
  payload JSONB NOT NULL DEFAULT '{}'::jsonb,
  result JSONB,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_inbound_jobs_provider_email_id
  ON inbound_jobs(provider, provider_email_id)
  WHERE provider_email_id IS NOT NULL;

CREATE INDEX IF NOT EXISTS idx_inbound_jobs_status_available
  ON inbound_jobs(status, available_at);

CREATE INDEX IF NOT EXISTS idx_inbound_jobs_claim_token
  ON inbound_jobs(claim_token)
  WHERE claim_token IS NOT NULL;

CREATE TABLE IF NOT EXISTS inbound_job_attempts (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  job_id UUID NOT NULL REFERENCES inbound_jobs(id) ON DELETE CASCADE,
  attempt_number INTEGER NOT NULL,
  worker_id VARCHAR(255),
  claim_token UUID,
  phase VARCHAR(64),
  started_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  finished_at TIMESTAMPTZ,
  success BOOLEAN,
  error TEXT,
  metadata JSONB NOT NULL DEFAULT '{}'::jsonb
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_inbound_job_attempts_job_attempt
  ON inbound_job_attempts(job_id, attempt_number);
