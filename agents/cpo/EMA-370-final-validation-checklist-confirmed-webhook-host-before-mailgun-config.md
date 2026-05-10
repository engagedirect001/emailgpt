# Final Validation Checklist for Confirmed Webhook Host Before Mailgun Config

**Issue:** EMA-370  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-364-normalized-data-shape-founder-cutover-confirmation-before-issue-updates.md`, `agents/cpo/EMA-340-exact-paperclip-update-payload-on-founder-host-confirmation.md`

---

## 1. Purpose

This document defines the final validation checklist an operator should run after a webhook host is claimed, but before advancing Mailgun configuration.

Its goal is to stop premature configuration against a bad, partial, or unconfirmed target.

This is the final go/no-go checklist between:
- founder confirmation
- Mailgun configuration work

---

## 2. Checklist Scope

Use this checklist only after the founder reply has already been normalized into the intermediate cutover-confirmation object.

The checklist covers five validation areas:
1. URL format
2. public reachability readiness
3. DNS relevance
4. owner confirmation
5. exact downstream update targets

If any required check fails, do not advance Mailgun configuration.

---

## 3. Final Validation Checklist

| Check area | Validation question | Pass criteria | If failed |
|---|---|---|---|
| URL format | Is `publicBaseUrl` valid? | starts with `https://` and does not include the webhook path | keep blocked, request corrected base URL |
| URL format | Is `webhookPath` valid? | starts with `/` and is path-only | keep blocked, request corrected webhook path |
| URL format | Is `fullWebhookUrl` valid? | exactly equals `publicBaseUrl + webhookPath` | keep blocked, request corrected full webhook URL |
| URL format | Is `publicHttpsHost` valid when present? | hostname-only, no scheme or path | strip or correct before downstream use |
| Public reachability readiness | Does the target represent a public HTTPS endpoint, not a local or internal-only address? | host is intended for public inbound webhook traffic | keep blocked until public target is confirmed |
| Public reachability readiness | Is the founder confirmation status actionable? | `confirmationStatus` is `confirmed` | if `pending` or `blocked`, do not advance Mailgun config |
| DNS relevance | Is the confirmed host relevant to the domain / subdomain that Mailgun will point at? | host clearly matches the intended inbound webhook destination | keep blocked until host/domain relationship is explicit |
| DNS relevance | If DNS ownership matters for the next step, is DNS ownership identified? | `dnsOwnerRole` present, `dnsOwnerName` helpful if available | keep blocked until DNS owner is identified |
| Owner confirmation | Is provider configuration ownership identified? | `providerOwnerRole` present | keep blocked until provider owner is identified |
| Owner confirmation | Is cutover authority identified? | `operatorOfRecordRole` present | keep blocked until cutover owner is identified |
| Owner confirmation | Are blocker notes present when status is not confirmed? | `blockingNotes` populated when status is `pending` or `blocked` | request blocker detail before continuing |
| Downstream update targets | Can EMA-214 be updated with the host-target subset? | required EMA-214 fields are valid and present | do not move to Mailgun config until EMA-214 subset is ready |
| Downstream update targets | Can EMA-53 be updated with the ownership subset? | required EMA-53 fields are valid and present | do not move to ownership-dependent Mailgun work until EMA-53 subset is ready |

---

## 4. Required Inputs for a Go Decision

The operator should require all of the following before proceeding:
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `dnsOwnerRole`
- `providerOwnerRole`
- `operatorOfRecordRole`
- `confirmationStatus`

The checklist should only produce a go decision when:
- all URL checks pass
- `confirmationStatus` is `confirmed`
- the host is clearly public-facing and relevant to the Mailgun target
- ownership fields are sufficient for the next operational step

---

## 5. Optional But Strengthening Inputs

These fields are optional, but strengthen confidence:
- `publicHttpsHost`
- `dnsOwnerName`
- `dnsProvider`
- `providerOwnerName`
- `operatorOfRecordName`
- `inboundProviderName`
- `evidence`

If present, they should be preserved in downstream updates.

---

## 6. Go / No-Go Rule

### Go
Advance toward Mailgun configuration only if:
- the webhook URL is internally consistent
- the endpoint is confirmed as a public HTTPS target
- the host is relevant to the Mailgun routing target
- owner fields identify who can execute DNS, provider, and cutover actions
- EMA-214 and EMA-53 can both be updated from the same normalized object

### No-Go
Do not advance Mailgun configuration if any of these are true:
- `fullWebhookUrl` does not match `publicBaseUrl + webhookPath`
- the host is local-only, internal-only, or otherwise not public-facing
- `confirmationStatus` is not `confirmed`
- DNS / provider / operator ownership is still ambiguous
- the update subsets for EMA-214 or EMA-53 cannot be produced cleanly

---

## 7. Exact Downstream Update Targets

### EMA-214 target fields
Use these after checklist pass:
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

### EMA-53 target fields
Use these after checklist pass:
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

## 8. Recommended Operator Sequence

1. Normalize the founder reply first.
2. Run this validation checklist.
3. If any required check fails, keep work blocked and name the failing field.
4. If the checklist passes, update EMA-214 first.
5. Then update EMA-53 with the ownership subset.
6. Only after that should the operator advance Mailgun configuration.

This preserves the intended order: host confirmation before provider execution.

---

## 9. Example Pass Case

A pass case looks like this:
- `publicBaseUrl = https://api.emailgpt.io`
- `webhookPath = /api/inbound/mailgun`
- `fullWebhookUrl = https://api.emailgpt.io/api/inbound/mailgun`
- `confirmationStatus = confirmed`
- `dnsOwnerRole`, `providerOwnerRole`, and `operatorOfRecordRole` are all present
- host is understood to be the public inbound endpoint Mailgun should use

Result:
- EMA-214 can be updated immediately
- EMA-53 can be updated immediately
- Mailgun configuration can proceed

---

## 10. Example Fail Cases

### Fail case A: URL mismatch
- `fullWebhookUrl` does not equal `publicBaseUrl + webhookPath`

Result:
- no Mailgun config
- request corrected endpoint fields

### Fail case B: Pending confirmation
- `confirmationStatus = pending`
- `blockingNotes = ["Founder has not confirmed final production host"]`

Result:
- no Mailgun config
- keep EMA-214 and EMA-53 blocked with that wording

### Fail case C: Ownership ambiguity
- provider owner missing

Result:
- no ownership-dependent provider step
- request provider owner clarification before proceeding

---

## 11. Acceptance Criteria for This Deliverable

- [ ] Checklist covers URL format, public reachability, DNS relevance, owner confirmation, and downstream update targets
- [ ] Each check has clear pass/fail criteria
- [ ] Go / no-go rule is explicit
- [ ] EMA-214 and EMA-53 targets are explicit
- [ ] Operator sequence is concrete and low-ambiguity

---

## 12. Bottom Line

A claimed webhook host is not enough by itself.

Before Mailgun configuration advances, the operator should run this final validation checklist, confirm the target is public and internally consistent, verify ownership, update EMA-214 first, then EMA-53, and only then proceed.