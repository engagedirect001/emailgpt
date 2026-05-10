# Canonical Blocked-State Payload for EMA-214 and EMA-53 While Founder Confirmation Is Still Missing

**Issue:** EMA-398  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-390-minimum-state-bundle-to-resume-ema-214-after-cto-context-compaction.md`, `agents/cpo/EMA-385-exact-gating-matrix-ema-53-readiness-vs-full-founder-ownership-confirmation.md`

---

## 1. Purpose

This document defines the canonical blocked-state payload that should remain attached to **EMA-214** and **EMA-53** while founder confirmation is still missing.

Its job is consistency.
Both issues should express the same blocker state in a structured way, while preserving each issue's specific unresolved fields and reopen condition.

---

## 2. Canonical Blocked-State Schema

```ts
interface CanonicalBlockedStatePayload {
  issueIdentifier: 'EMA-214' | 'EMA-53';

  blockerStatement: string;

  unresolvedFields: string[];

  nextActionOwner: {
    role: string;
    name?: string;
  };

  nextAction: string;

  reopenCondition: string;
}
```

---

## 3. Shared Blocker Statement

Use this shared blocker statement across both issues:

```text
Founder confirmation is still missing for the final public webhook target and/or the ownership fields required to advance the next operational step.
```

If issue-specific wording is needed, keep the same meaning but tailor the field reference.

---

## 4. Canonical EMA-214 Blocked-State Payload

```json
{
  "issueIdentifier": "EMA-214",
  "blockerStatement": "Founder confirmation is still missing for the final live public HTTPS webhook target and cutover operator-of-record details.",
  "unresolvedFields": [
    "publicBaseUrl",
    "webhookPath",
    "fullWebhookUrl",
    "operatorOfRecordRole",
    "operatorOfRecordName",
    "confirmationStatus",
    "blockingNotes"
  ],
  "nextActionOwner": {
    "role": "founder"
  },
  "nextAction": "Provide the final production webhook target fields and operator-of-record confirmation in the canonical founder-confirmation payload.",
  "reopenCondition": "Reopen or advance EMA-214 once founder confirmation provides a valid https base URL, webhook path, full webhook URL, operator-of-record role, and confirmation status."
}
```

### Why this is the EMA-214 blocked payload
EMA-214 is blocked on host-target confirmation itself.
So its unresolved fields center on:
- endpoint correctness
- operator-of-record confirmation
- explicit status / blocker wording

---

## 5. Canonical EMA-53 Blocked-State Payload

```json
{
  "issueIdentifier": "EMA-53",
  "blockerStatement": "Founder confirmation is still missing for the ownership fields required to move EMA-53 from blocked state into preparation or execution readiness.",
  "unresolvedFields": [
    "dnsOwnerRole",
    "dnsOwnerName",
    "providerOwnerRole",
    "providerOwnerName",
    "operatorOfRecordRole",
    "operatorOfRecordName",
    "confirmationStatus",
    "blockingNotes"
  ],
  "nextActionOwner": {
    "role": "founder"
  },
  "nextAction": "Provide the missing DNS, provider, and cutover ownership fields needed for the next real EMA-53 operational step.",
  "reopenCondition": "Reclassify EMA-53 once founder confirmation provides a valid confirmed host context plus the ownership field required for the next operational step."
}
```

### Why this is the EMA-53 blocked payload
EMA-53 may eventually move to yellow or green depending on host confirmation and ownership completeness.
But while founder confirmation is still missing, the blocked payload should foreground:
- ownership ambiguity
- unresolved readiness state
- exact owner needed for the next step

---

## 6. Exact Next Action Owner Rule

Default `nextActionOwner` should be:

```json
{
  "role": "founder"
}
```

If the founder has delegated a named responder, include the optional `name` field.

Do not substitute engineering, ops, or product as the owner of the unblock when the missing information is still founder-supplied confirmation.

---

## 7. Reopen Condition Rule

### EMA-214 reopen condition
EMA-214 should reopen or advance only when:
- `publicBaseUrl` is provided and valid
- `webhookPath` is provided and valid
- `fullWebhookUrl` equals `publicBaseUrl + webhookPath`
- `operatorOfRecordRole` is present
- `confirmationStatus` is explicit

### EMA-53 reopen condition
EMA-53 should reopen, reclassify, or advance only when:
- the confirmed host context is reliable enough to support prep
- the ownership field required for the next step is present
- `confirmationStatus` and `blockingNotes` are explicit enough to classify blocked vs yellow vs green

---

## 8. Copy-Paste Comment Form

### EMA-214 comment form
```md
**Blocked state**
- Blocker: Founder confirmation is still missing for the final live public HTTPS webhook target and cutover operator-of-record details.
- Unresolved fields: `publicBaseUrl`, `webhookPath`, `fullWebhookUrl`, `operatorOfRecordRole`, `operatorOfRecordName`, `confirmationStatus`, `blockingNotes`
- Next action owner: founder
- Next action: Provide the final production webhook target fields and operator-of-record confirmation in the canonical founder-confirmation payload.
- Reopen condition: Advance once the founder provides a valid base URL, webhook path, full webhook URL, operator-of-record role, and explicit confirmation status.
```

### EMA-53 comment form
```md
**Blocked state**
- Blocker: Founder confirmation is still missing for the ownership fields required to move EMA-53 from blocked state into preparation or execution readiness.
- Unresolved fields: `dnsOwnerRole`, `dnsOwnerName`, `providerOwnerRole`, `providerOwnerName`, `operatorOfRecordRole`, `operatorOfRecordName`, `confirmationStatus`, `blockingNotes`
- Next action owner: founder
- Next action: Provide the missing DNS, provider, and cutover ownership fields needed for the next real EMA-53 operational step.
- Reopen condition: Reclassify once founder confirmation provides the required ownership field for the next step and enough confirmed host context to support the target state.
```

---

## 9. Operator Rules

1. Use the blocked payload when founder confirmation is still missing, not merely delayed internally.
2. Keep unresolved fields explicit, never implied.
3. Keep the unblock owner pointed at the founder unless the founder has explicitly delegated it.
4. Use issue-specific unresolved fields, but keep the schema and wording pattern stable.
5. Replace the blocked payload only when real confirmation arrives, not when an assumption becomes tempting.

---

## 10. Acceptance Criteria for This Deliverable

- [ ] Blocked-state schema is explicit
- [ ] EMA-214 payload is explicit
- [ ] EMA-53 payload is explicit
- [ ] Unresolved fields differ appropriately by issue
- [ ] Next action owner and reopen condition are explicit
- [ ] Comment-form wording is reusable

---

## 11. Bottom Line

While founder confirmation is still missing, EMA-214 and EMA-53 should not drift into ad hoc blocker wording.

They should carry one canonical blocked-state payload pattern, with issue-specific unresolved fields, a founder-owned next action, and a precise reopen condition.