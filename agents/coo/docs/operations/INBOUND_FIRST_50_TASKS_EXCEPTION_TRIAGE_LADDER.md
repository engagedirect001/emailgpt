# Inbound First 50 Tasks Exception Triage Ladder

**Document ID:** EMA-414  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Give the alpha team a clear triage ladder for exceptions during the first 50 live inbound tasks

---

## Severity Ladder

| Severity | Example | Owner | Response Timing | Action |
|---|---|---|---|---|
| Sev 1, critical | message loss, wrong customer handling, unsafe automation behavior | COO + CTO | immediate, within 5 min | pause automation, preserve payload, escalate fast |
| Sev 2, major | processing stuck, queue delays, repeated retries, missing downstream result | CTO, COO fallback | within 15 min | contain issue, switch to manual fallback if needed |
| Sev 3, moderate | single-task failure with preserved payload, operator recoverable formatting/routing issue | COO | within 30 min | triage manually, log pattern, keep close watch |
| Sev 4, minor | cosmetic logging gap, non-blocking alert noise, one-off recoverable operator confusion | COO | within same review cycle | document and continue |

---

## Ownership Rule

- **CTO** owns technical path failures
- **COO** owns operational containment and fallback continuity
- **Founder** is escalated when the exception changes launch risk, customer trust risk, or requires a decision outside the standing playbook

If ownership is unclear during live handling, COO is the immediate fallback owner until reassigned.

---

## Pause Automation Thresholds

Pause automation if:
- a task is lost or untraceable
- the wrong customer outcome is possible
- the same major exception repeats across multiple live tasks
- the team cannot explain current system behavior confidently

During pause, preserve raw inbound data and switch to the safest manual path.

---

## Founder Escalation Thresholds

Escalate to Founder if:
- customer trust or launch credibility is materially at risk
- a decision is needed that changes cutover scope or rollback choice
- repeated exceptions show the launch path is not stable enough to continue

---

## Operator Rule

For the first 50 tasks, bias toward fast containment over throughput. The goal is controlled learning, not maximum automation volume.

---

## Source Alignment

Built from:
- `docs/operations/INBOUND_LAUNCH_HOUR_CHECKLIST.md`
- `docs/operations/ALPHA_EXCEPTION_QUEUE_PLAYBOOK.md`
- `docs/operations/MANUAL_INBOUND_FALLBACK_SOP.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
