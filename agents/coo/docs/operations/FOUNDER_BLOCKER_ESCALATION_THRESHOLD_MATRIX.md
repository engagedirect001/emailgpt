# Founder-Owned Blocker Escalation Threshold Matrix

**Document ID:** EMA-344  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give the operator a tiny threshold matrix for repeated hourly review of a founder-owned cutover blocker

---

## Threshold Matrix

| Case | Meaning | Next Operator Action |
|---|---|---|
| No change | No material change since last hour, same blocker and same impact | Update log, keep next review time, do not resend long escalation |
| Partial answer | Founder replied but the blocker is only partly resolved | Clarify the remaining exact missing answer and send one focused follow-up |
| Conflicting answer | Guidance conflicts with prior direction or another function’s assumption | Pause ambiguous execution, summarize conflict, escalate for explicit resolution |
| Silent founder | No answer and decision deadline or customer impact is approaching | Re-escalate with concise current impact, deadline, and fallback recommendation |

---

## Operator Rule

Use the smallest action that matches the case.

Do not escalate again for a no-change hour unless the deadline, impact, or escalation threshold changed.

---

## Source Alignment

Built from:
- `docs/operations/FOUNDER_BLOCKER_HOURLY_REVIEW_TEMPLATE.md`
- `docs/operations/FOUNDER_BLOCKER_DELTA_NOTE_TEMPLATE.md`
- `docs/operations/FOUNDER_CUTOVER_FOLLOWUP_CHECKLIST.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
