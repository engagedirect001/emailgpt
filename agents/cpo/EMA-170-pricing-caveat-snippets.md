# Pricing Caveat Snippets for Scope Ambiguity and Hidden-Risk Scenarios

**Issue:** EMA-170  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Purpose

These snippets help the team communicate pricing uncertainty clearly when hidden scope or delivery risk may still exist.

They are designed for cases where the quote is directionally valid, but the team should flag specific caveats before treating pricing as fully firm.

The language should:
- keep trust high
- make uncertainty explicit
- avoid alarmist or evasive wording
- stay easy to insert into quotes and follow-ups

---

## 2. How to Use These Caveats

Use these as short inserts inside broader pricing replies when the request includes:
- unclear scope boundaries
- missing assets or inputs
- external dependencies
- integration uncertainty
- operational unknowns that could change delivery effort

**Rule:** name the caveat, explain why it matters, and say what would remove it.

---

## 3. Scope Ambiguity Caveats

## A1. General Scope Ambiguity

> This pricing assumes the scope stays close to what we’ve discussed so far. If the requested deliverable expands materially, the quote may need to move with it.

## A2. Not Everything Is Fully Defined Yet

> I can price the current version of the request, but a few scope edges are still soft, so I’d treat this as firm only within the boundaries we’ve outlined.

## A3. Scope May Be Broader Than It Looks

> The quote is based on the clearly defined portion of the work. If additional requirements surface during scoping, I’d want to revisit pricing rather than hide that change.

## A4. Short Chat Variant

> Current price assumes the scope stays inside the version we’ve defined so far.

---

## 4. Missing Asset Caveats

## B1. Inputs Not Yet Provided

> This quote assumes the needed source materials arrive in usable form. If key inputs are still missing or need reconstruction, that can change the work involved.

## B2. Asset Quality Caveat

> I’m pricing this assuming your existing assets are usable enough to support the deliverable without major cleanup or rebuilding.

## B3. Missing Content / Data Caveat

> If we still need to create or reconstruct core inputs before the main deliverable can begin, I’d want to treat that as additional scope rather than bury it inside the current quote.

## B4. Short Chat Variant

> This assumes the necessary inputs arrive usable and don’t require major cleanup first.

---

## 5. External Dependency Caveats

## C1. Third-Party Dependency Caveat

> The pricing assumes external dependencies behave as expected and do not create extra coordination, waiting, or workaround effort.

## C2. Customer-Side Dependency Caveat

> If the work depends on approvals, access, or decisions outside our control, timing and effort can shift even if the core deliverable stays the same.

## C3. Partner / Vendor Dependency Caveat

> I’m treating this quote as valid assuming third-party handoffs are reasonably smooth. If those dependencies become a larger part of the work, we may need to re-scope.

## C4. Short Chat Variant

> This price assumes external dependencies stay light and don’t become a major workstream.

---

## 6. Integration Unknown Caveats

## D1. Integration Complexity Caveat

> The quote assumes the integration path is close to the expected shape. If the implementation environment introduces extra complexity, I’d rather revisit scope than overstate certainty now.

## D2. Environment Unknowns Caveat

> I can quote against the expected setup, but if the real environment differs materially from that assumption, the work may need to be re-estimated.

## D3. Unknown System Constraint Caveat

> This pricing assumes there are no hidden technical constraints that turn a straightforward integration into custom exception work.

## D4. Short Chat Variant

> Current quote assumes the integration behaves close to the expected setup.

---

## 7. Hidden-Risk Caveats

## E1. Light Risk Acknowledgment

> I don’t see a blocker here, but I do want to flag that the current price assumes no major hidden constraints emerge once the work starts.

## E2. Trust-Safe Caveat

> I’d rather be explicit about this now: the quote is solid for the visible scope, but hidden complexity could still affect the final effort if new constraints surface.

## E3. Delivery-Risk Caveat

> The current number reflects the work we can see today. If the request carries hidden operational complexity, I’d want to adjust scope openly rather than force the original quote.

## E4. Short Chat Variant

> Quote is solid for the visible scope, with the usual caveat that hidden complexity can change effort.

---

## 8. What Removes the Caveat

## F1. Clarify the Next Step

> The easiest way to remove that uncertainty is to confirm **[missing asset / dependency / technical assumption]** before we lock the quote.

## F2. Scope Lock Version

> Once we lock **[boundary / deliverable / environment detail]**, I can treat the pricing with more confidence.

## F3. Input-Driven Version

> If you can provide **[specific input]**, that would narrow the uncertainty materially.

---

## 9. Combined Reply Patterns

## Pattern 1: Quote + Scope Caveat

> Based on the current scope, I’d quote this at **[$price / bundle]**. That assumes the deliverable stays close to the version we’ve defined so far.

## Pattern 2: Quote + Missing Asset Caveat

> I can price this now, but I’m assuming the required source materials arrive usable and do not require substantial cleanup or reconstruction first.

## Pattern 3: Quote + External Dependency Caveat

> The current quote works assuming external approvals and dependencies stay light. If they become a larger part of the work, I’d want to revisit scope explicitly.

## Pattern 4: Quote + Integration Caveat

> I’m pricing this against the expected setup. If the real implementation environment introduces extra complexity, we may need to tighten the estimate once that’s visible.

## Pattern 5: Quote + Hidden-Risk Caveat + Next Step

> The quote is solid for the visible scope, with the caveat that hidden complexity can still affect effort. The fastest way to remove that uncertainty is to confirm **[open item]**.

---

## 10. Short Chat Variants

### Scope
> Price assumes the scope stays close to what we’ve defined.

### Missing assets
> This assumes the inputs arrive usable and don’t need major rebuilding.

### External dependency
> Quote assumes outside dependencies stay light.

### Integration
> Current pricing assumes the integration path is close to the expected setup.

### Hidden risk
> Solid for visible scope, with normal caveat for hidden complexity.

---

## 11. Language Rules

### Prefer
- “assumes”
- “visible scope”
- “if additional requirements surface”
- “revisit scope openly”
- “remove uncertainty by confirming”

### Avoid
- fear-heavy language
- vague warnings with no concrete source of risk
- defensive legal-style disclaimers
- implying the quote is unreliable when it is mostly sound
- hiding uncertainty instead of naming it

---

## 12. Acceptance Criteria for This Deliverable

- [ ] Covers unclear scope, missing assets, external dependencies, and integration unknowns
- [ ] Stays aligned with confidence-band explanations and quote templates
- [ ] Makes uncertainty explicit without sounding evasive or alarming
- [ ] Gives operators reusable insertable caveat language for quotes and follow-ups
