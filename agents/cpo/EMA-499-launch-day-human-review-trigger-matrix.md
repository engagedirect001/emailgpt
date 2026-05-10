# Launch-Day Human-Review Trigger Matrix

**Issue:** EMA-499  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-476-end-to-end-acceptance-test-set-first-10-live-inbound-tasks.md`, `agents/cpo/EMA-487-launch-day-parse-defect-taxonomy-and-operator-escalation-rules.md`, `agents/cpo/EMA-493-launch-day-manual-override-matrix-intake-routing-quality.md`

---

## 1. Purpose

This matrix defines when a live inbound request must move into explicit human review during launch day.

It is meant to answer one practical operator question fast:

> Can this request stay on the current automated path, or does it require human review now?

This artifact is designed for live use beside the intake audit procedure, defect taxonomy, and manual override matrix.

---

## 2. Core Rule

Move a request into human review when any of these are true:
- the parse is too weak to support a safe next step
- the request creates trust, compliance, or reputation exposure
- the routing destination is uncertain in a way that matters
- the request is commercially important enough that a wrong automated choice would be expensive
- the operator would otherwise need to improvise an exception

When uncertain on launch day, bias toward human review over autonomous progression.

---

## 3. Review Owner Types

| Review owner | Typical use |
|---|---|
| `product_review` | ambiguous scope, unclear deliverable, wrong routing confidence, mixed asks |
| `launch_ops_review` | operational safety, intake pause/degrade decisions, workflow exceptions |
| `trust_or_compliance_review` | regulated, risky, authority-sensitive, or reputation-sensitive requests |
| `founder_escalation` | high-value strategic exceptions, material launch-risk tolerance, high-stakes customer decisions |

---

## 4. Turnaround Targets

These are launch-day targets, not SLA promises.

| Review type | Target |
|---|---|
| Product review | within 15 minutes |
| Launch ops review | within 10 minutes |
| Trust / compliance review | within 15 minutes, immediate hold until reviewed |
| Founder escalation | as soon as possible, request held until explicit decision |

If the target cannot be met safely, the request should remain held rather than auto-progress.

---

## 5. Required Human-Review Note

Every human-review trigger must log:
- request identifier
- trigger reason
- review owner
- current state before hold
- key evidence or ambiguity
- target turnaround class
- recommendation while waiting: hold / clarify / downgrade / pause

### Minimum note template
```md
- Request #:
- Human-review trigger:
- Review owner:
- Current state:
- Key evidence / ambiguity / risk:
- Turnaround target:
- While waiting:
```

---

## 6. Human-Review Trigger Matrix

| Trigger condition | When it applies | Review owner | Turnaround target | Required note/log |
|---|---|---|---|---|
| Core ask is ambiguous | primary intent cannot be stated cleanly in one sentence | product_review | 15 min | ambiguity summary + best current interpretation |
| Deliverable / outcome unclear | request appears real, but success state is not concrete enough to quote or route | product_review | 15 min | missing outcome fields + likely clarification path |
| Multiple materially different asks | one message contains several tasks that may require different handling | product_review | 15 min | task-splitting note + candidate paths |
| Clarification vs quote is disputed | operator cannot confidently decide if the request is quote-ready | product_review | 15 min | why quote readiness is uncertain |
| Low-confidence parse on plausible request | request looks commercially real, but parse confidence is low | product_review | 15 min | confidence issue + fields in doubt |
| Unusual routing destination | request may fit multiple paths or a non-default path | product_review | 15 min | routing alternatives + risk of misroute |
| Partner handoff uncertainty | external handoff is being considered but fit or metadata is incomplete | product_review, trust review if risky | 15 min | missing partner evidence + safer fallback |
| Regulated / compliance-sensitive context | request touches healthcare, finance, legal, or similar sensitive domains | trust_or_compliance_review | 15 min, immediate hold | risk note + blocked progression state |
| Reputation-sensitive customer response | output may affect promises, tone, escalation, or customer trust materially | trust_or_compliance_review | 15 min, immediate hold | reputation-risk note + approval boundary |
| Authority boundary unclear | unclear who can approve, promise, reply, or commit | trust_or_compliance_review or launch_ops_review | 15 min, immediate hold | authority gap note |
| No-route vs strategic exception | request looks out of scope or unsafe, but account value makes auto-reject undesirable | product_review, founder_escalation if exception considered | 15 min, founder ASAP if escalated | no-route basis + business exception rationale |
| High-value customer request | wrong handling would create significant commercial or relationship downside | product_review, founder_escalation if non-standard exception needed | 15 min | commercial importance note + current risk |
| Critical defect found | any stop-ship parse or routing defect is present | launch_ops_review + relevant domain owner | 10 min, immediate hold | defect tag + immediate containment action |
| Repeated major defects pattern | repeated similar issues suggest automation is not trustworthy for this class | launch_ops_review | 10 min | pattern summary + continue/degrade/pause recommendation |
| Customer-facing quality uncertainty | output may be technically plausible but not safe enough to send | product_review or trust review depending on risk | 15 min | quality concern + send/hold recommendation |

---

## 7. Trigger Families

### A. Ambiguity triggers
Send to human review when ambiguity is core, not peripheral.

Examples:
- what the user wants is still unclear
- several possible deliverables exist
- multiple tasks are mixed together

Default owner: `product_review`

### B. Risk triggers
Send to human review when the request could create trust, compliance, or reputation harm if handled wrong.

Examples:
- regulated workflow
- customer-facing promises
- unclear authority boundaries

Default owner: `trust_or_compliance_review`

### C. Value triggers
Send to human review when the request is commercially important enough that a wrong automated call is too costly.

Examples:
- strategic or enterprise account
- unusually valuable opportunity
- exception handling for an important launch-day account

Default owner: `product_review`, escalate to `founder_escalation` only for non-standard tolerance decisions

### D. Routing triggers
Send to human review when the routing destination itself is uncertain or unusually consequential.

Examples:
- internal vs partner ambiguity
- clarification vs quote disagreement
- multiple plausible execution paths

Default owner: `product_review`

### E. Launch-control triggers
Send to human review when the issue affects whether live intake should continue normally.

Examples:
- repeated major defects
- critical defect present
- workflow no longer trusted for a class of requests

Default owner: `launch_ops_review`

---

## 8. Stay Automated vs Move to Human Review

### Stay automated only if all are true
- minimum evidence bundle is complete
- ambiguity is bounded
- no elevated trust, compliance, or reputation risk is visible
- routing destination is clear enough for the next step
- no manual override would otherwise be needed

### Move to human review if any are false
This is especially important on launch day.
Human review is the safe default when confidence is not earned.

---

## 9. Interaction with the Defect Taxonomy

Use human review automatically when these defect tags appear:
- `risk_not_flagged`
- `authority_boundary_missing`
- `unsafe_route`
- `no_route_missed`
- `missing_requester_identity`
- `identity_mismatch`

Usually use human review when these appear:
- `intent_misread`
- `outcome_missing`
- `multi_task_collapse`
- `ambiguity_hidden`
- `clarification_missed`
- `overconfident_handoff`

Human review may not be needed for isolated low-severity issues like:
- `false_clarification`
- non-material `constraint_dropped`

---

## 10. Interaction with the Manual Override Matrix

Human review should happen before using higher-risk overrides when:
- the override would relax a normal safety boundary
- the override would allow partner routing from incomplete evidence
- the override would allow customer-facing output with unresolved authority or tone risk
- the override would create a strategic exception for a high-value account

Human review is the checkpoint, override is the action.
Do not collapse those into one invisible step.

---

## 11. Quick Operator Decision Flow

1. Check if the request is clear, low-risk, and evidence-complete.
2. If yes, keep current automated path.
3. If no, identify the trigger family:
   - ambiguity
   - risk
   - value
   - routing
   - launch control
4. Assign review owner.
5. Log the required note.
6. Hold, downgrade, or clarify while waiting.
7. Resume only after explicit review outcome.

---

## 12. Recommended Compact Trigger Log Schema

| Field | Description |
|---|---|
| Request # | launch-day request number |
| Trigger family | ambiguity / risk / value / routing / launch control |
| Trigger condition | short label |
| Review owner | assigned reviewer |
| Turnaround target | 10m / 15m / founder ASAP |
| Current state | pre-review status |
| While waiting | hold / clarify / downgrade / pause |

---

## 13. Acceptance Criteria

- [ ] The matrix covers ambiguous scope, safety/reputation risk, low-confidence parse, unusual routing, and high-value customer scenarios
- [ ] Each trigger includes trigger condition, review owner, turnaround target, and required note/log
- [ ] The matrix aligns with the manual override and defect-taxonomy work
- [ ] The artifact is practical for live use beside the intake audit procedure
- [ ] Operators can quickly decide when a request should stay automated versus move into explicit human review

---

## 14. Bottom Line

Launch day should not rely on operators guessing when to step in.

This matrix makes the threshold explicit:
- ambiguous requests go to product review
- risky requests go to trust/compliance review
- unstable live-flow patterns go to ops review
- strategic exceptions go to founder escalation only when truly necessary

That keeps automation useful, but keeps human judgment in the loop exactly where it matters most.
