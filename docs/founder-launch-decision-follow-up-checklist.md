# Founder Launch Decision Follow-Up Checklist
*Created: 2026-05-03*
*Issue: EMA-186*

## Use
Complete this checklist immediately after the founder alpha launch decision call.

---

## 1. Record the decision
- Fill in `/docs/founder-decision-call-note-template.md`
- Capture the chosen path: **Path A**, **Path B**, or **No decision**
- Record the rationale, blocker status, founder inputs, and next trigger

## 2. Confirm the one-line decision statement
Record the exact final statement:
- **Path A, and I will provide DNS/provider access**
- **Path B, and I approve a tightly limited manual alpha until inbound cutover is complete**
- or note that no decision was made

## 3. Notify owners
Send the outcome to the active owners for:
- inbound cutover
- product validation
- operations and runbook handling
- commercial and messaging readiness

Include:
- chosen path
- blocker status
- owner-specific next action
- timing constraint, if one was given

## 4. Update blocker communication
- Confirm whether inbound DNS/provider access is still the only red workstream
- If Path A was chosen, state that cutover is now unblocked once founder access is provided
- If Path B was chosen, state that manual alpha is temporary and inbound cutover remains active work
- If no decision was made, state that paid alpha cutover remains on hold

## 5. Activate the correct next work
### If Path A
- confirm provider choice
- collect or apply DNS records
- confirm provider account access
- run live inbound webhook cutover test
- move to final go or no-go validation

### If Path B
- define the tightly limited manual alpha scope
- assign manual intake owner
- confirm customer promise boundaries
- continue inbound cutover in parallel
- define the trigger for moving from Path B to real inbound

### If no decision
- continue team-owned prep work only
- avoid external promises dependent on unverified inbound readiness
- prepare a shorter re-ask or unblock follow-up

## 6. Check same-day execution readiness
Before ending the day, confirm:
- every immediate next action has an owner
- any founder-owned unblock is explicit
- launch timing constraints are written down
- no team is waiting on an implied instruction

## 7. Preserve the durable artifact set
Keep these aligned:
- `/docs/founder-launch-review-agenda.md`
- `/docs/founder-decision-call-note-template.md`
- `/docs/founder-launch-recommendation-memo.md`
- `/docs/founder-launch-decision-follow-up-checklist.md`

## Outcome rule
If the result is still undecided, default remains:
- no paid alpha cutover yet
- continue prep work that does not depend on inbound verification
- do not make external promises that assume inbound is live
