# EMA-65: Alpha Executor Routing and Fallback Handoff Plan

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-01  
**Owner:** CTO  
**Source Specs:** EMA-29, EMA-33, EMA-PRD-03, EMA-40

## 1. Objective

Define the smallest practical alpha routing plan that gets tasks to the right executor quickly, with explicit fallback when confidence is low, inputs are incomplete, or execution fails.

## 2. Alpha Routing Principle

Alpha should optimize for **delivery reliability over routing sophistication**.

Primary rule:
1. Prefer first-party AI for approved alpha task families.
2. Reject unsupported or regulated work immediately.
3. Escalate to operator review only when failure would otherwise be silent or unsafe.

This keeps alpha fast while avoiding false confidence.

## 3. Executor Paths in Alpha

### 3.1 Supported paths

| Path | Alpha status | Used for |
|------|--------------|----------|
| First-party AI executor | In | `email_draft`, `research_quick`, `writing_assist`, `summarization` |
| Operator fallback queue | In | low confidence, malformed input, repeated failures, no safe automation path |
| Partner agent routing | Deferred | Beta |
| Human provider marketplace routing | Deferred | Beta |

### 3.2 Non-goals for alpha

- No auction system
- No user-facing multi-option quote selection
- No dynamic provider selection
- No regulated-category execution

## 4. Routing Decision Logic

### 4.1 Decision sequence

```text
Inbound email received
→ Parse request into TaskSpec
→ Validate task family + confidence + input completeness
→ If unsupported/regulatory risk: reject
→ If supported and confidence high enough: route to first-party AI
→ If supported but confidence low or inputs incomplete: operator fallback
→ If execution fails repeatedly: operator fallback
→ Notify user of outcome or review delay
```

### 4.2 Routing table

| Condition | Route | Reason |
|-----------|-------|--------|
| Approved family, confidence >= 0.75, required inputs present | First-party AI | Happy path |
| Approved family, confidence 0.50-0.74 | Operator fallback | Reduce wrong-task risk |
| Approved family, confidence < 0.50 | Operator fallback | Parsing too uncertain |
| Missing required inputs | Operator fallback | No clarification loop in alpha |
| Unsupported family | Reject | Outside alpha scope |
| Regulated/high-risk family | Reject | Explicitly deferred |
| Executor timeout or 3 failed attempts | Operator fallback | Preserve delivery visibility |
| No output passes basic verification | Operator fallback | Avoid sending low-quality result |

## 5. Confidence and Completeness Gates

### 5.1 Minimum routing gates

A task may auto-route only if all are true:
- `task_family` is one of the 4 approved alpha families
- classifier confidence is `>= 0.75`
- request body is non-empty and parseable
- required task inputs are present
- no regulated/high-risk markers detected

### 5.2 Required inputs by family

| Family | Minimum required inputs |
|--------|--------------------------|
| `email_draft` | recipient context or target audience, draft goal |
| `research_quick` | clear question or topic |
| `writing_assist` | artifact to improve or writing brief |
| `summarization` | source text or referenced content |

If these are absent, do not auto-execute.

## 6. Fallback Handoff Plan

### 6.1 When fallback is triggered

Fallback is triggered by any of:
- low routing confidence
- missing inputs
- unsupported formatting that blocks parsing
- executor runtime error
- executor timeout
- verification failure after max retries
- delivery failure requiring manual intervention

### 6.2 Operator handoff packet

When a task enters fallback, create a single operator-review record with:
- task ID
- original inbound email ID
- sender address
- extracted task family (if any)
- confidence score
- missing-input flags
- last failure reason
- last executor output, if present
- recommended next action (`reject`, `manual review`, `re-run`, `request more info manually`)

### 6.3 Operator actions allowed in alpha

| Action | Allowed in alpha | Notes |
|--------|------------------|-------|
| Manually reject task | Yes | For unsupported/regulatory work |
| Manually re-run task | Yes | Once issue is understood |
| Manually request more info by email | Yes | Replaces formal clarification loop |
| Manually complete task outside automated flow | Yes | Only when needed for first paid tasks |
| Re-route to partner/human marketplace | No | Deferred |

## 7. User-Facing Behavior

### 7.1 Immediate reject cases

User should receive a fast response when:
- task family is unsupported
- task appears regulated or unsafe
- task is clearly outside alpha scope

### 7.2 Delayed/manual review cases

If fallback is triggered, user should receive a holding response:
- request received
- task needs manual review
- no promise of instant completion
- next update expectation (for alpha, within business-hours ops target)

## 8. Logging and Failure Visibility

### 8.1 Required routing events

Add/emit these minimum events:
- `routing.evaluated`
- `routing.auto_selected_first_party`
- `routing.fallback_triggered`
- `routing.rejected_unsupported`
- `routing.rejected_regulated`
- `execution.retry_scheduled`
- `ops.escalation_created`

### 8.2 Required routing metadata

Each routing event must include:
- `task_id`
- `inbound_email_id`
- `task_family`
- `confidence_score`
- `completeness_status`
- `routing_decision`
- `fallback_reason` (nullable)
- `attempt_count`
- `operator_required` boolean
- timestamp

### 8.3 Failure visibility rules

A task must never fail silently.

If the system cannot produce a deliverable, one of these must happen:
- user receives rejection
- user receives manual-review notice
- ops escalation record is created

## 9. Implementation Sequence

### Phase 1: Hard-scope router
Implement first:
1. approved-family allowlist
2. regulated-family denylist
3. confidence threshold check
4. completeness check
5. first-party AI default route

### Phase 2: Fallback queue
Implement next:
1. fallback reason taxonomy
2. operator-review record/table
3. holding-response email template
4. ops-visible queue view or query

### Phase 3: Failure recovery
Implement next:
1. retry counter for executor failures
2. max-attempt cutoff (3)
3. escalation on timeout/verification failure
4. delivery-failure escalation

### Phase 4: Observability
Implement before paid alpha:
1. routing events in event log
2. query/dashboard for fallback volume
3. alert for repeated routing failures

## 10. Recommended Alpha Defaults

| Setting | Default |
|---------|---------|
| Auto-route confidence threshold | 0.75 |
| Soft-review confidence band | 0.50-0.74 |
| Max execution retries | 3 |
| Manual review SLA target | same business day |
| Unsupported-family behavior | reject |
| Regulated-family behavior | reject |
| Missing-input behavior | operator fallback |

## 11. Key Simplifications

To get routing live fastest:
- hardcode approved family list
- use a single first-party executor target
- no partner bidding or comparison
- no clarification state machine
- use manual ops review instead of dynamic fallback orchestration
- store fallback queue in existing database, not a separate workflow system

## 12. Definition of Done

EMA-65 is complete when engineering can implement:
- a deterministic alpha routing rule set
- a visible fallback handoff path
- explicit rejection behavior for unsupported/regulatory tasks
- no-silent-failure execution handling

This reduces delivery risk for first paid tasks while keeping alpha routing small enough to ship quickly.
