# Launch Day Shift-Change Handoff Template

**Document ID:** EMA-501  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-08  
**Purpose:** Give operators and incident owners a copy-paste handoff template for launch-day continuity

---

## Copy-Paste Template

```markdown
# Launch-Day Shift Handoff

## 1. Current System State
- Intake state: [open / cautious / paused]
- Routing state: [stable / degraded / paused]
- Quality state: [stable / holds active / degraded]
- Customer comms state: [current / delayed / backlog forming]

## 2. Active Incidents
- Incident:
  - bucket:
  - owner:
  - current impact:
  - containment status:
  - next update time:

## 3. Paused Items
- Item:
  - why paused:
  - unblock owner:
  - next review time:

## 4. Customer Comms Status
- Customers updated since last shift:
- Customers waiting on update:
- next outbound messages required:
- owner for next customer updates:

## 5. Next Required Checks
- [ ]
- [ ]
- [ ]

## 6. Stop-Intake / Resume Status
- current intake posture:
- reason:
- next decision owner:
- resume criteria still open, if any:

## 7. Baton Ownership
- current operator:
- next operator:
- incidents transferring ownership:
- exact next actions handed off:

## 8. Risks To Watch Next
- 
- 
- 
```

---

## Use Rules

- Fill this at every launch-day shift change or operator swap.
- Keep it short, factual, and live-useful.
- If there are no active incidents, say `none` explicitly.
- If intake is paused, the resume owner and next review time must be present.

---

## Operator Rule

A handoff is not complete until the next operator can answer, without guessing:
- what state the system is in,
- what is broken or paused,
- who owns each open thread,
- what must happen next,
- and when the next check occurs.

---

## Source Alignment

Built from:
- `docs/operations/FIRST_DAY_OPERATIONS_HANDOFF_PROTOCOL.md`
- `docs/operations/LAUNCH_DAY_STOP_INTAKE_RESUME_PROCEDURE.md`
- `docs/operations/LAUNCH_HOUR_INCIDENT_TRIAGE_BOARD.md`
- `docs/operations/CUSTOMER_STATUS_UPDATE_TEMPLATES.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-08*
