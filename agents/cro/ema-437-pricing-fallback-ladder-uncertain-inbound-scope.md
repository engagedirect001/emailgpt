# EMA-437, Pricing Fallback Ladder for Uncertain Inbound Scope

## Objective
Create the pricing fallback ladder for inbound requests with uncertain scope. Include clarify-first prompts, guarded quote positions, and no-quote conditions.

## Default rule
When scope is uncertain, the CRO should not jump from "can’t quote" straight to "ask for more detail" without structure. The right motion is a ladder: move from highest-confidence quoteable state downward until the request reaches a level that is honest, supportable, and commercially useful.

---

# 1. The Pricing Fallback Ladder

## Level 1, Clean quote now
**Use when:**
- the workflow is narrow and explainable
- the first-lane boundary is clear
- key variables that affect effort are known enough
- trust-sensitive steps are absent or explicitly controlled
- no unresolved condition blocks real activation

**Commercial motion:**
Quote immediately.

**Suggested line:**
"This is narrow enough to quote cleanly, so I can move now with a bounded alpha lane and keep the operating limits explicit."

## Level 2, Guarded quote
**Use when:**
- the lane is quoteable, but variability or trust sensitivity still needs explicit control
- manual review or bounded assumptions are still part of the path
- the quote is honest only if the guardrails are visible

**Commercial motion:**
Quote with boundaries.

**Visible guardrails may include:**
- included volume cap
- manual review assumption
- explicit out-of-scope items
- activation trigger
- expansion / repricing trigger

**Suggested line:**
"I can quote this as a controlled lane, with the uncertain or sensitive step kept inside explicit boundaries rather than implied as fully open scope."

## Level 3, Clarify then quote
**Use when:**
- 1 to 3 missing facts materially affect price
- the workflow is real, but the quote would otherwise hide assumptions
- the lane is probably viable once the missing inputs are answered

**Commercial motion:**
Ask the minimum clarifying questions, then quote quickly.

**Suggested line:**
"I can get this into a usable quote quickly, but I want to tighten a few variables first so the price reflects a real operating lane rather than a guess."

## Level 4, Narrow then quote
**Use when:**
- the request is understandable, but broader than the current alpha promise can support
- multiple workflows are bundled together
- the customer is describing an end-state instead of a first lane

**Commercial motion:**
Recommend a smaller quoted lane first.

**Suggested line:**
"The right move is to quote the narrowest lane that creates value now, rather than price the full broader intent before the first path is proven."

## Level 5, Structure now, activate later
**Use when:**
- the prospect wants commercial momentum now
- activation or final price integrity still depends on one condition
- live start timing is not yet fully supportable

**Commercial motion:**
Align on structure, but keep activation or final quote conditional.

**Suggested line:**
"I am comfortable shaping the commercial structure now, while keeping activation explicitly tied to the remaining condition that still needs to clear."

## Level 6, No quote yet
**Use when:**
- ambiguity remains too high
- trust or reputation risk is too high
- the first lane is still not clear after clarification
- expected effort still changes materially and no cap or narrowing step is acceptable
- any quote would look firmer than the delivery path really is

**Commercial motion:**
Do not quote yet.

**Suggested line:**
"I do not think a responsible quote exists yet for this shape as written. The next step is to narrow the lane or resolve the remaining uncertainty first."

---

# 2. How to Move Down the Ladder

## Start at Level 1 and test downward
Ask, in order:
1. Can I explain the first lane in one sentence?
2. Are the effort-driving variables bounded enough to price?
3. Are any sensitive steps controlled?
4. Is there any unresolved condition central to activation?

If all four are yes -> Level 1 or 2.
If one to three inputs are missing -> Level 3.
If the request is too broad -> Level 4.
If activation depends on a condition -> Level 5.
If the request is still too risky or assumption-heavy -> Level 6.

---

# 3. Clarify-First Prompts by Ladder Level

## For Level 3, Clarify then quote
Use the minimum set needed:
- What is the first workflow you want live before anything else?
- What exact output should that lane produce?
- Roughly how often will this happen?
- What part requires human review?

## For Level 4, Narrow then quote
Use these:
- Which single lane matters most first?
- What should stay out of phase one?
- What is the smallest version that would still create value?

## For Level 5, Structure now, activate later
Use these:
- Which condition still has to clear before activation is real?
- Do you want to align on structure now, or wait to quote until the condition clears?
- Are you comfortable treating activation timing as milestone-based for now?

---

# 4. Guarded Quote Positions

## Position A, Volume-guarded quote
Use when frequency or volume is still somewhat uncertain.

**Boundary:** included cap + repricing trigger

## Position B, Review-guarded quote
Use when some steps require explicit human review.

**Boundary:** manual review assumption + out-of-scope sensitive steps

## Position C, Scope-guarded quote
Use when the first lane is viable, but broader expansion is not.

**Boundary:** first-lane only + explicit phase-two exclusion

## Position D, Activation-guarded quote
Use when commercial shape is real, but go-live still depends on a condition.

**Boundary:** structure now + activation trigger

---

# 5. No-Quote Conditions

Do not issue even a guarded quote when:
- the first workflow still cannot be described clearly
- the customer refuses to narrow an obviously broad request
- sensitive actions remain inside the quote without control boundaries
- volume uncertainty is so large that any number would be misleading
- the quote would likely need immediate reinterpretation once ops reviews it

## Rule
A no-quote decision should always be paired with a clear next step: clarify, narrow, or wait for a condition.

---

# 6. Short Send Templates

## Level 2, Guarded quote
"I can quote this as a controlled starting lane, with the uncertain pieces kept inside explicit boundaries so the price reflects the real operating path rather than the broadest possible version."

## Level 3, Clarify then quote
"I can get this into a usable quote quickly, but I want to tighten a few variables first so the number reflects a real lane rather than hidden assumptions."

## Level 4, Narrow then quote
"Instead of pricing the whole broad request immediately, I recommend we quote the first narrow lane that creates value now and expand from there."

## Level 5, Structure now, activate later
"I am comfortable aligning on the commercial shape now, while keeping activation tied to the remaining condition that still needs to clear."

## Level 6, No quote yet
"I do not think a responsible quote exists yet for this shape as written. The right next step is to narrow the lane further or resolve the remaining uncertainty first."

---

# 7. CRO Quick Rule

- If it is **clear**, quote.
- If it is **bounded but variable**, guard it.
- If it is **missing a few facts**, clarify.
- If it is **too broad**, narrow.
- If it is **condition-dependent**, separate structure from activation.
- If it is **still too uncertain**, do not quote yet.

## Definition of done
CRO should now be able to:
- place uncertain inbound work on a clear fallback rung
- know what motion comes next from each rung
- choose between guarded quote, clarify, narrow, conditional hold, or no-quote
- protect trust without letting uncertain scope collapse commercial momentum
