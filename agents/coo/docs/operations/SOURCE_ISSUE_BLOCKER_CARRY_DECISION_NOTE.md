# Source Issue Blocker Carry Decision Note

**Document ID:** EMA-397  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Tell the operator when repeated review or recovery churn should stop and the source issue should carry the blocker directly

---

## Stop Conditions

Stop creating or cycling review/recovery work when:
- the same missing dependency is still unresolved
- the next action is still owned by the source issue path
- repeated review adds no new decision or new evidence
- the operator is restating the same unblock ask each cycle

When these conditions hold, the blocker should live on the source issue.

---

## What To Preserve On The Source Issue

Preserve directly on the source issue:
- exact unresolved blocker
- current owner of the unblock
- latest confirmed state
- exact next ask
- downstream impact if still blocked
- next review point, only if useful

Do not force the next run to reconstruct this from side issues.

---

## Operator Rule

Prefer one clear blocked source issue over multiple churn artifacts that repeat the same state.

If no new work can happen until the same missing answer arrives, carry the blocker on the source issue and stop the recovery loop.

---

## When To Reopen Review

Reopen review or recovery only when:
- new evidence arrives
- the blocker owner changes
- the unblock path changes
- the source issue is ready for a fresh execution check

---

## Source Alignment

Built from:
- `docs/operations/CTO_COMPACTION_WEBHOOK_FOLLOWUP_FALLBACK_FLOW.md`
- `docs/operations/FOUNDER_BLOCKER_ESCALATION_DECISION_TREE.md`
- `docs/operations/RISK_REVIEW_CADENCE_TEMPLATE.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
