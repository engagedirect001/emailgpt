# Pricing Quote Response Templates by Confidence Band

**Issue:** EMA-127  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Purpose

This document provides reusable customer-facing pricing responses for paid alpha requests across three confidence bands:
- **High confidence**
- **Medium confidence**
- **Low confidence**

The goal is to keep quote language:
- honest
- fast
- consistent
- aligned with actual alpha operating constraints

These templates are usable in email or chat.

---

## 2. Confidence Band Intent

## High Confidence
Use when:
- request maps clearly to a known bundle
- required inputs are present
- risk is low
- team can quote directly without material guesswork

## Medium Confidence
Use when:
- request is likely in-scope
- one or two material details still affect the final fit
- clarification or a scoped assumption is needed before final commitment

## Low Confidence
Use when:
- request is underspecified or unstable
- required inputs are missing
- risk is high enough that quoting now would create bad commitments

---

## 3. Template Set A: High-Confidence Quote Responses

## A1. Direct Bundle Quote, Simple

**Use when:** request cleanly maps to A1-A5 and no meaningful ambiguity remains.

**Template:**

> Thanks, this is clear enough for us to quote directly.  
> Based on your request, the best fit is **[Bundle Name]** at **[$Price]**.  
> 
> That includes:  
> - [Deliverable 1]  
> - [Deliverable 2]  
> - [Deliverable 3]  
> 
> Turnaround: **[time]**  
> Included revisions: **[count]**  
> 
> If you’d like, I can move this into kickoff with the current scope.

## A2. Direct Quote with Light Scope Restatement

**Use when:** quote should restate the scope to prevent drift.

**Template:**

> This looks like a strong fit for **[Bundle Name]**.  
> I’d quote it at **[$Price]** based on the scope below:  
> 
> - Audience: [audience]  
> - Goal: [goal]  
> - Deliverable: [deliverable summary]  
> 
> Included in this package: [brief list]  
> Not included: [brief exclusions if needed]  
> 
> If that scope matches what you want, we can proceed from here.

## A3. Direct Quote with Mild Constraint Note

**Use when:** request is still high-confidence, but one important constraint should be acknowledged.

**Template:**

> We can do this within **[Bundle Name]** at **[$Price]**.  
> 
> I’m assuming we’ll keep the messaging within these constraints:  
> - [constraint 1]  
> - [constraint 2]  
> 
> If that’s right, we can move forward immediately.

---

## 4. Template Set B: Medium-Confidence Responses

## B1. Clarify Then Quote

**Use when:** one short answer would unlock a reliable quote.

**Template:**

> I think this is likely a fit, but I need one detail before I quote it accurately:  
> **[single clarification question]**  
> 
> Once I have that, I can confirm the right package and pricing.

## B2. Provisional Fit, Not Final Quote Yet

**Use when:** likely bundle is visible, but final quote should wait for confirmation.

**Template:**

> This probably fits our **[likely bundle]** package, which is usually **around [$Price]**.  
> Before I confirm that, I need to clarify:  
> **[question]**  
> 
> I want to make sure we don’t over- or under-scope the work.

## B3. Narrow Scope Before Quoting

**Use when:** request is drifting broad and needs to be reduced to a clean first package.

**Template:**

> We can likely help here, but the request currently spans more than one deliverable.  
> 
> The cleanest next step is to scope **[narrow first deliverable]** first.  
> If that’s the part you want us to price now, I can quote that directly.

## B4. Clarify Customer Goal Before Quoting

**Use when:** output is described, but success condition is unclear.

**Template:**

> Before I quote this, I want to make sure we’re optimizing for the right result.  
> What matters most here: **[reply / booked meeting / reactivation / reusable templates / other]**?  
> 
> That answer will determine the best package and shape of the deliverable.

---

## 5. Template Set C: Low-Confidence Responses

## C1. Do Not Quote Yet, Missing Core Inputs

**Use when:** critical fields are missing.

**Template:**

> I’m not ready to quote this accurately yet because we’re missing a few required details:  
> - [missing item 1]  
> - [missing item 2]  
> - [missing item 3]  
> 
> Once I have those, I can recommend the right package and pricing.

## C2. High-Risk / Weakly Grounded Request

**Use when:** investor, performance-claim, or compliance-sensitive request lacks grounding.

**Template:**

> I don’t want to quote this on assumptions, because the request includes details that need firmer grounding first.  
> 
> Before we proceed, I need:  
> - [approved facts / metrics / claims]  
> - [constraint or review boundary]  
> 
> Once those are confirmed, I can tell you whether this fits the current alpha package and what the correct price should be.

## C3. Scope Mismatch, Re-Scope Required

**Use when:** request exceeds the selected package materially.

**Template:**

> The request as written goes beyond the scope of **[bundle/package]**.  
> Right now it includes both:  
> - [in-scope item]  
> - [out-of-scope item]  
> 
> If you want, we can either:  
> 1. price just the in-scope piece first, or  
> 2. re-scope this as a broader request.  
> 
> I’d avoid quoting it as a standard package until that’s clarified.

## C4. Hold with Safe Next Step

**Use when:** operator should not improvise and needs to pause quote cleanly.

**Template:**

> I’m going to hold off on pricing this for the moment so we don’t make the wrong commitment.  
> The next step is to confirm **[most important unresolved factor]**.  
> Once that’s settled, I can come back with a clean scope and quote.

---

## 6. Special Use Templates

## D1. Founder-Friendly Fast Reply

**Use when:** short response needed in chat or fast async channel.

> Likely fit, but I need one detail before quoting: **[question]**. Once I have that, I can confirm package + price.

## D2. Ops-Style Structured Reply

**Use when:** internal operator or concierge wants a more operational tone.

> Current quote status: **[Ready / Needs clarification / Blocked]**  
> Likely package: **[bundle]**  
> Blocking question: **[question]**  
> Next action: **[clarify / narrow / escalate]**

## D3. Cautious Risk-Aware Reply

**Use when:** request is sensitive but not being rejected.

> We may be able to support this, but I want to verify the factual and scope boundaries before quoting it.  
> The key thing I need confirmed is: **[question]**.

---

## 7. Template Selection Guide

| Situation | Template family |
|---|---|
| Clean A1-A5 fit | A templates |
| One missing detail | B1 or B2 |
| Broad request needs narrowing | B3 |
| Goal unclear | B4 |
| Missing core inputs | C1 |
| High factual / compliance risk | C2 |
| Scope mismatch | C3 |
| Need safe pause | C4 |
| Fast chat reply | D1 |
| Internal ops note | D2 |

---

## 8. Language Rules

All quote responses should:
- state what we do know
- avoid pretending certainty we do not have
- avoid over-promising scope
- explain the next step cleanly
- sound calm and operational

### Avoid
- “We can do everything you asked” when scope is unclear
- “This should be fine” without grounding
- over-quoting while still confused

### Prefer
- “likely fit”
- “before I quote accurately”
- “I want to avoid over- or under-scoping this”
- “once I have that, I can confirm package and pricing”

---

## 9. Acceptance Criteria for This Deliverable

- [ ] High-, medium-, and low-confidence quote responses are clearly differentiated
- [ ] Templates are usable in both email and chat
- [ ] Responses keep promises aligned with current alpha reality
- [ ] Operators can choose a quote response style without improvising
