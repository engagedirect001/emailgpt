# EMA-133: Inbound Cutover Signoff Template

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Use Case:** Live signoff form for declaring inbound `GREEN` or `NOT GREEN` after cutover testing  
**Primary References:** EMA-126, EMA-119, EMA-106, EMA-112, EMA-97

## 1. Purpose

This is the actual approver-facing signoff form for the inbound cutover window.

Use it after the live test sequence to decide whether inbound is:
- **GREEN**: proven healthy end to end
- **NOT GREEN**: evidence incomplete, ambiguous, or failed

This template is intentionally operational. It is meant to be filled out during the live window, not rewritten afterward.

## 2. Signoff Rule

Do **not** mark inbound green because:
- the provider looks configured
- one webhook arrived
- one operator feels confident

Mark inbound green only if the required evidence below is present and every critical approver question can be answered clearly.

## 3. Signoff Header

```text
Inbound Cutover Signoff Form

Date:
Cutover window start time:
Cutover window end time:
Provider used: Mailgun / SendGrid / Other
Environment:
Webhook URL:
Signoff owner:
Founder decision owner:
CTO decision owner:
COO/operator evidence recorder:
Final signoff result: GREEN / NOT GREEN
```

## 4. Required Approver Questions

For each question, mark exactly one:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

### Q1. Was the domain pointed at the intended inbound provider?
Evidence required:
- MX output
- provider active/verified state

Approver mark:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

Evidence note:

Rollback trigger if failed:
- do not sign off
- pause or rollback per EMA-112

---

### Q2. Was the provider forwarding to the exact intended webhook URL?
Evidence required:
- active route/host proof showing the exact webhook URL

Approver mark:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

Evidence note:

Rollback trigger if failed:
- do not sign off
- correct route or rollback if live traffic is exposed

---

### Q3. Did the backend receive the live inbound test?
Evidence required:
- webhook receipt log excerpt

Approver mark:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

Evidence note:

Rollback trigger if failed:
- do not sign off
- treat as transport failure, switch to manual intake if live mail may arrive

---

### Q4. Did the happy-path message persist correctly and exactly once?
Evidence required:
- persistence proof for the test message
- no duplicate persistence for the same test

Approver mark:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

Evidence note:

Rollback trigger if failed:
- do not sign off
- switch to manual intake immediately if accepted mail is not trustworthy

---

### Q5. Did at least one negative-path test fail visibly rather than silently?
Evidence required:
- explicit unknown-recipient or malformed-input result

Approver mark:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

Evidence note:

Rollback trigger if failed:
- do not sign off
- hold cutover until failure handling is explicit

---

### Q6. Did the message make it into routing?
Evidence required:
- `routing.payload_built` / `routing.dispatched` or equivalent downstream trace

Approver mark:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

Evidence note:

Rollback trigger if failed:
- do not sign off
- switch to manual intake if messages disappear after persistence

---

### Q7. Did the first valid inbound message create a routed task or equivalent downstream success?
Evidence required:
- task record, queue entry, route decision, or downstream execution proof

Approver mark:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

Evidence note:

Rollback trigger if failed:
- do not sign off
- switch to manual intake, and rollback if live path remains unsafe

---

### Q8. Are we signing off on a healthy final state?
Evidence required:
- rollback unused, or rollback used and final healthy state re-proven end to end
- timestamps for cutover, test, persistence, routing, and outcome

Approver mark:
- [ ] PASS
- [ ] FAIL
- [ ] MISSING EVIDENCE

Evidence note:

Rollback trigger if failed:
- do not sign off
- continue in recovery mode, not green state

## 5. Must-Have Evidence Attachment List

Attach or reference all of these before a green decision:
- [ ] MX/provider proof
- [ ] active provider route/host proof
- [ ] webhook receipt log excerpt
- [ ] happy-path test identifier/reference
- [ ] persistence proof
- [ ] negative-path proof
- [ ] routing handoff proof
- [ ] first routed task or equivalent downstream proof
- [ ] rollback status note
- [ ] timestamp set / timeline note

## 6. Nice-to-Have Evidence Attachment List

Optional but recommended:
- [ ] provider delivery event screenshot
- [ ] provider message id
- [ ] correlation id
- [ ] attachment or HTML handling proof
- [ ] reply/thread handling proof
- [ ] replay pack reference if used
- [ ] short post-cutover observation note

## 7. Missing Evidence Notes

Use this section for anything not captured cleanly in the moment.

```text
Missing evidence item:
Why it is missing:
Temporary workaround used:
Why signoff should still proceed or be held:
Owner to resolve:
```

## 8. Rollback / Hold-Signoff Triggers

If any of the following are true, final signoff must be **NOT GREEN**:
- no persistence proof after accepted webhook
- no visible negative-path evidence
- no routing handoff evidence
- no first routed task evidence
- unresolved silent-loss risk
- duplicate processing is present or unexplained
- timestamps are missing or too ambiguous to reconstruct the sequence
- rollback occurred and healthy state was not re-proven afterward

## 9. Final Decision Block

```text
Final decision:
- [ ] GREEN
- [ ] NOT GREEN

Reason for decision:

If GREEN, what specifically proved the system healthy end to end?

If NOT GREEN, which gate or evidence item blocked signoff?

Required next action:
- [ ] continue verification
- [ ] pause cutover
- [ ] switch to manual intake
- [ ] full rollback

Decision owner:
Timestamp:
```

## 10. Fast Green Standard

A **GREEN** decision is allowed only when all are true:
- all eight approver questions are marked PASS
- all must-have evidence items are present
- no unresolved rollback trigger remains active
- the team can explain the end-to-end path without guesswork

If any one of those is false, the answer is **NOT GREEN**.

## 11. References During Use

Use these only if a section fails or becomes ambiguous:
- **EMA-119** for the live execution sequence
- **EMA-106** for the formal verification gates
- **EMA-126** for detailed evidence expectations
- **EMA-112** for continue/pause/manual/rollback decisions
- **EMA-97** for incident triage and recovery

## 12. Definition of Done

EMA-133 is complete when the team has a concrete, fillable signoff form that can be used during the live inbound cutover window to declare **GREEN** or **NOT GREEN** based on evidence instead of intuition.