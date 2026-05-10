# Execution-Readiness Checklist for Partner Routing

**Issue:** EMA-454  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-448-routing-readiness-checklist-first-partner-handoffs.md`, `agents/cpo/EMA-450-partner-routing-readiness-evidence-pack.md`, `agents/cpo/EMA-440-routing-evidence-checklist-partner-handoff-readiness.md`

---

## 1. Purpose

This document defines the checklist required before first-live tasks can route to partner or human execution.

The distinction here is important:

> A task may be routing-ready before it is execution-ready.

Execution-readiness means the receiver can start work without needing hidden interpretation, missing fundamentals, or a fresh clarification loop.

---

## 2. Core Rule

For partner routing, execution-readiness requires all three of these to be true:
- the routing evidence is complete
- the handoff artifact is externally legible
- the remaining uncertainty is low enough that execution can begin safely

If any of those are false, the task should remain in internal review, clarification, or no-route.

---

## 3. Execution-Readiness Checklist

A task is execution-ready for partner routing only if all of the following pass.

### A. Identity and source readiness
- [ ] requester email is present
- [ ] requester identity is reliable enough for follow-up
- [ ] no trust issue exists that would block operational handoff

### B. Task definition readiness
- [ ] task intent is clear in one sentence
- [ ] the primary ask is unambiguous
- [ ] multiple asks have been split or normalized
- [ ] the receiver would know what work to start on

### C. Outcome readiness
- [ ] requested outcome is clear
- [ ] success condition or deliverable is understandable
- [ ] deliverable format is known, or absence is explicitly acceptable

### D. Scope readiness
- [ ] material constraints are preserved
- [ ] critical dependencies are preserved
- [ ] deadline or urgency is captured if relevant
- [ ] boundaries and exclusions are captured if relevant
- [ ] no missing scope element would materially change execution start

### E. Confidence and ambiguity readiness
- [ ] extraction confidence is `high`
- [ ] ambiguity flags are explicit
- [ ] no core ambiguity remains
- [ ] no unresolved question would change what execution actually means

### F. Fit and route readiness
- [ ] partner-fit rationale is explicit
- [ ] external routing is preferable to internal handling for this case
- [ ] the receiver category is known well enough to avoid misrouting

### G. Risk readiness
- [ ] risk level is explicit
- [ ] no unresolved compliance, safety, or policy concern blocks execution
- [ ] no unresolved trust or reputation concern blocks execution
- [ ] no hard stop applies

### H. Handoff artifact readiness
- [ ] the scope summary is third-party legible
- [ ] constraints and dependencies survive translation
- [ ] no hidden internal context is required to begin work
- [ ] the handoff pack is sufficient as a standalone execution brief

---

## 4. Human Execution Checklist

Internal human execution can proceed with a lower bar than partner execution.
Use internal human routing when:
- [ ] requester email is present
- [ ] best-available task intent exists
- [ ] requested outcome exists or missing outcome is explicit
- [ ] ambiguity is summarized honestly
- [ ] risk is summarized honestly
- [ ] a human can usefully resolve the remaining uncertainty before external routing

This is the right downgrade path when the task is real but not yet partner-executable.

---

## 5. Clarification Triggers

Keep the task in clarification when any of these are true:
- deliverable is still unclear
- task boundaries are unstable
- dependencies or constraints may still be incomplete
- unanswered questions would materially change execution start
- partner-fit depends on missing information

Clarification is appropriate when the task looks recoverable and additional answers can make it execution-ready.

---

## 6. No-Route / Reject Triggers

Do not route when any of these are true:
- requester identity is unreliable
- core intent is unrecoverable
- requested outcome is missing or incoherent
- the request is unsafe, out of scope, or unserious
- risk is too high for first-live handling
- a hard stop remains unresolved

No-route is preferable to exporting an execution problem downstream.

---

## 7. Blocking vs Downgrade Rules

### Blocking for partner execution
These failures block partner execution immediately:
- extraction confidence below `high`
- core ambiguity remains
- deliverable is not execution-legible
- partner-fit rationale missing
- hard stop present
- unresolved question would change the execution start state
- hidden context is required to do the work

### Downgrade to internal human execution
These failures may still allow internal human routing:
- deadline missing
- deliverable format weakly specified
- dependencies incomplete but visible
- scope is usable internally but not external-ready
- partner-fit plausible but not explicit

Interpretation rule:
- if the missing item would make a third party guess how to start, it blocks partner execution
- if the missing item mainly reduces speed or neatness, it may downgrade instead

---

## 8. Execution Outcome Matrix

| State | Outcome |
|---|---|
| Routing evidence complete + execution brief complete + no blocking uncertainty | route to partner handoff |
| Task real and valuable, but not execution-clean externally | route to internal human review |
| Recoverable gaps remain | clarification |
| Core evidence missing or hard stop present | do not route |

---

## 9. Recommended Execution-Readiness Payload

```ts
interface PartnerExecutionReadiness {
  identityReady: boolean;
  taskDefinitionReady: boolean;
  outcomeReady: boolean;
  scopeReady: boolean;
  ambiguityReady: boolean;
  fitReady: boolean;
  riskReady: boolean;
  handoffArtifactReady: boolean;
  extractionConfidence: 'high' | 'medium' | 'low';
  noCoreAmbiguity: boolean;
  noHardStop: boolean;
  recommendedOutcome:
    | 'route_to_partner_handoff'
    | 'route_to_internal_human_review'
    | 'route_to_clarification'
    | 'do_not_route';
  rationale: string;
}
```

---

## 10. Example Outcomes

### Example A: Partner execution-ready
```text
Need an external specialist to produce a benchmark memo comparing inbound routing providers for AI agent email. Deliverable, deadline, constraints, and partner fit are explicit.
```

Result:
- all execution-readiness checks pass
- outcome: `route_to_partner_handoff`

### Example B: Internal human review
```text
Need outside help with a sensitive inbound triage workflow, but the exact deliverable and execution path still need internal judgment.
```

Result:
- evidence substantial
- execution start still underdefined
- outcome: `route_to_internal_human_review`

### Example C: Clarification
```text
Need help with our AI email workflow and can pay, but not sure what exact output we want.
```

Result:
- outcome not execution-ready
- outcome: `route_to_clarification`

### Example D: No-route
```text
Can you send this to someone who can just figure it out?
```

Result:
- core ambiguity present
- outcome: `do_not_route`

---

## 11. Acceptance Criteria

- [ ] Execution-readiness checklist is explicit
- [ ] Human execution downgrade path is explicit
- [ ] Clarification and no-route triggers are explicit
- [ ] Blocking vs downgrade rules are explicit
- [ ] Execution outcome matrix is operational
- [ ] Payload is implementation-ready
- [ ] Example outcomes clearly separate routing-ready vs execution-ready states

---

## 12. Bottom Line

For first-live partner routing, the team should not stop at “good enough to route.”

They should confirm the task is good enough to execute, with a standalone brief, low blocking ambiguity, and no hidden internal context before handing it off externally.