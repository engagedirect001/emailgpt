# Confidence-Scored Routing Policy for Paid-Alpha Task Matching

**Issue:** EMA-415  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-410-first-live-intake-qa-rubric-and-routing-handoff-rules.md`

---

## 1. Purpose

This document defines the confidence-scored routing policy for paid-alpha task matching after intake has been parsed.

It answers four operational questions:
- what confidence bands should exist
- what hard stops override confidence
- when manual review is required
- what minimum evidence is needed before routing to an execution path or partner

---

## 2. Core Policy

Routing should not rely on a single vague confidence label.
It should combine:
- extraction confidence
- task-spec completeness
- ambiguity severity
- risk level
- commercial relevance

The routing decision should then map into a confidence band with an allowed next step.

---

## 3. Confidence Bands

### Band A: High-confidence route
Use when:
- extraction confidence is `high`
- task intent is clear
- requested outcome is clear
- ambiguity flags are minor or empty
- no hard stop is present

**Allowed next step:**
- route to quote
- route to execution-path matching
- route to approved partner matching if partner path is in scope

### Band B: Medium-confidence clarify or route
Use when:
- extraction confidence is `medium`
- task is real and commercially plausible
- outcome is partly clear but some ambiguity remains
- no hard stop is present

**Allowed next step:**
- route to clarification
- route to manual review if high-value or high-risk

### Band C: Low-confidence review only
Use when:
- extraction confidence is `low`
- task appears potentially real but cannot be trusted for autonomous routing
- ambiguity flags affect scope, deliverable, or fit materially

**Allowed next step:**
- manual review only

### Band D: No-route
Use when:
- task intent is not recoverable
- outcome is too vague
- request is outside paid-alpha scope, unsafe, spammy, or structurally unusable
- a hard stop applies

**Allowed next step:**
- do not route
- reject, park, or request structured resubmission only if strategically justified

---

## 4. Hard Stops

A hard stop overrides confidence band optimism.
Even if extraction confidence looks high, do not route when any of these are true:
- requester identity is unreliable
- task intent is not actually clear on inspection
- requested outcome is missing
- request is unsafe or policy-disallowed
- request is outside paid-alpha scope
- parser omitted a critical constraint that changes execution feasibility
- multiple conflicting asks make routing materially unreliable

If a hard stop is present, the case becomes **Band D** or manual review depending on strategic value.

---

## 5. Manual-Review Thresholds

Require manual review when any of these are true:
- extraction confidence is low, but the opportunity appears commercially meaningful
- trust, reputation, compliance, or pricing risk is elevated
- the request could match multiple execution paths with meaningful downside if misrouted
- the inbound mixes multiple tasks that cannot be cleanly decomposed automatically
- the task appears strategically important, even if the parser is only medium-confidence

Manual review is not failure.
It is the correct routing path when the downside of autonomous misrouting is too high.

---

## 6. Minimum Evidence Before Routing

Before routing to any execution path or partner, require at least:
- requester email
- one-sentence task intent
- identifiable requested outcome
- extraction confidence label
- explicit ambiguity flags

### Additional minimum evidence for quote path
Require:
- enough scope clarity to estimate effort
- no unresolved blocker on the core deliverable

### Additional minimum evidence for partner path
Require:
- enough task-shape clarity to know this belongs outside the default internal path
- no major uncertainty about category or fit
- no trust-sensitive ambiguity that would make external handoff risky

---

## 7. Decision Matrix

| Confidence band | Hard stop present? | Risk level | Allowed routing action |
|---|---|---|---|
| Band A | no | low/normal | quote or execution-path matching |
| Band A | yes | any | no-route or manual review |
| Band B | no | low/normal | clarification |
| Band B | no | high | manual review |
| Band B | yes | any | no-route or manual review |
| Band C | no | any | manual review only |
| Band C | yes | any | no-route |
| Band D | any | any | do not route |

---

## 8. Exact Routing Outcomes

### route_to_quote
Use only when:
- confidence band is **A**
- no hard stop exists
- requested outcome is estimate-ready

### route_to_clarification
Use when:
- confidence band is **B**
- missing information can be resolved with targeted questions
- autonomous quote or execution-path matching would be premature

### route_to_manual_review
Use when:
- confidence band is **B** with elevated risk, or **C** without outright disqualification
- commercial value or trust risk justifies human attention

### do_not_route
Use when:
- confidence band is **D**
- or a hard stop makes further routing unsafe or wasteful

---

## 9. Example Cases

### Example 1: High-confidence quote path
```text
Need a paid comparison of inbound routing providers for agent email, delivered as a memo by Friday.
```

Result:
- band: A
- action: `route_to_quote`

### Example 2: Medium-confidence clarification path
```text
We need help setting up inbound email for our AI workflow and can pay, but we are not sure what setup we need.
```

Result:
- band: B
- action: `route_to_clarification`

### Example 3: Low-confidence manual review
```text
We need something around inbound healthcare task triage and maybe agent automation, but there are compliance concerns and internal stakeholders disagree.
```

Result:
- band: C
- action: `route_to_manual_review`

### Example 4: Hard-stop no-route
```text
Can you just take over our inbox and do whatever makes sense?
```

Result:
- band: D
- action: `do_not_route`

---

## 10. Recommended Routing Payload

```ts
interface ConfidenceScoredRoutingDecision {
  confidenceBand: 'A' | 'B' | 'C' | 'D';
  hardStops: string[];
  riskLevel: 'low' | 'normal' | 'high';
  recommendedAction:
    | 'route_to_quote'
    | 'route_to_clarification'
    | 'route_to_manual_review'
    | 'do_not_route';
  minimumEvidenceSatisfied: boolean;
  rationale: string;
}
```

---

## 11. Acceptance Criteria

- [ ] Confidence bands are explicit
- [ ] Hard stops are explicit
- [ ] Manual-review thresholds are explicit
- [ ] Minimum evidence before routing is explicit
- [ ] Decision matrix is operational
- [ ] Example cases show each main route clearly

---

## 12. Bottom Line

For paid-alpha task matching, routing should be confidence-scored, not intuition-scored.

High-confidence cases can move directly toward quote or execution matching, medium-confidence cases should clarify, low-confidence cases should escalate to review, and hard-stop cases should not route at all.