# EMA-213 Inbound Cutover Inputs Handoff
*Created: 2026-05-03*
*Issue: EMA-213*

## Objective
Give EMA-53 the most concrete inbound cutover input set currently available, separating confirmed implementation facts from founder-owned confirmations still required for live execution.

---

## Confirmed implementation facts

### 1. Recommended first live provider
**Mailgun**

Reason:
- the backend already supports a dedicated Mailgun inbound path
- the local setup guide names **Mailgun (Recommended)** as option 1
- DNS and route instructions are already documented in concrete form

Source files:
- `/root/emailgpt-openclaw/backend/docs/INBOUND_EMAIL_SETUP.md`
- `/root/emailgpt-openclaw/backend/src/routes/inbound.ts`

### 2. Concrete webhook path for the first live cutover
**`/inbound/mailgun`**

This is the provider-specific path already implemented in the backend.

### 3. Concrete DNS shape expected for Mailgun
Provider-issued values should be used at execution time, but the implementation shape is already known:
- MX: `mxa.mailgun.org`
- MX: `mxb.mailgun.org`
- TXT SPF include for Mailgun
- any verification TXT/CNAME records Mailgun issues for the live domain setup

Rule:
- use the exact Mailgun-issued records during execution
- do not make speculative record edits beyond provider-issued values

### 4. Live test target after cutover
- send a test message to `test@emailgpt.io`
- verify webhook receipt
- verify payload normalization and message recording in the EmailGPT pipeline

---

## Still required to fully unblock EMA-53
These values are not yet explicit in the workspace and must be confirmed by the founder or the operator who holds access.

### A. DNS execution path for `emailgpt.io`
Need one of:
- direct founder access to the DNS host / registrar, or
- the name of the human operator who will apply DNS changes live

### B. Provider account execution path
Need one of:
- founder access to the Mailgun account for `emailgpt.io`, or
- the name of the human operator who will create the Mailgun domain and receiving route live

### C. Live public backend URL
Need the public HTTPS base URL that Mailgun should forward to.

Expected final webhook target format:
- `https://<public-backend-host>/inbound/mailgun`

The backend route is confirmed, but the externally reachable host is not yet explicit in the workspace.

---

## What EMA-53 can treat as pre-decided now
Unless the founder explicitly chooses otherwise, EMA-53 should proceed on the assumption that the first live inbound path is:
- **Provider:** Mailgun
- **Webhook path:** `/inbound/mailgun`
- **Cutover test:** `test@emailgpt.io`

---

## Exact remaining unblock ask
To start live provider setup and DNS execution immediately, the founder only needs to reply with:
1. who has DNS access for `emailgpt.io`
2. who has Mailgun access for the inbound setup
3. the public HTTPS backend URL to use for the Mailgun forward action
4. confirmation that Mailgun is approved for the first live cutover, if any doubt remains

---

## Recommended next action
Once the three missing confirmations above are supplied, EMA-53 should immediately:
1. create the Mailgun domain / receiving route
2. apply provider-issued DNS records
3. point Mailgun forward action to the public `/inbound/mailgun` URL
4. send a live inbound test to `test@emailgpt.io`
5. verify end-to-end receipt before declaring inbound green
