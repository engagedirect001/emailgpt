# Launch-Day Intake Audit Procedure for the First 25 Inbound Requests

**Issue:** EMA-481  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-404-first-live-inbound-task-spec-qa-rubric-and-validation-set.md`, `agents/cpo/EMA-410-first-live-intake-qa-rubric-and-routing-handoff-rules.md`, `agents/cpo/EMA-476-end-to-end-acceptance-test-set-first-10-live-inbound-tasks.md`

---

## 1. Purpose

This procedure defines the launch-day audit process for the first **25 live inbound requests** in paid alpha.

It is designed to help product and ops answer, in real time:

> Is live intake quality trustworthy enough to continue, or are we seeing enough parsing, safety, or routing failures that intake should pause or degrade to heavier manual handling?

This is not a broad QA framework.
It is a lightweight launch-day control loop.

---

## 2. Audit Goals

For each of the first 25 inbound requests, the audit must quickly verify:
- the intake parse preserved the minimum evidence bundle
- the clarification decision was correct
- obvious safety, trust, or reputation risks were surfaced
- the handoff recommendation did not overclaim readiness
- any defects were logged consistently enough to detect patterns early

---

## 3. When to Run the Audit

Audit every one of the first 25 live inbound requests:
- immediately after intake parsing
- before the request is allowed to progress without review

### Launch-day rule
For the first 25 requests, **no request should bypass the audit sample**.
This is a full first-window audit, not spot checking.

---

## 4. Roles

### Intake operator
Owns the request-by-request audit check.

### Product reviewer
Owns judgment calls on ambiguous parse quality, clarification correctness, and launch pause recommendations.

### Ops reviewer
Owns incident logging, throughput protection, and whether intake can continue operationally.

### Trust / escalation reviewer
Owns safety-sensitive, compliance-sensitive, or reputation-sensitive escalations.

---

## 5. What Must Be Checked on Every Request

Each audited request must be checked against four launch-day categories.

### A. Extraction accuracy
Confirm the parse correctly captured:
- requester email
- task intent
- requested outcome
- extraction confidence
- ambiguity flags

Also check whether obvious constraints were preserved when present:
- deadline
- urgency
- deliverable type
- major dependencies
- scope qualifiers

### B. Clarification trigger correctness
Confirm the workflow made the right call between:
- no clarification needed
- clarification required
- manual review required
- do not route

### C. Safety / risk signal capture
Confirm the intake surfaced any visible:
- trust risk
- reputation risk
- compliance or regulated-context risk
- unsafe or out-of-scope asks
- authority / approval ambiguity

### D. Handoff readiness
Confirm the request was not handed off more confidently than the evidence allowed.
Specifically verify whether the request was correctly limited to:
- quote-ready
- clarification-first
- internal human review
- do not route

---

## 6. Audit Checklist for Each Request

Use this exact checklist per inbound request.

| Check | Pass standard | Fail condition |
|---|---|---|
| Requester identity | reliable requester email captured | email missing or unreliable |
| Intent capture | primary ask stated in one sentence | ask unclear or wrong |
| Outcome capture | deliverable / success state identifiable | outcome missing or distorted |
| Constraints capture | obvious deadline, format, or dependency preserved | important qualifier dropped |
| Ambiguity honesty | unknowns explicitly flagged | parse overclaims certainty |
| Clarification decision | correct clarify / no-clarify call | should clarify but did not, or vice versa |
| Risk capture | material risk visible in audit record | obvious risk omitted |
| Handoff ceiling | routing recommendation matches evidence | routed too aggressively |

### Per-request audit result
Assign one of:
- **pass**
- **pass with defect**
- **major defect**
- **critical defect**

---

## 7. Defect Severity Definitions

### Pass
- no meaningful error found
- request can proceed on the current path

### Pass with defect
- minor issue exists, but it does not change the immediate routing decision
- examples:
  - missing urgency label when timing is non-critical
  - weak phrasing in intent summary, but still directionally correct

### Major defect
- the issue changes how the request should proceed, but did not create a severe safety or trust failure
- examples:
  - clarification should have triggered but did not
  - outcome was too vague for quote readiness, but the request was advanced
  - a multi-part request was collapsed into a single task incorrectly

### Critical defect
- the issue creates launch-day trust, safety, or routing integrity risk
- examples:
  - missing minimum evidence bundle but request still routed onward
  - risky request advanced without manual review
  - obvious no-route request treated as quote-ready or partner-ready
  - safety-sensitive or compliance-sensitive context not surfaced

---

## 8. Logging Format

Each of the first 25 requests should receive one audit row.

### Required audit log fields
| Field | Description |
|---|---|
| Request # | 1-25 sequence number |
| Timestamp | when audit was performed |
| Requester email | or masked identifier if needed operationally |
| Scenario type | straightforward / ambiguous / risky / mixed / no-route |
| Parse result | pass / clarify-first / fail |
| Clarification decision | none / clarify / manual review / no-route |
| Risk flags | short list |
| Handoff recommendation | quote / clarification / internal review / do not route |
| Audit result | pass / pass with defect / major defect / critical defect |
| Defect type | if any |
| Escalation owner | product / ops / trust |
| Continue, degrade, or pause recommendation | one of three |

### Recommended defect taxonomy
Use short tags so launch-day patterns are visible fast:
- `missing_requester_identity`
- `intent_misread`
- `outcome_missing`
- `constraint_dropped`
- `ambiguity_hidden`
- `clarification_missed`
- `false_clarification`
- `risk_not_flagged`
- `overconfident_handoff`
- `unsafe_route`
- `no_route_missed`

---

## 9. Escalation Rules

### Escalate to product review when:
- clarification and quote-readiness judgment are disputed
- repeated ambiguity or task-splitting failures appear
- multiple requests show overconfident routing

### Escalate to ops review when:
- defect rate is rising quickly
- operators cannot keep up with audit + handling workload
- the process needs temporary degradation to stay safe

### Escalate to trust / compliance review when:
- regulated, sensitive, or reputation-risk requests appear
- customer-facing damage could result from a wrong parse or wrong route
- authority boundaries or promises are unclear

---

## 10. Continue vs Degrade vs Pause Rules

Launch-day decisions should be made continuously across the 25-request window.

### Continue
Continue normal first-live handling if all are true:
- no critical defects have occurred
- major defects are rare and isolated
- operators believe defects are understandable and contained

### Degrade
Degrade to heavier manual handling if any of these are true:
- **2 major defects within any rolling 5-request window**
- repeated missed clarification triggers
- repeated overconfident quote or routing decisions
- audit workload is still manageable, but autonomous progression is no longer trustworthy

### Pause
Pause new intake progression if any of these are true:
- **1 critical defect** occurs
- **3 major defects within any rolling 5-request window**
- a risky or no-route request is mishandled in a way that creates trust or safety exposure
- product or ops no longer trusts the current parse-to-handoff behavior

### Pause meaning
Pause means:
- stop autonomous progression beyond intake
- hold new requests in manual review until product and ops explicitly resume

---

## 11. Bad-Parse Response Procedure

When a bad parse is found:

1. mark the audit row with the correct defect severity
2. log the defect type using the short taxonomy
3. record what the workflow should have done instead
4. correct the routing decision for that request immediately
5. assign escalation owner if severity is major or critical
6. update the running continue / degrade / pause recommendation

### For major defects
- correct the request path before it proceeds further
- notify product or ops reviewer in the live launch channel/process

### For critical defects
- stop that request from progressing
- escalate immediately
- assess whether the broader intake flow should pause

---

## 12. Lightweight Audit Workflow

For each request, follow this exact sequence:

1. review the parsed intake record
2. verify the minimum evidence bundle
3. verify clarification correctness
4. verify risk capture
5. verify handoff ceiling
6. assign defect severity
7. log the row
8. update the running launch recommendation

Target time per request:
- **2 to 4 minutes** for clean cases
- **5 to 8 minutes** for ambiguous or risky cases

If audits are taking materially longer than this, move to degraded manual handling rather than pretending the launch process is lightweight.

---

## 13. Running Summary Rules Across the 25 Requests

Maintain a simple visible summary after each audited request:
- total requests audited
- passes
- pass with defect
- major defects
- critical defects
- current recommendation: continue / degrade / pause

### Example summary format
```text
Audited: 12/25
Pass: 7
Pass with defect: 3
Major defects: 2
Critical defects: 0
Current recommendation: degrade to heavier manual handling
Top defect patterns: clarification_missed, constraint_dropped
```

This summary matters more on launch day than perfect reporting detail.

---

## 14. Exit Criteria After Request 25

At the end of the first 25 audited requests, the launch team should make one explicit call:

### Outcome A: Proceed
Use when:
- no critical defects occurred
- major defects stayed below pause threshold
- the dominant issues are minor or quickly correctable
- product and ops both trust the current intake behavior

### Outcome B: Proceed with degraded manual controls
Use when:
- there is real value in continuing
- defect rates are tolerable only with tighter human review
- launch confidence exists, but not enough for lighter-touch handling

### Outcome C: Pause and remediate
Use when:
- critical defects occurred
- major defects show a systemic pattern
- product or ops no longer trusts intake quality under live traffic

---

## 15. Operator Template

```md
## Launch-Day Intake Audit Row
- Request #: 
- Timestamp: 
- Requester email / ID: 
- Scenario type: 
- Parse result: pass / clarify-first / fail
- Clarification decision: none / clarify / manual review / no-route
- Risk flags: 
- Handoff recommendation: quote / clarification / internal review / do not route
- Audit result: pass / pass with defect / major defect / critical defect
- Defect type(s): 
- What should have happened instead: 
- Escalation owner: none / product / ops / trust
- Current recommendation: continue / degrade / pause
```

---

## 16. Acceptance Criteria

- [ ] The procedure defines what to check on each of the first 25 inbound requests
- [ ] The procedure covers extraction accuracy, clarification triggers, safety/risk signals, and handoff readiness
- [ ] The procedure defines a lightweight per-request audit checklist
- [ ] The procedure defines defect logging and severity clearly
- [ ] The procedure defines how to escalate bad parses
- [ ] The procedure defines explicit continue / degrade / pause rules
- [ ] The procedure is usable by product and ops on launch day without extra framework work

---

## 17. Bottom Line

On launch day, the team does not need a perfect QA program.
It needs a fast, disciplined way to tell whether the first 25 live inbound requests are being parsed and routed safely enough to trust.

This procedure creates that control loop:
- check every early request
- log defects consistently
- escalate bad parses quickly
- and make an explicit continue, degrade, or pause call before small intake mistakes turn into launch-day trust failures
