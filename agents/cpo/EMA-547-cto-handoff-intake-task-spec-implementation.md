# CTO Handoff: Implement EMA-252 Intake Task Spec for Alpha

**Issue:** EMA-547  
**Author:** CPO  
**Date:** 2026-05-10  
**Status:** CTO-Ready  
**Primary Source:** `agents/cpo/EMA-252-intake-task-spec-and-clarification-checklist.md`

---

## 1. Goal

Convert EMA-252 into the exact implementation handoff engineering needs for alpha intake.

This handoff defines:
- the persisted intake object engineering must store
- the quote-readiness gate engineering must enforce
- the clarification state machine and stop rules
- explicit fallback behavior when requests stay underspecified
- product ambiguities that still need resolution before broader scale-up

This is intended to eliminate product drift during implementation.

---

## 2. Product Outcome to Preserve

For any inbound request, the system must deterministically place the request into one of these four alpha outcomes:
1. **ready for quote**
2. **needs clarification**
3. **narrowed quote only**
4. **rejected or timed out**

Everything in implementation should support that outcome model.

---

## 3. Required Persisted Object

Engineering should implement one canonical persisted intake object for alpha.

## 3.1 Canonical shape

```ts
interface AlphaTaskSpec {
  id: string;
  sourceEmailId: string;
  requesterEmail: string;
  createdAt: ISO8601;
  updatedAt: ISO8601;

  taskType: string;
  objective: string;
  firstDeliverable: {
    type: string;
    description: string;
    quantity?: number;
  };

  acceptanceCriteria: string[];

  constraints: {
    deadline?: string;
    budget?: {
      amount?: number;
      currency?: string;
    };
    audienceOrVolume?: string;
    toneOrBrand?: string;
    exclusions?: string[];
  };

  attachments: {
    attachmentIds: string[];
    hasRelevantAttachment: boolean;
  };

  clarification: {
    status: "not_needed" | "needed" | "awaiting_response" | "resolved" | "timeout" | "max_rounds_exceeded";
    round: 0 | 1 | 2;
    blockingQuestions: string[];
  };

  confidence: "low" | "medium" | "high";
  quoteReadiness: "not_ready" | "ready" | "rejected";

  openUnknowns: string[];
  parseNotes?: string;
}
```

## 3.2 Persist these fields at minimum

Required in storage for alpha:
- `id`
- `sourceEmailId`
- `requesterEmail`
- `createdAt`
- `updatedAt`
- `taskType`
- `objective`
- `firstDeliverable`
- `acceptanceCriteria`
- `constraints`
- `attachments.attachmentIds`
- `attachments.hasRelevantAttachment`
- `clarification.status`
- `clarification.round`
- `clarification.blockingQuestions`
- `confidence`
- `quoteReadiness`
- `openUnknowns`
- `parseNotes`

## 3.3 Implementation constraint

Do not expand alpha scope to include:
- nested multi-deliverable graphs
- advanced budget normalization
- automatic decomposition of broad multi-task requests
- complex audit/event models beyond timestamps plus current state

If needed later, extend after alpha. Do not block implementation now.

---

## 4. Derived Product States Engineering Must Support

The persisted schema above must drive these operational states:

| Product state | Required field pattern |
|---|---|
| Ready for quote | `quoteReadiness=ready`, `clarification.status=not_needed|resolved`, `clarification.round` in `0..2` |
| Needs clarification | `quoteReadiness=not_ready`, `clarification.status=needed|awaiting_response` |
| Narrowed quote only | `quoteReadiness=ready`, with `openUnknowns` or `parseNotes` explicitly showing deferred broader scope |
| Rejected | `quoteReadiness=rejected` |
| Timed out | `quoteReadiness=not_ready` or `rejected` depending on policy, with `clarification.status=timeout` |
| Max rounds exceeded | `quoteReadiness=not_ready` or `rejected`, with `clarification.status=max_rounds_exceeded` |

### Product requirement
Engineering must not infer a fifth outcome from convenience fields.
All routing and UI behavior should collapse into the four alpha outcomes above.

---

## 5. Quote-Readiness Gate

Quote readiness is not subjective in implementation.
It is a gate that passes only if every criterion below is satisfied.

## 5.1 Gate criteria

A request is `ready` only if all are true:

### Objective clarity
- the requester goal is understandable enough to quote
- the goal maps to a recognizable first deliverable

### First deliverable clarity
- one concrete first deliverable is identified
- the quote is not pricing an unbounded bundle

### Scope adequacy
- in-scope work is clear enough for an estimate
- any material out-of-scope assumption is explicit or minor

### Acceptance adequacy
- there is enough information to judge done-ness
- if success depends on audience, asset type, or output format, that input is known or explicitly assumed

### Constraint adequacy
- any real deadline, budget signal, or volume/audience constraint that materially affects pricing is known

### Risk adequacy
- no unresolved unknown remains that would materially reshape the estimate
- remaining uncertainty, if any, is small enough for a scoped quote

## 5.2 Engineering decision rule

If any one criterion fails, `quoteReadiness` must be `not_ready` unless the request is fundamentally non-operationalizable, in which case it becomes `rejected`.

### Important implementation note
Do not convert missing information into silent optimistic assumptions unless the product explicitly marks that assumption as bounded and safe.

---

## 6. Blocking Unknown Detection

Engineering should treat clarification as the consequence of blocking unknown detection.

A blocking unknown exists when a missing fact prevents safe pricing in any of these categories:
- objective ambiguity
- deliverable ambiguity
- scope ambiguity
- missing estimate-driving input
- timeline or constraint ambiguity
- acceptance ambiguity

## 6.1 Minimum derived helper

Engineering should implement a derived evaluation similar to:

```ts
interface BlockingAssessment {
  hasBlockingUnknown: boolean;
  categories: Array<
    | "objective_ambiguity"
    | "deliverable_ambiguity"
    | "scope_ambiguity"
    | "missing_estimate_driver"
    | "timeline_constraint_ambiguity"
    | "acceptance_ambiguity"
  >;
}
```

This helper does not need to be persisted if engineering prefers deriving it on read, but the resulting `blockingQuestions` and `openUnknowns` must be persisted.

---

## 7. Clarification State Machine

Engineering must implement a strict max-2-round clarification loop.

## 7.1 Allowed statuses

- `not_needed`
- `needed`
- `awaiting_response`
- `resolved`
- `timeout`
- `max_rounds_exceeded`

## 7.2 Allowed rounds

- `0`
- `1`
- `2`

No round 3.

## 7.3 State behavior

### Initial parse
- if quote-ready immediately: `clarification.status=not_needed`, `round=0`
- if blocking unknown exists: `clarification.status=needed`, `round=0`

### Clarification round 1 sent
- set `clarification.status=awaiting_response`
- set `clarification.round=1`
- persist only the smallest blocking set of questions
- target 1 to 3 questions

### Reply received and resolved
- set `clarification.status=resolved`
- keep `round=1` or `round=2` depending on latest round used
- recompute quote readiness

### Reply received but still blocking
- if current round was 1 and remaining unknown is still estimate-material:
  - send narrower round 2
  - set `clarification.status=awaiting_response`
  - set `clarification.round=2`
- if current round was 2:
  - stop loop
  - set `clarification.status=max_rounds_exceeded`

### No reply within timeout window
- set `clarification.status=timeout`
- do not auto-quote

## 7.4 Stop rule

After round 2, system must not continue clarification automatically.
It must move into fallback behavior.

---

## 8. Fallback Behavior

Fallback behavior must be explicit, not operator folklore.

## 8.1 Case mapping

### Case A: Too vague but plausibly clarifiable
- send clarification round 1
- set `quoteReadiness=not_ready`
- set `clarification.status=awaiting_response`

### Case B: Clarification unanswered
- set `clarification.status=timeout`
- do not auto-quote
- product/ops may send reopen note, but quote state stays non-ready

### Case C: Still too broad after round 2
- set `clarification.status=max_rounds_exceeded`
- fallback to exactly one of:
  1. narrow to smallest quoteable first deliverable
  2. reject as not quote-ready for alpha

### Case D: Fundamentally non-quoteable request
Examples:
- no meaningful task present
- contradictory requirements
- first deliverable still cannot be identified

Action:
- set `quoteReadiness=rejected`
- preserve reason in `openUnknowns` or `parseNotes`

### Case E: Multi-part request with one quoteable slice
Action:
- do not quote the full ambiguous bundle
- set first deliverable to the smallest stable slice
- preserve the deferred remainder in `openUnknowns` or `parseNotes`
- mark as narrowed quote only operationally

## 8.2 Narrowed quote only rule

When narrowing to a slice, engineering must preserve evidence that the original request was broader.
Do not overwrite the broad request with a deceptively clean single-task history.

---

## 9. Confidence Rules

Engineering should assign confidence exactly as follows for alpha:

- `low`: blocking unknown still present, not quote-ready
- `medium`: quoteable, but one or two bounded assumptions remain
- `high`: first deliverable, scope, and key constraints are sufficiently clear for a firm scoped estimate

### Constraint
Confidence must not override quote readiness.
A medium-confidence request can still be ready.
A low-confidence request must not be ready.

---

## 10. Input and Output Contracts by Stage

## 10.1 Parse stage output

Minimum parse output should populate:
- objective
- firstDeliverable
- acceptanceCriteria
- constraints
- attachments
- openUnknowns
- preliminary confidence
- preliminary quoteReadiness
- clarification seed status

## 10.2 Clarification stage output

Clarification logic should update:
- `clarification.status`
- `clarification.round`
- `clarification.blockingQuestions`
- `openUnknowns`
- `confidence`
- `quoteReadiness`
- `updatedAt`

## 10.3 Operator-facing or downstream quote stage output

Quote stage should receive a task spec that is either:
- fully ready for quoting, or
- explicitly marked narrowed quote only, or
- explicitly marked rejected / timed out / still awaiting clarification

No downstream consumer should have to guess which state the request is in.

---

## 11. Representative Engineering Test Cases

## 11.1 Ready for quote
Input:
- 3 launch emails
- deadline and budget present
- audience clear

Expected:
- `quoteReadiness=ready`
- `clarification.status=not_needed`
- `confidence=high`
- zero blocking questions

## 11.2 Clarification round 1
Input:
- “help with our investor update and outreach before next month”

Expected:
- `quoteReadiness=not_ready`
- `clarification.status=awaiting_response`
- `clarification.round=1`
- 1 to 3 blocking questions
- `confidence=low`

## 11.3 Max rounds exceeded then narrow
Input:
- vague funnel-improvement request
- reply still too broad after round 2
- a smallest stable slice can still be isolated

Expected:
- `clarification.status=max_rounds_exceeded`
- retained note that original request was broader
- first deliverable reset to the smallest stable slice
- operational outcome = narrowed quote only

## 11.4 Rejected as fundamentally non-quoteable
Input:
- contradictory request with no stable first deliverable

Expected:
- `quoteReadiness=rejected`
- `clarification.status=max_rounds_exceeded` or `not_needed` depending on path
- explanation preserved in notes

## 11.5 Timeout
Input:
- clarification requested
- no reply in allowed window

Expected:
- `clarification.status=timeout`
- no automatic move to `ready`
- request remains non-ready or becomes rejected only by explicit policy

---

## 12. Suggested Engineering Modules

Minimum recommended implementation split:

1. **parser / extractor**
   - builds initial `AlphaTaskSpec`
2. **quote-readiness evaluator**
   - applies section 5 gate
3. **blocking-unknown evaluator**
   - identifies clarification triggers
4. **clarification state machine**
   - enforces round and status transitions
5. **fallback decision layer**
   - chooses narrow vs reject after stop conditions

This is a recommendation, not a required architecture, but these responsibilities must exist somewhere.

---

## 13. Top Ambiguities That Still Need Resolution

These should not block alpha implementation, but they do need explicit owner decisions soon.

### Ambiguity 1: Timeout terminal behavior
Open question:
- after timeout, should the request remain reopenable non-ready forever, or move to a terminal rejected-like state after a policy window?

Current safe implementation:
- keep `clarification.status=timeout`
- do not auto-quote
- treat as non-ready until ops policy says otherwise

### Ambiguity 2: Narrowed quote representation
Open question:
- should “narrowed quote only” become an explicit persisted enum, or remain a derived operational state from `quoteReadiness=ready` plus notes about deferred broader scope?

Current safe implementation:
- keep as a derived operational state to avoid schema expansion during alpha

### Ambiguity 3: Acceptance criteria generation source
Open question:
- should `acceptanceCriteria` be LLM-generated summary text, operator-edited text, or a structured template assembled from deliverable type?

Current safe implementation:
- allow generated text plus operator correction, as long as the field persists cleanly

### Ambiguity 4: Multi-part request preservation
Open question:
- where should the deferred non-quoted remainder live in a durable, structured way if not inside `openUnknowns` or `parseNotes`?

Current safe implementation:
- preserve it in `parseNotes` with explicit wording that broader scope was deferred

### Ambiguity 5: Assumption capture
Open question:
- should bounded assumptions be first-class structured fields or only embedded in `acceptanceCriteria` / `parseNotes`?

Current safe implementation:
- keep assumptions in `parseNotes` for alpha unless engineering already has a cheap structured slot

---

## 14. Non-Negotiable Product Constraints

Engineering must not:
- auto-quote when a blocking unknown remains
- continue clarification beyond round 2
- quote the full broad request when only a narrow slice is stable
- erase evidence that the original request was broader or ambiguous
- let confidence wording override the quote-readiness gate
- silently convert contradictory or unbounded requests into quote-ready tasks

---

## 15. Acceptance Criteria for This Handoff

- [ ] Required persisted fields are explicit
- [ ] Quote-readiness gate is implementation-clear
- [ ] Clarification round behavior and stop rules are implementation-clear
- [ ] Fallback behavior is explicit for underspecified requests
- [ ] Top open ambiguities are listed with safe interim behavior
- [ ] CTO can hand this directly to engineering without product reinterpretation

---

## 16. Bottom Line

The alpha intake implementation should behave like a strict gatekeeper, not an optimistic summarizer.

Its job is to:
- capture a stable first task spec
- refuse quote-readiness when estimate-shaping unknowns remain
- constrain clarification to two rounds
- narrow broad requests only when a real stable slice exists
- and preserve enough state that ops and engineering can explain every decision cleanly.
