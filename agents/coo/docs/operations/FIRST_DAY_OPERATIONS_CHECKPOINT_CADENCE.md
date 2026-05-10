# First Day Operations Checkpoint Cadence

**Document ID:** EMA-515  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-08  
**Purpose:** Give the team a simple repeatable sync rhythm for launch-day stabilization

---

## Checkpoint Timing

- **Pre-cutover**: 30 minutes before switching live traffic
- **Launch checkpoint**: at cutover start
- **T+15**: first stabilization review
- **T+30**: second stabilization review
- **T+60**: first-hour review
- **Then every 60 minutes** until the team agrees the system is stable enough to relax cadence

If incident pressure rises, move back to every 15 minutes.

---

## What To Review At Every Checkpoint

1. system health
2. intake posture, open / cautious / paused
3. queue status and backlog pressure
4. active incidents and containment status
5. customer comms status and next outbound updates
6. next owner actions and next checkpoint time

---

## Pre-Cutover Focus

Review:
- readiness state
- fallback path readiness
- escalation owner availability
- stop-intake trigger awareness

---

## Early Stabilization Focus

Review:
- whether routing and intake are behaving predictably
- whether quality holds are increasing or shrinking
- whether customer updates are keeping pace with live events
- whether cadence should tighten or relax

---

## Operator Rule

Checkpoint cadence is a control loop, not a meeting ritual. If the system is unstable, shorten the loop. If the system is calm and understood, keep it light but explicit.

---

## Source Alignment

Built from:
- `docs/operations/FIRST_DAY_INTERNAL_ESCALATION_SUMMARY_TEMPLATE.md`
- `docs/operations/LAUNCH_DAY_SHIFT_CHANGE_HANDOFF_TEMPLATE.md`
- `docs/operations/LAUNCH_DAY_STOP_INTAKE_RESUME_PROCEDURE.md`
- `docs/operations/LAUNCH_HOUR_INCIDENT_TRIAGE_BOARD.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-08*
