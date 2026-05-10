# Reputation Alpha-Minimum Score Inputs and Event Capture Spec

**Issue:** EMA-264  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-20-reputation-webui-prd.md`, `docs/reputation-system.md`

---

## 1. Purpose

This document reduces the broader reputation PRD into the minimum implementation needed for alpha.

The alpha goal is **not** to build a full reputation graph, trend engine, routing optimizer, or public trust layer.
The alpha goal is to capture the smallest useful set of execution and review signals so EmailGPT can:
- record what happened on each task
- compute basic quality and reliability inputs
- compare predicted vs actual outcomes later
- avoid losing the raw events needed for beta scoring

---

## 2. Alpha Product Decision

### Alpha must support
- per-execution event capture
- per-agent, per-task-family reputation inputs
- explicit operator review outcomes
- basic user satisfaction capture when available
- predicted vs actual outcome capture for calibration
- a concise schema CTO can implement quickly

### Alpha must not try to support
- full composite reputation graph
- trend and volatility modeling
- statistical confidence intervals
- dynamic routing weights
- public or user-visible reputation profiles
- reputation-based automated gating
- dispute-aware score correction logic beyond recording the event

**Product stance:** alpha should capture durable evidence first, and compute only the minimum summary views needed internally.

---

## 3. What Events Must Be Recorded Now

These are the minimum alpha events.

## Event 1: Task execution started
Record when an agent begins work on a task.

**Purpose:** lets us measure actual turnaround and distinguish assigned vs worked.

## Event 2: Task execution completed
Record when a task finishes with a terminal outcome.

**Purpose:** foundation for reliability, speed, and outcome tracking.

## Event 3: Task outcome reviewed
Record the operator or QA judgment on whether the output met the bar.

**Purpose:** this is the core alpha quality signal.

## Event 4: User satisfaction received
Record explicit requester feedback if available.

**Purpose:** adds an external quality signal without making feedback mandatory.

## Event 5: Prediction captured
Record pre-execution expectations when a quote or routing decision included a prediction.

**Purpose:** enables future calibration measurement.

## Event 6: Prediction reconciled
Record actual outcome values against the prior prediction.

**Purpose:** lets alpha preserve predicted-vs-actual truth data for beta calibration work.

---

## 4. Alpha Event Schema

Use one append-only event table or equivalent event log for alpha.

```ts
interface ReputationEvent {
  eventId: string;
  eventType:
    | 'execution_started'
    | 'execution_completed'
    | 'quality_reviewed'
    | 'user_feedback_received'
    | 'prediction_captured'
    | 'prediction_reconciled';

  taskId: string;
  agentId: string;
  taskFamily: string;
  taskType?: string;

  occurredAt: string;
  actorType: 'system' | 'agent' | 'operator' | 'user';
  actorId?: string;

  payload: Record<string, unknown>;
}
```

### Alpha rule
Do not over-normalize too early.
A clean event log with stable payload contracts is more valuable than a complex early reputation model.

---

## 5. Minimum Fields Needed for Quality, Reliability, and Calibration Tracking

## A. Execution record fields
These fields should exist for every task execution record.

```ts
interface AlphaExecutionRecord {
  executionId: string;
  taskId: string;
  agentId: string;
  taskFamily: string;
  taskType?: string;

  startedAt?: string;
  completedAt?: string;
  status: 'success' | 'failure' | 'timeout' | 'cancelled';

  predictedTurnaroundMs?: number;
  actualTurnaroundMs?: number;

  wasDeliveredOnTime?: boolean;
  requiredRework?: boolean;
}
```

### Why these matter
- `status` supports reliability tracking
- `actualTurnaroundMs` supports speed and calibration
- `wasDeliveredOnTime` gives a simpler alpha punctuality signal
- `requiredRework` is a strong alpha quality proxy

## B. Quality review fields
These fields should exist whenever an operator or QA review occurs.

```ts
interface AlphaQualityReview {
  reviewId: string;
  taskId: string;
  agentId: string;
  reviewerId?: string;
  reviewedAt: string;

  qualityOutcome: 'pass' | 'pass_with_edits' | 'fail';
  acceptanceMet: boolean;
  reworkRequired: boolean;

  issueTags?: string[];
  notes?: string;
}
```

### Minimum interpretation
- `pass` = clean completion
- `pass_with_edits` = usable but needed intervention
- `fail` = did not meet bar

This is enough for alpha quality scoring without building a sophisticated rubric engine.

## C. User feedback fields
These fields should exist only when user feedback is present.

```ts
interface AlphaUserFeedback {
  feedbackId: string;
  taskId: string;
  agentId: string;
  userId?: string;
  receivedAt: string;

  rating?: number; // 1-5
  positive?: boolean;
  notes?: string;
}
```

### Alpha rule
Feedback is useful but optional.
Do not make reputation depend on high feedback volume in alpha.

## D. Prediction and reconciliation fields
These fields preserve calibration truth data.

```ts
interface AlphaPredictionSample {
  predictionId: string;
  taskId: string;
  agentId: string;
  taskFamily: string;
  capturedAt: string;

  predictedSuccessRate?: number;     // 0.0 - 1.0
  predictedTurnaroundMs?: number;
  predictedQualityBand?: 'low' | 'medium' | 'high';

  reconciledAt?: string;
  actualSuccess?: boolean;
  actualTurnaroundMs?: number;
  actualQualityOutcome?: 'pass' | 'pass_with_edits' | 'fail';
}
```

### Alpha rule
Do not force advanced calibration math yet.
Just make sure prediction and actual outcome data can be joined later.

---

## 6. Minimum Score Inputs for Alpha

Alpha should compute or expose only these internal score inputs, not a complex final public score.

## Quality inputs
- count of `pass`
- count of `pass_with_edits`
- count of `fail`
- count of tasks requiring rework
- optional average user rating when available

## Reliability inputs
- total executions
- successful executions
- failed executions
- timed out executions
- on-time deliveries

## Calibration inputs
- predicted success vs actual success
- predicted turnaround vs actual turnaround
- predicted quality band vs actual review outcome

---

## 7. How Alpha Operator Actions Map Into Reputation Signals

This is the critical translation layer for alpha.

### Operator accepts without changes
Maps to:
- `qualityOutcome = pass`
- `acceptanceMet = true`
- `reworkRequired = false`

### Operator makes light edits but approves
Maps to:
- `qualityOutcome = pass_with_edits`
- `acceptanceMet = true`
- `reworkRequired = true`

### Operator rejects and sends back for rework
Maps to:
- `qualityOutcome = fail`
- `acceptanceMet = false`
- `reworkRequired = true`

### Operator marks late delivery
Maps to:
- `wasDeliveredOnTime = false`

### Operator marks task failed or unusable
Maps to:
- `status = failure`
- `actualSuccess = false`

### User leaves positive response
Maps to:
- `positive = true`
- optional `rating` if captured

### User leaves negative response or dispute-like dissatisfaction
Maps to:
- `positive = false`
- optional `rating`
- optional quality issue tag in review flow

---

## 8. What Should Be Deferred Until Beta

The following should be explicitly deferred.

### Scoring and modeling deferrals
- multi-factor weighted overall score
- confidence intervals
- volatility index
- trend detection
- reputation decay logic
- anomaly and gaming detection
- per-user preference weighting

### Product deferrals
- user-visible reputation profiles
- reputation-driven routing automation
- calibration buckets and Brier-score reporting
- dispute mediation effects on score correction
- advanced reviewer rubrics
- benchmark comparisons across agents

### Data model deferrals
- complex task-family hierarchies
- longitudinal trend snapshots
- learned user preference profiles
- blended human/AI executor class logic

---

## 9. Recommended Alpha Storage Model

CTO can implement alpha with three practical stores:

1. **execution_records**  
   one row per execution outcome

2. **quality_reviews**  
   one row per operator review event

3. **prediction_samples**  
   one row per prediction, later reconciled with actuals

Optional:
4. **user_feedback**  
   sparse table for explicit satisfaction signals

If engineering prefers a single event log plus derived tables, that is also acceptable.
The key is to preserve the raw facts.

---

## 10. Concise CTO Schema

```ts
interface AlphaAgentTaskFamilyStats {
  agentId: string;
  taskFamily: string;

  totalExecutions: number;
  successfulExecutions: number;
  failedExecutions: number;
  timedOutExecutions: number;

  passCount: number;
  passWithEditsCount: number;
  failCount: number;
  reworkCount: number;

  onTimeCount: number;
  averageTurnaroundMs?: number;
  averageUserRating?: number;

  predictionSampleCount: number;
  lastUpdatedAt: string;
}
```

### Important constraint
This is an **internal aggregate view**, not the source of truth.
Raw event and review capture matter more than the aggregate in alpha.

---

## 11. Acceptance Criteria for This Spec

- [ ] Minimum alpha event set is explicit
- [ ] Minimum fields for quality, reliability, and calibration are defined
- [ ] Operator actions are mapped into reputation signals
- [ ] Beta deferrals are explicit enough to prevent overbuilding
- [ ] CTO has a concise implementable schema

---

## 12. Bottom Line

For alpha, EmailGPT does not need a full reputation graph.
It needs a durable event and review capture layer that preserves execution truth, review outcomes, and prediction reconciliation so better reputation models can be built later without data loss.
