# Final Handoff Template from EMA-214 Confirmation into EMA-53 Execution

**Issue:** EMA-351  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-345-exact-ema-214-issue-comment-template-after-founder-host-confirmation.md`, `agents/cpo/EMA-340-exact-paperclip-update-payload-on-founder-host-confirmation.md`

---

## 1. Purpose

This document defines the exact handoff template that moves the team from confirmed EMA-214 webhook host details into EMA-53 execution without ambiguity.

It is the bridge between:
- the host confirmation record in EMA-214
- the execution work that must begin in EMA-53

The goal is to make the next operator step obvious and immediate.

---

## 2. Exact Handoff Template

```md
EMA-214 host confirmation is now ready to drive EMA-53 execution.

**Confirmed webhook target:** `{{fullWebhookUrl}}`
**Public base URL:** `{{publicBaseUrl}}`
**Webhook path:** `{{webhookPath}}`

**DNS owner role:** `{{dnsOwnerRole}}`
**DNS owner name:** `{{dnsOwnerName}}`
**Provider owner role:** `{{providerOwnerRole}}`
**Provider owner name:** `{{providerOwnerName}}`
**Cutover owner role:** `{{operatorOfRecordRole}}`
**Cutover owner name:** `{{operatorOfRecordName}}`
**Status:** `{{confirmationStatus}}`
**Blocking notes:** {{blockingNotes}}

**First EMA-53 execution step:**
Confirm or apply the Mailgun domain/inbound setup using the confirmed webhook target above, with DNS and provider changes owned by the roles named here.
```

---

## 3. Copy-Paste Placeholder Version

```md
EMA-214 host confirmation is now ready to drive EMA-53 execution.

**Confirmed webhook target:** `https://.../...`
**Public base URL:** `https://...`
**Webhook path:** `/...`

**DNS owner role:** `...`
**DNS owner name:** `...`
**Provider owner role:** `...`
**Provider owner name:** `...`
**Cutover owner role:** `...`
**Cutover owner name:** `...`
**Status:** `confirmed | pending | blocked`
**Blocking notes:** none or short blocker list

**First EMA-53 execution step:**
Confirm or apply the Mailgun domain/inbound setup using the confirmed webhook target above, with DNS and provider changes owned by the roles named here.
```

---

## 4. Example Filled Handoff

```md
EMA-214 host confirmation is now ready to drive EMA-53 execution.

**Confirmed webhook target:** `https://api.emailgpt.io/api/inbound/mailgun`
**Public base URL:** `https://api.emailgpt.io`
**Webhook path:** `/api/inbound/mailgun`

**DNS owner role:** `founder`
**DNS owner name:** `Anand`
**Provider owner role:** `founder`
**Provider owner name:** `Anand`
**Cutover owner role:** `founder`
**Cutover owner name:** `Anand`
**Status:** `confirmed`
**Blocking notes:** none

**First EMA-53 execution step:**
Confirm or apply the Mailgun domain/inbound setup using the confirmed webhook target above, with DNS and provider changes owned by the roles named here.
```

---

## 5. Why This Handoff Works

This template ensures EMA-53 starts with:
- the exact target URL already confirmed in EMA-214
- named DNS and provider owners
- named cutover owner
- explicit current status and blockers
- one first execution step instead of a vague next phase

That prevents the common failure mode where host confirmation exists but ownership and execution still stall.

---

## 6. First Execution Step, Interpreted Precisely

The first execution step for EMA-53 should be read as:
1. verify the provider is Mailgun or confirm the intended provider
2. ensure the receiving domain setup points at the confirmed webhook target
3. route DNS and provider changes to the named owners
4. continue only if status is `confirmed`, otherwise escalate the blocker

---

## 7. When to Use This Template

Use this immediately after:
- EMA-214 has the confirmed live webhook target comment
- the founder reply has named DNS, provider, and cutover ownership

Do not use it before the host target is confirmed, because then the handoff would still be speculative.

---

## 8. Acceptance Criteria for This Deliverable

- [ ] Handoff template is explicit and copy-paste friendly
- [ ] Final URL is carried forward clearly
- [ ] Ownership confirmations are included
- [ ] First EMA-53 execution step is explicit
- [ ] Handoff removes ambiguity between confirmation and execution

---

## 9. Bottom Line

Once EMA-214 host confirmation exists, the team should not pause to reinterpret it.

This handoff template carries the confirmed URL, the owners, and the first execution step directly into EMA-53 so execution can start without another translation pass.