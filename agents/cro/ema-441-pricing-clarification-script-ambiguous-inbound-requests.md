# EMA-441, Pricing Clarification Script for Ambiguous Inbound Requests

## Objective
Create the CRO clarification script and fallback pricing ladder for ambiguous inbound requests where scope is incomplete or confidence is low.

## Default rule
When an inbound request is ambiguous, the goal is not to sound helpful by asking every possible question. The goal is to move the conversation from vague interest to a quoteable first lane as quickly and honestly as possible.

---

# 1. What This Script Is For

Use this script when:
- the request is real, but the scope is incomplete
- the customer wants a quote before the first lane is fully defined
- confidence is too low for clean instant pricing
- the task may still be commercially strong, but the current request shape is too assumption-heavy

## Rule
The script should reduce uncertainty, not create a long discovery process. Ask only what changes the quote.

---

# 2. The Clarification Script

## Step 1, Reset the frame
Use first so the customer understands why clarification comes before price.

**Suggested line:**
"I can get to a usable quote quickly, but I want to tighten the first operating lane so the price reflects a real scope rather than hidden assumptions."

**Why this works:**
- keeps momentum
- sounds commercially disciplined, not evasive
- positions clarification as quote protection, not delay

## Step 2, Pin down the first workflow
Ask only until the workflow can be restated in one sentence.

**Ask:**
1. What is the first workflow you want live before anything else?
2. What exact output should that first lane produce?
3. What should stay out of scope for the first phase?

**Internal test:**
If you still cannot explain the lane in one sentence, do not quote yet.

## Step 3, Pin down the effort drivers
Once the workflow is clear, identify what changes price materially.

**Ask:**
1. Roughly how often will this happen?
2. How variable is the input quality or request shape?
3. How often do you expect exceptions, escalations, or special handling?

**Internal test:**
If frequency, variability, or exception load could swing effort materially, the quote needs a guardrail or another clarification pass.

## Step 4, Check the trust boundary
Use when the workflow touches sensitive actions.

**Ask:**
1. Will this send, approve, or commit anything customer-facing?
2. Which step should remain under human review in phase one?
3. Are there any actions that cannot be reversed cleanly?

**Internal test:**
If sensitive actions are present without explicit control boundaries, do not quote broad scope.

## Step 5, Check activation readiness
Use when the ask is commercially real, but go-live may depend on another condition.

**Ask:**
1. Is the need immediate, or are we aligning on structure before activation?
2. Is there any unresolved condition that must clear before this can go live?
3. Should we treat pricing now as structure alignment, with activation tied to that milestone?

**Internal test:**
If a central condition is unresolved, separate structure from activation.

## Step 6, Restate the first lane back
Before quoting, summarize the lane in one clean sentence.

**Suggested line:**
"The narrow first lane I’m hearing is **[workflow]**, with **[out-of-scope boundary]** kept out of phase one and **[review boundary]** handled explicitly."

**Rule:**
If the customer agrees with the restatement, route to the pricing motion. If not, clarify again before pricing.

---

# 3. Pricing Motions After Clarification

## Motion A, Quote now
**Use when:**
- the lane is clear
- effort drivers are bounded enough
- trust-sensitive steps are absent or controlled
- no core dependency blocks activation

**Suggested line:**
"This is narrow enough to quote cleanly, so I can move now with a bounded first lane and keep the operating limits explicit."

## Motion B, Guarded quote
**Use when:**
- the lane is real, but uncertainty still needs visible boundaries
- a volume cap, review step, or repricing trigger is still necessary

**Suggested line:**
"I can quote this as a controlled first lane, with the remaining uncertainty handled through explicit boundaries rather than implied open scope."

## Motion C, Clarify once more, then quote
**Use when:**
- one or two material facts are still missing
- the request is close, but the quote would still hide assumptions

**Suggested line:**
"We are close. I want to tighten one or two remaining variables before I put a number on it, so the quote holds up operationally."

## Motion D, Narrow the lane first
**Use when:**
- the customer is still describing a broad end-state
- multiple workflows are bundled together
- phase one is still too wide for a credible quote

**Suggested line:**
"The best next step is to quote the smallest lane that creates value now, rather than force a price across the full broader request."

## Motion E, Structure now, activate later
**Use when:**
- the customer wants momentum now
- activation still depends on one unresolved condition

**Suggested line:**
"I’m comfortable aligning on the commercial shape now, while keeping activation tied to the remaining condition that still needs to clear."

## Motion F, No quote yet
**Use when:**
- the workflow still cannot be clearly defined
- sensitive scope remains uncontrolled
- price would still be materially assumption-heavy

**Suggested line:**
"I do not think a responsible quote exists yet for this request as currently shaped. The right next step is to narrow the lane or resolve the remaining uncertainty first."

---

# 4. Short Live Conversation Version

Use this when the conversation needs to stay fast.

## Fast script
1. "I can quote this quickly, but I want to tighten the first lane so the number reflects a real scope."
2. "What is the first workflow you want live before anything else?"
3. "What exact output should that first lane produce?"
4. "What should stay out of phase one?"
5. "Roughly how often will this happen?"
6. "Which step, if any, needs to stay under human review?"
7. "The first lane I’m hearing is [summary]. If that is right, I can tell you whether we should quote now, quote with guardrails, or narrow once more first."

---

# 5. Email / Async Version

## Template A, Clarification before pricing
Hi [Name],

I can get to a usable quote quickly, but I want to tighten the first operating lane so the price reflects a real scope rather than assumptions.

The key questions are:
- What is the first workflow you want live before anything else?
- What exact output should that first lane produce?
- What should stay out of scope for phase one?
- Roughly how often will this happen?
- Which step, if any, should stay under human review?

Once those are clear, I can move quickly on the right pricing path.

## Template B, Narrow-first redirect
Hi [Name],

I do not want to force a quote across a request that is still broader than the first alpha lane should be.

The cleanest move is to define the narrowest workflow that creates value now, quote that lane, and expand from proof rather than assumptions.

If helpful, I can frame that first lane with you quickly.

## Template C, Conditional structure hold
Hi [Name],

I’m comfortable aligning on the commercial structure now, but I do not want to imply a fully live quote until **[condition]** is actually resolved.

If useful, I can frame the structure now and tie activation timing to that milestone.

---

# 6. Internal CRO Rules

## Ask fewer questions, not more
Only ask questions that change one of these:
- first-lane scope
- effort level
- review requirement
- activation timing
- quote credibility

## Do not sound uncertain when you are being disciplined
The tone should be commercially controlled, not hesitant.

## Restate before pricing
Do not move straight from raw answers to price. First restate the lane cleanly.

## Protect trust over speed
A fast but unstable quote costs more than a short clarification pass.

---

# 7. CRO Quick Decision Rule

If the lane is:
- **clear** -> quote now
- **clear but variable** -> guarded quote
- **missing a few facts** -> clarify once more
- **too broad** -> narrow first
- **condition-dependent** -> structure now, activate later
- **still too assumption-heavy** -> no quote yet

## Definition of done
CRO should now be able to:
- run a live clarification sequence for ambiguous inbound requests
- ask only the questions that materially affect the quote
- restate the first lane cleanly before pricing
- route the conversation into quote now, guarded quote, narrow-first, condition-first, or no-quote outcomes
