# Paid Alpha Review SLA and Exception Ownership Matrix

**Document ID:** EMA-435  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Define launch-week timing targets, ownership, and escalation cutoffs for manual review, quality escalations, and routing exceptions

---

## SLA and Ownership Matrix

| Work Type | Timing Target | Primary Owner | Fallback Owner | Escalation Cutoff |
|---|---|---|---|---|
| Manual review queue item | first touch within 15 min during active launch windows | COO | CRO | escalate if untouched past 15 min and customer risk is rising |
| Quality escalation | triage within 10 min, decision within 30 min | COO | Founder | escalate if defect pattern repeats or trust risk is unclear |
| Routing exception | containment within 10 min | CTO | COO | escalate if route remains unstable past 10 min |
| Customer-impact exception | acknowledgement within 15 min | CRO | COO | escalate if customer-facing effect is unresolved past 30 min |

---

## Ownership Rule

- **COO** owns operational flow, review discipline, and containment
- **CTO** owns routing and technical-path failures
- **CRO** owns customer-facing response and trust repair
- **Founder** is escalated when launch risk, trust risk, or scope-of-decision exceeds the standing playbook

If ownership is ambiguous in the moment, COO becomes temporary owner until reassigned clearly.

---

## Escalation Cutoff Rule

Escalate early when:
- the SLA target is already missed
- the same exception pattern is recurring
- customer trust risk is increasing faster than the team can contain it
- the next owner or decision is unclear

---

## Operator Rule

Launch-week SLAs are for forcing action, not for reporting after the fact. If a target looks likely to miss, escalate before the breach, not after it.

---

## Source Alignment

Built from:
- `docs/operations/LAUNCH_WEEK_QUALITY_REVIEW_QUEUE_POLICY.md`
- `docs/operations/PAID_ALPHA_INCIDENT_COMMAND_FLOW.md`
- `docs/operations/SLA_DEFINITIONS.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
