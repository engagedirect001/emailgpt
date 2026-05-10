# EMA-112: Manual-to-Automated Inbound Cutover Rollback Matrix

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Source Docs:** EMA-90, EMA-97, EMA-106, EMA-79, EMA-65

## 1. Objective

Provide a fast rollback decision matrix for the live cutover window when inbound email moves from manual handling to automated provider-driven intake.

The goal is not just to detect problems. The goal is to help the team decide quickly whether to:
- continue forward
- pause at the current gate
- switch back to manual intake while preserving automation work
- fully roll back provider or DNS changes

## 2. Operating Principle

During alpha, **delivery visibility matters more than staying automated**.

If the automated path is not trustworthy, the default safe posture is:
1. stop advancing the cutover
2. preserve evidence
3. shift to manual operator intake if messages may still arrive
4. roll back provider or DNS only when the automated path is actively unsafe or unstable

## 3. What This Matrix Covers

This matrix covers failures between:
- provider and DNS activation
- webhook transport
- payload parsing and normalization
- inbound persistence
- routing handoff
- first routed task creation

It assumes the team is using:
- **EMA-90** for provider setup and dry-run sequence
- **EMA-106** for pass/fail cutover verification gates
- **EMA-97** for incident classification and recovery
- **EMA-79** for expected routing telemetry and handoff visibility

## 4. Rollback Choices

Use only these four operator choices during the live window.

| Choice | Meaning | When to use |
|---|---|---|
| Continue | proceed to next verification gate | current gate passed clearly |
| Pause | hold the cutover at the current stage, fix issue, then re-run smallest failed test | issue is recoverable without exposure risk |
| Switch to manual intake | treat inbound handling as manual while preserving evidence and partial automation state | automation is unreliable but inbound requests may still need human handling |
| Full rollback | disable route and/or revert MX/provider path to prior state | the live automated path is unsafe, unstable, or causing likely message loss |

## 5. Decision Rule Hierarchy

Make decisions in this order:
1. **Could messages be silently lost?** If yes, do not continue.
2. **Could customers still send email during the issue?** If yes, prefer manual intake immediately.
3. **Is the failure isolated to a reversible setup/config problem before live exposure?** If yes, pause before full rollback.
4. **Is the provider or webhook path actively failing or duplicating messages?** If yes, full rollback is favored.

## 6. Live Cutover Rollback Matrix

| Failure case | Detection signal | Immediate containment | Rollback choice | Recovery owner | Recovery note |
|---|---|---|---|---|---|
| MX does not resolve to intended provider | `dig emailgpt.io MX` wrong after expected propagation window | stop cutover progression, capture DNS values | Pause | Founder | correct DNS, wait for propagation, re-run DNS gate only |
| Provider domain not verified or route not active | provider dashboard not green/active | do not send live test traffic | Pause | Founder | fix provider/domain setup, then re-run provider gate |
| Provider route points to wrong webhook URL | provider route/host config mismatch | stop test traffic immediately | Pause | Founder or CTO | correct target URL, then re-run webhook reachability |
| Public webhook unreachable | provider test or manual probe gets timeout/TLS/connectivity error | stop automated test progression, preserve logs | Pause pre-cutover, Full rollback if post-cutover live | CTO | fix cert, routing, app health, then re-run smallest failed transport check |
| Webhook returns repeated 4xx/5xx | app logs show repeated `/inbound/mailgun` or `/inbound/sendgrid` failures | stop provider-side test traffic, capture failing responses | Switch to manual intake if live, otherwise Pause; Full rollback if persistent | CTO | do not continue until 2xx is stable again |
| Mailgun signature or provider auth validation blocks valid traffic unexpectedly | valid test traffic rejected during intake validation | halt progression and isolate auth behavior | Pause | CTO | fix validation/config mismatch, then replay known-good payload |
| Provider accepts mail but no webhook hit appears | provider dashboard says forwarded, app logs show nothing | assume transport path is broken, preserve provider trace | Switch to manual intake if live, otherwise Pause | CTO | classify as transport incident; rollback if not quickly recoverable |
| Webhook hit arrives but parser crashes or normalizes malformed data | 500s, parser exceptions, obviously broken sender/recipient/body output | stop advancement to persistence/routing checks | Pause | CTO | use replay pack to isolate parser path before resuming |
| Accepted webhook but no persisted inbound record | no `inbound_emails` row after accepted request | treat as critical silent-loss risk | Switch to manual intake immediately, favor Full rollback if live | CTO | persistence failure means intake is not trustworthy |
| Duplicate persistence from one provider message | multiple rows for one provider message or retry | stop further cutover traffic, capture duplicates | Pause pre-cutover, Full rollback if live and broad | CTO | fix idempotency before continuing |
| Known recipient test fails to resolve | persisted email exists but known-good recipient path fails | stop advancement to routing success declaration | Pause | CTO | verify recipient mapping/config, then re-run known recipient test |
| Unknown recipient path is silent | no visible reject/fallback for negative-path test | do not declare cutover healthy | Pause | CTO | failure handling must become explicit before proceeding |
| Persisted message disappears before routing | persisted record exists but no handoff signal or equivalent downstream trace | assume routing boundary gap | Switch to manual intake immediately, favor Full rollback if live | CTO | do not trust automation without visible handoff |
| `routing.payload_built` missing or invalid equivalent signal | routing readiness cannot be proven | stop at current gate | Pause | CTO | prove handoff using telemetry or manual trace before continue |
| `routing.dispatched` missing after handoff | routing enters boundary but no dispatch/fallback/reject outcome | create manual fallback for affected message | Switch to manual intake if live, otherwise Pause | CTO | use EMA-97 routing-handoff incident flow |
| First routed task is not created | happy-path inbound reaches intake but no task/queue/executor record appears | treat as downstream breakage, do not continue | Switch to manual intake immediately, favor Full rollback if live | CTO | cutover cannot be declared successful |
| Fallback or reject path is not operator-visible | system claims fallback/reject but ops cannot see or act on it | create manual tracking immediately | Pause | CTO or COO | no silent operational gaps allowed |
| Duplicate or repeated provider retries create unstable traffic | repeated deliveries trigger duplicate processing or noisy failures | reduce or stop test traffic, preserve evidence | Pause pre-cutover, Full rollback if post-cutover customer-affecting | CTO | fix dedupe or transport response behavior first |
| Broad instability across more than one stage | transport, persistence, and routing signals are all ambiguous | stop automation path entirely | Full rollback | CTO with Founder | broad ambiguity is too risky for live cutover |

## 7. Stage-by-Stage Decision Guidance

### 7.1 DNS and provider stage
Preferred decision:
- **Pause**, not rollback, when the issue is only configuration or propagation and no live mail is expected yet.

Escalate to full rollback when:
- live cutover has already been announced or exposed
- provider setup is unstable enough that continued inbound attempts may be misrouted

### 7.2 Webhook transport stage
Preferred decision:
- **Pause** during pre-cutover dry-run
- **Switch to manual intake** if live mail may be arriving

Escalate to full rollback when:
- repeated 4xx/5xx persists
- TLS or public reachability cannot be restored quickly
- provider is actively forwarding into a broken endpoint

### 7.3 Parse and persistence stage
Preferred decision:
- **Pause** for isolated parser bugs found before live exposure
- **Switch to manual intake immediately** if accepted messages are not being stored reliably

Escalate to full rollback when:
- silent loss risk exists
- duplicates are broad and not obviously contained

### 7.4 Routing handoff stage
Preferred decision:
- **Switch to manual intake** if messages are persisted but not progressing reliably

Escalate to full rollback when:
- routing visibility is missing for live traffic
- task creation cannot be proven within the cutover window

### 7.5 First routed task stage
Preferred decision:
- do **not** continue the cutover if the first happy-path message cannot produce a visible routed task

Escalate to:
- **Switch to manual intake** first if messages can still be handled by humans
- **Full rollback** if the automated path is still attracting live traffic and cannot be trusted

## 8. Compact Continue / Pause / Manual / Rollback Table

| Symptom | Continue | Pause | Manual intake | Full rollback |
|---|---|---|---|---|
| DNS/provider config incomplete, no live exposure |  | Yes |  |  |
| Webhook transport broken in dry-run |  | Yes |  |  |
| Webhook transport broken after live exposure |  |  | Yes | Maybe, if persistent |
| Persistence failure after accepted webhook |  |  | Yes | Yes if live |
| Duplicate processing |  | Yes | Maybe | Yes if customer-affecting |
| Routing handoff not visible |  | Yes | Yes if live | Maybe |
| No first routed task |  |  | Yes | Yes if live |
| Multi-stage ambiguity or silent-loss risk |  |  | Yes | Yes |

## 9. Immediate Containment Checklist

When any rollback-case triggers:
- [ ] stop advancing the EMA-106 verification sequence
- [ ] record timestamp, sender, recipient, and provider signal
- [ ] classify the failure stage using EMA-97
- [ ] decide whether inbound messages might still arrive during the incident
- [ ] if yes, switch to manual intake immediately
- [ ] decide whether provider route and/or MX should remain active during recovery
- [ ] re-run only the smallest failed check after the fix

## 10. Recovery Ownership

| Area | Owner | Backup |
|---|---|---|
| DNS and provider settings | Founder | COO |
| webhook endpoint, app health, parser, persistence | CTO | COO for execution support |
| logging, evidence capture, rollback coordination | COO or operator | CTO |
| manual intake tracking during fallback | COO or operator | Founder if needed |

## 11. Evidence Required Before Resuming Automation

After any pause, manual fallback, or rollback, do not resume forward motion until all are true:
- the exact failed stage is identified
- one fresh test validates the repaired stage
- one end-to-end happy-path test succeeds again
- one negative-path test remains visible and explicit
- operator can explain whether messages sent during the issue were preserved, manually handled, or lost

## 12. Recommended Live Window Order

1. Use EMA-90 to execute provider and DNS steps
2. Use EMA-106 as the forward verification gate
3. Use this EMA-112 matrix whenever a gate fails or becomes ambiguous
4. Use EMA-97 to run incident triage and recovery details
5. Use EMA-99 replay inputs to verify the smallest repaired stage before resuming

## 13. Exit Rule

If the team cannot prove the automated path from provider to first routed task, the cutover has not succeeded.

In that case, the safe alpha posture is:
- manual intake if requests must still be handled
- rollback if the automated path is unstable or unsafe

## 14. Definition of Done

EMA-112 is complete when the team has a compact matrix that lets them decide quickly whether to continue, pause, switch to manual intake, or fully roll back during the live inbound automation cutover.

This document is designed to remove hesitation during the change window and bias the team toward visible, reversible, low-loss decisions.