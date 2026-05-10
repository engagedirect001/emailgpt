# Launch Week Review Queue Ordering and Escalation Rules

**Document ID:** EMA-449  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Define how launch-week review queues should order work across urgency, confidence, customer impact, and safety risk, including manual overrides and escalation triggers

---

## 1. Queue Ordering Rules

Order work in this sequence:
1. safety-risk items
2. customer-impact or trust-risk items
3. low-confidence or unclear-result items
4. urgent deadline-sensitive items
5. routine low-risk work

If a task is high on more than one dimension, move it to the front immediately.

---

## 2. Ordering Guardrails

- urgent does not outrank unsafe
- fast does not outrank trustworthy
- routine volume does not crowd out ambiguous high-risk work
- low-confidence customer-visible work should be reviewed before stable backlog items

---

## 3. Manual Override Rules

Manual override is allowed when:
- a founder-visible or customer-visible task has disproportionate trust impact
- the queue score misses a real-world urgency signal
- a reviewer sees pattern risk that is not yet reflected in queue metadata
- a routine-seeming item becomes high stakes because of timing or customer context

Record the override reason in one sentence.

---

## 4. Escalation Triggers

Escalate when:
- the queue contains multiple high-risk items simultaneously
- reviewers disagree on ordering for a trust- or safety-sensitive task
- the same low-confidence pattern is recurring
- a task is likely to miss SLA unless reprioritized immediately

Escalate to Founder when launch posture, trust risk, or stop-ship judgment is implicated.

---

## 5. Operator Rule

Launch-week ordering is a control mechanism, not a fairness system. Pull forward the work most likely to create irreversible customer, safety, or trust damage if delayed.

---

## 6. Source Alignment

Built from:
- `docs/operations/PAID_ALPHA_REVIEW_QUEUE_PRIORITIZATION_RULES.md`
- `docs/operations/ALPHA_MIXED_URGENCY_QUEUE_TRIAGE_POLICY.md`
- `docs/operations/PAID_ALPHA_REVIEW_SLA_AND_EXCEPTION_OWNERSHIP_MATRIX.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
