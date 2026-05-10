# EMA-257, Approval Thresholds and Quote Fallback Rules for High-Risk Alpha Deals

## Objective
Give the quote desk a fast decision sheet for low-confidence or high-risk paid alpha deals, so the team knows when to quote now, when to ask follow-up questions first, when to escalate, and when to refuse.

## Default rule
If the team cannot defend the scope, price, ETA, and confidence in plain language, do not send a firm quote.

Default to the lightest honest next step:
- quote now
- clarify first
- escalate
- or refuse / narrow scope

## Four decision outcomes

| Outcome | Use when | Commercial posture |
|---|---|---|
| Quote now | scope is narrow, confidence is high enough, and revision risk is manageable | send firm quote or controlled range |
| Ask follow-up questions first | quote could become credible quickly, but key inputs are missing | pause quote, tighten scope |
| Escalate | deal is commercially important or risky enough that founder review is needed | do not finalize without review |
| Refuse or narrow scope | quote would require false certainty, unsafe promises, or uneconomic delivery | decline broad ask or force narrower phase one |

## Approval thresholds

### Quote immediately when all are true
- workflow is clearly named
- scope is single-workflow or tightly bounded
- mailbox count and message band are known
- complexity is low or medium
- support burden is low or medium
- urgency is standard or priority, not urgent with broad scope
- confidence is high, or medium with limited unknowns
- revision risk is low
- monthly quote is at or below **$4,000**
- no non-standard terms, security escalation, roadmap promise, or custom SLA is required

### Ask follow-up questions first when any are true
- the first workflow is not clearly defined
- mailbox count or monthly volume is missing
- integration complexity is unclear
- support expectations are vague
- urgency is high but scope is not narrowed
- confidence is medium and depends on unresolved assumptions
- revision risk is medium
- the customer is mixing multiple workflows into one ask

### Escalate when any are true
- monthly quote is above **$4,000**
- urgency is **urgent**
- confidence is **low**
- revision risk is **high**
- complexity is **high**
- scope is multi-workflow with meaningful support burden
- customer requests discount outside normal alpha bands
- customer asks for custom legal, security, SLA, credits, roadmap, or revenue-share terms
- likely margin is thin, negative, or heavily dependent on founder/manual effort
- the team would need to imply certainty it cannot honestly defend

### Refuse or narrow scope when any are true
- there is no clear first workflow
- the ask is too broad to quote credibly in alpha
- customer expects guarantees inconsistent with current reliability
- compliance or custom obligations are outside alpha scope
- the quote would depend on speculative delivery confidence
- the only way to win is to underprice or overpromise

## Quote fallback rules by confidence level

### High confidence
**Allowed fallback:**
- firm quote
- minor assumptions note
- normal ETA window

**Best use:** narrow, familiar workflow with low revision risk

### Medium confidence
**Allowed fallback:**
- price range instead of firm quote
- explicit assumptions
- follow-up questions before locking final number
- narrower phase one if needed

**Do not:** pretend medium-confidence work deserves a tight fixed quote just to speed the sale

### Low confidence
**Allowed fallback:**
- scoped discovery step
- indicative range only, if helpful
- escalation before any commercial commitment
- narrow the pilot aggressively

**Do not:**
- send a firm quote
- imply a defendable ETA when one does not exist
- lower price to compensate for uncertainty

## Fast fallback table

| Situation | Best fallback |
|---|---|
| Missing critical inputs | ask follow-up questions first |
| Medium confidence, moderate ambiguity | quote range with assumptions |
| High quote + high complexity | escalate |
| Low confidence, broad scope | scoping-first, no firm quote |
| Urgent but still narrow and familiar | escalate if needed, but preserve premium and narrow scope |
| Strategic logo with custom asks | escalate, do not improvise |
| Thin-margin custom support heavy pilot | narrow scope or refuse |

## How to talk about uncertainty without losing trust

### Good principles
- be explicit about what is known vs unknown
- explain why tighter scope creates faster and safer quoting
- use range language when the workflow is viable but assumptions remain open
- make the next step concrete
- show that caution protects both sides

### Avoid
- vague hedging without naming the uncertainty
- fake precision on price or ETA
- discounting just because confidence is weak
- using optimism as a substitute for delivery logic

## Sample language for borderline deals

### 1. Medium-confidence, quoteable with assumptions
"We can quote this as a range today, with the final number tightening once the remaining implementation assumptions are confirmed."

### 2. Medium-confidence, missing inputs
"We are close to a credible quote, but we need to tighten the first workflow, message volume, and support expectations before we lock price and launch timing."

### 3. Low-confidence, scoping-first
"We should not send a firm quote yet because too much of the delivery shape is still undefined. The right next step is a scoped discovery pass so we can protect both price accuracy and launch credibility."

### 4. High-risk, founder review required
"This is viable, but because the scope and risk profile are above our standard paid alpha bounds, we need to route it through review before we commit to final pricing and timing."

### 5. Broad ask that needs narrowing
"We can probably support this direction, but we need a narrower first workflow before we can quote it responsibly."

### 6. Refusal without trust damage
"We do not want to give you a number that would be misleading at this stage. We can either narrow the first phase or revisit after a scoping step."

## Recommended approval posture for alpha
- **Default quote format:** firm quote only for high-confidence narrow scopes
- **Default fallback for medium confidence:** range plus assumptions
- **Default fallback for low confidence:** scoping-first, no firm quote
- **Default escalation threshold:** any quote above **$4,000 monthly** or any urgent / high-risk / low-confidence deal
- **Default revenue-protection rule:** never trade away price discipline just because the team is uncertain

## Relationship to existing CRO system
- **EMA-46** = approval rubric and escalation thresholds
- **EMA-71** = quote calculator and approval workflow
- **EMA-80** = sample quote calibration anchors
- **EMA-93** = objection handling by confidence band
- **EMA-253** = calibrated paid alpha scenario pack

## Definition of done
The team should now have:
- clear approval thresholds for risky alpha quotes
- quote fallback rules for medium- and low-confidence deals
- practical language for uncertainty and escalation
- a faster, safer decision path for borderline paid alpha opportunities
