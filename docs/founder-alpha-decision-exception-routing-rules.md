# Founder Alpha Decision Exception-Routing Rules
*Created: 2026-05-04*
*Issue: EMA-227*

## Use
Use this when the normal founder alpha decision distribution flow cannot be followed exactly.

---

## Default rule
If the ideal routing path breaks, preserve these three things first:
1. one canonical written decision record
2. clear owners for immediate next actions
3. no false urgency to optional recipients

---

## Minimum required routing set
If time or availability is constrained, the minimum same-day routing set is:
- founder decision recorded in `/docs/founder-decision-call-note-template.md`
- Chief of Staff informed
- the operator with the most immediate next action informed
- any founder-owned unblock made explicit

This is enough to avoid confusion while wider distribution catches up.

---

## Exception cases

### 1. A key stakeholder is unavailable
If a core operator cannot be reached the same day:
- send the decision to the next most dependent owner first
- mark the unavailable stakeholder for delayed briefing
- do not hold same-day execution unless that person owns an immediate blocker

Examples:
- if CTO is unavailable and Path A depends on inbound setup, route first to COO plus Chief of Staff, then log CTO as pending briefing
- if CRO is unavailable, continue internal technical and ops routing without waiting on commercial commentary unless customer communication must ship immediately

### 2. A stakeholder disagrees with the decision
If someone disagrees after the founder call:
- do not reopen the decision by default
- record the objection in the call note or follow-up note
- continue with the founder-approved path unless the objection exposes a real new blocker or contradiction
- escalate only if the disagreement changes safety, credibility, or immediate execution feasibility

### 3. A stakeholder needs a delayed briefing
If someone does not need to act the same day:
- defer them to the next clean update window
- do not expand the immediate routing blast just for completeness
- preserve a short list of deferred recipients for the next checkpoint

### 4. Optional external recipients should not be updated yet
If the founder decision is still operationally sensitive:
- keep distribution internal only
- wait until blocker language and next actions are stable
- use the external recap only when it improves alignment more than it increases noise

### 5. The decision is made, but the next action owner is unclear
If a path is chosen without a clear operator:
- Chief of Staff becomes temporary routing owner
- assign a named interim owner before wider distribution
- do not send a broad announcement that contains owner ambiguity

---

## Fallback owner rules
- **Chief of Staff** owns routing integrity if the normal sequence breaks
- **CTO** is the default technical fallback recipient for Path A execution consequences
- **COO** is the default operating fallback recipient when same-day process coordination is at risk
- **CRO** is the default commercial fallback recipient when customer-facing timing or scope may shift
- **CMO** is the default messaging fallback recipient when narrative alignment is at risk

---

## Practical routing order under stress
If the team is rushed, use this order:
1. record the decision
2. notify Chief of Staff
3. notify the most immediate execution owner
4. notify the remaining core operators
5. notify optional internal recipients
6. notify optional external recipients only if useful

---

## Stop rules
Pause wider distribution if:
- there is no canonical written decision statement
- no one owns the next immediate action
- the team would be communicating contradictory blocker status
- external sharing would imply readiness that is not yet verified

---

## Companion artifacts
- normal routing: `/docs/founder-alpha-decision-distribution-checklist.md`
- internal announcement: `/docs/founder-alpha-decision-announcement-template.md`
- external recap: `/docs/founder-alpha-decision-external-recap-template.md`
- follow-through actions: `/docs/founder-launch-decision-follow-up-checklist.md`
