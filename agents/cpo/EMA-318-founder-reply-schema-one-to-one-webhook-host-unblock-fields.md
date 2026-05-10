# Founder Reply Schema That Maps One-to-One into Webhook-Host Unblock Fields

**Issue:** EMA-318  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-311-smallest-founder-response-object-for-webhook-host-ambiguity.md`, `agents/cpo/EMA-305-founder-answer-payload-for-ema-214-and-ema-53.md`

---

## 1. Purpose

This document defines a strict but simple founder reply schema that maps one-to-one into the webhook-host unblock fields needed for EMA-214.

Unlike the smaller ambiguity-closing object, this version is optimized for direct field transfer.
Each founder answer key should correspond to one downstream unblock field without translation or renaming.

---

## 2. One-to-One Founder Reply Schema

```ts
interface FounderWebhookHostUnblockReply {
  publicBaseUrl: string;
  webhookPath: string;
  fullWebhookUrl: string;
  confirmationStatus: 'confirmed' | 'pending' | 'blocked';
  operatorOfRecordRole: string;
  operatorOfRecordName?: string;
  blockingNotes?: string[];
}
```

---

## 3. Required vs Optional Fields

### Required
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `confirmationStatus`
- `operatorOfRecordRole`

### Optional
- `operatorOfRecordName`
- `blockingNotes`

---

## 4. Field-by-Field Mapping

| Founder reply field | Required | Acceptable format | Updates issue |
|---|---|---|---|
| `publicBaseUrl` | yes | full `https://` base URL, no path | EMA-214 |
| `webhookPath` | yes | leading slash path only | EMA-214 |
| `fullWebhookUrl` | yes | full HTTPS URL equal to `publicBaseUrl + webhookPath` | EMA-214 |
| `confirmationStatus` | yes | `confirmed` / `pending` / `blocked` | EMA-214 |
| `operatorOfRecordRole` | yes | short role string like `founder`, `cto`, `ops` | EMA-214 and launch coordination |
| `operatorOfRecordName` | no | short name string | EMA-214 and launch coordination |
| `blockingNotes` | no | short string array | EMA-214, and only useful to EMA-53 if host ambiguity is still blocking cutover |

---

## 5. Why This Is One-to-One

This schema is one-to-one because:
- each founder key matches a single downstream field name
- no derived renaming is required after the reply is received
- the values can be pasted directly into the EMA-214 unblock record
- only `fullWebhookUrl` requires validation against the other two values, not reinterpretation

---

## 6. Example Founder Reply

```json
{
  "publicBaseUrl": "https://api.emailgpt.io",
  "webhookPath": "/api/inbound/mailgun",
  "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun",
  "confirmationStatus": "confirmed",
  "operatorOfRecordRole": "founder",
  "operatorOfRecordName": "Anand",
  "blockingNotes": []
}
```

---

## 7. Copy-Ready Founder Prompt

```text
Please reply in this exact format so we can copy it directly into the webhook-host unblock fields:

{
  "publicBaseUrl": "https://...",
  "webhookPath": "/...",
  "fullWebhookUrl": "https://.../...",
  "confirmationStatus": "confirmed | pending | blocked",
  "operatorOfRecordRole": "founder | cto | ops | ...",
  "operatorOfRecordName": "optional",
  "blockingNotes": ["optional note"]
}
```

---

## 8. Downstream Update Shape for EMA-214

The founder reply can be transferred directly as:

```ts
{
  publicBaseUrl,
  webhookPath,
  fullWebhookUrl,
  confirmationStatus,
  operatorOfRecordRole,
  operatorOfRecordName,
  blockingNotes
}
```

This should answer:
- what exact HTTPS base URL should be used
- what exact webhook path should be used
- what exact full webhook URL Mailgun should hit
- whether the answer is final enough to unblock work
- who owns the answer if follow-up is needed

---

## 9. Effect on EMA-53

This schema is not designed to fully update EMA-53.
Its relationship to EMA-53 is secondary.

### What it can help with
- cutover owner clarity
- blocker wording when host ambiguity is preventing domain setup completion

### What it does not cover
- DNS owner
- provider owner
- provider name
- evidence items

So the schema maps one-to-one into webhook-host unblock fields, not the full domain setup record.

---

## 10. Validation Rules

A founder reply should be accepted only if:
- `publicBaseUrl` starts with `https://`
- `webhookPath` starts with `/`
- `fullWebhookUrl` exactly equals `publicBaseUrl + webhookPath`
- `confirmationStatus` is one of `confirmed`, `pending`, `blocked`
- `operatorOfRecordRole` is non-empty
- `blockingNotes` is present when `confirmationStatus` is `pending` or `blocked`

---

## 11. Acceptance Criteria for This Deliverable

- [ ] Founder reply keys map one-to-one into downstream webhook-host unblock fields
- [ ] Required vs optional values are explicit
- [ ] Example founder reply is copy-paste friendly
- [ ] EMA-214 mapping is exact and direct
- [ ] EMA-53 effect is clearly described as limited

---

## 12. Bottom Line

If the founder replies in this schema, the webhook-host unblock fields can be filled in directly, field for field.

That is the cleanest path to closing EMA-214 without another round of interpretation.