# EMA-549, Send-Safe Paid Alpha Quoting Ruleset

## Objective
Turn EMA-253 into the minimum quoting ruleset the team can use immediately for paid alpha without overpromising on price, ETA, scope, or support.

## Default rule
Default to a narrow-scope, honesty-first paid alpha quote. Quote the first workflow, not the whole vision. Use a firm number only when confidence is high and revision risk is low. Use a range when assumptions are still open. Do not send a firm quote when confidence is low.

---

# 1. The Send-Safe Quote Standard

A quote is send-safe only if all five are true:
1. the first workflow is clearly defined
2. scope is narrow enough to price credibly
3. support expectations are understood
4. ETA language matches actual confidence
5. the quote format matches the confidence band

If any of those are missing, do not force a tighter quote than the facts support.

---

# 2. Confidence Bands and Required Quote Format

## High confidence
Use when:
- single workflow
- familiar delivery lane
- low revision risk
- manageable support shape
- few open assumptions

### Allowed quote behavior
- firm monthly quote allowed
- setup fee can be firm
- ETA can be given as a business-day window

### Customer-safe wording
- "This fits a standard first-workflow paid alpha lane, so we can quote it as a firm number."
- "The scope is narrow enough that we can give you a tight commercial answer now."

## Medium confidence
Use when:
- delivery is plausible, but assumptions could still move price or timing
- integration detail, routing logic, support shape, or urgency may change the final commercial answer

### Allowed quote behavior
- quote as a range, not a firm number
- setup fee can be firm or ranged depending on implementation uncertainty
- ETA should be a window tied to assumptions, not a hard date

### Customer-safe wording
- "We can quote this as a range today, with the final number tightening once the remaining assumptions are confirmed."
- "The workflow is viable, but a few open variables could move price and launch timing modestly."

## Low confidence
Use when:
- delivery shape is still too undefined
- scope may be multi-workflow or custom-heavy
- revision risk is high
- support or integration shape is not understood

### Allowed quote behavior
- no firm quote
- no fake narrow range just to keep momentum
- sell scoping first
- no firm ETA before scope is narrowed

### Customer-safe wording
- "We should not send a firm quote yet because the delivery shape is still too undefined."
- "The right next step is a scoping pass so we can give you a credible commercial answer."

---

# 3. When a Firm Quote Is Allowed

A firm quote is allowed only when all of the following are true:
- the request is a single first workflow
- complexity is low or manageable medium
- support expectations are understood and contained
- revision risk is low
- confidence is high
- no unusual security, compliance, or custom approval layer is likely to reshape delivery
- monthly price stays at or below the founder-review threshold unless already approved

## Safe examples
- founder inbox triage for a small startup
- support triage for a growing SaaS team with clear phase-one boundaries

## Unsafe examples
- multi-workflow requests
- urgent requests with broad undefined scope
- requests where integrations or support shape are still unclear

---

# 4. When a Range Is Required

A range is required when any of the following are true:
- confidence is medium
- revision risk is medium
- routing or integration details could move implementation effort
- urgency raises delivery risk
- support shape is still partly unclear
- the workflow is viable, but assumptions still need confirmation

## Range rule
When in doubt, widen the quote instead of pretending certainty.

## Customer-safe wording
- "We can quote this as a range today, with the final number tightening once the workflow assumptions are confirmed."
- "I would rather be explicit about the open variables now than give you false precision."

---

# 5. When Scoping First Is Required

Do not send a firm quote or a fake tight range when any of the following are true:
- confidence is low
- the request is multi-workflow or platform-shaped
- scope is broad enough that phase one is not yet defined
- high revision risk is obvious
- security, compliance, or approvals may materially change the shape
- support expectations imply a custom operating model

## Required move
Sell a scoped discovery or scoping pass first.

## Customer-safe wording
- "The right next step is a scoped discovery pass so we can protect both price accuracy and launch credibility."
- "A tighter quote right now would be false precision."

---

# 6. Founder Review Thresholds

Founder review is required when any of the following are true:
- monthly quote is above **$4,000**
- urgency is high enough to create delivery risk
- confidence is low
- revision risk is high
- non-standard terms or custom concessions are requested
- the request implies founder-heavy support, unusual commitments, or broad bespoke handling

## Rule
If founder review is required, operators may prepare the quote shape, but should not send the final commercial commitment without review.

## Customer-safe wording while awaiting review
- "This looks viable, but the commercial shape needs one more internal review before I send a commitment we can stand behind."
- "I can keep this moving, but I do not want to send a firm commitment before the final review clears."

---

# 7. ETA Rules

Use business-day launch windows, not false precision.

## ETA posture by scenario
- narrow single workflow, low complexity: **5 to 7 business days**
- single workflow, medium complexity: **7 to 10 business days**
- higher-complexity single workflow: **2 to 3 weeks**
- multi-workflow or unclear scope: **no firm ETA before scoping**

## ETA rule
If ETA confidence is weak, narrow the scope or delay the ETA promise. Do not compensate for uncertainty with a specific date.

## Customer-safe wording
- "We can give a credible launch window once the remaining scope assumptions are confirmed."
- "I do not want to imply a launch date we cannot defend before the workflow shape is clearer."

---

# 8. Minimum Follow-Up Questions Before Quoting

Ask follow-up questions before quoting when any of these are unclear:
- the single first workflow
- phase-one scope size
- mailbox count or message volume
- integrations or downstream actions
- support expectations
- urgency level
- security or compliance review
- what success looks like in the first 30 days

## Best questions
- What is the single first workflow you want live first?
- How many mailboxes or identities are in scope for phase one?
- What monthly message volume band best fits the pilot?
- What integrations or downstream actions must be included at launch?
- What level of hands-on support do you expect during alpha?
- Is this a standard, priority, or urgent launch?
- Are there security, compliance, or approval requirements that affect rollout?
- What would make this pilot successful in the first 30 days?

---

# 9. Operator Decision Tree

## Step 1
Is the request clearly a single first workflow?
- If yes, continue.
- If no, do not quote firmly. Narrow scope or sell scoping first.

## Step 2
Is confidence high, with low revision risk?
- If yes, firm quote allowed.
- If no, continue.

## Step 3
Is the workflow viable but assumptions could still move price or ETA?
- If yes, send a range with assumptions.
- If no, continue.

## Step 4
Is the shape still too undefined, risky, or custom-heavy?
- If yes, no firm quote. Move to scoping-first.

## Step 5
Does the quote exceed $4,000 monthly or trigger urgency, high risk, low confidence, or non-standard terms?
- If yes, founder review required before final send.

---

# 10. Send-Safe Quote Templates

## Template A, Firm quote allowed
"This fits a standard first-workflow paid alpha lane, so we can quote it tightly. For the initial scope, the setup fee is **[setup fee]** and the monthly fee is **[monthly fee]**, with an expected launch window of **[ETA window]**. If the scope stays inside the assumptions we discussed, we are comfortable standing behind that quote."

## Template B, Range required
"This looks viable, and we can quote it as a range today. For the current workflow shape, I would frame it at **[setup/range if needed]** and **[monthly range]**, with launch timing around **[ETA window]** once the remaining assumptions are confirmed. I would rather keep the range honest now than give you a falsely precise fixed number."

## Template C, Scoping-first required
"I do not want to send a firm quote yet because too much of the delivery shape is still undefined. The right next step is a scoped discovery pass so we can tighten the commercial answer around the first real workflow, the support shape, and the launch path."

## Template D, Founder review required
"The workflow looks viable, but the commercial shape needs one more internal review before I send a commitment we can stand behind. I can keep this moving now, and once that review clears I can come back with the right quote structure."

---

# 11. Red Flags That Make a Quote Unsafe to Send

Do not send a quote as written if:
- it prices the whole vision instead of the first workflow
- it uses a firm number with medium or low confidence
- it gives a date when ETA confidence is weak
- it hides open assumptions that could materially move price or timing
- it includes founder-heavy support without pricing or review
- it uses discounting to solve unclear scope
- it tries to close urgency before phase one is narrowed

---

# 12. Recommended Working Standard for the Team

## Default commercial posture
- fixed-scope pilot first
- firm quote only for high-confidence narrow workflows
- range for medium-confidence workflows
- scoping-first for low-confidence workflows
- waive setup only when onboarding burden is genuinely low or design-partner value is real

## Default messaging posture
- be fast
- be explicit about assumptions
- narrow scope before discounting
- protect trust over short-term close pressure
- do not imply normal production breadth during alpha

## Default operating posture
- quote the first workflow before the broader platform vision
- use realistic windows, not precise dates
- let confidence shape quote format, not automatically lower price
- do not let founder time become an unpriced part of delivery

---

# 13. Definition of Done

The team should now be able to:
- decide when a firm quote is safe
- know when a range is required
- know when scoping-first is mandatory
- escalate the right deals for founder review
- use customer-safe wording that preserves trust without overpromising
