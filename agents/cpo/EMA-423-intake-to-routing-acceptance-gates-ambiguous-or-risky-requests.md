# Intake-to-Routing Acceptance Gates for Ambiguous or Risky Requests

**Issue:** EMA-423  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-415-confidence-scored-routing-policy-paid-alpha-task-matching.md`, `agents/cpo/EMA-410-first-live-intake-qa-rubric-and-routing-handoff-rules.md`

---

## 1. Purpose

This document defines the acceptance gates between inbound intake and routing for ambiguous, incomplete, or risky requests.

Its purpose is to answer one question consistently:

> Is this request safe and well-formed enough to move from intake into routing, or must it stop for clarification, review, or rejection?

---

## 2. Gate Model

Every ambiguous or risky inbound request must pass through four gates, in order:

1. minimum evidence gate
2. ambiguity gate
3. risk gate
4. routing eligibility gate

A request must pass each gate to move forward.
If it fails a gate, the next action is determined immediately rather than deferred ambiguously.

---

## 3. Gate 1: Minimum Evidence Gate

### Required evidence
The request must include, at minimum:
- requester email
- one-sentence task intent
- identifiable requested outcome
- extraction confidence
- explicit ambiguity flags

### Gate result
- **Pass** if all five exist
- **Fail** if any are missing

### Action on fail
- if commercially valuable but recoverable, route to clarification
- otherwise do not route

This is the first hard boundary. No routing should occur without minimum evidence.

---

## 4. Gate 2: Ambiguity Gate

Evaluate whether uncertainty is manageable or blocking.

### Acceptable ambiguity
A request may still proceed beyond this gate if ambiguity is limited to:
- secondary scope details
- budget uncertainty that does not block clarification
- non-critical dependencies
- nice-to-have deliverable refinements

### Blocking ambiguity
A request fails this gate if ambiguity affects:
- what the requester is actually asking for
- what successful delivery would look like
- whether the task is one task or several conflicting tasks
- whether the task is even in paid-alpha scope

### Gate result
- **Pass** if ambiguity is limited and explicit
- **Conditional pass** if ambiguity is real but cleanly clarifiable
- **Fail** if ambiguity blocks safe interpretation

### Action on fail or conditional pass
- conditional pass → clarification
- fail → manual review or no-route depending on strategic value

---

## 5. Gate 3: Risk Gate

Evaluate whether the request introduces material trust, safety, pricing, compliance, or reputation risk.

### Low / normal risk
Proceed if risk is ordinary and no other gate is failing.

### Elevated risk
Escalate if any of these are true:
- regulated or compliance-sensitive context
- trust-sensitive or reputation-sensitive handling
- meaningful downside if routed to the wrong execution path
- unclear pricing exposure or commitment risk
- user asks for behavior near safety or policy boundaries

### Gate result
- **Pass** if low or normal risk
- **Review required** if elevated risk
- **Fail** if risk is unacceptable for paid alpha

### Action on review required or fail
- review required → manual review
- fail → do not route

---

## 6. Gate 4: Routing Eligibility Gate

This gate decides whether the request is now eligible to enter a routing path.

### Eligible for routing
Only if:
- minimum evidence gate passed
- ambiguity is either low or clarifiable
- risk is low/normal or has been explicitly escalated to manual review
- no hard stop applies

### Not eligible for routing
If any of these remain true:
- core task intent is still uncertain
- requested outcome is still not actionable
- hard stop is present
- ambiguity or risk makes autonomous routing unreliable

### Allowed outcomes from this gate
- route to quote
- route to clarification
- route to manual review
- do not route

---

## 7. Hard Stops

A hard stop overrides apparent quality or confidence.
Do not route if any of these are true:
- requester identity is unreliable
- task intent cannot be recovered confidently
- requested outcome is missing
- request is unsafe, disallowed, or outside alpha scope
- parser omitted a critical constraint that would materially change feasibility
- conflicting asks make the routing destination unreliable

Hard stops force either **do not route** or, in rare strategic cases, **manual review**.

---

## 8. Acceptance Gate Matrix

| Gate state | Meaning | Allowed next action |
|---|---|---|
| All gates pass | request is intake-complete enough for downstream handling | route to quote or route onward |
| Minimum evidence pass, ambiguity conditional pass, risk pass | real request but not yet precise enough | clarification |
| Minimum evidence pass, ambiguity pass, risk review required | structurally usable but risky | manual review |
| Minimum evidence fail | not enough evidence to route | clarification or no-route |
| Ambiguity fail | core task not interpretable safely | manual review or no-route |
| Risk fail | unacceptable risk for paid alpha | no-route |
| Hard stop present | routing should not proceed autonomously | no-route or manual review |

---

## 9. Clarification Loop Rules

Clarification is the right next step only when:
- the request seems real
- the missing information is answerable by short follow-up questions
- clarification is likely to materially improve routing confidence

Do not use clarification as a placeholder when the request is fundamentally incoherent or out of scope.

### Example clarification-worthy gaps
- missing deliverable format
- missing deadline
- unclear priority among multiple related asks
- unclear budget intent on an otherwise plausible request

---

## 10. Manual Review Rules

Manual review should be required when:
- risk is elevated but not disqualifying
- the request is strategically valuable despite ambiguity
- multiple possible routing destinations exist with meaningful downside if misrouted
- confidence is too low for autonomous routing, but the request is important enough not to reject automatically

Manual review is an acceptance gate outcome, not an exception.

---

## 11. Rejection / No-Route Rules

Do not route if:
- minimum evidence is not recoverable
- ambiguity is core, not peripheral
- request is spammy, unserious, or out of scope
- risk is too high for current paid-alpha handling
- hard stop conditions remain unresolved

If the request is strategically valuable but still non-routable, it may be parked for human follow-up rather than discarded silently.

---

## 12. Example Gate Outcomes

### Example A: Clarification
```text
We need help with our AI email workflow and can pay, but we are not sure what setup is required.
```

Outcome:
- gate 1 pass
- gate 2 conditional pass
- gate 3 pass
- final action: clarification

### Example B: Manual review
```text
We need an inbound triage workflow for a compliance-heavy financial process and need confidence that nothing is mishandled.
```

Outcome:
- gate 1 pass
- gate 2 pass
- gate 3 review required
- final action: manual review

### Example C: No-route
```text
Can your system just handle our inbox however it thinks is best?
```

Outcome:
- gate 1 may partially pass
- gate 2 fail
- hard stop on unclear outcome
- final action: do not route

### Example D: Route onward
```text
Need a paid memo comparing inbound email routing options for AI agents by Thursday.
```

Outcome:
- all gates pass
- final action: route to quote

---

## 13. Acceptance Criteria

- [ ] Minimum evidence gate is explicit
- [ ] Ambiguity gate is explicit
- [ ] Risk gate is explicit
- [ ] Routing eligibility gate is explicit
- [ ] Hard stops are explicit
- [ ] Clarification, manual review, and no-route outcomes are explicit
- [ ] Example outcomes show each main gate path clearly

---

## 14. Bottom Line

Ambiguous or risky requests should not flow from intake into routing just because they look promising.

They must pass a clear acceptance-gate sequence, with explicit stops for missing evidence, blocking ambiguity, elevated risk, and hard-stop conditions before routing is allowed.