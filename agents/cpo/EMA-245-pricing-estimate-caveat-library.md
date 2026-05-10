# Pricing Estimate Caveat Library for Uncertainty and Scope-Risk Disclosure

**Issue:** EMA-245  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  

---

## 1. Purpose

This library gives the team reusable caveat language for estimates that carry meaningful uncertainty or scope risk.

The goal is to make estimate caveats more consistent, more honest, and easier to apply without overloading the quote.

This library should:
- stay short and operator-friendly
- map clearly to low, medium, and high confidence estimates
- cover the most common risk patterns in pricing conversations
- align with the estimate confidence rubric and quote-readiness checklist

---

## 2. How to Use This Library

Use these snippets inside scoped estimates or follow-up replies when the team needs to disclose uncertainty clearly.

**Rule:** only use caveats that match a real estimate-moving condition. Do not stack caveats mechanically.

---

## 3. Cross-Band Caveat Guidance

### Low confidence
Use stronger caveat language when:
- scope is still shifting
- important inputs are missing
- technical or stakeholder uncertainty may still reshape the work

### Medium confidence
Use narrower caveats when:
- the scoped estimate is usable, but one or two estimate-moving variables remain

### High confidence
Use only light caveats when:
- scope is stable and major estimate-moving unknowns are largely resolved

---

## 4. Scope-Uncertainty Caveats

### Low confidence
> This estimate assumes the scoped deliverable stays close to the current definition. If the work expands materially, pricing would need to move with it.

### Medium confidence
> This estimate is based on the scoped version of the work we have defined so far, with only limited room for scope variation.

### High confidence
> This pricing is firm for the scoped deliverable as currently defined.

---

## 5. Dependency-Risk Caveats

### Low confidence
> The estimate still depends on external factors that may materially affect timing or effort, so I would not treat it as fully locked yet.

### Medium confidence
> This estimate assumes dependencies remain close to the expected path and do not introduce substantial additional coordination or rework.

### High confidence
> External dependencies are understood well enough that they are not expected to materially shift the scoped estimate.

---

## 6. Asset-Ambiguity Caveats

### Low confidence
> This estimate still depends on the condition and completeness of the source materials, which may change the actual work required.

### Medium confidence
> The estimate assumes the available materials are broadly usable, with no major reconstruction or cleanup beyond what has already been discussed.

### High confidence
> Required assets are understood well enough that they are not expected to materially change the estimate.

---

## 7. Timeline-Variability Caveats

### Low confidence
> Timing pressure may still change the shape of the work, so this estimate should be treated as conditional until scope and delivery constraints are better aligned.

### Medium confidence
> This estimate assumes the current timeline remains realistic for the scoped deliverable and does not require a materially compressed delivery path.

### High confidence
> The current delivery timing is already reflected in the scoped estimate.

---

## 8. Integration-Unknown Caveats

### Low confidence
> The estimate is still sensitive to implementation unknowns, so I would avoid treating it as final until the environment assumptions are confirmed.

### Medium confidence
> This estimate assumes the implementation path is close to the expected setup and does not introduce custom exception work beyond the scoped version discussed.

### High confidence
> Integration assumptions are stable enough that they are not expected to materially shift the scoped estimate.

---

## 9. Short Insert Variants

### Scope
> Assumes the scoped deliverable stays close to the version defined here.

### Dependency
> Assumes dependencies remain close to the expected path.

### Assets
> Assumes the current materials are usable without major reconstruction.

### Timeline
> Assumes the delivery timeline stays close to current expectations.

### Integration
> Assumes the implementation path is close to the expected setup.

---

## 10. Recommended Usage Rules

- Use **low-confidence caveats** when the estimate is still materially exposed to unknowns  
- Use **medium-confidence caveats** when the estimate is usable but not fully locked  
- Use **high-confidence caveats** only as light boundary-setting language  
- If more than two heavy caveats are needed, consider narrowing scope or holding instead of sending the estimate as-is

---

## 11. Link to Related Materials

Use with:
- `EMA-237-pricing-estimate-confidence-rubric.md` to assign the confidence band  
- `EMA-231-pricing-quote-readiness-checklist.md` to decide whether the estimate should be sent  
- `EMA-222-pricing-ambiguity-to-action-map.md` if uncertainty is still too high and action is needed before send

Recommended flow:
1. Assign confidence band  
2. Select only the caveat(s) that match real estimate-moving conditions  
3. Run quote-readiness check  
4. Send, narrow, range, or hold

---

## 12. Acceptance Criteria for This Deliverable

- [ ] Provides reusable caveat language for low, medium, and high confidence estimates
- [ ] Covers scope uncertainty, dependency risk, asset ambiguity, timeline variability, and integration unknowns
- [ ] Aligns with the estimate confidence rubric and quote-readiness checklist
- [ ] Stays short and operator-friendly
