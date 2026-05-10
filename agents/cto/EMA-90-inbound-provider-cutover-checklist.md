# EMA-90: Inbound Email Provider Cutover Checklist and Dry-Run Test Plan

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Source Docs:** backend/docs/INBOUND_EMAIL_SETUP.md, EMA-53, EMA-79, EMA-65, EMA-33

## 1. Objective

Reduce EMA-53 to a founder-access execution task by staging the exact cutover checklist, dry-run validation sequence, rollback path, and observable success criteria for inbound email receiving.

## 2. Cutover Strategy

Preferred alpha path: **Mailgun inbound routes**.

Reason:
- already documented in backend setup notes
- direct webhook forwarding model fits the current backend
- simpler alpha cutover than SES
- clearer route-level inspection than a heavier custom mail pipeline

Fallback path: **SendGrid Inbound Parse** if Mailgun access is unavailable or blocked.

## 3. Split of Work

## 3.1 Pre-access prep, can be done now

These do not require founder-controlled DNS or provider login:
- finalize target webhook URLs
- confirm backend endpoints and expected request shape
- define verification and rollback steps
- define dry-run mail scenarios
- define operator success signals and failure thresholds
- prepare exact DNS/provider data entry checklist

## 3.2 Founder-dependent execution

These require founder-controlled access:
- DNS provider login for `emailgpt.io`
- Mailgun or SendGrid account access
- domain verification completion
- MX record cutover
- provider route or inbound-parse enablement
- production webhook URL entry

## 4. Decision Gate Before Execution

Before touching DNS or provider settings, confirm:
- chosen provider: `Mailgun` or `SendGrid`
- production backend base URL
- public TLS certificate is valid
- backend `/inbound/mailgun` or `/inbound/sendgrid` endpoint is reachable from the public internet
- backend database and logs are available during cutover window
- rollback owner is named

If any item above is unknown, do not start cutover.

## 5. Pre-Access Preparation Checklist

### 5.1 Backend readiness

- [ ] Confirm public webhook URL for Mailgun: `https://<api-host>/inbound/mailgun`
- [ ] Confirm public webhook URL for SendGrid: `https://<api-host>/inbound/sendgrid`
- [ ] Confirm TLS certificate is valid and trusted
- [ ] Confirm inbound endpoints return expected status codes for valid requests
- [ ] Confirm logs can be tailed live during the cutover window
- [ ] Confirm database writes for inbound email persistence succeed in the target environment
- [ ] Confirm a known agent or test recipient address exists for routing verification

### 5.2 Observability readiness

- [ ] Capture baseline application log access
- [ ] Capture baseline DB access for `inbound_emails` / related persistence checks
- [ ] Prepare a live verification checklist for: request arrival, email persistence, recipient match, webhook dispatch, and routing handoff
- [ ] If EMA-79 telemetry is not yet implemented, define temporary manual checks from logs and DB

### 5.3 Test fixture preparation

Prepare these exact dry-run test messages in advance:
1. plain-text happy path email
2. HTML email with plain-text fallback
3. email to a known registered recipient
4. email to an unknown recipient
5. email with attachment
6. reply in an existing thread with `In-Reply-To` headers
7. malformed or empty-body email

## 6. Founder-Dependent Cutover Checklist

## 6.1 Mailgun cutover checklist

### Domain and DNS
- [ ] Log into Mailgun
- [ ] Add domain `emailgpt.io`
- [ ] Record Mailgun-provided verification/DNS values
- [ ] Add Mailgun MX records for `emailgpt.io`
- [ ] Add SPF TXT record for Mailgun
- [ ] Add tracking CNAME only if needed for alpha
- [ ] Wait for DNS verification to turn green in Mailgun

### Inbound routing
- [ ] Create inbound route matching `.*@emailgpt.io`
- [ ] Forward to `https://<api-host>/inbound/mailgun`
- [ ] Set route to stop after forward
- [ ] Save route and verify it is active

### Backend secret/config
- [ ] Set or confirm `MAILGUN_API_KEY` and any webhook validation secret if required
- [ ] Verify backend environment values are loaded in the active deployment
- [ ] Confirm endpoint accessibility from the public internet

## 6.2 SendGrid fallback cutover checklist

### Domain and DNS
- [ ] Log into SendGrid
- [ ] Enable Inbound Parse for host `emailgpt.io`
- [ ] Set webhook URL `https://<api-host>/inbound/sendgrid`
- [ ] Add SendGrid MX record
- [ ] Complete domain verification if required

### Backend/config
- [ ] Confirm SendGrid endpoint is reachable publicly
- [ ] Confirm any trust assumptions for SendGrid inbound requests are documented
- [ ] Confirm logs and DB are ready before test traffic

## 7. Dry-Run Test Plan

The goal is to validate provider delivery, backend intake, persistence, and routing readiness without depending on live customer traffic.

## 7.1 Dry-run success criteria

A dry-run is successful only if all are true:
- test email is accepted by provider
- provider forwards to the correct webhook endpoint
- backend logs receipt of the inbound request
- email is persisted exactly once
- recipient resolution behaves as expected
- any agent webhook trigger or routing handoff step is observable
- no silent drop occurs

## 7.2 Test execution sequence

### Test 1: Provider to webhook connectivity
Send email to `test@emailgpt.io`.

Verify:
- provider marks message received/forwarded
- backend receives POST on expected endpoint
- no 4xx/5xx returned to provider

Success signal:
- request appears in application logs with provider source and recipient

### Test 2: Known recipient persistence
Send plain-text email to a registered test address.

Verify:
- `inbound_emails` record created
- sender and recipient normalized correctly
- subject/body stored correctly
- no duplicate rows created

Success signal:
- one new inbound record with correct metadata

### Test 3: Unknown recipient handling
Send email to an unregistered or intentionally unknown address.

Verify:
- request still arrives
- failure is explicit, not silent
- logs show recipient-not-found path
- no false success is reported

Success signal:
- known reject/error path with operator visibility

### Test 4: HTML and multipart handling
Send HTML email with plain-text alternative.

Verify:
- text fallback is present for downstream processing
- HTML presence is recorded if supported
- body extraction does not collapse to empty

Success signal:
- normalized text body available for routing handoff

### Test 5: Attachment handling
Send email with one small attachment.

Verify:
- attachment presence is logged or persisted as expected
- message still persists successfully
- route does not fail solely because attachment exists

Success signal:
- inbound persistence succeeds with attachment metadata

### Test 6: Thread/reply handling
Reply to a previously delivered test thread.

Verify:
- thread headers are preserved if available
- message is treated as a new inbound event with correct thread context

Success signal:
- reply can be correlated with prior thread metadata

### Test 7: Negative body test
Send nearly empty email or malformed content.

Verify:
- failure or fallback path is explicit
- no silent drop
- operator can identify why the email was unusable

Success signal:
- reject/fallback path observable in logs

## 7.3 Optional EMA-79 alignment checks

If EMA-79 fields/events are implemented before cutover, also verify:
- `correlationId` created
- `providerMessageId` captured
- `routing.payload_built` event emitted
- `routing.dispatched` or explicit fallback/reject event emitted

## 8. Verification Points During Cutover

At each step, verify the following before continuing:

### DNS verification point
- MX resolves to the intended provider
- provider domain shows verified/active

### Webhook verification point
- manual health check to webhook host succeeds
- provider test request does not receive transport/TLS failure

### Persistence verification point
- one inbound test email creates one persisted record
- retries do not create duplicate records for the same provider message

### Functional verification point
- known recipient path succeeds
- unknown recipient path fails visibly
- malformed input fails visibly

## 9. Observable Success Signals

Cutover is considered successful when all signals are present:
- `dig emailgpt.io MX` returns the intended provider values
- provider dashboard shows inbound route/parse active
- backend logs show inbound webhook hits from the provider
- at least one happy-path test email persists successfully
- at least one negative-path test produces visible rejection/fallback
- no unexplained 4xx/5xx spike occurs during dry-run

## 10. Rollback Plan

Rollback trigger examples:
- provider cannot reach webhook reliably
- webhook returns repeated 4xx/5xx
- inbound emails are dropped or duplicated
- recipient resolution is broadly failing
- backend persistence is unstable

### 10.1 Mailgun rollback
- disable or delete the inbound route
- revert MX records to previous provider if one existed
- if no previous inbound path existed, remove new MX values and pause test traffic
- document failed state and timestamps

### 10.2 SendGrid rollback
- disable Inbound Parse host rule
- revert MX records if previous values existed
- pause further dry-run traffic

### 10.3 Application rollback
- disable public cutover announcement if any
- keep logs and DB evidence for incident review
- reopen founder-dependent execution checklist with exact failure point

## 11. Cutover Roles

| Role | Responsibility |
|---|---|
| Founder | DNS/provider login, final approval, production changes |
| CTO | runbook execution, webhook validation, technical verification |
| COO or operator | live logging, timing, rollback coordination |

## 12. Founder Dependency Packet

To execute EMA-53 fast, founder only needs to provide or do the following:
1. DNS access for `emailgpt.io`
2. Mailgun or SendGrid login
3. chosen production API base URL confirmation
4. approved cutover window
5. confirmation of rollback owner

Everything else in this document is ready to execute.

## 13. Recommended Cutover Order

1. Choose provider, default Mailgun
2. Confirm public webhook base URL
3. Verify backend/log readiness
4. Enter provider and DNS settings
5. Wait for provider verification
6. Run dry-run tests 1 through 7 in order
7. Confirm success signals
8. Keep rollback path open until stable observation window passes

## 14. Definition of Done

EMA-90 is complete when:
- founder-dependent work is isolated to access and execution
- exact DNS/provider cutover steps are staged
- dry-run tests are explicit and ordered
- rollback steps are ready before execution starts
- success can be judged from visible technical signals, not guesswork

This document reduces the remaining work on EMA-53 from discovery into controlled execution.