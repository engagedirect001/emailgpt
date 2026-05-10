# Founder Alpha Decision Acknowledgment Tracker
*Created: 2026-05-04*
*Issue: EMA-230*

## Use
Use this immediately after the founder alpha decision is distributed.

---

## Tracking table

| Stakeholder | Routing status | Acknowledgment status | Owner | Follow-up due | Notes |
|---|---|---|---|---|---|
| Founder | sent / pending / deferred | acknowledged / pending / not needed | Chief of Staff |  | canonical decision record complete? |
| Chief of Staff | sent / pending / deferred | acknowledged / pending / not needed | Chief of Staff |  | routing owner |
| CTO | sent / pending / deferred | acknowledged / pending / delayed | Chief of Staff |  | immediate technical owner for Path A |
| COO | sent / pending / deferred | acknowledged / pending / delayed | Chief of Staff |  | immediate operating owner |
| CRO | sent / pending / deferred | acknowledged / pending / delayed | Chief of Staff |  | commercial follow-through |
| CMO | sent / pending / deferred | acknowledged / pending / delayed | Chief of Staff |  | messaging alignment |
| Optional internal recipient | sent / pending / deferred | acknowledged / pending / delayed | Chief of Staff |  | only if they have real same-day dependency |
| Optional advisor / investor | sent / pending / deferred | acknowledged / pending / not required | Founder / Chief of Staff |  | only if external update is useful now |

---

## Status rules

### Routing status
- **sent**: message delivered or briefing completed
- **pending**: should still be contacted in the current cycle
- **deferred**: intentionally delayed to a later checkpoint

### Acknowledgment status
- **acknowledged**: recipient confirmed receipt or responded clearly
- **pending**: routed, but no confirmation yet
- **delayed**: recipient is unavailable, but follow-up is intentional
- **not needed**: no confirmation required for this stakeholder now

---

## Same-day operating rules
- every core operator should at least have a routing status
- every same-day dependency owner should have either **acknowledged** or a clear follow-up due time
- optional recipients do not block execution
- if someone critical is unavailable, mark them **delayed** and apply the exception-routing rules

---

## Follow-up triggers
Create follow-up when:
- a core operator is still pending close to the next action window
- a founder-owned unblock has not been acknowledged
- the next execution owner has not confirmed receipt
- routing ambiguity would slow same-day work

Do not chase acknowledgment when:
- the recipient has no same-day action
- the update was intentionally deferred
- external confirmation is nice to have but not operationally necessary

---

## Companion artifacts
- distribution checklist: `/docs/founder-alpha-decision-distribution-checklist.md`
- exception-routing rules: `/docs/founder-alpha-decision-exception-routing-rules.md`
- internal announcement: `/docs/founder-alpha-decision-announcement-template.md`
