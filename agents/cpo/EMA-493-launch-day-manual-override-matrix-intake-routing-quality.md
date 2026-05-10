# Launch-Day Manual Override Matrix for Intake, Routing, and Quality Exceptions

**Issue:** EMA-493  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-476-end-to-end-acceptance-test-set-first-10-live-inbound-tasks.md`, `agents/cpo/EMA-481-launch-day-intake-audit-procedure-first-25-inbound-requests.md`, `agents/cpo/EMA-487-launch-day-parse-defect-taxonomy-and-operator-escalation-rules.md`

---

## 1. Purpose

This document defines the launch-day manual override matrix for live paid-alpha intake, routing, and quality decisions.

It answers one operational question:

> When the workflow is directionally useful but not safe enough to trust on its own, who is allowed to override it, based on what evidence, and with what logging?

The goal is to enable safe intervention during live traffic without improvising approval rules.

---

## 2. Core Rule

Manual override is allowed only when:
- the operator can name the exact failure or exception
- the override owner is explicit
- the minimum evidence for the override is recorded
- the override is logged before the request proceeds

No silent overrides.
No intuition-only overrides.
No founder escalation unless the matrix says it is needed.

---

## 3. Override Classes

Every override should fit one of four classes.

### A. Intake correction override
Used when the parsed intake record is wrong or incomplete, but recoverable.

### B. Routing override
Used when the suggested routing destination is too aggressive, too conservative, or otherwise wrong.

### C. Quality disposition override
Used when the workflow’s pass/fail or acceptance judgment is wrong for live handling.

### D. Stop-ship override
Used when live progression must be halted or sharply constrained.

---

## 4. Override Owners

| Owner label | Typical scope |
|---|---|
| `intake_operator` | routine record correction with no elevated risk |
| `product_review` | intent, clarification, routing, and quality judgment overrides |
| `launch_ops_review` | operational safety, throughput, pause/degrade decisions |
| `trust_or_compliance_review` | risk-sensitive, customer-facing, regulated, or authority-boundary overrides |
| `founder_escalation` | exceptional business, pricing, trust, or launch-go/no-go decisions |

### Owner rule
- If the override changes what the request means, default to `product_review`
- If it changes whether the request may safely continue live, involve `launch_ops_review`
- If it changes risk posture, involve `trust_or_compliance_review`
- If it changes launch risk tolerance or high-value exception handling materially, escalate to `founder_escalation`

---

## 5. Required Logging for Any Override

Every override log must include:
- request identifier
- override type
- reason for override
- evidence used
- owner who approved it
- before state
- after state
- whether this is isolated or pattern-based
- current recommendation: continue / degrade / pause

### Minimum override note format
```md
- Request #:
- Override type:
- Triggering defect or exception:
- Evidence reviewed:
- Approved by:
- Before state:
- After state:
- Pattern or isolated:
- Recommendation:
```

---

## 6. Manual Override Matrix

| Override type | When allowed | Minimum evidence required | Approval owner | Logging requirement | Override class |
|---|---|---|---|---|---|
| Correct requester identity | source identity is recoverable from visible context | original source data plus corrected identity basis | intake_operator, escalate to ops if uncertain | corrected field + reason | intake correction |
| Correct task intent | parse clearly misstates the primary ask | original request text plus one-sentence corrected intent | product_review | old intent, new intent, why changed | intake correction |
| Add missing outcome / deliverable | deliverable is clearly implied or recoverable | original request text plus explicit inferred or clarified outcome basis | product_review | missing field, recovered field, confidence note | intake correction |
| Add missing constraints | deadline, format, or dependency was dropped but visible | source evidence showing the missing constraint | intake_operator or product_review if material | missing constraint + impact note | intake correction |
| Force clarification | system did not trigger clarification on a clarification-first case | ambiguity flags or missing core field evidence | product_review | why clarification is now required | routing override |
| Cancel unnecessary clarification | request is clearly quote-ready and safe | minimum evidence bundle complete, no core ambiguity, no elevated risk | product_review | why clarification was unnecessary | routing override |
| Downgrade quote-ready to review | request is too risky or incomplete for quote | risk signal or missing evidence record | product_review, trust review if risk-sensitive | original disposition + downgraded path | routing override |
| Upgrade clarification-first to quote-ready | only when ambiguity is demonstrably bounded and non-blocking | complete minimum evidence bundle and explicit rationale | product_review | why ambiguity is non-blocking | routing override |
| Downgrade partner handoff to internal review | partner path is too risky, incomplete, or weakly evidenced | missing partner metadata, elevated risk, or hard stop evidence | product_review or trust review | blocked partner reason | routing override |
| Allow partner handoff exception | partner handoff is desired despite non-critical incompleteness | complete core evidence, explicit fit rationale, explicit risk review | launch_ops_review + product_review, trust review if needed | exception basis + residual risk | routing override |
| Override pass to fail / hold | quality disposition was too generous | acceptance bar failure, missing evidence, or unsafe route evidence | product_review | failed acceptance criteria | quality disposition |
| Override fail to pass | only when evidence shows the workflow result was too strict | complete acceptance evidence and low-risk rationale | product_review | why the original fail was incorrect | quality disposition |
| Hold customer-facing output for approval | authority, tone, pricing, or reputation risk exists | customer-facing artifact plus risk note | trust_or_compliance_review or launch_ops_review | approval hold reason | quality disposition |
| Pause autonomous intake progression | defect pattern or one critical event makes live progression unsafe | audit summary, defect log, or critical incident record | launch_ops_review | pause trigger and scope | stop-ship |
| Resume after pause | issue is contained and mitigated | mitigation record plus reviewer signoff | launch_ops_review + product_review | what changed and why resume is safe | stop-ship |
| Founder exception for strategic account | high-value account justifies non-standard handling | commercial rationale, risk summary, proposed exception path | founder_escalation | exception basis + risk owner | stop-ship / exceptional |

---

## 7. Routine Overrides vs Stop-Ship vs Founder Escalation

### Routine overrides
These are expected during launch-day handling and do not require founder attention when properly logged:
- correcting intent
- restoring missing constraints
- forcing clarification
- downgrading an overconfident route
- holding a case for internal review

### Stop-ship overrides
These change whether live traffic may continue normally:
- pausing autonomous intake progression
- blocking a risky route already in motion
- halting customer-facing output because of trust or approval risk
- stopping partner handoff because the evidence is incomplete or unsafe

### Founder-escalation overrides
These should be rare and explicit:
- strategic account exception despite normal no-route or high-risk posture
- decision to continue launch after a trust-significant incident
- pricing, promise, or reputation exception that exceeds normal operator tolerance

---

## 8. Evidence Standards by Override Type

### Intake correction overrides
Need source-visible evidence.
Do not “clean up” the record based on intuition alone.

### Routing overrides
Need a documented reason tied to one of:
- ambiguity
- missing evidence
- elevated risk
- wrong confidence ceiling

### Quality disposition overrides
Need a documented acceptance bar mismatch.
The reviewer must say what criterion passed or failed differently.

### Stop-ship overrides
Need either:
- a critical defect
- a repeat pattern that exceeds threshold
- an explicit trust / safety / operational risk note

### Founder exceptions
Need:
- business rationale
- risk summary
- proposed bounded exception
- explicit owner for follow-through

---

## 9. Override Threshold Rules

### A. Intake overrides
Allowed routinely when they correct a recoverable parse error and do not lower risk visibility.

### B. Routing overrides
Allowed when the workflow chose the wrong ceiling.
Bias toward safer routing on launch day.
If uncertain, downgrade rather than upgrade.

### C. Quality overrides
Allowed when the workflow’s quality judgment is clearly too lax or too strict.
On launch day, do not use overrides to “save” questionable output without explicit rationale.

### D. Stop-ship overrides
Required when:
- a Severity 2 defect appears
- a no-route case was advanced
- customer-facing authority is unclear
- a risky request is progressing without required review

---

## 10. Anti-Misuse Rules

Manual overrides are not allowed to:
- erase ambiguity instead of documenting it
- bypass trust or compliance review on risky cases
- justify partner handoff from weak evidence
- convert repeated workflow failures into invisible operator cleanup
- silently expand paid-alpha scope

If overrides are happening frequently in the same category, that is a launch signal, not a workaround.

---

## 11. Quick Operator Decision Tree

### If the parse is wrong but fixable
- use intake correction override
- log the correction
- proceed only after record repair

### If the route is too aggressive
- downgrade via routing override
- prefer internal review or clarification

### If the route is too conservative
- only upgrade if evidence is complete and risk is low
- product review required

### If the output or disposition is questionable
- hold via quality disposition override
- require explicit reviewer decision

### If the case threatens trust, safety, or launch integrity
- use stop-ship override
- escalate immediately

### If the exception is strategic and outside normal tolerance
- use founder escalation
- log why the normal rule is being bent

---

## 12. Recommended Compact Override Log Schema

| Field | Description |
|---|---|
| Request # | launch-day sequence |
| Override type | matrix label |
| Owner | approving owner |
| Evidence basis | short summary |
| Before state | original intake / route / quality disposition |
| After state | overridden state |
| Risk note | if any |
| Pattern? | yes / no |
| Recommendation | continue / degrade / pause |

---

## 13. Acceptance Criteria

- [ ] The matrix defines when operators may override intake extraction, routing choice, or quality disposition
- [ ] Each override type includes required evidence, approval owner, and logging requirement
- [ ] The matrix distinguishes routine overrides from stop-ship and founder-escalation cases
- [ ] The artifact is concise enough for live use during launch-day handling
- [ ] The team can intervene safely without improvising override rules

---

## 14. Bottom Line

Launch day needs controlled exceptions, not ad hoc heroics.

This override matrix gives the team a safe way to intervene:
- correct recoverable intake mistakes
- downgrade risky routing decisions
- hold questionable quality outcomes
- pause live progression when trust or safety is at stake
- and escalate true strategic exceptions to the founder deliberately, not accidentally
