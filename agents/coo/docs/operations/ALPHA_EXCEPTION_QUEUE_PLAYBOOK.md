# Alpha Exception Queue Operations Playbook

**Document ID:** EMA-269  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give the operator the smallest daily exception-queue workflow for payments, routing, and quality escalations during alpha

---

## 1. Operating Rule

Any issue that cannot move cleanly through the normal alpha path goes into the exception queue the same day.

Do not leave payment, routing, or quality exceptions floating in chat or memory.

---

## 2. What Belongs in the Exception Queue

Put an item in the queue when any of these happen:
- payment authorization/capture/payout status is unclear or failed
- scope or handoff breaks routing to the next owner
- QA blocks a customer-facing send
- refund, credit, or dispute decision is unresolved
- customer trust risk is rising because timing or quality is uncertain
- no single owner is clear for the next action

If the issue can be resolved immediately by the current owner, resolve it and still log it if it materially affected delivery.

---

## 3. Intake Format

Every queue item should capture:
- customer
- exception type: payment / routing / quality
- summary of the problem
- current stage affected
- current owner
- next action
- deadline / SLA target
- escalation target if unresolved

Minimum shorthand format:

**Customer:**  
**Type:** Payment / Routing / Quality  
**Problem:**  
**Owner:**  
**Next action:**  
**Due by:**  
**Escalate to:**  

---

## 4. Ownership Rules

### Payment exceptions
Default owner: **COO / Ops Lead**  
Escalate to: COO, then Founder for trust/payment-critical cases

### Routing exceptions
Default owner: **COO**  
Escalate to: COO, then CRO/CPO/CTO depending on whether the break is commercial, scope, or system-driven

### Quality exceptions
Default owner: **CPO** for quality judgment, **COO** for operational follow-through  
Escalate to: CPO, then Founder if trust or top-severity customer impact is active

If ownership is unclear, COO owns the queue item until handoff is explicit.

---

## 5. SLA Targets

| Exception Type | Acknowledge | Owner Assigned | Next Action Set | Escalate If Unresolved |
|---|---:|---:|---:|---:|
| Payment | 1 hour | 2 hours | Same business day | 24 hours |
| Routing | 1 hour | 2 hours | Same business day | 24 hours |
| Quality | 1 hour | 2 hours | Same business day | Same day if send is blocked |

For red-risk or founder-sensitive cases, escalate immediately rather than waiting for the outer SLA.

---

## 6. Escalation Paths

### Payment
Ops Lead → COO → Founder

### Routing
COO → CRO / CPO / CTO as needed → Founder if customer path is blocked or trust risk rises

### Quality
Operator / reviewer → CPO → COO → Founder if customer trust or delivery viability is at risk

---

## 7. Daily Queue Review

**Frequency:** at least twice daily, plus end-of-day close  
**Owner:** COO

### Review steps
1. sort items by customer impact and deadline
2. clear anything that can be resolved immediately
3. ensure every open item has one owner and one next action
4. escalate anything past SLA or with growing trust risk
5. confirm customer communication if timing or outcome changed

---

## 8. End-of-Day Reconciliation

Before end of day, confirm for every open exception:
- [ ] owner is explicit
- [ ] next action is explicit
- [ ] customer update sent if needed
- [ ] escalation happened if SLA was missed
- [ ] item is either closed, carried forward, or escalated

The queue is not reconciled if an item remains open without owner, next action, or next review time.

---

## 9. End-of-Day Summary Format

**Closed today:**  
**Still open:**  
**Past SLA:**  
**Escalated today:**  
**Customer updates sent:**  
**Top risk for tomorrow:**  

---

## 10. Source Alignment

Built from:
- `docs/operations/ALPHA_PAYMENTS_SETTLEMENT_CHECKLIST.md`
- `docs/operations/ALPHA_QA_ESCALATION_CHECKLIST.md`
- `docs/operations/FIRST_CUSTOMER_EXCEPTION_LOG.md`
- existing routing, handoff, and launch-control materials

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
