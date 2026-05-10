# EMA-208: Inbound DNS-Change Execution Checklist for the Eventual Live Cutover Window

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Primary References:** EMA-196, EMA-169, EMA-181, EMA-175, EMA-119, EMA-112

## Objective

Provide the exact compact checklist for the **DNS-side and provider-side execution steps** once access exists and the team is ready to make real cutover changes.

This document sits between:
- access having already been regained, and
- the full live test run beginning.

It answers one narrower question:

**When the team is about to make the real DNS/provider edits, what exact sequence should they follow, what should they verify immediately, what propagation realities should they account for, and what proof should they capture before moving on?**

## Use This Checklist When

Use this only when all are already true:
- DNS access for `emailgpt.io` is live
- Mailgun or SendGrid access is live
- exact production webhook URL is confirmed
- provider choice is already locked
- rollback owner is present

If any of those are not true, return to EMA-196 first.

## Exit Condition

This checklist is complete only when the team has:
1. entered the intended provider and DNS values
2. confirmed the provider route/host target is correct
3. verified provider active/verified state
4. captured `dig emailgpt.io MX` proof
5. recorded whether the team can safely continue into live webhook reachability and live-test execution

If those are not all true, the team should not advance into the first live inbound test.

## DNS-Change Execution Checklist

### 0. Change-window lock
- [ ] Confirm the change window is active now
- [ ] Confirm who is driving provider edits
- [ ] Confirm who is driving DNS edits
- [ ] Confirm who is recording evidence
- [ ] Confirm rollback owner is present before any live changes begin

Stop if:
- nobody present can both make edits and own rollback decisions

### 1. Target-value freeze before edits
- [ ] Write down the chosen provider: **Mailgun** or **SendGrid**
- [ ] Write down the exact production webhook URL
- [ ] Write down the expected inbound path (`/inbound/mailgun` or `/inbound/sendgrid`)
- [ ] Write down the exact MX values to be entered
- [ ] Write down any SPF/provider values required in the same change window
- [ ] Write down the exact provider route/host target before clicking save

Stop if:
- any value still depends on memory, guesswork, or a stale note

### 2. Provider-side domain setup
- [ ] Open the provider domain configuration page
- [ ] Confirm the domain being edited is exactly `emailgpt.io`
- [ ] Confirm the route/host will point to the intended production webhook URL
- [ ] Save provider configuration only after the exact target matches the written value
- [ ] Record provider save timestamp

Evidence to capture:
- provider route/host screenshot or written target value
- provider verification/activation state

Stop if:
- the route/host points to the wrong URL or provider state is ambiguous

### 3. DNS entry execution
- [ ] Enter the exact MX records for the chosen provider
- [ ] Enter required SPF/provider records if part of the provider path
- [ ] Double-check priority/order values before saving
- [ ] Save DNS changes
- [ ] Record DNS-save timestamp

Evidence to capture:
- DNS control-plane screenshot or note of entered values
- timestamp of save

Stop if:
- entered values differ from the pre-written target list

### 4. Immediate post-save verification
- [ ] Re-open provider route/host target after save to ensure it did not change unexpectedly
- [ ] Re-open DNS record list after save to ensure records persisted as intended
- [ ] Confirm provider domain status is active, pending, or verified, and record which one it is
- [ ] Confirm whether an expected propagation wait is required before MX proof can turn green

Evidence to capture:
- post-save provider state
- post-save DNS record view
- note on expected propagation delay

Stop if:
- provider or DNS post-save state does not match the intended values

### 5. MX proof and propagation awareness
- [ ] Run `dig emailgpt.io MX`
- [ ] Compare returned MX values to the intended provider values
- [ ] Record whether results are already correct or still in expected propagation
- [ ] If still propagating, note the time of the last check and next reasonable re-check window

Evidence to capture:
- terminal output of `dig emailgpt.io MX`
- interpretation: correct now / still propagating / incorrect

Stop if:
- MX resolves incorrectly beyond the expected propagation window

### 6. Continue / pause decision before webhook testing
- [ ] Confirm provider route/host target is correct
- [ ] Confirm provider verification state is acceptable for the next stage
- [ ] Confirm MX state is either correct now or within an understood propagation wait
- [ ] Confirm evidence recorder has captured provider and DNS proof
- [ ] Decide whether to continue into webhook reachability or pause here

Continue only if:
- provider target is correct
- DNS values are correct
- the team can explain the current propagation state without guesswork

Pause if:
- DNS values are wrong
- provider route/host target is wrong
- provider verification is incomplete in a way that blocks safe continuation
- propagation state is unclear

### 7. Rollback readiness checkpoint
Before moving on, confirm the team can answer all of these:
- [ ] If MX is wrong, who reverts it?
- [ ] If provider route points wrong, who corrects it?
- [ ] If webhook testing fails later, who calls pause / manual intake / rollback?
- [ ] Has the team captured enough proof to explain exactly what was changed?

If any answer is missing:
- stop before the live webhook reachability stage

## One-Screen Summary

```text
DNS-change execution checklist
1. lock change-window roles and rollback owner
2. freeze exact provider, webhook, MX, SPF, and route values in writing
3. save provider domain and route/host target carefully
4. save DNS entries carefully
5. verify post-save provider and DNS state
6. run dig emailgpt.io MX and record propagation state
7. continue only if provider target, DNS values, and proof are all clear
```

## Evidence Minimum for This Stage

Capture at minimum:
- provider route/host target proof
- provider domain active/verified/pending state
- DNS values entered
- `dig emailgpt.io MX` output
- provider save timestamp
- DNS save timestamp
- continue / pause decision before webhook testing

## Decision Rules

Use these rules at this stage only:
- **Continue** when provider target is correct, DNS values are correct, and MX state is either correct or clearly propagating as expected
- **Pause** when provider state, DNS state, or propagation confidence is unclear
- **Do not start live webhook testing** while provider or DNS intent is still ambiguous
- **Do not escalate to full rollback** at this stage unless the team has already exposed live traffic and the entered state is unsafe

## Jump Points After This Checklist

- Use **EMA-119** for the compact day-zero execution flow
- Use **EMA-181** for the full first live-test run sheet
- Use **EMA-175** for proof capture during the live attempt
- Use **EMA-112** for continue / pause / manual intake / rollback decisions if a later stage fails

## Definition of Done

EMA-208 is complete when the team can execute the real provider and DNS edits in a short, explicit sequence, verify the immediate post-change state, account for propagation, capture proof, and move into the next live cutover stage without improvising.