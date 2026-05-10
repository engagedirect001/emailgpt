# Founder Decision Packet for Inbound Cutover and Launch Readiness

**Issue:** EMA-288  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-252-intake-task-spec-and-clarification-checklist.md`, `agents/cpo/EMA-282-quote-readiness-alpha-decision-tree.md`

---

## 1. Purpose

This document defines the minimum founder decision packet needed to unblock inbound cutover and launch readiness.

The packet should gather only the answers that unlock core alpha behavior, not every nice-to-have launch detail.

Its job is to reduce back-and-forth by making three things explicit:
1. what the founder must decide
2. who must answer or confirm each item
3. what downstream work each answer unlocks

---

## 2. What This Packet Is For

This packet is sufficient if it lets the team confidently answer:
- Can inbound requests be accepted now?
- What kinds of requests should be handled in alpha?
- When should the system quote, clarify, escalate, or decline?
- Who owns the risky or ambiguous edge cases?
- What launch blockers are still true after founder answers are given?

---

## 3. Minimum Packet Structure

Use one compact packet with the following sections:

1. **Alpha scope decisions**  
2. **Inbound request handling decisions**  
3. **Quote and clarification decisions**  
4. **Escalation and operator decisions**  
5. **Launch gate decisions**

---

## 4. Required Founder Decisions

## A. Alpha scope decisions

### Decision 1: What inbound request classes are in scope for cutover?
**Required answer:** list the request types allowed at launch

**Answer owner:** Founder  
**Support owners:** CPO, COO

**Unlocks:**
- inbound allowlist
- launch messaging
- decline / out-of-scope handling
- operator training boundaries

**Minimum fields:**
- `inScopeRequestTypes: string[]`
- `outOfScopeRequestTypes: string[]`

---

### Decision 2: What is the smallest acceptable first-deliverable policy?
**Required answer:** whether the team should narrow broad requests to a first slice by default

**Answer owner:** Founder  
**Support owners:** CPO

**Unlocks:**
- narrowing behavior in quote-readiness handling
- safer alpha quoting on over-broad asks

**Minimum fields:**
- `allowDefaultNarrowing: boolean`
- `narrowingPolicyNotes?: string`

---

## B. Inbound request handling decisions

### Decision 3: What should happen when a request is not quote-ready?
**Required answer:** whether the default path is clarification first, operator review first, or decline first for certain classes

**Answer owner:** Founder  
**Support owners:** CPO, COO

**Unlocks:**
- non-quote-ready handling path
- clarification vs operator escalation defaults
- fallback messaging

**Minimum fields:**
- `defaultNonQuoteReadyPath: 'clarify' | 'operator_review' | 'decline'`
- `exceptions?: string[]`

---

### Decision 4: What classes of inbound requests require human/operator review before quote?
**Required answer:** explicit categories that should never auto-quote in alpha

**Answer owner:** Founder  
**Support owners:** CPO, COO

**Unlocks:**
- operator review gate
- routing rules for risky inbound work
- safer cutover boundaries

**Minimum fields:**
- `mandatoryOperatorReviewClasses: string[]`

Examples:
- multi-part bundled asks
- unclear business-critical launches
- high-risk partner or integration work
- ambiguous custom strategy requests

---

## C. Quote and clarification decisions

### Decision 5: What clarification policy should alpha use?
**Required answer:** confirm max clarification rounds and acceptable question burden

**Answer owner:** Founder  
**Support owners:** CPO, COO

**Unlocks:**
- clarification loop behavior
- operator playbooks
- timeout / abandonment handling

**Minimum fields:**
- `maxClarificationRounds: number` (recommended: 2)
- `preferredQuestionsPerRound: number` (recommended: 1-3)
- `clarificationTimeoutPolicy?: string`

---

### Decision 6: What quote posture should alpha use when ambiguity remains bounded?
**Required answer:** whether the team may quote with explicit assumptions vs requiring full certainty

**Answer owner:** Founder  
**Support owners:** CPO

**Unlocks:**
- quote-now threshold
- confidence-based quoting behavior
- pricing caveat usage

**Minimum fields:**
- `allowQuotesWithBoundedAssumptions: boolean`
- `requiredConfidenceFloor: 'low' | 'medium' | 'high'`

---

## D. Escalation and operator decisions

### Decision 7: Who is the human/operator fallback owner at launch?
**Required answer:** name the role or person who owns escalated inbound decisions

**Answer owner:** Founder  
**Support owners:** COO

**Unlocks:**
- operator review routing
- escalation handling
- clear accountability when the system cannot decide safely

**Minimum fields:**
- `launchFallbackOwnerRole: string`
- `launchFallbackOwnerName?: string`

---

### Decision 8: What service standard should operator review follow?
**Required answer:** acceptable response window for escalated inbound requests

**Answer owner:** Founder  
**Support owners:** COO

**Unlocks:**
- escalation SLA
- launch readiness expectations
- user messaging for review delays

**Minimum fields:**
- `operatorReviewTargetResponseTime: string`

---

## E. Launch gate decisions

### Decision 9: What are the explicit launch blockers for inbound cutover?
**Required answer:** final checklist of conditions that must be true before inbound is turned on

**Answer owner:** Founder  
**Support owners:** CPO, CTO, COO

**Unlocks:**
- cutover go / no-go decision
- final readiness checklist
- blocker tracking

**Minimum fields:**
- `launchBlockers: string[]`
- `nonBlockingKnownGaps?: string[]`

---

### Decision 10: What is the go / no-go rule for cutover day?
**Required answer:** who decides go-live and what minimum threshold must be satisfied

**Answer owner:** Founder  
**Support owners:** CTO, COO, CPO

**Unlocks:**
- cutover authority
- final readiness meeting structure
- operational clarity on launch day

**Minimum fields:**
- `cutoverDecisionOwner: string`
- `cutoverMinimumConditions: string[]`

---

## 5. Recommended Packet Schema

```ts
interface FounderDecisionPacket {
  packetId: string;
  createdAt: string;
  updatedAt: string;

  inScopeRequestTypes: string[];
  outOfScopeRequestTypes: string[];

  allowDefaultNarrowing: boolean;
  narrowingPolicyNotes?: string;

  defaultNonQuoteReadyPath: 'clarify' | 'operator_review' | 'decline';
  mandatoryOperatorReviewClasses: string[];

  maxClarificationRounds: number;
  preferredQuestionsPerRound: number;
  clarificationTimeoutPolicy?: string;

  allowQuotesWithBoundedAssumptions: boolean;
  requiredConfidenceFloor: 'low' | 'medium' | 'high';

  launchFallbackOwnerRole: string;
  launchFallbackOwnerName?: string;
  operatorReviewTargetResponseTime: string;

  launchBlockers: string[];
  nonBlockingKnownGaps?: string[];

  cutoverDecisionOwner: string;
  cutoverMinimumConditions: string[];
}
```

---

## 6. What Each Answer Unlocks Downstream

| Decision area | Downstream unlocks |
|---|---|
| In-scope / out-of-scope request types | intake gating, launch messaging, decline logic |
| Narrowing policy | safe quoting of broad bundled asks |
| Non-quote-ready default path | clarification flow, operator routing, decline behavior |
| Mandatory operator review classes | risk handling and queue design |
| Clarification policy | question loops, timeout handling, operator playbooks |
| Quote-with-assumptions policy | confidence thresholds, caveat usage, pricing behavior |
| Fallback owner | escalation accountability |
| Operator response window | review SLA and customer expectations |
| Launch blockers | readiness tracking |
| Go / no-go owner and conditions | cutover execution clarity |

---

## 7. Smallest Possible Founder Form

If the founder will only answer one short form, use this:

```text
1. What request types are in scope for alpha inbound?
2. Should broad requests be narrowed to a first slice by default?
3. When a request is not quote-ready, should the default be clarify, operator review, or decline?
4. What request classes must always go to human/operator review first?
5. Confirm max clarification rounds and preferred question count.
6. Can the team quote with bounded assumptions, and what confidence floor is acceptable?
7. Who owns escalated inbound decisions at launch?
8. What response time should operator review target?
9. What blockers must be cleared before inbound cutover?
10. Who has final go / no-go authority for cutover day?
```

---

## 8. CTO / COO / CPO Use of the Packet

### CTO uses it for
- intake gating
- quote-readiness branching
- escalation routing
- launch gating conditions

### COO uses it for
- operator runbooks
- review queue ownership
- launch-day staffing expectations

### CPO uses it for
- scope discipline
- ambiguity handling defaults
- founder decision compression into implementation rules

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Packet includes only the minimum founder decisions needed to unblock cutover and launch readiness
- [ ] Each required answer has a clear owner
- [ ] Each answer explicitly states what it unlocks downstream
- [ ] Packet is concise enough to reduce back-and-forth
- [ ] CTO, COO, and CPO can use it immediately

---

## 10. Bottom Line

The founder should not need to answer dozens of launch questions.
They only need to answer the handful that define:
- what alpha will accept
- how ambiguity is handled
- who owns risky cases
- what must be true before cutover goes live

If those answers are packaged cleanly once, the team can stop looping and move to cutover readiness execution.
