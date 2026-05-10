# EMA-45: Alpha Implementation Milestones & Event Ownership

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-01  
**Owner:** CTO  
**Source PRDs:** EMA-29 (Alpha Cut), EMA-33 (State Machine), EMA-40 (Event Logging)

---

## 1. Executive Summary

This document breaks the EmailGPT alpha into **8 implementation milestones** with clear scope, event ownership, surface delivery, dependencies, and acceptance criteria. It is designed to serve as an **engineering build tracker** for sequenced delivery.

**Alpha Timeline:** 8 weeks  
**Team Size:** 1-2 engineers  
**Philosophy:** Ship happy path first, add error handling, then polish

---

## 2. Milestone Overview

| Milestone | Name | Duration | Cumulative | Focus |
|-----------|------|----------|------------|-------|
| **M1** | Foundation & Intake | 1.5 weeks | Week 1-1.5 | Email reception + parsing |
| **M2** | Spec Extraction | 1.5 weeks | Week 1.5-3 | LLM extraction + TaskSpec |
| **M3** | Quote & Validation | 1 week | Week 3-4 | Task validation + auto-quote |
| **M4** | Routing | 0.5 weeks | Week 4-4.5 | First-party routing decision |
| **M5** | Execution | 1.5 weeks | Week 4.5-6 | AI executor + queue |
| **M6** | Acceptance & Delivery | 1 week | Week 6-7 | Completion email + threading |
| **M7** | Error Handling & Retry | 0.5 weeks | Week 7-7.5 | Retry logic, failure paths |
| **M8** | Polish & Deploy | 0.5 weeks | Week 7.5-8 | Monitoring, docs, launch |

---

## 3. Detailed Milestone Breakdown

---

### M1: Foundation & Intake

**Duration:** 1.5 weeks (Days 1-7)  
**Dependencies:** None (first milestone)  
**Team:** 1 engineer

#### Scope

| Component | Deliverable |
|-----------|-------------|
| **Email Gateway** | Webhook receiver for inbound emails (SendGrid/Postmark) |
| **Parser (Basic)** | Extract headers, body, routing token |
| **Database** | Core schema: `inbound_emails`, `event_logs` tables |
| **Token System** | Plus-addressed token generation (`assistant+task_XXX@emailgpt.io`) |

#### State Machine Coverage

```
[START] → EMAIL_RECEIVED → PARSING (partial)
```

| State | Transition | Implemented |
|-------|------------|-------------|
| `EMAIL_RECEIVED` | `email.received` trigger | ✅ M1 |
| `PARSING` | Begin extraction | ✅ M1 (setup only) |

#### Event Ownership

| Event | Owner | M1 Status |
|-------|-------|-----------|
| `email.received` | Gateway | ✅ Implemented |
| `email.parse_started` | Gateway | ✅ Implemented |

#### APIs/Surfaces Delivered

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/gateway/inbound/webhook` | POST | Receive inbound email from provider |

#### Acceptance Criteria

- [ ] Webhook receives email from SendGrid/Postmark
- [ ] Email stored in `inbound_emails` table with UUID
- [ ] Routing token parsed from plus-address
- [ ] `email.received` event logged with all required metadata
- [ ] Reply detection working (In-Reply-To header parsed)

#### Manual Ops Acceptable

| Operation | Why Manual OK |
|-----------|---------------|
| Email provider setup | One-time configuration |
| DNS/MX records | Infrastructure setup |

---

### M2: Spec Extraction

**Duration:** 1.5 weeks (Days 8-17)  
**Dependencies:** M1 (Email Gateway)  
**Team:** 1 engineer

#### Scope

| Component | Deliverable |
|-----------|-------------|
| **LLM Integration** | Claude/GPT-4 API integration |
| **Extraction Prompt** | Single-pass extraction prompt (Appendix B of EMA-29) |
| **TaskSpec Schema** | Structured spec with family, objective, deliverables |
| **Confidence Scoring** | Parse confidence 0.0-1.0 |
| **Database** | `task_specs` table |

#### State Machine Coverage

```
PARSING → PARSED
       → PARSE_FAILED
```

| State | Transition | Implemented |
|-------|------------|-------------|
| `PARSED` | Extraction complete | ✅ M2 |
| `PARSE_FAILED` | LLM error/timeout | ✅ M2 |

#### Event Ownership

| Event | Owner | M2 Status |
|-------|-------|-----------|
| `email.parse_completed` | Extractor | ✅ Implemented |
| `email.parse_failed` | Extractor | ✅ Implemented |

#### APIs/Surfaces Delivered

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/specs/extract` | POST | Trigger extraction for email |
| `/api/v1/specs/{specId}` | GET | Get task specification |

#### Acceptance Criteria

- [ ] LLM extracts objective, deliverables, constraints from email
- [ ] Task family classified: `email_draft`, `research_quick`, `writing_assist`, `summarization`, or `unknown`
- [ ] Confidence score reflects extraction quality
- [ ] TaskSpec persisted to database
- [ ] `parse_completed` event includes tokens, duration, model used
- [ ] `parse_failed` event includes error code and retry info

#### Manual Ops Acceptable

| Operation | Why Manual OK |
|-----------|---------------|
| Prompt tuning | Iterative improvement based on results |
| Model selection | May switch models based on cost/quality |

---

### M3: Quote & Validation

**Duration:** 1 week (Days 18-24)  
**Dependencies:** M2 (Spec Extraction)  
**Team:** 1 engineer

#### Scope

| Component | Deliverable |
|-----------|-------------|
| **Task Family Registry** | Hardcoded 4 approved families |
| **Validation Logic** | Check family eligibility |
| **Quote Generator** | Fixed $0.00 quote (alpha) |
| **Auto-Accept** | Automatic quote acceptance (no user selection) |

#### State Machine Coverage

```
PARSED → VALIDATING → QUOTE_READY → QUOTED → QUOTE_ACCEPTED
                   → REJECTED
```

| State | Transition | Implemented |
|-------|------------|-------------|
| `VALIDATING` | Check task family | ✅ M3 |
| `QUOTE_READY` | Family approved | ✅ M3 |
| `QUOTED` | Fixed quote generated | ✅ M3 |
| `QUOTE_ACCEPTED` | Auto-accept | ✅ M3 |
| `REJECTED` | Unknown family | ✅ M3 |

#### Event Ownership

| Event | Owner | M3 Status |
|-------|-------|-----------|
| `task.validated` | Router | ✅ Implemented |
| `task.rejected` | Router | ✅ Implemented |
| `quote.generated` | Router | ✅ Implemented |
| `quote.accepted` | Router | ✅ Implemented |

#### APIs/Surfaces Delivered

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/routing/evaluate` | POST | Get routing decision (includes validation + quote) |

#### Acceptance Criteria

- [ ] 4 task families hardcoded and recognized
- [ ] Unknown families rejected with clear message
- [ ] Low confidence (< 0.50) triggers rejection (no clarification loop)
- [ ] Quote generated with $0.00 price, USD currency
- [ ] Quote auto-accepted immediately
- [ ] All 4 events logged with correct metadata

#### Manual Ops Acceptable

| Operation | Why Manual OK |
|-----------|---------------|
| Adding task families | Schema change, not runtime config |
| Price changes | Alpha is free; beta may have pricing |

---

### M4: Routing

**Duration:** 0.5 weeks (Days 25-27)  
**Dependencies:** M3 (Quote & Validation)  
**Team:** 1 engineer

#### Scope

| Component | Deliverable |
|-----------|-------------|
| **Routing Decision** | Always route to first-party AI (no partners) |
| **Queue Insertion** | Task enters execution queue |
| **Database** | `task_executions` table |

#### State Machine Coverage

```
QUOTE_ACCEPTED → ROUTING → QUEUED
                        → NO_EXECUTOR
```

| State | Transition | Implemented |
|-------|------------|-------------|
| `ROUTING` | Evaluate executors | ✅ M4 |
| `QUEUED` | Route to AI executor | ✅ M4 |
| `NO_EXECUTOR` | No eligible executor | ✅ M4 |

#### Event Ownership

| Event | Owner | M4 Status |
|-------|-------|-----------|
| `routing.evaluated` | Router | ✅ Implemented |
| `routing.no_executor` | Router | ✅ Implemented |
| `task.queued` | Executor | ✅ Implemented |

#### APIs/Surfaces Delivered

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/routing/{routingId}/status` | GET | Get execution status |

#### Acceptance Criteria

- [ ] All approved task families route to first-party AI
- [ ] Task execution record created with `status = queued`
- [ ] Queue position tracked
- [ ] `routing.evaluated` event includes executor type/ID
- [ ] `task.queued` event includes queue position

#### Manual Ops Acceptable

| Operation | Why Manual OK |
|-----------|---------------|
| None | Routing is fully automated in alpha |

---

### M5: Execution

**Duration:** 1.5 weeks (Days 28-38)  
**Dependencies:** M4 (Routing)  
**Team:** 1 engineer

#### Scope

| Component | Deliverable |
|-----------|-------------|
| **Task Queue** | PostgreSQL-based queue with `FOR UPDATE SKIP LOCKED` |
| **Worker Process** | Picks tasks from queue, executes with LLM |
| **LLM Executor** | Execute task using GPT-4/Claude |
| **Timeout Handling** | Soft and hard timeouts per task family |
| **Quality Check** | Basic output validation (length, format) |
| **Result Storage** | Store result text and metadata |

#### State Machine Coverage

```
QUEUED → EXECUTING → VERIFYING → COMPLETED
                  → EXECUTION_ERROR
                  → EXECUTION_TIMEOUT
                  
VERIFYING → REVISION_NEEDED → EXECUTING (retry)
```

| State | Transition | Implemented |
|-------|------------|-------------|
| `EXECUTING` | Worker picks up task | ✅ M5 |
| `EXECUTION_ERROR` | Runtime error | ✅ M5 |
| `EXECUTION_TIMEOUT` | Hard timeout hit | ✅ M5 |
| `VERIFYING` | Quality check | ✅ M5 |
| `COMPLETED` | Output acceptable | ✅ M5 |
| `REVISION_NEEDED` | Quality check failed | ✅ M5 |

#### Event Ownership

| Event | Owner | M5 Status |
|-------|-------|-----------|
| `task.started` | Executor | ✅ Implemented |
| `task.progress` | Executor | ✅ Implemented |
| `task.completed` | Executor | ✅ Implemented |
| `task.failed` | Executor | ✅ Implemented |
| `verification.passed` | Executor | ✅ Implemented |
| `verification.failed` | Executor | ✅ Implemented |

#### APIs/Surfaces Delivered

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/tasks/{taskId}` | GET | Get task status |
| `/api/v1/tasks/{taskId}/result` | GET | Get task deliverable |

#### Timeout Configuration (from EMA-33)

| Task Family | Soft Timeout | Hard Timeout | Max Retries |
|-------------|--------------|--------------|-------------|
| `email_draft` | 60s | 120s | 3 |
| `research_quick` | 180s | 300s | 3 |
| `writing_assist` | 180s | 300s | 3 |
| `summarization` | 120s | 180s | 3 |

#### Acceptance Criteria

- [ ] Worker picks tasks from queue (FIFO)
- [ ] LLM generates result for all 4 task families
- [ ] Soft timeout logs warning, hard timeout kills execution
- [ ] Result stored with size, duration, token counts
- [ ] `task.started` includes queue wait time
- [ ] `task.completed` includes cost calculation
- [ ] Quality check validates output exists and meets minimum length

#### Manual Ops Acceptable

| Operation | Why Manual OK |
|-----------|---------------|
| LLM prompt tuning | Per-family optimization |
| Quality threshold adjustment | Learning from alpha results |

---

### M6: Acceptance & Delivery

**Duration:** 1 week (Days 39-45)  
**Dependencies:** M5 (Execution)  
**Team:** 1 engineer

#### Scope

| Component | Deliverable |
|-----------|-------------|
| **Email Composer** | Build completion email with result |
| **SMTP Sender** | SendGrid integration for outbound |
| **Threading** | In-Reply-To, References headers |
| **Payout Stub** | No-op payout transition (alpha has no payments) |
| **Database** | `outbound_emails` table |

#### State Machine Coverage

```
COMPLETED → NOTIFYING → DELIVERED
                     → DELIVERY_FAILED
```

| State | Transition | Implemented |
|-------|------------|-------------|
| `NOTIFYING` | Compose and send email | ✅ M6 |
| `DELIVERED` | Email sent successfully | ✅ M6 |
| `DELIVERY_FAILED` | SMTP error | ✅ M6 |

#### Event Ownership

| Event | Owner | M6 Status |
|-------|-------|-----------|
| `notification.queued` | Sender | ✅ Implemented |
| `notification.sent` | Sender | ✅ Implemented |
| `notification.failed` | Sender | ✅ Implemented |

#### APIs/Surfaces Delivered

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/v1/gateway/outbound` | POST | Queue outbound email |

#### Acceptance Criteria

- [ ] Completion email includes task result
- [ ] Email threads correctly (replies appear in same thread)
- [ ] Subject matches original request
- [ ] From address is `assistant@emailgpt.io`
- [ ] `notification.sent` includes SMTP message ID
- [ ] `notification.failed` includes error code
- [ ] Payout transitions are no-ops (logged but skipped)

#### Manual Ops Acceptable

| Operation | Why Manual OK |
|-----------|---------------|
| Email template changes | Design iteration |
| SendGrid configuration | One-time setup |

---

### M7: Error Handling & Retry

**Duration:** 0.5 weeks (Days 46-48)  
**Dependencies:** M1-M6 (all prior milestones)  
**Team:** 1 engineer

#### Scope

| Component | Deliverable |
|-----------|-------------|
| **Retry Logic** | Exponential backoff for execution and delivery |
| **Circuit Breaker** | Task family and LLM provider circuit breakers |
| **Ops Escalation** | Create ops tickets for unrecoverable failures |
| **Error Notifications** | Send error emails to users |

#### State Machine Coverage

```
EXECUTION_ERROR → RETRY_QUEUED → QUEUED (retry)
                              → FAILED (max exceeded)

FAILED → ERROR_NOTIFIED
DELIVERY_FAILED → OPS_ESCALATION
```

| State | Transition | Implemented |
|-------|------------|-------------|
| `RETRY_QUEUED` | Queue for retry | ✅ M7 |
| `FAILED` | Max retries exceeded | ✅ M7 |
| `ERROR_NOTIFIED` | User notified of failure | ✅ M7 |
| `OPS_ESCALATION` | Manual intervention needed | ✅ M7 |

#### Event Ownership

| Event | Owner | M7 Status |
|-------|-------|-----------|
| `task.retry_queued` | Executor | ✅ Implemented |
| `ops.escalation_created` | System | ✅ Implemented |

#### Retry Configuration (from EMA-33)

```yaml
retry_policy:
  execution:
    max_attempts: 3
    backoff_base_ms: 1000
    backoff_multiplier: 2
    max_backoff_ms: 30000
  
  delivery:
    max_attempts: 3
    backoff_base_ms: 5000
    backoff_multiplier: 2
    max_backoff_ms: 60000
```

#### Acceptance Criteria

- [ ] Execution failures retry up to 3 times with exponential backoff
- [ ] Delivery failures retry up to 3 times
- [ ] Max retry exceeded → FAILED state
- [ ] User receives error email explaining failure
- [ ] Ops escalation created for delivery failures after max retry
- [ ] Circuit breaker opens after 5 failures in 5 minutes

#### Manual Ops Acceptable

| Operation | Why Manual OK |
|-----------|---------------|
| Ops escalation resolution | By design—requires human judgment |
| Circuit breaker reset | Manual override after investigation |

---

### M8: Polish & Deploy

**Duration:** 0.5 weeks (Days 49-52)  
**Dependencies:** M1-M7 (all prior milestones)  
**Team:** 1-2 engineers

#### Scope

| Component | Deliverable |
|-----------|-------------|
| **Monitoring** | Metrics dashboard (state counts, latencies, error rates) |
| **Alerting** | PagerDuty/Slack alerts for circuit breaker, high failure rate |
| **Documentation** | API docs, runbook |
| **Load Testing** | Validate 100 emails/hour target |
| **Staging Deploy** | Full system on staging environment |
| **Alpha Launch** | Production deployment |

#### No New State Transitions

M8 is infrastructure and deployment—no new state machine coverage.

#### Monitoring Metrics (from EMA-33 §12)

| Metric | Alert Threshold |
|--------|-----------------|
| `state_transition_latency_ms` | p99 > 5000ms |
| `tasks_in_state{state=queued}` | > 100 |
| `terminal_state_rate{state=failed}` | > 5% |
| `execution_success_rate` | < 95% |
| `mean_time_to_delivery` | p99 > 5min |

#### Acceptance Criteria

- [ ] Dashboard shows real-time task counts per state
- [ ] Alerts fire for high failure rate (> 5%)
- [ ] Alerts fire for queue backlog (> 100 tasks)
- [ ] API documentation complete for all 8 endpoints
- [ ] Runbook covers all ops escalation scenarios
- [ ] Load test passes: 100 emails/hour sustained
- [ ] P99 latency < 30 seconds (email to response)
- [ ] Staging environment stable for 24 hours
- [ ] Production deployment successful

#### Manual Ops Acceptable

| Operation | Why Manual OK |
|-----------|---------------|
| Deployment | Blue-green/canary by ops team |
| Alert tuning | Iterative based on alpha traffic |

---

## 4. Event Ownership Summary

### Events by Milestone

| Milestone | Events Delivered | Cumulative |
|-----------|------------------|------------|
| M1 | 2 | 2 |
| M2 | 2 | 4 |
| M3 | 4 | 8 |
| M4 | 3 | 11 |
| M5 | 6 | 17 |
| M6 | 3 | 20 |
| M7 | 2 | 22 |
| M8 | 0 (monitoring) | 22 |

### Complete Event-to-Milestone Map

| Event | Milestone | Service | User-Visible |
|-------|-----------|---------|--------------|
| `email.received` | M1 | Gateway | ❌ |
| `email.parse_started` | M1 | Gateway | ❌ |
| `email.parse_completed` | M2 | Extractor | ✅ |
| `email.parse_failed` | M2 | Extractor | ✅ |
| `task.validated` | M3 | Router | ❌ |
| `task.rejected` | M3 | Router | ✅ |
| `quote.generated` | M3 | Router | ✅ |
| `quote.accepted` | M3 | Router | ✅ |
| `routing.evaluated` | M4 | Router | ❌ |
| `routing.no_executor` | M4 | Router | ✅ |
| `task.queued` | M4 | Executor | ❌ |
| `task.started` | M5 | Executor | ✅ |
| `task.progress` | M5 | Executor | ❌ |
| `task.completed` | M5 | Executor | ✅ |
| `task.failed` | M5 | Executor | ✅ |
| `verification.passed` | M5 | Executor | ❌ |
| `verification.failed` | M5 | Executor | ❌ |
| `notification.queued` | M6 | Sender | ❌ |
| `notification.sent` | M6 | Sender | ✅ |
| `notification.failed` | M6 | Sender | ✅ |
| `task.retry_queued` | M7 | Executor | ❌ |
| `ops.escalation_created` | M7 | System | ✅ |

---

## 5. Surfaces/APIs by Milestone

### API Delivery Schedule

| Milestone | Endpoint | Method |
|-----------|----------|--------|
| **M1** | `/api/v1/gateway/inbound/webhook` | POST |
| **M2** | `/api/v1/specs/extract` | POST |
| **M2** | `/api/v1/specs/{specId}` | GET |
| **M3** | `/api/v1/routing/evaluate` | POST |
| **M4** | `/api/v1/routing/{routingId}/status` | GET |
| **M5** | `/api/v1/tasks/{taskId}` | GET |
| **M5** | `/api/v1/tasks/{taskId}/result` | GET |
| **M6** | `/api/v1/gateway/outbound` | POST |

**Total: 8 endpoints** (matches EMA-29 scope)

---

## 6. Dependencies Graph

```
M1 ──────────────────────────────────┐
 │                                    │
 ▼                                    │
M2 ──────────────────────────────┐   │
 │                                │   │
 ▼                                │   │
M3 ──────────────────────────┐   │   │
 │                            │   │   │
 ▼                            │   │   │
M4 ──────────────────────┐   │   │   │
 │                        │   │   │   │
 ▼                        │   │   │   │
M5 ──────────────────┐   │   │   │   │
 │                    │   │   │   │   │
 ▼                    │   │   │   │   │
M6 ──────────────┐   │   │   │   │   │
 │                │   │   │   │   │   │
 ▼                ▼   ▼   ▼   ▼   ▼   │
M7 ◄──────────────────────────────────┘
 │
 ▼
M8

Legend:
→ Sequential dependency (must complete before next)
◄─── M7 depends on all M1-M6 for error paths
```

### Critical Path

```
M1 → M2 → M3 → M4 → M5 → M6 → M7 → M8
```

**No parallel work possible** for the happy path—each milestone builds on the previous. Error handling (M7) can be partially developed in parallel but requires all error-producing states to exist.

---

## 7. Manual Operations Acceptable in Alpha

### Complete List

| Operation | Milestone | Reason | Beta/GA Automation |
|-----------|-----------|--------|-------------------|
| Email provider setup | M1 | One-time infrastructure | N/A |
| DNS/MX records | M1 | One-time infrastructure | N/A |
| LLM prompt tuning | M2, M5 | Iterative optimization | ML-based prompt selection |
| LLM model selection | M2 | Cost/quality tradeoffs | Automatic model routing |
| Task family additions | M3 | Schema change | Admin UI |
| Price changes | M3 | Alpha is free | Pricing engine |
| Quality threshold tuning | M5 | Learning from results | ML-based thresholds |
| Email template changes | M6 | Design iteration | Template editor |
| SendGrid configuration | M6 | One-time setup | N/A |
| Ops escalation resolution | M7 | Requires human judgment | Semi-automated in GA |
| Circuit breaker reset | M7 | Manual override | Automated recovery |
| Deployment | M8 | Blue-green by ops | CI/CD pipeline |
| Alert tuning | M8 | Iterative based on traffic | ML-based anomaly detection |

### Operations Runbook Topics (M8 Deliverable)

1. Handling SMTP delivery failures
2. Responding to circuit breaker alerts
3. Investigating parse failures
4. LLM provider outage procedures
5. Budget/cost alerts
6. User complaint triage

---

## 8. Effort Estimates

### By Milestone

| Milestone | Days | Engineers | Story Points | Risk |
|-----------|------|-----------|--------------|------|
| M1 | 7 | 1 | 8 | Low |
| M2 | 10 | 1 | 13 | Medium (LLM integration) |
| M3 | 7 | 1 | 5 | Low |
| M4 | 3 | 1 | 3 | Low |
| M5 | 10 | 1 | 13 | Medium (queue + timeouts) |
| M6 | 7 | 1 | 8 | Low |
| M7 | 3 | 1 | 5 | Medium (edge cases) |
| M8 | 4 | 1-2 | 5 | Low |
| **Total** | **51 days** | **1-2** | **60 points** | |

### Risk Factors

| Risk | Milestone | Impact | Mitigation |
|------|-----------|--------|------------|
| LLM extraction accuracy | M2 | Rework prompts | Budget 2 extra days |
| Email deliverability | M6 | Spam issues | Use established provider |
| Queue performance | M5 | Slow execution | Use `FOR UPDATE SKIP LOCKED` |
| Load testing failures | M8 | Launch delay | Optimize critical path |

---

## 9. Success Criteria by Milestone

### M1: Foundation & Intake ✅
- [ ] Email webhook receives and stores emails
- [ ] Routing token parsed correctly
- [ ] 2 events logged to `event_logs`

### M2: Spec Extraction ✅
- [ ] LLM extracts structured TaskSpec
- [ ] 4 task families recognized
- [ ] Confidence scoring functional
- [ ] 2 additional events logged

### M3: Quote & Validation ✅
- [ ] Valid families proceed to quote
- [ ] Invalid families rejected with notification
- [ ] Fixed $0.00 quote generated and auto-accepted
- [ ] 4 additional events logged

### M4: Routing ✅
- [ ] All tasks route to first-party AI
- [ ] Task enters execution queue
- [ ] 3 additional events logged

### M5: Execution ✅
- [ ] Worker picks tasks from queue
- [ ] LLM generates results for all 4 families
- [ ] Timeouts enforced
- [ ] 6 additional events logged

### M6: Acceptance & Delivery ✅
- [ ] Completion email sent with result
- [ ] Email threads correctly
- [ ] 3 additional events logged

### M7: Error Handling & Retry ✅
- [ ] Retry logic works with exponential backoff
- [ ] Circuit breakers open on repeated failures
- [ ] Error emails sent to users
- [ ] Ops escalation created when needed

### M8: Polish & Deploy ✅
- [ ] Monitoring dashboard operational
- [ ] Alerts configured and tested
- [ ] Load test passes (100 emails/hour)
- [ ] Production deployment successful

---

## 10. Build Tracker Format

### Import-Ready Table (CSV)

```csv
milestone,name,start_day,end_day,duration_days,dependencies,owner,status,events_delivered,apis_delivered
M1,Foundation & Intake,1,7,7,none,TBD,not_started,2,1
M2,Spec Extraction,8,17,10,M1,TBD,not_started,2,2
M3,Quote & Validation,18,24,7,M2,TBD,not_started,4,1
M4,Routing,25,27,3,M3,TBD,not_started,3,1
M5,Execution,28,38,10,M4,TBD,not_started,6,2
M6,Acceptance & Delivery,39,45,7,M5,TBD,not_started,3,1
M7,Error Handling & Retry,46,48,3,M1-M6,TBD,not_started,2,0
M8,Polish & Deploy,49,52,4,M1-M7,TBD,not_started,0,0
```

### Task Checklist (per Milestone)

```markdown
## M1: Foundation & Intake
- [ ] Email provider webhook setup
- [ ] Webhook receiver endpoint
- [ ] Email parser (headers, body)
- [ ] Plus-address token extraction
- [ ] Database schema (inbound_emails, event_logs)
- [ ] email.received event logging
- [ ] email.parse_started event logging
- [ ] Integration test: email received and stored

## M2: Spec Extraction
- [ ] LLM provider integration (Claude/GPT-4)
- [ ] Extraction prompt implementation
- [ ] TaskSpec schema and validation
- [ ] Task family classification
- [ ] Confidence scoring
- [ ] Database schema (task_specs)
- [ ] email.parse_completed event logging
- [ ] email.parse_failed event logging
- [ ] /api/v1/specs/extract endpoint
- [ ] /api/v1/specs/{specId} endpoint
- [ ] Integration test: email → TaskSpec

## M3: Quote & Validation
- [ ] Task family registry (4 families)
- [ ] Validation logic implementation
- [ ] Fixed quote generator
- [ ] Auto-accept logic
- [ ] task.validated event logging
- [ ] task.rejected event logging
- [ ] quote.generated event logging
- [ ] quote.accepted event logging
- [ ] /api/v1/routing/evaluate endpoint
- [ ] Integration test: TaskSpec → Quote accepted

## M4: Routing
- [ ] First-party routing decision
- [ ] Queue insertion logic
- [ ] Database schema (task_executions)
- [ ] routing.evaluated event logging
- [ ] routing.no_executor event logging
- [ ] task.queued event logging
- [ ] /api/v1/routing/{routingId}/status endpoint
- [ ] Integration test: Quote → Queued

## M5: Execution
- [ ] PostgreSQL queue with SKIP LOCKED
- [ ] Worker process implementation
- [ ] LLM executor for 4 task families
- [ ] Soft/hard timeout handling
- [ ] Basic quality check
- [ ] Result storage
- [ ] task.started event logging
- [ ] task.progress event logging
- [ ] task.completed event logging
- [ ] task.failed event logging
- [ ] verification.passed event logging
- [ ] verification.failed event logging
- [ ] /api/v1/tasks/{taskId} endpoint
- [ ] /api/v1/tasks/{taskId}/result endpoint
- [ ] Integration test: Queued → Completed

## M6: Acceptance & Delivery
- [ ] Email composer (result formatting)
- [ ] SendGrid SMTP integration
- [ ] Threading headers (In-Reply-To, References)
- [ ] Payout stub (no-op)
- [ ] Database schema (outbound_emails)
- [ ] notification.queued event logging
- [ ] notification.sent event logging
- [ ] notification.failed event logging
- [ ] /api/v1/gateway/outbound endpoint
- [ ] Integration test: Completed → Delivered

## M7: Error Handling & Retry
- [ ] Retry logic with exponential backoff
- [ ] Circuit breaker (task family)
- [ ] Circuit breaker (LLM provider)
- [ ] Ops escalation creation
- [ ] Error email templates
- [ ] task.retry_queued event logging
- [ ] ops.escalation_created event logging
- [ ] Integration test: Failure → Retry → Fail/Recover

## M8: Polish & Deploy
- [ ] Monitoring dashboard (Grafana/similar)
- [ ] Alert rules (PagerDuty/Slack)
- [ ] API documentation
- [ ] Operations runbook
- [ ] Load testing (100 emails/hour)
- [ ] Staging deployment
- [ ] 24-hour staging soak test
- [ ] Production deployment
- [ ] Alpha launch announcement
```

---

## 11. Definition of Done

✅ Alpha broken into 8 concrete, sequenced milestones  
✅ Each milestone has clear scope, events, APIs, and acceptance criteria  
✅ Event ownership mapped to specific milestones (22 events total)  
✅ Manual operations acceptable in alpha explicitly listed  
✅ Dependencies between milestones documented  
✅ Effort estimates provided with risk factors  
✅ Build tracker format ready for import  
✅ Engineering path from specs to implementation is concrete and sequenced  

---

*Milestone plan approved for alpha engineering.*  
*CTO | EmailGPT | 2026-05-01*
