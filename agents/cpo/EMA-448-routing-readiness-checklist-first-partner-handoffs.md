# Routing Readiness Checklist for First Partner Handoffs

**Issue:** EMA-448  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-440-routing-evidence-checklist-partner-handoff-readiness.md`, `agents/cpo/EMA-428-confidence-to-routing-thresholds-first-live-partner-handoffs.md`, `agents/cpo/EMA-436-evidence-requirements-for-confident-task-routing.md`

---

## 1. Purpose

This document defines the minimum evidence, task shape, and review state required before first-live tasks can be handed to partner or human execution paths.

The key question is:

> Is this task only well-described, or is it actually ready to leave internal routing and enter execution?

For first partner handoffs, readiness must be explicit.

---

## 2. Core Rule

A task is not ready for first partner handoff merely because it looks plausible.
It must satisfy three readiness layers:
- evidence readiness
- task-shape readiness
- review-state readiness

If any one of these layers fails, the task should stay in clarification, internal review, or no-route.

---

## 3. Evidence Readiness Checklist

A first partner handoff requires all of the following:
- [ ] requester email present
- [ ] task intent captured in one sentence
- [ ] requested outcome clearly identifiable
- [ ] extraction confidence is `high`
- [ ] ambiguity flags are explicit
- [ ] no core ambiguity remains
- [ ] partner-fit rationale is explicit
- [ ] risk level is explicit and not elevated enough to block handoff
- [ ] no hard stop applies

If any of these fail, partner handoff is not ready.

---

## 4. Task-Shape Readiness Checklist

Even with evidence present, the task itself must be shaped well enough for third-party execution.

Require:
- [ ] task is singular or cleanly decomposed
- [ ] deliverable or success condition is legible to a third party
- [ ] material constraints are preserved
- [ ] major dependencies are preserved
- [ ] deadline or urgency is captured if relevant
- [ ] important exclusions or boundaries are captured if relevant
- [ ] scope summary can survive external translation without hidden context

If the task still depends on internal interpretation or unstated assumptions, it is not partner-ready.

---

## 5. Review-State Readiness Checklist

First-live partner routing requires a stronger internal state than ordinary human review.

Require:
- [ ] clarification needs are resolved or clearly non-blocking
- [ ] no open internal disagreement about the likely routing destination
- [ ] no pending question would materially change partner fit
- [ ] the team can explain why partner routing is better than internal handling
- [ ] the current state would be safe to operationalize today

This is the handoff-state gate, not just the data-quality gate.

---

## 6. Human Execution Path Readiness

Internal human execution can proceed with a lower bar.
Use this path when:
- [ ] requester email is present
- [ ] best-available task intent exists
- [ ] requested outcome exists or is explicitly missing
- [ ] ambiguity is honestly summarized
- [ ] risk is honestly summarized
- [ ] human review could reduce uncertainty materially

Internal human routing is appropriate when the task appears real and valuable but is not yet partner-ready.

---

## 7. Clarification-State Triggers

Keep the task in clarification when any of these are true:
- deliverable is still unclear
- multiple interpretations remain plausible
- task boundaries are still unstable
- partner-fit depends on an unanswered question
- missing evidence would materially change handoff confidence
- dependencies or constraints may still be incomplete

Clarification is the correct state when the task could become partner-ready with targeted follow-up.

---

## 8. No-Route / Reject Triggers

Do not route when any of these are true:
- requester identity is unreliable
- core intent is unrecoverable
- requested outcome is missing or incoherent
- task is structurally unserious, unsafe, or out of scope
- risk is too high for first-live handling
- hard stop remains unresolved

No-route is preferable to a handoff that exports uncertainty downstream.

---

## 9. Blocking vs Downgrade Rules

### Blocking for partner handoff
These failures block first partner handoff immediately:
- extraction confidence below `high`
- core ambiguity remains
- partner-fit rationale missing
- task is not externally legible
- unresolved risk or hard stop exists
- pending clarification would materially change execution path

### Downgrade to internal human execution
These failures may still allow internal human routing:
- deadline missing
- deliverable format weakly specified
- dependencies incomplete but visible
- scope is usable internally but not partner-clean
- partner fit is plausible but not yet explicit

Interpretation rule:
- if the missing element would force a third party to guess, it blocks partner handoff
- if the missing element only reduces efficiency, it may downgrade to internal human review

---

## 10. Readiness Outcome Matrix

| Readiness state | Outcome |
|---|---|
| Evidence ready + task shape ready + review state ready | route to partner handoff |
| Evidence mostly ready + task valuable + unresolved routing uncertainty | route to internal human review |
| Evidence partial + recoverable gaps | clarification |
| Core evidence missing or hard stop present | do not route |

---

## 11. Recommended Readiness Payload

```ts
interface FirstPartnerHandoffReadiness {
  evidenceReady: boolean;
  taskShapeReady: boolean;
  reviewStateReady: boolean;
  extractionConfidence: 'high' | 'medium' | 'low';
  noCoreAmbiguity: boolean;
  partnerFitExplicit: boolean;
  noBlockingRisk: boolean;
  noHardStop: boolean;
  externallyLegible: boolean;
  recommendedOutcome:
    | 'route_to_partner_handoff'
    | 'route_to_internal_human_review'
    | 'route_to_clarification'
    | 'do_not_route';
  rationale: string;
}
```

---

## 12. Example Outcomes

### Example A: Partner handoff ready
```text
Need an external specialist to produce a benchmark memo comparing inbound routing providers for AI agent email. Deliverable, deadline, constraints, and partner fit are explicit.
```

Result:
- evidence ready: yes
- task shape ready: yes
- review state ready: yes
- outcome: `route_to_partner_handoff`

### Example B: Internal human review
```text
Need help with inbound triage for a sensitive workflow. The request is real, but the exact execution path and outside-fit decision are still under review.
```

Result:
- evidence partly ready
- task shape partly ready
- review state not ready
- outcome: `route_to_internal_human_review`

### Example C: Clarification
```text
Need help with our AI email workflow and can pay, but not sure what exact deliverable we want.
```

Result:
- outcome unclear
- task shape unstable
- outcome: `route_to_clarification`

### Example D: No-route
```text
Can you send this to someone who can just figure it out for us?
```

Result:
- evidence not ready
- core ambiguity present
- outcome: `do_not_route`

---

## 13. Acceptance Criteria

- [ ] Evidence readiness checklist is explicit
- [ ] Task-shape readiness checklist is explicit
- [ ] Review-state readiness checklist is explicit
- [ ] Human execution path rules are explicit
- [ ] Clarification and no-route triggers are explicit
- [ ] Blocking vs downgrade rules are explicit
- [ ] Example outcomes clearly separate partner-ready vs not-ready states

---

## 14. Bottom Line

For first partner handoffs, readiness should be judged on more than evidence completeness.

The task must also be shaped clearly enough for external execution and mature enough in internal review state that the team can hand it off without exporting unresolved ambiguity.