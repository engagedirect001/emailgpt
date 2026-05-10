# Partner-Routing Readiness Evidence Pack

**Issue:** EMA-450  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-448-routing-readiness-checklist-first-partner-handoffs.md`, `agents/cpo/EMA-440-routing-evidence-checklist-partner-handoff-readiness.md`, `agents/cpo/EMA-436-evidence-requirements-for-confident-task-routing.md`

---

## 1. Purpose

This document defines the evidence pack required before first-live tasks can route to partner or human execution.

The intent is to replace implicit operator judgment with an explicit handoff bundle:

> If the routing decision cannot be defended from a compact evidence pack, the task is not ready for partner routing.

---

## 2. Core Rule

A partner-routing readiness evidence pack must contain the minimum fields needed to prove:
- who the requester is
- what the task is
- what outcome is needed
- why the routing destination is appropriate
- why the risk is acceptable
- why the task can survive third-party execution without hidden context

If the pack is incomplete, partner routing is not ready.

---

## 3. Required Evidence Pack Sections

Every partner-routing evidence pack must include these sections:

1. requester identity
2. task summary
3. requested outcome
4. scope and constraints
5. ambiguity and confidence
6. fit rationale
7. risk summary
8. execution readiness summary
9. routing recommendation

---

## 4. Section 1: Requester Identity

Required fields:
- requester email
- requester name if available
- identity reliability note

Pass standard:
- the source is reliable enough to reply to and hand off without trust confusion

Fail result:
- no-route or internal review only

---

## 5. Section 2: Task Summary

Required fields:
- one-sentence task intent
- primary ask
- task decomposition note if multiple asks existed

Pass standard:
- a third party can understand the main request without re-parsing the raw intake

Fail result:
- clarification or no-route

---

## 6. Section 3: Requested Outcome

Required fields:
- requested outcome or deliverable
- success condition if known
- deliverable format if known

Pass standard:
- the end state is explicit enough that the receiver would know what they are being asked to produce

Fail result:
- clarification or internal review

---

## 7. Section 4: Scope and Constraints

Required fields when present:
- constraints
- dependencies
- deadline
- urgency
- exclusions or boundaries

Pass standard:
- material execution context is preserved well enough that partner routing will not silently drop critical qualifiers

Fail result:
- downgrade to internal review if recoverable
- no partner routing if omission materially changes execution confidence

---

## 8. Section 5: Ambiguity and Confidence

Required fields:
- extraction confidence
- ambiguity flags
- explicit note on whether any core ambiguity remains

Pass standard for partner routing:
- extraction confidence is `high`
- ambiguity flags are explicit
- no core ambiguity remains

Fail result:
- clarification, internal review, or no-route depending on severity

---

## 9. Section 6: Fit Rationale

Required fields:
- task category
- why partner routing is appropriate
- why internal automation or internal review is not the better immediate destination

Pass standard:
- partner-fit is evidenced, not assumed

Fail result:
- no partner routing
- internal review if the request is still valuable

---

## 10. Section 7: Risk Summary

Required fields:
- risk level (`low`, `normal`, `high`)
- trust/reputation notes
- compliance/safety/policy notes
- hard-stop check

Pass standard for partner routing:
- risk level is not blocking
- no unresolved hard stop exists
- no elevated concern would make external routing unsafe

Fail result:
- internal review or no-route

---

## 11. Section 8: Execution Readiness Summary

Required fields:
- externally legible scope summary
- note that constraints and dependencies survive translation
- note that no hidden internal context is required
- readiness statement on whether the task is safe to operationalize now

Pass standard:
- the pack can stand alone as a usable execution handoff

Fail result:
- internal review or clarification

---

## 12. Section 9: Routing Recommendation

Required fields:
- recommended route
- rationale
- downgrade reason if not partner-ready

Allowed recommendations:
- `route_to_partner_handoff`
- `route_to_internal_human_review`
- `route_to_clarification`
- `do_not_route`

---

## 13. Minimum Partner-Routing Evidence Pack Schema

```ts
interface PartnerRoutingReadinessPack {
  requester: {
    email?: string;
    name?: string;
    identityReliable: boolean;
    identityNote?: string;
  };
  task: {
    intent?: string;
    primaryAsk?: string;
    decompositionNote?: string;
  };
  outcome: {
    requestedOutcome?: string;
    successCondition?: string;
    deliverableFormat?: string;
  };
  scope: {
    constraints?: string[];
    dependencies?: string[];
    deadline?: string;
    urgency?: 'low' | 'normal' | 'high' | 'unknown';
    boundaries?: string[];
  };
  ambiguity: {
    extractionConfidence?: 'high' | 'medium' | 'low';
    ambiguityFlags: string[];
    noCoreAmbiguity: boolean;
  };
  fit: {
    taskCategory?: string;
    partnerFitRationale?: string;
    internalAlternativeNote?: string;
  };
  risk: {
    riskLevel?: 'low' | 'normal' | 'high';
    trustNotes?: string[];
    complianceNotes?: string[];
    noHardStop: boolean;
  };
  readiness: {
    externallyLegible: boolean;
    translationSafe: boolean;
    hiddenContextRequired: boolean;
    safeToOperationalizeNow: boolean;
  };
  recommendation: {
    route:
      | 'route_to_partner_handoff'
      | 'route_to_internal_human_review'
      | 'route_to_clarification'
      | 'do_not_route';
    rationale: string;
  };
}
```

---

## 14. Rejection and Downgrade Rules

### Immediate partner-routing rejection
Reject partner routing if any are true:
- requester email missing
- task intent unclear
- outcome unclear
- extraction confidence below `high`
- core ambiguity remains
- partner-fit rationale missing
- unresolved hard stop exists
- hidden internal context is required

### Downgrade to internal human review
Downgrade when:
- the request is real and valuable
- evidence is substantial but not partner-clean
- clarification or judgment is still needed before external handoff

### Clarification
Use when:
- targeted missing fields could materially improve readiness quickly

### No-route
Use when:
- the request is too incomplete, unsafe, incoherent, or out of scope to justify further routing

---

## 15. Example Outcomes

### Example A: Partner-ready pack
- identity: reliable
- task: clear
- outcome: clear memo deliverable
- scope: preserved
- confidence: high
- fit: explicit partner rationale
- risk: normal
- readiness: externally legible
- route: `route_to_partner_handoff`

### Example B: Downgrade to internal review
- identity: reliable
- task: mostly clear
- outcome: partly clear
- fit: plausible but not explicit
- risk: normal
- readiness: not yet partner-clean
- route: `route_to_internal_human_review`

### Example C: Clarification
- identity: reliable
- task: real
- outcome: unclear
- confidence: medium
- route: `route_to_clarification`

### Example D: No-route
- identity: weak
- task: ambiguous
- outcome: missing
- risk: uncertain
- route: `do_not_route`

---

## 16. Acceptance Criteria

- [ ] Evidence pack sections are explicit
- [ ] Required fields per section are explicit
- [ ] Partner-routing pass standards are explicit
- [ ] Rejection and downgrade rules are explicit
- [ ] Schema is implementation-ready
- [ ] Example outcomes show partner-ready, downgrade, clarification, and no-route states clearly

---

## 17. Bottom Line

For first-live partner routing, the team should not rely on scattered notes or confidence vibes.

They should assemble a compact evidence pack that proves identity, task, outcome, fit, risk, and execution readiness before handing work outside the internal routing boundary.