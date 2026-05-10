# Decision Rule for When Confirmed Host Detail Is Enough to Advance EMA-53 Preparation

**Issue:** EMA-378  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-370-final-validation-checklist-confirmed-webhook-host-before-mailgun-config.md`, `agents/cpo/EMA-364-normalized-data-shape-founder-cutover-confirmation-before-issue-updates.md`

---

## 1. Purpose

This document defines the strict decision rule for when confirmed public HTTPS host detail is enough to advance **EMA-53 preparation**, versus when missing ownership detail should still block execution.

The key distinction is between:
- preparation work that becomes safe once the host is real and coherent
- execution work that still depends on ownership clarity

---

## 2. Core Rule

### Advance EMA-53 preparation if both are true
1. the webhook host detail is confirmed and internally valid
2. the remaining missing ownership detail does not prevent non-destructive preparation work

### Keep EMA-53 blocked from execution if either is true
1. the host detail is not yet confirmed or internally consistent
2. the missing ownership detail is required to perform the next real operational step

In short:
- **confirmed host detail can unlock preparation**
- **missing ownership detail still blocks execution**

---

## 3. Exact Gating Criteria

### Host detail is sufficient for EMA-53 preparation only if:
- `publicBaseUrl` starts with `https://`
- `webhookPath` starts with `/`
- `fullWebhookUrl` exactly equals `publicBaseUrl + webhookPath`
- `confirmationStatus` is `confirmed`
- the host is clearly public-facing, not local-only or internal-only
- the host is clearly relevant to the inbound routing target EMA-53 is preparing around

If any of those fail, EMA-53 should not even move into preparation-ready mode.

### Ownership detail is sufficient for EMA-53 execution only if:
- `dnsOwnerRole` is present when DNS action may be needed
- `providerOwnerRole` is present when provider configuration may be needed
- `operatorOfRecordRole` is present when cutover authority matters

If those fields are missing, EMA-53 may prepare, but it must not execute the dependent step.

---

## 4. What Counts as Preparation vs Execution

### Preparation work that may proceed after confirmed host detail
Preparation means low-risk, non-destructive work such as:
- drafting the EMA-53 update payload
- staging the normalized ownership fields already known
- documenting the intended inbound host / path relationship
- preparing the sequence of DNS and provider tasks
- identifying which exact ownership field is still missing
- getting the issue ready for immediate execution once ownership is confirmed

### Execution work that remains blocked without ownership clarity
Execution means any step that depends on authority, access, or accountable ownership, such as:
- changing DNS records
- configuring Mailgun routes / webhook targets in a live account
- committing production provider settings
- assigning operational responsibility for cutover
- declaring the issue execution-ready when the necessary owner is still unknown

---

## 5. Strict Decision Rule Table

| Situation | EMA-53 preparation | EMA-53 execution |
|---|---|---|
| Host invalid or unconfirmed | blocked | blocked |
| Host confirmed, ownership complete | allowed | allowed |
| Host confirmed, DNS owner missing, no DNS action yet | allowed | blocked |
| Host confirmed, provider owner missing, provider step next | allowed | blocked |
| Host confirmed, operator of record missing, cutover decision not yet needed | allowed | blocked |
| Host confirmed, multiple ownership fields missing | limited prep allowed only if no operational action depends on them | blocked |

---

## 6. Exact Rule in Operator Language

Use this rule:

> If the founder-confirmed host is valid, public, and internally consistent, the operator may advance EMA-53 into preparation mode even if some ownership fields are still missing. However, EMA-53 must remain blocked for execution until the ownership field required for the next real operational step is present.

This is the canonical boundary.

---

## 7. Examples

### Example A: Enough to prepare, not enough to execute
```json
{
  "endpoint": {
    "publicBaseUrl": "https://api.emailgpt.io",
    "webhookPath": "/api/inbound/mailgun",
    "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun"
  },
  "ownership": {
    "dnsOwnerRole": "founder",
    "providerOwnerRole": "",
    "operatorOfRecordRole": "founder"
  },
  "readiness": {
    "confirmationStatus": "confirmed"
  }
}
```

Result:
- host detail is good enough to prepare EMA-53
- provider owner is still missing
- no provider-dependent execution step should proceed

### Example B: Not enough even for preparation
```json
{
  "endpoint": {
    "publicBaseUrl": "https://api.emailgpt.io",
    "webhookPath": "/api/inbound/mailgun",
    "fullWebhookUrl": "https://api.emailgpt.io/wrong-path"
  },
  "ownership": {
    "dnsOwnerRole": "founder",
    "providerOwnerRole": "founder",
    "operatorOfRecordRole": "founder"
  },
  "readiness": {
    "confirmationStatus": "confirmed"
  }
}
```

Result:
- host detail is internally inconsistent
- EMA-53 stays blocked
- no prep unlock because the host target itself is not trustworthy

### Example C: Enough for preparation and execution
```json
{
  "endpoint": {
    "publicBaseUrl": "https://api.emailgpt.io",
    "webhookPath": "/api/inbound/mailgun",
    "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun"
  },
  "ownership": {
    "dnsOwnerRole": "founder",
    "providerOwnerRole": "founder",
    "operatorOfRecordRole": "founder"
  },
  "readiness": {
    "confirmationStatus": "confirmed"
  }
}
```

Result:
- EMA-53 preparation allowed
- EMA-53 execution allowed

---

## 8. Exact Gating Output the Operator Should Use

After evaluation, the operator should classify EMA-53 into one of three states:

### State 1: blocked_on_host
Use when:
- host data is invalid
- host is not confirmed
- host is not clearly public-facing

### State 2: prep_ready_execution_blocked_on_ownership
Use when:
- host data is valid and confirmed
- preparation can proceed safely
- at least one required owner for the next real step is missing

### State 3: execution_ready
Use when:
- host data is valid and confirmed
- all ownership needed for the next real step is present

---

## 9. Recommended Comment Wording Pattern

### If prep is allowed but execution is blocked
Use wording like:

```text
Confirmed host detail is sufficient to advance EMA-53 preparation.
Execution remains blocked because the next operational step still requires confirmed ownership for: provider configuration.
Next unblock: confirm providerOwnerRole (and providerOwnerName if available).
```

### If fully execution-ready
Use wording like:

```text
Confirmed host detail is valid and sufficient for EMA-53 preparation and execution.
Required ownership for the next operational step is present.
EMA-53 can proceed to provider and domain setup execution.
```

---

## 10. Acceptance Criteria for This Deliverable

- [ ] Rule distinguishes preparation from execution clearly
- [ ] Host-validity gate is explicit
- [ ] Ownership-dependent execution gate is explicit
- [ ] Examples show prepare-only vs blocked vs fully ready states
- [ ] Output states are operational and reusable

---

## 11. Bottom Line

Confirmed host detail is enough to advance **EMA-53 preparation** once the target is valid, public, and confirmed.

But EMA-53 should remain blocked from **execution** until the ownership detail required for the next real operational step is present.