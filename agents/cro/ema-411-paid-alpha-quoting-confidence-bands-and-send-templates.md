# EMA-411, Paid-Alpha Quoting Confidence Bands and Send Templates

## Objective
Prepare the first quoting package for real inbound tasks by defining confidence bands, manual review triggers, and short quote/send templates that match current execution maturity without overpromising.

## Default rule
The quote should sound clear and commercially usable, but the confidence level must match the actual delivery path. Confidence is not just about whether the task is valuable. It is about whether the task shape, workflow, and operating conditions are narrow enough to support credibly right now.

---

# 1. Confidence Bands

## Band 1, High confidence
**Use when:**
- the task shape is narrow and familiar
- the workflow is already understood
- the customer is accepting a controlled alpha scope
- delivery does not depend on unproven automation or broad exception handling

**Commercial meaning:**
We should feel comfortable sending a quote fast and encouraging immediate start.

**Suggested internal score range:**
- **0.80 to 0.95**

**Customer-facing language:**
"We are confident in supporting this as a narrow paid-alpha lane now. The scope is clear enough that we can move quickly while keeping the execution boundaries explicit."

**Recommended motion:**
- send same-day quote
- position as a start-now lane
- keep review checkpoint explicit, but do not make the message sound hesitant

## Band 2, Controlled confidence
**Use when:**
- the task is real and commercially worth starting
- some steps are still manual or monitored
- there is moderate variability in task shape or exception handling
- the customer wants momentum, but the operating lane still needs guardrails

**Commercial meaning:**
We should quote, but as a controlled rollout rather than a broad commitment.

**Suggested internal score range:**
- **0.60 to 0.79**

**Customer-facing language:**
"I think there is enough here to start, but the right starting shape is controlled rather than broad. We can move now on the lane we can support confidently, with explicit review points as we learn under live use."

**Recommended motion:**
- send quote with manual-review boundary called out
- define what is included and what would trigger expansion or repricing
- keep urgency, but narrow the promise

## Band 3, Conditional confidence
**Use when:**
- the customer is a strong fit, but the delivery path still depends on one unresolved readiness condition
- the workflow is promising, but activation timing is not fully in our control yet
- the commercial shape can be framed now, but start timing or exact scope still has a dependency

**Commercial meaning:**
We should keep momentum with a commercial shape, but avoid implying immediate unrestricted activation.

**Suggested internal score range:**
- **0.40 to 0.59**

**Customer-facing language:**
"I am comfortable putting a commercial shape around this now, but I want to stay precise about the activation condition that still needs to clear before we treat it as fully live."

**Recommended motion:**
- send quote with activation trigger or readiness milestone
- use slot-hold / keep-warm language
- do not present this as ready for broad immediate use

## Below quoting threshold
**Use when:**
- the workflow is too broad or undefined
- delivery would require unsupported production promises
- too many exceptions or sensitive steps are still unbounded
- the customer expects certainty we cannot support yet

**Suggested internal score range:**
- **below 0.40**

**Customer-facing language:**
"I do not want to force a quote on a scope that is still too broad for a credible alpha promise. The better move is to narrow the first lane or wait until the remaining dependency is resolved."

**Recommended motion:**
- do not send a normal quote yet
- either narrow scope into a quoteable lane or hold until the blocking condition clears

---

# 2. Manual Review Triggers

## Always require manual review when
- the task includes non-standard scope or custom workflow logic
- pricing would depend on unclear volume or undefined expansion
- the workflow touches sensitive customer communication, billing, or irreversible actions
- activation timing depends on unresolved infrastructure or readiness work
- the customer asks for broader automation than the current alpha promise supports

## Usually require manual review when
- confidence lands in Band 2 or Band 3
- the task involves multiple workflow steps with branching exceptions
- the customer wants SLA language, guaranteed timing, or special support commitments
- the quote includes overage, expansion, or milestone-dependent activation language

## Can move with light review when
- confidence is Band 1
- scope is narrow and standard
- the commercial template matches an already-approved shape
- no unsupported promise is being introduced

## Rule
Manual review should be used to protect promise quality, not to slow down obvious Band 1 work.

---

# 3. Quote Send Templates

## Template A, High-confidence send
**Use for:** Band 1

**Subject:** EmailGPT alpha quote for [workflow]

**Body:**
Hi [Name],

Based on the workflow you want to start with, I think this is a strong fit for a narrow paid-alpha lane.

We are confident in supporting this scope now, with explicit review points as the lane goes live.

### Quote summary
- **Scope:** [narrow workflow]
- **Setup fee:** [$X]
- **Alpha operating fee:** [$Y]
- **Included volume / boundary:** [X]
- **Expansion rule:** [X]

### Operating note
This is a paid alpha, so the lane is real and billable, but intentionally bounded. That keeps the promise aligned with current execution maturity.

If this shape looks right, I can convert it into the first live lane and confirm activation timing today.

## Template B, Controlled-confidence send
**Use for:** Band 2

**Subject:** EmailGPT alpha quote for controlled rollout

**Body:**
Hi [Name],

I think there is enough here to start, but the right starting shape is controlled rather than broad.

### Quote summary
- **Scope:** [workflow + boundaries]
- **Setup fee:** [$X]
- **Alpha operating fee:** [$Y]
- **Manual review assumption:** [X]
- **Expansion trigger:** [X]

### Confidence note
We can move now on the lane we can support confidently. I do not want to blur that with a broader promise before the live workflow proves cleanly.

If you are aligned on this controlled alpha shape, I can finalize the activation path and review checkpoints next.

## Template C, Conditional-confidence send
**Use for:** Band 3

**Subject:** EmailGPT alpha quote and activation condition

**Body:**
Hi [Name],

I wanted to put a concrete commercial shape around this so we can keep momentum, while staying precise about the remaining condition tied to activation.

### Quote summary
- **Scope:** [workflow]
- **Setup fee:** [$X]
- **Alpha operating fee:** [$Y]
- **Activation condition:** [milestone]
- **Expansion rule:** [X]

### Confidence note
I am comfortable aligning on the commercial structure now. What I do not want to do is imply fully open activation before that remaining condition is actually cleared.

If this structure works for you, we can hold the slot, confirm the activation checklist, and move as soon as the condition is satisfied.

## Template D, Narrow-before-quote send
**Use for:** below quoting threshold

**Subject:** EmailGPT next step before quote

**Body:**
Hi [Name],

I do not want to force a quote on a scope that is still broader than the current alpha promise can credibly support.

The best next step is to narrow the starting lane to **[workflow]** or wait until **[dependency]** is resolved. Once one of those is true, I can send a clean quote quickly.

I would rather tighten the scope now than give you a quote that sounds broader than the delivery path really is.

---

# 4. Short Send Snippets

## Same-day Band 1 send
"This looks like a strong fit for a narrow alpha lane. I can send the quote now and keep the operating boundary explicit so we move quickly without overselling the broader path."

## Band 2 send
"There is enough here to start, but the right move is a controlled rollout quote rather than a broad launch quote. That keeps urgency while protecting the promise."

## Band 3 send
"I am comfortable putting the commercial shape in place now, with activation explicitly tied to the remaining readiness condition."

## Narrow-before-quote send
"I do not want to quote a scope that is wider than the current alpha promise can support. If we narrow the first lane, I can move quickly from there."

---

# 5. Fast Internal Rubric

Ask these five questions before sending:
1. Is the first lane narrow enough to explain in one sentence?
2. Are the manual versus automated boundaries visible?
3. Is there any unresolved dependency affecting activation timing?
4. Would the quote still be honest if the customer forwarded it internally?
5. Does the confidence language match what ops can actually deliver this week?

If any answer is no, downgrade the band or narrow the scope.

---

# 6. Recommended Operating Rule for CRO

- **Band 1:** quote fast, start fast
- **Band 2:** quote fast, but with guardrails
- **Band 3:** keep commercial momentum, but tie activation to condition
- **Below threshold:** narrow before quoting

## Definition of done
CRO should now be able to:
- assign a simple confidence band before sending a quote
- know when manual review is required
- send a short matching quote email without improvising confidence language
- preserve urgency without overstating maturity
- avoid quoting broad scopes that the current alpha path cannot credibly support
