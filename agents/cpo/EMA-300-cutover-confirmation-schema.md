# Minimum Cutover Confirmation Schema for Host, DNS, Provider, and Operator Ownership

**Issue:** EMA-300  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-288-founder-decision-packet-for-inbound-cutover-and-launch.md`, `agents/cpo/EMA-294-launch-critical-founder-unblock-questionnaire.md`

---

## 1. Purpose

This document defines the minimum founder-side cutover confirmation schema needed to unblock inbound launch dependencies, especially EMA-214 and EMA-53.

It is intentionally narrow.
The goal is to confirm the handful of infrastructure and ownership facts the team must know before inbound cutover can be treated as real.

---

## 2. What This Schema Must Confirm

The schema is sufficient if it can confirm all of the following:
- the public HTTPS host to use for inbound/webhook traffic
- the webhook path expected to receive provider traffic
- who owns DNS changes
- who owns the email/inbound provider configuration
- who is the operator of record for launch-day cutover
- whether each item is confirmed, pending, or blocked
- what evidence supports each confirmation

---

## 3. Minimum Confirmation Areas

Use one record with these confirmation sections:

1. **Public host confirmation**  
2. **Webhook path confirmation**  
3. **DNS ownership confirmation**  
4. **Provider ownership confirmation**  
5. **Operator-of-record confirmation**  
6. **Status and evidence**

---

## 4. Required Fields by Section

## A. Public host confirmation
This confirms the live public HTTPS host the provider should call.

**Required fields:**
- `publicHttpsHost`
- `publicBaseUrl`
- `hostConfirmed`

**Field notes:**
- `publicHttpsHost` should be hostname only, for example `api.emailgpt.io`
- `publicBaseUrl` should be full base URL, for example `https://api.emailgpt.io`
- `hostConfirmed` should reflect whether this is final for cutover

---

## B. Webhook path confirmation
This confirms the exact inbound webhook path expected for provider traffic.

**Required fields:**
- `webhookPath`
- `fullWebhookUrl`
- `webhookPathConfirmed`

**Field notes:**
- `webhookPath` should be path only, for example `/api/inbound/mailgun`
- `fullWebhookUrl` should be derived full URL using the public base URL
- keep this field explicit so DNS and app path confusion do not get mixed together

---

## C. DNS ownership confirmation
This confirms who can actually edit DNS for the required domain records.

**Required fields:**
- `dnsOwnerRole`
- `dnsOwnerName`
- `dnsProvider`
- `dnsOwnershipConfirmed`

**Field notes:**
- `dnsOwnerRole` can be founder, CTO, contractor, ops, etc.
- `dnsProvider` should name the actual DNS system if known

---

## D. Provider ownership confirmation
This confirms who can configure the mail/inbound provider itself.

**Required fields:**
- `providerName`
- `providerOwnerRole`
- `providerOwnerName`
- `providerOwnershipConfirmed`

**Field notes:**
- provider examples include Mailgun, Postmark, SendGrid, etc.
- if provider and DNS owner differ, that distinction must remain explicit

---

## E. Operator-of-record confirmation
This confirms who is the operational owner for cutover execution.

**Required fields:**
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `operatorOwnershipConfirmed`

**Field notes:**
- this is the person or role accountable on cutover day
- this may be different from DNS owner and provider owner

---

## F. Status and evidence
This confirms readiness state and supporting proof.

**Required fields:**
- `overallStatus`
- `blockingNotes`
- `evidenceItems`

**Field notes:**
- `overallStatus` should be one of `confirmed`, `pending`, `blocked`
- `blockingNotes` should explain what remains unresolved if not confirmed
- `evidenceItems` should be lightweight proof, not a full audit archive

Examples of evidence:
- screenshot of provider settings
- DNS dashboard confirmation
- deployment URL confirmation
- written confirmation from owner in chat or doc

---

## 5. Recommended Schema

```ts
interface CutoverConfirmationSchema {
  packetId: string;
  createdAt: string;
  updatedAt: string;

  publicHttpsHost: string;
  publicBaseUrl: string;
  hostConfirmed: boolean;

  webhookPath: string;
  fullWebhookUrl: string;
  webhookPathConfirmed: boolean;

  dnsOwnerRole: string;
  dnsOwnerName?: string;
  dnsProvider?: string;
  dnsOwnershipConfirmed: boolean;

  providerName: string;
  providerOwnerRole: string;
  providerOwnerName?: string;
  providerOwnershipConfirmed: boolean;

  operatorOfRecordRole: string;
  operatorOfRecordName?: string;
  operatorOwnershipConfirmed: boolean;

  overallStatus: 'confirmed' | 'pending' | 'blocked';
  blockingNotes?: string[];

  evidenceItems: Array<{
    type: 'screenshot' | 'dashboard_link' | 'written_confirmation' | 'deployment_check' | 'other';
    label: string;
    value?: string;
    owner?: string;
  }>;
}
```

---

## 6. Minimum Completion Rule

A cutover confirmation record should only be treated as **confirmed** when all of the following are true:
- `hostConfirmed = true`
- `webhookPathConfirmed = true`
- `dnsOwnershipConfirmed = true`
- `providerOwnershipConfirmed = true`
- `operatorOwnershipConfirmed = true`
- `overallStatus = confirmed`

If any one of those is false, the record should remain `pending` or `blocked`.

---

## 7. Status Semantics

### `confirmed`
Use when the value is final enough to execute cutover against and an owner plus evidence exists.

### `pending`
Use when the answer is likely known soon but has not been explicitly confirmed yet.

### `blocked`
Use when the team cannot proceed because the value or owner is unknown, unavailable, or disputed.

This distinction matters because alpha teams often confuse “we think it’s X” with “X is confirmed and owned.”

---

## 8. Minimum Founder-Facing Form

If the founder is answering directly, use this compressed form:

```text
1. What is the final public HTTPS host for inbound cutover?
2. What is the exact webhook path the provider should hit?
3. Who owns DNS changes for the domain?
4. Which provider are we using for inbound, and who owns that provider configuration?
5. Who is the operator of record for launch-day cutover?
6. For each of the above, is it confirmed, pending, or blocked?
7. What evidence or proof supports each confirmation?
```

---

## 9. What This Unblocks Downstream

| Confirmed item | Downstream unblock |
|---|---|
| Public host | live webhook target, environment config, launch docs |
| Webhook path | provider configuration, endpoint verification |
| DNS owner | who can make record changes and verify them |
| Provider owner | who can configure inbound provider settings |
| Operator of record | launch-day accountability and cutover execution |
| Status and evidence | readiness confidence and blocker tracking |

---

## 10. CTO / COO / Founder Notes

### CTO uses this for
- final environment target confirmation
- endpoint wiring
- unblock tracking for EMA-214 and EMA-53

### COO uses this for
- ownership clarity
- launch-day cutover coordination
- blocker escalation

### Founder uses this for
- one-shot confirmation of infrastructure ownership and readiness
- reducing repeated questions across teams

---

## 11. Acceptance Criteria for This Deliverable

- [ ] Schema includes host, webhook path, DNS owner, provider owner, and operator of record
- [ ] Status semantics are explicit
- [ ] Evidence requirements are lightweight but real
- [ ] Schema is implementation-ready and unambiguous
- [ ] Downstream unblock mapping is explicit

---

## 12. Bottom Line

Before inbound cutover, the team does not just need technical values.
It needs confirmed values, named owners, and lightweight proof.

If the host, webhook path, DNS owner, provider owner, and operator of record are all explicit in one confirmation record, launch-critical cutover ambiguity drops sharply.
