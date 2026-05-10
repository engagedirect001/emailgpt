# Minimum Founder Answer Payload for Direct EMA-214 and EMA-53 Updates

**Issue:** EMA-305  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-300-cutover-confirmation-schema.md`, `agents/cpo/EMA-294-launch-critical-founder-unblock-questionnaire.md`

---

## 1. Purpose

This document defines the minimum founder answer payload that should be collected once and then copied almost directly into EMA-214 and EMA-53.

The goal is to minimize translation work.
The payload should answer the exact infrastructure and ownership questions needed to update both blocked issues with one clean founder response.

---

## 2. Design Principle

The payload is intentionally narrower than a general launch questionnaire.
It should only collect fields that:
- unblock the live public HTTPS webhook target in EMA-214
- unblock domain and inbound setup ownership in EMA-53
- identify who can execute and verify the required changes
- make blocker vs confirmed state explicit

If a field does not clearly map into one of those issue updates, it should stay out of the minimum payload.

---

## 3. Minimum Founder Answer Payload

```ts
interface FounderCutoverAnswerPayload {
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

  evidenceItems: Array<{
    field: 'publicHttpsHost' | 'webhookPath' | 'dnsOwnership' | 'providerOwnership' | 'operatorOwnership';
    type: 'screenshot' | 'dashboard_link' | 'written_confirmation' | 'deployment_check' | 'other';
    label: string;
    value?: string;
  }>;
}
```

---

## 4. Required Field Definitions

## A. Endpoint target fields
These are the fields EMA-214 needs most directly.

### `publicHttpsHost`
**What it is:** hostname only  
**Example:** `api.emailgpt.io`

**Acceptable format:**
- valid hostname
- no protocol
- no path

**Unblocks:**
- EMA-214 primary host confirmation
- launch docs and environment target consistency

---

### `publicBaseUrl`
**What it is:** full HTTPS base URL  
**Example:** `https://api.emailgpt.io`

**Acceptable format:**
- must begin with `https://`
- no webhook path appended

**Unblocks:**
- EMA-214 exact live target wording
- downstream derivation of full webhook URL

---

### `webhookPath`
**What it is:** inbound webhook path only  
**Example:** `/api/inbound/mailgun`

**Acceptable format:**
- leading slash required
- path only, no domain

**Unblocks:**
- EMA-214 route confirmation
- provider-side endpoint configuration

---

### `fullWebhookUrl`
**What it is:** the fully composed provider target URL  
**Example:** `https://api.emailgpt.io/api/inbound/mailgun`

**Acceptable format:**
- full HTTPS URL
- should equal `publicBaseUrl + webhookPath`

**Unblocks:**
- copy-ready update text for EMA-214
- exact provider configuration target

---

## B. Provider and ownership fields
These are the fields EMA-53 needs most directly.

### `inboundProviderName`
**What it is:** provider used for inbound email/webhook handling  
**Example:** `Mailgun`

**Acceptable format:**
- provider name string

**Unblocks:**
- EMA-53 provider setup ownership context
- provider-specific domain and inbound configuration follow-through

---

### `dnsOwnerRole`
**What it is:** role that can change DNS records  
**Example:** `founder`, `cto`, `ops`

### `dnsOwnerName`
**What it is:** named owner if available  
**Example:** `Anand`

### `dnsProvider`
**What it is:** DNS control plane if known  
**Example:** `Cloudflare`

**Acceptable format:**
- short text values

**Unblocks:**
- EMA-53 DNS execution ownership
- who can make and verify domain record changes

---

### `providerOwnerRole`
**What it is:** role that can configure the inbound provider  
**Example:** `founder`, `cto`, `ops`

### `providerOwnerName`
**What it is:** named owner if available

**Unblocks:**
- EMA-53 provider configuration ownership
- who can update routing, domain verification, and webhook settings

---

### `operatorOfRecordRole`
**What it is:** role accountable for launch-day cutover execution

### `operatorOfRecordName`
**What it is:** named cutover owner if available

**Unblocks:**
- both EMA-214 and EMA-53 if coordination is required
- cutover accountability and escalation path

---

## C. Status and evidence fields
These keep the update usable, not speculative.

### `confirmationStatus`
**Allowed values:** `confirmed` | `pending` | `blocked`

**Unblocks:**
- whether the issue should move forward, stay pending, or stay blocked
- consistent wording across both issue updates

---

### `blockingNotes`
**What it is:** unresolved blockers if not confirmed

**Acceptable format:**
- short bullet-style strings

**Unblocks:**
- explicit blocker statements in EMA-214 and EMA-53
- named follow-up instead of vague uncertainty

---

### `evidenceItems`
**What it is:** lightweight proof supporting the claims

**Minimum expectation:**
- at least one evidence item for endpoint confirmation or ownership confirmation when possible

**Unblocks:**
- confidence that the payload is operationally real
- cleaner downstream issue updates without re-asking for proof later

---

## 5. Direct Mapping to EMA-214

**EMA-214 title:** Confirm live public HTTPS backend URL for inbound Mailgun webhook target

Use these payload fields directly:
- `publicHttpsHost`
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `confirmationStatus`
- relevant `blockingNotes`
- relevant `evidenceItems`
- `operatorOfRecordRole`
- `operatorOfRecordName`

### Recommended EMA-214 update shape

```ts
{
  publicHttpsHost,
  publicBaseUrl,
  webhookPath,
  fullWebhookUrl,
  operatorOfRecordRole,
  operatorOfRecordName,
  status: confirmationStatus,
  blockingNotes,
  evidenceItems
}
```

### EMA-214 update intent
This should answer:
- what exact HTTPS target should Mailgun hit
- whether that target is confirmed
- who owns the cutover if the target needs validation or change

---

## 6. Direct Mapping to EMA-53

**EMA-53 title:** BUILD: Set up emailgpt.io domain for inbound email receiving

Use these payload fields directly:
- `inboundProviderName`
- `dnsOwnerRole`
- `dnsOwnerName`
- `dnsProvider`
- `providerOwnerRole`
- `providerOwnerName`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- relevant `blockingNotes`
- relevant `evidenceItems`

### Recommended EMA-53 update shape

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
  status: confirmationStatus,
  blockingNotes,
  evidenceItems
}
```

### EMA-53 update intent
This should answer:
- which provider is in use
- who can edit DNS
- who can edit provider configuration
- who is accountable if setup needs coordination or escalation

---

## 7. Founder-Facing Plain-Language Payload Template

Ask the founder to respond in this format:

```text
Public HTTPS host:
Public base URL:
Webhook path:
Full webhook URL:

Inbound provider name:

DNS owner role:
DNS owner name:
DNS provider:

Provider owner role:
Provider owner name:

Operator of record role:
Operator of record name:

Confirmation status (confirmed / pending / blocked):
Blocking notes:

Evidence:
- field:
  type:
  label:
  value:
```

---

## 8. Compressed One-Message Founder Prompt

```text
Please send one answer that includes:
1. the final public HTTPS host
2. the full HTTPS base URL
3. the exact webhook path
4. the full webhook URL
5. the inbound provider name
6. who owns DNS changes
7. who owns provider configuration
8. who is the operator of record for cutover
9. whether this is confirmed, pending, or blocked
10. any blocker notes and lightweight evidence
```

---

## 9. Minimum Valid Payload Rule

The payload is minimally valid only if all of the following are present:
- `publicHttpsHost`
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `inboundProviderName`
- `dnsOwnerRole`
- `providerOwnerRole`
- `operatorOfRecordRole`
- `confirmationStatus`

If any of those are missing, the founder response is not copy-ready for both issue updates.

---

## 10. Acceptance Criteria for This Deliverable

- [ ] Payload is narrower than the broader founder questionnaire
- [ ] Every field has an acceptable format
- [ ] Every field maps directly into EMA-214, EMA-53, or both
- [ ] Founder can answer in one clean response
- [ ] Downstream translation work is minimal

---

## 11. Bottom Line

EMA-214 and EMA-53 do not need another broad discussion.
They need one compact founder payload that states the live endpoint, the provider, the owners, the status, and the proof.

If this payload is answered cleanly, both blocked issues can be updated with near-direct copy instead of interpretation.