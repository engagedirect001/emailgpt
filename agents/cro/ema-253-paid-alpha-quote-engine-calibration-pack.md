# EMA-253, Paid Alpha Quote Engine Calibration Pack

## Objective
Calibrate the first paid alpha quoting scenarios so the team can produce faster, more honest, and more consistent quote outputs across price, ETA, and confidence.

## Default quoting posture
**Recommendation:** default to a narrow-scope, honesty-first paid alpha quoting posture.

That means:
- quote the first workflow, not the whole vision
- prefer fixed scope with explicit assumptions
- use a firm number only when confidence is high and revision risk is low
- use a range when complexity, support shape, or integration detail is still moving
- do not send a firm quote when confidence is low
- optimize for credibility and speed, not theoretical completeness

## Calibration rules used
This pack applies the existing CRO commercial system:
- base monthly fee from **EMA-71** scope + support matrix
- urgency premium: priority **+15%**, urgent **+30%**
- complexity premium: medium **+10%**, high **+25%**
- medium revision risk usually widens to a range
- low confidence means scoping-first or range-only
- founder review required above **$4,000 monthly**, for urgent/high-risk asks, low confidence, or non-standard terms

## Confidence engine interpretation for paid alpha
Use these customer-facing confidence bands:

| Confidence band | Meaning | Quoting behavior |
|---|---|---|
| High | narrow workflow, familiar lane, manageable support, low revision risk | firm quote allowed |
| Medium | delivery is plausible, but open assumptions could move price or ETA | quote as a range with assumptions |
| Low | too much delivery shape is still undefined | do not send firm quote, sell scoping first |

## ETA posture for paid alpha
For early paid alpha quoting, use business-day launch windows instead of false precision.

| Scenario shape | ETA posture |
|---|---|
| Narrow single workflow, low complexity | 5 to 7 business days |
| Single workflow, medium complexity | 7 to 10 business days |
| Higher-complexity single workflow | 2 to 3 weeks |
| Multi-workflow or unclear scope | no firm ETA before scoping |

## Five representative paid alpha scenarios

| # | Scenario | Scope | Volume | Complexity | Support | Urgency | Confidence | Revision risk | Setup fee | Monthly quote | ETA | Approval state |
|---|---|---|---|---|---|---|---|---|---:|---:|---|---|
| 1 | Founder inbox triage for small startup | Single workflow | <5k | Low | Low | Standard | High | Low | $0 | $1,500 | 5 to 7 business days | Auto-draft |
| 2 | Support triage for growing SaaS team | Single workflow | 5k-20k | Medium | Medium | Standard | High | Low | $750 | $2,750 | 7 to 10 business days | Auto-draft |
| 3 | Calendar routing + inbox actions for executive team | Single workflow | <5k | Medium | Medium | Priority | Medium | Medium | $1,000 | $3,100 to $3,500 | about 1 week after intake is complete | Auto-draft with assumptions |
| 4 | Procurement intake and vendor email handling | Single workflow | 20k-100k | High | High | Standard | Medium | Medium | $2,000 | $5,500 to $6,500 | 2 to 3 weeks after scoping | Founder review required |
| 5 | Multi-workflow custom mailbox stack for ops team | Multi-workflow | 100k+ | High | High | Standard | Low | High | $3,000 | do not send firm quote, scoped range $8,000 to $10,500 | no credible ETA before scoping | Founder review required |

## Scenario-by-scenario calibration notes

### Scenario 1, Founder inbox triage for small startup
**Output**
- Setup fee: **$0**
- Monthly fee: **$1,500**
- ETA: **5 to 7 business days**
- Confidence: **High**

**Why this calibrates well**
- narrow first workflow
- low support burden
- familiar delivery lane
- low revision risk

**Customer-safe language**
"This fits standard paid alpha scope, so we are comfortable quoting a firm monthly number for a narrow first workflow."

### Scenario 2, Support triage for growing SaaS team
**Output**
- Setup fee: **$750**
- Monthly fee: **$2,750**
- ETA: **7 to 10 business days**
- Confidence: **High**

**Why this calibrates well**
- single workflow, but moderately more operational setup
- medium complexity should raise price, not break confidence
- still firm enough for a fixed quote

**Customer-safe language**
"This is still inside a standard first-workflow deployment, with some moderate complexity, so we can quote it tightly with a realistic launch window."

### Scenario 3, Calendar routing plus inbox actions for executive team
**Output**
- Setup fee: **$1,000**
- Monthly fee: **$3,100 to $3,500**
- ETA: **about 1 week after intake is complete**
- Confidence: **Medium**

**Why this calibrates well**
- medium complexity plus priority timing
- edge cases around routing logic and action handling usually appear late
- medium confidence means range is safer than fixed quote

**Customer-safe language**
"We can quote this as a range today, with the final number tightening once workflow assumptions are confirmed."

### Scenario 4, Procurement intake and vendor email handling
**Output**
- Setup fee: **$2,000**
- Monthly fee: **$5,500 to $6,500**
- ETA: **2 to 3 weeks after scoping**
- Confidence: **Medium**

**Why this calibrates well**
- high complexity and high support load
- quote should be range-based even before founder review
- price is above the auto-draft threshold, so founder review is mandatory

**Customer-safe language**
"The workflow is viable, but because support shape and edge cases could move both price and timing, we should treat this as a scoped range until the implementation assumptions are confirmed."

### Scenario 5, Multi-workflow custom mailbox stack for ops team
**Output**
- Setup fee: **$3,000**
- Monthly fee: **scoping range of $8,000 to $10,500, not a firm quote**
- ETA: **no credible ETA before scoping**
- Confidence: **Low**

**Why this calibrates well**
- broad multi-workflow scope
- high complexity and high revision risk
- low confidence means quoting should sell discovery, not false certainty

**Customer-safe language**
"We should not send a firm quote yet because too much of the delivery shape is still undefined. The right next step is a scoped discovery pass so we can protect both price accuracy and launch credibility."

## Caveats and low-confidence language library

### Use when confidence is medium
- "We can quote this as a range today, with the final number tightening once the remaining assumptions are confirmed."
- "The workflow is viable, but integration details could move price and launch timing modestly."
- "We would rather be explicit about the open variables now than overpromise a false fixed number."

### Use when confidence is low
- "We should not send a firm quote yet because the delivery shape is still too undefined."
- "The right next step is a scoping pass so we can give you a credible commercial answer."
- "A lower or tighter quote right now would be false precision, which we want to avoid."

### Use when ETA confidence is weak
- "We can give an initial launch window only after scope and support expectations are narrowed."
- "We do not want to imply a launch date we cannot defend before the workflow shape is clearer."

## Rules for when to ask follow-up questions before quoting
Ask follow-up questions before quoting when any of the following are true:

1. **Workflow is not clearly named**
   - If the buyer describes a broad vision instead of one first workflow
2. **Scope size is ambiguous**
   - If it is unclear whether the request is single-workflow or multi-workflow
3. **Mailbox count or message volume is missing**
   - If there is not enough volume context to price support load
4. **Integration complexity is unclear**
   - If routing, calendar, vendor, or system dependencies are not understood
5. **Support expectations are vague**
   - If founder-heavy or custom operational support may become part of delivery
6. **Urgency is high but scope is still broad**
   - If the buyer wants speed without narrowing phase one
7. **Security or compliance review is implied**
   - If requirements may materially change timeline or commercial shape
8. **Confidence is low or revision risk is high**
   - If a quote would rely on assumptions that are too likely to break

## Best follow-up questions before quoting
- What is the single first workflow you want live first?
- How many mailboxes or identities are in scope for phase one?
- What monthly message volume band best fits the pilot?
- What integrations or downstream actions must be included at launch?
- What level of hands-on support do you expect from us during alpha?
- Is this a standard launch timeline, priority launch, or urgent launch?
- Are there security, compliance, or approval requirements that affect rollout?
- What would make this pilot a success in the first 30 days?

## Default paid alpha quoting posture recommendation
Use this default posture for the first cohort:

### Commercial posture
- **Default commercial shape:** fixed-scope pilot
- **Default quote style:** firm quote for high-confidence narrow workflows, range for medium-confidence workflows, scoping-first for low-confidence workflows
- **Default setup posture:** waive only when onboarding burden is clearly low or design-partner value is real
- **Default founder-review threshold:** any quote above **$4,000 monthly** or with urgent / high-risk / low-confidence characteristics

### Messaging posture
- be fast
- be explicit about assumptions
- avoid broad bespoke commitments
- narrow scope before discounting
- protect trust over short-term close pressure

### Operating posture
- first workflow before platform vision
- realistic ETA windows instead of precise dates
- confidence language should shape quote format, not automatically lower price
- do not let founder time become the product without pricing it

## Recommended immediate next action
Use this calibration pack as the working standard for the first paid alpha quote desk, alongside EMA-71, EMA-80, EMA-46, EMA-93, and the pricing engine reference.

## Definition of done
The team should now have:
- 5 representative paid alpha quote scenarios
- calibrated price, ETA, and confidence outputs for each
- reusable caveat and low-confidence language
- clear rules for when to ask follow-up questions before quoting
- a recommended default quoting posture for the first paid alpha cohort
