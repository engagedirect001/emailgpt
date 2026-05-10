# Launch-Day Secondary-Intent Preservation Rules for Manual and Automated Split Handling

**Issue:** EMA-519  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-481-launch-day-intake-audit-procedure-first-25-inbound-requests.md`, `agents/cpo/EMA-493-launch-day-manual-override-matrix-intake-routing-quality.md`, `agents/cpo/EMA-499-launch-day-human-review-trigger-matrix.md`, `agents/cpo/EMA-507-launch-day-edge-case-review-playbook-ambiguous-attachments-mixed-intent-partial-parses.md`, `agents/cpo/EMA-513-launch-day-mixed-intent-triage-rubric-request-question-exception.md`

---

## 1. Purpose

This ruleset defines how launch-day operators should preserve secondary intent when one part of an inbound request can continue on an automated path but another part must be clarified, deferred, held for review, or handled manually.

It is designed for cases where the team must split a messy thread cleanly without losing follow-up obligations.

It answers one practical question:

> If the primary request can move forward but another important ask cannot, how do we preserve that secondary intent so it is not silently dropped, misrepresented, or forgotten?

---

## 2. Core Rule

When a thread must be split across automated and manual handling, the split is only valid if:
- the primary path is explicit
- the secondary intent is explicitly preserved
- ownership of the secondary intent is named
- the handoff state between the two paths is logged

No hidden leftovers.
No implied promises.
No silent dropping of customer questions, exceptions, or approval-sensitive asks.

---

## 3. What Counts as Secondary Intent

A secondary intent is any meaningful sub-ask that is not driving the immediate path, but still changes what the team owes the user or must revisit later.

Common secondary intents include:
- clarification questions that are not yet blocking the main path
- scheduling requests or deadline preferences
- attachment review follow-up
- pricing, packaging, or process questions
- exception requests that require separate approval
- customer-facing draft or reply asks
- approval, authority, or escalation dependencies
- deferred sub-deliverables in a multi-part request

### Materiality rule
Treat a secondary intent as material if losing it would change:
- scope
- timeline
- deliverable shape
- routing choice
- trust/reputation posture
- whether the user expects follow-up or exception handling

---

## 4. When a Split Is Allowed

Split handling is allowed only when all are true:
- the primary request can be truthfully summarized on its own
- the secondary intent can be described separately without distorting the thread
- the automated path does not implicitly answer or approve the manual side
- the manual side has an explicit owner or queue
- the operator logs what is moving now versus what is held

If these are not true, the thread should go to review-first instead of being split.

---

## 5. Required Preservation Fields

Every split-handling case must preserve:
- request identifier
- primary intent
- secondary intent(s)
- whether each secondary intent is blocking or non-blocking
- current path of primary intent
- current path of each secondary intent
- owner of secondary follow-up
- user-visible implication, if any

### Minimum preservation note template
```md
- Request #:
- Primary intent moving now:
- Secondary intent(s) preserved:
- Blocking or non-blocking:
- Primary path:
- Secondary path:
- Secondary owner:
- User-visible follow-up owed:
```

---

## 6. Preservation Rules by Secondary-Intent Type

| Secondary-intent type | How to preserve it | Default owner | Special rule |
|---|---|---|---|
| Clarification question | preserve as explicit unanswered question attached to the record | product_review or intake_operator | do not mark answered by moving the main path |
| Scheduling or timing preference | preserve as a constraint note on the active path | intake_operator | if timing changes feasibility, it becomes blocking |
| Attachment review follow-up | preserve attachment dependency and what is still unknown | product_review | do not proceed as if the attachment has been resolved |
| Pricing or packaging question | preserve as commercial follow-up, even if the core task can be scoped | product_review | do not imply price approval from task progression |
| Exception request | preserve as held exception flag with explicit approval owner | product_review / trust / founder depending on case | primary path must not silently consume the exception |
| Customer-facing reply ask | preserve as approval-sensitive follow-up | trust_or_compliance_review | hold until authority is explicit |
| Deferred sub-deliverable | preserve as separate owed follow-up item | product_review | do not collapse into “included later” without ownership |
| Approval or authority dependency | preserve as explicit blocked decision | trust_or_compliance_review or launch_ops_review | automated progression must not imply approval |

---

## 7. Blocking vs Non-Blocking Secondary Intents

### Blocking secondary intent
A secondary intent is blocking when it changes whether the primary path is safe or truthful.

Examples:
- exception request that affects whether normal routing is allowed
- attachment clarification that changes the actual deliverable
- authority-sensitive reply request attached to a normal ops task
- pricing or approval question that would be falsely implied by proceeding

### Non-blocking secondary intent
A secondary intent is non-blocking when it does not change the safety or truth of the primary path, but still requires follow-up.

Examples:
- scheduling preference after the request is already clearly bounded
- non-material packaging question
- deferred secondary workstream that is clearly separate

### Rule
If uncertain whether a secondary intent is blocking, treat it as blocking on launch day.

---

## 8. Split-Handling Patterns

### A. Automated primary path + manual secondary follow-up
Use when the core task is clear enough to continue, but a secondary ask needs human review.

Example:
- main request is quote-ready
- secondary ask is a customer-facing promise question

Rule:
Move the core request only if the customer-facing question is preserved as held and owned separately.

### B. Manual primary path + preserved automated-ready secondary
Use when the main thread is risky or unclear, but one smaller sub-ask is already clear.

Rule:
Usually do not progress the smaller automated-ready piece independently unless doing so would not misrepresent the overall thread.
On launch day, bias toward holding both together if separation would confuse ownership.

### C. Split workstreams with different readiness levels
Use when one part is quote-ready and another part is clarification-first or no-route.

Rule:
The ready part may proceed only if the deferred part is logged as an active follow-up obligation, not an informal note.

### D. Split by authority boundary
Use when ordinary work and authority-sensitive output are mixed together.

Rule:
Normal operational work may continue only if the authority-sensitive piece is explicitly held and not implicitly promised.

---

## 9. Anti-Drop Rules

Operators must not:
- move the primary request forward and lose the secondary question entirely
- answer an exception request implicitly by continuing the main task
- treat preserved follow-up as optional when it changes user expectation
- mark a thread “handled” when only the automated portion is handled
- collapse manual follow-up into generic notes with no owner
- preserve a follow-up without stating whether it is blocking

If a split would create any of those outcomes, do not split. Route to review-first.

---

## 10. User-Expectation Rule

Preservation is not just an internal logging exercise.
It exists to protect user expectation.

If a secondary intent could make the user reasonably believe:
- a promise was made
- an exception was granted
- a customer-facing reply is being prepared
- a follow-up will happen automatically

then the record must say whether that is:
- in progress
- held pending review
- deferred to follow-up
- not yet approved

Do not let automated progression create false user expectation by omission.

---

## 11. Preservation-to-Ownership Rules

### Default ownership
- `intake_operator` for routine constraint and scheduling preservation
- `product_review` for scope, clarification, routing, and deferred sub-deliverables
- `trust_or_compliance_review` for authority, customer-facing, regulated, or reputation-sensitive follow-up
- `launch_ops_review` for broader workflow exceptions or launch-control patterns
- `founder_escalation` only for true strategic exception paths

### Ownership rule
Every preserved secondary intent must have exactly one current owner.
If multiple people may need to weigh in, still name one current owner responsible for moving it next.

---

## 12. Quick Operator Flow

1. Identify the primary intent that can move now.
2. List every material secondary intent.
3. Mark each secondary intent blocking or non-blocking.
4. Decide whether split handling is safe or whether review-first is required.
5. Assign the active path for the primary intent.
6. Assign owner and path for each secondary intent.
7. Log what is moving now, what is held, and what follow-up is owed.
8. Audit later that the preserved follow-up was not lost.

---

## 13. Recommended Compact Preservation Log Schema

| Field | Description |
|---|---|
| Request # | launch-day sequence |
| Primary intent | what is moving now |
| Secondary intents | short list |
| Blocking? | yes / no by item |
| Primary path | automation / clarification / human review |
| Secondary path | held / manual review / deferred / no-route |
| Secondary owner | named owner |
| User-visible follow-up owed | yes / no + note |
| Split safe? | yes / no |

---

## 14. Example Cases

### A. Quote-ready task plus pricing question
- primary intent: scoped task request
- secondary intent: pricing question
- rule: task may progress only if pricing question is preserved explicitly and not implied answered

### B. Clear request plus authority-sensitive reply ask
- primary intent: operational request
- secondary intent: draft a reply to a customer
- rule: customer-facing ask remains held under trust/compliance review

### C. Automation-ready task plus exception request
- primary intent: ordinary bounded task
- secondary intent: skip normal intake or approval step
- rule: do not imply the exception is granted just because the task proceeds

### D. Clear main request plus attachment-dependent side ask
- primary intent: request that can proceed
- secondary intent: attachment-based follow-up requiring review
- rule: preserve unresolved attachment dependency and owner

### E. Multi-part request with one deferrable deliverable
- primary intent: immediate first workstream
- secondary intent: later add-on deliverable
- rule: preserve add-on as owned follow-up, not background context

---

## 15. Links to Other Launch-Day Controls

### With the mixed-intent triage rubric
Use the mixed-intent rubric to separate primary and secondary intents, then use this document to preserve the secondary side safely across split handling.

### With the edge-case playbook
If the split cannot be made truthfully, route into edge-case review instead of forcing a preservation note.

### With the human-review trigger matrix
Escalate preserved secondary intents when they create authority, routing, value, or risk triggers.

### With the manual override matrix
If split handling requires a manual override, log the override separately. Preservation is the record of what remains owed, not the override itself.

---

## 16. Acceptance Criteria

- [ ] The rules cover mixed requests where one part can proceed and another must be clarified, deferred, or manually handled
- [ ] The rules define how operators should preserve context, promises, and ownership across the split
- [ ] The rules align with the mixed-intent rubric, edge-case review playbook, and human-review trigger matrix
- [ ] The artifact is concise enough for live operator use
- [ ] The team can split messy launch-day requests cleanly without dropping important follow-up obligations

---

## 17. Bottom Line

Launch-day split handling is not just about routing the part that can move.
It is about making sure the part that cannot move yet stays visible, owned, and truthful.

These rules give operators a clean standard:
- move the clear part only when the unclear part is preserved explicitly
- assign ownership for what remains
- protect user expectation
- and avoid silent loss of follow-up obligations when manual and automated handling diverge.