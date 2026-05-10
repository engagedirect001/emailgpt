# Inbound Cutover Day Runbook

**Document ID:** EMA-403  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Give the paid-alpha team a lightweight runbook for first live inbound mail cutover with fallback ownership

---

## 1. Preflight Checks Before Switching Traffic

- [ ] confirm inbound route and target webhook are correct
- [ ] confirm Mailgun domain, route, and credential state are current
- [ ] confirm backend webhook handler is reachable and logging
- [ ] confirm queue intake is healthy and messages can be retried
- [ ] confirm manual fallback intake path is ready
- [ ] confirm customer-response coverage is staffed
- [ ] confirm rollback contact path is live

Do not switch inbound traffic until every required check is green or an explicit risk accept is recorded.

---

## 2. Fallback Ownership Matrix

| Failure Area | Primary Owner | Fallback Owner | Immediate Action |
|---|---|---|---|
| Mailgun routing failure | CTO | COO | pause cutover or rollback route, capture failing event |
| Backend webhook failure | CTO | COO | stop claiming success, verify endpoint/logs, route to fallback intake |
| Queue failure | CTO | COO | preserve raw inbound payload, switch to manual queue handling |
| Customer-response failure | CRO | COO | notify affected customer, use manual response path |

For alpha, COO is the operational fallback owner when the functional owner is unavailable or unresolved.

---

## 3. Rollback Triggers

Rollback or pause cutover if:
- inbound messages are not reaching the webhook reliably
- backend accepts traffic but processing is failing without fast fix
- queue delay or loss risks customer trust
- ownership is unclear during an active incident
- customer-facing response time is slipping without containment

If triggered, prefer controlled rollback over partial invisible failure.

---

## 4. First 60-Minute Monitoring Cadence

- **T+0**: confirm first live inbound event reached webhook and logs
- **T+5**: confirm event moved through queue and processing path
- **T+15**: confirm first customer-visible response or expected downstream result
- **T+30**: review error counts, retries, and manual exceptions
- **T+45**: verify no hidden backlog or silent failure pattern
- **T+60**: decide continue steady-state vs keep elevated monitoring

---

## 5. Operator Rule

During first cutover day, optimize for visible control, not automation purity. If any stage becomes ambiguous, preserve the inbound event, assign a fallback owner, and move to a reversible path.

---

## 6. Source Alignment

Built from:
- `docs/operations/MANUAL_INBOUND_FALLBACK_SOP.md`
- `docs/operations/ALPHA_OPERATOR_RUNBOOK.md`
- `docs/operations/FOUNDER_CUTOVER_FIRST_15_MIN_PLAYBOOK.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
