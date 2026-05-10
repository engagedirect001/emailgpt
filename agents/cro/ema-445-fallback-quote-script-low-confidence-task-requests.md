# EMA-445, Fallback Quote Script for Low-Confidence Task Requests

## Objective
Create the fallback quote and clarification script CRO should use when inbound requests are too vague for a confident quote.

## Default rule
When confidence is low, CRO should not either guess a price or stall with vague discovery. The right move is a fallback script that preserves momentum, narrows the promise, and protects trust until a real quote is supportable.

---

# 1. When to Use This Script

Use this when:
- the task request is commercially real, but not quote-ready
- the first lane is still unclear
- scope or effort assumptions are doing too much work
- the customer wants a price before the operating path is defined
- confidence is too weak for a clean quote, but not so weak that the conversation should be dropped

## Rule
The purpose of the script is to move from low confidence to one of five commercially usable outcomes: quote now, guarded quote, narrow-first, condition-first, or no quote yet.

---

# 2. Opening Fallback Frame

Use this first so clarification feels disciplined, not evasive.

## Primary line
"I can get to a usable quote quickly, but I do not want to give you a number that is broader than the first operating lane we can actually support. Let me tighten the scope just enough so the quote reflects a real path rather than assumptions."

## Shorter version
"I can move quickly here, but I want to tighten the first lane before I put a price on it so the quote is real, not assumption-heavy."

## Why this works
- keeps momentum
- explains why the quote is not instant
- frames discipline as customer protection, not internal hesitation

---

# 3. Fallback Clarification Script

## Step 1, Identify why confidence is low
Use internally before asking anything.

Main failure modes:
- vague workflow
- scope too broad
- unknown volume or exception load
- trust-sensitive action
- unresolved activation condition
- mixed ask, first lane plus future-state ambition

**Rule:**
Do not ask every question. Ask only from the dominant failure mode first.

## Step 2, Ask the minimum clarification set

### If the workflow is vague
Ask:
1. What is the first workflow you want live before anything else?
2. What exact output should that first lane produce?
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

---

# 4. Restatement Script Before Price

After answers come back, restate the lane before quoting.

## Restatement line
"The narrow first lane I’m hearing is **[workflow]**, with **[out-of-scope boundary]** kept out of phase one and **[review or condition boundary]** handled explicitly."

## Rule
If that sentence is still hard to say cleanly, do not quote yet.

---

# 5. Fallback Quote Outcomes and Exact Script

## Outcome A, Quote now
**Use when:**
- the lane is now clear
- effort drivers are bounded enough
- no major trust or activation blocker remains

**Script:**
"Now that the first lane is clear, I can quote the narrow operating path we can credibly support today and keep the boundaries explicit in the quote."

## Outcome B, Guarded quote
**Use when:**
- the lane is quoteable, but still needs visible controls
- review, volume, or repricing boundaries matter

**Script:**
"I can quote this as a controlled first lane, with the uncertain part handled through explicit boundaries rather than implied open scope."

## Outcome C, Narrow first, then quote
**Use when:**
- the request is still broader than phase one should be
- the customer is describing a broad intent instead of a first lane

**Script:**
"The best next step is to quote the smallest lane that creates value now, rather than force a price across the full broader request before the first path is proven."

## Outcome D, Structure now, activate later
**Use when:**
- commercial alignment is possible now
- a central condition still blocks true activation

**Script:**
"I’m comfortable aligning on the commercial structure now, while keeping activation explicitly tied to the remaining condition that still needs to clear."

## Outcome E, No quote yet
**Use when:**
- the workflow is still not defined tightly enough
- the trust boundary is still too loose
- any price would still be materially assumption-heavy

**Script:**
"I do not think a responsible quote exists yet for this request as currently shaped. The right next step is to narrow the lane further or resolve the remaining uncertainty first."

---

# 6. Short Live Version

Use this in a fast conversation.

1. "I can move quickly here, but I want to tighten the first lane before I put a number on it."
2. "What is the first workflow you want live before anything else?"
3. "What exact output should that lane produce?"
4. "What should stay out of phase one?"
5. "Roughly how often will this happen?"
6. "Which step, if any, needs to stay under human review?"
7. "The first lane I’m hearing is [summary]. If that is right, I can tell you whether we should quote now, quote with guardrails, narrow once more, or hold the quote until the remaining condition clears."

---

# 7. Email / Async Templates

## Template A, Low-confidence clarification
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

## Template C, Conditional hold
Hi [Name],

I’m comfortable aligning on the commercial structure now, but I do not want to imply a fully live quote until **[condition]** is actually resolved.

If helpful, I can frame the structure now and tie activation timing to that milestone.

## Template D, No-quote yet
Hi [Name],

I do not think the current request is specific enough for a quote we can stand behind yet.

The next step is either to narrow the first lane further around **[workflow]** or resolve **[specific unknown]**, and then I can move quickly from there.

---

# 8. Internal CRO Rules

## Protect trust first
A low-confidence quote should never sound more certain than the delivery path really is.

## Narrow before discounting
If confidence is low because the scope is broad, narrow the promise before changing the price.

## Clarify only what changes the quote
Do not expand into general discovery. Ask only what changes:
- scope
- effort
- review load
- activation timing
- commercial risk

## Restate before sending numbers
No price should go out until the first lane can be restated cleanly.

---

# 9. CRO Quick Rule

If confidence is low:
- **because the ask is vague** -> clarify
- **because the ask is broad** -> narrow
- **because risk is present but bounded** -> guarded quote
- **because activation depends on a condition** -> hold structure, not activation
- **because the request is still too assumption-heavy** -> no quote yet

## Definition of done
CRO should now be able to:
- handle low-confidence task requests without improvising
- ask the smallest clarification set that materially improves quote confidence
- shift into the right fallback quote outcome quickly
- preserve commercial momentum without overpromising
