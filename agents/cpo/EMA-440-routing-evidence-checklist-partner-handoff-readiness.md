# Routing Evidence Checklist for Partner Handoff Readiness

**Issue:** EMA-440  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-428-confidence-to-routing-thresholds-first-live-partner-handoffs.md`, `agents/cpo/EMA-436-evidence-requirements-for-confident-task-routing.md`

---

## 1. Purpose

This document defines the checklist of evidence and fields required before a task can be routed to a partner or human execution path.

Its purpose is operational:

> Before routing externally, can an operator verify that the task is partner-ready from recorded evidence alone?

If not, the task is not ready for partner handoff.

---

## 2. Core Rule

Partner handoff readiness requires a stricter checklist than internal human routing.

Internal human routing may proceed with some bounded uncertainty.
Partner handoff may proceed only when the evidence record is complete enough that an external party could receive the task without material loss, confusion, or trust risk.

---

## 3. Partner Handoff Readiness Checklist

A task is partner-handoff ready only if all required checklist items below are satisfied.

### A. Identity checklist
- [ ] requester email is present
- [ ] requester identity is reliable enough for follow-up
- [ ] no trust concern exists about the source identity

### B. Intent checklist
- [ ] task intent is captured in one sentence
- [ ] the primary ask is unambiguous
- [ ] multiple asks, if present, have been separated or normalized

### C. Outcome checklist
- [ ] requested outcome is identifiable
- [ ] success condition or deliverable is understandable
- [ ] the outcome would make sense to a third party without extra interpretation

### D. Scope and constraints checklist
- [ ] material constraints are preserved
- [ ] critical dependencies are preserved
- [ ] deadline or urgency is captured if present
- [ ] important exclusions or boundaries are captured if present

### E. Confidence and ambiguity checklist
- [ ] extraction confidence is `high`
- [ ] ambiguity flags are explicit
- [ ] no core ambiguity remains about the ask or outcome
- [ ] no hidden uncertainty remains in the routing rationale

### F. Fit and destination checklist
- [ ] partner-fit rationale is explicit
- [ ] task category is known confidently enough for external routing
- [ ] partner path is more appropriate than internal automation or internal review

### G. Risk checklist
- [ ] risk level is explicit
- [ ] no elevated trust or reputation concern blocks handoff
- [ ] no unresolved compliance, safety, or policy concern blocks handoff
- [ ] no hard stop applies

### H. Translation readiness checklist
- [ ] the task can be understood by a third party without access to hidden context
- [ ] the scope summary is externally legible
- [ ] constraints and dependencies will survive external translation
- [ ] the routing rationale can be reconstructed from the evidence record

---

## 4. Human Execution Path Checklist

Internal human execution has a lower bar than partner handoff.
A task may route to internal human review when these are satisfied:

- [ ] requester email is present
- [ ] a best-available task intent exists
- [ ] requested outcome exists or the missing outcome is made explicit
- [ ] ambiguity is summarized honestly
- [ ] risk is summarized honestly
- [ ] the value of review justifies human attention

This path is appropriate when the task is important but not yet partner-ready.

---

## 5. Clarification Triggers

Do not route to partner. Clarify first when any of these are true:
- deliverable is still unclear
- core scope is too broad
- multiple plausible interpretations remain
- partner-fit is not yet evidenced
- missing fields would change the routing destination materially
- important constraints or dependencies may have been lost

Clarification is appropriate when the task appears real and recoverable.

---

## 6. Rejection / No-Route Triggers

Do not route at all when any of these are true:
- requester identity is unreliable
- requested outcome is missing
- ambiguity is core, not peripheral
- risk is unacceptable for paid alpha
- the request is unsafe, unserious, or out of scope
- a hard stop remains unresolved

No-route is preferable to a low-integrity handoff.

---

## 7. Evidence Severity Rules

### Blocking failures
Any failure in these items blocks partner handoff immediately:
- requester email missing
- task intent unclear
- requested outcome unclear
- extraction confidence below `high`
- core ambiguity remains
- partner-fit rationale missing
- elevated unresolved risk
- hard stop present

### Downgrade failures
These failures may still allow internal human routing, but not partner handoff:
- deadline missing
- deliverable format missing
- dependencies partly incomplete
- constraints summarized weakly
- fit is plausible but not explicit

Interpretation rule:
- if the missing evidence changes third-party execution confidence, it is blocking for partner handoff
- if it only affects efficiency, it may downgrade to internal review instead

---

## 8. Readiness Outcomes

| Checklist result | Routing outcome |
|---|---|
| All partner checklist items pass | route to partner handoff |
| Core evidence present, but partner checklist has blocking gaps | route to internal human review or clarification |
| Core evidence weak, but request appears recoverable | clarification |
| Core evidence missing or hard stop present | do not route |

---

## 9. Recommended Checklist Payload

```ts
interface PartnerHandoffReadinessChecklist {
  requesterEmailPresent: boolean;
  identityReliable: boolean;
  taskIntentClear: boolean;
  requestedOutcomeClear: boolean;
  constraintsPreserved: boolean;
  dependenciesPreserved: boolean;
  extractionConfidenceHigh: boolean;
  ambiguityExplicit: boolean;
  noCoreAmbiguity: boolean;
  partnerFitExplicit: boolean;
  riskLevel: 'low' | 'normal' | 'high';
  noBlockingRisk: boolean;
  noHardStop: boolean;
  thirdPartyLegible: boolean;
  recommendedOutcome:
    | 'route_to_partner_handoff'
    | 'route_to_internal_human_review'
    | 'route_to_clarification'
    | 'do_not_route';
}
```

---

## 10. Example Outcomes

### Example A: Partner-ready
```text
Need an external specialist to produce a benchmark memo comparing inbound routing providers for AI agent email. Deliverable, deadline, constraints, and category are all explicit.
```

Checklist result:
- all partner-readiness items pass
- outcome: `route_to_partner_handoff`

### Example B: Human review, not partner
```text
Need help with inbound triage for a sensitive compliance workflow. We may want outside help, but the exact scope is still being worked out.
```

Checklist result:
- core evidence mostly present
- risk elevated
- partner-fit not yet explicit
- outcome: `route_to_internal_human_review`

### Example C: Clarification
```text
Need help with our AI email workflow and can pay, but not sure exactly what deliverable we need.
```

Checklist result:
- outcome unclear
- partner-fit missing
- outcome: `route_to_clarification`

### Example D: No-route
```text
Can you send this to somebody who can just figure it out?
```

Checklist result:
- outcome unclear
- ambiguity core
- outcome: `do_not_route`

---

## 11. Acceptance Criteria

- [ ] Partner-handoff checklist is explicit
- [ ] Internal human-routing checklist is explicit
- [ ] Clarification triggers are explicit
- [ ] Rejection triggers are explicit
- [ ] Blocking versus downgrade failures are explicit
- [ ] Example outcomes show partner-ready vs not-ready cases clearly

---

## 12. Bottom Line

Partner handoff readiness should be checklist-based, not vibe-based.

If the task cannot pass an explicit evidence checklist that proves identity, intent, outcome, fit, risk, and third-party legibility, it should not be routed externally.