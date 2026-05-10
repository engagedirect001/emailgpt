# Alpha Routing and Reputation Minimum Event Taxonomy

**Issue:** EMA-270  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-252-intake-task-spec-and-clarification-checklist.md`, `agents/cpo/EMA-264-reputation-alpha-minimum-event-and-score-spec.md`

---

## 1. Purpose

This document defines the minimum event taxonomy EmailGPT should implement in alpha to connect:
- intake and quote readiness decisions
- routing decisions
- manual review outcomes
- execution and retry outcomes
- user acceptance outcomes
- reputation and calibration capture

The goal is not a comprehensive event bus.
The goal is a small, stable event vocabulary that preserves decision truth without overbuilding.

---

## 2. Alpha Product Decision

### Alpha must capture
- when a request becomes quote-ready or not quote-ready
- when a quote is approved or declined for execution
- when a task is routed to an executor
- when manual review changes the task outcome
- when a task fails or is retried
- when the user accepts or rejects the delivered outcome
- enough linked metadata to support later routing and reputation analysis

### Alpha must not try to capture
- every UI click
- deep workflow internals
- highly granular routing score breakdowns
- speculative events that are not tied to real operational decisions

**Product stance:** record only the decisions that materially affect execution, trust, pricing, routing, or learning.

---

## 3. Event Taxonomy Overview

Use a single append-only event stream or equivalent audit table.

### Event families
1. **intake / quote readiness**
2. **quote decision**
3. **routing**
4. **execution**
5. **manual review**
6. **failure / retry**
7. **user acceptance**
8. **reputation / calibration**

---

## 4. Canonical Event Envelope

Every alpha event should use this minimum envelope.

```ts
interface AlphaEvent {
  eventId: string;
  eventName: string;
  occurredAt: string;

  taskId: string;
  taskFamily?: string;
  taskType?: string;

  actorType: 'system' | 'agent' | 'operator' | 'user';
  actorId?: string;

  relatedAgentId?: string;
  relatedUserId?: string;
  relatedExecutionId?: string;
  relatedPredictionId?: string;

  payload: Record<string, unknown>;
}
```

### Required alpha rule
Every event must be attributable to:
- one `taskId`
- one timestamp
- one actor type
- one stable event name

---

## 5. Exact Event Names, Trigger Conditions, and Required Fields

## A. Intake and quote-readiness events

### 1. `task.quote_readiness_evaluated`
**Trigger:** a task spec is evaluated for quote readiness after intake or clarification merge.

**Required fields:**
- `taskId`
- `taskFamily` if known
- `quoteReadiness` (`ready` | `not_ready` | `rejected`)
- `confidenceBand` (`low` | `medium` | `high`)
- `blockingUnknownCount`
- `clarificationStatus`

**Payload:**
```ts
{
  quoteReadiness: 'ready' | 'not_ready' | 'rejected';
  confidenceBand: 'low' | 'medium' | 'high';
  blockingUnknownCount: number;
  clarificationStatus: 'not_needed' | 'needed' | 'awaiting_response' | 'resolved' | 'timeout' | 'max_rounds_exceeded';
}
```

### 2. `task.clarification_requested`
**Trigger:** the system or operator sends a clarification round because the request is not quote-ready.

**Required fields:**
- `taskId`
- `clarificationRound`
- `questionCount`
- `reasonCategory`

**Payload:**
```ts
{
  clarificationRound: 1 | 2;
  questionCount: number;
  reasonCategory: 'objective' | 'deliverable' | 'scope' | 'constraint' | 'acceptance' | 'other';
}
```

### 3. `task.clarification_resolved`
**Trigger:** a clarification response is merged and the task moves forward.

**Required fields:**
- `taskId`
- `clarificationRound`
- `resolvedTo`

**Payload:**
```ts
{
  clarificationRound: 1 | 2;
  resolvedTo: 'ready' | 'not_ready' | 'rejected';
}
```

---

## B. Quote decision events

### 4. `quote.generated`
**Trigger:** an estimate or quote is prepared for the task.

**Required fields:**
- `taskId`
- `confidenceBand`
- `hasPriceRange`
- `hasDeadline`

**Payload:**
```ts
{
  confidenceBand: 'low' | 'medium' | 'high';
  hasPriceRange: boolean;
  hasDeadline: boolean;
}
```

### 5. `quote.approved`
**Trigger:** the user or operator approves proceeding on the quote.

**Required fields:**
- `taskId`
- `approvalSource`

**Payload:**
```ts
{
  approvalSource: 'user' | 'operator';
}
```

### 6. `quote.declined`
**Trigger:** the user declines or the opportunity does not proceed after quote.

**Required fields:**
- `taskId`
- `declineSource`
- `declineReason`

**Payload:**
```ts
{
  declineSource: 'user' | 'operator' | 'system';
  declineReason: 'price' | 'scope' | 'timing' | 'no_response' | 'other';
}
```

---

## C. Routing events

### 7. `task.routing_decision_made`
**Trigger:** a task is assigned to an executor, queue, or fallback path.

**Required fields:**
- `taskId`
- `selectedAgentId` or equivalent destination
- `routingMode`
- `routingReason`

**Payload:**
```ts
{
  selectedAgentId?: string;
  destinationType: 'agent' | 'human_queue' | 'partner' | 'operator_hold';
  routingMode: 'direct' | 'manual_override' | 'fallback';
  routingReason: 'task_family_match' | 'availability' | 'manual_choice' | 'failure_recovery' | 'other';
}
```

### 8. `task.routing_overridden`
**Trigger:** an operator changes a prior routing choice.

**Required fields:**
- `taskId`
- `previousAgentId` or previous destination
- `newAgentId` or new destination
- `overrideReason`

**Payload:**
```ts
{
  previousDestination?: string;
  newDestination?: string;
  overrideReason: 'quality_risk' | 'capacity' | 'specialist_needed' | 'manual_preference' | 'other';
}
```

---

## D. Execution events

### 9. `task.execution_started`
**Trigger:** the assigned executor begins work.

**Required fields:**
- `taskId`
- `agentId`
- `executionId`

**Payload:**
```ts
{
  executionId: string;
  agentId: string;
}
```

### 10. `task.execution_completed`
**Trigger:** a task finishes with a terminal execution outcome.

**Required fields:**
- `taskId`
- `agentId`
- `executionId`
- `status`
- `actualTurnaroundMs` if known

**Payload:**
```ts
{
  executionId: string;
  agentId: string;
  status: 'success' | 'failure' | 'timeout' | 'cancelled';
  actualTurnaroundMs?: number;
  wasDeliveredOnTime?: boolean;
}
```

---

## E. Manual review events

### 11. `task.manual_review_completed`
**Trigger:** an operator or QA reviewer records a quality judgment on the output.

**Required fields:**
- `taskId`
- `agentId`
- `reviewOutcome`
- `acceptanceMet`
- `reworkRequired`

**Payload:**
```ts
{
  agentId: string;
  reviewOutcome: 'pass' | 'pass_with_edits' | 'fail';
  acceptanceMet: boolean;
  reworkRequired: boolean;
  issueTags?: string[];
}
```

### 12. `task.manual_edit_applied`
**Trigger:** an operator materially edits work before delivery.

**Required fields:**
- `taskId`
- `agentId`
- `editSeverity`

**Payload:**
```ts
{
  agentId: string;
  editSeverity: 'light' | 'moderate' | 'heavy';
}
```

**Alpha note:** this event is optional if `pass_with_edits` plus `reworkRequired` already captures enough signal. Use it only if the edit distinction is operationally important.

---

## F. Failure and retry events

### 13. `task.failure_recorded`
**Trigger:** the system or operator records a meaningful failure in delivery or execution.

**Required fields:**
- `taskId`
- `agentId` if relevant
- `failureStage`
- `failureReason`

**Payload:**
```ts
{
  agentId?: string;
  failureStage: 'intake' | 'quote' | 'routing' | 'execution' | 'review' | 'delivery';
  failureReason: 'timeout' | 'quality_failure' | 'dependency_missing' | 'user_unresponsive' | 'system_error' | 'other';
}
```

### 14. `task.retry_scheduled`
**Trigger:** the team decides to retry work instead of closing or rejecting it.

**Required fields:**
- `taskId`
- `retryReason`
- `retryTarget`

**Payload:**
```ts
{
  retryReason: 'quality_rework' | 'delivery_failure' | 'temporary_system_issue' | 'missing_input_recovered' | 'other';
  retryTarget: 'same_agent' | 'different_agent' | 'same_flow';
}
```

### 15. `task.retry_executed`
**Trigger:** a scheduled retry actually starts.

**Required fields:**
- `taskId`
- `retryTarget`
- `attemptNumber`

**Payload:**
```ts
{
  retryTarget: 'same_agent' | 'different_agent' | 'same_flow';
  attemptNumber: number;
}
```

---

## G. User acceptance outcome events

### 16. `task.user_acceptance_recorded`
**Trigger:** the requester explicitly accepts, rejects, or asks for revision on the delivered output.

**Required fields:**
- `taskId`
- `acceptanceOutcome`

**Payload:**
```ts
{
  acceptanceOutcome: 'accepted' | 'revision_requested' | 'rejected';
  responseChannel?: 'email' | 'web' | 'operator_proxy';
}
```

### 17. `task.user_feedback_recorded`
**Trigger:** the requester provides explicit rating or qualitative satisfaction feedback.

**Required fields:**
- `taskId`
- `agentId`
- at least one of `rating` or `sentiment`

**Payload:**
```ts
{
  agentId: string;
  rating?: number; // 1-5
  sentiment?: 'positive' | 'neutral' | 'negative';
  notesPresent: boolean;
}
```

---

## H. Reputation and calibration events

### 18. `task.prediction_captured`
**Trigger:** a pre-execution prediction relevant to routing, quoting, or delivery is recorded.

**Required fields:**
- `taskId`
- `agentId`
- `predictionId`

**Payload:**
```ts
{
  predictionId: string;
  agentId: string;
  predictedSuccessRate?: number;
  predictedTurnaroundMs?: number;
  predictedQualityBand?: 'low' | 'medium' | 'high';
}
```

### 19. `task.prediction_reconciled`
**Trigger:** actual outcomes are joined back to the prediction.

**Required fields:**
- `taskId`
- `predictionId`
- `actualSuccess`

**Payload:**
```ts
{
  predictionId: string;
  actualSuccess: boolean;
  actualTurnaroundMs?: number;
  actualQualityOutcome?: 'pass' | 'pass_with_edits' | 'fail';
}
```

### 20. `task.reputation_signal_recorded`
**Trigger:** the system writes a derived internal reputation signal from execution, review, or user outcome.

**Required fields:**
- `taskId`
- `agentId`
- `signalType`
- `signalValue`

**Payload:**
```ts
{
  agentId: string;
  signalType: 'quality' | 'reliability' | 'speed' | 'satisfaction' | 'calibration';
  signalValue: 'positive' | 'neutral' | 'negative';
}
```

**Alpha note:** this event is optional if derived signals are computed from source events rather than stored explicitly.

---

## 6. Minimum Required Implementation Set

If CTO wants the smallest possible first implementation, these are the must-have events:
- `task.quote_readiness_evaluated`
- `task.routing_decision_made`
- `task.execution_started`
- `task.execution_completed`
- `task.manual_review_completed`
- `task.failure_recorded`
- `task.retry_scheduled`
- `task.user_acceptance_recorded`
- `task.prediction_captured`
- `task.prediction_reconciled`

The rest improve observability, but those ten preserve the main learning loop.

---

## 7. Recommended Field Conventions

### Status conventions
Reuse small enums wherever possible:
- execution status: `success | failure | timeout | cancelled`
- review outcome: `pass | pass_with_edits | fail`
- user acceptance: `accepted | revision_requested | rejected`

### Reason conventions
Use controlled enums for:
- routing reason
- failure reason
- retry reason
- decline reason

Do not use free-form strings as the primary source of truth for alpha reporting.

### Linkage conventions
When applicable, include:
- `relatedExecutionId`
- `relatedPredictionId`
- `relatedAgentId`

This keeps later joins simple.

---

## 8. What To Defer Until Beta

Defer the following:
- detailed routing score component events
- live candidate ranking emissions
- per-step workflow heartbeat events
- UI interaction telemetry
- reputation trend snapshot events
- anomaly detection events
- automatic intervention recommendation events
- user preference learning events

If an event does not materially affect task outcome, routing truth, reputation truth, or calibration truth, it likely does not belong in alpha.

---

## 9. CTO Implementation Notes

### Preferred alpha storage approach
Use one append-only `task_events` table plus a small set of derived tables or views.

### Suggested table shape
```ts
interface TaskEventRow {
  eventId: string;
  taskId: string;
  eventName: string;
  occurredAt: string;
  actorType: string;
  actorId?: string;
  taskFamily?: string;
  taskType?: string;
  relatedAgentId?: string;
  relatedExecutionId?: string;
  relatedPredictionId?: string;
  payloadJson: string;
}
```

### Why this is enough
It supports:
- auditability
- reconstruction of key decisions
- later derived reputation metrics
- later routing analysis
without committing the backend to an over-designed event platform.

---

## 10. Acceptance Criteria for This Spec

- [ ] Exact alpha event names are defined
- [ ] Trigger conditions are defined for each event
- [ ] Required fields are defined for routing, review, quote, failure, retry, and acceptance events
- [ ] The taxonomy is lean enough for near-term implementation
- [ ] Beta deferrals are explicit enough to prevent overbuilding

---

## 11. Bottom Line

For alpha, EmailGPT needs a small event language for meaningful decisions, not exhaustive telemetry.

If the event taxonomy captures quote readiness, routing, execution, review, failure, retry, acceptance, and prediction reconciliation, the team will have enough truth data to power better routing and reputation systems later without overbuilding now.
