# EMA-451, Low-Confidence Quote Fallback and Clarification Flow

## Objective
Create the fallback quote ladder and clarification flow for inbound requests that are too vague for immediate confident pricing.

## Default rule
When quote confidence is low, CRO should not improvise between scattered questions and half-formed pricing positions. The right move is a single flow: identify why confidence is low, ask the minimum clarifying questions, restate the first lane, then route into the right fallback quote motion.

---

# 1. When to Use This Flow

Use this flow when:
- the inbound request is commercially real but not quote-ready
- the first lane is not yet clearly defined
- too many assumptions sit underneath the current price idea
- scope is broad, vague, or mixed with future-state ambition
- confidence is too low for an honest instant quote

## Rule
Low confidence is not a dead end. It is a signal to reduce uncertainty before making a promise.

---

# 2. The Fallback and Clarification Flow

## Step 1, Set the frame
Open with disciplined commercial intent.

**Suggested line:**
"I can get to a usable quote quickly, but I do not want to give you a number that is broader than the first lane we can actually support. Let me tighten the scope just enough so the quote reflects a real operating path rather than assumptions."

**Purpose:**
- keeps momentum
- explains why price is not instant
- signals commercial control rather than hesitation

## Step 2, Identify the main reason confidence is low
Choose the dominant failure mode first:
- vague workflow
- broad scope
- unknown volume or exception load
- trust-sensitive action
- unresolved activation condition
- mixed ask, first lane plus future-state ambition

**Rule:**
Do not ask from every bucket. Start with the one reason most likely to change the quote.

## Step 3, Ask the minimum clarification set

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

## Step 4, Restate the first lane back
Before pricing, say the lane cleanly.

**Restatement line:**
"The narrow first lane I’m hearing is **[workflow]**, with **[out-of-scope boundary]** kept out of phase one and **[review or condition boundary]** handled explicitly."

**Rule:**
If this sentence is still not clean, do not quote yet.

## Step 5, Route into the right fallback quote outcome
Once the lane is restated, move into one of five outcomes.

---

# 3. Fallback Quote Outcomes

## Outcome A, Quote now
**Use when:**
- the lane is clear
- effort drivers are bounded enough
- no major trust or activation blocker remains

**Suggested line:**
"Now that the first lane is clear, I can quote the narrow operating path we can credibly support today and keep the boundaries explicit in the quote."

## Outcome B, Guarded quote
**Use when:**
- the lane is quoteable, but boundaries still need to stay visible
- review, volume, or repricing limits still matter

**Suggested line:**
"I can quote this as a controlled first lane, with the uncertain part handled through explicit boundaries rather than implied open scope."

## Outcome C, Narrow first, then quote
**Use when:**
- the request is still broader than phase one should be
- the customer is still describing a broad intent instead of a first lane

**Suggested line:**
"The best next step is to quote the smallest lane that creates value now, rather than force a price across the full broader request before the first path is proven."

## Outcome D, Structure now, activate later
**Use when:**
- pricing structure can be aligned now
- one central condition still blocks true activation

**Suggested line:**
"I’m comfortable aligning on the commercial structure now, while keeping activation explicitly tied to the remaining condition that still needs to clear."

## Outcome E, No quote yet
**Use when:**
- the workflow is still not defined tightly enough
- trust boundaries are still too loose
- any price would still be materially assumption-heavy

**Suggested line:**
"I do not think a responsible quote exists yet for this request as currently shaped. The right next step is to narrow the lane further or resolve the remaining uncertainty first."

---

# 4. Flow as a Fast Decision Path

Use this sequence in live calls or quick async review.

1. Can I explain the first lane in one sentence?
   - If no, clarify the workflow.
2. Is the lane narrow enough for phase one?
   - If no, narrow the scope.
3. Are effort drivers bounded enough?
   - If no, clarify volume / exception load.
4. Are sensitive actions explicitly controlled?
   - If no, add review boundaries or avoid quoting broad scope.
5. Does activation depend on a central unresolved condition?
   - If yes, separate structure from activation.
6. After answers, can I restate the first lane cleanly?
   - If yes, choose quote now or guarded quote.
   - If no, narrow again or no-quote yet.

---

# 5. Short Live Version

1. "I can move quickly here, but I want to tighten the first lane before I put a number on it."
2. "What is the first workflow you want live before anything else?"
3. "What exact output should that lane produce?"
4. "What should stay out of phase one?"
5. "Roughly how often will this happen?"
6. "Which step, if any, needs to stay under human review?"
7. "The first lane I’m hearing is [summary]. If that is right, I can tell you whether we should quote now, quote with guardrails, narrow once more, or hold the quote until the remaining condition clears."

---

# 6. Async / Email Version

## Template A, Clarification before pricing
Hi [Name],

I can get to a usable quote quickly, but I do not want to put a price on a scope that is still broader than the first operating lane we can credibly support.

The key questions are:
- What is the first workflow you want live before anything else?
- What exact output should that lane produce?
- What should stay out of scope for phase one?
- Roughly how often will this happen?
- Which step, if any, should stay under human review?

Once those are clear, I can move quickly on the right quote structure.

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

## Clarify only what changes the quote
Do not expand into general discovery. Ask only what changes:
- scope
- effort
- review load
- activation timing
- commercial risk

## Narrow before pricing wider
If the broad request creates low confidence, reduce the promise before changing the price.

## Restate before numbers
No quote should go out until the first lane can be restated cleanly.

## Protect trust over speed
A fast but unstable quote costs more than a short disciplined clarification pass.

---

# 8. CRO Quick Rule

If confidence is low:
- **because the ask is vague** -> clarify
- **because the ask is broad** -> narrow
- **because uncertainty is bounded** -> guarded quote
- **because activation depends on a condition** -> structure now, activate later
- **because the request is still too assumption-heavy** -> no quote yet

## Definition of done
CRO should now be able to:
- run one consistent fallback and clarification flow for low-confidence quote requests
- identify the dominant confidence problem quickly
- ask the minimum question set that materially improves quote quality
- route the request into quote now, guarded quote, narrow-first, condition-first, or no-quote outcomes without improvising
