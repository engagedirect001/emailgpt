# EMA-12 Acceptance Criteria and Test Matrix

Scope: PRD-01 intake/task-spec extraction, PRD-03 executor routing, PRD-06 payment protection.

## 1. PRD-01, Intake and task-spec extraction
### Acceptance criteria
- System ingests inbound email plus attachments and metadata.
- System extracts sender, request, deadline, constraints, risk flags, and missing information.
- System produces a normalized task spec object.
- If required data is missing, system generates a clarification prompt before execution.
- All intake actions are logged for audit.

### Test matrix
- Happy path: clear email request becomes complete task spec.
- Ambiguous request: missing deadline or output format triggers clarification.
- Attachment path: attached document is referenced in task spec.
- Multi-request email: system splits or explicitly flags bundle handling.
- Safety path: regulated/high-risk terms trigger elevated review.
- Failure path: malformed payload or unreadable attachment returns recoverable error.

## 2. PRD-03, Executor routing
### Acceptance criteria
- Router classifies task family, complexity, risk, urgency, and budget fit.
- Router returns eligible executor options only.
- Disqualified executors include reason codes.
- User-facing quote set includes price, ETA, confidence, and recommendation.
- Human escalation is enforced for restricted categories.
- Routing decision and rationale are logged.

### Test matrix
- Happy path: low-risk email task routes to first-party AI.
- Preference path: user preference overrides default when still eligible.
- Regulated path: legal/health/financial task excludes ineligible executors.
- Budget path: expensive option suppressed when over budget.
- Timeout path: no user selection falls back to recommendation logic.
- Sparse-data path: confidence engine uses fallback calibration.

## 3. PRD-06, Payment protection and delayed payout
### Acceptance criteria
- Customer quote is fixed before execution starts.
- Funds are authorized or reserved before executor work begins.
- Human/provider payout is held until QA or completion conditions pass.
- Refund, dispute, and cancellation states are explicit.
- Ledger records quote, hold, release, refund, and fee components.
- Audit trail links payment events to routing and execution events.

### Test matrix
- Happy path: customer charged, work completes, payout released.
- Cancellation before start: authorization voided, no payout.
- Failure path: task fails, refund triggered per policy.
- Human QA hold: payout delayed until review clears.
- Partial dispute: platform fee, refund, and provider payout reconcile correctly.
- Duplicate event path: idempotency prevents double charge or double payout.

## 4. Launch-blocking gaps to resolve
- Final canonical task spec schema for PRD-01.
- Final recommendation and fallback policy for PRD-03.
- Final payment ledger and dispute state model for PRD-06.
- End-to-end integration test covering intake -> route -> quote -> execute -> settle.
