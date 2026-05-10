# EMA-416, Pricing Guardrails and Quote Fallback Language for Ambiguous Tasks

## Objective
Define pricing guardrails for ambiguous, under-specified, or partially trusted inbound tasks. Include quote fallback language, scope-clarification prompts, and rules for when to refuse instant pricing.

## Default rule
If the task is ambiguous, the goal is not to sound vague. The goal is to narrow the promise before narrowing the price. A fast but unreliable quote damages trust more than a short clarification step.

---

# 1. Pricing Guardrails

## Guardrail 1, Do not instantly price undefined scope
Do not send instant pricing when the task request leaves open any of the following:
- what exact workflow is being asked for
- what output the customer expects
- what volume or frequency is implied
- whether sensitive actions or customer-facing decisions are included
- whether the request is a one-time task or the start of an ongoing lane

**Rule:**
If the workflow cannot be explained back in one sentence, the scope is not ready for instant pricing.

## Guardrail 2, Price the narrowest credible lane
When the request is ambiguous but commercially promising, quote the narrowest version that can be supported now.

**Rule:**
Do not price the customer’s broad intent. Price the smallest bounded lane that creates real value and can expand later.

## Guardrail 3, Separate clarification from commitment
Clarification language should not sound like a soft rejection. It should sound like disciplined commercial scoping.

**Rule:**
Explain that the next step is to tighten the first lane so the quote is usable, not speculative.

## Guardrail 4, Treat sensitive or trust-heavy work as special
If the task touches billing, approvals, customer commitments, irreversible actions, or reputation-sensitive outbound communication, do not auto-price broad scope.

**Rule:**
Narrow the lane first and require manual review before final quote send.

## Guardrail 5, Price uncertainty explicitly when needed
If a quote can move forward but some uncertainty remains, show where the uncertainty lives.

**Rule:**
Use one of these boundaries:
- included volume cap
- manual review assumption
- activation trigger
- expansion / repricing trigger
- validity window

## Guardrail 6, Refuse instant pricing when trust would be damaged by guessing
If the task is too broad, too unclear, or too dependent on unresolved conditions, do not give a fake-precision quote.

**Rule:**
Refusing instant pricing is acceptable when paired with a concrete narrowing step.

---

# 2. When to Refuse Instant Pricing

## Refuse instant pricing when
- the request combines multiple workflows that should be separated
- the customer is asking for a generalized production promise rather than a narrow alpha lane
- expected volume is unknown and materially affects cost or support load
- the request includes exception-heavy or trust-sensitive actions that are not yet bounded
- activation depends on unresolved readiness work
- the task description is so under-specified that any quote would be mostly assumption

## What to do instead
Choose one of three fallback motions:
- **Narrow-first:** convert the request into a smaller quoted lane
- **Clarify-first:** ask 3 to 5 scoped questions before pricing
- **Condition-first:** align on commercial structure now, but tie activation or final quote to a condition

---

# 3. Scope-Clarification Prompts

## Prompt set A, Narrow the workflow
Use when the customer intent is real but too broad.

1. What is the first workflow you want live before anything else?
2. What exact output should this lane produce?
3. What should be explicitly out of scope for the first phase?
4. Is this a one-time task shape or an ongoing repeated lane?

## Prompt set B, Clarify operational load
Use when cost and support depend on volume or exception rate.

1. Roughly how often will this happen?
2. How variable is the input quality?
3. Are there cases that require human review before action?
4. What happens if the system is uncertain or the request is incomplete?

## Prompt set C, Clarify trust sensitivity
Use when the workflow touches reputation, billing, or approvals.

1. Will this send or approve anything customer-facing?
2. Are there actions that cannot be reversed cleanly?
3. What approval step do you want to keep manual in the first phase?
4. What level of human review is required before this feels safe?

## Rule
Do not ask every question. Ask the smallest set needed to make the first quote credible.

---

# 4. Quote Fallback Language

## Template A, Narrow-first fallback
**Use when:** the task is promising, but the request is too broad for instant pricing.

"I do not want to force a quote on a scope that is still wider than the current alpha lane can credibly support. The best move is to price the first narrow workflow we can run cleanly, then expand from proof rather than assumptions."

## Template B, Clarify-first fallback
**Use when:** the workflow is real, but key inputs are missing.

"I can get to a usable quote quickly, but I want to tighten a few parts of the task first so the number reflects a real operating lane rather than a guess."

## Template C, Condition-first fallback
**Use when:** the commercial intent is real, but pricing or activation still depends on one condition.

"I am comfortable shaping the commercial path now, but I do not want to imply a final live quote before the remaining condition is actually cleared."

## Template D, Refuse-instant-price fallback
**Use when:** any instant quote would be misleading.

"I do not think an instant price would be responsible here, because too much of the workflow is still assumption. I would rather narrow the first lane or answer the key scoping questions first, then send a quote that we can actually stand behind."

---

# 5. Short Prospect-Safe Send Templates

## Send template 1, Ambiguous but salvageable
Hi [Name],

There is a real opportunity here, but I do not want to give you a quote that is broader than the first deliverable lane really is.

The cleanest next step is to narrow the first workflow to **[workflow]**, confirm **[1 to 2 key variables]**, and then I can send a quote that reflects a real alpha operating path rather than a guess.

## Send template 2, Clarification before price
Hi [Name],

I can price this quickly, but I want to tighten a few things first so the quote is usable and not assumption-heavy.

The key questions are:
- [question 1]
- [question 2]
- [question 3]

Once those are clear, I can turn around a cleaner quote fast.

## Send template 3, Narrow lane recommendation
Hi [Name],

Instead of pricing the full broad request immediately, I recommend we start by quoting **[narrow lane]**.

That gives us a credible first phase, keeps the promise tight, and creates a cleaner path to expand once the live lane proves out.

## Send template 4, Trust-sensitive caution
Hi [Name],

Because this workflow touches **[billing / approvals / customer-facing communication / irreversible actions]**, I do not want to auto-price a broad version of it.

The safer move is to define the exact first lane, keep the sensitive step under explicit review, and quote that controlled starting shape.

---

# 6. Internal Decision Rules

## Price now when
- the workflow is narrow
- volume assumptions are bounded enough to price
- trust-sensitive steps are either absent or explicitly controlled
- the promise can survive being forwarded internally without caveats

## Clarify before pricing when
- one to three missing facts materially affect effort, risk, or support load
- the workflow is understandable, but not yet bounded tightly enough
- the quote would otherwise rely on hidden assumptions

## Narrow before pricing when
- the request bundles multiple workflows
- the customer is describing an end-state instead of a first lane
- the broad version cannot be supported credibly today

## Refuse instant pricing when
- the ambiguity is too high
- the trust risk is too high
- the unresolved dependency is too central
- the price would look precise but be operationally dishonest

---

# 7. Fast CRO Checklist

Before sending a quote on an ambiguous request, ask:
1. What is the narrowest valuable lane?
2. What part of the request is still assumption?
3. Which assumption changes price materially?
4. Is there any sensitive action that should force manual review?
5. Would this quote still feel honest if the customer shared it with finance or ops?

If any answer is weak, clarify or narrow before pricing.

---

# 8. Recommended Operating Rule

- **Ambiguous but real:** narrow and quote
- **Partially specified:** clarify and quote
- **Condition-dependent:** align structure, but hold final price or activation claim
- **Too broad to trust:** refuse instant pricing and explain the narrowing step

## Definition of done
CRO should now be able to:
- decide when an ambiguous request is still quoteable
- know when to clarify, narrow, or refuse instant pricing
- use fallback language that protects trust without losing momentum
- ask only the minimum scoping questions needed for a credible quote
- avoid fake-precision pricing on under-specified inbound work
