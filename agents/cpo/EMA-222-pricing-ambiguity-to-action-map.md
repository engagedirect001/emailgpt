# Pricing Ambiguity-to-Action Map for Faster Quote Next Steps

**Issue:** EMA-222  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  

---

## 1. Purpose

This map helps the team turn common forms of pricing ambiguity into the next best operational action.

The goal is to reduce hesitation in ambiguous quote threads by making the response path obvious.

This map should:
- identify the ambiguity type quickly
- point to the smallest useful next action
- align with discovery capture and estimate-tightening materials
- stay short enough for live operator use

---

## 2. How to Use It

When a quote thread feels stuck, identify the main ambiguity type first, then take the recommended next step instead of continuing an open-ended discussion.

**Rule:** ambiguity should lead to a specific action, not just a vague note that more clarity is needed.

---

## 3. Ambiguity-to-Action Map

| Ambiguity pattern | What it usually means | Best next action | Output to produce |
|---|---|---|---|
| First deliverable unclear | Customer wants help, but quote unit is not defined | Ask what single deliverable should be priced first | Scoped first-deliverable answer |
| In-scope vs out-of-scope unclear | Request blends several pieces of work | Narrow the quote to one bounded scope | Smaller scoped quote or scope split |
| Missing core input / asset | Team cannot estimate effort reliably yet | Ask for the specific missing asset or input | Input request or hold note |
| Asset quality unknown | Inputs may exist but may require cleanup or reconstruction | Confirm whether assets are usable as-is | Risk note or revised scope assumption |
| Integration path unclear | Complexity may depend on technical environment | Clarify whether setup is standard or custom | Integration assumption summary |
| External dependency unclear | Outside systems or people may affect effort / timing | Identify the dependency owner and dependency impact | Dependency note or hold decision |
| Approval path unclear | Delivery may stall after work starts | Confirm who signs off and when | Approval risk note |
| Timeline pressure unclear | Customer wants speed, but tradeoff is not explicit | Ask whether date or scope is the fixed constraint | Timeline tradeoff answer |
| Stakeholder goal unclear | Requested output is known, but success condition is not | Ask what outcome matters most | Goal clarification |
| Package level unclear | Customer may want a smaller first step or fuller engagement | Ask whether they want the starter scope or broader version priced | Packaging direction |
| Confidence low, interest high | Deal is promising but still too ambiguous for a firm quote | Send honest low-confidence note plus one concrete scoping step | Range + next-step reply |
| Quote range challenged too early | Customer wants certainty before inputs support it | Explain why range is current best answer, then ask the question that would tighten it | Range explanation + clarifier |

---

## 4. Recommended Operator Moves by Pattern

## A. Scope ambiguity
If the customer has not identified the first quoteable unit:
1. Ask what should be priced first  
2. Separate current scope from future scope  
3. Re-anchor the quote on one deliverable

## B. Input ambiguity
If pricing depends on materials not yet confirmed:
1. Ask for the missing asset or input  
2. Confirm whether it exists and is usable  
3. Pause price-tightening until that answer is in

## C. Technical ambiguity
If estimate risk is being driven by implementation unknowns:
1. Ask whether the path is standard or custom  
2. Identify the environment assumption currently being made  
3. Quote against that assumption or hold if too unstable

## D. Commercial ambiguity
If the customer wants certainty but has not made a direction choice:
1. Force a choice between smaller first scope and broader scope  
2. Clarify whether speed or completeness matters more  
3. Move from abstract pricing pressure to a decision point

---

## 5. Short Action Prompts

### Scope
> The cleanest next step is to identify the first deliverable you want priced.

### Missing input
> The estimate mainly depends on **[missing input]**, so that is the next thing to clarify.

### Integration
> I need to confirm whether this follows a standard setup or a custom path before tightening the quote.

### Timeline
> If we had to choose, is the fixed constraint the date or the full scope?

### Packaging
> The fastest way forward is to decide whether we are pricing the smallest useful first version or the broader engagement.

---

## 6. Link to Existing Materials

Use this map together with:
- `EMA-197-pricing-scope-clarifier-questions.md` for the actual questions to ask
- `EMA-209-estimate-tightening-micro-brief-template.md` for summarizing what changed after clarification
- `EMA-216-pricing-discovery-answer-capture-template.md` for recording customer answers cleanly

Recommended flow:
1. Identify ambiguity pattern  
2. Ask the matching clarifier  
3. Capture answer  
4. Fill micro-brief  
5. Update quote / range / next-step reply

---

## 7. Acceptance Criteria for This Deliverable

- [ ] Maps common pricing ambiguity patterns to the next best action
- [ ] Covers missing scope, assets, integrations, timelines, and stakeholder uncertainty
- [ ] Aligns with discovery capture and micro-brief materials
- [ ] Stays short and operational enough for live use
