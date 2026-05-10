# Manual Alpha Customer Milestone Tracker Template

**Document ID:** EMA-198  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Give the team a simple structure for tracking active customer progress during manual alpha delivery

---

## 1. Goal

Use this tracker to maintain a live view of each active alpha customer.

It should make it easy to see:
- current stage,
- current owner,
- blocker state,
- next checkpoint,
- confidence on timing.

Keep it lightweight enough to update manually.

---

## 2. Suggested Stages

Use the stage labels that best fit the customer path:
- Handoff complete
- Kickoff ready
- Kickoff completed
- Delivery in progress
- Waiting on customer
- Blocked
- Final review
- Complete

If needed, add a sub-status, but keep the main stage simple.

---

## 3. Tracker Fields

| Customer | Current Stage | Current Milestone | Delivery Owner | Customer Owner | Blocker State | Next Checkpoint | Timing Confidence | Next Action |
|---------|---------------|------------------|----------------|----------------|---------------|-----------------|------------------|-------------|
|         |               |                  |                |                |               |                 |                  |             |
|         |               |                  |                |                |               |                 |                  |             |
|         |               |                  |                |                |               |                 |                  |             |

---

## 4. Field Definitions

### Customer
Company or account name.

### Current Stage
The highest-level state of the engagement.

### Current Milestone
The specific output, checkpoint, or phase currently in motion.

### Delivery Owner
Person accountable for moving the work forward.

### Customer Owner
Person accountable for external communication.

### Blocker State
Use one of:
- None
- Low
- Medium
- High
- Waiting on customer

If blocked, link to the blocker log or note the issue clearly.

### Next Checkpoint
The next scheduled customer or internal review point.

### Timing Confidence
Use a simple label:
- Green, on track
- Yellow, at risk
- Red, off track

### Next Action
The single next concrete move needed to keep progress alive.

---

## 5. Update Rules

Update the tracker when any of these happen:
- kickoff completes,
- a checkpoint meeting ends,
- a blocker is opened or cleared,
- timeline confidence changes,
- ownership changes,
- the next checkpoint changes.

Do not let the tracker go stale for more than one business day on an active customer.

---

## 6. Review Cadence

Minimum review rhythm:
- active customers: review daily
- blocked customers: review daily until clear owner and next action exist
- low-activity customers: review at each scheduled checkpoint

---

## 7. Escalation Triggers

Escalate when:
- timing confidence turns red,
- blocker state becomes high,
- next checkpoint is unknown,
- no owner is clear,
- there is no credible next action,
- customer silence exceeds the allowed rule.

---

## 8. Alignment Notes

Use together with:
- `docs/operations/KICKOFF_MEETING_AGENDA.md`
- `docs/operations/DELIVERY_CHECKPOINT_AGENDA.md`
- `docs/operations/CUSTOMER_BLOCKER_ESCALATION_MATRIX.md`
- `docs/operations/CUSTOMER_CHECKPOINT_CADENCE.md`
- `docs/operations/CUSTOMER_SILENCE_ESCALATION_RULES.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
