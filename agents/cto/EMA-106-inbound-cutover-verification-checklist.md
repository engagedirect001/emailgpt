# EMA-106: Inbound Cutover Verification Checklist from DNS Change to First Successful Routed Task

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Source Docs:** EMA-79, EMA-90, EMA-97, EMA-99

## 1. Objective

Provide the exact cutover verification sequence to validate the full inbound path, from DNS/provider activation through webhook receipt, persistence, routing handoff, and the first successful routed task.

This is optimized for live use during the real cutover window.

## 2. Verification Goal

The cutover is not complete when MX records change.

The cutover is complete only when the team can prove all of the following:
1. DNS points to the intended provider.
2. Provider accepts inbound mail for `@emailgpt.io`.
3. Backend receives the webhook.
4. Email persistence succeeds.
5. Recipient resolution succeeds for a known agent address.
6. Routing handoff is visible.
7. The first test message produces a successfully routed task or equivalent visible downstream routing success.

## 3. Use With Existing Artifacts

This checklist is the activation-time sequence that sits on top of:
- **EMA-90** for provider setup and dry-run plan
- **EMA-99** for replay payloads and parser validation
- **EMA-97** for incident handling if any step fails
- **EMA-79** for routing handoff visibility expectations

## 4. Roles During Verification

| Role | Responsibility |
|---|---|
| Founder | execute or approve DNS/provider changes |
| CTO | run technical verification sequence and decide pass/fail |
| COO or operator | log capture, timing, rollback coordination |

## 5. Preconditions Before DNS Change

Do not begin cutover verification unless all are true:
- [ ] chosen provider is confirmed (`Mailgun` default, `SendGrid` fallback)
- [ ] public webhook endpoint is confirmed
- [ ] backend logs are accessible live
- [ ] DB visibility is available for inbound persistence checks
- [ ] one known active test agent address exists
- [ ] replay pack from EMA-99 is available
- [ ] rollback owner is named

## 6. Verification Sequence

Run in this order, without skipping gates.

### Step 1: DNS cutover confirmation
Action:
- apply MX/provider changes
- wait for provider/domain verification where required
- run `dig emailgpt.io MX`

Pass criteria:
- MX resolves to the intended provider values
- provider dashboard shows domain/routing active

Expected signals:
- Mailgun domain verified or route eligible
- SendGrid Inbound Parse host active

Rollback trigger:
- provider cannot verify domain
- MX resolves incorrectly after expected propagation window

### Step 2: Provider route configuration confirmation
Action:
- confirm Mailgun route or SendGrid inbound parse points to the exact production/staging webhook URL

Pass criteria:
- provider configuration exactly matches intended webhook endpoint
- route is enabled and active

Expected signals:
- Mailgun route visible and enabled
- SendGrid host + URL saved successfully

Rollback trigger:
- provider cannot save route
- route points to wrong URL and cannot be corrected quickly

### Step 3: Webhook reachability confirmation
Action:
- verify the backend endpoint is reachable from the public internet
- if safe, use provider-side test or minimal manual replay against the public endpoint

Pass criteria:
- endpoint responds without transport/TLS failure
- no unexpected 404/502/timeout path

Expected signals:
- request appears in app logs at `/inbound/mailgun` or `/inbound/sendgrid`

Rollback trigger:
- repeated transport failure
- TLS/cert mismatch
- endpoint unavailable during cutover window

### Step 4: Parser and happy-path intake confirmation
Action:
- send one real or replayed happy-path test to the known active agent address
- use EMA-99 payloads if needed to isolate parser behavior fast

Pass criteria:
- request accepted with HTTP 200
- sender and recipient normalize correctly
- no parser/runtime error

Expected signals:
- inbound log line present with provider, sender, recipient
- no 4xx/5xx spike

Rollback trigger:
- parser returns 500
- Mailgun signature behavior blocks validation unexpectedly
- request accepted but parser output is clearly malformed

### Step 5: Persistence confirmation
Action:
- inspect DB or equivalent persistence signal for the just-sent message

Pass criteria:
- exactly one new inbound email record exists
- subject/body/metadata are correct enough for downstream use
- no duplicate persistence from a single test

Expected signals:
- one persisted row for the test message
- provider metadata or raw headers present if supported

Rollback trigger:
- no persisted record after accepted webhook
- duplicate records from a single replay
- persistence errors in logs

### Step 6: Known negative-path confirmation
Action:
- run one unknown-recipient or malformed-input test

Pass criteria:
- failure is explicit and visible
- no silent drop
- operator can explain the failure path quickly

Expected signals:
- recipient-not-found or reject/fallback path in logs
- no false happy-path indication

Rollback trigger:
- silent drop
- ambiguous outcome with no clear log path

### Step 7: Routing handoff confirmation
Action:
- inspect downstream signals after the happy-path inbound message

Pass criteria:
- routing handoff is visible
- either `routing.payload_built` / `routing.dispatched` or a clearly equivalent downstream signal is present
- if full telemetry is not yet wired, the team can still prove the message progressed beyond intake

Expected signals:
- correlation or task linkage from inbound message to routing stage
- explicit route, fallback, or reject outcome

Rollback trigger:
- message persists but disappears before routing
- no operator-visible signal of route/fallback/reject

### Step 8: First successful routed task confirmation
Action:
- confirm the first happy-path inbound message results in a successfully routed task or equivalent downstream task creation

Pass criteria:
- known-good inbound email produces visible task creation or route selection
- downstream state advances beyond raw intake

Expected signals:
- task record, routing record, or executor queue entry tied to the inbound message
- no silent loss between intake and routing

Rollback trigger:
- intake is healthy but no routed task is created
- handoff stalls beyond expected threshold

## 7. Fast Pass/Fail Matrix

| Stage | Pass when | Fail when |
|---|---|---|
| DNS | MX resolves correctly, provider active | wrong MX or unverified domain |
| Provider config | route/host points to right webhook | wrong URL, route disabled, provider save failure |
| Webhook reachability | endpoint reachable, no transport errors | TLS/timeout/404/502 |
| Parse | request accepted and fields normalize | parser/runtime/signature failures |
| Persistence | exactly one stored inbound record | none or duplicates |
| Negative path | explicit visible failure | silent drop |
| Routing handoff | visible route/fallback/reject signal | persisted message disappears |
| First routed task | task/routing record created successfully | no downstream task after intake |

## 8. Expected Logs and Signals by Stage

### DNS/provider stage
- provider domain verified/active
- route or host rule enabled

### Intake stage
- inbound endpoint hit logged
- sender and recipient logged

### Persistence stage
- new `inbound_emails` record
- message metadata present

### Routing stage
- `routing.payload_built`
- `routing.dispatched`
- fallback/reject signal if applicable

### Downstream stage
- routed task created
- queue/executor handoff visible

## 9. Rollback Triggers

Rollback or pause cutover if any of these occur:
- provider cannot reliably deliver to webhook
- webhook returns repeated 4xx/5xx
- no persisted record after accepted requests
- duplicate persistence begins
- persisted messages disappear before routing
- first happy-path message cannot produce a routed task in the expected window

## 10. Recovery Rule

Do not continue to the next verification stage after a failure.

Instead:
1. stop advancing the checklist
2. classify incident using EMA-97
3. fix or rollback
4. re-run only the smallest failed check first

## 11. Minimum Successful Cutover Evidence Packet

Capture this before declaring success:
- timestamp of MX cutover
- screenshot or note of provider route active
- one successful inbound webhook log excerpt
- one successful persistence record reference
- one explicit negative-path verification result
- one routing handoff or first routed task reference
- note of whether rollback remained unused

## 12. Exit Criteria

Declare inbound cutover verified only when:
- one happy-path message completes from provider to routed task
- one negative-path message is visible and non-silent
- no critical errors remain active
- the operator can explain the full path end to end without guesswork

## 13. Recommended Execution Order With Existing Artifacts

1. Use EMA-90 to perform provider/DNS cutover steps
2. Use EMA-99 to run replay or structured validation inputs
3. Use this EMA-106 checklist to confirm each gate in order
4. Use EMA-97 immediately if any gate fails

This checklist gives the team a fast, operationally usable way to prove the inbound path is truly live, not just partially configured.