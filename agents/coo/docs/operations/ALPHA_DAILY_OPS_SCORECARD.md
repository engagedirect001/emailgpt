# Alpha Daily Operations Scorecard

**Document ID:** EMA-274  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give the operator a concise daily scorecard for blockers, exceptions, and customer-impacting risk during alpha

---

## 1. Operating Rule

Review this scorecard every day before active customer work begins and again before end-of-day close.

The scorecard is meant to surface what needs intervention now, not create reporting overhead.

---

## 2. Daily Review Sections

### A. Inbound Blockers
Check:
- new requests stuck without owner
- intake items missing required inputs
- quote or kickoff blocked by unanswered dependency

Watch threshold:
- **Green:** 0 blocked inbound items
- **Yellow:** 1 to 2 blocked inbound items
- **Red:** 3+ blocked inbound items or any blocker older than 1 business day

### B. Exception Queue
Check:
- open payment exceptions
- open routing exceptions
- open quality exceptions
- any item without owner or next action

Watch threshold:
- **Green:** all exceptions owned and within SLA
- **Yellow:** 1+ item nearing SLA or missing customer update
- **Red:** any item past SLA, unowned, or trust-sensitive

### C. Delivery Risk
Check:
- customers with red timing confidence
- high-severity risks still open
- repeated risk on the same customer

Watch threshold:
- **Green:** no red-risk customer
- **Yellow:** 1 customer at risk but with active mitigation
- **Red:** any customer with no credible path to next milestone

### D. Payment Issues
Check:
- uncaptured authorizations
- refund/credit decisions pending
- payouts held past expected window
- dispute or chargeback signals

Watch threshold:
- **Green:** no unresolved payment exceptions
- **Yellow:** 1 to 2 payment items pending within policy window
- **Red:** any disputed, stale, or trust-sensitive payment item without clear owner

### E. Customer-Impacting Incidents
Check:
- missed commitments
- blocked customer-facing send
- quality rejection or major revision request
- customer confusion or dissatisfaction signal

Watch threshold:
- **Green:** no active customer-impacting incident
- **Yellow:** incident exists but customer has been updated and recovery path is active
- **Red:** any customer-impacting incident without same-day recovery owner or update

---

## 3. Daily Scorecard Table

| Section | Status (G/Y/R) | Count | Top Issue | Owner | Next Action |
|---|---|---:|---|---|---|
| Inbound blockers |  |  |  |  |  |
| Exception queue |  |  |  |  |  |
| Delivery risk |  |  |  |  |  |
| Payment issues |  |  |  |  |  |
| Customer-impacting incidents |  |  |  |  |  |

---

## 4. Escalation Triggers

Escalate immediately if:
- any section turns Red
- any issue is unowned
- any customer-impacting issue lacks a same-day update
- payment or quality issue creates trust risk
- the same issue repeats across multiple days without progress

Default escalation path:
- COO first
- then CRO / CPO / CTO by function
- Founder for trust, payment, or launch-critical Red items

---

## 5. Recommended Review Cadence

### Morning review, 10 to 15 minutes
- update all five sections
- identify today’s top risks
- assign same-day owners and next actions

### Midday check, 5 minutes
- confirm Red and Yellow items are moving
- send customer updates if timing changed

### End-of-day close, 10 minutes
- confirm what closed
- carry forward only items with owner and next step
- escalate any stale issue before end of day

---

## 6. Daily Summary Format

**Overall status:** Green / Yellow / Red  
**Top blocker:**  
**Top exception:**  
**Top customer risk:**  
**Payment watch item:**  
**Customer-impacting issue:**  
**Escalations made today:**  
**Top risk for tomorrow:**  

---

## 7. Source Alignment

Built from:
- `docs/operations/ALPHA_EXCEPTION_QUEUE_PLAYBOOK.md`
- `docs/operations/CUSTOMER_STATUS_BOARD_TEMPLATE.md`
- `docs/operations/CUSTOMER_RISK_REGISTER_TEMPLATE.md`
- `docs/operations/CUSTOMER_BLOCKER_ESCALATION_MATRIX.md`
- `docs/operations/ALPHA_PAYMENTS_SETTLEMENT_CHECKLIST.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
