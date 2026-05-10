# Intake Task Spec and Clarification Acceptance Checklist for Alpha

**Issue:** EMA-252  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Source:** `agents/cpo/EMA-PRD-01-intake-pipeline.md`

---

## 1. Purpose

This document turns the broader intake PRD into the minimum implementation-ready subset needed for alpha.

It is designed for CTO and COO execution, not further product discussion.

It defines:
1. the minimum **Task Spec schema**
2. **quote-readiness acceptance criteria**
3. **clarification trigger rules** and max-round behavior
4. **failure and fallback handling** for underspecified requests
5. **3 representative examples**

---

## 2. Minimum Task Spec Schema

Use this as the alpha canonical intake object.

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

### Required fields to persist for alpha
- `id`
- `sourceEmailId`
- `requesterEmail`
- `taskType`
- `objective`
- `firstDeliverable`
- `acceptanceCriteria`
- `constraints`
- `clarification.status`
- `clarification.round`
- `blockingQuestions`
- `confidence`
- `quoteReadiness`
- `openUnknowns`

### Explicit non-goals for alpha
Do **not** block alpha on:
- rich nested deliverable hierarchies
- advanced budget normalization
- multi-task decomposition beyond manual operator handling
- elaborate audit logs beyond basic status + timestamps

---

## 3. Quote-Ready Acceptance Criteria

A request is **quote-ready** only if all of the following are true:

### A. Objective clarity
- [ ] The requester’s goal is understandable enough to quote against
- [ ] The goal is tied to a recognizable first deliverable

### B. First deliverable clarity
- [ ] One concrete first deliverable is identified
- [ ] The quote is not trying to price an unbounded bundle of work

### C. Scope adequacy
- [ ] In-scope work is clear enough for an estimate
- [ ] Any major out-of-scope assumptions are either explicit or small enough not to block quoting

### D. Acceptance adequacy
- [ ] There is enough information to judge whether the requested deliverable would be “done”
- [ ] If success depends on specifics like audience, asset type, or output format, those specifics are known or explicitly assumed

### E. Constraint adequacy
- [ ] Any real deadline, budget signal, or volume/audience constraint that materially affects pricing is known

### F. Risk adequacy
- [ ] No unresolved unknown remains that would materially change the estimate shape
- [ ] If uncertainty remains, it is small enough for a scoped quote rather than a clarification hold

If any one of A-F fails, the request is **not quote-ready**.

---

## 4. Clarification Trigger Rules

Trigger clarification when **any blocking unknown** remains in one of these categories:

### Trigger 1: Objective ambiguity
Ask a clarification when the requester wants “help” but the actual outcome is unclear.

Example:
- “Can you help with our launch?”

### Trigger 2: Deliverable ambiguity
Ask a clarification when the first quoteable deliverable cannot be identified.

Example:
- unclear whether request is for copy only, campaign strategy, or broader execution

### Trigger 3: Scope ambiguity
Ask a clarification when the request blends multiple possible workstreams and the team cannot safely price them as one.

### Trigger 4: Missing estimate-driving input
Ask a clarification when a missing asset, audience detail, source document, or dependency would materially change effort.

### Trigger 5: Timeline / constraint ambiguity
Ask a clarification when speed, delivery date, or volume materially affects price but is not clear.

### Trigger 6: Acceptance ambiguity
Ask a clarification when “done” cannot be understood from the request.

---

## 5. Clarification Rules and Max-Round Behavior

### Default rule
- Allow **maximum 2 clarification rounds**.
- Each round should ask only the **smallest blocking set** of questions.
- Prefer **1-3 questions** per round.

### Round 1 behavior
Use when the request is promising but not quote-ready.

Round 1 should:
- identify the first deliverable
- resolve the largest estimate-moving unknowns
- avoid long questionnaires

### Round 2 behavior
Use only if:
- the requester responded, but a smaller blocking unknown still remains
- the remaining question is still estimate-material

Round 2 should:
- be narrower than round 1
- avoid repeating already answered questions

### Stop rules
After round 2, do **not** continue the clarification loop.

Instead:
- mark `max_rounds_exceeded` if still not quote-ready
- move to fallback handling below

---

## 6. Failure and Fallback Handling for Underspecified Requests

### Case A: Too vague to quote, but clarifiable
Action:
- send clarification round 1
- status → `awaiting_response`

### Case B: Clarification unanswered
Action:
- status → `timeout`
- do not auto-quote
- optionally send short timeout / reopen note

### Case C: Clarification answered, still too broad after round 2
Action:
- status → `max_rounds_exceeded`
- fallback to one of:
  1. narrow to smallest quoteable first deliverable, or
  2. reject as not quote-ready

### Case D: Request is fundamentally non-quoteable
Examples:
- no meaningful task present
- contradictory requirements
- impossible to identify first deliverable even after reply

Action:
- status → `rejected`
- send short explanation asking for a more concrete first request if appropriate

### Case E: Multi-part request with one quoteable slice
Action:
- do **not** quote the full ambiguous bundle
- quote the smallest stable slice
- explicitly defer the rest

---

## 7. Implementation Decision Rules

### Confidence assignment for alpha
- **Low**: blocking unknown still present, not quote-ready
- **Medium**: quoteable but one or two bounded assumptions remain
- **High**: first deliverable, scope, and key constraints are clear enough for firm scoped estimate

### Quote readiness output
- `ready` only when acceptance criteria in section 3 pass
- `not_ready` when clarification or narrowing is required
- `rejected` when request cannot be operationalized for alpha

---

## 8. Representative Examples

## Example 1: Quote-ready inbound request
**Inbound request:**
“Need 3 launch emails for our June 15 SaaS release to 5,000 customers. Drafts needed by June 1. Budget around $500. Brand guide attached.”

**Task Spec outcome:**
- `taskType`: email_campaign
- `objective`: launch product to existing customers
- `firstDeliverable`: 3 launch emails
- `confidence`: high
- `quoteReadiness`: ready
- `blockingQuestions`: []

**Reason:**
Clear first deliverable, deadline, budget signal, and enough context to quote.

---

## Example 2: Clarification needed
**Inbound request:**
“Can you help with our investor update and outreach before next month?”

**Blocking problems:**
- first deliverable unclear
- scope unclear, internal update vs external outreach
- acceptance unclear

**Round 1 clarification questions:**
1. What is the first deliverable you want priced, the investor update, the outreach, or both?  
2. If outreach is included, what audience should it target?  
3. What deadline should we price against?

**Task Spec outcome:**
- `confidence`: low
- `quoteReadiness`: not_ready
- `clarification.status`: awaiting_response

---

## Example 3: Fallback after clarification
**Inbound request:**
“Need help fixing our emails and funnel ASAP.”

**Round 1 reply from requester:**
Still broad, no concrete first deliverable.

**Round 2 reply:**
Explains they want “everything improved” but still does not define what should be priced first.

**Fallback action:**
- mark `max_rounds_exceeded`
- narrow to smallest quoteable slice if possible, for example “first onboarding email rewrite only”
- otherwise reject as not quote-ready

**Recommended outcome:**
- if a slice can be isolated, quote that slice only
- if not, `quoteReadiness: rejected`

---

## 9. CTO / COO Execution Notes

### CTO should implement
- minimum Task Spec persistence model
- blocking-unknown detection logic
- max 2-round clarification state machine
- quote-ready boolean gate

### COO should define / approve
- round-1 default question phrasing
- round-2 escalation behavior
- timeout handling policy
- rejection wording for non-quote-ready inbound requests

### Shared success condition
The team should be able to take any inbound request and deterministically place it into one of four states:
1. ready for quote  
2. needs clarification  
3. narrowed quote only  
4. rejected / timed out

---

## 10. Acceptance Criteria for This Deliverable

- [ ] Minimum Task Spec schema is implementation-ready for alpha
- [ ] Quote-ready acceptance criteria are explicit
- [ ] Clarification trigger rules and max-round behavior are defined
- [ ] Failure and fallback handling for underspecified requests is defined
- [ ] Three representative examples are included
