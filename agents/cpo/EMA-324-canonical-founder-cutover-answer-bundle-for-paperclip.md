# Canonical Founder Cutover Answer Bundle for Direct Paperclip Issue Updates

**Issue:** EMA-324  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-305-founder-answer-payload-for-ema-214-and-ema-53.md`, `agents/cpo/EMA-318-founder-reply-schema-one-to-one-webhook-host-unblock-fields.md`

---

## 1. Purpose

This document defines the canonical founder cutover answer bundle that operators can paste into Paperclip with minimal editing to update EMA-214 and EMA-53.

It is the highest-utility version of the earlier payload work:
- broader than the webhook-only reply
- stricter than a freeform founder memo
- optimized for direct operational use inside Paperclip issue updates

The goal is zero ambiguity and fast operator handling.

---

## 2. Canonical Bundle Schema

```ts
interface CanonicalFounderCutoverAnswerBundle {
  publicHttpsHost: string;
  publicBaseUrl: string;
  webhookPath: string;
  fullWebhookUrl: string;

  inboundProviderName: string;

  dnsOwnerRole: string;
  dnsOwnerName?: string;
  dnsProvider?: string;

  providerOwnerRole: string;
  providerOwnerName?: string;

  operatorOfRecordRole: string;
  operatorOfRecordName?: string;

  confirmationStatus: 'confirmed' | 'pending' | 'blocked';
  blockingNotes?: string[];

  evidenceItems?: Array<{
    field:
      | 'publicHttpsHost'
      | 'publicBaseUrl'
      | 'webhookPath'
      | 'fullWebhookUrl'
      | 'dnsOwnership'
      | 'providerOwnership'
      | 'operatorOwnership';
    type: 'screenshot' | 'dashboard_link' | 'written_confirmation' | 'deployment_check' | 'other';
    label: string;
    value?: string;
  }>;
}
```

---

## 3. Canonical Field List

### Endpoint fields
- `publicHttpsHost`
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`

### Provider and ownership fields
- `inboundProviderName`
- `dnsOwnerRole`
- `dnsOwnerName`
- `dnsProvider`
- `providerOwnerRole`
- `providerOwnerName`
- `operatorOfRecordRole`
- `operatorOfRecordName`

### Readiness fields
- `confirmationStatus`
- `blockingNotes`
- `evidenceItems`

---

## 4. Required vs Optional

### Required for the canonical bundle
- `publicHttpsHost`
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `inboundProviderName`
- `dnsOwnerRole`
- `providerOwnerRole`
- `operatorOfRecordRole`
- `confirmationStatus`

### Optional but recommended
- `dnsOwnerName`
- `dnsProvider`
- `providerOwnerName`
- `operatorOfRecordName`
- `blockingNotes`
- `evidenceItems`

This split keeps the bundle copy-ready even when some names or proof links are still being filled in.

---

## 5. Example Founder Bundle

```json
{
  "publicHttpsHost": "api.emailgpt.io",
  "publicBaseUrl": "https://api.emailgpt.io",
  "webhookPath": "/api/inbound/mailgun",
  "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun",
  "inboundProviderName": "Mailgun",
  "dnsOwnerRole": "founder",
  "dnsOwnerName": "Anand",
  "dnsProvider": "Cloudflare",
  "providerOwnerRole": "founder",
  "providerOwnerName": "Anand",
  "operatorOfRecordRole": "founder",
  "operatorOfRecordName": "Anand",
  "confirmationStatus": "confirmed",
  "blockingNotes": [],
  "evidenceItems": [
    {
      "field": "fullWebhookUrl",
      "type": "written_confirmation",
      "label": "Founder confirmed final live webhook target",
      "value": "Confirmed in founder reply"
    }
  ]
}
```

---

## 6. Direct Mapping into EMA-214

Use these fields directly in EMA-214:
- `publicHttpsHost`
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `confirmationStatus`
- `blockingNotes`
- `evidenceItems`
- `operatorOfRecordRole`
- `operatorOfRecordName`

### EMA-214 copy-ready shape

```ts
{
  publicHttpsHost,
  publicBaseUrl,
  webhookPath,
  fullWebhookUrl,
  confirmationStatus,
  operatorOfRecordRole,
  operatorOfRecordName,
  blockingNotes,
  evidenceItems
}
```

---

## 7. Direct Mapping into EMA-53

Use these fields directly in EMA-53:
- `inboundProviderName`
- `dnsOwnerRole`
- `dnsOwnerName`
- `dnsProvider`
- `providerOwnerRole`
- `providerOwnerName`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`
- `evidenceItems`

### EMA-53 copy-ready shape

```ts
{
  inboundProviderName,
  dnsOwnerRole,
  dnsOwnerName,
  dnsProvider,
  providerOwnerRole,
  providerOwnerName,
  operatorOfRecordRole,
  operatorOfRecordName,
  confirmationStatus,
  blockingNotes,
  evidenceItems
}
```

---

## 8. Paperclip Operator Use

Operators should be able to:
1. request this exact bundle from the founder
2. paste it into Paperclip
3. copy the EMA-214 subset into the webhook-host unblock issue
4. copy the EMA-53 subset into the domain/inbound setup issue
5. preserve the same status, blocker wording, and evidence references across both

This prevents drift between issue updates.

---

## 9. Founder-Facing Copy-Paste Prompt

```text
Please reply with this exact cutover bundle so we can update the blocked Paperclip issues directly:

{
  "publicHttpsHost": "...",
  "publicBaseUrl": "https://...",
  "webhookPath": "/...",
  "fullWebhookUrl": "https://.../...",
  "inboundProviderName": "...",
  "dnsOwnerRole": "...",
  "dnsOwnerName": "optional",
  "dnsProvider": "optional",
  "providerOwnerRole": "...",
  "providerOwnerName": "optional",
  "operatorOfRecordRole": "...",
  "operatorOfRecordName": "optional",
  "confirmationStatus": "confirmed | pending | blocked",
  "blockingNotes": ["optional note"],
  "evidenceItems": [
    {
      "field": "...",
      "type": "written_confirmation | screenshot | dashboard_link | deployment_check | other",
      "label": "...",
      "value": "optional"
    }
  ]
}
```

---

## 10. Validation Rules

Accept the bundle only if:
- `publicHttpsHost` is hostname-only
- `publicBaseUrl` starts with `https://`
- `webhookPath` starts with `/`
- `fullWebhookUrl` exactly equals `publicBaseUrl + webhookPath`
- `confirmationStatus` is `confirmed`, `pending`, or `blocked`
- `dnsOwnerRole`, `providerOwnerRole`, and `operatorOfRecordRole` are present
- `blockingNotes` is present when `confirmationStatus` is not `confirmed`

---

## 11. Why This Is Canonical

This is the canonical bundle because it is:
- broad enough to update both blocked issues
- strict enough for direct operator use
- stable enough to reuse across repeated founder follow-ups
- specific enough to reduce interpretation and reformatting work to near zero

---

## 12. Acceptance Criteria for This Deliverable

- [ ] Bundle updates both EMA-214 and EMA-53 directly
- [ ] Exact field names are explicit
- [ ] Required vs optional fields are explicit
- [ ] Example values are included
- [ ] Paperclip operator flow is clear
- [ ] Ambiguity is minimized across both issue updates

---

## 13. Bottom Line

This canonical founder cutover bundle is the cleanest single response format for direct Paperclip issue updates.

If the founder answers in this structure, operators can update EMA-214 and EMA-53 quickly, consistently, and with almost no translation work.