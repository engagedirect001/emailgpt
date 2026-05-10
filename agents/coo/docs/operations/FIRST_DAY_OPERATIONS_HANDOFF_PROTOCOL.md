# First Day Operations Handoff Protocol

**Document ID:** EMA-489  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-08  
**Purpose:** Coordinate intake review, routing, and outbound customer communication during launch-day operations

---

## 1. Baton Ownership by Stage

| Stage | Primary Owner | Handoff Trigger | Next Owner |
|---|---|---|---|
| Inbound arrival / intake capture | COO | request captured and owner assigned | intake reviewer |
| Intake review | COO | request understood enough to route, pause, or clarify | routing owner or customer comms owner |
| Routing / execution start | CTO or assigned ops owner | route confirmed and work path started | customer comms owner or quality hold owner |
| Customer update | CRO | customer needs status, clarification, or next expectation | next active operational owner |
| Quality hold | COO | output or route needs human check before release | CRO after resolution |

If ownership is unclear at any point, COO temporarily holds the baton until reassigned explicitly.

---

## 2. Timing Expectations

- inbound arrival captured immediately
- named owner assigned within 5 minutes
- intake review decision within 15 minutes during active launch windows
- customer update sent whenever status meaningfully changes or a clarification is required
- paused or held work gets a next-check time before handoff ends

---

## 3. What Must Be Logged

Every handoff must log:
- current request state
- current owner
- next owner
- reason for handoff
- exact next action
- next check time

No handoff is complete without all six fields.

---

## 4. State-Specific Rules

### Paused
- log why the task is paused
- assign owner for unblock
- set next review time

### Clarified
- log the exact question sent or answer received
- confirm who resumes once clarification lands

### Rerouted
- log why the route changed
- confirm the new route owner accepted it

### Manual review
- log why automation or standard routing was not enough
- assign review owner and release condition

---

## 5. Customer Update Rule

CRO owns outbound customer communication by default.

If CRO is unavailable, COO sends the update and records the promised next checkpoint.

Never let a baton handoff happen without deciding whether the customer also needs an update.

---

## 6. Operator Rule

Launch-day handoffs must be explicit, short, and logged in real time. The goal is zero dropped ownership between intake, routing, and customer communication.

---

## 7. Source Alignment

Built from:
- `docs/operations/FIRST_CUSTOMER_ACTIVATION_DRILL.md`
- `docs/operations/FIRST_CUSTOMER_HANDOFF_BOARD.md`
- `docs/operations/CUSTOMER_STATUS_UPDATE_TEMPLATES.md`
- `docs/operations/RISK_OWNER_HANDOFF_RULES.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-08*
