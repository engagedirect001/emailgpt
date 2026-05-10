# Launch-Day Post-Restore Closure Rules for Partially Handled Fallback Work

**Issue:** EMA-539  
**Author:** CPO  
**Date:** 2026-05-09  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-481-launch-day-intake-audit-procedure-first-25-inbound-requests.md`, `agents/cpo/EMA-499-launch-day-human-review-trigger-matrix.md`, `agents/cpo/EMA-507-launch-day-edge-case-review-playbook-ambiguous-attachments-mixed-intent-partial-parses.md`, `agents/cpo/EMA-525-launch-day-manual-carry-forward-rules-unresolved-secondary-tasks.md`, `agents/cpo/EMA-533-launch-day-split-resolution-closure-rules-deferred-secondary-work.md`

---

## 1. Purpose

This ruleset defines how launch-day operators should close customer work that began in fallback or manual-assisted mode and finishes only after normal service or automation is restored.

It is designed for requests that were partially handled during degraded conditions, then resumed, completed, or finalized once the normal path came back.

It answers one practical question:

> After fallback-mode handling and later restoration, what must operators verify so the thread closes cleanly without duplicate work, dropped obligations, or confusing customer signals?

---

## 2. Core Rule

A post-restore thread is closure-ready only when the team can state:
- what was done during fallback mode
- what remained open at restoration time
- what the restored path completed
- whether any manual promise, hold, or workaround is still active
- what the customer should now understand as final

No double completion.
No hidden fallback residue.
No restored thread that looks clean while manual-era obligations still linger.

---

## 3. What Counts as Post-Restore Closure

Post-restore closure applies when a request was partially handled under fallback conditions and later reaches a real end state after restoration.

Common examples:
- intake note or partial routing happened manually, and final execution completed after restoration
- a fallback clarification loop resolved later through the restored path
- a deferred secondary task carried from fallback mode is finally closed after service returns
- manual customer reassurance was sent during degradation, then the final operational completion happens post-restore
- a temporary workaround produced partial value, but the real closure only happens after full system recovery

### Rule
If degraded-mode handling materially shaped the thread, the final closeout must explicitly reconcile fallback work with restored completion.

---

## 4. Conditions for Safe Post-Restore Closure

A restored thread may be closed only when all are true:
- fallback-era actions are still understandable in the record
- the team knows what was completed manually versus post-restore
- restored automation did not duplicate or contradict fallback handling
- all deferred obligations from fallback mode are either closed or separately preserved
- the final user-visible meaning is explicit

If any of these are missing, keep the thread active or return it to review.

---

## 5. Required Post-Restore Closure Fields

Every post-restore closure must preserve:
- request identifier
- fallback-mode actions already taken
- open obligations at restoration time
- restored path action or completion event
- duplicate-check result
- final closure outcome
- user-visible final state
- residual follow-up, if any
- final owner

### Minimum post-restore closure note template
```md
- Request #:
- Fallback-mode work already completed:
- Open items at restoration:
- Restored-path completion:
- Duplicate / contradiction check:
- Final closure outcome:
- User-visible final state:
- Residual follow-up:
- Final owner:
```

---

## 6. Closure Rules by Post-Restore Scenario

| Scenario | What must be confirmed before closure | Default owner | Special rule |
|---|---|---|---|
| Partial manual intake, restored completion | manual intake decisions are preserved and final path matches them | intake_operator or product_review | do not close if restored routing quietly changed the request meaning |
| Fallback clarification resolved after restoration | original unanswered question is now answered and applied | product_review | closure must say whether restored handling changed the prior tentative path |
| Deferred secondary task closed post-restore | carried-forward item has explicit end state | product_review or trust_or_compliance_review | use EMA-533 discipline, but also reconcile fallback-era expectations |
| Manual reassurance plus later fulfillment | the reassurance message and final delivery do not conflict | intake_operator or launch_ops_review | do not imply the reassurance itself completed the task |
| Temporary workaround replaced by restored path | workaround status versus final completion is explicit | launch_ops_review or product_review | mark workaround as superseded, not final, unless it fully satisfied the user need |
| Manual hold released after restoration | hold reason is no longer active and next action actually happened | launch_ops_review | do not close on restoration alone, close on fulfilled next step |
| Fallback exception handling resolved later | exception decision is explicit and linked to final path | trust_or_compliance_review | separate exception resolution from ordinary completion |
| Customer-facing draft or callback from degraded period finally resolved | promised communication actually happened or was superseded cleanly | trust_or_compliance_review or intake_operator | closure must state whether the original promise was met, revised, or retired |

---

## 7. Duplicate-Work Rule

Before closing a post-restore thread, operators must check whether restoration caused any duplicate action, overlapping outreach, or conflicting next step.

Check for:
- both manual and automated follow-up sent for the same obligation
- the same secondary task preserved twice under different owners
- restored automation restarting work already completed manually
- manual workaround left open after the restored path already replaced it

### Rule
If duplicate work exists, closure must say which action is authoritative and which record or promise is superseded.

---

## 8. User-Expectation Reconciliation Rule

Fallback-mode threads often create temporary customer expectations.
Post-restore closure must reconcile those expectations explicitly.

The record must state whether the customer should now understand that:
- the original request is fully complete
- the fallback workaround was temporary and is now replaced
- the delayed follow-up has now been satisfied
- a prior promise changed because restoration altered the path
- some follow-up remains separately open

### Rule
Do not assume restoration erases the meaning of what was previously promised during degraded mode.

---

## 9. Continuity Rule

Closure must preserve the full arc of the request:
- what happened before fallback
- what was done during fallback
- what was held or deferred
- what restored service completed
- what final thread state now applies

### Rule
Another operator should be able to understand why the thread took two handling modes and why it is now safe to close.

---

## 10. Residual Follow-Up Rule

If restoration resolves the main request but reveals a new follow-up item, that new item must be separated from the post-restore closure.

Examples:
- restored delivery finished, but customer-facing recap is still owed
- fallback pricing note is obsolete, but a new standard quote path begins
- workaround retired, but refund or apology review remains

### Rule
Do not bury new follow-up inside “restored and closed.”
Close the restored thread truthfully, then create the new owned next action separately.

---

## 11. Safe Closure vs Continue Review

### Close the thread when
- fallback-era work is reconciled with restored completion
- no duplicate or conflicting action remains
- user-visible meaning is explicit
- any residual work is separately preserved

### Continue review when
- manual and restored actions disagree materially
- it is unclear whether the user obligation was actually satisfied
- restoration may have replayed or duplicated work
- a fallback promise still lacks explicit resolution
- the operator would need to infer too much to call the thread complete

### Rule
Restoration is not itself closure.
Closure happens only when restored operations and fallback-era commitments have been reconciled.

---

## 12. Anti-Loss and Anti-Duplicate Rules

Operators must not:
- mark a request complete just because the system is healthy again
- treat fallback notes as obsolete without checking whether they created promises or obligations
- leave both the manual workaround and restored path marked active
- close a carried-forward task without linking it back to the degraded-mode context
- assume restored automation already handled something that was only staged manually
- let a reassurance message substitute for actual completion

If any of those would happen, the thread is not closure-ready.

---

## 13. Quick Operator Flow

1. Identify what was completed during fallback mode.
2. Identify what remained open when service was restored.
3. Confirm what the restored path actually completed.
4. Check for duplicate, conflicting, or superseded actions.
5. Reconcile any fallback-era promises with the final outcome.
6. State the final user-visible meaning.
7. Separate any new residual follow-up.
8. Close only when the two-mode handling history is truthfully resolved.

---

## 14. Recommended Compact Post-Restore Closure Log Schema

| Field | Description |
|---|---|
| Request # | launch-day sequence |
| Fallback work completed | what was done manually or under degradation |
| Open at restore | what was still unresolved |
| Restored completion | what normal service finished |
| Duplicate check | yes / no + note |
| Final outcome | completed / superseded workaround / resolved with follow-up |
| User-visible final state | what the customer should now understand |
| Residual follow-up | yes / no + note |
| Final owner | owner at closure |

---

## 15. Example Cases

### A. Manual intake during outage, final processing after restoration
- fallback work: request normalized and held manually
- restored completion: normal path executes successfully
- rule: close only after confirming the restored path matches the manually preserved request

### B. Temporary workaround sent, final fulfillment later completes
- fallback work: partial workaround or reassurance provided
- restored completion: actual deliverable completed
- rule: mark workaround as temporary and final delivery as the true closure event

### C. Deferred secondary task from fallback period resolves later
- fallback work: secondary item carried forward during degraded mode
- restored completion: item explicitly resolved
- rule: apply split-resolution closure and also reconcile the degraded-mode expectation trail

### D. Restoration triggers duplicate follow-up risk
- fallback work: manual callback promised
- restored completion: automation also queues contact
- rule: name which contact path is authoritative and retire the duplicate before closure

### E. Held exception request resolves after service returns
- fallback work: standard-safe path held while exception stayed open
- restored completion: exception approved or denied
- rule: close the exception explicitly and state how that decision affects final thread closure

---

## 16. Links to Other Launch-Day Controls

### With the manual carry-forward rules
Use EMA-525 when fallback-mode handling leaves open obligations across threads. Use this ruleset when those threads finally close after restoration.

### With the split-resolution closure rules
Use EMA-533 to close specific deferred secondary tasks, then use this document to reconcile that closure with degraded-mode handling history.

### With the edge-case playbook
If restoration does not actually resolve ambiguity or introduces contradiction, keep the thread in review instead of forcing closure.

### With service-restoration communications
Use restoration messaging to explain system state, but do not let system recovery messages stand in for task-level closure confirmation.

---

## 17. Acceptance Criteria

- [ ] The rules cover partial completion, deferred secondary tasks, restored automation handoff, and final confirmation to the user
- [ ] The rules define how to preserve continuity, confirm closure, and avoid duplicate or dropped follow-up after restoration
- [ ] The rules align with split-resolution closure rules, manual carry-forward rules, and service-restoration communications
- [ ] The artifact is concise enough for live operator use
- [ ] The team can close restored customer threads cleanly after fallback mode without losing context or leaving ambiguous obligations

---

## 18. Bottom Line

Launch-day recovery is not finished when the system comes back.
It is finished when the team reconciles fallback-mode handling with restored completion and closes the thread without residue.

These rules make that explicit:
- say what fallback mode already did
- say what restoration completed
- remove duplicate or conflicting obligations
- preserve any still-open follow-up separately
- and make the final customer-facing meaning unambiguous.
