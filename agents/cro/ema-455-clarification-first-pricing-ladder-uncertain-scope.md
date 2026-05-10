# EMA-455, Clarification-First Pricing Ladder for Uncertain Scope

## Objective
Create the pricing ladder and clarification flow for inbound requests with uncertain scope or low confidence.

## Default rule
When scope is uncertain, the first move should not be a shaky price. It should be clarification. The ladder should start by tightening scope just enough to make the quote honest, then route into the right pricing position once the first lane is clear enough.

---

# 1. The Clarification-First Principle

When an inbound request is uncertain, CRO should ask:
1. What is the smallest missing fact set that makes this quote honest?
2. What is the narrowest lane we can support credibly right now?
3. Does clarification unlock a quote, a guarded quote, a narrower lane, or a no-quote decision?

## Rule
Clarification is not delay. It is the step that prevents an assumption-heavy price from becoming a trust problem.

---

# 2. The Pricing Ladder

## Stage 1, Clarify before pricing
**Use when:**
- the workflow is vague
- one to three missing facts materially change price
- the request is real, but not yet quote-ready

**Commercial motion:**
Ask the minimum clarifying questions first.

**Suggested line:**
"I can get to a usable quote quickly, but I want to tighten the first lane before I put a number on it so the quote reflects a real operating path rather than assumptions."

## Stage 2, Quote now
**Use when:**
- the first lane is clear
- effort drivers are bounded enough
- no material trust or activation blocker remains

**Commercial motion:**
Send the quote.

**Suggested line:**
"Now that the first lane is clear, I can quote the narrow operating path we can credibly support today and keep the boundaries explicit."

## Stage 3, Guarded quote
**Use when:**
- the lane is quoteable, but still needs visible controls
- review, volume, or repricing boundaries matter

**Commercial motion:**
Quote with explicit limits.

**Suggested line:**
"I can quote this as a controlled first lane, with the uncertain part handled through explicit boundaries rather than implied open scope."

## Stage 4, Narrow first, then quote
**Use when:**
- the request is still broader than phase one should be
- the customer is still describing a broad end-state instead of a first lane

**Commercial motion:**
Recommend a smaller starting lane, then quote that lane.

**Suggested line:**
"The best next step is to quote the smallest lane that creates value now, rather than force a price across the full broader request before the first path is proven."

## Stage 5, Structure now, activate later
**Use when:**
- commercial alignment is possible now
- one unresolved condition still blocks true activation

**Commercial motion:**
Align on structure, but hold live activation or final quote force.

**Suggested line:**
"I’m comfortable aligning on the commercial structure now, while keeping activation explicitly tied to the remaining condition that still needs to clear."

## Stage 6, No quote yet
**Use when:**
- the workflow is still not clear enough after clarification
- trust boundaries are still too loose
- any price would still be materially assumption-heavy

**Commercial motion:**
Do not quote yet.

**Suggested line:**
"I do not think a responsible quote exists yet for this request as currently shaped. The right next step is to narrow the lane further or resolve the remaining uncertainty first."

---

# 3. Clarification Flow Before the Ladder

## Step 1, Identify the dominant uncertainty
Pick one first:
- vague workflow
- broad scope
- unknown volume or exception load
- trust-sensitive action
- unresolved activation condition
- mixed ask, first lane plus future-state ambition

## Step 2, Ask the minimum clarification set

### If the workflow is vague
Ask:
1. What is the first workflow you want live before anything else?
2. What exact output should that lane produce?
3. What should stay out of scope for phase one?

### If the scope is too broad
Ask:
1. Which single lane matters most first?
2. What part can wait until phase two?
3. What is the smallest version that would still create value now?

### If volume or support load is unclear
Ask:
1. Roughly how often will this happen?
2. How variable is the input quality or request shape?
3. How often do you expect exceptions or manual handling?

### If the workflow is trust-sensitive
Ask:
1. Which step must stay under explicit human review?
2. Which action cannot be reversed cleanly?
3. What review boundary would make phase one feel safe?

### If activation depends on a condition
Ask:
1. Is the need immediate, or are we aligning structure before activation?
2. What condition still has to clear before go-live is real?
3. Should we treat pricing now as structure alignment, with activation tied to that milestone?

### If the request mixes first lane and future vision
Ask:
1. What is the first lane you would actually pay for now?
2. What is the broader end-state you want later?
3. Which of those two are you asking me to quote today?

## Step 3, Restate the first lane
Before entering the ladder, summarize the lane clearly.

**Restatement line:**
"The narrow first lane I’m hearing is **[workflow]**, with **[out-of-scope boundary]** kept out of phase one and **[review or condition boundary]** handled explicitly."

**Rule:**
If this sentence is still hard to say cleanly, remain in clarification mode or move to no-quote yet.

---

# 4. Fast Decision Path

1. Can I explain the first lane in one sentence?
   - If no, clarify.
2. Is the lane narrow enough for phase one?
   - If no, narrow first.
3. Are effort drivers bounded enough?
   - If no, clarify more.
4. Are sensitive actions explicitly controlled?
   - If no, add review boundaries or avoid broad pricing.
5. Does activation depend on a central unresolved condition?
   - If yes, structure now, activate later.
6. After clarification, can I restate the lane cleanly?
   - If yes, choose quote now or guarded quote.
   - If no, narrow further or no-quote yet.

---

# 5. Short Live Version

1. "I can move quickly here, but I want to tighten the first lane before I put a number on it."
2. "What is the first workflow you want live before anything else?"
3. "What exact output should that lane produce?"
4. "What should stay out of phase one?"
5. "Roughly how often will this happen?"
6. "Which step, if any, needs to stay under human review?"
7. "The first lane I’m hearing is [summary]. If that is right, I can tell you whether we should quote now, quote with guardrails, narrow once more, or hold until the remaining condition clears."

---

# 6. Async / Email Templates

## Template A, Clarification first
Hi [Name],

I can get to a usable quote quickly, but I do not want to put a price on a scope that is still broader than the first operating lane we can credibly support.

The key questions are:
- What is the first workflow you want live before anything else?
- What exact output should that lane produce?
- What should stay out of scope for phase one?
- Roughly how often will this happen?
- Which step, if any, should stay under human review?

Once those are clear, I can move quickly on the right pricing path.

## Template B, Narrow-first redirect
Hi [Name],

I do not want to force a quote across the full request while the first lane is still broader than it should be.

The cleaner move is to quote the narrowest workflow that creates value now, prove that lane, and then expand from there.

## Template C, Conditional structure hold
Hi [Name],

I’m comfortable aligning on the commercial structure now, but I do not want to imply a fully live quote until **[condition]** is actually resolved.

If helpful, I can frame the structure now and tie activation timing to that milestone.

## Template D, No-quote yet
Hi [Name],

I do not think the current request is specific enough for a quote we can stand behind yet.

The next step is either to narrow the first lane further around **[workflow]** or resolve **[specific unknown]**, and then I can move quickly from there.

---

# 7. Internal CRO Rules

## Clarify before pricing weak scope
If the scope is uncertain, start with clarification before moving to the pricing ladder.

## Ask only what changes the quote
Do not expand into general discovery. Ask only what changes:
- scope
- effort
- review load
- activation timing
- commercial risk

## Narrow before widening the promise
If the request is broad, reduce the promised lane before pricing broader intent.

## Protect trust over speed
A fast but unstable quote costs more than a short disciplined clarification pass.

---

# 8. CRO Quick Rule

For uncertain scope:
- **unclear** -> clarify first
- **clear enough** -> quote now
- **clear but variable** -> guarded quote
- **too broad** -> narrow first
- **condition-dependent** -> structure now, activate later
- **still too assumption-heavy** -> no quote yet

## Definition of done
CRO should now be able to:
- start with clarification before pricing uncertain inbound work
- move requests through a single ladder from clarification to final pricing outcome
- choose quote-now, guarded-quote, narrow-first, condition-first, or no-quote outcomes without improvising
- keep quote language honest while preserving commercial momentum
