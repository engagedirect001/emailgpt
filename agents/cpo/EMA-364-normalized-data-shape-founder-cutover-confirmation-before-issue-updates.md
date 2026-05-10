# Normalized Data Shape for Founder Cutover Confirmation Before Issue Updates

**Issue:** EMA-364  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-324-canonical-founder-cutover-answer-bundle-for-paperclip.md`, `agents/cpo/EMA-358-canonical-field-map-founder-reply-to-ema-214-and-ema-53.md`

---

## 1. Purpose

This document defines the normalized data shape the operator should derive from the founder reply before updating EMA-214 and EMA-53.

This is the intermediate object.
It sits between:
- the raw founder reply
- the issue-specific update payloads

Its job is to make validation, reuse, and downstream issue updates consistent.

---

## 2. Normalized Data Shape

```ts
interface NormalizedFounderCutoverConfirmation {
  endpoint: {
    publicHttpsHost?: string;
    publicBaseUrl: string;
    webhookPath: string;
    fullWebhookUrl: string;
  };

  provider: {
    inboundProviderName?: string;
  };

  ownership: {
    dnsOwnerRole: string;
    dnsOwnerName?: string;
    dnsProvider?: string;

    providerOwnerRole: string;
    providerOwnerName?: string;

    operatorOfRecordRole: string;
    operatorOfRecordName?: string;
  };

  readiness: {
    confirmationStatus: 'confirmed' | 'pending' | 'blocked';
    blockingNotes?: string[];
  };

  evidence?: Array<{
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

## 3. Why This Shape Is Normalized

This shape is normalized because it groups the founder answer by operational use instead of by raw input order:
- `endpoint` answers where the live webhook should point
- `provider` identifies the inbound provider context
- `ownership` answers who owns DNS, provider setup, and cutover authority
- `readiness` answers whether operators should proceed or hold
- `evidence` preserves proof without scattering it across issue comments

This reduces repeated interpretation when the same founder answer is used for multiple issue updates.

---

## 4. Required Fields

The normalized object requires these fields before it can be considered actionable:
- `endpoint.publicBaseUrl`
- `endpoint.webhookPath`
- `endpoint.fullWebhookUrl`
- `ownership.dnsOwnerRole`
- `ownership.providerOwnerRole`
- `ownership.operatorOfRecordRole`
- `readiness.confirmationStatus`

These are the minimum fields needed to support direct downstream updates.

---

## 5. Optional Fields

Optional but useful fields:
- `endpoint.publicHttpsHost`
- `provider.inboundProviderName`
- `ownership.dnsOwnerName`
- `ownership.dnsProvider`
- `ownership.providerOwnerName`
- `ownership.operatorOfRecordName`
- `readiness.blockingNotes`
- `evidence`

Optional fields should be preserved when present, but never invented if absent.

---

## 6. Validation Rules

### Endpoint validation
- `endpoint.publicBaseUrl` must start with `https://`
- `endpoint.webhookPath` must start with `/`
- `endpoint.fullWebhookUrl` must exactly equal `endpoint.publicBaseUrl + endpoint.webhookPath`
- `endpoint.publicHttpsHost`, if present, must be hostname-only

### Ownership validation
- `ownership.dnsOwnerRole` must be a non-empty string
- `ownership.providerOwnerRole` must be a non-empty string
- `ownership.operatorOfRecordRole` must be a non-empty string
- owner name fields, if present, should be short plain-text labels rather than long notes

### Readiness validation
- `readiness.confirmationStatus` must be `confirmed`, `pending`, or `blocked`
- `readiness.blockingNotes` should be present when `confirmationStatus` is not `confirmed`
- `readiness.blockingNotes` should be an array of concise blocker statements

### Evidence validation
- each evidence item must include `field`, `type`, and `label`
- `value` is optional

---

## 7. Exact Downstream Use

### EMA-214 should receive
```ts
{
  publicHttpsHost: normalized.endpoint.publicHttpsHost,
  publicBaseUrl: normalized.endpoint.publicBaseUrl,
  webhookPath: normalized.endpoint.webhookPath,
  fullWebhookUrl: normalized.endpoint.fullWebhookUrl,
  operatorOfRecordRole: normalized.ownership.operatorOfRecordRole,
  operatorOfRecordName: normalized.ownership.operatorOfRecordName,
  confirmationStatus: normalized.readiness.confirmationStatus,
  blockingNotes: normalized.readiness.blockingNotes,
  evidenceItems: normalized.evidence
}
```

### EMA-53 should receive
```ts
{
  inboundProviderName: normalized.provider.inboundProviderName,
  dnsOwnerRole: normalized.ownership.dnsOwnerRole,
  dnsOwnerName: normalized.ownership.dnsOwnerName,
  dnsProvider: normalized.ownership.dnsProvider,
  providerOwnerRole: normalized.ownership.providerOwnerRole,
  providerOwnerName: normalized.ownership.providerOwnerName,
  operatorOfRecordRole: normalized.ownership.operatorOfRecordRole,
  operatorOfRecordName: normalized.ownership.operatorOfRecordName,
  confirmationStatus: normalized.readiness.confirmationStatus,
  blockingNotes: normalized.readiness.blockingNotes,
  evidenceItems: normalized.evidence
}
```

---

## 8. Transformation Rule from Raw Founder Reply

Operators should transform the raw founder reply into this normalized object before any issue update.

That means:
1. validate the raw reply
2. map fields into the normalized shape
3. only then derive the EMA-214 subset and EMA-53 subset

This avoids copying partially validated raw input directly into issue comments.

---

## 9. Example Normalized Object

```json
{
  "endpoint": {
    "publicHttpsHost": "api.emailgpt.io",
    "publicBaseUrl": "https://api.emailgpt.io",
    "webhookPath": "/api/inbound/mailgun",
    "fullWebhookUrl": "https://api.emailgpt.io/api/inbound/mailgun"
  },
  "provider": {
    "inboundProviderName": "Mailgun"
  },
  "ownership": {
    "dnsOwnerRole": "founder",
    "dnsOwnerName": "Anand",
    "dnsProvider": "Cloudflare",
    "providerOwnerRole": "founder",
    "providerOwnerName": "Anand",
    "operatorOfRecordRole": "founder",
    "operatorOfRecordName": "Anand"
  },
  "readiness": {
    "confirmationStatus": "confirmed",
    "blockingNotes": []
  },
  "evidence": [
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

## 10. Operator Rules

1. Do not update EMA-214 or EMA-53 directly from raw founder text.
2. Normalize first, then derive issue-specific subsets.
3. Preserve the same `confirmationStatus` and `blockingNotes` across both issue updates.
4. If a required field fails validation, keep the downstream issue blocked and state the exact missing or invalid field.
5. Omit optional fields when absent, rather than filling with guessed values.

---

## 11. Acceptance Criteria for This Deliverable

- [ ] Normalized intermediate shape is explicit
- [ ] Required and optional fields are explicit
- [ ] Validation rules are explicit
- [ ] Exact downstream use for EMA-214 and EMA-53 is explicit
- [ ] Example normalized object is included
- [ ] Operator workflow is low-ambiguity

---

## 12. Bottom Line

The founder reply should first become one normalized cutover-confirmation object.

That normalized object is the clean handoff point between founder input and exact EMA-214 / EMA-53 issue updates.