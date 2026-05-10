# Quote Follow-Up Variants for Pending, Narrowed, and Deferred Pricing Cases

**Issue:** EMA-134  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Purpose

These templates cover the follow-up moments after an initial quote conversation is started but not yet fully closed.

Use them when pricing is:
- pending a clarification
- narrowed to a smaller scope
- revised after new information
- deferred because the request is not quote-ready

**Goal:** keep the conversation moving without over-committing.

---

## 2. Template Families

This bank includes follow-ups for 4 states:

1. **Pending Clarification**
2. **Narrowed Scope**
3. **Revised Estimate**
4. **Deferred for Now**

Each template is designed for email or chat with minimal editing.

---

## 3. Pending Clarification Templates

## A1. Waiting on One Key Answer

**Use when:** a single missing detail blocks accurate quoting.

> Quick follow-up on this. I’m still waiting on one detail before I can confirm package and pricing:  
> **[question]**  
> 
> Once I have that, I can send the cleanest next-step quote.

## A2. Reminder, Still Holding Quote

**Use when:** customer has gone quiet after the first clarification ask.

> Following up here, I haven’t quoted this yet because I’m still missing:  
> **[missing detail]**  
> 
> As soon as you send that, I can confirm the right package and price.

## A3. Friendly Founder-Style Version

**Use when:** conversational chat / founder context.

> Just nudging this one, I’m blocked on one detail before I price it properly: **[question]**.

### Notes
- Do not re-ask multiple questions if one is still unanswered.
- Keep the reminder specific, not generic.

---

## 4. Narrowed Scope Templates

## B1. Propose a Smaller First Package

**Use when:** request is broader than the original bundle and should be reduced.

> The cleanest way to move forward is to scope **[narrowed deliverable]** first.  
> 
> I can price that portion now at **[$price or likely bundle]**, then we can decide whether to expand after that.

## B2. Confirm Scope Split Explicitly

**Use when:** customer asked for multiple types of work.

> Right now your request includes both:  
> - [in-scope item]  
> - [out-of-scope or separate item]  
> 
> To keep the quote accurate, I’d recommend pricing the first piece separately before we expand scope.

## B3. Narrowing After Clarification

**Use when:** customer’s follow-up made it clear the original package was too broad.

> Thanks, that helps. Based on your clarification, I’d narrow this to **[revised package / smaller deliverable]** rather than quote the broader request all at once.  
> 
> If that works for you, I can confirm pricing on that scope now.

### Notes
- Always explain why narrowing protects quote accuracy.
- Do not imply the broader work is included unless it is explicitly re-scoped.

---

## 5. Revised Estimate Templates

## C1. Revised Quote After Clarification

**Use when:** customer answered, and quote changed modestly.

> Thanks, that gives me enough to update the quote.  
> Based on the clarified scope, the best fit is now **[bundle / package]** at **[$price]**.  
> 
> That reflects:  
> - [scope factor 1]  
> - [scope factor 2]

## C2. Revised Quote After Scope Increase

**Use when:** clarification revealed more work than the original assumption.

> I’ve updated the quote based on the added scope.  
> With **[new requirement]** included, I’d price this at **[$price]** rather than the earlier estimate.  
> 
> If you want, I can also re-scope it down to keep it within the smaller package.

## C3. Revised Quote After Risk Reduction

**Use when:** request was risky or vague, but now sufficiently grounded.

> Thanks, the added detail reduces the uncertainty here.  
> I can now quote this cleanly as **[bundle]** at **[$price]** with the current inputs.

### Notes
- Always explain what changed, not just the number.
- Revised estimate language should feel grounded, not arbitrary.

---

## 6. Deferred-for-Now Templates

## D1. Not Ready to Quote Yet

**Use when:** missing critical inputs still prevent pricing.

> I’m going to hold off on quoting this for now because we still don’t have the minimum inputs needed to price it accurately.  
> 
> Missing items:  
> - [item 1]  
> - [item 2]

## D2. High-Risk Defer

**Use when:** request remains too risky to quote safely.

> I’m not comfortable quoting this yet because the request still depends on details that materially affect factual or reputational risk.  
> 
> Before we proceed, I need:  
> - [grounding requirement]  
> - [constraint or approval boundary]

## D3. Soft Pause, Keep Relationship Warm

**Use when:** need to defer without sounding like a rejection.

> We may still be able to help here, but I don’t want to send pricing until the scope and constraints are firm enough to avoid a bad commitment.  
> 
> Once you confirm **[key unresolved item]**, I can pick this back up quickly.

## D4. Scope Not Quoteable in Current Alpha

**Use when:** request appears outside current alpha shape.

> This request looks broader than the work we’re currently packaging in paid alpha.  
> Rather than give you a misleading quote, I’d want to re-scope it first before putting pricing in front of you.

### Notes
- “Deferred” should not sound evasive.
- Always pair defer language with a concrete next step.

---

## 7. Short-Form Chat Variants

## Pending
> Need one detail before I can quote this properly: **[question]**.

## Narrowed
> I’d scope **[narrowed item]** first and quote that cleanly.

## Revised
> With the new detail, the right quote is **[$price / bundle]**.

## Deferred
> Not ready to quote yet, still missing **[key item]**.

---

## 8. Selection Guide

| Situation | Template family |
|---|---|
| Waiting on a single answer | A templates |
| Need to reduce / split scope | B templates |
| Price changed after clarification | C templates |
| Still too unclear or risky | D templates |
| Fast async chat | Short-form variants |

---

## 9. Language Rules

Follow-up messages should:
- state what is blocking progress
- state the next step cleanly
- avoid fake certainty
- avoid restating the whole quote history unless needed
- stay concise

### Prefer
- “before I confirm pricing”
- “to keep the quote accurate”
- “the cleanest way to move forward”
- “I’d rather not make the wrong commitment”

### Avoid
- “We’re still figuring it out”
- “Maybe this works”
- vague chase messages with no concrete ask

---

## 10. Acceptance Criteria for This Deliverable

- [ ] Covers pending, narrowed, revised, and deferred pricing conversations
- [ ] Safe for email or chat use
- [ ] Keeps quote promises aligned with current alpha reality
- [ ] Gives operators reusable follow-up language without improvising
