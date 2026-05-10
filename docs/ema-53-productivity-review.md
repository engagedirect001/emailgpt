# EMA-53 Productivity Review, Inbound Domain Setup

## Verdict
EMA-53 should remain blocked for the actual MX / provider cutover, but it should not be treated as fully idle. The founder-dependent step is narrow. The team can complete meaningful prep work now so domain access becomes a short implementation event instead of a fresh project.

## What is founder-dependent
1. Access to DNS for `emailgpt.io`
2. Access to the chosen inbound provider account, if using a managed inbound service
3. Final approval of which inbound path to use for alpha

## What the team can complete now
1. Pick the simplest alpha path in advance
   - Recommended alpha path: managed inbound provider with webhook delivery, not self-hosted mail
   - Preferred order: Resend or Mailgun style inbound route, then SES inbound only if already available
2. Define the exact DNS record set required
   - MX
   - SPF adjustments if needed
   - verification TXT/CNAME records for provider
3. Define the webhook contract for inbound mail processing
   - sender
   - recipient
   - subject
   - text/html body
   - attachments metadata
   - provider event id
   - timestamp
4. Prepare a dry-run test checklist
   - send test to `test@emailgpt.io`
   - confirm webhook receipt
   - confirm payload normalization
   - confirm failed parse path
5. Prepare fallback plan if provider setup stalls
   - temporary founder-routed forwarding inbox
   - manual relay into intake pipeline for first alpha tasks

## Smallest next step
Convert EMA-53 from "blocked infrastructure task" into:
- one founder access unblock
- one prewritten implementation checklist
- one pre-agreed provider choice

The fastest path is: choose managed inbound webhook provider first, write the exact DNS + webhook checklist now, then founder only needs to execute the access step and apply records.

## Unblock checklist when founder access is available
1. Confirm provider choice
2. Create inbound domain/provider config
3. Add verification records
4. Add MX records
5. Point inbound route to EmailGPT webhook
6. Send test email to `test@emailgpt.io`
7. Verify payload enters intake pipeline
8. Verify attachment handling and malformed-email fallback
9. Mark EMA-53 unblocked only after successful webhook receipt

## Recommendation
Keep EMA-53 blocked, but split the narrative:
- **Blocked item:** domain/provider access and DNS change
- **Actionable team work:** provider decision, DNS checklist, webhook contract, test script

This reduces time-to-unblock and prevents the issue from staying "blocked" in a way that hides real preparatory progress.