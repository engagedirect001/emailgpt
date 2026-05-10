# Final Founder Answer Payload for Webhook Host and Cutover Ownership

**Issue:** EMA-334  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-330-final-minimal-founder-answer-format-public-host-plus-cutover-ownership.md`, `agents/cpo/EMA-324-canonical-founder-cutover-answer-bundle-for-paperclip.md`

---

## 1. Purpose

This document defines the final compact founder answer payload needed to resolve:
- the public webhook host target
- DNS ownership
- provider ownership
- cutover ownership

It is broader than the minimal public-host-only format, but leaner than the full canonical operator bundle.
Its job is to give one founder reply that can update EMA-214 directly and carry enough ownership detail to materially update EMA-53.

---

## 2. Final Compact Payload

```ts
interface FounderWebhookHostAndOwnershipPayload {
  publicBaseUrl: string;
  webhookPath: string;
  fullWebhookUrl: string;

  dnsOwnerRole: string;
  dnsOwnerName?: string;

  providerOwnerRole: string;
  providerOwnerName?: string;

  operatorOfRecordRole: string;
  operatorOfRecordName?: string;

  confirmationStatus: 'confirmed' | 'pending' | 'blocked';
  blockingNotes?: string[];
}
```

---

## 3. Exact Field Labels

Use these exact labels in the founder reply:
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `dnsOwnerRole`
- `dnsOwnerName`
- `providerOwnerRole`
- `providerOwnerName`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

---

## 4. Why These Are the Minimum Fields

### Host fields
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`

These close the live webhook target ambiguity for EMA-214.

### Ownership fields
- `dnsOwnerRole`
- `providerOwnerRole`
- `operatorOfRecordRole`

These identify who can make DNS changes, who can configure the provider, and who owns launch-day cutover.
That is the minimum useful ownership set for EMA-53.

### Optional name fields
- `dnsOwnerName`
- `providerOwnerName`
- `operatorOfRecordName`

These improve execution clarity when the founder can name the person directly.

### Readiness fields
- `confirmationStatus`
- `blockingNotes`

These tell operators whether the answer is actionable or still blocked.

---

## 5. Example Filled Founder Reply

```json
{
  "publicBaseUrl": "https://api.emailgpt.io",
  "webhookPath": "/api/inbound/mailgun",
  "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun",
  "dnsOwnerRole": "founder",
  "dnsOwnerName": "Anand",
  "providerOwnerRole": "founder",
  "providerOwnerName": "Anand",
  "operatorOfRecordRole": "founder",
  "operatorOfRecordName": "Anand",
  "confirmationStatus": "confirmed",
  "blockingNotes": []
}
```

---

## 6. Direct Mapping to EMA-214

Use these fields directly in EMA-214:
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

### EMA-214 copy-ready shape

```ts
{
  publicBaseUrl,
  webhookPath,
  fullWebhookUrl,
  operatorOfRecordRole,
  operatorOfRecordName,
  confirmationStatus,
  blockingNotes
}
```

---

## 7. Direct Mapping to EMA-53

Use these fields directly in EMA-53:
- `dnsOwnerRole`
- `dnsOwnerName`
- `providerOwnerRole`
- `providerOwnerName`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

### EMA-53 copy-ready shape

```ts
{
  dnsOwnerRole,
  dnsOwnerName,
  providerOwnerRole,
  providerOwnerName,
  operatorOfRecordRole,
  operatorOfRecordName,
  confirmationStatus,
  blockingNotes
}
```

---

## 8. Founder-Facing Copy-Paste Prompt

```text
Please reply in this exact format so we can update the webhook host and ownership fields directly:

{
  "publicBaseUrl": "https://...",
  "webhookPath": "/...",
  "fullWebhookUrl": "https://.../...",
  "dnsOwnerRole": "...",
  "dnsOwnerName": "optional",
  "providerOwnerRole": "...",
  "providerOwnerName": "optional",
  "operatorOfRecordRole": "...",
  "operatorOfRecordName": "optional",
  "confirmationStatus": "confirmed | pending | blocked",
  "blockingNotes": ["optional note"]
}
```

---

## 9. Validation Rules

Accept the founder reply only if:
- `publicBaseUrl` starts with `https://`
- `webhookPath` starts with `/`
- `fullWebhookUrl` exactly equals `publicBaseUrl + webhookPath`
- `dnsOwnerRole`, `providerOwnerRole`, and `operatorOfRecordRole` are non-empty
- `confirmationStatus` is `confirmed`, `pending`, or `blocked`
- `blockingNotes` is present when `confirmationStatus` is not `confirmed`

---

## 10. Acceptance Criteria for This Deliverable

- [ ] Payload is smaller than the canonical founder bundle
- [ ] Payload covers webhook host plus DNS/provider/operator ownership
- [ ] Exact field labels are explicit
- [ ] Example reply is copy-paste friendly
- [ ] EMA-214 and EMA-53 mappings are direct

---

## 11. Bottom Line

If the founder answers in this format, the team gets the live webhook target plus the minimum ownership answers needed to move both blocked issues forward.

That makes it the final compact founder payload for webhook host and cutover ownership.