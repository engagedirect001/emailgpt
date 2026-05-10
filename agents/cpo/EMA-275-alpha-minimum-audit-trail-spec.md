# Alpha Minimum Audit Trail for Quote, Routing, Review, and Delivery Decisions

**Issue:** EMA-275  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-270-alpha-routing-and-reputation-event-taxonomy.md`, `agents/cpo/EMA-252-intake-task-spec-and-clarification-checklist.md`

---

## 1. Purpose

This document defines the minimum audit trail EmailGPT should keep in alpha so the team can reconstruct:
- why a request was or was not quote-ready
- what quote or scope decision was made
- why the task was routed where it was
- what manual review happened
- what changed before customer delivery
- what the final customer-visible outcome was

The goal is not exhaustive observability.
The goal is trustworthy reconstruction for debugging, trust, support, and postmortem review.

---

## 2. Alpha Product Decision

### Alpha must support
- reconstructing the key decision path for a task
- identifying who or what made each decision
- seeing what changed between initial quote, execution, review, and delivery
- understanding customer-visible changes and delivery outcomes
- supporting basic dispute and debugging workflows

### Alpha must not try to support
- full forensic replay of every internal action
- UI clickstream analytics
- low-level infrastructure traces
- rich version graphs for every field mutation

**Product stance:** capture the decisions and state changes that matter externally or operationally, not every internal motion.

---

## 3. Audit Trail Questions Alpha Must Answer

The audit trail is sufficient if it can answer these questions for any task:

1. Was the request quote-ready, and if not, why not?  
2. What quote or scope assumption was approved?  
3. Who or what routed the task to the selected executor?  
4. Was the work reviewed, and what was the review outcome?  
5. Did an operator materially change the output before customer delivery?  
6. What was actually delivered or communicated to the customer?  
7. Did the customer accept, request revision, or reject it?  
8. If something went wrong, at what stage did it fail?

If CTO can answer those eight questions, the alpha audit trail is good enough.

---

## 4. Minimum Audit Record Envelope

Every audit entry should use a stable shared envelope.

```ts
interface AlphaAuditRecord {
  auditId: string;
  taskId: string;
  recordedAt: string;

  category: 'quote' | 'routing' | 'review' | 'delivery' | 'failure';
  action: string;

  actorType: 'system' | 'agent' | 'operator' | 'user';
  actorId?: string;

  taskFamily?: string;
  taskType?: string;
  relatedAgentId?: string;
  relatedExecutionId?: string;

  summary: string;
  payload: Record<string, unknown>;
}
```

### Required alpha rule
Every audit record must include:
- one `taskId`
- one category
- one action
- one actor type
- one timestamp
- one short human-readable `summary`

The summary matters because alpha support and operations will need fast scanning without decoding raw JSON.

---

## 5. Minimum Audit Categories and Actions

## A. Quote audit
These records explain why the team quoted or did not quote.

### Action: `quote_readiness_recorded`
**Capture when:** a task is evaluated as `ready`, `not_ready`, or `rejected`.

**Required fields:**
- `quoteReadiness`
- `confidenceBand`
- `blockingUnknownCount`
- `clarificationStatus`

### Action: `quote_generated`
**Capture when:** a quote, estimate, or scoped pricing response is prepared.

**Required fields:**
- `confidenceBand`
- `priceForm` (`fixed` | `range` | `custom` | `none`)
- `deadlineIncluded`
- `scopeAssumptionsPresent`

### Action: `quote_decision_recorded`
**Capture when:** the quote is approved, declined, or times out.

**Required fields:**
- `decision` (`approved` | `declined` | `timed_out`)
- `decisionSource` (`user` | `operator` | `system`)
- `decisionReason` if known

---

## B. Routing audit
These records explain where the task was sent and why.

### Action: `routing_decision_recorded`
**Capture when:** a task is assigned to an executor, partner, queue, or hold state.

**Required fields:**
- `destinationType` (`agent` | `partner` | `human_queue` | `operator_hold`)
- `destinationId` if applicable
- `routingMode` (`direct` | `manual_override` | `fallback`)
- `routingReason`

### Action: `routing_override_recorded`
**Capture when:** an operator changes the original route.

**Required fields:**
- `previousDestination`
- `newDestination`
- `overrideReason`

---

## C. Review audit
These records explain what quality control happened before delivery.

### Action: `manual_review_recorded`
**Capture when:** an operator or QA reviewer completes a review.

**Required fields:**
- `reviewOutcome` (`pass` | `pass_with_edits` | `fail`)
- `acceptanceMet`
- `reworkRequired`
- `issueTags` if any

### Action: `customer_visible_edit_recorded`
**Capture when:** an operator materially changes content or deliverables before the customer sees them.

**Required fields:**
- `editSeverity` (`light` | `moderate` | `heavy`)
- `editReason`
- `changedCustomerVisibleOutput` (`true`)

**Alpha note:** this is more important than internal draft edits. Only record edits that affect what the customer sees or receives.

---

## D. Delivery audit
These records explain what the customer actually received and how the loop closed.

### Action: `delivery_recorded`
**Capture when:** the final output, message, or decision is delivered to the customer.

**Required fields:**
- `deliveryChannel` (`email` | `web` | `operator_proxy`)
- `deliveryType` (`quote` | `clarification` | `deliverable` | `revision_response` | `rejection`)
- `customerVisibleArtifactCount`

### Action: `customer_outcome_recorded`
**Capture when:** the customer accepts, requests revision, rejects, or does not respond within the relevant window.

**Required fields:**
- `outcome` (`accepted` | `revision_requested` | `rejected` | `no_response`)
- `responseChannel` if known

---

## E. Failure audit
These records explain what broke in the flow.

### Action: `failure_recorded`
**Capture when:** a meaningful failure or block occurs in quote, routing, review, execution, or delivery.

**Required fields:**
- `failureStage` (`intake` | `quote` | `routing` | `execution` | `review` | `delivery`)
- `failureReason`
- `recoveryPlanned` (`true` | `false`)

### Action: `retry_recorded`
**Capture when:** the team schedules or executes a retry.

**Required fields:**
- `retryTarget` (`same_agent` | `different_agent` | `same_flow`)
- `retryReason`
- `attemptNumber`

---

## 6. Minimum Fields Needed To Reconstruct Decisions

These fields are the minimum decision-reconstruction layer across the audit trail.

### Common fields
- `taskId`
- `recordedAt`
- `category`
- `action`
- `actorType`
- `actorId` when available
- `summary`

### Quote-specific fields
- `quoteReadiness`
- `confidenceBand`
- `blockingUnknownCount`
- `clarificationStatus`
- `priceForm`
- `scopeAssumptionsPresent`
- `decision`

### Routing-specific fields
- `destinationType`
- `destinationId`
- `routingMode`
- `routingReason`
- `overrideReason` when applicable

### Review-specific fields
- `reviewOutcome`
- `acceptanceMet`
- `reworkRequired`
- `editSeverity`
- `editReason`

### Delivery-specific fields
- `deliveryChannel`
- `deliveryType`
- `customerVisibleArtifactCount`
- `outcome`

### Failure-specific fields
- `failureStage`
- `failureReason`
- `recoveryPlanned`
- `attemptNumber`

---

## 7. Customer-Visible Change Rule

Alpha should explicitly distinguish between:
- internal work changes, and
- customer-visible changes

### Record a customer-visible audit entry when:
- quote scope or pricing changes after initial generation
- the routed executor changes in a way that affects promised handling
- an operator materially edits output before delivery
- the delivered artifact set changes
- the user receives a different final answer than originally prepared

### Do not record extra audit noise for:
- internal draft formatting changes
- invisible metadata cleanup
- non-material wording adjustments before any customer exposure

This keeps the audit trail lean and trust-oriented.

---

## 8. Recommended Alpha Storage Shape

Use one append-only audit table.

```ts
interface TaskAuditTrailRow {
  auditId: string;
  taskId: string;
  recordedAt: string;
  category: string;
  action: string;
  actorType: string;
  actorId?: string;
  taskFamily?: string;
  taskType?: string;
  relatedAgentId?: string;
  relatedExecutionId?: string;
  summary: string;
  payloadJson: string;
}
```

### Why this is enough
It gives:
- human-readable investigation support
- machine-readable reconstruction
- dispute/debugging traceability
- low implementation cost for alpha

---

## 9. Relationship to Event Taxonomy

The event taxonomy and audit trail are related but not identical.

### Event taxonomy answers:
“What meaningful system and workflow events exist?”

### Audit trail answers:
“What minimum records must be preserved so humans can reconstruct decisions later?”

In alpha, CTO may implement both from the same underlying append-only table if:
- audit summaries are preserved
- decision-oriented payload fields are present
- customer-visible changes are distinguishable

That is a good alpha simplification.

---

## 10. What Can Wait Until Beta

Defer the following until beta:
- field-level change diffs for every object mutation
- full revision history for all draft content
- infrastructure-level request tracing
- per-click or per-page UI history
- complete candidate ranking snapshots for every routing attempt
- audit visualizations and explorer UI
- automated suspicious-change detection

If the data does not help reconstruct a business decision, customer-visible change, or failure point, it probably belongs in beta.

---

## 11. CTO Implementation Notes

### Smallest good implementation
If CTO wants the minimum viable audit trail, implement these 8 actions first:
- `quote_readiness_recorded`
- `quote_generated`
- `quote_decision_recorded`
- `routing_decision_recorded`
- `manual_review_recorded`
- `customer_visible_edit_recorded`
- `delivery_recorded`
- `failure_recorded`

### Recommended next additions
- `routing_override_recorded`
- `customer_outcome_recorded`
- `retry_recorded`

### Practical rule
If an operator or system makes a decision that could later prompt the question “why did we do that?”, it should create an audit entry.

---

## 12. Acceptance Criteria for This Spec

- [ ] Minimum alpha audit categories and actions are explicit
- [ ] Required fields are defined for quote, routing, review, delivery, and failure reconstruction
- [ ] Customer-visible changes are explicitly covered
- [ ] The audit trail is lean enough for alpha implementation
- [ ] Beta deferrals are explicit enough to prevent overbuilding

---

## 13. Bottom Line

For alpha, EmailGPT does not need exhaustive telemetry.
It needs a trustworthy audit trail for the handful of decisions and changes that affect pricing, routing, quality control, delivery, and customer trust.

If the team can reconstruct why a task was quoted, routed, reviewed, changed, and delivered the way it was, the alpha audit trail is doing its job.
