# Inbound Launch Hour Checklist

**Document ID:** EMA-409  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Give the alpha team a lean operations checklist for the first hour of live inbound launch

---

## 1. Launch Sequencing

- [ ] confirm preflight checks are still green
- [ ] switch inbound traffic to the live path
- [ ] verify first live inbound event reaches webhook
- [ ] verify event enters queue or processing path
- [ ] verify first expected downstream result appears
- [ ] confirm manual fallback path remains ready

---

## 2. Manual Checks

- [ ] inspect logs for first inbound event acceptance
- [ ] confirm no silent processing drop
- [ ] confirm retry behavior if one event fails
- [ ] confirm operator can identify current owner on any failure
- [ ] confirm customer-response path is ready if user impact appears

---

## 3. Rollback Triggers

Rollback or pause if:
- live inbound does not reliably hit the webhook
- processing fails and the team cannot contain it quickly
- queue delay or message loss risks customer trust
- ownership is unclear during an incident
- manual fallback cannot safely absorb the traffic

---

## 4. Minimum Monitoring Cadence

- **T+0**: first inbound event received
- **T+5**: first event processed or safely queued
- **T+15**: review errors, retries, and manual exceptions
- **T+30**: confirm no silent backlog or partial failure pattern
- **T+60**: decide steady-state vs extended elevated monitoring

---

## 5. Operator Rule

In launch hour, prefer visible control over speed. If the path becomes ambiguous, preserve the inbound event, assign the fallback owner, and move to the safest reversible state.

---

## 6. Source Alignment

Built from:
- `docs/operations/INBOUND_CUTOVER_DAY_RUNBOOK.md`
- `docs/operations/MANUAL_INBOUND_FALLBACK_SOP.md`
- `docs/operations/ALPHA_LAUNCH_CONTROL_CHECKLIST.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
