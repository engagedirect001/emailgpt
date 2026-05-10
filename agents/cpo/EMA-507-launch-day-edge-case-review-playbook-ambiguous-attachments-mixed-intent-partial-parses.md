# Launch-Day Edge-Case Review Playbook for Ambiguous Attachments, Mixed Intent, and Partial Parses

**Issue:** EMA-507  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-476-end-to-end-acceptance-test-set-first-10-live-inbound-tasks.md`, `agents/cpo/EMA-481-launch-day-intake-audit-procedure-first-25-inbound-requests.md`, `agents/cpo/EMA-487-launch-day-parse-defect-taxonomy-and-operator-escalation-rules.md`, `agents/cpo/EMA-493-launch-day-manual-override-matrix-intake-routing-quality.md`, `agents/cpo/EMA-499-launch-day-human-review-trigger-matrix.md`

---

## 1. Purpose

This playbook defines how launch-day operators should handle messy but likely-real inbound requests when the workflow encounters edge cases.

It is designed for requests that are not clean enough for normal automation, but are still recoverable with disciplined review.

It answers one practical question:

> When a request includes ambiguous attachments, mixed intent, or a partial parse, should the team clarify, escalate, reject, or manually continue?

---

## 2. Core Rule

For launch day, treat edge cases as review decisions, not improvisation moments.

When the workflow cannot confidently explain:
- what the user is asking for
- how attachments change the ask
- whether multiple asks are bundled together
- whether the parse is complete enough to support routing

then the request must leave the normal automated path and enter explicit edge-case review.

When uncertain, bias toward:
1. preserving the opportunity
2. avoiding overconfident routing
3. clarifying before quoting
4. escalating before sending risky output

---

## 3. Edge-Case Families

| Edge-case family | Typical shape | Default handling owner |
|---|---|---|
| Ambiguous attachments | attachment exists but its role is unclear, conflicting, missing context, or not parseable | product_review |
| Mixed intent | one inbound message contains several materially different asks or conflicting next steps | product_review |
| Partial parse | some important fields were extracted, but the record is incomplete or internally inconsistent | product_review |
| Risk-sensitive edge case | edge case also introduces trust, compliance, authority, or reputation exposure | trust_or_compliance_review |
| Launch-control edge case | repeated edge cases suggest the workflow is no longer trustworthy for a class of requests | launch_ops_review |

---

## 4. Allowed Dispositions

Every edge case must end in one of four dispositions.

### A. Clarify
Use when the request seems legitimate, but key missing information blocks safe progression.

### B. Escalate
Use when a human reviewer must decide because the request creates meaningful routing, trust, or value downside.

### C. Reject or no-route
Use when the request is too malformed, too out of scope, or too unsafe to continue.

### D. Manually continue
Use when the workflow was incomplete or clumsy, but a reviewer can recover the request safely from visible evidence.

No fifth state.
Do not leave edge cases in vague limbo.

---

## 5. Required Edge-Case Log

Every reviewed edge case must log:
- request identifier
- edge-case family
- exact trigger condition
- whether attachment review changed the interpretation
- current best understanding of the ask
- disposition: clarify / escalate / reject / manually continue
- review owner
- whether the case is isolated or part of a pattern

### Minimum note template
```md
- Request #:
- Edge-case family:
- Trigger condition:
- Attachment impact:
- Best current interpretation:
- Disposition:
- Review owner:
- Pattern or isolated:
- Next safe step:
```

---

## 6. Trigger-to-Disposition Matrix

| Trigger condition | What it means operationally | Default disposition | Review owner | Notes |
|---|---|---|---|---|
| Attachment referenced but not interpretable | message depends on an attachment the workflow cannot reliably read or classify | clarify | product_review | ask for attachment purpose or usable summary before routing |
| Attachment and body appear to conflict | body says one thing, attachment suggests another deliverable or scope | escalate | product_review | preserve both interpretations in the note |
| Attachment likely contains the core task, but body is thin | body alone is not enough to scope the work | clarify or manually continue | product_review | manually continue only if attachment evidence is clear enough |
| Multiple attachments imply different tasks | attachments represent separate workstreams, not one clean request | escalate | product_review | split or normalize before quote readiness |
| One message asks for setup, strategy, and pricing at once | materially different intents are bundled together | clarify | product_review | do not collapse into one quoteable ask |
| Message mixes request plus customer-facing reply ask | operational work and authority-sensitive output are bundled | escalate | trust_or_compliance_review | hold customer-facing component |
| Parse captured intent but missed outcome | request is directionally real, but deliverable is still unclear | clarify | product_review | treat as not quote-ready |
| Parse captured outcome but not governing constraints | timing, format, exclusions, or dependencies are missing | clarify or manually continue | product_review | manually continue only if constraints are recoverable from visible evidence |
| Parse is partially right but routing ceiling is unclear | enough was extracted to understand the request, not enough to route safely | escalate | product_review | downgrade to human review |
| Parse sounds confident but ambiguity remains | hidden uncertainty creates overconfident automation risk | escalate | product_review | map to ambiguity_hidden style handling |
| Malformed request is still plausibly valuable | request is messy but commercially important enough to preserve | escalate | product_review, founder only if exception needed | do not auto-reject without review |
| Malformed or incomplete request creates trust/compliance risk | ambiguity plus risk means the team cannot guess safely | escalate | trust_or_compliance_review | immediate hold |
| Edge case is irrecoverable from visible evidence | request cannot be safely understood, clarified, or bounded | reject / no-route | product_review | log why it is irrecoverable |
| Repeated similar edge cases appear in a short window | the issue is becoming a launch-control pattern, not a one-off | escalate | launch_ops_review | consider degrade or pause |

---

## 7. Ambiguous Attachments Playbook

### Review this family when
- the message references “see attached” or equivalent, but the attachment’s role is unclear
- the body and attachment imply different tasks
- the attachment appears to contain missing scope, but not enough clearly to trust autonomous routing
- multiple attachments create several plausible interpretations

### Clarify when
- the attachment seems important, but the operator cannot tell whether it is source material, an example, a draft, or the actual deliverable request
- the requested output depends on attachment interpretation
- the attachment appears incomplete, corrupted, or context-free

### Escalate when
- the body and attachment conflict materially
- attachment contents could change risk, scope, routing, or authority boundaries
- attachment review could cause a customer-facing or externally routed mistake

### Reject or no-route when
- neither the body nor the attachment gives a recoverable ask
- the attachment appears malformed or irrelevant and there is no stable fallback interpretation

### Manually continue when
- the attachment clearly resolves a narrow missing field
- the corrected interpretation is evidence-based and low-risk
- the operator can explain exactly what changed and why

### Attachment handling rule
Do not pretend the body is sufficient if the attachment is clearly part of the ask.
Do not pretend the attachment is authoritative if its relationship to the ask is unclear.

---

## 8. Mixed-Intent Playbook

### Review this family when
- the user asks for several different deliverables in one message
- setup, scoping, pricing, architecture, and policy asks are bundled together
- multiple stakeholders or goals are mixed into one inbound email
- one part of the message is operational while another part is strategic or customer-facing

### Clarify when
- the message is real, but the first desired outcome is not obvious
- the operator needs the user to prioritize which ask comes first
- the work should probably be split before quoting or routing

### Escalate when
- the bundled asks would lead to different routing destinations
- one subtask is risk-sensitive or authority-bound
- one subtask is high-value enough that wrong scoping is costly

### Reject or no-route when
- the message is so broad or unstable that there is no bounded first step
- any attempt to summarize the request would be fabricated rather than recovered

### Manually continue when
- there is an obvious first workstream and the other asks are clearly secondary
- the reviewer can preserve the deferred asks explicitly rather than dropping them silently

### Mixed-intent handling rule
Never flatten several materially different asks into one clean-looking task just to keep automation moving.

---

## 9. Partial-Parse Playbook

### Review this family when
- requester identity, intent, outcome, constraints, or risk fields are only partially captured
- the parse contains contradictions
- the parse preserves some evidence, but not enough to justify the current route
- the workflow dropped important qualifiers while keeping a high-confidence tone

### Clarify when
- missing fields prevent a safe next step
- the request is probably valid, but key evidence is still absent

### Escalate when
- the partial parse already advanced the request too far
- hidden ambiguity could create overconfident routing or quoting
- the missing fields affect risk, authority, or partner handoff eligibility

### Reject or no-route when
- the parse failure leaves no trustworthy understanding of the request
- the team cannot define a bounded clarification question because the request meaning is too unstable

### Manually continue when
- the missing fields are recoverable from visible source evidence
- the corrected record does not lower the safety bar
- the reviewer logs exactly which fields were restored

### Partial-parse handling rule
A partial parse is not automatically a bad request.
It becomes a bad workflow decision only when the system overclaims readiness despite the gaps.

---

## 10. Clarify vs Escalate vs Reject vs Manually Continue

### Clarify if all are true
- the request looks real
- the missing information is specific and recoverable
- no major trust or authority risk is introduced by waiting
- a bounded clarification question can unlock the next step

### Escalate if any are true
- the request could be misrouted in a meaningful way
- a human-review trigger from EMA-499 is present
- the edge case changes trust, compliance, reputation, or authority posture
- the account is high-value enough that a wrong call is expensive
- the issue may indicate a broader launch-day pattern

### Reject or no-route if any are true
- the request is irrecoverably malformed
- the operator cannot define a truthful best-current interpretation
- the safest next step is to stop progression rather than guess

### Manually continue only if all are true
- the reviewer can recover the missing meaning from visible evidence
- the case remains low-risk after correction
- the corrected path is explicit and logged
- no hidden manual override is being used to bypass a safety rule

---

## 11. Links to Existing Launch-Day Controls

### With the intake audit procedure
Use this playbook when the per-request audit finds edge-case shapes that cannot stay on the normal path.

### With the defect taxonomy
Common matching defect tags include:
- `multi_task_collapse`
- `ambiguity_hidden`
- `clarification_missed`
- `intent_misread`
- `outcome_missing`
- `overconfident_handoff`
- `risk_not_flagged`

### With the human-review trigger matrix
Escalate automatically when the edge case also triggers:
- ambiguous core ask
- low-confidence parse on plausible request
- unusual routing destination
- high-value customer handling risk
- launch-control pattern detection

### With the manual override matrix
Manual continuation is allowed only when the override is evidence-based, owner-approved where required, and logged before progression.

---

## 12. Quick Operator Flow

1. Identify the edge-case family.
2. Decide whether the request is still plausibly real and recoverable.
3. Check whether attachments change the meaning materially.
4. Check whether the request contains several asks that should be split.
5. Check whether the parse gaps are merely incomplete or actively dangerous.
6. Choose one disposition: clarify / escalate / reject / manually continue.
7. Log the decision.
8. If similar cases repeat, escalate to launch ops for degrade or pause review.

---

## 13. Recommended Compact Log Schema

| Field | Description |
|---|---|
| Request # | launch-day sequence |
| Edge-case family | attachments / mixed intent / partial parse / risk-sensitive / launch-control |
| Trigger condition | short label |
| Best current interpretation | one-sentence summary |
| Disposition | clarify / escalate / reject / manually continue |
| Review owner | reviewer label |
| Attachment changed interpretation? | yes / no |
| Pattern? | yes / no |
| Next safe step | hold / clarify / split / pause / continue |

---

## 14. Acceptance Criteria

- [ ] The playbook covers ambiguous attachments, multi-task emails, partial parse success, conflicting user intent, and malformed requests
- [ ] The playbook defines when to clarify, when to escalate, when to reject, and when to manually continue
- [ ] The playbook aligns with the intake audit, defect taxonomy, human-review triggers, and override matrix
- [ ] The artifact is concise enough for live operator use
- [ ] The team can handle messy inbound requests consistently during launch-day traffic instead of improvising on edge cases

---

## 15. Bottom Line

Launch-day edge cases should not be treated as proof that the request is bad.
They should be treated as proof that automation has reached its confidence limit.

This playbook gives operators a disciplined fallback:
- clarify recoverable gaps
- escalate consequential uncertainty
- reject truly irrecoverable requests
- and manually continue only when the evidence supports it

That keeps messy inbound traffic from turning into silent misroutes, invented scope, or unsafe confidence.