# Canonical Field Map from Founder Reply into EMA-214 and EMA-53 Updates

**Issue:** EMA-358  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-334-final-founder-answer-payload-webhook-host-and-cutover-ownership.md`, `agents/cpo/EMA-324-canonical-founder-cutover-answer-bundle-for-paperclip.md`

---

## 1. Purpose

This document defines the canonical field map that turns the founder reply into exact EMA-214 and EMA-53 updates.

It is the translation table for operators.
Each row answers four questions:
- what source field the founder provides
- what normalized field the system should treat it as
- what validation note applies
- where that field should go downstream

---

## 2. Canonical Field Map

| Source field from founder reply | Normalized field | Validation note | Destination update |
|---|---|---|---|
| `publicBaseUrl` | `publicBaseUrl` | must start with `https://` and contain no appended webhook path | EMA-214 |
| `webhookPath` | `webhookPath` | must begin with `/` and be path-only | EMA-214 |
| `fullWebhookUrl` | `fullWebhookUrl` | must exactly equal `publicBaseUrl + webhookPath` | EMA-214 |
| `dnsOwnerRole` | `dnsOwnerRole` | required non-empty role string | EMA-53 |
| `dnsOwnerName` | `dnsOwnerName` | optional short owner name | EMA-53 |
| `providerOwnerRole` | `providerOwnerRole` | required non-empty role string | EMA-53 |
| `providerOwnerName` | `providerOwnerName` | optional short owner name | EMA-53 |
| `operatorOfRecordRole` | `operatorOfRecordRole` | required non-empty role string | EMA-214 and EMA-53 |
| `operatorOfRecordName` | `operatorOfRecordName` | optional short owner name | EMA-214 and EMA-53 |
| `confirmationStatus` | `confirmationStatus` | must be `confirmed`, `pending`, or `blocked` | EMA-214 and EMA-53 |
| `blockingNotes` | `blockingNotes` | required when status is not `confirmed`; short list | EMA-214 and EMA-53 |
| `publicHttpsHost` | `publicHttpsHost` | hostname only, optional in compact payload but useful when present | EMA-214 |
| `inboundProviderName` | `inboundProviderName` | provider string such as `Mailgun`; optional in compact payload, useful in broader bundle | EMA-53 |
| `dnsProvider` | `dnsProvider` | optional DNS system label such as `Cloudflare` | EMA-53 |
| `evidenceItems` | `evidenceItems` | optional structured proof references | EMA-214 and EMA-53 |

---

## 3. Minimum Compact Founder Reply Map

If the founder uses the compact payload, the minimum required fields are:
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `dnsOwnerRole`
- `providerOwnerRole`
- `operatorOfRecordRole`
- `confirmationStatus`

### Minimum compact mapping result

**EMA-214 receives:**
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

**EMA-53 receives:**
- `dnsOwnerRole`
- `dnsOwnerName`
- `providerOwnerRole`
- `providerOwnerName`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

---

## 4. Broader Canonical Bundle Map

If the founder uses the broader canonical bundle, operators may also map:
- `publicHttpsHost` → EMA-214
- `inboundProviderName` → EMA-53
- `dnsProvider` → EMA-53
- `evidenceItems` → EMA-214 and EMA-53

This means the compact payload is sufficient, while the broader bundle is richer.

---

## 5. Destination Shapes After Mapping

### EMA-214 normalized destination

```ts
{
  publicHttpsHost?,
  publicBaseUrl,
  webhookPath,
  fullWebhookUrl,
  operatorOfRecordRole,
  operatorOfRecordName?,
  confirmationStatus,
  blockingNotes?,
  evidenceItems?
}
```

### EMA-53 normalized destination

```ts
{
  inboundProviderName?,
  dnsOwnerRole,
  dnsOwnerName?,
  dnsProvider?,
  providerOwnerRole,
  providerOwnerName?,
  operatorOfRecordRole,
  operatorOfRecordName?,
  confirmationStatus,
  blockingNotes?,
  evidenceItems?
}
```

---

## 6. Operator Rules for Using the Map

1. Validate the founder reply before mapping any field.
2. Map EMA-214 fields first, because webhook-host confirmation is the first unblock.
3. Reuse the same `confirmationStatus` and `blockingNotes` in EMA-53.
4. Do not invent missing values. Omit optional fields if absent.
5. If validation fails, keep the destination blocked and state the specific field problem.

---

## 7. Example Mapping Walkthrough

### Founder reply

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

### Mapped EMA-214 update

```json
{
  "publicBaseUrl": "https://api.emailgpt.io",
  "webhookPath": "/api/inbound/mailgun",
  "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun",
  "operatorOfRecordRole": "founder",
  "operatorOfRecordName": "Anand",
  "confirmationStatus": "confirmed",
  "blockingNotes": []
}
```

### Mapped EMA-53 update

```json
{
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

## 8. Acceptance Criteria for This Deliverable

- [ ] Source field, normalized field, validation note, and destination are explicit
- [ ] Map covers compact founder payload and broader canonical bundle
- [ ] EMA-214 and EMA-53 destination shapes are shown clearly
- [ ] Mapping rules are operational and low-ambiguity
- [ ] Example mapping walkthrough is included

---

## 9. Bottom Line

The founder reply should not be reinterpreted from scratch every time.

This canonical field map gives operators one stable translation path from founder input into exact EMA-214 and EMA-53 updates.