# First Day Checkpoint Cadence Escalation Thresholds

**Document ID:** EMA-521  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-08  
**Purpose:** Define when launch-day checkpoint cadence must tighten during instability

---

## Default Rule

Follow the standard cadence in `FIRST_DAY_OPERATIONS_CHECKPOINT_CADENCE.md` unless one or more escalation thresholds below are hit.

When a threshold is hit, compress checkpoints to every 15 minutes until the condition is contained and the team agrees the system is predictable again.

---

## Thresholds That Trigger Tighter Checkpoints

Tighten cadence immediately when any of these are true:
- intake posture changes from `open` to `cautious` or `paused`
- routing behavior becomes degraded, unpredictable, or unexplainable
- more than one active incident is open at the same time
- customer update backlog begins creating trust risk
- quality holds are increasing faster than they are being cleared
- the team cannot confirm current queue state confidently
- an incident changes from contained to expanding impact
- a manual fallback path is activated

---

## Who Must Join the Tighter Loop

Required participants:
- **COO** to run the loop and assign next actions
- **CTO** when the trigger involves inbound, routing, or system behavior
- **CRO** when customer comms risk or backlog is part of the trigger
- current incident owner for each open incident

If intake is paused, the pause decision owner must be explicitly present or named for the next review.

---

## What Must Be Reviewed In The Tight Loop

At each tightened checkpoint, review:
1. current intake posture
2. system health and whether behavior is now predictable
3. active incidents and containment progress
4. queue pressure and unresolved paused items
5. customer comms backlog and next outbound updates
6. exact owners and deadlines before the next 15-minute review

---

## Exit Rule

Return to the normal cadence only when:
- no threshold condition remains active,
- the team can explain current system behavior confidently,
- customer comms are caught up or controlled,
- and the COO confirms the tighter loop is no longer needed.

---

## Operator Rule

Do not debate sync frequency while instability is growing. If trust, clarity, or containment are slipping, tighten the loop first and relax it later.

---

## Source Alignment

Built from:
- `docs/operations/FIRST_DAY_OPERATIONS_CHECKPOINT_CADENCE.md`
- `docs/operations/FIRST_DAY_INTERNAL_ESCALATION_SUMMARY_TEMPLATE.md`
- `docs/operations/LAUNCH_DAY_STOP_INTAKE_RESUME_PROCEDURE.md`
- `docs/operations/LAUNCH_HOUR_INCIDENT_TRIAGE_BOARD.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-08*
