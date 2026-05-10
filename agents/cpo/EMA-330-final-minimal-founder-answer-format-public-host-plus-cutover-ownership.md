# Final Minimal Founder Answer Format for Public Host Plus Cutover Ownership

**Issue:** EMA-330  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-311-smallest-founder-response-object-for-webhook-host-ambiguity.md`, `agents/cpo/EMA-324-canonical-founder-cutover-answer-bundle-for-paperclip.md`

---

## 1. Purpose

This document defines the final minimal founder answer format needed to resolve two things in one reply:
- the public webhook host target
- the owner of launch-day cutover

It is intentionally smaller than the full canonical cutover bundle.
It should be the shortest format that still gives operators a usable answer for EMA-214 and a minimal ownership carryover for EMA-53.

---

## 2. Final Minimal Format

```ts
interface FounderPublicHostAndCutoverOwnerReply {
  publicBaseUrl: string;
  webhookPath: string;
  fullWebhookUrl: string;
  operatorOfRecordRole: string;
  operatorOfRecordName?: string;
  confirmationStatus: 'confirmed' | 'pending' | 'blocked';
  blockingNote?: string;
}
```

---

## 3. Exact Field Labels

Use these exact labels in the founder reply:
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNote`

---

## 4. Why These Are the Minimum Fields

### `publicBaseUrl`
Identifies the live HTTPS host environment.

### `webhookPath`
Identifies the exact route the provider should call.

### `fullWebhookUrl`
Removes composition ambiguity by stating the full target directly.

### `operatorOfRecordRole`
Names the accountable cutover owner role.

### `operatorOfRecordName`
Adds the named owner when available.

### `confirmationStatus`
Tells the team whether the answer is final enough to act on.

### `blockingNote`
Explains what is missing if the answer is not yet confirmed.

---

## 5. Example Filled Founder Reply

```json
{
  "publicBaseUrl": "https://api.emailgpt.io",
  "webhookPath": "/api/inbound/mailgun",
  "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun",
  "operatorOfRecordRole": "founder",
  "operatorOfRecordName": "Anand",
  "confirmationStatus": "confirmed",
  "blockingNote": ""
}
```

---

## 6. Direct Mapping to EMA-214

This format maps directly into EMA-214 using:
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNote`

### EMA-214 copy-ready shape

```ts
{
  publicBaseUrl,
  webhookPath,
  fullWebhookUrl,
  operatorOfRecordRole,
  operatorOfRecordName,
  confirmationStatus,
  blockingNote
}
```

This is enough to answer:
- what live URL Mailgun should hit
- who owns cutover if validation is needed
- whether the answer is ready to act on

---

## 7. Carryover Effect on EMA-53

This format does not fully update EMA-53.
It only carries over:
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNote`

This helps with:
- launch-day ownership clarity
- blocker wording if host uncertainty is still holding up domain/inbound work

It does not answer:
- provider name
- DNS owner
- provider owner

---

## 8. Founder-Facing Copy-Paste Prompt

```text
Please reply in this exact format so we can update the public host and cutover owner fields directly:

{
  "publicBaseUrl": "https://...",
  "webhookPath": "/...",
  "fullWebhookUrl": "https://.../...",
  "operatorOfRecordRole": "founder | cto | ops | ...",
  "operatorOfRecordName": "optional",
  "confirmationStatus": "confirmed | pending | blocked",
  "blockingNote": "optional"
}
```

---

## 9. Validation Rules

Accept the founder reply only if:
- `publicBaseUrl` starts with `https://`
- `webhookPath` starts with `/`
- `fullWebhookUrl` exactly equals `publicBaseUrl + webhookPath`
- `operatorOfRecordRole` is non-empty
- `confirmationStatus` is `confirmed`, `pending`, or `blocked`
- `blockingNote` is present when `confirmationStatus` is not `confirmed`

---

## 10. Acceptance Criteria for This Deliverable

- [ ] Format is smaller than the canonical founder bundle
- [ ] Exact field labels are explicit
- [ ] Example reply is copy-paste friendly
- [ ] EMA-214 mapping is direct
- [ ] EMA-53 carryover effect is explicit and limited

---

## 11. Bottom Line

If the founder answers in this final minimal format, the team gets the public webhook target and the cutover owner in one reply, without dragging in the broader cutover packet.

That is enough to directly tighten EMA-214 and partially support EMA-53 with the minimum possible founder burden.