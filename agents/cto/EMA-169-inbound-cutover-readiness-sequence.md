# EMA-169: Inbound Cutover Readiness Sequence from Access Regained to First Live Receive Proof

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Primary References:** EMA-163, EMA-119, EMA-106, EMA-112, EMA-90, EMA-126, EMA-133, EMA-97

## 1. Objective

Turn the dependency map into an execution-ready readiness sequence the team can use immediately after DNS and provider access are regained.

This document answers a narrower operational question than the dependency map:

**Once access exists, what exact order should the team follow to get to first live receive proof without improvising?**

## 2. Start Condition

Use this sequence only after all of the following are true:
- founder or operator has DNS access for `emailgpt.io`
- founder or operator has Mailgun or SendGrid access
- the team is ready to move from planning into real execution

If access is still missing, use EMA-163 instead of this sequence.

## 3. End Condition

This sequence ends successfully only when the team has:
1. one successful happy-path inbound message from provider to routed task or equivalent downstream success
2. one explicit negative-path failure result that is visible, not silent
3. the minimum evidence packet required for signoff

If those are not all true, the team is not done.

## 4. Sequence Overview

```text
Access regained
  -> confirm internal prechecks
  -> choose provider and exact webhook target
  -> stage operator visibility and rollback ownership
  -> apply provider + DNS changes
  -> verify provider active + MX correct
  -> verify public webhook reachability
  -> run happy-path inbound test
  -> prove persistence
  -> prove negative-path visibility
  -> prove routing handoff
  -> prove first routed task
  -> capture evidence
  -> make GREEN / NOT GREEN signoff decision
```

## 5. What Can Be Pre-Staged Now vs What Waits on Access

## 5.1 Can be pre-staged now

These should already be prepared before access returns:
- chosen default path: **Mailgun preferred**, **SendGrid fallback**
- exact production webhook URL recorded
- TLS/public endpoint confidence checked
- logs and DB visibility ready
- known good test recipient prepared
- happy-path and negative-path test cases prepared
- rollback owner named
- evidence capture template ready
- signoff form ready

## 5.2 Must wait on access

These require founder/operator credentials or the live provider environment:
- provider login
- domain setup in provider
- MX/SPF/provider DNS entry
- route/host configuration in provider
- provider domain verification
- actual live provider-delivered inbound test

## 6. Readiness Sequence

Follow these steps in order.

## Step 0: Re-entry checkpoint after access is regained

Goal:
- confirm the team is moving from planning into real execution, not discovery

Action:
- confirm who has DNS access
- confirm who has provider login
- confirm which provider will be used
- confirm the cutover window is active or scheduled now

Proof point:
- named founder/operator driver and chosen provider recorded

Stop condition:
- stop here if nobody can actually make provider or DNS changes yet

Rollback awareness:
- none yet, because no external changes have been applied

---

## Step 1: Internal preflight confirmation

Goal:
- ensure the internal environment is ready before touching provider or DNS settings

Action:
- confirm exact production webhook URL
- confirm TLS is valid
- confirm live logs are accessible
- confirm DB visibility is available
- confirm one known-good recipient exists
- confirm replay inputs and manual probes are available if needed
- confirm rollback owner and evidence recorder are present

Proof point:
- all preflight boxes from EMA-119 / EMA-106 are checked

Stop condition:
- if any internal preflight item is missing, pause before provider edits

Rollback awareness:
- if internal readiness is incomplete, the safe move is **Pause before cutover**, not partial execution

---

## Step 2: Provider choice lock and target confirmation

Goal:
- remove ambiguity before live configuration begins

Action:
- lock provider decision: Mailgun by default, SendGrid only if Mailgun access or setup is blocked
- confirm exact webhook path that provider will call
- confirm exact DNS/provider values that will be entered

Proof point:
- provider name, webhook URL, and intended MX/route target are written down before any entry begins

Stop condition:
- pause if the provider choice is still unsettled or the webhook target is ambiguous

Rollback awareness:
- changing provider after DNS is entered is costlier than deciding cleanly here

---

## Step 3: Operator visibility staging

Goal:
- make sure the team can prove success or failure in real time

Action:
- open live app logs for `/inbound/mailgun` or `/inbound/sendgrid`
- prepare DB or admin checks for newest inbound rows
- open provider dashboard for domain and route/host status
- prepare one happy-path test and one negative-path test
- prepare evidence capture notes

Proof point:
- all live observability views are open and assigned to a person

Stop condition:
- pause if the team cannot observe webhook hit, persistence, and routing during the window

Rollback awareness:
- without visibility, the team cannot safely continue past provider activation

---

## Step 4: Apply provider and DNS changes

Goal:
- activate the inbound provider path for `@emailgpt.io`

Action:
- add or confirm provider domain setup
- apply MX and required SPF/provider values
- configure route/host to the exact webhook URL
- save and enable route/host

Proof point:
- provider config saved successfully
- route/host enabled
- DNS values entered

Stop condition:
- pause if the route points to the wrong URL, provider config cannot be saved, or required DNS values cannot be entered correctly

Rollback awareness:
- before live mail is flowing, most issues here are **Pause**, not full rollback

---

## Step 5: Confirm provider activation and MX correctness

Goal:
- prove that the provider side is correctly pointed and active

Action:
- verify provider domain/route status is active or verified
- run `dig emailgpt.io MX`
- confirm MX resolves to the intended provider values

Proof point:
- provider active/verified state
- correct MX output

Stop condition:
- pause if domain verification is incomplete or MX resolves incorrectly after the expected propagation wait

Rollback awareness:
- wrong MX or inactive provider state is a **Pause** unless live exposure has already created risk

---

## Step 6: Confirm public webhook reachability

Goal:
- prove the provider has a real destination it can reach

Action:
- verify public webhook host responds without transport or TLS failure
- if safe, use provider-side test or minimal manual probe
- watch logs for the expected inbound path

Proof point:
- successful reachability without timeout/TLS/404/502
- one matching webhook hit visible in logs if a test was used

Stop condition:
- stop if the endpoint is unreachable or transport behavior is unstable

Rollback awareness:
- if the provider is already forwarding and the endpoint is broken, be ready to **Pause**, **Switch to manual intake**, or **Rollback** per EMA-112 depending on live exposure

---

## Step 7: Run one happy-path inbound test

Goal:
- confirm the live provider-to-backend intake path works for a valid email

Action:
- send one known-good test email to the prepared active address
- confirm webhook acceptance
- confirm sender and recipient normalize correctly

Proof point:
- accepted inbound request
- logs show provider, sender, and recipient as expected

Stop condition:
- stop if parser/runtime behavior is wrong or valid traffic is rejected

Rollback awareness:
- parser or signature rejection at this stage is a **Pause** until fixed and re-tested

---

## Step 8: Prove exactly-once persistence

Goal:
- confirm the accepted message is actually stored and trustworthy

Action:
- inspect DB or admin view for the test email
- verify exactly one new inbound record exists
- verify basic subject/body/metadata correctness

Proof point:
- one persisted inbound record for the test message

Stop condition:
- stop immediately if no record exists or duplicate rows are created

Rollback awareness:
- no persistence after accepted webhook is a high-risk failure, usually **Switch to manual intake immediately** if live mail may arrive

---

## Step 9: Prove visible negative-path handling

Goal:
- show that failure cases are explicit, not silent

Action:
- send one unknown-recipient or malformed-input test
- confirm visible reject, fallback, or failure path

Proof point:
- explicit negative-path result in logs or operator flow

Stop condition:
- stop if the negative-path test disappears silently or leaves the team unable to explain what happened

Rollback awareness:
- silent failure means no green signoff, even if happy-path worked

---

## Step 10: Prove routing handoff

Goal:
- show that the persisted inbound message progresses beyond intake

Action:
- inspect downstream routing signals for the happy-path message
- confirm `routing.payload_built` / `routing.dispatched` or clearly equivalent evidence

Proof point:
- visible route, fallback, or reject outcome tied to the test message

Stop condition:
- stop if the message persists but disappears before routing can be proven

Rollback awareness:
- persisted-but-not-routed traffic is a strong signal to **Switch to manual intake** if there is live exposure

---

## Step 11: Prove first routed task or equivalent downstream success

Goal:
- confirm the path is truly live, not just partially configured

Action:
- verify the happy-path message produced a task, route decision, queue record, or equivalent downstream success artifact

Proof point:
- one visible downstream success record tied to the inbound message

Stop condition:
- stop if intake works but no routed task or equivalent downstream record appears

Rollback awareness:
- if the first routed task cannot be proven, inbound is not live

---

## Step 12: Capture evidence and make signoff decision

Goal:
- convert observed success into a durable yes/no cutover decision

Action:
- capture MX proof
- capture provider route/host proof
- capture one webhook log excerpt
- capture one persistence reference
- capture one negative-path result
- capture one routing handoff or first-task reference
- note rollback used or unused
- fill the EMA-133 signoff form

Proof point:
- minimum evidence packet from EMA-126 is complete
- signoff result recorded as `GREEN` or `NOT GREEN`

Stop condition:
- if any required evidence item is missing, the signoff result must be `NOT GREEN`

Rollback awareness:
- no evidence, no signoff

## 7. Compact Stop Rules

Pause or stop immediately if any of these occur:
- provider choice still ambiguous after access returns
- webhook URL or public endpoint confidence is unclear
- provider config cannot be saved cleanly
- MX resolves incorrectly after expected wait
- webhook path is unreachable or unstable
- accepted request does not persist exactly once
- negative-path handling is silent
- routing handoff cannot be proven
- first routed task cannot be proven

## 8. Smallest Safe Re-entry Rule

If a step fails:
1. stop advancing the sequence
2. classify the failure stage
3. fix only that stage
4. re-run the smallest failed check first
5. then re-run the end-to-end happy-path proof before signoff

This avoids restarting the whole cutover blindly.

## 9. Practical Handoff Between Docs

Use this document as the main readiness path.

Jump to:
- **EMA-163** if the team needs dependency context
- **EMA-119** for the live command-sheet view
- **EMA-106** for formal verification gates
- **EMA-112** for continue/pause/manual/rollback decisions
- **EMA-97** when an incident or ambiguous failure appears

## 10. Minimal One-Screen Summary

```text
After access is regained:
1. confirm internal preflight
2. lock provider + webhook target
3. stage logs, DB, provider view, tests, rollback owner
4. apply provider + DNS changes
5. verify provider active + MX correct
6. verify webhook reachable
7. run happy-path test
8. prove exactly-once persistence
9. prove visible negative-path handling
10. prove routing handoff
11. prove first routed task
12. capture evidence and sign off GREEN / NOT GREEN
```

## 11. Definition of Done

EMA-169 is complete when the team has a compact operational sequence that starts the moment access is regained and carries them through first live receive proof without needing to improvise the order of operations.