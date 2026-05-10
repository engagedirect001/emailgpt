# Exact Paperclip Update Payload Once Founder Confirms Webhook Host

**Issue:** EMA-340  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-334-final-founder-answer-payload-webhook-host-and-cutover-ownership.md`, `agents/cpo/EMA-324-canonical-founder-cutover-answer-bundle-for-paperclip.md`

---

## 1. Purpose

This document defines the exact compact payload an operator should paste into Paperclip once the founder has confirmed the public HTTPS webhook host and cutover owners.

It is not a founder questionnaire.
It is the operator-ready update packet to apply immediately after the founder reply exists.

---

## 2. Exact Operator Payload

```ts
interface PaperclipHostConfirmationUpdatePayload {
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

## 3. Example Payload to Paste into Paperclip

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

## 4. Update EMA-214 First

Update **EMA-214** first because the webhook host confirmation is its primary blocker.

### Fields to use in EMA-214
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

### EMA-214 comment/update payload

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

### Why EMA-214 goes first
Because once the founder confirms the live host, the team can immediately tighten the Mailgun target and reduce the highest ambiguity.

---

## 5. Update EMA-53 Second

Then update **EMA-53** with the ownership subset.

### Fields to use in EMA-53
- `dnsOwnerRole`
- `dnsOwnerName`
- `providerOwnerRole`
- `providerOwnerName`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

### EMA-53 comment/update payload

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

### Why EMA-53 goes second
Because domain and provider setup ownership becomes more actionable once the host target is explicit, but the core ambiguity cleared first is still EMA-214.

---

## 6. Recommended Operator Sequence

1. Verify the founder reply is internally consistent.
2. Paste the full compact payload into the working note or staging context.
3. Update EMA-214 first with the host-target subset.
4. Update EMA-53 second with the ownership subset.
5. Reuse the same `confirmationStatus` and `blockingNotes` wording in both places.

---

## 7. Validation Rules Before Pasting

Only use the payload if:
- `publicBaseUrl` starts with `https://`
- `webhookPath` starts with `/`
- `fullWebhookUrl` equals `publicBaseUrl + webhookPath`
- `dnsOwnerRole`, `providerOwnerRole`, and `operatorOfRecordRole` are present
- `confirmationStatus` is `confirmed`, `pending`, or `blocked`
- `blockingNotes` is present when status is not `confirmed`

---

## 8. Minimal Comment Wording Guidance

### For EMA-214
Lead with:
- confirmed live webhook target
- full URL
- cutover owner
- current status

### For EMA-53
Lead with:
- DNS owner
- provider owner
- cutover owner
- current status

This keeps the updates short and operational.

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Exact payload is explicit
- [ ] Example values are included
- [ ] EMA-214 update comes first and says why
- [ ] EMA-53 update comes second and says why
- [ ] Operator sequence is concrete and low-ambiguity

---

## 10. Bottom Line

Once the founder confirms the webhook host, operators should not improvise.
They should paste one compact payload, update EMA-214 first, then EMA-53 second, while preserving the same ownership and status wording across both issues.