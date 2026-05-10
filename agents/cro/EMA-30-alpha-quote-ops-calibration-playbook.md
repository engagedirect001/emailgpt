# EMA-30, Alpha Manual Quote-Ops and Confidence Calibration Playbook

## Purpose
Run reliable quoting during alpha before full pricing and confidence automation is mature.

## Alpha operating model
Use a human-reviewed quote desk. The system may propose a draft price, ETA, and confidence tier, but alpha quotes are approved through a lightweight operator workflow until calibration is trustworthy.

## Quote workflow
1. **Task spec intake**
   - Pull structured task spec from intake pipeline.
   - Confirm objective, deliverable, deadline, constraints, and missing inputs.
2. **Classify executor lane**
   - First-party AI
   - Partner agent
   - Human provider
   - If unclear, route to manual review before quoting.
3. **Assign complexity band**
   - Low: standard repeatable work
   - Medium: moderate ambiguity or domain nuance
   - High: unclear scope, multiple dependencies, or high-stakes outcome
4. **Draft quote**
   - Price range
   - ETA window
   - Confidence tier
   - Assumptions and exclusions
5. **Human approval**
   - Alpha quote reviewer checks lane, price logic, ETA realism, and confidence rationale.
6. **Send quote package**
   - One email with scope summary, price, ETA, confidence, and clarification request if needed.
7. **Log outcome**
   - Record acceptance, rejection, revision request, completion quality, and delivery variance.

## Confidence tiers
| Tier | Meaning | Alpha use | Default behavior |
|---|---|---|---|
| A | Very likely to succeed | Clear task, proven lane, reliable executor | Auto-draft allowed, quick human approval |
| B | Likely to succeed | Minor ambiguity or limited precedent | Standard human approval |
| C | Material uncertainty | Scope gaps, novel request, or mixed executor fit | Clarify before sending unless urgent |
| D | Experimental | Weak precedent or safety/commercial uncertainty | Escalate or decline for alpha |

## Decision thresholds
### Approve quote as-is when
- Task spec is complete.
- Executor lane is obvious.
- Price and ETA are inside known ranges.
- Confidence rationale references prior comparable work.

### Require clarification when
- Deliverable format is unclear.
- Deadline materially affects cost.
- Required inputs are missing.
- Acceptance criteria are too vague to judge success.

### Escalate when
- Confidence is D-tier.
- Request touches regulated or restricted categories.
- Price exceeds preapproved alpha threshold.
- User asks for guarantees inconsistent with current reliability.

## Fields to capture for calibration
1. Task family
2. Executor class
3. Complexity band
4. Quoted price
5. Quoted ETA
6. Confidence tier
7. Quote acceptance or rejection
8. Actual completion time
9. Quality result, accepted, revised, disputed, failed
10. Root cause if estimate was wrong

## Weekly calibration review
Review once per week during alpha.

### Questions to answer
- Which task families are systematically underpriced?
- Where is ETA too optimistic?
- Which executor class is over- or under-confident?
- Which C-tier work should be removed from alpha scope?

### Output
- Adjust confidence guidance.
- Narrow or expand approved task families.
- Update price anchors and ETA bands.
- Add examples to quoting rubric.

## Practical alpha guardrails
1. Keep launch cohort small enough for same-day human quote review.
2. Prefer narrower scopes over bespoke pricing logic.
3. Decline categories where confidence cannot be defended.
4. Use partner or human lanes only where onboarding and quality checks already exist.
5. Never let the system imply guaranteed success when the team only has directional confidence.

## Recommended alpha defaults
- Human approval on every quote.
- Confidence tiers A to C only for customer-facing quotes.
- D-tier requests escalated or declined.
- Price quotes as fixed-scope whenever possible.
- ETA presented as a window, not a single timestamp.

## Commercial learning loop
The goal of alpha is not perfect automation. The goal is to collect enough consistent quote, outcome, and variance data to tighten pricing bands and confidence calibration before broader rollout.

## Implementation handoff
Engineering and ops should expose these minimum controls:
- editable draft quote
- explicit confidence tier selector
- reason codes for escalation or decline
- outcome logging after task completion
- weekly export for calibration review