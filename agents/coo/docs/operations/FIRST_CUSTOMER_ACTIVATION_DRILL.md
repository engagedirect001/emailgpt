# First Customer Activation Drill

**Document ID:** EMA-475  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-08  
**Purpose:** Give the team one launch-ready drill for activating the first paid-alpha customer without relying on memory or ad hoc coordination

---

## 1. Activation Sequence

1. **Payment received**
   - confirm payment is successful and logged
2. **Task accepted**
   - confirm one named owner and customer acknowledgment
3. **Routing started**
   - confirm intake path, queue path, or manual fallback path is active
4. **Customer updated**
   - confirm the customer has a status update and next expectation

Do not advance silently between steps. Each step needs an explicit owner and confirmation.

---

## 2. Escalation Owner Matrix

| Situation | Primary Owner | Fallback Owner | Immediate Action |
|---|---|---|---|
| Support/customer issue | CRO | COO | acknowledge customer, set expectation, preserve trust |
| Queue exception | CTO | COO | contain the queue issue, preserve payload, switch to manual path if needed |
| Quality hold | COO | CPO | pause release of questionable output, review before customer exposure |
| Stop-ship call | COO | Founder | halt expansion or traffic, switch to safest reversible path |

---

## 3. Launch-Hour Checklist

- [ ] confirm payment and activation trigger are valid
- [ ] confirm first task is accepted by a named owner
- [ ] confirm routing path is working, automated or manual
- [ ] confirm customer has received the correct acknowledgment
- [ ] confirm escalation owners are reachable
- [ ] confirm fallback path is ready if automation misbehaves

---

## 4. First 60-Minute Monitoring Cadence

- **T+0**: payment and activation confirmed
- **T+5**: task accepted and owner assigned
- **T+15**: routing path verified, queue or manual
- **T+30**: quality and exception scan
- **T+45**: customer trust/status check
- **T+60**: decide steady-state vs keep elevated monitoring

---

## 5. What Remains Manual in Week One

Manual in week one:
- customer acknowledgment checks
- fallback intake if routing is unstable
- exception triage for ambiguous tasks
- handoff confirmation across ops, support, and product

Do not assume automation completeness during the first customer drill.

---

## 6. Handoff Rule

Each handoff must include:
- current customer state
- current owner
- blocker or exception, if any
- exact next action
- next check time

If any of those are missing, the handoff is incomplete.

---

## 7. Source Alignment

Built from:
- `docs/operations/CUSTOMER_ACTIVATION_CHECKLIST.md`
- `docs/operations/INBOUND_LAUNCH_HOUR_CHECKLIST.md`
- `docs/operations/PAID_ALPHA_SUPPORT_ESCALATION_RUNBOOK.md`
- `docs/operations/FIRST_CUSTOMER_DAILY_OPS_RUNBOOK.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-08*
