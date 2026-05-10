# Alpha Mixed Urgency Queue Triage Policy

**Document ID:** EMA-447  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Define how the launch-week queue should prioritize mixed urgency inbound work across customer urgency, confidence, and safety risk

---

## 1. Core Triage Order

Prioritize by this order:
1. safety risk
2. customer urgency and visible impact
3. low confidence or uncertain automation result
4. standard time sensitivity
5. routine low-risk backlog

If a task is high on multiple dimensions, treat it as front-of-queue work.

---

## 2. Mixed Urgency Rule

Do not let a merely urgent task outrank a safety-risk or trust-risk task.

Do not let a low-confidence task sit behind routine work if its outcome could be wrong in a customer-visible way.

---

## 3. Manual Override Rules

Manual override is allowed when:
- a founder-visible or customer-visible task would materially affect trust
- the reviewer sees a pattern the queue scoring does not capture
- a technically routine task becomes urgent because a customer is waiting live
- a low-volume but high-risk task needs immediate eyes-on review

Every manual override should be explainable in one line.

---

## 4. Escalation Triggers

Escalate when:
- the queue contains multiple high-risk items at once
- reviewers cannot resolve priority confidently
- the same uncertainty pattern is recurring
- customer urgency and safety risk are colliding in a way that needs explicit owner choice

---

## 5. Operator Rule

Mixed urgency is normal in alpha. The policy is to reduce downside first, then recover speed. Prioritize what can hurt trust, safety, or decision quality fastest.

---

## 6. Source Alignment

Built from:
- `docs/operations/PAID_ALPHA_REVIEW_QUEUE_PRIORITIZATION_RULES.md`
- `docs/operations/INBOUND_FIRST_50_TASKS_EXCEPTION_TRIAGE_LADDER.md`
- `docs/operations/PAID_ALPHA_REVIEW_SLA_AND_EXCEPTION_OWNERSHIP_MATRIX.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
