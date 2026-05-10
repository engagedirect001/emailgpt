# EMA-40: Alpha Event Logging and Audit Requirements

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-01  
**Owner:** CTO  
**Source PRDs:** EMA-33 (State Machine), EMA-11 (Audit Trails), EMA-29 (Alpha Cut)

---

## 1. Executive Summary

This document specifies the **minimum viable event logging model** for EmailGPT Alpha. It balances the need for debugging, operational visibility, and user trust against the alpha principle of shipping lean.

**Alpha Logging Philosophy:**
- Log enough to debug any failure without blind spots
- Provide user-facing history for transparency
- Keep infrastructure simple (PostgreSQL only, no Kafka/Merkle trees)
- Defer enterprise audit features (tamper-proofing, compliance reports) to beta

---

## 2. Event Catalog

### 2.1 Complete Event List by Phase

| Event Name | Phase | Trigger | Required Metadata | Log Type |
|------------|-------|---------|-------------------|----------|
| `email.received` | Intake | Inbound webhook fires | `email_id`, `from_address`, `subject_hash`, `received_at` | Operational |
| `email.parse_started` | Intake | Parser begins extraction | `email_id`, `parser_version` | Operational |
| `email.parse_completed` | Intake | Extraction succeeds | `email_id`, `task_spec_id`, `parse_confidence`, `task_family`, `duration_ms` | Both |
| `email.parse_failed` | Intake | Extraction fails | `email_id`, `error_code`, `error_message`, `retryable` | Both |
| `task.validated` | Quote | Task family approved | `task_spec_id`, `task_family` | Operational |
| `task.rejected` | Quote | Task family not supported | `task_spec_id`, `rejection_reason` | Both |
| `quote.generated` | Quote | Quote created | `task_spec_id`, `quote_id`, `price_cents`, `currency` | Both |
| `quote.accepted` | Quote | Auto-accept (alpha) | `quote_id`, `task_spec_id`, `accepted_at` | Both |
| `routing.evaluated` | Routing | Routing decision made | `task_spec_id`, `executor_type`, `executor_id` | Operational |
| `routing.no_executor` | Routing | No executor available | `task_spec_id`, `reason` | Both |
| `task.queued` | Execution | Task enters queue | `task_id`, `task_spec_id`, `queue_position` | Operational |
| `task.started` | Execution | Worker picks up task | `task_id`, `worker_id`, `started_at` | Both |
| `task.progress` | Execution | Execution checkpoint | `task_id`, `progress_percent`, `message` | Operational |
| `task.completed` | Execution | Execution succeeds | `task_id`, `duration_ms`, `result_size_bytes`, `model_used` | Both |
| `task.failed` | Execution | Execution fails | `task_id`, `error_code`, `error_message`, `retryable`, `retry_count` | Both |
| `task.retry_queued` | Execution | Task queued for retry | `task_id`, `retry_count`, `next_attempt_at` | Operational |
| `verification.passed` | Execution | Quality check passed | `task_id`, `quality_score` | Operational |
| `verification.failed` | Execution | Quality check failed | `task_id`, `failure_reason`, `revision_count` | Operational |
| `notification.queued` | Delivery | Completion email queued | `task_id`, `outbound_email_id`, `to_address_hash` | Operational |
| `notification.sent` | Delivery | Email delivered to provider | `outbound_email_id`, `smtp_message_id`, `sent_at` | Both |
| `notification.failed` | Delivery | SMTP delivery failed | `outbound_email_id`, `error_code`, `error_message`, `retry_count` | Both |
| `ops.escalation_created` | Ops | Manual intervention needed | `task_id`, `escalation_type`, `created_at` | Both |

### 2.2 Event Count Summary

| Phase | Events | User-Visible | Ops-Only |
|-------|--------|--------------|----------|
| Intake | 4 | 2 | 2 |
| Quote | 4 | 3 | 1 |
| Routing | 2 | 1 | 1 |
| Execution | 8 | 4 | 4 |
| Delivery | 3 | 2 | 1 |
| Ops | 1 | 1 | 0 |
| **Total** | **22** | **13** | **9** |

---

## 3. Metadata Schema Per Event Type

### 3.1 Common Event Fields (All Events)

```typescript
interface BaseEvent {
  event_id: string;           // UUID v7 (time-sortable)
  event_name: string;         // e.g., "email.received"
  event_category: string;     // "intake" | "quote" | "routing" | "execution" | "delivery" | "ops"
  timestamp: string;          // ISO8601 with milliseconds
  correlation_id: string;     // Links events in same task flow (= task_spec_id or email_id)
  environment: string;        // "alpha" | "beta" | "production"
  service_name: string;       // "gateway" | "extractor" | "router" | "executor" | "sender"
  service_version: string;    // Semver
}
```

### 3.2 Phase-Specific Schemas

#### Intake Events

```typescript
interface EmailReceivedEvent extends BaseEvent {
  event_name: "email.received";
  data: {
    email_id: string;
    from_address: string;       // Full email (for ops debug)
    from_address_hash: string;  // SHA256 (for user-facing, privacy)
    subject: string;            // Full subject (ops only)
    subject_hash: string;       // First 8 chars of SHA256
    body_length: number;
    has_attachments: boolean;
    routing_token: string | null;
    received_at: string;
    source_ip: string;          // For abuse detection
  };
}

interface ParseCompletedEvent extends BaseEvent {
  event_name: "email.parse_completed";
  data: {
    email_id: string;
    task_spec_id: string;
    task_family: string;
    parse_confidence: number;   // 0.00-1.00
    duration_ms: number;
    parser_version: string;
    model_used: string;         // e.g., "gpt-4o-mini"
    prompt_tokens: number;
    completion_tokens: number;
  };
}

interface ParseFailedEvent extends BaseEvent {
  event_name: "email.parse_failed";
  data: {
    email_id: string;
    error_code: string;         // "LLM_TIMEOUT" | "LLM_ERROR" | "MALFORMED_RESPONSE"
    error_message: string;
    retryable: boolean;
    retry_count: number;
    model_used: string;
  };
}
```

#### Quote Events

```typescript
interface QuoteGeneratedEvent extends BaseEvent {
  event_name: "quote.generated";
  data: {
    quote_id: string;
    task_spec_id: string;
    price_cents: number;        // 0 in alpha
    currency: string;           // "USD"
    executor_type: string;      // "first_party_ai" in alpha
    estimated_duration_seconds: number;
    expires_at: string;
  };
}

interface QuoteAcceptedEvent extends BaseEvent {
  event_name: "quote.accepted";
  data: {
    quote_id: string;
    task_spec_id: string;
    accepted_at: string;
    acceptance_method: string;  // "auto" in alpha
  };
}
```

#### Execution Events

```typescript
interface TaskStartedEvent extends BaseEvent {
  event_name: "task.started";
  data: {
    task_id: string;
    task_spec_id: string;
    worker_id: string;
    task_family: string;
    started_at: string;
    queue_wait_ms: number;
  };
}

interface TaskCompletedEvent extends BaseEvent {
  event_name: "task.completed";
  data: {
    task_id: string;
    task_spec_id: string;
    duration_ms: number;
    result_size_bytes: number;
    model_used: string;
    prompt_tokens: number;
    completion_tokens: number;
    total_cost_microdollars: number;  // For cost tracking
    quality_score: number | null;
  };
}

interface TaskFailedEvent extends BaseEvent {
  event_name: "task.failed";
  data: {
    task_id: string;
    task_spec_id: string;
    error_code: string;         // "EXECUTION_ERROR" | "TIMEOUT" | "QUALITY_FAIL"
    error_message: string;
    retryable: boolean;
    retry_count: number;
    duration_ms: number;
  };
}
```

#### Delivery Events

```typescript
interface NotificationSentEvent extends BaseEvent {
  event_name: "notification.sent";
  data: {
    outbound_email_id: string;
    task_id: string;
    to_address_hash: string;    // Privacy: SHA256
    smtp_message_id: string;
    sent_at: string;
    provider: string;           // "sendgrid"
  };
}

interface NotificationFailedEvent extends BaseEvent {
  event_name: "notification.failed";
  data: {
    outbound_email_id: string;
    task_id: string;
    error_code: string;         // "SMTP_BOUNCE" | "SMTP_TIMEOUT" | "RATE_LIMIT"
    error_message: string;
    retry_count: number;
    will_retry: boolean;
  };
}
```

---

## 4. Operational Logs vs User-Facing History

### 4.1 Design Principle

| Concern | Operational Logs | User-Facing History |
|---------|------------------|---------------------|
| **Audience** | Engineers, Ops | End users |
| **Content** | Full debug detail | Summarized status |
| **Privacy** | May include PII for debugging | Hashed/redacted |
| **Retention** | 30 days hot, 1 year cold | Lifetime of account |
| **Storage** | `event_logs` table | `user_task_history` view |

### 4.2 Operational Logs Table (All Events)

```sql
-- All events stored here for ops debugging
CREATE TABLE event_logs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  
  -- Event identity
  event_id UUID NOT NULL UNIQUE,
  event_name VARCHAR(50) NOT NULL,
  event_category VARCHAR(20) NOT NULL,
  timestamp TIMESTAMPTZ NOT NULL,
  
  -- Correlation
  correlation_id UUID NOT NULL,           -- Links task flow
  email_id UUID,                          -- Source email
  task_spec_id UUID,                      -- Task spec
  task_id UUID,                           -- Execution
  
  -- Service context
  service_name VARCHAR(30) NOT NULL,
  service_version VARCHAR(20) NOT NULL,
  environment VARCHAR(20) NOT NULL,
  
  -- Payload
  data JSONB NOT NULL,                    -- Event-specific data
  
  -- Operational fields
  log_type VARCHAR(15) NOT NULL DEFAULT 'operational',  -- operational | user_visible
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  
  -- Indexes for debugging
  INDEX idx_events_correlation (correlation_id),
  INDEX idx_events_name (event_name),
  INDEX idx_events_timestamp (timestamp DESC),
  INDEX idx_events_email (email_id),
  INDEX idx_events_task_spec (task_spec_id),
  INDEX idx_events_task (task_id),
  INDEX idx_events_category_time (event_category, timestamp DESC)
);

-- Partitioning by month (for retention management)
-- In alpha: single partition OK, implement partitioning in beta
```

### 4.3 User-Facing History View

```sql
-- Materialized view for user task history
-- Only shows user-visible events with redacted details
CREATE MATERIALIZED VIEW user_task_history AS
SELECT
  ts.id AS task_spec_id,
  ie.from_address AS requester_email,
  
  -- Task info
  ts.task_family,
  COALESCE(ts.objective, '[Task]') AS task_summary,
  ts.parse_confidence,
  
  -- Timeline
  ie.received_at AS submitted_at,
  te.started_at,
  te.completed_at,
  
  -- Status
  CASE 
    WHEN te.status = 'completed' THEN 'completed'
    WHEN te.status = 'failed' THEN 'failed'
    WHEN te.status = 'executing' THEN 'in_progress'
    WHEN te.status = 'queued' THEN 'queued'
    WHEN ts.status = 'rejected' THEN 'rejected'
    ELSE 'pending'
  END AS display_status,
  
  -- Duration
  EXTRACT(EPOCH FROM (COALESCE(te.completed_at, NOW()) - ie.received_at))::INTEGER 
    AS total_seconds,
  
  -- Cost (alpha: always 0)
  0 AS price_cents,
  
  -- Outcome
  CASE 
    WHEN te.status = 'completed' THEN TRUE
    WHEN te.status = 'failed' THEN FALSE
    ELSE NULL
  END AS success,
  
  -- Error (if any)
  CASE 
    WHEN te.status = 'failed' THEN 
      (SELECT data->>'error_message' 
       FROM event_logs 
       WHERE task_id = te.id AND event_name = 'task.failed'
       ORDER BY timestamp DESC LIMIT 1)
    ELSE NULL
  END AS error_message

FROM task_specs ts
JOIN inbound_emails ie ON ts.email_id = ie.id
LEFT JOIN task_executions te ON te.task_spec_id = ts.id

ORDER BY ie.received_at DESC;

-- Refresh hourly (or on-demand)
-- In alpha: acceptable staleness; beta: real-time updates
```

### 4.4 What Users See vs What Ops Sees

| Field | User History | Ops Logs |
|-------|-------------|----------|
| Requester email | Full email | Full email |
| Task objective | Truncated | Full |
| Status | Friendly label | Internal code |
| Error message | Sanitized | Full stack trace |
| Email content | Not shown | Available if needed |
| Model/tokens | Not shown | Full detail |
| IP addresses | Not shown | Available |
| Retry attempts | Count only | Full timeline |

---

## 5. Storage Requirements

### 5.1 Retention Policy (Alpha)

| Data Type | Hot Storage | Cold Storage | Total Retention |
|-----------|-------------|--------------|-----------------|
| Event logs (operational) | 30 days | 11 months | 1 year |
| User task history | Indefinite | N/A | Lifetime |
| Raw email content | 30 days | N/A | 30 days |
| Task results | 90 days | N/A | 90 days |

### 5.2 Estimated Volume (Alpha)

Assuming 100 tasks/day during alpha:

| Event Category | Events/Task | Events/Day | Events/Month |
|----------------|-------------|------------|--------------|
| Intake | 3 | 300 | 9,000 |
| Quote | 2 | 200 | 6,000 |
| Routing | 1 | 100 | 3,000 |
| Execution | 4 | 400 | 12,000 |
| Delivery | 2 | 200 | 6,000 |
| **Total** | **12** | **1,200** | **36,000** |

Storage estimate: ~50KB per event → ~1.8 GB/month → ~22 GB/year (easily fits PostgreSQL)

### 5.3 Indexing Strategy

**Primary indexes** (for common queries):

```sql
-- Time-range queries (most common ops pattern)
CREATE INDEX idx_events_time_category ON event_logs (timestamp DESC, event_category);

-- Correlation chain (trace entire task flow)
CREATE INDEX idx_events_correlation ON event_logs (correlation_id, timestamp);

-- Failure debugging
CREATE INDEX idx_events_failed ON event_logs (event_name, timestamp DESC) 
  WHERE event_name LIKE '%failed%';

-- Task lookup
CREATE INDEX idx_events_task ON event_logs (task_id, timestamp) WHERE task_id IS NOT NULL;
```

**Deferred indexes** (add when query patterns emerge):
- Per-user queries (needs requester_id on events)
- Cost analysis (aggregate by model)
- Error code analysis

---

## 6. Query Patterns for Debugging and Ops

### 6.1 Common Debug Queries

#### Trace Full Task Flow
```sql
-- Get all events for a specific task
SELECT 
  event_name, 
  timestamp, 
  data
FROM event_logs
WHERE correlation_id = :task_spec_id
ORDER BY timestamp;
```

#### Find Recent Failures
```sql
-- Last 50 failures of any type
SELECT 
  event_name,
  timestamp,
  correlation_id,
  data->>'error_code' AS error_code,
  data->>'error_message' AS error_message
FROM event_logs
WHERE event_name LIKE '%failed%'
ORDER BY timestamp DESC
LIMIT 50;
```

#### Parse Failure Analysis
```sql
-- Parse failures in last 24h grouped by error code
SELECT 
  data->>'error_code' AS error_code,
  COUNT(*) AS count,
  AVG((data->>'retry_count')::int) AS avg_retries
FROM event_logs
WHERE event_name = 'email.parse_failed'
  AND timestamp > NOW() - INTERVAL '24 hours'
GROUP BY data->>'error_code'
ORDER BY count DESC;
```

#### Task Completion Times
```sql
-- P50/P95/P99 completion times by task family
SELECT 
  data->>'task_family' AS task_family,
  PERCENTILE_CONT(0.50) WITHIN GROUP (ORDER BY (data->>'duration_ms')::int) AS p50_ms,
  PERCENTILE_CONT(0.95) WITHIN GROUP (ORDER BY (data->>'duration_ms')::int) AS p95_ms,
  PERCENTILE_CONT(0.99) WITHIN GROUP (ORDER BY (data->>'duration_ms')::int) AS p99_ms
FROM event_logs
WHERE event_name = 'task.completed'
  AND timestamp > NOW() - INTERVAL '7 days'
GROUP BY data->>'task_family';
```

### 6.2 Ops Dashboard Queries

#### Real-time Status
```sql
-- Current tasks in each state
SELECT 
  CASE 
    WHEN event_name = 'email.received' THEN 'intake'
    WHEN event_name = 'task.queued' THEN 'queued'
    WHEN event_name = 'task.started' THEN 'executing'
    ELSE 'other'
  END AS stage,
  COUNT(DISTINCT correlation_id) AS task_count
FROM event_logs
WHERE timestamp > NOW() - INTERVAL '1 hour'
GROUP BY stage;
```

#### Error Rate (Last Hour)
```sql
-- Success vs failure rate
SELECT 
  CASE WHEN event_name LIKE '%completed' THEN 'success'
       WHEN event_name LIKE '%failed' THEN 'failure'
  END AS outcome,
  COUNT(*) AS count
FROM event_logs
WHERE event_name IN ('task.completed', 'task.failed')
  AND timestamp > NOW() - INTERVAL '1 hour'
GROUP BY outcome;
```

#### LLM Cost Tracking
```sql
-- Daily LLM costs
SELECT 
  DATE_TRUNC('day', timestamp) AS day,
  SUM((data->>'total_cost_microdollars')::bigint) / 1000000.0 AS total_cost_usd,
  SUM((data->>'prompt_tokens')::int) AS total_prompt_tokens,
  SUM((data->>'completion_tokens')::int) AS total_completion_tokens
FROM event_logs
WHERE event_name = 'task.completed'
  AND timestamp > NOW() - INTERVAL '30 days'
GROUP BY DATE_TRUNC('day', timestamp)
ORDER BY day DESC;
```

### 6.3 User-Facing API Queries

#### User Task List
```sql
-- Tasks for a specific user (from materialized view)
SELECT 
  task_spec_id,
  task_family,
  task_summary,
  display_status,
  submitted_at,
  total_seconds,
  success
FROM user_task_history
WHERE requester_email = :user_email
ORDER BY submitted_at DESC
LIMIT 20;
```

---

## 7. Integration with EMA-33 State Transitions

### 7.1 State-to-Event Mapping

Every state transition in EMA-33 maps to exactly one event:

| EMA-33 Transition | Event Logged |
|-------------------|--------------|
| `[START]` → `EMAIL_RECEIVED` | `email.received` |
| `EMAIL_RECEIVED` → `PARSING` | `email.parse_started` |
| `PARSING` → `PARSED` | `email.parse_completed` |
| `PARSING` → `PARSE_FAILED` | `email.parse_failed` |
| `PARSED` → `VALIDATING` | *(implicit in parse_completed)* |
| `VALIDATING` → `QUOTE_READY` | `task.validated` |
| `VALIDATING` → `REJECTED` | `task.rejected` |
| `QUOTE_READY` → `QUOTED` | `quote.generated` |
| `QUOTED` → `QUOTE_ACCEPTED` | `quote.accepted` |
| `QUOTE_ACCEPTED` → `ROUTING` | *(implicit in quote.accepted)* |
| `ROUTING` → `QUEUED` | `task.queued` |
| `ROUTING` → `NO_EXECUTOR` | `routing.no_executor` |
| `QUEUED` → `EXECUTING` | `task.started` |
| `EXECUTING` → `VERIFYING` | `verification.passed` |
| `EXECUTING` → `EXECUTION_ERROR` | `task.failed` (with retryable=true) |
| `EXECUTING` → `EXECUTION_TIMEOUT` | `task.failed` (error_code=TIMEOUT) |
| `VERIFYING` → `COMPLETED` | `task.completed` |
| `VERIFYING` → `REVISION_NEEDED` | `verification.failed` |
| `RETRY_QUEUED` → `QUEUED` | `task.retry_queued` |
| `RETRY_QUEUED` → `FAILED` | `task.failed` (retryable=false) |
| `COMPLETED` → `NOTIFYING` | `notification.queued` |
| `NOTIFYING` → `DELIVERED` | `notification.sent` |
| `NOTIFYING` → `DELIVERY_FAILED` | `notification.failed` |
| `DELIVERY_FAILED` → `OPS_ESCALATION` | `ops.escalation_created` |

### 7.2 Event Logging Code Pattern

```typescript
// Example: Logging state transitions with events
import { logEvent, EventNames } from './event-logger';

async function transitionState(
  taskSpecId: string, 
  fromState: TaskState, 
  toState: TaskState,
  metadata: Record<string, any>
): Promise<void> {
  // 1. Update state in DB
  await db.taskSpecs.update(taskSpecId, { state: toState });
  
  // 2. Log state transition to state_log table (per EMA-33)
  await db.taskStateLog.insert({
    task_spec_id: taskSpecId,
    from_state: fromState,
    to_state: toState,
    event: stateToEventName(toState),
    transitioned_at: new Date(),
    metadata
  });
  
  // 3. Log event to event_logs table (per EMA-40)
  await logEvent({
    event_name: stateToEventName(toState),
    correlation_id: taskSpecId,
    data: {
      from_state: fromState,
      to_state: toState,
      ...metadata
    }
  });
}
```

### 7.3 Correlation ID Convention

```
correlation_id = task_spec_id (when available)
              OR email_id (for intake events before task_spec exists)
```

This ensures the entire lifecycle of a task can be traced with a single ID.

---

## 8. Alpha Minimum vs Future Enhancements

### 8.1 Alpha Scope (This Spec)

| Feature | Status | Notes |
|---------|--------|-------|
| Event catalog (22 events) | ✅ Required | Covers all EMA-33 states |
| PostgreSQL storage | ✅ Required | Single table, simple schema |
| JSON data payload | ✅ Required | Flexible, queryable |
| Correlation ID | ✅ Required | Trace full task flow |
| Time-based indexes | ✅ Required | Fast recent queries |
| User-facing history view | ✅ Required | Materialized view, hourly refresh |
| Basic retention (30d hot) | ✅ Required | Manual cleanup OK |
| Debug queries | ✅ Required | SQL patterns documented |

### 8.2 Beta Enhancements (Deferred)

| Feature | EMA Source | Beta Priority |
|---------|------------|---------------|
| Tamper-proof chain (Merkle) | EMA-11 §3 | P2 |
| Ed25519 signatures | EMA-11 §3.2 | P2 |
| Blockchain anchoring | EMA-11 §4 | P3 |
| Real-time streaming (Kafka) | EMA-11 §5 | P2 |
| ClickHouse analytics | EMA-11 §5 | P2 |
| GDPR export endpoint | EMA-11 §6.1 | P1 |
| Compliance reports | EMA-11 §6.2 | P2 |
| Automated retention/archival | EMA-11 §5 | P2 |

### 8.3 GA Enhancements (Deferred)

| Feature | EMA Source | GA Priority |
|---------|------------|-------------|
| Cold storage (Glacier) | EMA-11 §5 | P2 |
| 7-year retention | EMA-11 §2 | P1 (if needed) |
| SOX/FINRA compliance | EMA-11 §6.3 | P1 (if needed) |
| Tamper detection alerts | EMA-11 §8 | P2 |
| Forensics API | EMA-11 §7 | P3 |

---

## 9. Implementation Checklist

### 9.1 Database Setup

```sql
-- Alpha event logging schema (complete)
-- Run these migrations before alpha launch

-- 1. Create event_logs table
CREATE TABLE event_logs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  event_id UUID NOT NULL UNIQUE,
  event_name VARCHAR(50) NOT NULL,
  event_category VARCHAR(20) NOT NULL,
  timestamp TIMESTAMPTZ NOT NULL,
  correlation_id UUID NOT NULL,
  email_id UUID,
  task_spec_id UUID,
  task_id UUID,
  service_name VARCHAR(30) NOT NULL,
  service_version VARCHAR(20) NOT NULL,
  environment VARCHAR(20) NOT NULL DEFAULT 'alpha',
  data JSONB NOT NULL,
  log_type VARCHAR(15) NOT NULL DEFAULT 'operational',
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 2. Create indexes
CREATE INDEX idx_events_correlation ON event_logs (correlation_id, timestamp);
CREATE INDEX idx_events_time_category ON event_logs (timestamp DESC, event_category);
CREATE INDEX idx_events_name ON event_logs (event_name, timestamp DESC);
CREATE INDEX idx_events_task ON event_logs (task_id, timestamp) WHERE task_id IS NOT NULL;
CREATE INDEX idx_events_failed ON event_logs (event_name, timestamp DESC) 
  WHERE event_name LIKE '%failed%';

-- 3. Create user history view (materialized)
CREATE MATERIALIZED VIEW user_task_history AS
-- (see section 4.3 for full definition)
SELECT /* ... */;

-- 4. Refresh function
CREATE OR REPLACE FUNCTION refresh_user_task_history() 
RETURNS void AS $$
BEGIN
  REFRESH MATERIALIZED VIEW CONCURRENTLY user_task_history;
END;
$$ LANGUAGE plpgsql;
```

### 9.2 Application Code

1. **Create event logger module**: `src/lib/event-logger.ts`
2. **Add logging calls** to each state transition (see 7.2)
3. **Instrument services**: Gateway, Extractor, Router, Executor, Sender
4. **Add correlation_id** to request context (pass through entire flow)

### 9.3 Validation

Before alpha launch, verify:

- [ ] All 22 events logged correctly in happy path
- [ ] Failure events include error details
- [ ] Correlation IDs link full task flow
- [ ] User history view shows completed tasks
- [ ] Debug queries return expected results
- [ ] No PII leaks in user-facing history

---

## 10. Definition of Done

✅ Engineering can instrument alpha flow without logging blind spots  
✅ Every EMA-33 state transition maps to exactly one event  
✅ User-facing history provides task status without exposing internals  
✅ Ops can debug any failure with correlation_id trace  
✅ Storage requirements fit within PostgreSQL (no additional infra)  
✅ Future enhancements (tamper-proofing, compliance) have clear path  

---

*Event logging spec approved for alpha implementation.*  
*CTO | EmailGPT | 2026-05-01*
