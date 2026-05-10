# Launch Week Mixed Risk Queue Prioritization

**Document ID:** EMA-457  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Define how launch-week queues should prioritize inbound tasks across urgency, confidence, customer impact, and safety risk

---

## 1. Priority Stack

Rank tasks in this order:
1. safety risk
2. customer impact and trust exposure
3. low confidence or uncertain result quality
4. urgency and time sensitivity
5. normal low-risk throughput work

If a task ranks high in more than one category, it should jump the queue.

---

## 2. Mixed Risk Rule

A fast-moving task should not outrank a safer but more consequential task if the downside of delay is higher.

Low-confidence work with customer visibility should be reviewed before routine urgent work that is already well understood.

---

## 3. Override Rules

Override the default order when:
- a founder-visible or customer-visible task creates outsized trust risk
- a new pattern appears that the normal ranking does not capture
- a task looks routine in metadata but risky in operator judgment
- several medium-risk items combine into a higher-pattern risk

Document the override in one sentence.

---

## 4. Escalation Rules

Escalate when:
- two or more high-risk tasks compete for first attention
- reviewers cannot agree on the safer ordering
- the same mixed-risk pattern repeats
- queue pressure is likely to force an SLA miss on a trust-sensitive item

Escalate to Founder if the ordering choice changes launch risk, go/no-go posture, or customer trust exposure materially.

---

## 5. Operator Rule

During launch week, prioritize by downside avoided, not by queue age alone. The right order is the one that reduces trust, safety, and ambiguity risk fastest.

---

## 6. Source Alignment

Built from:
- `docs/operations/ALPHA_MIXED_URGENCY_QUEUE_TRIAGE_POLICY.md`
- `docs/operations/LAUNCH_WEEK_REVIEW_QUEUE_ORDERING_AND_ESCALATION_RULES.md`
- `docs/operations/PAID_ALPHA_REVIEW_QUEUE_PRIORITIZATION_RULES.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
