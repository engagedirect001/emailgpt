# EMA-271, Founder-Facing Pricing Guardrails for Alpha Offers Under Incomplete Certainty

## Objective
Give the founder a simple pricing guardrail memo for alpha offers when certainty is incomplete, so EmailGPT can move quickly without underpricing, overpromising, or pretending confidence it does not have.

## Default rule
If scope, delivery shape, support burden, or timing cannot be defended in plain language, do not send a firm quote.

Under incomplete certainty, the goal is not to stall. The goal is to choose the most honest commercial posture that still moves the deal forward.

## Three allowed pricing postures

| Posture | Use when | Founder stance |
|---|---|---|
| Fixed price | scope is narrow, confidence is high, support shape is clear | quote cleanly and move fast |
| Scoped range | opportunity is viable, but assumptions could still move price or ETA | stay commercial, but protect margin and credibility |
| No quote yet | uncertainty is too high to defend price or timing | narrow scope or sell discovery first |

## When to use fixed pricing
Use fixed pricing only when all are true:
- there is a clearly named first workflow
- scope is single-workflow or tightly bounded
- mailbox count and message volume are known enough to price support load
- complexity is low or medium
- support expectations are low or medium
- confidence is high
- revision risk is low
- no non-standard terms are likely to expand delivery burden
- monthly price is at or below **$4,000**

### Founder rule
If the deal feels easy to explain, easy to implement, and easy to support, fixed pricing is allowed.

### Fixed-pricing warning
Do not use fixed pricing just because the customer wants speed. Speed pressure is not certainty.

## When to use a scoped range
Use a scoped range when any of the following are true, but the opportunity still looks commercially real:
- confidence is medium
- complexity is medium to high
- support touch may rise with implementation detail
- edge cases or integrations could widen effort
- revision risk is medium
- the launch window is possible, but not tight enough for a hard ETA promise
- the deal is above normal auto-draft comfort, especially above **$4,000 monthly**

### Founder rule
If the deal is probably real but still has moving parts, do not fake precision. Use a range with explicit assumptions.

### Range rule
A range should not be a vague shrug. It should be tied to named assumptions, a narrower first scope, and a clear next step to tighten the number.

## When to decline quoting until clarifications arrive
Do not quote yet when any of the following are true:
- the first workflow is not clearly defined
- scope is broad, multi-workflow, or still shifting
- confidence is low
- revision risk is high
- support burden could become founder-heavy or custom
- security, legal, compliance, SLA, or roadmap asks may materially change the deal
- the only way to win is to underprice uncertainty
- there is no credible ETA without more scoping

### Founder rule
If the team would be embarrassed to defend the quote after a serious delivery review, do not send it.

### Correct move
The right move is to narrow phase one, request clarifications, or sell a scoped discovery step.

## Revenue-protective rules

### 1. Uncertainty should widen quote posture, not lower price
Low certainty is not a reason to discount. It is a reason to quote more carefully.

### 2. Founder time must be priced
If the deal will require meaningful founder involvement, higher-touch support, or manual exception handling, price must rise or scope must narrow.

### 3. Do not compress price to compensate for risk
If implementation uncertainty, QA burden, or support touch grows, the commercial shape should become more expensive, more ranged, or more scoped, not cheaper.

### 4. Protect the first workflow boundary
If the customer is trying to buy multiple workflows under one alpha number, break the scope apart before quoting.

### 5. Never promise around unknown integrations
If downstream systems, routing logic, approvals, or security review could move the work materially, preserve optionality in both price and ETA.

### 6. Price for QA and support depth, not just feature count
A "simple" workflow with heavy launch support can still deserve premium pricing.

### 7. Urgency should increase price or trigger review
Urgent launch requests should raise price, narrow scope, or force review. Urgency should not produce a rushed underquote.

## Confidence thresholds

| Confidence | Meaning | Pricing posture |
|---|---|---|
| High | narrow workflow, familiar lane, manageable support, low revision risk | fixed price allowed |
| Medium | viable offer, but assumptions could move delivery cost or ETA | scoped range |
| Low | delivery shape too undefined to defend pricing | no quote yet, discovery or clarification first |

## Fast founder decision table

| Situation | Default action |
|---|---|
| Narrow first workflow, low support, high confidence | fixed price |
| Single workflow, moderate complexity, some open assumptions | scoped range |
| High support or deep QA burden | scoped range or premium package |
| Quote above $4,000 monthly | range plus founder review |
| Broad custom ask or multi-workflow scope | no quote yet, narrow scope or discovery |
| Low confidence, unclear ETA | no quote yet |
| Urgent request with unclear details | clarify or narrow first, then range or escalate |

## Sample founder language for uncertain deals

### 1. Medium-certainty deal, still commercially viable
"We can price this today as a scoped range, with the final number tightening once the remaining implementation assumptions are confirmed."

### 2. Broad ask that needs narrowing
"We should narrow this to the first workflow before we quote it, so the number we give you is something we can actually defend."

### 3. Low-certainty deal
"We should not send a firm quote yet because too much of the delivery shape is still undefined. The right next step is to scope the first phase more tightly."

### 4. High-support premium case
"This package needs more QA and more hands-on launch support, so the commercial shape has to reflect the additional delivery burden."

### 5. Founder review / risk control case
"This looks viable, but it sits outside our normal alpha bounds, so we should review it before committing to final price and timing."

### 6. Anti-underpricing language
"We do not want to create a low number that only works if the real delivery burden turns out to be smaller than expected."

## Practical escalation rules for the founder
Founder review should be the default when any are true:
- quote is above **$4,000 monthly**
- support touch looks high or founder-heavy
- complexity is high
- confidence is low
- revision risk is high
- customer requests non-standard commercial or delivery terms
- strategic logo value is being used to justify exceptions

## Recommended founder posture for the first cohort
- prefer **fixed-scope alpha pilots** over broad custom promises
- use **fixed pricing** only for high-confidence, narrow first workflows
- use **scoped ranges** for medium-certainty deals
- use **discovery-first** or clarification-first posture for low-certainty deals
- protect trust by being explicit about what is known and unknown
- protect margin by charging for support, QA depth, and urgency instead of hiding them

## Relationship to existing CRO system
- **EMA-253** = calibrated quote scenarios for price, ETA, and confidence
- **EMA-257** = approval thresholds and fallback rules for high-risk deals
- **EMA-265** = package ladder tying confidence, QA level, and support touch to price posture

## Definition of done
The founder should now have:
- a clear rule for fixed price vs range vs no quote yet
- revenue-protective rules for uncertain alpha deals
- confidence thresholds that shape pricing posture
- reusable language for uncertain or risky conversations
- a cleaner way to move deals forward without fake precision
