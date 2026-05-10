# First-Live Inbound Task-Spec QA Rubric and Validation Set

**Issue:** EMA-404  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready

---

## 1. Purpose

This document defines the first-live QA workflow for inbound task-spec extraction in paid alpha.

It gives the team a concrete way to judge whether an inbound email has been parsed well enough to move into:
- clarification
- quoting
- routing

The goal is not perfect automation.
It is safe, fast, repeatable judgment for the first live inbound tasks.

---

## 2. Minimum Fields That Must Be Extracted

These are the minimum fields required from a first-live inbound email:

```ts
interface InboundTaskSpecMinimum {
  requesterIdentity: {
    email: string;
    name?: string;
  };

  taskIntent: string;
  requestedOutcome: string;

  scopeSignals: {
    deliverableType?: string;
    constraints?: string[];
    dependencies?: string[];
  };

  timing: {
    deadline?: string;
    urgency?: 'low' | 'normal' | 'high' | 'unknown';
  };

  commercialReadiness: {
    budgetSignal?: string;
    paidIntent?: 'clear' | 'unclear' | 'absent';
  };

  confidence: {
    extractionConfidence: 'high' | 'medium' | 'low';
    ambiguityFlags?: string[];
  };
}
```

### Hard minimum for quote or routing consideration
The parser must at least recover:
- requester email
- task intent
- requested outcome
- extraction confidence
- any ambiguity flags

Without those, the task-spec is not usable.

---

## 3. Pass / Fail QA Rubric

Score each inbound task-spec across five dimensions.

| Dimension | Pass standard | Fail condition |
|---|---|---|
| Intent clarity | core ask is captured in one plain sentence | parser cannot say what the user wants |
| Outcome clarity | desired end state or deliverable is identifiable | no clear success target or deliverable |
| Constraint capture | major timing, format, or scope constraints are captured when present | obvious constraints in the email are missing |
| Commercial readiness | enough signal exists to know whether to clarify, quote, or reject | parser cannot tell whether this is actionable paid-alpha work |
| Ambiguity detection | meaningful unknowns are flagged explicitly | parser acts confident while missing major gaps |

### Overall result rule
- **Pass**: 4 of 5 dimensions pass, and both intent clarity and ambiguity detection must pass
- **Conditional pass**: 3 of 5 pass, with clear ambiguity flags, route to clarification not quote
- **Fail**: fewer than 3 pass, or intent clarity fails, or ambiguity detection fails

---

## 4. Operational Decision Rules

### Route to quote
Route to quote only if:
- overall result is **Pass**
- requested outcome is clear enough to estimate work
- no critical missing dependency blocks scoping

### Route to clarification
Route to clarification if:
- overall result is **Conditional pass**
- the task appears real and potentially paid
- the gaps are answerable by short follow-up questions

### Route to rejection
Reject or do not progress if:
- overall result is **Fail**
- request is too vague to clarify efficiently
- request is outside the paid-alpha scope
- request appears unsafe, unserious, or non-actionable

### Route to manual override
Trigger manual override if:
- parser confidence is low but the opportunity looks commercially important
- the user is high-value or strategically important
- the email is complex, multi-part, or contradictory
- safety, trust, or pricing risk is unusually high

---

## 5. Clarification Triggers

Clarification should trigger when any of these are true:
- requested outcome is not specific enough to judge success
- scope is missing but clearly matters to price or routing
- timing matters but no deadline or urgency signal is captured
- dependencies are implied but not explicit
- commercial intent seems real, but budget or paid intent is unclear
- multiple tasks are mixed together and cannot be routed as one unit cleanly

### Example clarification questions
- What exact deliverable do you want back?
- What deadline matters for this request?
- Is there a budget range or paid approval for this task?
- Which of these tasks is the priority if we treat them separately?

---

## 6. Rejection Triggers

Reject or park the inbound request if:
- no clear task intent can be extracted
- no identifiable outcome exists after a reasonable parse
- the request is spam, test noise, or obviously unserious
- the request falls outside current alpha service boundaries
- the task would require unsafe behavior or disallowed handling

---

## 7. Manual Override Triggers

Manual override is appropriate when:
- the email is ambiguous, but commercially high-value
- the parser missed nuance in a strategically important request
- the user message mixes product, support, and tasking in one thread
- the model extracted a plausible task, but the confidence should not be trusted yet
- the request has reputation risk if mishandled

---

## 8. Validation Set

### Example 1: Clean pass
**Inbound email:**
```text
Need a one-page pricing comparison between Mailgun and Postmark for an AI agent email product by Friday. Budget approved for a short paid research task.
```

**Expected result:**
- intent: create pricing comparison
- outcome: one-page comparison
- timing: by Friday
- paid intent: clear
- result: **Pass**, quote eligible

### Example 2: Clarification needed
**Inbound email:**
```text
Can you help set up our email workflow for agents? We need this soon.
```

**Expected result:**
- intent: email workflow setup help
- outcome: unclear
- urgency: present but vague
- ambiguity flags: missing deliverable, missing scope
- result: **Conditional pass**, clarification required

### Example 3: Multi-part ambiguity
**Inbound email:**
```text
We need domain setup, routing logic, and maybe a UI later. Can you tell us cost and what you need from us?
```

**Expected result:**
- intent: mixed setup + scoping request
- outcome: partially clear
- ambiguity flags: multiple tasks, scope split needed
- result: **Conditional pass**, manual review or clarification

### Example 4: Reject
**Inbound email:**
```text
Hey, can your bot just handle everything for my company inbox somehow lol
```

**Expected result:**
- intent: too vague
- outcome: not concrete
- ambiguity flags: severe
- result: **Fail**, reject or request structured resubmission only if strategically justified

### Example 5: Manual override
**Inbound email:**
```text
We want a proposal for inbound email triage for a regulated healthcare workflow. This is urgent and budget is available, but we need confidence on compliance boundaries.
```

**Expected result:**
- intent: proposal for inbound triage workflow
- outcome: proposal
- paid intent: clear
- risk: high
- result: **Manual override**, because commercial value is high and risk is non-trivial

---

## 9. Lightweight QA Workflow

1. Parse the inbound email into the minimum field set.
2. Score the task-spec against the five rubric dimensions.
3. Assign one outcome:
   - quote
   - clarification
   - rejection
   - manual override
4. Preserve ambiguity flags in every non-pass case.
5. Do not quote from a failed task-spec.

---

## 10. Acceptance Criteria for the QA System

The first-live inbound task-spec QA is good enough if:
- the team can consistently tell quote-ready from clarification-needed requests
- vague requests are not silently routed into quoting
- ambiguous but valuable requests are escalated instead of discarded
- parser failures are visible through ambiguity flags and confidence
- a small representative validation set exists for regression checks

---

## 11. Bottom Line

For first live inbound tasks, the QA bar should be simple and strict:
- extract the minimum usable task-spec
- score it against a short rubric
- quote only when the task is clearly understood
- clarify when the task is real but underspecified
- reject or manually override when risk, vagueness, or value demands it