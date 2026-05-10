# Quote-Readiness Checklist Before Sending Customer Pricing

**Issue:** EMA-120  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Purpose

This checklist is the final pre-send gate before a quote is sent to a customer.

Use it to make sure the team is not pricing:
- from guesswork
- from incomplete intake
- from unresolved risk
- from hidden scope mismatch

**Goal:** allow founder, ops, or product to verify quote quality in under 3 minutes.

---

## 2. Quote-Readiness Standard

A quote is ready to send only if all 4 conditions are true:

1. **Scope is understood**
2. **Inputs are sufficient**
3. **Confidence is high enough**
4. **Risk posture is acceptable**

If any of these fail, do not send pricing yet.

---

## 3. The Checklist

## A. Scope Check

| Check | Pass if... |
|---|---|
| Bundle mapping | Request maps cleanly to one paid alpha bundle or explicitly scoped package |
| Deliverable clarity | We know what output is being priced |
| No hidden extras | Customer is not assuming extra work beyond the quoted scope |
| Scope language is usable | Operator can describe the quote in one clear sentence |

**Fail examples:**
- “A1 outreach” but customer also expects lead research and CRM import
- “templates” but no clarity on what type of templates

---

## B. Input Sufficiency Check

| Check | Pass if... |
|---|---|
| Objective present | We know what outcome the customer wants |
| Audience present | We know who the email is for |
| CTA present | We know what action the recipient should take |
| Core context present | Product/service context is sufficient |
| Bundle-specific inputs present | Required fields for that request type exist |
| Assets present if required | Source email, links, metrics, or examples are present when needed |

**Fail examples:**
- follow-up request without original email
- investor outreach request without usable metrics
- win-back request without target segment or return angle

---

## C. Clarification Completion Check

| Check | Pass if... |
|---|---|
| Main ambiguity resolved | The one thing blocking quote clarity has been answered |
| No unresolved critical question | Operator is not still guessing about price-relevant facts |
| Clarification loop contained | We did not keep looping unnecessarily |
| Packet updated | Clarification answer is reflected in packet / task spec |

**Rule:** If the clarification answer did not materially improve confidence, do not quote yet.

---

## D. Confidence-Band Check

| Band | Quote allowed? | Rule |
|---|---|---|
| High | Yes | Safe to quote |
| Medium | Sometimes | Only if ambiguity is minor and risk is low/medium |
| Low | No | Do not quote yet |

### High confidence means
- operator could hand the request to execution without guessing the brief
- quote would not likely need re-scoping after one more conversation

### Medium confidence means
- quote may still be okay, but only if open questions are not scope-defining

### Low confidence means
- too many assumptions remain
- pricing accuracy would be weak
- customer expectations are likely unstable

---

## E. Risk and Safety Check

| Check | Pass if... |
|---|---|
| Factual grounding | Claims or metrics are grounded enough for the request type |
| Compliance sensitivity | No unresolved legal/compliance constraint affects pricing or deliverable shape |
| Reputation sensitivity | Messaging request does not require risky assumptions |
| Customer constraints | Important must-include / must-avoid constraints are captured |
| Escalation need | Any high-risk request has been escalated or cleared before quote |

**Rule:** no high-risk, weakly grounded request should be quoted as normal flow.

---

## F. Pricing Logic Check

| Check | Pass if... |
|---|---|
| Bundle price fit | Chosen price/package matches actual request shape |
| No underquote risk | Quote does not ignore material complexity |
| No overquote confusion | Price is defensible based on scoped work |
| Quote notes ready | Any assumptions or package boundaries can be stated clearly |

**Fail examples:**
- quoting A1 when customer really needs A1 + research support
- quoting A4 without investor-claim grounding

---

## 4. Escalation Triggers Before Quote

Escalate before sending pricing if any of the following are true:

- request includes investor/fundraising claims without grounded inputs
- request has regulated/compliance-sensitive language and no clear guardrails
- scope mismatch is substantial and operator is unsure whether to re-scope or narrow
- customer-specific constraints materially change execution difficulty
- quote would rely on assumptions the customer has not confirmed
- confidence is Medium and risk is High

---

## 5. Do-Not-Quote-Yet Triggers

Do not send customer pricing yet if:

- confidence is Low
- required bundle-specific input is missing
- clarification answer did not resolve the main ambiguity
- bundle mapping is still unstable
- the request likely exceeds the selected package
- the request is high-risk and unresolved

---

## 6. Quick Operator Card

```text
QUOTE-READINESS CHECK

1. Scope
[ ] One clear bundle/package
[ ] Output being priced is explicit
[ ] No hidden extras assumed

2. Inputs
[ ] Objective
[ ] Audience
[ ] CTA
[ ] Core context
[ ] Bundle-specific inputs
[ ] Required assets present

3. Clarification
[ ] Main ambiguity resolved
[ ] No critical open question remains
[ ] Packet updated with answer

4. Confidence
[ ] High, or Medium with acceptable low/medium risk
[ ] Not Low

5. Risk
[ ] Facts grounded
[ ] Constraints captured
[ ] No unresolved high-risk concern

6. Pricing logic
[ ] Price matches actual scoped work
[ ] Quote assumptions can be stated clearly
```

---

## 7. Sample Quote Posture Outcomes

### Quote Now
Use when:
- scope is clear
- inputs are complete
- confidence is High
- risk is Low or acceptable Medium

### Clarify Before Quote
Use when:
- one answer would unlock quote accuracy
- confidence is Medium
- risk is not High

### Escalate Before Quote
Use when:
- high-risk request is still present
- quote may create bad commitments or trust issues

### Do Not Quote Yet
Use when:
- low confidence
- required inputs missing
- scope still unstable

---

## 8. Suggested Quote-Readiness Object

```typescript
interface QuoteReadinessReview {
  taskId: string;
  bundleType?: "A1" | "A2" | "A3" | "A4" | "A5";
  scopeClear: boolean;
  inputsSufficient: boolean;
  clarificationComplete: boolean;
  confidence: "high" | "medium" | "low";
  risk: "low" | "medium" | "high";
  pricingLogicClear: boolean;
  escalationRequired: boolean;
  quoteReady: boolean;
  blockedReasons: string[];
  notes?: string;
}
```

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Founder, ops, or product can use it in under 3 minutes
- [ ] Confidence-band readiness is explicit
- [ ] Safety / escalation triggers are explicit
- [ ] The checklist is durable across the current paid alpha bundles
