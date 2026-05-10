# Intake-to-Quote Calibration Rubric for Ambiguous and Risky Requests

**Issue:** EMA-107  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Purpose

This rubric helps operators decide how to respond when an inbound paid alpha request is:
- unclear
- partially specified
- scope-misaligned
- factual-risky
- compliance- or reputation-sensitive

**Goal:** Keep quote behavior consistent without improvising.

---

## 2. The 4 Quote Postures

Every ambiguous or risky request should land in one of 4 quote postures.

| Posture | Meaning | Operator action |
|---|---|---|
| **Quote Now** | Enough confidence and low enough risk to price immediately | Send bundle quote |
| **Clarify Then Quote** | Likely in-scope, but one short clarification is needed | Ask 1 targeted question, then quote |
| **Escalate Before Quote** | Risk or ambiguity is high enough that an ops lead should review | Hold and escalate |
| **Do Not Quote Yet** | Missing critical inputs or unsupported claims make quoting unsafe | Block until inputs arrive |

---

## 3. Core Decision Inputs

Operators should assess 4 dimensions before quoting:

### 3.1 Scope Fit
- Does the request map clearly to one current alpha bundle?
- Is the customer asking for work beyond the bundle?

### 3.2 Input Completeness
- Do we have the minimum fields to understand objective, audience, CTA, and context?
- Are the bundle-specific required inputs present?

### 3.3 Confidence
- How confident are we that the current packet would produce the right deliverable?

### 3.4 Risk
- Could quoting or executing create factual, compliance, or reputation harm?

---

## 4. Confidence Bands

## High Confidence
Use when:
- request matches known bundle cleanly
- objective and audience are explicit
- required inputs are present
- little or no risk-sensitive interpretation is needed

**Default quote posture:** Quote Now

## Medium Confidence
Use when:
- request is probably in-scope
- one or two material details are fuzzy
- operator can identify a short clarification that would de-risk the quote

**Default quote posture:** Clarify Then Quote

## Low Confidence
Use when:
- packet leaves major room for interpretation
- multiple assumptions would affect scope, price, or output
- risk-sensitive claims are weakly grounded

**Default quote posture:** Do Not Quote Yet or Escalate Before Quote

### Rule
**No request with Low confidence may be quoted immediately.**

---

## 5. Risk Bands

## Low Risk
- generic outreach or templating work
- no sensitive claims
- no regulated/compliance-heavy context

**Allowed postures:** Quote Now, Clarify Then Quote

## Medium Risk
- customer-specific constraints matter a lot
- request touches churn, incentives, or brand tone sensitivity
- some claims exist, but are probably grounded

**Allowed postures:** Clarify Then Quote, Escalate Before Quote (if uncertainty remains)

## High Risk
- investor/fundraising claims
- regulated or compliance-sensitive messaging
- strong performance claims without evidence
- reputation-sensitive scenarios where a wrong send could cause harm

**Allowed postures:** Escalate Before Quote or Do Not Quote Yet

### Rule
**No High Risk request should be quoted if factual grounding is incomplete.**

---

## 6. Decision Matrix

| Confidence | Risk | Default posture |
|---|---|---|
| High | Low | Quote Now |
| High | Medium | Quote Now if constraints are explicit, otherwise Clarify Then Quote |
| High | High | Escalate Before Quote |
| Medium | Low | Clarify Then Quote |
| Medium | Medium | Clarify Then Quote |
| Medium | High | Escalate Before Quote |
| Low | Low | Do Not Quote Yet |
| Low | Medium | Do Not Quote Yet |
| Low | High | Escalate Before Quote or Do Not Quote Yet |

---

## 7. Clarify vs Escalate vs Block Rules

## Clarify Then Quote when
- one short answer would resolve the main ambiguity
- bundle mapping is likely correct
- risk is low or medium
- operator expects quote to remain within standard bundle bounds

### Example
“Need sales templates” → ask which sales situations matter most.

## Escalate Before Quote when
- risk is high
- pricing could mislead without senior review
- claims, incentives, or tone have material trust implications
- the request is in-scope but operator should not decide alone

### Example
Investor outreach with vague traction claims.

## Do Not Quote Yet when
- minimum required inputs are missing
- request clearly exceeds bundle scope without scoping decision
- quoting would require unsafe assumptions

### Example
Follow-up sequence request with no original email provided.

---

## 8. Practical Rubric by Scenario

## 8.1 Ambiguous but Likely In-Scope
**Pattern:** Customer selects a valid bundle but gives underspecified details.

### Operator move
1. Identify the single most important missing variable.
2. Ask one short clarification question.
3. Do not broaden scope while clarifying.
4. Quote only after answer comes back.

### Example question
- “Which 5 sales situations should the template pack cover first?”

### Quote posture
**Clarify Then Quote**

---

## 8.2 Scope Mismatch
**Pattern:** Customer selects a bundle but asks for extra work outside it.

### Operator move
1. Name the current bundle boundary clearly.
2. Ask whether customer wants only the in-scope piece or a broader custom scope.
3. Do not quote the selected bundle as if it includes the extra work.

### Example
A1 selected, but customer also asks for lead list building and CRM import.

### Quote posture
**Do Not Quote Yet**

---

## 8.3 Weak Factual Grounding
**Pattern:** Request contains claims that matter, but source inputs are vague.

### Operator move
1. Ask for exact approved claims or source facts.
2. Flag `high_factual_risk`.
3. Escalate if customer wants persuasive copy without grounded facts.

### Example
Investor outreach request says “growing fast” with no actual metrics.

### Quote posture
**Escalate Before Quote** or **Do Not Quote Yet**

---

## 8.4 Constraint-Sensitive Request
**Pattern:** Customer has important tone/compliance/brand constraints that affect deliverable shape.

### Operator move
1. Confirm those constraints explicitly.
2. If constraints are clear, quote can proceed.
3. If constraints are missing or contradictory, clarify first.

### Example
Win-back request where discounts may not be allowed.

### Quote posture
**Clarify Then Quote**

---

## 9. Link to Operator Review Gate

Before a quote is sent, the request should pass the operator review gate:

- bundle mapping identified
- minimum intake fields present
- confidence band assigned
- risk band assigned
- quote posture selected
- clarification or escalation action recorded

If any of those are missing, the packet is not quote-ready.

---

## 10. Link to Task Spec Expectations

A request can move from intake to quoting only if the operator can produce a usable task spec skeleton with:
- objective
- audience
- CTA
- product/service context
- bundle-specific required inputs
- constraints/risk notes

If the operator cannot produce that skeleton without guessing, **do not quote yet**.

---

## 11. Fast Operator Checklist

```text
1. Does this map cleanly to one alpha bundle?
2. Do I know objective, audience, CTA, and core context?
3. What is the confidence band: High / Medium / Low?
4. What is the risk band: Low / Medium / High?
5. Pick posture:
   - Quote Now
   - Clarify Then Quote
   - Escalate Before Quote
   - Do Not Quote Yet
6. Record the single next move.
```

---

## 12. Sample Next-Move Templates

### Clarify Then Quote
“Before I quote this accurately, I need one detail: [question]. Once I have that, I can confirm the right package and pricing.”

### Escalate Before Quote
“This request is likely in scope, but it includes risk-sensitive details that need review before we quote confidently.”

### Do Not Quote Yet
“We can’t quote this accurately yet because we’re missing required inputs: [list]. Once those are provided, we can continue.”

---

## 13. Acceptance Criteria for This Deliverable

- [ ] Operators can choose a consistent quote posture for ambiguous and risky requests
- [ ] Confidence band rules are explicit
- [ ] High-risk requests have clear no-quote conditions
- [ ] The rubric ties back to the operator review gate and task-spec expectations
