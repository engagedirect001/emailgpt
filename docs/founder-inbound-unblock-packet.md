# Founder Inbound Unblock Packet
*Created: 2026-05-03*
*Issue: EMA-91*

## Objective
Reduce the inbound email blocker to the smallest founder action set possible so EMA-53 can move the moment access is available.

---

## 1. Founder Decision / Access Needed

### Required founder actions
1. Confirm access to DNS for `emailgpt.io`
2. Confirm access to the chosen inbound provider account
3. Approve the alpha inbound path if not already decided

### Recommended alpha inbound path
Use a **managed inbound provider with webhook delivery**, not self-hosted mail.

Recommended provider order:
1. Resend-style inbound/webhook route
2. Mailgun-style inbound route
3. SES inbound only if already provisioned and familiar

Reason: fastest route to testable inbound mail with the least operational overhead.

---

## 2. Exact Accounts / Access Required

### DNS access
- Registrar or DNS host for `emailgpt.io`
- Ability to add/update:
  - MX records
  - TXT verification records
  - CNAME verification records if provider requires them
  - SPF-related TXT update if required

### Provider access
- Login to the selected inbound provider account
- Ability to:
  - create inbound route/domain
  - add verification records
  - set webhook destination
  - inspect inbound event logs

---

## 3. Ordered Cutover Steps

1. Confirm provider choice
2. Create inbound domain configuration in provider
3. Copy required verification records
4. Add verification TXT/CNAME records in DNS
5. Add provider MX records in DNS
6. Add SPF adjustment only if required
7. Set webhook destination to EmailGPT inbound endpoint
8. Wait for DNS verification/propagation
9. Send test mail to `test@emailgpt.io`
10. Confirm webhook receipt in EmailGPT pipeline
11. Confirm body parsing, attachments metadata, and failure fallback
12. Mark EMA-53 unblocked only after successful end-to-end test

---

## 4. DNS Record Checklist

Exact values depend on provider, but founder should expect these classes of records:

- **MX**: route inbound mail to provider
- **TXT**: domain verification
- **CNAME**: provider verification/tracking if required
- **TXT SPF update**: only if provider explicitly requires sender alignment changes for the alpha path

Rule: no speculative record changes beyond provider-issued values.

---

## 5. Webhook Contract Team Already Needs Ready

The team should be ready to accept:
- sender
- recipient
- subject
- text body
- html body
- attachment metadata
- provider event id
- timestamp

Founder does not need to design this, only unblock access.

---

## 6. Fastest Fallback if Access Stalls

If provider/DNS access is delayed:
1. Use a founder-controlled forwarding inbox temporarily
2. Forward inbound requests into a manual intake path
3. Use this only for first alpha tasks, not as steady-state architecture

This preserves learning while the permanent inbound path is completed.

---

## 7. Minimal Founder Ask

If we compress this to one founder task list, it is:
1. Pick or confirm the managed inbound provider
2. Provide DNS access or apply the exact provider-issued records
3. Provide provider account access or create the inbound route
4. Approve webhook cutover and test execution

That is the full unblock. Discovery and test prep remain team-owned.

---

## 8. Success Condition

EMA-53 is no longer blocked when:
- provider is configured
- DNS records are live
- webhook receives a real inbound test
- EmailGPT pipeline parses and records the message successfully
