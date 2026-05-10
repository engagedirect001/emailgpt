# Launch-Critical Founder Unblock Questionnaire

**Issue:** EMA-294  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-288-founder-decision-packet-for-inbound-cutover-and-launch.md`, `agents/cpo/EMA-282-quote-readiness-alpha-decision-tree.md`

---

## 1. Purpose

This document distills the broader founder decision queue into the minimum questionnaire the founder must answer to unblock launch-critical dependencies.

It is optimized for one clean response that unlocks multiple stuck paths.

The questionnaire should only ask for answers that directly unblock:
- inbound cutover
- quote-readiness handling
- escalation ownership
- launch go / no-go readiness

---

## 2. How To Use This Questionnaire

Send this as a single founder-facing questionnaire.
Each question is mapped to:
- the dependency it unblocks
- the expected answer format
- the exact downstream decision or system behavior it unlocks

If the founder answers these questions cleanly, the team should be able to stop looping and move into launch execution.

---

## 3. Minimum Questionnaire

## Q1. What request types are in scope for alpha inbound?
**Dependency unblocked:** inbound scope gate  
**Expected answer format:** short list

**Answer fields:**
- `inScopeRequestTypes: string[]`
- `outOfScopeRequestTypes: string[]`

**Unlocks downstream:**
- inbound allow / decline logic
- launch messaging boundaries
- operator handling expectations

---

## Q2. Should broad or bundled requests be narrowed to a first slice by default?
**Dependency unblocked:** over-broad request handling  
**Expected answer format:** yes/no plus optional note

**Answer fields:**
- `allowDefaultNarrowing: boolean`
- `narrowingPolicyNotes?: string`

**Unlocks downstream:**
- safe quoting of broad bundled asks
- reduced blocking on imperfect inbound requests
- more deterministic quote behavior

---

## Q3. When a request is not quote-ready, what should the default path be?
**Dependency unblocked:** ambiguity fallback path  
**Expected answer format:** choose one default + optional exceptions

**Answer fields:**
- `defaultNonQuoteReadyPath: 'clarify' | 'operator_review' | 'decline'`
- `exceptions?: string[]`

**Unlocks downstream:**
- default branch in intake handling
- clarification vs escalation behavior
- safer non-quote-ready automation boundaries

---

## Q4. What request classes must always go to operator review before quote?
**Dependency unblocked:** risky inbound gating  
**Expected answer format:** short list

**Answer fields:**
- `mandatoryOperatorReviewClasses: string[]`

**Unlocks downstream:**
- operator review gate
- manual routing rules
- risk containment at launch

---

## Q5. Confirm clarification policy for alpha.
**Dependency unblocked:** clarification loop behavior  
**Expected answer format:** numeric + short text

**Answer fields:**
- `maxClarificationRounds: number`
- `preferredQuestionsPerRound: number`
- `clarificationTimeoutPolicy?: string`

**Recommended defaults:**
- `maxClarificationRounds = 2`
- `preferredQuestionsPerRound = 1-3`

**Unlocks downstream:**
- clarification state machine
- timeout handling
- operator playbooks for underspecified requests

---

## Q6. Can the team quote with bounded assumptions, and what confidence floor is acceptable?
**Dependency unblocked:** quote-now threshold  
**Expected answer format:** yes/no + choose confidence floor

**Answer fields:**
- `allowQuotesWithBoundedAssumptions: boolean`
- `requiredConfidenceFloor: 'low' | 'medium' | 'high'`

**Unlocks downstream:**
- quote-readiness threshold
- pricing caveat usage
- confidence-based quoting behavior

---

## Q7. Who owns escalated inbound decisions at launch?
**Dependency unblocked:** escalation accountability  
**Expected answer format:** role or named owner

**Answer fields:**
- `launchFallbackOwnerRole: string`
- `launchFallbackOwnerName?: string`

**Unlocks downstream:**
- escalation routing
- operator review ownership
- launch-day accountability for ambiguous cases

---

## Q8. What response time should operator review target?
**Dependency unblocked:** launch review SLA  
**Expected answer format:** short text or SLA window

**Answer fields:**
- `operatorReviewTargetResponseTime: string`

**Unlocks downstream:**
- operator staffing expectations
- customer expectation setting
- launch-day review queue planning

---

## Q9. What blockers must be cleared before inbound cutover can go live?
**Dependency unblocked:** launch gate clarity  
**Expected answer format:** checklist

**Answer fields:**
- `launchBlockers: string[]`
- `nonBlockingKnownGaps?: string[]`

**Unlocks downstream:**
- launch readiness checklist
- blocker tracking
- real go / no-go clarity

---

## Q10. Who has final go / no-go authority, and what minimum conditions must be true?
**Dependency unblocked:** cutover authority and launch decision rule  
**Expected answer format:** owner + checklist

**Answer fields:**
- `cutoverDecisionOwner: string`
- `cutoverMinimumConditions: string[]`

**Unlocks downstream:**
- cutover decision ownership
- final readiness meeting structure
- launch-day decision discipline

---

## 4. Recommended Founder Response Format

Use this one-shot response template:

```ts
interface LaunchCriticalFounderQuestionnaireResponse {
  inScopeRequestTypes: string[];
  outOfScopeRequestTypes: string[];

  allowDefaultNarrowing: boolean;
  narrowingPolicyNotes?: string;

  defaultNonQuoteReadyPath: 'clarify' | 'operator_review' | 'decline';
  exceptions?: string[];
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

## 5. Short Founder-Facing Version

If the founder should receive only the plain-language version, send this:

```text
1. What request types are in scope for alpha inbound, and what is out of scope?
2. Should broad bundled requests be narrowed to a first slice by default?
3. If a request is not quote-ready, should the default be clarify, operator review, or decline?
4. What request classes must always go to operator review first?
5. Confirm max clarification rounds, question burden, and timeout policy.
6. Can the team quote with bounded assumptions, and what confidence floor is acceptable?
7. Who owns escalated inbound decisions at launch?
8. What response time should operator review target?
9. What blockers must be cleared before inbound cutover goes live?
10. Who has final go / no-go authority, and what minimum conditions must be true?
```

---

## 6. Why This Is the Minimum Set

These ten questions are the minimum because together they determine:
- what enters the system
- how ambiguity is handled
- when humans intervene
- what must be true before launch
- who owns the final launch call

Anything beyond this is useful later, but not required to unblock launch-critical dependencies.

---

## 7. Acceptance Criteria for This Deliverable

- [ ] Questionnaire is organized by dependency
- [ ] Each question has an expected answer format
- [ ] Each question states the exact downstream unblock
- [ ] It is concise enough for one clean founder response
- [ ] It only includes launch-critical items

---

## 8. Bottom Line

The team does not need a broad founder memo.
It needs a short launch-critical questionnaire that unlocks intake scope, ambiguity handling, escalation ownership, blocker clarity, and cutover authority in one pass.
