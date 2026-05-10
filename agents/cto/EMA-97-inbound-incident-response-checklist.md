# EMA-97: Inbound Incident Response Checklist for Failed or Missing Email Intake

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Source Docs:** EMA-79, EMA-90, EMA-65, EMA-33, backend/docs/INBOUND_EMAIL_SETUP.md

## 1. Objective

Provide a compact, executable alpha incident checklist for failed or missing inbound email intake so the team can detect, confirm, contain, and recover from inbound failures before live customer dependency increases.

## 2. Incident Types

### 2.1 Pre-cutover incidents
Use before MX/provider cutover is live.

Examples:
- provider route not yet enabled
- DNS not propagated or misconfigured during staging
- webhook endpoint unreachable during dry-run
- duplicate or malformed test traffic during setup

### 2.2 Post-cutover incidents
Use after inbound email is intended to be live.

Examples:
- missing customer email not appearing in system
- provider forwarding failures
- webhook 4xx/5xx spikes
- `inbound_emails` persistence failures
- routing handoff missing after intake succeeds
- silent drops between intake and routing/execution

## 3. Alert Triggers

Open an incident immediately if any of these occur:
- expected inbound test email does not appear within 2 minutes
- provider reports webhook delivery failures
- application logs show repeated `/inbound/mailgun` or `/inbound/sendgrid` 4xx/5xx
- inbound message count drops unexpectedly to zero during expected traffic
- `email_persist_failed`, `routing_payload_invalid`, or `executor_enqueue_failed` appears
- a known sender reports a missing email and there is no visible reject/fallback record

Warning-level triggers:
- parse failures > 5% in a 5 minute window
- fallback rate > 15% in a 5 minute window
- routing dispatch missing more than 1 minute after persistence
- duplicate inbound persistence for the same provider message

## 4. Roles During Incident

| Role | Responsibility |
|---|---|
| CTO | technical commander, isolate failure stage, choose fallback/rollback |
| Founder | provider/DNS access when changes are required |
| COO or operator | log capture, timeline, user-impact tracking, rollback execution support |

## 5. Five-Minute Triage Flow

When a missing-email report arrives, do these in order:

1. Confirm the expected recipient address and approximate send time.
2. Check provider dashboard or test harness for whether the message reached the provider.
3. Check application logs for webhook receipt on the correct endpoint.
4. Check persistence for a matching `inbound_emails` record.
5. Check whether routing payload build / dispatch happened.
6. Classify incident into one of: provider/DNS, webhook transport, persistence, routing handoff, or downstream execution visibility.
7. Choose containment: retry, fallback, rollback, or provider-side fix.

## 6. Manual Verification Steps by Failure Stage

### 6.1 Provider or DNS stage
Questions:
- Does `dig emailgpt.io MX` resolve to the intended provider?
- Does provider dashboard show the domain and inbound route active?
- Does provider show the message accepted, deferred, or failed?

If no:
- classify as provider/DNS incident
- if pre-cutover, pause dry-run and fix DNS/provider config
- if post-cutover, consider rollback to prior MX or disable announcement of live intake

### 6.2 Webhook transport stage
Questions:
- Did the provider attempt delivery to `/inbound/mailgun` or `/inbound/sendgrid`?
- Did the backend return non-2xx or show TLS/connectivity errors?
- Is the public endpoint reachable now?

If no webhook delivery succeeded:
- classify as webhook transport incident
- verify TLS, public routing, endpoint path, and app health
- if repeated failures continue, disable or pause provider route and rollback cutover if live

### 6.3 Persistence stage
Questions:
- Is there an `inbound_emails` row for the message?
- Did logs show normalization succeeded but persistence failed?
- Is duplication occurring for the same provider message?

If persistence failed:
- classify as persistence incident
- stop treating intake as healthy even if provider delivery is succeeding
- escalate immediately because silent loss risk is high

### 6.4 Routing handoff stage
Questions:
- Did `routing.payload_built` occur, or equivalent manual signal if EMA-79 telemetry is not wired yet?
- Did routing produce `route_first_party`, `route_fallback_ops`, or `route_reject`?
- Is there a stuck gap between persisted inbound message and routing dispatch?

If handoff failed:
- classify as routing handoff incident
- create manual operator fallback for affected message(s)
- do not wait for automatic recovery if user-visible delay is already happening

### 6.5 Downstream execution visibility stage
Questions:
- Did routing dispatch but execution never begin?
- Did execution fail without user notice or ops escalation?

If yes:
- classify as downstream visibility incident
- enforce manual operator follow-up so no request remains invisible

## 7. Immediate Containment Actions

Choose one based on stage:

### A. Pause new test traffic
Use when still pre-cutover or during dry-run instability.

### B. Switch to manual operator intake
Use when customer requests may be arriving but automation is not trustworthy.

### C. Disable provider route / inbound parse
Use when webhook path is broken and generating repeated failures.

### D. Revert MX / rollback cutover
Use when post-cutover intake is unreliable and prior state is safer.

### E. Create manual fallback queue for affected messages
Use when messages are in the system but not reaching routing or execution cleanly.

## 8. Pre-Cutover Incident Checklist

Use this during staging and dry-run:
- [ ] Confirm whether issue is DNS, provider route, webhook reachability, or backend persistence
- [ ] Pause additional dry-run tests until root cause is isolated
- [ ] Preserve logs, provider event traces, and timestamps
- [ ] Re-run only the smallest failed test after each fix
- [ ] Do not proceed to the next dry-run scenario until the current one is clean
- [ ] If route or MX changes were made, re-check propagation before retrying

## 9. Post-Cutover Incident Checklist

Use this after live intake is expected:
- [ ] Record impacted recipient(s), sender(s), and time window
- [ ] Determine whether loss is complete outage, partial degradation, or duplicate processing
- [ ] Check provider acceptance and webhook delivery first
- [ ] Check `inbound_emails` persistence second
- [ ] Check routing dispatch / fallback visibility third
- [ ] If user-facing requests may be lost, shift to manual intake handling immediately
- [ ] Decide within one incident cycle whether to rollback MX/provider path or hold steady with manual fallback

## 10. Compact Decision Table

| Symptom | Likely stage | First action | Escalation/rollback |
|---|---|---|---|
| Provider never received message | DNS/provider | check MX and provider domain status | rollback/provider fix |
| Provider received but webhook failed | transport | inspect endpoint health/TLS/logs | disable route or rollback |
| Webhook hit but no DB row | persistence | inspect DB/app errors | critical escalation |
| DB row exists but no routing action | routing handoff | create manual fallback and inspect handoff gap | routing fix + alert |
| Routed but no user/ops visibility | downstream | manual operator recovery | execution visibility fix |
| Duplicate inbound records | idempotency/persistence | stop further test traffic, inspect dedupe | fix before continuing |

## 11. Recovery Verification

After a fix, do not declare incident resolved until all are true:
- one fresh test email completes the expected path end to end
- one negative-path test produces explicit visible failure or fallback
- no repeated 4xx/5xx or persistence errors remain for at least one observation window
- operator can explain exactly which stage failed and which change fixed it

## 12. Evidence to Capture

For every incident, capture:
- sender and recipient addresses
- approximate send time
- provider message id if available
- webhook endpoint used
- whether inbound log entry exists
- whether `inbound_emails` record exists
- routing decision or missing step
- rollback or containment action taken
- final resolution timestamp

## 13. Alpha Default Fallback Paths

If automation is unreliable, prefer these in order:
1. manual operator review of persisted inbound messages
2. manual user acknowledgment / delay notice
3. temporary pause of provider route while preserving evidence
4. MX/provider rollback if post-cutover path is unstable

## 14. Definition of Done

EMA-97 is complete when the team has:
- a compact detection and triage flow for missing inbound email
- separate handling for pre-cutover and post-cutover incidents
- explicit manual verification steps by failure stage
- clear containment and rollback decisions
- a recovery checklist that avoids declaring success too early

This checklist is designed to be executable during alpha, not a long-form incident handbook.