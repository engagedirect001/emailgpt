# Exact Gating Matrix for EMA-53 Readiness Versus Full Founder Ownership Confirmation

**Issue:** EMA-385  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-378-decision-rule-confirmed-host-detail-enough-to-advance-ema-53-preparation.md`, `agents/cpo/EMA-370-final-validation-checklist-confirmed-webhook-host-before-mailgun-config.md`

---

## 1. Purpose

This document defines the exact gating matrix for **EMA-53 readiness** versus **full founder ownership confirmation**.

It answers a narrower operational question than the earlier rule:
- when EMA-53 is green
- when EMA-53 is yellow
- when EMA-53 is blocked

The goal is fast, repeatable operator classification.

---

## 2. Status Meanings

### Green
EMA-53 is ready for execution.
The confirmed host detail is valid, and the ownership needed for the next real operational step is present.

### Yellow
EMA-53 is ready for preparation only.
The confirmed host detail is valid enough to prepare work, but execution is still blocked because ownership confirmation is incomplete.

### Blocked
EMA-53 should not advance.
Either the host detail is not trustworthy yet, or the missing information blocks even safe preparation.

---

## 3. Exact Gating Matrix

| Host confirmation state | Ownership confirmation state | EMA-53 state | What may happen next |
|---|---|---|---|
| Host invalid, mismatched, local-only, or not confirmed | Any ownership state | **Blocked** | do not prepare or execute; request corrected host detail |
| Host valid and confirmed | DNS owner missing, but next step does not require DNS action yet | **Yellow** | prepare EMA-53 update, stage sequence, identify missing DNS owner |
| Host valid and confirmed | Provider owner missing, but next step does not require provider execution yet | **Yellow** | prepare EMA-53 update, stage provider steps, request provider owner |
| Host valid and confirmed | Operator of record missing, but no cutover decision is being executed yet | **Yellow** | prepare work, keep execution blocked pending cutover authority |
| Host valid and confirmed | One or more ownership fields missing, and the next step depends on one of them | **Yellow** | prep allowed only up to the boundary of the missing owner; no execution |
| Host valid and confirmed | All ownership needed for the next real step is present | **Green** | EMA-53 may proceed to execution |
| Host partly specified, ambiguous, or not clearly public-facing | Any ownership state | **Blocked** | no prep unlock; clarify public inbound target first |

---

## 4. Required Conditions by Color

### Blocked conditions
EMA-53 is **Blocked** if any of these are true:
- `publicBaseUrl` does not start with `https://`
- `webhookPath` does not start with `/`
- `fullWebhookUrl` does not equal `publicBaseUrl + webhookPath`
- `confirmationStatus` is not `confirmed`
- the host is not clearly public-facing
- the host is not clearly relevant to the Mailgun / inbound target EMA-53 is preparing around

Blocked means the host gate itself has not passed.

### Yellow conditions
EMA-53 is **Yellow** if all host checks pass, but one or more ownership fields needed for execution are still missing.

Typical Yellow patterns:
- URL confirmed, DNS owner missing
- URL confirmed, provider owner missing
- URL confirmed, cutover owner missing
- URL confirmed, names missing but role-level authority still enough only for prep, not execution

Yellow means:
- prep may proceed
- execution may not proceed

### Green conditions
EMA-53 is **Green** only if:
- all host checks pass
- `confirmationStatus = confirmed`
- the next operational step is known
- the ownership field required for that next step is present

Green does not require every imaginable owner detail for all future steps.
It requires the ownership needed for the **next real step**.

---

## 5. Exact Ownership Dependency Rules

### DNS-dependent step
If the next step requires DNS changes, then these are needed for **Green**:
- `dnsOwnerRole`
- optionally `dnsOwnerName` if needed for clarity, but role is the hard gate

Without `dnsOwnerRole`, EMA-53 stays **Yellow**.

### Provider-dependent step
If the next step requires Mailgun or provider configuration, then these are needed for **Green**:
- `providerOwnerRole`
- optionally `providerOwnerName` if needed for clarity, but role is the hard gate

Without `providerOwnerRole`, EMA-53 stays **Yellow**.

### Cutover-dependent step
If the next step requires launch authority or responsibility assignment, then these are needed for **Green**:
- `operatorOfRecordRole`
- optionally `operatorOfRecordName` if needed for clarity, but role is the hard gate

Without `operatorOfRecordRole`, EMA-53 stays **Yellow**.

---

## 6. Operator Decision Procedure

1. Validate the host fields first.
2. If host validation fails, classify EMA-53 as **Blocked**.
3. If host validation passes, identify the **next real operational step**.
4. Ask which ownership field that step depends on.
5. If that ownership field is missing, classify EMA-53 as **Yellow**.
6. If that ownership field is present, classify EMA-53 as **Green**.

This keeps the matrix tied to real execution order, not abstract completeness.

---

## 7. Examples

### Example A: Yellow because provider owner is missing
- host is valid and confirmed
- DNS owner exists
- provider owner missing
- next step is drafting and staging provider config, not executing it yet

Result: **Yellow**

Why: prep is safe, provider execution is not.

### Example B: Green because next step is DNS and DNS owner is present
- host is valid and confirmed
- DNS owner role present
- next step is DNS setup preparation moving directly into execution

Result: **Green**

Why: the owner needed for the next step is present.

### Example C: Blocked because host is not trustworthy
- `fullWebhookUrl` does not match base + path

Result: **Blocked**

Why: ownership detail is irrelevant until the host itself is reliable.

### Example D: Yellow because operator of record is missing
- host valid and confirmed
- provider owner present
- DNS owner present
- next step is still pre-cutover staging
- operator of record missing

Result: **Yellow**

Why: execution that depends on cutover authority remains blocked.

---

## 8. Reusable Output Wording

### Green wording
```text
EMA-53 is green.
Confirmed host detail is valid, and ownership required for the next operational step is present.
Execution may proceed.
```

### Yellow wording
```text
EMA-53 is yellow.
Confirmed host detail is sufficient for preparation, but execution remains blocked because ownership for the next operational step is still missing: [field].
```

### Blocked wording
```text
EMA-53 is blocked.
Host confirmation has not yet cleared the validation gate: [specific failing host field or ambiguity].
```

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Green, yellow, and blocked states are explicit
- [ ] Host gate versus ownership gate is explicit
- [ ] Matrix ties readiness to the next real operational step
- [ ] Examples show each color clearly
- [ ] Operator decision procedure is reusable

---

## 10. Bottom Line

Use this matrix to classify EMA-53:
- **Blocked** when the host itself is not validated
- **Yellow** when the host is validated but execution ownership is still incomplete
- **Green** when the host is validated and the ownership required for the next real step is present