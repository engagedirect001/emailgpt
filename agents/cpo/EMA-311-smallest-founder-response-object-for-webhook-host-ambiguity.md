# Smallest Founder Response Object for Closing Webhook-Host Ambiguity in One Reply

**Issue:** EMA-311  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-305-founder-answer-payload-for-ema-214-and-ema-53.md`, `agents/cpo/EMA-300-cutover-confirmation-schema.md`

---

## 1. Purpose

This document defines the smallest founder response object that can close the webhook-host ambiguity in one reply.

It is intentionally narrower than the broader cutover payload.
The job here is not to resolve every launch dependency.
The job is to get one unambiguous answer about the live webhook target, plus just enough ownership/status context to make the answer operational.

---

## 2. Smallest Valid Object

```ts
interface FounderWebhookHostReply {
  publicBaseUrl: string;
  webhookPath: string;
  fullWebhookUrl: string;
  status: 'confirmed' | 'pending' | 'blocked';
  operatorOfRecordRole: string;
  blockingNote?: string;
}
```

---

## 3. Why These Are the Minimum Keys

### `publicBaseUrl`
The founder must state the live HTTPS base URL.
This is the core value behind the webhook-host ambiguity.

**Example:** `https://api.emailgpt.io`

---

### `webhookPath`
The founder must state the exact path the provider should hit.
Without this, the host answer can still be incomplete.

**Example:** `/api/inbound/mailgun`

---

### `fullWebhookUrl`
This removes any composition ambiguity.
It should equal `publicBaseUrl + webhookPath`.

**Example:** `https://api.emailgpt.io/api/inbound/mailgun`

---

### `status`
This tells the team whether the answer is final enough to act on.

**Allowed values:** `confirmed`, `pending`, `blocked`

---

### `operatorOfRecordRole`
This identifies who owns the cutover answer if validation or follow-up is needed.

**Example:** `founder`, `cto`, `ops`

---

### `blockingNote`
Only required when status is `pending` or `blocked`.
This keeps uncertainty explicit instead of implied.

**Example:** `Need final deploy hostname from CTO before confirming.`

---

## 4. Founder-Facing Copy-Paste Template

```text
{
  "publicBaseUrl": "https://api.emailgpt.io",
  "webhookPath": "/api/inbound/mailgun",
  "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun",
  "status": "confirmed",
  "operatorOfRecordRole": "founder",
  "blockingNote": ""
}
```

---

## 5. Short Founder Prompt

```text
Please reply with the final HTTPS base URL, the exact webhook path, the full webhook URL, whether this is confirmed/pending/blocked, and who owns the cutover answer.
```

---

## 6. Downstream Effect on EMA-214

This object can update EMA-214 almost directly.

**Directly usable fields:**
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `status`
- `operatorOfRecordRole`
- `blockingNote`

**What it resolves:**
- the exact HTTPS target Mailgun should hit
- whether the target is final enough to use
- who owns the answer if the endpoint still needs confirmation

---

## 7. Downstream Effect on EMA-53

This object is not sufficient to fully close EMA-53, but it reduces its ambiguity.

**Useful carryover fields:**
- `status`
- `operatorOfRecordRole`
- `blockingNote`

**What it helps with:**
- cutover coordination
- launch-day ownership clarity
- explicit blocker wording if host confirmation is still unresolved

**What EMA-53 would still need later:**
- provider ownership
- DNS ownership
- provider name if not already known elsewhere

---

## 8. Minimum Validity Rule

The reply is valid only if:
- `publicBaseUrl` is a full HTTPS URL
- `webhookPath` is path-only and begins with `/`
- `fullWebhookUrl` exactly matches `publicBaseUrl + webhookPath`
- `status` is one of `confirmed`, `pending`, or `blocked`
- `operatorOfRecordRole` is present
- `blockingNote` is present when status is not `confirmed`

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Object is smaller than the EMA-305 founder payload
- [ ] It is enough to close the webhook-host ambiguity in one reply
- [ ] It is copy-paste friendly for a founder
- [ ] EMA-214 mapping is direct and obvious
- [ ] EMA-53 carryover effect is explicit but limited

---

## 10. Bottom Line

If the founder sends this one compact object, the webhook-host ambiguity should be closed in one reply.

That is enough to materially unblock EMA-214 and partially de-risk EMA-53 without asking for the full broader cutover packet.