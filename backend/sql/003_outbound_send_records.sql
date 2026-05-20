CREATE TABLE IF NOT EXISTS outbound_send_records (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  inbound_job_id UUID REFERENCES inbound_jobs(id) ON DELETE CASCADE,
  send_key VARCHAR(255) NOT NULL,
  provider VARCHAR(64),
  status VARCHAR(64) NOT NULL DEFAULT 'sending',
  recipient_email VARCHAR(320),
  subject VARCHAR(998),
  result JSONB,
  error TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  sent_at TIMESTAMPTZ
);

CREATE UNIQUE INDEX IF NOT EXISTS idx_outbound_send_records_send_key
  ON outbound_send_records(send_key);

CREATE INDEX IF NOT EXISTS idx_outbound_send_records_inbound_job_id
  ON outbound_send_records(inbound_job_id);
