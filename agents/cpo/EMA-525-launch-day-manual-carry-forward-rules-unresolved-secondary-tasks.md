# Launch-Day Manual Carry-Forward Rules for Unresolved Secondary Tasks Across Customer Threads

**Issue:** EMA-525  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-481-launch-day-intake-audit-procedure-first-25-inbound-requests.md`, `agents/cpo/EMA-499-launch-day-human-review-trigger-matrix.md`, `agents/cpo/EMA-507-launch-day-edge-case-review-playbook-ambiguous-attachments-mixed-intent-partial-parses.md`, `agents/cpo/EMA-513-launch-day-mixed-intent-triage-rubric-request-question-exception.md`, `agents/cpo/EMA-519-launch-day-secondary-intent-preservation-rules-manual-automated-split.md`

---

## 1. Purpose

This ruleset defines how launch-day operators should carry forward unresolved secondary tasks when a customer thread is partially handled but not fully complete.

It is designed for follow-up obligations that remain after the main request has moved, been completed, or been placed on a different path.

It answers one practical question:

> When a secondary task is still unresolved at the end of the current handling step, how do we carry it forward across customer threads without losing context, ownership, or the promised next action?

---

## 2. Core Rule

A secondary task may be carried forward only if the record clearly states:
- what remains unresolved
- why it remains unresolved
- who owns the next action
- what thread context must stay attached
- what the user should or should not expect next

No orphaned follow-up.
No vague “circle back later” notes.
No completed-looking thread that still hides open obligations.

---

## 3. What Counts as a Carry-Forward Task

A carry-forward task is a secondary item that survives the current handling step and must remain active beyond the immediate thread action.

Common examples:
- unresolved clarification request
- deferred exception review
- promised callback or later response
- attachment review not finished in the current pass
- pricing or packaging question held for follow-up
- customer-facing draft request awaiting approval
- deferred sub-deliverable from a mixed-intent thread
- unresolved authority or escalation decision

### Rule
If the team still owes a decision, response, or follow-up after the current step, that is a carry-forward task.

---

## 4. When Carry-Forward Is Allowed

Carry-forward is allowed only when all are true:
- the unresolved task is explicitly named
- the current thread state is truthful without pretending the unresolved task is complete
- an owner is assigned
- the next action is concrete enough to be auditable
- the follow-up context is preserved well enough that another operator can resume it safely

If these are not true, the thread should remain in active review rather than being treated as safely carried forward.

---

## 5. Required Carry-Forward Fields

Every carry-forward item must preserve:
- request identifier
- current thread status
- unresolved secondary task
- reason it is unresolved
- current owner
- next action
- next action trigger or condition
- user-visible expectation status
- linked context needed to resume

### Minimum carry-forward note template
```md
- Request #:
- Current thread state:
- Unresolved secondary task:
- Why unresolved:
- Current owner:
- Next action:
- Next trigger / condition:
- User-visible expectation:
- Context to preserve:
```

---

## 6. Carry-Forward Rules by Task Type

| Carry-forward type | What must be preserved | Default owner | Special rule |
|---|---|---|---|
| Unresolved clarification | exact unanswered question and why it still matters | product_review or intake_operator | do not mark the thread fully complete |
| Deferred exception review | exception request, current default path, and who can approve deviation | product_review / trust / founder | do not imply exception approval |
| Later callback or promised response | promised follow-up action and timing condition | intake_operator or product_review | preserve whether timing was explicitly promised or only desired |
| Attachment review pending | attachment dependency, unresolved interpretation, and impact on next step | product_review | do not treat attachment as resolved by silence |
| Pricing / packaging follow-up | unresolved commercial question and whether it blocks commitment | product_review | avoid implied quote approval |
| Customer-facing draft pending approval | draft or reply obligation plus approval owner | trust_or_compliance_review | do not imply send approval |
| Deferred sub-deliverable | exact held deliverable and relation to completed primary work | product_review | do not hide inside generic “future scope” |
| Authority / escalation dependency | open approval decision and what cannot proceed until it resolves | trust_or_compliance_review or launch_ops_review | automated progress must not imply authorization |

---

## 7. Owner and Accountability Rule

Every carried-forward task must have one current owner.

### Ownership defaults
- `intake_operator` for routine scheduling, timing, and operational carry-forward notes
- `product_review` for clarifications, deferred scope, commercial follow-up, and mixed-intent leftovers
- `trust_or_compliance_review` for customer-facing, approval-sensitive, authority, or reputation-risk follow-up
- `launch_ops_review` for workflow exceptions, pause/degrade follow-up, or cross-thread coordination concerns
- `founder_escalation` only for true strategic exception decisions

### Accountability rule
If the owner changes, the record must say who owned it before, who owns it now, and why the handoff happened.

---

## 8. Next-Action Rule

A carried-forward task must name a concrete next action, not just a status.

Good examples:
- request clarification on attachment purpose
- obtain trust review for customer-facing reply
- revisit pricing question after scope confirmation
- follow up once partner-fit evidence is complete

Bad examples:
- pending
- follow up later
- needs review
- waiting for now

### Trigger rule
If the next action depends on a future event, name the event explicitly.
Examples:
- after customer answers clarification question
- after trust review decision
- after attachment is re-uploaded
- after owner approves exception request

---

## 9. User-Expectation Rule

Carry-forward must protect the user from false completion signals.

If the thread could make the user reasonably believe that a follow-up is already underway or approved, the record must state whether the carry-forward item is:
- actively queued
- waiting on customer input
- waiting on internal review
- deferred but still owed
- not yet approved

Do not let a completed primary task make the unresolved secondary task disappear from the user expectation model.

---

## 10. Thread-Context Preservation Rule

When carrying work forward across customer threads, preserve the minimum resume context:
- original primary intent
- related secondary intent
- what has already been completed
- what remains open
- any relevant risk, authority, or exception flags
- the last safe known state

### Rule
The next operator should not need to reconstruct the unresolved task from scratch.
If they would, the carry-forward note is incomplete.

---

## 11. Safe Completion vs Carry-Forward

### Mark the thread step complete only if
- the current handling step truly finished
- the unresolved item is separately preserved and owned
- completion of the current step does not misstate overall thread progress

### Keep the thread in active review if
- the unresolved secondary task still changes whether the thread state is truthful
- no clear owner exists
- the next action is not specific enough
- the unresolved task may alter user-visible commitments materially

### Rule
Carry-forward is not a shortcut to make messy work look complete.
It is a discipline for keeping unfinished obligations visible.

---

## 12. Anti-Loss Rules

Operators must not:
- close out the thread and bury an unresolved secondary task in freeform notes
- preserve a follow-up without naming the next action
- mark an unresolved task carried forward without an owner
- imply approval, promise, or send-readiness through omission
- separate the carry-forward item from the thread context needed to resume safely
- convert a blocking unresolved task into a passive follow-up note

If any of those would happen, the task should remain in active review instead of being carried forward.

---

## 13. Quick Operator Flow

1. Identify what part of the thread is complete.
2. Identify every unresolved secondary task.
3. Decide whether each one is safe to carry forward or still blocks truthful completion.
4. Assign one current owner per carry-forward item.
5. Write the concrete next action and trigger condition.
6. Preserve the minimum resume context.
7. Mark user-visible expectation status.
8. Close the current step only if the carry-forward record is complete.

---

## 14. Recommended Compact Carry-Forward Log Schema

| Field | Description |
|---|---|
| Request # | launch-day sequence |
| Current thread state | what is done now |
| Unresolved task | what remains |
| Why unresolved | short reason |
| Owner | current owner |
| Next action | concrete next step |
| Trigger / condition | what causes next step |
| User expectation status | queued / waiting / deferred / not approved |
| Resume context preserved | yes / no |

---

## 15. Example Cases

### A. Primary request complete, pricing follow-up open
- current thread state: scoped work request handled
- unresolved task: pricing answer
- rule: preserve pricing follow-up with owner and no implied approval

### B. Clarification still pending after partial routing
- current thread state: main path tentatively held or partially advanced
- unresolved task: missing customer answer
- rule: preserve exact unanswered question and waiting condition

### C. Customer-facing reply deferred
- current thread state: internal analysis done
- unresolved task: reply draft approval
- rule: carry forward under trust/compliance owner, not as “draft ready to send” unless approved

### D. Exception request unresolved
- current thread state: default-safe path chosen
- unresolved task: exception approval
- rule: preserve exception separately and do not imply it will be granted

### E. Deferred sub-deliverable after initial completion
- current thread state: first workstream complete
- unresolved task: add-on deliverable
- rule: preserve as active owed follow-up with named owner and trigger

---

## 16. Links to Other Launch-Day Controls

### With the secondary-intent preservation rules
Use EMA-519 to preserve the secondary task at split time, then use this carry-forward ruleset when that preserved task remains unresolved after the current handling step ends.

### With the mixed-intent triage rubric
Use EMA-513 to identify which parts of the thread are secondary, then apply carry-forward rules to the unresolved ones.

### With the edge-case playbook
If the unresolved task remains too ambiguous or risky to carry forward safely, keep it in review rather than downgrading it into passive follow-up.

### With the human-review trigger matrix
Escalate carry-forward items when the unresolved task still carries authority, risk, commercial, or routing consequences.

---

## 17. Acceptance Criteria

- [ ] The rules cover unresolved clarifications, deferred exceptions, later callbacks, and manual follow-up obligations
- [ ] The rules define how ownership, promised next step, and thread context should be preserved
- [ ] The rules align with the secondary-intent preservation rules, mixed-intent rubric, and edge-case handling artifacts
- [ ] The artifact is practical for live operator use under launch pressure
- [ ] The team can preserve deferred work cleanly across customer threads without losing context or accountability

---

## 18. Bottom Line

Launch-day follow-up discipline is not just about remembering there is more work.
It is about carrying unresolved obligations forward in a way another operator can trust immediately.

These rules make that explicit:
- name what remains
- name who owns it
- name what happens next
- preserve the context needed to resume
- and never let a partially completed thread hide an unfinished obligation.