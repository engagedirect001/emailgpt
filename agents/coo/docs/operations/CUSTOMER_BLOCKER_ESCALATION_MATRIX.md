# Customer Blocker-Escalation Matrix for Manual Alpha Delivery

**Document ID:** EMA-165  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Give the team a practical escalation grid for customer-facing delivery blockers during manual alpha operations

---

## 1. Purpose

This matrix defines:
- blocker severity levels,
- who owns response,
- how quickly the team must act,
- when the customer must be updated.

Use it when delivery flow is disrupted across intake, kickoff, active work, approval, or delivery.

---

## 2. Severity Levels

| Level | Meaning |
|------|---------|
| **B1 Low** | Minor blocker, low trust risk, work can continue or recover easily |
| **B2 Medium** | Meaningful blocker with timing or coordination impact |
| **B3 High** | Active blocker threatening delivery, trust, or a promised milestone |
| **B4 Critical** | Immediate risk to customer trust, money, strategic relationship, or delivery continuity |

---

## 3. Blocker Matrix by Stage

| Stage | Example Blocker | Severity | Owner | Response Time | Customer Update Expectation |
|------|-----------------|----------|-------|---------------|-----------------------------|
| Intake | Missing basic request context | B1 | CRO | Same business day | Update if customer action needed |
| Intake | No clear owner after request received | B2 | COO | Same business day | Update only if customer timing affected |
| Kickoff | Payment mismatch blocks launch | B3 | COO | Within 4h | Same-day customer update |
| Kickoff | Required assets missing | B2 | CRO + COO | Same business day | Ask customer same day |
| Work in Progress | Provider/task owner blocked on customer answer | B2 | COO | Same business day | Same-day update if timing affected |
| Work in Progress | Execution path fails, no recovery yet | B3 | COO + CPO | Within 4h | Immediate customer notice if milestone slips |
| Approval / Review | Customer approval required but absent | B2 | CRO | Within 1 business day | Reminder within 1 business day |
| Approval / Review | Output quality concern found before delivery | B3 | COO | Same day | Update customer if delivery timing changes |
| Delivery | Deliverable not ready by promised time | B3 | COO | Immediate triage | Same-day delay notice |
| Delivery | Strategic account at risk / severe trust event | B4 | Founder + COO | Immediate | Immediate high-touch update |

---

## 4. Owner Rules

| Situation | Primary Owner |
|----------|---------------|
| Communication clarity / reassurance | CRO |
| Delivery flow / execution recovery | COO |
| Product or routing failure | CPO |
| Strategic or reputational escalation | Founder + COO |

Rule: every blocker must have one active owner, even if multiple people are involved.

---

## 5. Response Time Rules

### B1 Low
- act within same business day
- no escalation unless it begins affecting timing or customer clarity

### B2 Medium
- act within same business day
- escalate if unresolved by next business checkpoint

### B3 High
- begin recovery within 4 hours
- customer update same day if delivery, timing, or trust is affected
- escalate internally if no credible recovery path exists

### B4 Critical
- immediate owner assignment
- immediate internal escalation
- immediate customer communication plan
- founder visibility required

---

## 6. Customer Update Rules

### Update Customer Immediately When
- a promised milestone will be missed
- payment or launch issue blocks kickoff
- active delivery has no credible path forward
- trust, timing, or quality is materially affected

### Update Customer Same Business Day When
- recovery path exists but timing changed
- customer input is needed to unblock work
- approval, review, or missing asset gap affects progress

### No Immediate Update Needed When
- blocker is internal only,
- no customer promise is at risk,
- team can recover before the next promised checkpoint.

If uncertain, err toward a short proactive update.

---

## 7. Escalation Triggers

Escalate up one level when:
- response time is missed,
- blocker survives past one business checkpoint,
- customer trust becomes at risk,
- financial or strategic exposure increases,
- the same blocker repeats.

### Escalation Path
- B1 → B2: CRO or COO review
- B2 → B3: COO ownership required
- B3 → B4: Founder visibility required

---

## 8. Practical Usage Rules

When a blocker appears:
1. classify it B1 to B4,
2. assign one owner,
3. set response deadline,
4. decide whether customer update is required,
5. log it in the exception log,
6. update board risk level if active.

If no one can say who owns the blocker or when the next action happens, the blocker is not under control.

---

## 9. Alignment Notes

Use together with:
- `docs/operations/CUSTOMER_STATUS_UPDATE_TEMPLATES.md`
- `docs/operations/CUSTOMER_SILENCE_ESCALATION_RULES.md`
- `docs/operations/FIRST_CUSTOMER_DAILY_OPS_RUNBOOK.md`
- `docs/operations/FIRST_CUSTOMER_EXCEPTION_LOG.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
