# Evidence Requirements for Confident Task Routing

**Issue:** EMA-436  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-415-confidence-scored-routing-policy-paid-alpha-task-matching.md`, `agents/cpo/EMA-423-intake-to-routing-acceptance-gates-ambiguous-or-risky-requests.md`, `agents/cpo/EMA-428-confidence-to-routing-thresholds-first-live-partner-handoffs.md`

---

## 1. Purpose

This document defines the minimum evidence required before a task can move from intake into confident routing.

The goal is to answer a simple operational question:

> Do we have enough evidence to trust this routing decision, or are we still guessing?

Routing confidence must come from evidence quality, not from model tone or optimistic interpretation.

---

## 2. Core Rule

A task should be considered confidently routable only when:
- the core request is evidenced, not inferred loosely
- missing information is explicit
- ambiguity is bounded
- risk is surfaced
- the destination decision can be justified from recorded fields

If the routing rationale cannot be reconstructed from the intake evidence, the task is not yet ready for confident routing.

---

## 3. Minimum Evidence Bundle

Every task must contain this minimum evidence bundle before routing is considered:
- requester email
- one-sentence task intent
- identifiable requested outcome
- extraction confidence label
- explicit ambiguity flags

These five elements are the baseline proof set.
Without them, routing confidence should be treated as insufficient.

---

## 4. Evidence Tiers

### Tier 0: Insufficient evidence
Characteristics:
- core fields missing
- intent or outcome not recoverable reliably
- ambiguity is implicit or hidden

Allowed outcome:
- do not route
- or clarification only if the request appears recoverable

### Tier 1: Partial evidence
Characteristics:
- minimum bundle is incomplete or weak
- a real request may exist, but evidence is missing on scope, deliverable, or fit
- routing destination would still rely on guesswork

Allowed outcome:
- clarification
- manual review in strategically important cases

### Tier 2: Sufficient internal evidence
Characteristics:
- minimum evidence bundle complete
- ambiguity is limited or clearly bounded
- destination can be justified for internal handling
- no unresolved hard stop

Allowed outcome:
- route to quote
- route to clarification
- route to internal review

### Tier 3: Sufficient partner-ready evidence
Characteristics:
- all Tier 2 evidence exists
- partner-fit evidence is explicit
- constraints and dependencies are preserved
- risk summary supports external handoff
- no core ambiguity remains

Allowed outcome:
- route to partner handoff

---

## 5. Required Evidence by Decision Dimension

### A. Identity evidence
Require:
- valid requester email
- enough identity continuity to support a reply or follow-up

If weak:
- hard stop or no-route

### B. Intent evidence
Require:
- a one-sentence statement of what the requester wants
- no unresolved ambiguity about the primary ask

If weak:
- clarification or no-route

### C. Outcome evidence
Require:
- a describable end state, deliverable, or success condition

If weak:
- clarification, manual review, or no-route depending on value

### D. Scope evidence
Require when present:
- critical constraints
- major dependencies
- important deadlines or urgency
- task boundaries if multiple asks appear

If weak:
- no confident routing to execution or partner

### E. Fit evidence
Require:
- enough signal to decide whether this belongs in internal automation, internal review, or partner path

If weak:
- internal review only

### F. Risk evidence
Require:
- explicit statement of low, normal, or high risk
- clear note of any trust, compliance, pricing, safety, or reputation concerns

If weak:
- no confident routing to higher-commitment paths

---

## 6. Missing-Field Rules

The following missing fields block confident routing immediately:
- requester email
- task intent
- requested outcome
- extraction confidence
- ambiguity flags

The following missing fields do not always block routing, but they lower the allowed routing ceiling:
- deadline
- budget signal
- dependency detail
- deliverable format
- partner-fit rationale

Interpretation rule:
- if a missing field changes destination confidence materially, treat it as blocking
- if a missing field only affects optimization, routing may still proceed internally

---

## 7. Ambiguity Rules

Ambiguity must be recorded explicitly, not absorbed silently.

### Bounded ambiguity
Allowed when:
- the core ask is still interpretable
- the missing detail can be resolved without changing the likely routing destination

### Unbounded ambiguity
Not allowed when:
- the core ask may mean multiple materially different tasks
- the outcome may change depending on interpretation
- partner fit or execution path depends on missing context

Bounded ambiguity may still allow internal routing.
Unbounded ambiguity blocks confident routing.

---

## 8. Evidence-to-Routing Matrix

| Evidence tier | Ambiguity level | Risk level | Allowed routing ceiling |
|---|---|---|---|
| Tier 0 | any | any | do not route |
| Tier 1 | bounded or unclear | low/normal | clarification |
| Tier 1 | any | high | manual review or no-route |
| Tier 2 | bounded | low/normal | internal routing |
| Tier 2 | bounded | high | internal review |
| Tier 3 | low | low/normal | partner handoff allowed |
| Tier 3 | any core ambiguity | any | no partner handoff |

---

## 9. Rejection Paths

Reject or no-route when:
- the evidence bundle is too incomplete to reconstruct the request reliably
- ambiguity is core and not answerable with targeted clarification
- risk is unacceptable for paid alpha
- the request is outside scope, unsafe, or structurally unserious

No-route is the right outcome when routing confidence would be fabricated rather than earned.

---

## 10. Recommended Evidence Payload

```ts
interface RoutingEvidenceRecord {
  requesterEmail?: string;
  taskIntent?: string;
  requestedOutcome?: string;
  extractionConfidence?: 'high' | 'medium' | 'low';
  ambiguityFlags: string[];
  constraints?: string[];
  dependencies?: string[];
  deadline?: string;
  urgency?: 'low' | 'normal' | 'high' | 'unknown';
  fitRationale?: string;
  riskLevel?: 'low' | 'normal' | 'high';
  riskNotes?: string[];
  evidenceTier: 0 | 1 | 2 | 3;
}
```

---

## 11. Example Outcomes

### Example A: Tier 1, clarification
```text
Need help with our AI email workflow and can pay.
```

Evidence state:
- requester email present
- intent partly present
- outcome weak
- ambiguity high

Result:
- evidence tier: 1
- action: clarification

### Example B: Tier 2, internal routing
```text
Need a paid comparison memo of inbound routing providers for agent email by Friday.
```

Evidence state:
- identity clear
- intent clear
- outcome clear
- ambiguity low
- risk normal

Result:
- evidence tier: 2
- action: internal routing or quote path

### Example C: Tier 3, partner-ready
```text
Need an external specialist to produce a benchmark memo comparing inbound routing providers for AI agent email. Deliverable, deadline, and constraints are specified.
```

Evidence state:
- complete minimum bundle
- partner-fit explicit
- scope preserved
- risk normal

Result:
- evidence tier: 3
- action: partner handoff allowed

### Example D: Tier 0, no-route
```text
Can you just figure out what we need and do something useful?
```

Evidence state:
- outcome missing
- ambiguity core
- fit indeterminate

Result:
- evidence tier: 0
- action: do not route

---

## 12. Acceptance Criteria

- [ ] Minimum evidence bundle is explicit
- [ ] Evidence tiers are explicit
- [ ] Missing-field rules are explicit
- [ ] Ambiguity handling rules are explicit
- [ ] Evidence-to-routing matrix is operational
- [ ] Rejection paths are explicit
- [ ] Example outcomes show tier-based routing clearly

---

## 13. Bottom Line

Confident routing should require an evidence threshold, not just a confidence score.

If the team cannot point to the exact evidence that justifies the routing destination, the task is not ready for confident routing.