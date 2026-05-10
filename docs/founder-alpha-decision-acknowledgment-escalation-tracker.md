# Founder Alpha Decision Acknowledgment Escalation Tracker
*Created: 2026-05-04*
*Issue: EMA-244*

## Use
Use this when a stakeholder still has not acknowledged the founder alpha decision after the normal follow-up sequence.

This tracker is for unresolved cases only. It should stay smaller and sharper than the main acknowledgment tracker.

---

## Escalation table

| Stakeholder | Original route | Last contact | Escalation owner | Escalation path | Due time | Disposition |
|---|---|---|---|---|---|---|
| [Name] | direct note / team announcement / founder briefing | [timestamp + latest message type] | Chief of Staff / Founder / COO / CTO | re-ping / fallback owner / delayed briefing / route-around | [time / checkpoint] | acknowledged / delayed / rerouted / no longer needed |
| [Name] |  |  |  |  |  |  |
| [Name] |  |  |  |  |  |  |

---

## Field rules

### Original route
Record how the stakeholder first received the decision.

Examples:
- internal announcement
- direct founder note
- Chief of Staff follow-up
- same-day briefing

### Last contact
Capture the most recent touch clearly enough that the next operator does not need to reconstruct the thread.

Format:
- date or time
- who sent it
- which step it was, such as first follow-up, escalation follow-up, or last-call

### Escalation owner
This is the person currently responsible for resolving the silence.

Default owner:
- **Chief of Staff** unless the escalation now clearly belongs to the founder or a functional owner

### Escalation path
Use one clear route only.

Recommended values:
- **re-ping** when a fast confirmation is still likely
- **fallback owner** when execution cannot wait
- **delayed briefing** when the person is unavailable but does not block same-day work
- **route-around** when the team must proceed without that acknowledgment

### Due time
Set the real decision point for the escalation.
Do not leave this blank if the unresolved acknowledgment affects same-day execution.

### Disposition
Use the smallest clear outcome:
- **acknowledged**
- **delayed**
- **rerouted**
- **no longer needed**

---

## Operating rules
- only unresolved acknowledgments belong here
- each row should name one current owner
- each row should have one explicit next route
- once resolved, keep the final disposition and remove it from active escalation review
- if the person never needed same-day acknowledgment, do not escalate them just to complete the table

---

## Escalation triggers
Move someone into this tracker when:
- the normal follow-up sequence has already been used
- the next action window is now at risk
- a fallback owner or route-around decision is required
- founder visibility is needed because silence affects execution confidence or accountability

Do not escalate when:
- the recipient has no same-day dependency
- the recipient was intentionally deferred
- the lack of response does not change execution

---

## Companion artifacts
- acknowledgment tracker: `/docs/founder-alpha-decision-acknowledgment-tracker.md`
- follow-up script: `/docs/founder-alpha-decision-acknowledgment-follow-up-script.md`
- exception-routing rules: `/docs/founder-alpha-decision-exception-routing-rules.md`
