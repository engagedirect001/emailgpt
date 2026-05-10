# Exact EMA-214 Issue-Comment Template After Founder Host Confirmation

**Issue:** EMA-345  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-340-exact-paperclip-update-payload-on-founder-host-confirmation.md`, `agents/cpo/EMA-334-final-founder-answer-payload-webhook-host-and-cutover-ownership.md`

---

## 1. Purpose

This document defines the exact issue-comment template an operator should post into **EMA-214** the moment the founder confirms the public HTTPS webhook host and cutover ownership details.

This is the ready-to-post comment template, not the broader payload spec.
Its job is to reduce operator hesitation and make the EMA-214 update immediate and consistent.

---

## 2. Exact EMA-214 Comment Template

```md
Founder confirmed the live webhook target and cutover owner.

**Public base URL:** `{{publicBaseUrl}}`
**Webhook path:** `{{webhookPath}}`
**Full webhook URL:** `{{fullWebhookUrl}}`
**Cutover owner role:** `{{operatorOfRecordRole}}`
**Cutover owner name:** `{{operatorOfRecordName}}`
**Status:** `{{confirmationStatus}}`
**Blocking notes:** {{blockingNotes}}

**Immediate handoff for EMA-53:**
- DNS owner role: `{{dnsOwnerRole}}`
- DNS owner name: `{{dnsOwnerName}}`
- Provider owner role: `{{providerOwnerRole}}`
- Provider owner name: `{{providerOwnerName}}`
```

---

## 3. Copy-Paste Version with Empty Placeholders

```md
Founder confirmed the live webhook target and cutover owner.

**Public base URL:** `https://...`
**Webhook path:** `/...`
**Full webhook URL:** `https://.../...`
**Cutover owner role:** `...`
**Cutover owner name:** `...`
**Status:** `confirmed | pending | blocked`
**Blocking notes:** none or short blocker list

**Immediate handoff for EMA-53:**
- DNS owner role: `...`
- DNS owner name: `...`
- Provider owner role: `...`
- Provider owner name: `...`
```

---

## 4. Example Filled Comment

```md
Founder confirmed the live webhook target and cutover owner.

**Public base URL:** `https://api.emailgpt.io`
**Webhook path:** `/api/inbound/mailgun`
**Full webhook URL:** `https://api.emailgpt.io/api/inbound/mailgun`
**Cutover owner role:** `founder`
**Cutover owner name:** `Anand`
**Status:** `confirmed`
**Blocking notes:** none

**Immediate handoff for EMA-53:**
- DNS owner role: `founder`
- DNS owner name: `Anand`
- Provider owner role: `founder`
- Provider owner name: `Anand`
```

---

## 5. Field Formatting Rules

### `publicBaseUrl`
- full HTTPS URL
- no path appended

### `webhookPath`
- leading slash required
- path only

### `fullWebhookUrl`
- full HTTPS URL
- must equal `publicBaseUrl + webhookPath`

### `confirmationStatus`
- one of `confirmed`, `pending`, `blocked`

### `blockingNotes`
- use `none` if confirmed
- otherwise use a short blocker summary

---

## 6. Why This Comment Structure Works

This template does three things at once:
1. updates EMA-214 with the exact host target
2. records cutover ownership in the same comment
3. hands off the ownership subset needed for EMA-53 without forcing the operator to rewrite it later

That keeps the first issue update compact while still helping the second issue move immediately after.

---

## 7. Posting Guidance

### Post this into EMA-214 first
Because EMA-214 is blocked specifically on the live public HTTPS webhook target.

### Then use the handoff lines for EMA-53
The last four lines should be reused to update EMA-53 ownership notes next.

---

## 8. Acceptance Criteria for This Deliverable

- [ ] Exact EMA-214 issue-comment template is explicit
- [ ] Placeholder version is copy-paste friendly
- [ ] Filled example is included
- [ ] Final URL formatting is explicit
- [ ] EMA-53 handoff note is embedded in the comment

---

## 9. Bottom Line

Once the founder confirms the host, operators should be able to paste one comment into EMA-214 immediately.

This template makes that update fast, consistent, and ready to hand off into EMA-53 next.