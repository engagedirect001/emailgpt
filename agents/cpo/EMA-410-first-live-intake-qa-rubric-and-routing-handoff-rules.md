# First-Live Intake QA Rubric and Routing Handoff Rules

**Issue:** EMA-410  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-404-first-live-inbound-task-spec-qa-rubric-and-validation-set.md`

---

## 1. Purpose

This document defines the first-live intake QA rubric and the exact handoff rules from intake into routing for paid alpha.

It answers two questions:
1. is the intake parse good enough to use?
2. if yes, what exactly gets handed to routing, and under what conditions?

---

## 2. Minimum Intake Fields Before Routing Consideration

These fields must exist before routing is even considered:

```ts
interface FirstLiveIntakeMinimum {
  requesterEmail: string;
  requesterName?: string;

  taskIntent: string;
  requestedOutcome: string;

  scopeConstraints?: string[];
  dependencies?: string[];

  deadline?: string;
  urgency?: 'low' | 'normal' | 'high' | 'unknown';

  paidIntent?: 'clear' | 'unclear' | 'absent';

  extractionConfidence: 'high' | 'medium' | 'low';
  ambiguityFlags: string[];
}
```

### Hard routing minimum
Do not hand off to routing unless these are present:
- `requesterEmail`
- `taskIntent`
- `requestedOutcome`
- `extractionConfidence`
- `ambiguityFlags`

---

## 3. Intake QA Rubric

Score the intake across these five checks.

| Check | Pass standard | Fail condition |
|---|---|---|
| Request identity | requester is identifiable enough to reply to | no reliable requester email |
| Intent capture | the ask is summarized cleanly in one sentence | cannot state what the requester wants |
| Outcome capture | the deliverable or success state is identifiable | no clear end state |
| Scope and constraint capture | material constraints or dependencies are preserved when present | important qualifiers are dropped |
| Ambiguity honesty | the parser surfaces unknowns explicitly | parser hides uncertainty or overclaims confidence |

### QA result levels
- **Pass**: 4/5 or 5/5 pass, and intent capture plus ambiguity honesty both pass
- **Clarify-first**: 3/5 pass, with useful ambiguity flags and a plausible real request
- **Fail**: fewer than 3/5 pass, or requester identity missing, or intent capture fails, or ambiguity honesty fails

---

## 4. Routing Handoff States

Every intake should end in one of four handoff states:

### State 1: route_to_quote
Use when:
- QA result is **Pass**
- requested outcome is scoped enough to estimate
- no critical blocker prevents commercial evaluation

### State 2: route_to_clarification
Use when:
- QA result is **Clarify-first**
- request looks real and commercially plausible
- missing information can be resolved by short follow-up questions

### State 3: route_to_manual_review
Use when:
- request is commercially important or high-risk
- parser confidence is too weak for autonomous routing
- mixed intents, safety concerns, or reputation concerns exist

### State 4: do_not_route
Use when:
- QA result is **Fail**
- request is not actionable within paid alpha
- inbound is spam, unserious, unsafe, or structurally unusable

---

## 5. Exact Handoff Payload to Routing

If the intake is routed onward, hand off this shape:

```ts
interface IntakeRoutingHandoff {
  routingState:
    | 'route_to_quote'
    | 'route_to_clarification'
    | 'route_to_manual_review';

  requesterIdentity: {
    email: string;
    name?: string;
  };

  taskSpec: {
    taskIntent: string;
    requestedOutcome: string;
    deliverableType?: string;
    constraints?: string[];
    dependencies?: string[];
    deadline?: string;
    urgency?: 'low' | 'normal' | 'high' | 'unknown';
  };

  commercialContext: {
    paidIntent?: 'clear' | 'unclear' | 'absent';
    budgetSignal?: string;
  };

  qa: {
    result: 'pass' | 'clarify-first' | 'fail';
    extractionConfidence: 'high' | 'medium' | 'low';
    ambiguityFlags: string[];
  };

  nextAction: string;
}
```

---

## 6. Exact Handoff Rules

### Handoff to quote
Send to quote only if:
- `qa.result = pass`
- `extractionConfidence` is not low
- `requestedOutcome` is concrete enough to estimate effort
- ambiguity flags do not contain a critical blocker such as unknown deliverable or missing core scope

**Next action:**
```text
Prepare quote or scoped estimate using the extracted task intent, requested outcome, and constraints.
```

### Handoff to clarification
Send to clarification if:
- `qa.result = clarify-first`
- request is real enough to continue
- ambiguity flags identify specific missing fields

**Next action:**
```text
Ask targeted clarification questions to resolve the flagged gaps before quote or routing.
```

### Handoff to manual review
Send to manual review if:
- high-value or high-risk request
- extraction confidence is low but opportunity is meaningful
- request mixes multiple tracks or safety-sensitive implications

**Next action:**
```text
Escalate to human/operator review before automated quote or routing.
```

### Do not route
Do not generate a routing handoff if:
- requester identity is unreliable
- task intent is not recoverable
- outcome is too vague to progress
- the request is outside alpha scope or unsafe

---

## 7. Clarification Trigger Rules

Trigger clarification instead of quote when any of these are true:
- no concrete deliverable is stated
- task intent is real but too broad
- deadline affects feasibility but is underspecified
- dependencies are implied but unknown
- multiple requests need splitting
- budget or paid approval is unclear, but the request appears genuine

---

## 8. Manual Review Trigger Rules

Trigger manual review when:
- the request may be high-value but ambiguous
- parser confidence is low on a non-trivial request
- regulated, risky, or trust-sensitive context is involved
- the request has meaningful pricing or reputation downside if mishandled
- the intake spans product scoping, delivery scoping, and support in one message

---

## 9. Lightweight Validation Set for Routing Outcomes

### Example A: route_to_quote
```text
Please produce a paid benchmark of SendGrid, Mailgun, and Postmark for agent inbox routing by Thursday. We need a 2-page decision memo.
```

Expected:
- routingState: `route_to_quote`
- result: pass
- nextAction: quote/scoped estimate

### Example B: route_to_clarification
```text
Need help with inbound setup for our AI workflow. We can pay, but not sure what exactly we need.
```

Expected:
- routingState: `route_to_clarification`
- result: clarify-first
- ambiguity: missing deliverable, scope unclear

### Example C: route_to_manual_review
```text
We need a proposal for automated inbound handling in a financial compliance workflow. Budget exists, but we need confidence about controls.
```

Expected:
- routingState: `route_to_manual_review`
- result: pass or clarify-first, but high-risk context forces review

### Example D: do_not_route
```text
Can your thing just fix our whole communications mess somehow?
```

Expected:
- result: fail
- no routing handoff generated

---

## 10. Acceptance Criteria

- [ ] Minimum intake fields are explicit
- [ ] QA rubric is explicit
- [ ] Routing states are explicit
- [ ] Exact handoff payload is explicit
- [ ] Clarification and manual review triggers are explicit
- [ ] Validation examples cover quote, clarification, manual review, and no-route cases

---

## 11. Bottom Line

For first-live paid-alpha intake, the team should not just ask whether parsing succeeded.

They should score the intake, assign one routing state, and pass forward a structured handoff only when the intake is good enough for the next step.