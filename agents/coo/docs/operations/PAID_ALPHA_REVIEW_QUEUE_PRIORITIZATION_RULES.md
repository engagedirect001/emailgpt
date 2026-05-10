# Paid Alpha Review Queue Prioritization Rules

**Document ID:** EMA-439  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Define how launch-week review queues should prioritize tasks by urgency, confidence, customer impact, and safety risk

---

## Priority Order

Review tasks in this order:
1. highest safety risk
2. highest customer-impact risk
3. lowest confidence output or operator certainty
4. highest urgency or time sensitivity
5. routine low-risk items

If a task scores high on more than one dimension, it moves to the front immediately.

---

## Sorting Rules

- **Safety risk first**: any task with possible unsafe or harmful outcome outranks all normal work
- **Customer impact second**: customer-visible failure or trust risk outranks internal convenience
- **Low confidence third**: uncertain output, unclear routing, or shaky automation result should be reviewed early
- **Urgency fourth**: imminent deadlines or waiting customers rise above backlog maintenance

---

## Tie-Break Rules

When two tasks look similar, break ties in this order:
1. founder-visible or customer-visible first
2. newer workflow or changed automation first
3. task with prior exception history first
4. older waiting item first

---

## Manual Escalation Triggers

Escalate manually if:
- the reviewer cannot judge correctness confidently
- the task combines low confidence with customer risk
- multiple tasks show the same questionable pattern
- the queue suggests the system is drifting, not just one task failing

---

## Operator Rule

Launch-week prioritization is about downside control, not fairness. Pull forward the work most likely to hurt trust, safety, or decision quality if left unchecked.

---

## Source Alignment

Built from:
- `docs/operations/LAUNCH_WEEK_QUALITY_REVIEW_QUEUE_POLICY.md`
- `docs/operations/PAID_ALPHA_REVIEW_SLA_AND_EXCEPTION_OWNERSHIP_MATRIX.md`
- `docs/operations/ALPHA_EXCEPTION_QUEUE_PLAYBOOK.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
