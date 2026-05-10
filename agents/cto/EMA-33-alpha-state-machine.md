# EMA-33: Alpha Execution State Machine

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-01  
**Owner:** CTO  
**Source PRDs:** EMA-29, EMA-17, EMA-18, EMA-PRD-03

---

## 1. Executive Summary

This document defines the **canonical execution state machine** for EmailGPT Alpha, from email intake to task completion. It consolidates EMA-17 (Gateway), EMA-18 (Executor), EMA-PRD-03 (Routing), and EMA-29 (Alpha Cut) into one lifecycle model that both engineering and ops can reference.

**Alpha Scope:**
- First-party AI execution only (no partners, no humans)
- Fixed pricing ($0.00 during alpha)
- No clarification loop (proceed with best-effort)
- No disputes, refunds, or real payments
- 4 approved task families: `email_draft`, `research_quick`, `writing_assist`, `summarization`

---

## 2. State Machine Diagram (Mermaid)

```mermaid
stateDiagram-v2
    [*] --> EMAIL_RECEIVED: Inbound email

    %% Intake Phase
    EMAIL_RECEIVED --> PARSING: System processes
    PARSING --> PARSED: Extraction complete
    PARSING --> PARSE_FAILED: LLM error / timeout

    %% Validation Phase
    PARSED --> VALIDATING: Check task family
    VALIDATING --> QUOTE_READY: Valid task family
    VALIDATING --> REJECTED: Unknown/unsupported family
    VALIDATING --> NEEDS_CLARIFICATION: Low confidence (Beta)

    %% Clarification (Deferred - stub state for beta)
    NEEDS_CLARIFICATION --> CLARIFICATION_SENT: Send questions
    CLARIFICATION_SENT --> AWAITING_CLARIFICATION: Wait for reply
    AWAITING_CLARIFICATION --> PARSED: Reply received
    AWAITING_CLARIFICATION --> CLARIFICATION_TIMEOUT: 48h expired

    %% Quoting Phase (Alpha: auto-quote)
    QUOTE_READY --> QUOTED: Generate fixed quote
    QUOTED --> QUOTE_ACCEPTED: Auto-accept (alpha)

    %% Routing Phase (Alpha: first-party only)
    QUOTE_ACCEPTED --> ROUTING: Evaluate executors
    ROUTING --> QUEUED: Route to AI executor
    ROUTING --> NO_EXECUTOR: No eligible executor

    %% Execution Phase
    QUEUED --> EXECUTING: Worker picks up task
    EXECUTING --> VERIFYING: Execution complete
    EXECUTING --> EXECUTION_ERROR: Runtime error
    EXECUTING --> EXECUTION_TIMEOUT: Hard timeout hit

    %% Verification Phase
    VERIFYING --> COMPLETED: Output acceptable
    VERIFYING --> REVISION_NEEDED: Quality check failed

    REVISION_NEEDED --> EXECUTING: Retry execution
    
    %% Completion Phase
    COMPLETED --> NOTIFYING: Send completion email
    NOTIFYING --> DELIVERED: Email sent
    NOTIFYING --> DELIVERY_FAILED: SMTP error

    %% Terminal States
    DELIVERED --> [*]: Success
    
    PARSE_FAILED --> ERROR_NOTIFIED: Notify user
    REJECTED --> ERROR_NOTIFIED: Notify user
    NO_EXECUTOR --> ERROR_NOTIFIED: Notify user
    EXECUTION_ERROR --> RETRY_QUEUED: Auto-retry (max 3)
    EXECUTION_TIMEOUT --> RETRY_QUEUED: Auto-retry (max 3)
    RETRY_QUEUED --> QUEUED: Back to queue
    RETRY_QUEUED --> FAILED: Max retries exceeded
    
    FAILED --> ERROR_NOTIFIED: Notify user
    CLARIFICATION_TIMEOUT --> ERROR_NOTIFIED: Notify user
    DELIVERY_FAILED --> OPS_ESCALATION: Manual intervention
    
    ERROR_NOTIFIED --> [*]: Closed
    OPS_ESCALATION --> [*]: Manual resolution
```

---

## 3. ASCII State Diagram (Alternative)

```
                                    ┌─────────────────────────────────────────────────────────────────────┐
                                    │                     ALPHA STATE MACHINE                              │
                                    └─────────────────────────────────────────────────────────────────────┘

    ┌─────────────┐                                                                                          
    │   INBOUND   │                                                                                          
    │   EMAIL     │                                                                                          
    └──────┬──────┘                                                                                          
           │                                                                                                  
           ▼                                                                                                  
    ┌─────────────┐     ┌─────────────┐                                                                      
    │   EMAIL     │────►│   PARSING   │                                                                      
    │  RECEIVED   │     │             │                                                                      
    └─────────────┘     └──────┬──────┘                                                                      
                               │                                                                              
                   ┌───────────┴───────────┐                                                                 
                   │                       │                                                                  
                   ▼                       ▼                                                                  
            ┌─────────────┐         ┌─────────────┐                                                          
            │   PARSED    │         │ PARSE_FAILED│───────┐                                                  
            │             │         │             │       │                                                  
            └──────┬──────┘         └─────────────┘       │                                                  
                   │                                       │                                                  
                   ▼                                       │                                                  
            ┌─────────────┐                               │                                                  
            │  VALIDATING │                               │                                                  
            │             │                               │                                                  
            └──────┬──────┘                               │                                                  
                   │                                       │                                                  
       ┌───────────┼───────────┐                          │                                                  
       │           │           │                          │                                                  
       ▼           ▼           ▼                          │                                                  
┌──────────┐ ┌──────────┐ ┌──────────┐                   │                                                  
│ REJECTED │ │ QUOTE_   │ │ NEEDS_   │◄───────┐         │                                                  
│          │ │ READY    │ │ CLARIF.  │        │         │                                                  
└────┬─────┘ └────┬─────┘ └────┬─────┘        │         │                                                  
     │            │            │               │         │                                                  
     │            │            ▼               │         │                                                  
     │            │      ┌──────────┐         │         │                                                  
     │            │      │ AWAITING │         │         │                                                  
     │            │      │ CLARIF.  │─────────┘         │                                                  
     │            │      └────┬─────┘                   │                                                  
     │            │           │ (timeout)               │                                                  
     │            │           ▼                         │                                                  
     │            │      ┌──────────┐                   │                                                  
     │            │      │ CLARIF.  │                   │                                                  
     │            │      │ TIMEOUT  │───────────────────┼───┐                                              
     │            │      └──────────┘                   │   │                                              
     │            ▼                                     │   │                                              
     │     ┌─────────────┐                             │   │                                              
     │     │   QUOTED    │                             │   │                                              
     │     │   (Auto)    │                             │   │                                              
     │     └──────┬──────┘                             │   │                                              
     │            │                                     │   │                                              
     │            ▼                                     │   │                                              
     │     ┌─────────────┐                             │   │                                              
     │     │   QUOTE     │                             │   │                                              
     │     │  ACCEPTED   │                             │   │                                              
     │     └──────┬──────┘                             │   │                                              
     │            │                                     │   │                                              
     │            ▼                                     │   │                                              
     │     ┌─────────────┐     ┌─────────────┐        │   │                                              
     │     │   ROUTING   │────►│ NO_EXECUTOR │────────┼───┤                                              
     │     │             │     │             │        │   │                                              
     │     └──────┬──────┘     └─────────────┘        │   │                                              
     │            │                                     │   │                                              
     │            ▼                                     │   │                                              
     │     ┌─────────────┐     ┌─────────────┐        │   │                                              
     │     │   QUEUED    │◄────│ RETRY_QUEUED│        │   │                                              
     │     │             │     │             │        │   │                                              
     │     └──────┬──────┘     └──────┬──────┘        │   │                                              
     │            │                   │                │   │                                              
     │            ▼                   │                │   │                                              
     │     ┌─────────────┐           │                │   │                                              
     │     │  EXECUTING  │───────────┼────────────┐   │   │                                              
     │     │             │           │            │   │   │                                              
     │     └──────┬──────┘           │            │   │   │                                              
     │            │                   │            │   │   │                                              
     │    ┌───────┴───────┐          │            │   │   │                                              
     │    │               │          │            │   │   │                                              
     │    ▼               ▼          │            │   │   │                                              
     │ ┌───────┐     ┌─────────────┐ │            │   │   │                                              
     │ │ EXEC_ │     │ EXEC_       │ │            │   │   │                                              
     │ │ ERROR │     │ TIMEOUT     │─┘            │   │   │                                              
     │ └───┬───┘     └──────┬──────┘              │   │   │                                              
     │     │                │ (retry < 3)         │   │   │                                              
     │     └───────┬────────┘                     │   │   │                                              
     │             │                              │   │   │                                              
     │             ▼                              │   │   │                                              
     │      ┌─────────────┐                       │   │   │                                              
     │      │   FAILED    │──────────────────────►│   │   │                                              
     │      │ (max retry) │                       │   │   │                                              
     │      └─────────────┘                       │   │   │                                              
     │                                            │   │   │                                              
     │            │ (success)                     │   │   │                                              
     │            ▼                               │   │   │                                              
     │     ┌─────────────┐                        │   │   │                                              
     │     │  VERIFYING  │                        │   │   │                                              
     │     │             │                        │   │   │                                              
     │     └──────┬──────┘                        │   │   │                                              
     │            │                               │   │   │                                              
     │    ┌───────┴───────┐                       │   │   │                                              
     │    │               │                       │   │   │                                              
     │    ▼               ▼                       │   │   │                                              
     │ ┌─────────┐  ┌───────────┐                │   │   │                                              
     │ │COMPLETED│  │ REVISION  │───► (back to   │   │   │                                              
     │ │         │  │ _NEEDED   │    EXECUTING)  │   │   │                                              
     │ └────┬────┘  └───────────┘                │   │   │                                              
     │      │                                     │   │   │                                              
     │      ▼                                     │   │   │                                              
     │ ┌─────────────┐                           │   │   │                                              
     │ │  NOTIFYING  │                           │   │   │                                              
     │ │  (email)    │                           │   │   │                                              
     │ └──────┬──────┘                           │   │   │                                              
     │        │                                   │   │   │                                              
     │    ┌───┴───┐                              │   │   │                                              
     │    │       │                              │   │   │                                              
     │    ▼       ▼                              ▼   ▼   ▼                                              
┌────┴────────────────────────────────────────────────────────────────────────────────────────┐        
│                                    TERMINAL STATES                                           │        
│                                                                                              │        
│   ┌──────────┐    ┌──────────────┐    ┌───────────────┐    ┌──────────────────────────┐   │        
│   │ DELIVERED│    │ DELIVERY_    │    │ ERROR_        │    │ OPS_ESCALATION           │   │        
│   │ (SUCCESS)│    │ FAILED       │───►│ NOTIFIED      │    │ (Manual)                 │   │        
│   └──────────┘    └──────────────┘    └───────────────┘    └──────────────────────────┘   │        
│                                                                                              │        
└──────────────────────────────────────────────────────────────────────────────────────────────┘        
```

---

## 4. State Transition Table

| From State | Event | To State | Owner | Action | Alpha Automation |
|------------|-------|----------|-------|--------|------------------|
| `[START]` | `email.received` | `EMAIL_RECEIVED` | System | Store raw email | ✅ Auto |
| `EMAIL_RECEIVED` | `processing.start` | `PARSING` | System | Begin LLM extraction | ✅ Auto |
| `PARSING` | `extraction.complete` | `PARSED` | System | Store TaskSpec | ✅ Auto |
| `PARSING` | `extraction.error` | `PARSE_FAILED` | System | Log error | ✅ Auto |
| `PARSING` | `extraction.timeout` | `PARSE_FAILED` | System | Log timeout | ✅ Auto |
| `PARSED` | `validation.start` | `VALIDATING` | System | Check task family | ✅ Auto |
| `VALIDATING` | `family.approved` | `QUOTE_READY` | System | Mark quoting ready | ✅ Auto |
| `VALIDATING` | `family.unknown` | `REJECTED` | System | Mark rejected | ✅ Auto |
| `VALIDATING` | `confidence.low` | `NEEDS_CLARIFICATION` | System | *(Beta only)* | ❌ Deferred |
| `NEEDS_CLARIFICATION` | `clarification.sent` | `AWAITING_CLARIFICATION` | System | *(Beta only)* | ❌ Deferred |
| `AWAITING_CLARIFICATION` | `response.received` | `PARSED` | System | *(Beta only)* | ❌ Deferred |
| `AWAITING_CLARIFICATION` | `timeout.48h` | `CLARIFICATION_TIMEOUT` | System | *(Beta only)* | ❌ Deferred |
| `QUOTE_READY` | `quote.generate` | `QUOTED` | System | Fixed $0.00 quote | ✅ Auto |
| `QUOTED` | `quote.auto_accept` | `QUOTE_ACCEPTED` | System | Auto-accept (alpha) | ✅ Auto |
| `QUOTE_ACCEPTED` | `routing.evaluate` | `ROUTING` | System | Find executor | ✅ Auto |
| `ROUTING` | `executor.found` | `QUEUED` | System | Add to task queue | ✅ Auto |
| `ROUTING` | `executor.none` | `NO_EXECUTOR` | System | No eligible executor | ✅ Auto |
| `QUEUED` | `worker.pick` | `EXECUTING` | System | Begin execution | ✅ Auto |
| `EXECUTING` | `execution.complete` | `VERIFYING` | System | Quality check | ✅ Auto |
| `EXECUTING` | `execution.error` | `EXECUTION_ERROR` | System | Log error | ✅ Auto |
| `EXECUTING` | `timeout.hard` | `EXECUTION_TIMEOUT` | System | Kill process | ✅ Auto |
| `VERIFYING` | `quality.pass` | `COMPLETED` | System | Mark complete | ✅ Auto |
| `VERIFYING` | `quality.fail` | `REVISION_NEEDED` | System | Re-execute | ✅ Auto |
| `REVISION_NEEDED` | `retry.execute` | `EXECUTING` | System | Retry with feedback | ✅ Auto |
| `COMPLETED` | `notify.send` | `NOTIFYING` | System | Compose email | ✅ Auto |
| `NOTIFYING` | `email.sent` | `DELIVERED` | System | Update status | ✅ Auto |
| `NOTIFYING` | `email.failed` | `DELIVERY_FAILED` | System | Log failure | ✅ Auto |
| `EXECUTION_ERROR` | `retry.queue` | `RETRY_QUEUED` | System | Increment retry count | ✅ Auto |
| `EXECUTION_TIMEOUT` | `retry.queue` | `RETRY_QUEUED` | System | Increment retry count | ✅ Auto |
| `RETRY_QUEUED` | `retry.limit_ok` | `QUEUED` | System | Re-queue task | ✅ Auto |
| `RETRY_QUEUED` | `retry.max_exceeded` | `FAILED` | System | Mark failed | ✅ Auto |
| `PARSE_FAILED` | `error.notify` | `ERROR_NOTIFIED` | System | Send error email | ✅ Auto |
| `REJECTED` | `error.notify` | `ERROR_NOTIFIED` | System | Send rejection email | ✅ Auto |
| `NO_EXECUTOR` | `error.notify` | `ERROR_NOTIFIED` | System | Send error email | ✅ Auto |
| `FAILED` | `error.notify` | `ERROR_NOTIFIED` | System | Send failure email | ✅ Auto |
| `CLARIFICATION_TIMEOUT` | `error.notify` | `ERROR_NOTIFIED` | System | Send timeout email | ❌ Deferred |
| `DELIVERY_FAILED` | `ops.escalate` | `OPS_ESCALATION` | Ops | Manual intervention | ⚠️ Manual |

---

## 5. State Definitions

### 5.1 Intake Phase

| State | Description | Entry Action | Exit Action | Owner |
|-------|-------------|--------------|-------------|-------|
| `EMAIL_RECEIVED` | Inbound email accepted by gateway | Store in `inbound_emails` table, assign UUID | Emit `email.received` event | System |
| `PARSING` | LLM extracting task specification | Call spec extraction service | Emit parsing result | System |
| `PARSED` | Valid TaskSpec created | Store in `task_specs` table | Ready for validation | System |
| `PARSE_FAILED` | Extraction failed (LLM error, timeout) | Log error details | Trigger error notification | System |

### 5.2 Validation Phase

| State | Description | Entry Action | Exit Action | Owner |
|-------|-------------|--------------|-------------|-------|
| `VALIDATING` | Checking task family eligibility | Load task family rules | Emit validation result | System |
| `REJECTED` | Task family not supported in alpha | Store rejection reason | Trigger error notification | System |
| `QUOTE_READY` | Task validated, ready for quoting | Set `quoting_ready = true` | Trigger quote generation | System |

### 5.3 Clarification Phase (Beta)

| State | Description | Entry Action | Exit Action | Owner |
|-------|-------------|--------------|-------------|-------|
| `NEEDS_CLARIFICATION` | Low confidence parse, questions needed | Generate clarification questions | — | System |
| `AWAITING_CLARIFICATION` | Waiting for user reply | Send clarification email, set 48h timeout | — | User |
| `CLARIFICATION_TIMEOUT` | User didn't respond in 48h | Cancel clarification | Trigger error notification | System |

> **Alpha Note:** Clarification loop is deferred. In alpha, low-confidence parses proceed with best-effort or reject if `parseConfidence < 0.50`.

### 5.4 Quoting Phase

| State | Description | Entry Action | Exit Action | Owner |
|-------|-------------|--------------|-------------|-------|
| `QUOTED` | Quote generated (fixed $0.00 in alpha) | Create quote record | Auto-accept in alpha | System |
| `QUOTE_ACCEPTED` | User accepted quote (auto in alpha) | Mark quote accepted | Trigger routing | System |

> **Alpha Note:** No user quote selection. Fixed pricing, auto-acceptance.

### 5.5 Routing Phase

| State | Description | Entry Action | Exit Action | Owner |
|-------|-------------|--------------|-------------|-------|
| `ROUTING` | Evaluating executor eligibility | Run routing decision tree | Emit routing decision | System |
| `QUEUED` | Task in executor queue | Insert into `task_executions`, set `status = queued` | Wait for worker | System |
| `NO_EXECUTOR` | No eligible executor found | Log routing failure | Trigger error notification | System |

> **Alpha Note:** First-party AI only. Always routes to internal executor unless task family is unknown.

### 5.6 Execution Phase

| State | Description | Entry Action | Exit Action | Owner |
|-------|-------------|--------------|-------------|-------|
| `EXECUTING` | AI executor processing task | Set `started_at`, invoke LLM | Store result or error | System |
| `EXECUTION_ERROR` | Runtime error during execution | Log error, increment `error_count` | Evaluate retry | System |
| `EXECUTION_TIMEOUT` | Task exceeded hard timeout | Kill execution, log timeout | Evaluate retry | System |
| `RETRY_QUEUED` | Waiting to retry after failure | Increment `retry_count`, check limit | Re-queue or fail | System |
| `VERIFYING` | Quality check on output | Run validation rules | Pass or revision | System |
| `REVISION_NEEDED` | Output failed quality check | Prepare revision prompt | Re-execute | System |

**Timeouts:**

| Task Family | Soft Timeout | Hard Timeout | Max Retries |
|-------------|--------------|--------------|-------------|
| `email_draft` | 60s | 120s | 3 |
| `research_quick` | 180s | 300s | 3 |
| `writing_assist` | 180s | 300s | 3 |
| `summarization` | 120s | 180s | 3 |

### 5.7 Completion Phase

| State | Description | Entry Action | Exit Action | Owner |
|-------|-------------|--------------|-------------|-------|
| `COMPLETED` | Task execution successful | Set `completed_at`, store result | Trigger notification | System |
| `NOTIFYING` | Composing completion email | Build email with deliverable | Send via SMTP | System |
| `DELIVERED` | Completion email sent successfully | Log `sent_at`, update status | **Terminal** | System |
| `DELIVERY_FAILED` | SMTP error sending completion | Log delivery error | Escalate to ops | System |

### 5.8 Failure/Terminal States

| State | Description | Entry Action | Exit Action | Owner |
|-------|-------------|--------------|-------------|-------|
| `FAILED` | Unrecoverable failure (max retries) | Set `status = failed` | Trigger error notification | System |
| `ERROR_NOTIFIED` | User notified of failure | Send error email, close task | **Terminal** | System |
| `OPS_ESCALATION` | Requires manual intervention | Create ops ticket | **Terminal (manual)** | Ops |

---

## 6. System Events & Triggers

### 6.1 Event Catalog

| Event | Source | Trigger | Payload |
|-------|--------|---------|---------|
| `gateway.email.received` | Email Gateway | Webhook from email provider | `{emailId, from, subject, routingToken}` |
| `spec.extraction.started` | Spec Extractor | Processing begins | `{taskSpecId, emailId}` |
| `spec.extraction.completed` | Spec Extractor | LLM returns result | `{taskSpecId, parseConfidence, taskFamily}` |
| `spec.extraction.failed` | Spec Extractor | LLM error/timeout | `{taskSpecId, error, retryable}` |
| `spec.ready_for_quote` | Validation | Task family approved | `{taskSpecId, taskFamily, requesterId}` |
| `quote.generated` | Quote Service | Fixed quote created | `{quoteId, taskSpecId, price, currency}` |
| `quote.accepted` | Quote Service | Auto-accepted (alpha) | `{quoteId, taskSpecId}` |
| `routing.evaluated` | Router | Decision made | `{routingId, taskSpecId, executorType, executorId}` |
| `task.queued` | Executor | Task in queue | `{taskId, executorId, queuePosition}` |
| `task.started` | Executor | Worker picked up | `{taskId, workerId, startedAt}` |
| `task.progress` | Executor | Progress update | `{taskId, progress, message}` |
| `task.completed` | Executor | Execution success | `{taskId, resultId, deliverables}` |
| `task.failed` | Executor | Execution failed | `{taskId, error, retryable}` |
| `notification.sent` | Email Sender | Completion email delivered | `{emailId, taskId, sentAt}` |
| `notification.failed` | Email Sender | SMTP error | `{emailId, taskId, error}` |

### 6.2 Event Flow Diagram

```
┌────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌────────────┐
│   EMAIL    │───►│    SPEC     │───►│   ROUTER    │───►│  EXECUTOR   │───►│   EMAIL    │
│  GATEWAY   │    │  EXTRACTOR  │    │             │    │             │    │   SENDER   │
└────────────┘    └─────────────┘    └─────────────┘    └─────────────┘    └────────────┘
      │                 │                  │                  │                 │
      ▼                 ▼                  ▼                  ▼                 ▼
  email.         spec.extraction.    routing.         task.queued       notification.
  received       completed           evaluated        task.started          sent
                                                      task.completed
```

---

## 7. Owner Handoffs

### 7.1 Owner Matrix

| State | Primary Owner | Backup Owner | Escalation Condition |
|-------|---------------|--------------|----------------------|
| `EMAIL_RECEIVED` → `VALIDATING` | System | System | — |
| `VALIDATING` → `QUOTE_READY` | System | System | — |
| `QUOTE_READY` → `QUOTE_ACCEPTED` | System (auto) | — | Beta: User selection |
| `QUOTE_ACCEPTED` → `QUEUED` | System | System | — |
| `QUEUED` → `COMPLETED` | System | System | — |
| `COMPLETED` → `DELIVERED` | System | System | — |
| `DELIVERY_FAILED` | **Ops** | Ops Lead | 4 hours no resolution |
| `*_FAILED` states | System (notify) | Ops | Repeated failures |

### 7.2 Handoff Triggers

**System → Ops:**
- Delivery failures (SMTP bounces, permanent failures)
- Repeated execution failures for same task family (circuit breaker)
- LLM provider outage (all tasks failing)
- Cost threshold exceeded (budget alert)

**System → User (Beta):**
- Low-confidence parse requiring clarification
- Quote selection for multiple options
- Acceptance of delivered work
- Dispute initiation

### 7.3 Alpha Escalation Paths

```
┌─────────────────────────────────────────────────────────────────┐
│                    ALPHA ESCALATION MATRIX                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Failure Type              │ First Response    │ Escalation     │
│  ─────────────────────────────────────────────────────────────  │
│  Parse failure             │ Auto-retry        │ Error email    │
│  Unknown task family       │ Reject email      │ None           │
│  Execution error           │ Retry (x3)        │ Error email    │
│  Execution timeout         │ Retry (x3)        │ Error email    │
│  Quality check fail        │ Revision (x1)     │ Accept anyway  │
│  Delivery failure          │ Retry (x3)        │ Ops ticket     │
│  LLM provider down         │ Queue + wait      │ Ops alert      │
│  Budget exceeded           │ Queue + wait      │ Ops alert      │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 8. Failure States & Recovery Paths

### 8.1 Failure Catalog

| Failure State | Cause | Recovery Path | Auto-Recovery? | Notification |
|---------------|-------|---------------|----------------|--------------|
| `PARSE_FAILED` | LLM error, malformed input | None (terminal) | No | Error email to user |
| `REJECTED` | Unsupported task family | None (terminal) | No | Rejection email |
| `NO_EXECUTOR` | Routing failed | None (terminal) | No | Error email |
| `EXECUTION_ERROR` | Runtime exception | Retry queue → re-execute | Yes (3x) | After max retry |
| `EXECUTION_TIMEOUT` | Hard timeout hit | Retry queue → re-execute | Yes (3x) | After max retry |
| `REVISION_NEEDED` | Quality check failed | Re-execute with feedback | Yes (1x) | None |
| `FAILED` | Max retries exceeded | None (terminal) | No | Failure email |
| `DELIVERY_FAILED` | SMTP error | Retry → ops escalation | Partial (3x) | Ops ticket |
| `CLARIFICATION_TIMEOUT` | User didn't respond | None (terminal) | No | Timeout email |

### 8.2 Retry Configuration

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
  
  revision:
    max_attempts: 1
    feedback_included: true
```

### 8.3 Circuit Breaker

```yaml
circuit_breaker:
  task_family_failures:
    threshold: 5              # failures in window
    window_seconds: 300       # 5 minute window
    open_duration_seconds: 60 # pause routing for 60s
    alert: ops_slack_channel
  
  llm_provider:
    threshold: 10
    window_seconds: 60
    open_duration_seconds: 120
    fallback: queue_and_wait
    alert: ops_pagerduty
```

---

## 9. Payout Timing & Holds

### 9.1 Alpha Payout Model

**Alpha has no real payments.** All tasks are priced at $0.00.

However, the state machine includes payout-related states for beta/GA preparation:

```
┌─────────────────────────────────────────────────────────────────┐
│                 PAYOUT STATE MACHINE (BETA/GA)                   │
│                                                                  │
│  COMPLETED                                                       │
│      │                                                           │
│      ▼                                                           │
│  ┌──────────────┐                                               │
│  │ PAYOUT_HOLD  │◄──── 24h acceptance window (user can dispute) │
│  │   (24h)      │                                               │
│  └──────┬───────┘                                               │
│         │                                                        │
│     ┌───┴───┐                                                   │
│     │       │                                                    │
│     ▼       ▼                                                    │
│  ┌──────┐ ┌──────────┐                                          │
│  │ACCEPT│ │ DISPUTED │                                          │
│  │(auto)│ │          │                                          │
│  └──┬───┘ └────┬─────┘                                          │
│     │          │                                                 │
│     ▼          ▼                                                 │
│  ┌─────────┐ ┌─────────────┐                                    │
│  │ PAYOUT  │ │ DISPUTE     │                                    │
│  │ RELEASE │ │ RESOLUTION  │                                    │
│  └─────────┘ └─────────────┘                                    │
│                    │                                             │
│        ┌───────────┴───────────┐                                │
│        │                       │                                 │
│        ▼                       ▼                                 │
│   ┌─────────┐            ┌──────────┐                           │
│   │ REFUND  │            │ PAYOUT   │                           │
│   │ (full/  │            │ RELEASE  │                           │
│   │ partial)│            └──────────┘                           │
│   └─────────┘                                                    │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 9.2 Beta/GA Payout Rules (Future)

| Event | Hold Period | Trigger | Owner |
|-------|-------------|---------|-------|
| Task completed | 24 hours | Completion email sent | System |
| User accepts | Immediate release | Explicit accept or 24h elapsed | User/System |
| User disputes | Indefinite | Dispute submitted | User |
| Dispute resolved: user wins | Refund issued | Resolution decision | Ops |
| Dispute resolved: provider wins | Payout released | Resolution decision | Ops |
| Partial dispute | Partial refund + partial payout | Resolution decision | Ops |

### 9.3 Alpha Stub (No-Op)

```typescript
// Alpha: payout states are no-ops
async function handlePayoutTransition(taskId: string): Promise<void> {
  // Alpha: no real payments, skip payout logic
  logger.info(`[ALPHA] Payout transition skipped for task ${taskId} - no payments in alpha`);
  return;
}
```

---

## 10. Alpha Automation vs Manual Ops

### 10.1 Automation Summary

| Phase | State Range | Alpha Automation | Manual Intervention |
|-------|-------------|------------------|---------------------|
| **Intake** | `EMAIL_RECEIVED` → `PARSED` | ✅ 100% automated | None |
| **Validation** | `VALIDATING` → `QUOTE_READY` | ✅ 100% automated | None |
| **Clarification** | `NEEDS_CLARIFICATION` → ... | ❌ Deferred to beta | N/A |
| **Quoting** | `QUOTE_READY` → `QUOTE_ACCEPTED` | ✅ 100% automated | None |
| **Routing** | `QUOTE_ACCEPTED` → `QUEUED` | ✅ 100% automated | None |
| **Execution** | `QUEUED` → `COMPLETED` | ✅ 100% automated | None |
| **Notification** | `COMPLETED` → `DELIVERED` | ✅ 100% automated | SMTP failures only |
| **Failure Handling** | `*_FAILED` → `ERROR_NOTIFIED` | ✅ Auto-notify | Ops reviews if repeated |
| **Payout** | N/A | ❌ Deferred (no payments) | N/A |
| **Disputes** | N/A | ❌ Deferred | N/A |

### 10.2 Manual Operations Runbook (Alpha)

**Ops responsibilities in alpha:**

1. **Monitor dashboard** for error rates, latency spikes
2. **Respond to alerts** from circuit breakers
3. **Handle SMTP failures** when auto-retry exhausted
4. **Review repeated failures** for same task family (potential bug)
5. **Budget monitoring** - LLM cost alerts
6. **User complaints** via support email (manual triage)

### 10.3 Future Automation (Beta/GA)

| Feature | Current State | Beta | GA |
|---------|---------------|------|-----|
| Clarification loop | Manual skip | Automated 2-round | Automated + ML |
| Quote selection | Auto-accept | User selection | User + smart defaults |
| Acceptance flow | None (implied) | 24h hold | Explicit accept |
| Dispute resolution | None | Manual ops | Semi-automated |
| Payout processing | None | Manual trigger | Automated |
| Partner routing | None | Manual onboarding | Self-service |

---

## 11. Database State Tracking

### 11.1 Task State Table

```sql
-- Task state tracking
CREATE TABLE task_state_log (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  task_spec_id UUID NOT NULL REFERENCES task_specs(id),
  
  from_state VARCHAR(50),
  to_state VARCHAR(50) NOT NULL,
  event VARCHAR(100) NOT NULL,
  
  owner VARCHAR(20) NOT NULL,     -- 'system', 'user', 'ops'
  
  metadata JSONB DEFAULT '{}',
  error_details TEXT,
  
  transitioned_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  
  INDEX idx_task_state_log_task (task_spec_id),
  INDEX idx_task_state_log_state (to_state),
  INDEX idx_task_state_log_time (transitioned_at)
);

-- Current task state view
CREATE VIEW v_current_task_state AS
SELECT DISTINCT ON (task_spec_id)
  task_spec_id,
  to_state as current_state,
  owner as current_owner,
  transitioned_at as state_since
FROM task_state_log
ORDER BY task_spec_id, transitioned_at DESC;
```

### 11.2 State Enum

```sql
CREATE TYPE task_state AS ENUM (
  -- Intake
  'email_received',
  'parsing',
  'parsed',
  'parse_failed',
  
  -- Validation
  'validating',
  'rejected',
  'quote_ready',
  
  -- Clarification (beta)
  'needs_clarification',
  'awaiting_clarification',
  'clarification_timeout',
  
  -- Quoting
  'quoted',
  'quote_accepted',
  
  -- Routing
  'routing',
  'queued',
  'no_executor',
  
  -- Execution
  'executing',
  'execution_error',
  'execution_timeout',
  'retry_queued',
  'verifying',
  'revision_needed',
  
  -- Completion
  'completed',
  'notifying',
  'delivered',
  'delivery_failed',
  
  -- Terminal
  'failed',
  'error_notified',
  'ops_escalation'
);
```

---

## 12. Monitoring & Alerting

### 12.1 Key Metrics

| Metric | Description | Alert Threshold |
|--------|-------------|-----------------|
| `state_transition_latency_ms` | Time between states | p99 > 5000ms |
| `tasks_in_state{state}` | Current count per state | `queued` > 100 |
| `state_transition_errors` | Failed transitions | > 0 |
| `terminal_state_rate{state}` | Rate of terminal states | `failed` > 5% |
| `retry_exhaustion_rate` | Tasks hitting max retry | > 2% |
| `execution_success_rate` | Successful completions | < 95% |
| `mean_time_to_delivery` | Email received → delivered | p99 > 5min |

### 12.2 Alert Rules

```yaml
groups:
  - name: state_machine_alerts
    rules:
      - alert: HighFailureRate
        expr: rate(terminal_state_rate{state="failed"}[5m]) > 0.05
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Task failure rate above 5%"
          
      - alert: ExecutionQueueBacklog
        expr: tasks_in_state{state="queued"} > 100
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "Execution queue backlog growing"
          
      - alert: OpsEscalationCreated
        expr: increase(state_transition_total{to_state="ops_escalation"}[5m]) > 0
        labels:
          severity: critical
        annotations:
          summary: "Task escalated to ops"
```

---

## 13. Appendix A: Alpha Happy Path Sequence

```
User                  Gateway          Extractor        Router          Executor         Sender
 │                       │                │               │                │               │
 │── Email ─────────────►│                │               │                │               │
 │                       │                │               │                │               │
 │                       │ EMAIL_RECEIVED │               │                │               │
 │                       │      │         │               │                │               │
 │                       │      ▼         │               │                │               │
 │                       │── PARSING ────►│               │                │               │
 │                       │                │ extract()     │                │               │
 │                       │                │      │        │                │               │
 │                       │                │      ▼        │                │               │
 │                       │◄─── PARSED ────│               │                │               │
 │                       │                │               │                │               │
 │                       │ VALIDATING     │               │                │               │
 │                       │      │         │               │                │               │
 │                       │      ▼         │               │                │               │
 │                       │ QUOTE_READY    │               │                │               │
 │                       │      │         │               │                │               │
 │                       │      ▼         │               │                │               │
 │                       │ QUOTED ($0)    │               │                │               │
 │                       │      │         │               │                │               │
 │                       │      ▼         │               │                │               │
 │                       │ QUOTE_ACCEPTED │               │                │               │
 │                       │      │         │               │                │               │
 │                       │      └─────────┼──── ROUTING ──►               │               │
 │                       │                │               │ evaluate()     │               │
 │                       │                │               │      │         │               │
 │                       │                │               │      ▼         │               │
 │                       │                │               │── QUEUED ─────►│               │
 │                       │                │               │                │ pick()        │
 │                       │                │               │                │      │        │
 │                       │                │               │                │      ▼        │
 │                       │                │               │                │ EXECUTING     │
 │                       │                │               │                │      │        │
 │                       │                │               │                │      ▼        │
 │                       │                │               │                │ VERIFYING     │
 │                       │                │               │                │      │        │
 │                       │                │               │                │      ▼        │
 │                       │                │               │◄── COMPLETED ──│               │
 │                       │                │               │                │               │
 │                       │                │               │─── NOTIFYING ──┼───────────────►
 │                       │                │               │                │               │
 │◄───────────────────── Completion Email ─────────────────────────────────────────────────│
 │                       │                │               │                │               │
 │                       │                │               │  DELIVERED     │               │
 │                       │                │               │                │               │
```

---

## 14. Appendix B: Failure Path Examples

### B.1 Parse Failure

```
Email → EMAIL_RECEIVED → PARSING → [LLM timeout] → PARSE_FAILED → ERROR_NOTIFIED
```

### B.2 Execution Retry Exhaustion

```
Email → ... → QUEUED → EXECUTING → [error] → EXECUTION_ERROR → 
RETRY_QUEUED → QUEUED → EXECUTING → [error] → EXECUTION_ERROR → 
RETRY_QUEUED → QUEUED → EXECUTING → [error] → EXECUTION_ERROR → 
RETRY_QUEUED → [max exceeded] → FAILED → ERROR_NOTIFIED
```

### B.3 Delivery Failure with Ops Escalation

```
Email → ... → COMPLETED → NOTIFYING → [SMTP error] → DELIVERY_FAILED →
[retry 1] → NOTIFYING → [SMTP error] → DELIVERY_FAILED →
[retry 2] → NOTIFYING → [SMTP error] → DELIVERY_FAILED →
[retry 3] → NOTIFYING → [SMTP error] → DELIVERY_FAILED →
[max exceeded] → OPS_ESCALATION
```

---

## 15. Definition of Done

✅ Engineering can trace any task through the state machine  
✅ Ops can identify intervention points and escalation triggers  
✅ Exception paths (failures, retries, timeouts) are explicit  
✅ Payout timing documented (N/A for alpha, stub for future)  
✅ Alpha automation vs manual ops clearly distinguished  
✅ Monitoring and alerting defined for state transitions  

---

*State machine approved for alpha implementation.*  
*CTO | EmailGPT | 2026-05-01*
