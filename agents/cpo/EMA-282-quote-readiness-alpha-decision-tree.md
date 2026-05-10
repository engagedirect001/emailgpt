# Quote-Readiness and Ambiguity Minimum Alpha Decision Tree

**Issue:** EMA-282  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Source:** `agents/cpo/EMA-252-intake-task-spec-and-clarification-checklist.md`

---

## 1. Purpose

This document converts the alpha quote-readiness and ambiguity rules into a short decision tree for request handling.

It tells the team when to:
1. quote now
2. ask follow-up questions
3. escalate to operator review
4. decline

The goal is deterministic alpha handling, not a nuanced policy engine.

---

## 2. Decision Tree Overview

Every inbound request should end in one of four states:
- **Quote now**
- **Ask follow-up questions**
- **Escalate to operator review**
- **Decline**

---

## 3. Minimum Alpha Decision Tree

```text
START
  |
  |-- Q1: Is there a meaningful request with a recognizable objective?
  |      |-- No -> DECLINE
  |      |-- Yes -> continue
  |
  |-- Q2: Can we identify one concrete first deliverable to price?
  |      |-- No -> ASK FOLLOW-UP QUESTIONS
  |      |-- Yes -> continue
  |
  |-- Q3: Is the request fundamentally contradictory, impossible to interpret,
  |       or still too broad to operationalize even as a first slice?
  |      |-- Yes -> ESCALATE TO OPERATOR REVIEW or DECLINE
  |      |-- No -> continue
  |
  |-- Q4: Are any estimate-shaping unknowns still missing?
  |       (deadline, audience/volume, scope boundary, required asset,
  |        acceptance condition, key dependency)
  |      |-- Yes -> ASK FOLLOW-UP QUESTIONS
  |      |-- No -> continue
  |
  |-- Q5: Is remaining ambiguity small and bounded enough to quote with explicit assumptions?
  |      |-- No -> ASK FOLLOW-UP QUESTIONS or ESCALATE TO OPERATOR REVIEW
  |      |-- Yes -> continue
  |
  |-- Q6: Is this a normal alpha request, not a special-risk edge case?
  |      |-- No -> ESCALATE TO OPERATOR REVIEW
  |      |-- Yes -> QUOTE NOW
```

---

## 4. Decision Rules by Outcome

## Outcome A: Quote now
Choose **Quote now** only if all of the following are true:
- the objective is understandable
- one concrete first deliverable is identified
- scope is bounded enough to estimate
- acceptance is understandable enough to price against
- key deadline / budget / audience / dependency unknowns are either known or small enough to assume
- remaining ambiguity does not materially change the estimate shape

### Alpha interpretation
This maps to:
- `quoteReadiness = ready`
- confidence usually `medium` or `high`

---

## Outcome B: Ask follow-up questions
Choose **Ask follow-up questions** when the request is promising but not quote-ready.

### Trigger conditions
Use follow-up questions when any blocking unknown exists in:
- objective clarity
- first deliverable clarity
- scope boundary
- acceptance definition
- deadline or timing
- audience / volume
- required asset or source material
- material integration or dependency uncertainty

### Alpha rule
- ask the **smallest blocking set** of questions
- prefer **1 to 3 questions**
- maximum **2 rounds**

### After round 2
If still not quote-ready:
- narrow to smallest quoteable slice, or
- escalate, or
- decline

---

## Outcome C: Escalate to operator review
Choose **Escalate to operator review** when the request should not move through the default alpha path even if it is real.

### Escalation triggers
- request combines multiple plausible workstreams with no safe default slice
- ambiguity is not just missing information, but interpretation risk
- request may be quoteable only with human judgment on scope boundaries
- requester response after clarification is confusing, contradictory, or unstable
- risk of wrong quoting is high enough that a generic clarification loop is not safe

### Alpha interpretation
Escalation is for cases that are real but not safely automatable.
It is not the default replacement for asking clarifying questions.

---

## Outcome D: Decline
Choose **Decline** when the request is not operationally usable for alpha.

### Decline triggers
- no meaningful task is present
- no recognizable objective exists
- request remains impossible to interpret
- no concrete first deliverable can be established even after clarification
- request is too broad to quote and cannot be narrowed to a stable first slice
- requirements are contradictory in a way that blocks a usable quote path

### Alpha interpretation
This maps to:
- `quoteReadiness = rejected`

---

## 5. Special Rule for Narrowing Instead of Blocking

If the request is too broad as written, but one stable first slice is clear, do **not** automatically block the whole request.

Instead:
- isolate the smallest quoteable first deliverable
- quote that slice only
- explicitly defer the rest

### Example
Request: “Need help fixing our emails and funnel ASAP.”

Bad response:
- trying to quote the whole bundle

Good alpha response:
- quote only “first onboarding email rewrite” if that is the clearest stable slice

---

## 6. Max-Round Clarification Rule

### Default
- round 1: ask smallest blocking set
- round 2: ask narrower remaining blocking question
- after round 2: stop

### After max rounds
Route to one of:
- narrowed quote only
- operator review
- decline

Do **not** continue indefinite clarification loops in alpha.

---

## 7. Short Operator Version

Use this as the quick handling rule:

```text
1. Is there a real request with a clear goal?
   - If no, decline.

2. Is there one concrete first deliverable to price?
   - If no, ask follow-up questions.

3. Are key estimate-shaping unknowns still missing?
   - If yes, ask follow-up questions.

4. Is the remaining ambiguity small enough to quote with explicit assumptions?
   - If yes, quote now.
   - If no, escalate to operator review.

5. After 2 clarification rounds, stop.
   - Narrow, escalate, or decline.
```

---

## 8. CTO / COO Implementation Notes

### CTO should implement
- deterministic branch outputs: `quote_now`, `ask_followup`, `operator_review`, `decline`
- max 2 clarification rounds
- explicit `quoteReadiness` state mapping
- ability to record why a branch was chosen

### COO should define
- default follow-up question templates
- operator review queue rules
- decline wording for non-usable requests
- narrowing guidance for broad bundled asks

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Alpha decision tree is short and implementation-ready
- [ ] It clearly routes to quote now, ask follow-up, escalate, or decline
- [ ] Ambiguity and quote-readiness rules are translated into deterministic branches
- [ ] Max-round clarification behavior is explicit
- [ ] Narrowing behavior for over-broad requests is included

---

## 10. Bottom Line

For alpha, the right handling order is:
1. identify the first deliverable
2. remove only the blocking ambiguity
3. quote when uncertainty is bounded
4. escalate or decline when it is not

If the team follows that order consistently, request handling will stay fast without producing reckless quotes.
