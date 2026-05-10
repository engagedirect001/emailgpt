# Launch-Day Split-Resolution Closure Rules for Deferred Secondary Work

**Issue:** EMA-533  
**Author:** CPO  
**Date:** 2026-05-09  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-481-launch-day-intake-audit-procedure-first-25-inbound-requests.md`, `agents/cpo/EMA-499-launch-day-human-review-trigger-matrix.md`, `agents/cpo/EMA-507-launch-day-edge-case-review-playbook-ambiguous-attachments-mixed-intent-partial-parses.md`, `agents/cpo/EMA-513-launch-day-mixed-intent-triage-rubric-request-question-exception.md`, `agents/cpo/EMA-519-launch-day-secondary-intent-preservation-rules-manual-automated-split.md`, `agents/cpo/EMA-525-launch-day-manual-carry-forward-rules-unresolved-secondary-tasks.md`

---

## 1. Purpose

This ruleset defines how launch-day operators should close deferred secondary work once that work is finally completed after an earlier split, hold, or carry-forward decision.

It is designed for the last mile of follow-up handling, when the team has already preserved the secondary task and now needs to resolve it without leaving the customer thread ambiguous.

It answers one practical question:

> When a deferred secondary task is finally done, what must operators verify and record so the thread closes truthfully, cleanly, and without loose ends?

---

## 2. Core Rule

A deferred secondary task is only closure-ready when the team can state:
- what was resolved
- what evidence or decision resolved it
- whether any promise to the user has now been satisfied
- whether any follow-up still remains
- how the closure connects back to the original split or carry-forward record

No silent completion.
No partial follow-up logged as full resolution.
No “done” state that still leaves the user expectation unclear.

---

## 3. What Counts as Split-Resolution Closure

Split-resolution closure applies when a previously deferred secondary task has reached a real end state.

Common examples:
- clarification received and applied
- deferred exception approved or denied
- promised callback completed
- attachment review finished
- pricing or packaging follow-up answered
- customer-facing draft approved, revised, or explicitly declined
- deferred sub-deliverable completed
- authority or escalation decision resolved

### Rule
If the current action clears a previously preserved obligation, the operator must perform split-resolution closure, not just append a generic note.

---

## 4. Conditions for Safe Closure

A deferred secondary task may be closed only when all are true:
- the original unresolved item can be identified clearly
- the resolution outcome is explicit
- the customer-impacting meaning of that outcome is clear
- any promised next step has either happened or been replaced with a new explicit next step
- no hidden dependency remains that would make “closed” misleading

If any of these are missing, keep the item active or return it to review.

---

## 5. Required Closure Fields

Every split-resolution closure must preserve:
- request identifier
- original unresolved secondary task
- closure date or handling step
- resolution outcome
- evidence, decision, or input that resolved it
- user-visible effect
- residual follow-up, if any
- final owner at closure
- link back to preserved context

### Minimum closure note template
```md
- Request #:
- Original deferred task:
- Closure step / date:
- Resolution outcome:
- What resolved it:
- User-visible effect:
- Residual follow-up:
- Final owner:
- Linked prior carry-forward / split note:
```

---

## 6. Closure Rules by Resolution Type

| Resolution type | What must be confirmed before closure | Default owner | Special rule |
|---|---|---|---|
| Clarification completed | unanswered question is now answered and applied to the thread state | product_review or intake_operator | do not close until the clarified answer actually changes or confirms the path |
| Exception decided | decision is explicit, with approved or denied path stated | product_review / trust / founder | closure must not blur denial versus approval |
| Callback completed | promised response or outreach actually happened | intake_operator or product_review | log whether the promise was fully met or only partially met |
| Attachment review finished | attachment interpretation is resolved and the downstream effect is known | product_review | do not close on “reviewed” if action implications are still open |
| Pricing / packaging answered | customer-relevant commercial answer is decided and communicated or ready to communicate | product_review | do not imply quote approval if only one pricing component resolved |
| Draft approval resolved | send approval, revision request, or decline is explicit | trust_or_compliance_review | closure must state whether draft became send-ready |
| Deferred sub-deliverable completed | held deliverable was actually produced or intentionally retired | product_review | if retired, closure must say it was removed, not completed |
| Authority / escalation resolved | required decision-maker outcome is captured | trust_or_compliance_review or launch_ops_review | do not close if operational work still depends on an unrecorded approval side effect |

---

## 7. Outcome Label Rule

Every closure must end in one of four explicit outcomes:
- **completed**: the deferred secondary task is fully done
- **resolved-no-action**: the task is no longer needed because the situation changed
- **resolved-denied**: the task ended with a no, decline, or exception rejection
- **resolved-with-new-follow-up**: this task is closed, but a new separately owned follow-up now exists

### Rule
Do not use “closed” alone.
Operators must say what kind of closure happened.

---

## 8. User-Expectation Closure Rule

Closure must update the user-expectation model explicitly.

If the deferred task previously implied an owed answer, review, callback, or approval-sensitive action, the closure record must state whether the user should now understand that:
- the matter is complete
- the matter was declined
- the matter was answered but not yet delivered
- a new follow-up now replaces the old one

### Rule
A closure is incomplete if the internal record is tidy but the user-visible meaning is still ambiguous.

---

## 9. Thread-Continuity Rule

Closure must connect the resolved secondary task back to the earlier split or carry-forward record.

Preserve at minimum:
- what the original primary thread accomplished
- what had been deferred
- what has now changed
- whether any thread-level status should be updated

### Rule
The closure note should let another operator see the whole arc without reconstructing history from scattered comments.

---

## 10. Residual Follow-Up Rule

Some deferred secondary tasks end by generating a new task.
That is acceptable only if the old task is clearly closed and the new one is explicitly created.

Examples:
- clarification answered, but now pricing review begins
- exception denied, but standard path follow-up is still owed
- draft approved, but send scheduling remains

### Rule
Never hide residual work inside the closure of the old task.
If something new remains, name it separately with a new owner and next action.

---

## 11. Safe Closure vs Reopen vs Continue Review

### Close the deferred task when
- the original obligation has a real end state
- the outcome is explicit
- user expectation is updated truthfully
- any residual work is separately preserved

### Reopen or continue review when
- the supposed resolution does not actually answer the unresolved question
- the decision is still provisional
- customer-facing meaning is still unclear
- an authority-sensitive dependency remains open
- the operator would need to make assumptions to call it done

### Rule
Closure is for resolved obligations, not for exhausted operators or tidy dashboards.

---

## 12. Anti-False-Closure Rules

Operators must not:
- mark a deferred task complete because a related thread moved forward
- collapse “answered internally” into “resolved for the user” without checking impact
- close an exception request without stating approved or denied
- close a draft-review task without stating send-ready, revise, or decline
- close an attachment follow-up while downstream meaning is still unsettled
- carry unresolved residual work forward invisibly inside a closure note

If any of those would happen, the task is not closure-ready.

---

## 13. Quick Operator Flow

1. Identify the original deferred secondary task.
2. Confirm what new fact, decision, or completed action resolves it.
3. Choose the correct outcome label.
4. State the user-visible effect of the resolution.
5. Check whether any residual follow-up remains.
6. If residual work exists, create a separate owned next action.
7. Link the closure back to the prior split or carry-forward record.
8. Mark the deferred task closed only when the record is truthful end to end.

---

## 14. Recommended Compact Closure Log Schema

| Field | Description |
|---|---|
| Request # | launch-day sequence |
| Deferred task | what had been open |
| Outcome label | completed / resolved-no-action / resolved-denied / resolved-with-new-follow-up |
| What resolved it | input, decision, or action |
| User-visible effect | what the customer should now understand |
| Residual follow-up | yes / no + note |
| Final owner | owner at closure |
| Prior link preserved | yes / no |

---

## 15. Example Cases

### A. Clarification arrives and unlocks the held side task
- deferred task: unanswered scoping question
- closure outcome: completed
- rule: log the answer, state how it changed the task, and close only after the updated path is explicit

### B. Exception request is denied
- deferred task: request to bypass normal handling
- closure outcome: resolved-denied
- rule: close the exception task explicitly as denied, then preserve any standard-path next step separately

### C. Customer-facing draft gets revision feedback
- deferred task: send-sensitive draft approval
- closure outcome: resolved-with-new-follow-up
- rule: close the approval round, create a new revision follow-up with owner and next action

### D. Attachment review shows no further action needed
- deferred task: attachment interpretation follow-up
- closure outcome: resolved-no-action
- rule: say why no action is needed, not just that review is done

### E. Deferred pricing answer is completed
- deferred task: pricing follow-up
- closure outcome: completed
- rule: record the answer and whether it fully satisfies the customer-facing obligation

---

## 16. Links to Other Launch-Day Controls

### With the mixed-intent triage rubric
Use EMA-513 to separate the secondary task in the first place, then use this ruleset to close it once that preserved work resolves.

### With the secondary-intent preservation rules
Use EMA-519 when the thread first splits, then use this document when the preserved secondary path reaches completion.

### With the manual carry-forward rules
Use EMA-525 while the secondary task remains open across follow-up steps, then apply this closure ruleset at final resolution.

### With the edge-case playbook and human-review trigger matrix
If the “resolved” state still contains authority, ambiguity, or risk, do not force closure. Keep it in review.

---

## 17. Acceptance Criteria

- [ ] The rules cover completed clarifications, resolved exceptions, delayed callbacks, and follow-up actions that were carried forward
- [ ] The rules define how operators confirm closure, preserve thread continuity, and avoid ambiguous loose ends
- [ ] The rules align with manual carry-forward rules, secondary-intent preservation, and request-splitting communication artifacts
- [ ] The artifact is concise enough for live operator use
- [ ] The team can close deferred secondary work cleanly and consistently without leaving customer threads in ambiguous states

---

## 18. Bottom Line

Launch-day follow-up quality is not just about preserving unfinished work.
It is also about closing that work with the same discipline once it resolves.

These rules make closure explicit:
- say what was resolved
- say what resolved it
- say what the user should now understand
- separate any new follow-up from the old one
- and close the loop without leaving ambiguous residue behind.
