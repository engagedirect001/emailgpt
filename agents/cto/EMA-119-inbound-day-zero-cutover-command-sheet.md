# EMA-119: Inbound Day-Zero Cutover Command Sheet

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Use Case:** Live execution sheet for the real inbound activation window  
**Primary References:** EMA-90, EMA-106, EMA-112, EMA-97, EMA-99

## 1. Purpose

This is the compact live sheet for inbound activation.

Use it during the real cutover window to:
- sequence the work
- verify each gate
- decide quickly whether to continue, pause, switch to manual intake, or roll back

Do not use this sheet as the deep source of truth for edge cases. Use it as the operator-facing command path, and jump to the referenced docs only when a gate fails or becomes ambiguous.

## 2. Roles

| Role | Live responsibility |
|---|---|
| Founder | DNS/provider login, domain/MX/provider changes, final go/no-go on rollback |
| CTO | technical command, webhook and routing verification, pass/fail decisions |
| COO or operator | log capture, DB checks, timestamps, evidence packet, manual fallback tracking |

## 3. Hard Stop Preconditions

Do **not** start cutover unless all are true:
- [ ] chosen provider confirmed (`Mailgun` default, `SendGrid` fallback)
- [ ] production webhook URL confirmed
- [ ] TLS valid on public endpoint
- [ ] logs are accessible live
- [ ] DB visibility is available for inbound persistence checks
- [ ] one known good test recipient exists
- [ ] replay inputs from EMA-99 are ready
- [ ] rollback owner is named

If any box is unchecked, stop before touching DNS or provider settings.

## 4. Default Commands / Checks to Have Ready

Keep these ready before the window starts:
- `dig emailgpt.io MX`
- live app logs filtered to `/inbound/mailgun` or `/inbound/sendgrid`
- DB query or admin check for newest `inbound_emails` rows
- provider dashboard view for domain verification and route/parse status
- one happy-path test email
- one unknown-recipient or malformed negative-path test email

## 5. Cutover Flow at a Glance

Follow this exact order:
1. pre-flight confirmation
2. provider and DNS changes
3. route/host confirmation
4. webhook reachability check
5. happy-path inbound test
6. persistence check
7. negative-path test
8. routing handoff check
9. first routed task confirmation
10. success declaration or rollback decision

## 6. Stage-by-Stage Live Command Sheet

### Stage 0: Pre-flight go/no-go
Action:
- confirm all hard-stop preconditions
- confirm who is driving provider edits, who is watching logs, and who is recording evidence

Continue only if:
- all boxes are checked
- rollback owner is present

If failed:
- **Pause before cutover starts**

Reference:
- EMA-90

---

### Stage 1: Apply provider and DNS changes
Action:
- Founder performs Mailgun or SendGrid setup
- apply MX and related DNS/provider changes
- save route or inbound parse target to the exact webhook URL

Check:
- provider domain verification status
- route/host enabled status
- `dig emailgpt.io MX`

Continue if:
- MX resolves to intended provider values
- provider shows domain/route active

Pause if:
- wrong MX values
- provider not verified
- route points to wrong URL

Rollback threshold:
- usually **Pause**, not full rollback, if no live mail is exposed yet

Reference:
- EMA-90
- EMA-106 Step 1 and Step 2
- EMA-112 DNS/provider matrix rows

---

### Stage 2: Confirm webhook reachability
Action:
- verify public webhook host is reachable
- if safe, run provider-side test or minimal manual probe

Check:
- no TLS/connectivity error
- no 404/502/timeout response
- request appears in live app logs

Continue if:
- endpoint is reachable
- logs show request hit on correct inbound endpoint

Pause if:
- transport issue exists before live mail exposure

Switch to manual intake if:
- live mail may arrive and the endpoint is unreliable

Rollback threshold:
- full rollback if provider is actively forwarding into a persistently broken endpoint

Reference:
- EMA-106 Step 3
- EMA-112 transport rows
- EMA-97 transport triage

---

### Stage 3: Run happy-path inbound test
Action:
- send one known-good inbound test to the known active agent address
- use EMA-99 replay only if you need to isolate parser behavior quickly

Check:
- webhook accepted with HTTP 200
- sender and recipient normalize correctly
- no parser/runtime failure

Continue if:
- request accepted cleanly
- inbound logs show provider, sender, recipient

Pause if:
- parser crashes
- normalization output is clearly wrong
- auth/signature validation unexpectedly rejects valid traffic

Reference:
- EMA-106 Step 4
- EMA-99

---

### Stage 4: Confirm persistence
Action:
- inspect DB or persistence view for the just-sent message

Check:
- exactly one inbound record created
- subject/body/metadata are usable
- no duplicate record from one test message

Continue if:
- one persisted inbound record exists and looks correct

Switch to manual intake immediately if:
- accepted webhook has no persisted record

Rollback threshold:
- favor full rollback if live traffic is exposed and persistence is not trustworthy

Reference:
- EMA-106 Step 5
- EMA-112 persistence rows
- EMA-97 persistence triage

---

### Stage 5: Run one negative-path test
Action:
- send unknown-recipient or malformed-input test

Check:
- failure is explicit and visible
- no silent drop
- operator can explain the failure path

Continue if:
- reject/fallback path is visible in logs or ops flow

Pause if:
- unknown or malformed input disappears silently

Reference:
- EMA-106 Step 6
- EMA-90 negative-path tests

---

### Stage 6: Confirm routing handoff
Action:
- inspect downstream signals after the happy-path test

Check:
- `routing.payload_built` and `routing.dispatched`, or clearly equivalent manual signals
- route, fallback, or reject outcome is visible

Continue if:
- the message can be traced from intake into routing

Switch to manual intake if:
- message persists but disappears before routing

Pause if:
- routing readiness or dispatch cannot be proven yet but no live risk exists

Reference:
- EMA-106 Step 7
- EMA-79
- EMA-112 routing rows

---

### Stage 7: Confirm first routed task
Action:
- verify the happy-path test produced a routed task, route decision, queue entry, or equivalent downstream execution record

Check:
- downstream state advances beyond raw intake
- no silent loss after routing

Success if:
- first routed task is visible end-to-end

Switch to manual intake immediately if:
- intake works but no routed task is produced

Rollback threshold:
- favor full rollback if live traffic is exposed and task creation cannot be trusted

Reference:
- EMA-106 Step 8
- EMA-112 first-routed-task rows

---

### Stage 8: Declare outcome
Declare **cutover verified** only when all are true:
- one happy-path message completed from provider to routed task
- one negative-path message produced explicit visible failure/fallback
- no active critical error remains
- operator can explain the full path end-to-end without guesswork

If not all true:
- do **not** declare success
- use the rollback decision table below

## 7. Fast Decision Table

| Situation | Decision |
|---|---|
| pre-flight not ready | Pause before cutover |
| DNS/provider misconfigured, no live traffic | Pause |
| webhook path broken in dry-run | Pause |
| webhook path broken with live exposure | Switch to manual intake, then consider rollback |
| accepted webhook but no persistence | Switch to manual intake immediately |
| duplicate processing | Pause, or rollback if customer-affecting |
| message persisted but no routing handoff | Switch to manual intake |
| no first routed task | Switch to manual intake, rollback if live path remains unsafe |
| multi-stage ambiguity or silent-loss risk | Full rollback favored |

## 8. Immediate Containment Moves

If any gate fails:
- [ ] stop advancing the cutover
- [ ] capture timestamp, sender, recipient, and provider signal
- [ ] classify the failed stage
- [ ] decide whether live inbound messages may still arrive
- [ ] if yes, shift to manual intake immediately
- [ ] re-run only the smallest failed test after the fix

## 9. Evidence Packet to Capture Before Success Call

Record all of these:
- timestamp of MX/provider cutover
- provider route/host active confirmation
- one webhook log excerpt
- one persistence record reference
- one negative-path result reference
- one routing handoff or first routed task reference
- note on whether rollback was used

## 10. Where to Jump for Deeper Guidance

- **EMA-90**: provider setup steps and dry-run scenarios
- **EMA-106**: formal pass/fail verification gates
- **EMA-112**: continue/pause/manual/rollback decisions
- **EMA-97**: incident triage and recovery flow
- **EMA-99**: replay payloads for parser/intake isolation

## 11. Exit Rule

If the team cannot prove the path from provider to first routed task, inbound is **not live**.

In that case, the safe alpha posture is:
- manual intake if messages still need handling
- rollback if the automated path is unsafe or unstable

## 12. Definition of Done

This command sheet is done when the team can run the live inbound activation window from one short page, using deeper docs only when a gate fails or a rollback decision is needed.