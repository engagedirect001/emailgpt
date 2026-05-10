# Confidence-to-Routing Thresholds for First Live Partner Handoffs

**Issue:** EMA-428  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-415-confidence-scored-routing-policy-paid-alpha-task-matching.md`, `agents/cpo/EMA-423-intake-to-routing-acceptance-gates-ambiguous-or-risky-requests.md`

---

## 1. Purpose

This document defines the confidence thresholds and evidence requirements for routing first-live tasks to:
- internal automation
- human internal review
- external partner handoff

The key policy principle is simple:

> Partner handoffs require a stricter confidence threshold than internal routing, because misrouting externally creates higher trust, reputation, and coordination cost.

---

## 2. Routing Destinations

For first-live handling, there are three routing destinations:

1. `route_to_internal_automation`
2. `route_to_internal_human_review`
3. `route_to_partner_handoff`

A fourth outcome, `do_not_route`, remains available when no threshold is met.

---

## 3. Core Threshold Rule

### Internal automation threshold
Internal automation may proceed when:
- confidence band is **A**
- or confidence band is **B** with low risk and a clarification-first workflow already defined

### Internal human review threshold
Internal human review is required when:
- confidence band is **B** with elevated risk
- confidence band is **C**
- multiple plausible routing destinations exist
- ambiguity remains material but the request appears commercially important

### Partner handoff threshold
Partner handoff should proceed only when:
- confidence band is **A**
- no hard stop exists
- ambiguity is minor, not core
- partner-fit evidence is explicit
- trust and reputation risk are not elevated
- minimum partner metadata is complete

In first live, partner handoff should almost never occur from Band B and should never occur from Band C or D.

---

## 4. Confidence-to-Destination Matrix

| Confidence band | Risk level | Evidence quality | Allowed destination |
|---|---|---|---|
| A | low/normal | complete | internal automation or partner handoff |
| A | high | complete | internal human review |
| B | low/normal | mostly complete | clarification or internal human review |
| B | high | mostly complete | internal human review |
| C | any | partial | internal human review only |
| D | any | insufficient/unreliable | do not route |

### Additional first-live partner constraint
Even if a case is Band A, partner handoff is blocked unless partner-specific metadata is complete.

---

## 5. Minimum Evidence for Internal Automation

Require:
- requester email
- task intent
- requested outcome
- extraction confidence
- ambiguity flags
- enough scope clarity to execute the next automated step safely

Internal automation can tolerate limited uncertainty if the next step is reversible or clarification-first.

---

## 6. Minimum Evidence for Internal Human Review

Require:
- requester email
- task intent or best available interpretation
- requested outcome or clearly stated missing outcome
- explicit ambiguity summary
- explicit risk summary
- rationale for why human review is justified

Human review is the correct routing destination when confidence is not high enough for autonomous execution but the request is too important to drop.

---

## 7. Minimum Evidence for Partner Handoff

Partner handoff requires all standard minimum evidence plus partner-specific metadata:
- requester email
- one-sentence task intent
- identifiable requested outcome
- extraction confidence = `high`
- explicit ambiguity flags, with no core ambiguity
- task category / fit for partner path
- scope summary suitable for third-party interpretation
- constraints and dependencies preserved
- risk summary showing no elevated trust/reputation concern
- explicit rationale for why partner routing is appropriate

If any of these are missing, do not hand off externally in first live.

---

## 8. Partner-Handoff Stop Conditions

Do not route to a partner when any of these are true:
- confidence is below **Band A**
- task category is not confidently known
- outcome is still open to interpretation
- partner-fit is assumed rather than evidenced
- requester trust signal is weak
- risk is elevated around compliance, safety, or reputation
- important constraints may be lost in external translation
- clarification is still needed on the core ask

These stop conditions redirect the task to internal review, clarification, or no-route.

---

## 9. First-Live Bias Rules

For first live, bias routing decisions as follows:
- bias toward internal handling over external handoff
- bias toward human review over partner routing when uncertainty remains
- bias toward clarification before external routing if any core scope ambiguity exists
- bias toward no-route if the only reason to hand off is workload relief rather than fit confidence

This is intentional.
First-live partner routing should optimize for trust and correctness, not throughput.

---

## 10. Recommended Threshold Logic

```ts
interface FirstLiveRoutingThresholdDecision {
  confidenceBand: 'A' | 'B' | 'C' | 'D';
  riskLevel: 'low' | 'normal' | 'high';
  minimumEvidenceSatisfied: boolean;
  partnerMetadataSatisfied: boolean;
  hardStops: string[];
  recommendedDestination:
    | 'route_to_internal_automation'
    | 'route_to_internal_human_review'
    | 'route_to_partner_handoff'
    | 'do_not_route';
  rationale: string;
}
```

### Default decision rule
- If `confidenceBand !== 'A'`, do not route to partner.
- If `partnerMetadataSatisfied !== true`, do not route to partner.
- If `riskLevel === 'high'`, do not route to partner.
- If `hardStops.length > 0`, do not route to partner.

---

## 11. Example Outcomes

### Example A: Partner handoff allowed
```text
Need a paid benchmark of inbound routing providers for agent email, with a 2-page memo by Friday.
```

Outcome:
- confidence band: A
- risk: normal
- partner metadata: complete
- destination: `route_to_partner_handoff`

### Example B: Internal review, not partner
```text
Need inbound triage automation for a regulated healthcare workflow and want outside help if needed.
```

Outcome:
- confidence band: B or C
- risk: high
- destination: `route_to_internal_human_review`

### Example C: Clarify before any external handoff
```text
We need help with our AI email workflow and can pay, but we are not sure what exactly we need.
```

Outcome:
- confidence band: B
- partner metadata: incomplete
- destination: `route_to_internal_human_review` or clarification, not partner

### Example D: No-route
```text
Can you pass this to someone who can just figure it out for us?
```

Outcome:
- confidence band: D
- destination: `do_not_route`

---

## 12. Acceptance Criteria

- [ ] Thresholds are explicit for internal automation, internal review, and partner handoff
- [ ] Partner handoff requires stricter confidence than internal routing
- [ ] Minimum partner-handoff metadata is explicit
- [ ] Stop conditions for partner routing are explicit
- [ ] First-live bias rules are explicit
- [ ] Example outcomes show allowed and disallowed partner handoffs clearly

---

## 13. Bottom Line

For first live, confidence should not only decide whether a task routes.
It should decide how far it is allowed to route.

Internal paths can tolerate more uncertainty than external partner handoffs.
External routing should require high confidence, complete partner-ready metadata, low trust/reputation risk, and no unresolved hard stops.