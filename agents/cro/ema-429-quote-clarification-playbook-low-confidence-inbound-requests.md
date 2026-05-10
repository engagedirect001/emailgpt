# EMA-429, Quote Clarification Playbook for Low-Confidence Inbound Requests

## Objective
Create the CRO playbook for clarifying low-confidence inbound requests before pricing. Include the minimum clarification questions, fallback pricing positions, and when to defer quoting.

## Default rule
Low confidence does not automatically mean lost momentum. It means the next move should reduce uncertainty before the quote creates a promise we cannot comfortably support. The playbook should help the CRO clarify just enough to regain confidence, not drown the prospect in discovery.

---

# 1. What Low Confidence Means

Use this playbook when the request is commercially interesting but the current quote confidence is too weak for a clean price.

Typical low-confidence causes:
- the workflow is too vague
- the first-lane scope is too broad
- volume or exception load is unknown
- trust-sensitive actions are present
- activation depends on unresolved conditions
- the request mixes immediate need with future-state ambition

## Rule
When confidence is low, the goal is to identify the smallest missing fact set that would make the quote honest.

---

# 2. Clarification Sequence

## Step 1, Identify the failure mode
Pick the main reason confidence is low:
- **vague workflow**
- **broad scope**
- **unknown volume / load**
- **trust-sensitive action**
- **dependency / activation uncertainty**
- **mixed request, first lane plus future state**

Do not ask every question from every category. Start with the dominant failure mode.

## Step 2, Ask the minimum clarifying questions
### A. If the workflow is vague
Ask:
1. What is the first workflow you want live before anything else?
2. What exact output should that first lane produce?
3. What should definitely stay out of scope for phase one?

### B. If the scope is too broad
Ask:
1. Which single lane matters most first?
2. What part can wait until phase two?
3. What is the smallest version that would still create value for you?

### C. If volume or support load is unclear
Ask:
1. Roughly how often will this happen?
2. How variable is the input quality?
3. How often do you expect exceptions or special handling?

### D. If the workflow is trust-sensitive
Ask:
1. Which steps require explicit human review?
2. Which actions cannot be reversed cleanly?
3. What approval boundary would make the first phase feel safe?

### E. If activation depends on unresolved conditions
Ask:
1. Is the need immediate, or is the goal to align commercial structure now?
2. Which condition must be true before activation is real?
3. Are you comfortable holding scope and price structure while activation timing stays conditional?

### F. If the request mixes first lane and future vision
Ask:
1. What is the first lane you would pay for now?
2. What is the broader end-state you eventually want?
3. Which of those two are you asking me to quote today?

## Step 3, Route to the right next motion
After clarification, choose one:
- **Quote now** if the lane is now narrow and honest
- **Quote with guardrails** if the lane is real but still needs explicit review boundaries
- **Hold structure, defer live quote** if activation depends on a remaining condition
- **Narrow again before quoting** if the request is still too broad
- **Defer quoting** if uncertainty remains too high for a responsible price

---

# 3. Fallback Pricing Positions

## Position A, Narrow-lane quote
Use when clarification produces one bounded first lane.

**Commercial stance:**
Quote the smallest valuable lane now and leave expansion outside the initial promise.

**Suggested line:**
"Now that the first lane is clear, I can quote the narrow operating path we can support credibly today and leave broader expansion for later proof."

## Position B, Controlled-scope quote
Use when the lane is quoteable, but manual review or explicit controls still matter.

**Commercial stance:**
Quote with review boundaries, included assumptions, and explicit expansion triggers.

**Suggested line:**
"I can quote this as a controlled alpha lane, with the sensitive or variable step kept inside an explicit review boundary rather than implied as fully open automation."

## Position C, Structure now, activation later
Use when the prospect wants momentum, but activation depends on a condition.

**Commercial stance:**
Align on commercial shape now, but tie live start to the remaining condition.

**Suggested line:**
"I am comfortable aligning on the commercial structure now, while keeping activation explicitly tied to the remaining condition that still needs to clear."

## Position D, Clarify more before pricing
Use when one clarification round helped, but not enough.

**Commercial stance:**
Ask a second, smaller clarification set instead of forcing the quote.

**Suggested line:**
"We are closer, but there are still one or two assumptions that would make the price less reliable than I want. I would rather tighten those now than hand you a number we immediately need to reinterpret."

## Position E, Defer quoting
Use when the request is still too assumption-heavy or trust-sensitive.

**Commercial stance:**
Do not issue a price yet.

**Suggested line:**
"I do not think a responsible quote exists yet for this shape as written. The next step is either to narrow the lane further or wait until the remaining uncertainty is resolved."

---

# 4. When to Defer Quoting

Defer quoting when:
- the first workflow is still not clear after clarification
- the customer keeps describing a broad end-state instead of a first lane
- sensitive actions remain unbounded
- expected volume still changes effort materially and no cap is acceptable
- activation depends on a condition that is too central to ignore
- any quote would still look firmer than the underlying delivery path really is

## Rule
Deferring the quote is acceptable if the next narrowing step is clear, specific, and short.

---

# 5. Short Send Templates

## Template 1, Clarification request
Hi [Name],

I think there is a real path here, but I want to tighten a few points before I put a price on it so the quote reflects a real operating lane rather than a guess.

The key questions are:
- [question 1]
- [question 2]
- [question 3]

Once those are clear, I can move quickly.

## Template 2, Narrowed lane confirmation
Hi [Name],

Thanks, this helps. The first lane now looks clear enough to scope as **[workflow]**, with **[boundary]** kept out of the initial phase.

That gives me enough to quote a credible alpha starting shape instead of a broad assumption-heavy version.

## Template 3, Controlled-scope clarification
Hi [Name],

I think we can move here, but only if we keep **[sensitive step]** inside an explicit review boundary during the first phase.

If that works for you, I can quote the controlled lane now and leave the broader path for later expansion.

## Template 4, Conditional hold
Hi [Name],

I am comfortable aligning on the commercial shape now, but I do not want to present a fully live quote until **[condition]** is actually resolved.

If useful, I can frame the structure now and tie activation timing to that milestone.

## Template 5, Quote defer
Hi [Name],

I do not think the current request is specific enough for a quote we can stand behind yet.

The cleanest next step is to narrow the first lane further around **[workflow]** or answer **[specific unknown]**, and then I can move quickly from there.

---

# 6. Internal CRO Checklist

Before pricing a low-confidence request, ask:
1. What is the actual reason confidence is low?
2. What is the minimum question set that fixes that reason?
3. Is there a narrow lane I could quote right now if the answers come back clean?
4. Would the quote still be honest if forwarded to finance, ops, or the founder?
5. If confidence stayed low after one clarification pass, should I narrow again or defer?

---

# 7. Recommended Operating Rule

- **Unclear ask:** clarify the workflow
- **Broad ask:** narrow the lane
- **Sensitive ask:** add explicit review boundaries
- **Condition-dependent ask:** separate commercial structure from live activation
- **Still low-confidence after one pass:** defer the quote rather than fake precision

## Definition of done
CRO should now be able to:
- diagnose why quote confidence is low
- ask the minimum clarification questions needed by failure mode
- choose the right fallback pricing position
- know when to narrow, hold, or defer instead of forcing a bad quote
- preserve momentum without overpromising on low-confidence inbound work
