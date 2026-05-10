# EMA-181: Inbound Live-Test Run Sheet from Precheck to Evidence Handoff

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Primary References:** EMA-169, EMA-175, EMA-119, EMA-106, EMA-112, EMA-97

## 1. Objective

Provide a crisp, real-time operator sheet for the **first live inbound receive test**.

This document turns the broader readiness sequence and proof-pack checklist into one practical live window sheet the team can run without improvising.

It answers one question:

**Exactly what should the team do, in what order, during the first live receive attempt, and what proof should be captured before handoff?**

## 2. Use This Sheet When

Use this only when:
- DNS and provider access have been regained or are actively available
- the team is preparing to run the first real inbound live test
- founder/operator, CTO, and evidence recorder roles are present

Do not use this as a dependency map or deep failure playbook. It is the live execution sheet.

## 3. Roles During the Window

| Role | Responsibility |
|---|---|
| Founder / operator | Make provider and DNS changes, confirm route values, approve continue/pause/rollback |
| CTO | Command the technical sequence, verify logs/persistence/routing, call pass/fail at each gate |
| Evidence recorder | Capture timestamps, screenshots, log excerpts, proof-pack entries, and final handoff |

## 4. Run Sheet Operating Rule

The team should never advance on assumption.

At each stage:
1. perform the action
2. verify the expected proof
3. record timestamp and result
4. decide continue / pause / manual intake / rollback if the gate fails

If a stage fails, stop advancing and fix the smallest failed stage before re-running the end-to-end happy path.

## 5. What Can Be Prepared Before Access vs What Waits on Access

## 5.1 Pre-stage now

Prepare before the live window:
- chosen provider default: **Mailgun**, fallback: **SendGrid**
- exact production webhook URL
- logs view for `/inbound/mailgun` or `/inbound/sendgrid`
- DB/admin visibility for newest inbound records
- one known-good happy-path test message
- one negative-path test message
- proof-pack template from EMA-175
- rollback owner and evidence recorder

## 5.2 Waits on live access

These require provider or DNS access:
- provider login and domain setup
- MX/provider values entered or updated
- route/host activation
- provider verification state
- real live provider-delivered test

## 6. Minute-by-Minute Run Sheet

## Stage 0: Window open and role lock

Goal:
- confirm the team is actually entering a live execution window

Action:
- confirm who has DNS access
- confirm who has provider access
- confirm chosen provider
- confirm CTO command owner
- confirm evidence recorder

Record:
- start timestamp
- named driver for provider edits
- named evidence recorder

Continue only if:
- all three live roles are present
- provider choice is locked

If failed:
- **Pause before cutover**

---

## Stage 1: Internal precheck

Goal:
- prove the internal receiving path is ready before external changes

Action:
- confirm exact production webhook URL
- confirm TLS valid on public endpoint
- confirm logs are open live
- confirm DB/admin persistence view is open
- confirm one known-good recipient exists
- confirm replay/manual probes available if needed
- confirm rollback owner present

Capture:
- precheck completion timestamp
- note any exceptions

Continue only if:
- every internal precheck item is explicitly green

If failed:
- **Pause before provider edits**

---

## Stage 2: Provider and DNS activation

Goal:
- point `emailgpt.io` inbound flow to the chosen live provider and webhook target

Action:
- founder/operator applies provider domain setup
- enter or confirm MX/provider values
- configure route/host to exact webhook URL
- save and enable route/host

Capture:
- screenshot or note of provider route/host target
- timestamp provider config saved
- timestamp DNS/provider state checked

Continue only if:
- provider config saved cleanly
- route/host points to the intended webhook URL

If failed:
- **Pause**

---

## Stage 3: Provider active and MX proof

Goal:
- prove the provider side is active and MX points where expected

Action:
- verify provider domain active or verified
- run `dig emailgpt.io MX`
- compare MX against intended provider values

Capture:
- terminal output of `dig emailgpt.io MX`
- provider verified/active screenshot or note
- timestamp of verification

Continue only if:
- provider shows active/verified
- MX resolves correctly

If failed:
- **Pause**

---

## Stage 4: Webhook reachability check

Goal:
- prove the provider has a reachable public destination

Action:
- verify public webhook host responds cleanly
- if safe, run provider-side test or minimal manual probe
- watch logs for hit on the correct inbound path

Capture:
- path hit (`/inbound/mailgun` or `/inbound/sendgrid`)
- transport result or HTTP result if visible
- receipt timestamp if test probe used

Continue only if:
- no TLS/connectivity/404/502/timeout failure
- correct inbound path is visible in logs

If failed:
- **Pause** if no live exposure exists
- **Switch to manual intake** if live mail may arrive

---

## Stage 5: Happy-path live send

Goal:
- prove a valid inbound email can traverse provider to backend intake

Action:
- send one known-good test email to the prepared live address
- use a unique subject or test ID
- confirm provider accepts or forwards it

Capture:
- sender
- recipient
- subject / test ID
- send timestamp
- provider event or message id if available

Continue only if:
- provider accepted/forwarded the message
- app logs show inbound receipt on the expected endpoint

If failed:
- **Pause** and classify failure stage

---

## Stage 6: Persistence proof

Goal:
- confirm the accepted inbound message is stored exactly once

Action:
- inspect DB/admin view for the happy-path message
- verify exactly one inbound record exists
- verify subject/body/metadata are usable

Capture:
- DB row id or admin record reference
- exactly-once result yes/no
- persistence timestamp

Continue only if:
- one persisted inbound record exists and looks correct

If failed:
- **Switch to manual intake immediately** if live exposure exists
- otherwise **Pause**

---

## Stage 7: Negative-path live check

Goal:
- prove malformed or unknown-recipient behavior is visible, not silent

Action:
- send one negative-path test
- confirm explicit reject, fallback, or clear failure behavior

Capture:
- negative-path test identity
- visible failure or fallback proof
- timestamp of the result

Continue only if:
- the negative path is explicit and explainable

If failed:
- **Pause**

---

## Stage 8: Routing handoff proof

Goal:
- prove the message progressed beyond intake into routing logic

Action:
- inspect downstream routing signals for the happy-path message
- confirm `routing.payload_built`, `routing.dispatched`, or equivalent proof
- record route/fallback/reject outcome

Capture:
- routing trace excerpt
- routing outcome
- routing timestamp
- correlation id if available

Continue only if:
- the message can be traced from persistence into routing

If failed:
- **Switch to manual intake** if live exposure exists
- otherwise **Pause**

---

## Stage 9: First downstream success proof

Goal:
- prove the path is live end to end, not only partially configured

Action:
- verify the happy-path message produced a routed task, queue record, route decision, or equivalent downstream artifact

Capture:
- downstream record reference
- downstream outcome timestamp

Continue only if:
- at least one concrete downstream success artifact exists

If failed:
- **Switch to manual intake** and consider rollback if the live path remains unsafe

---

## Stage 10: Evidence handoff and outcome call

Goal:
- leave a complete first-live-attempt proof pack and explicit go/no-go decision

Action:
- fill the EMA-175 proof-pack template
- verify must-have proof is complete
- record PASS / FAIL / INCOMPLETE
- record continue / pause / manual intake / rollback decision
- hand off the captured pack for signoff conversion

Must-have handoff contents:
- MX proof
- provider route/host proof
- provider delivery proof
- webhook receipt proof
- persistence proof
- negative-path proof
- routing proof
- downstream success or exact failure-stage proof
- final decision and timestamps

Continue only if:
- proof pack is complete enough for a real go/no-go decision

If failed:
- outcome must be **INCOMPLETE** or **FAIL**, never implied success

## 7. Compact Stop Rules

Stop advancing immediately if any of these occur:
- provider choice or webhook target still ambiguous
- provider config cannot be saved cleanly
- MX resolves incorrectly
- webhook transport is broken or unstable
- accepted message does not persist exactly once
- negative-path behavior is silent
- routing handoff cannot be proven
- downstream task/outcome cannot be proven
- must-have proof pack items are missing

## 8. One-Screen Operator Checklist

```text
0. lock roles and provider choice
1. confirm internal precheck
2. apply provider + DNS changes
3. prove provider active + MX correct
4. prove webhook reachable
5. send happy-path live test
6. prove exactly-once persistence
7. run one negative-path test
8. prove routing handoff
9. prove first downstream success
10. complete proof pack and declare PASS / FAIL / INCOMPLETE
```

## 9. Compact Live Capture Template

```text
Inbound Live-Test Run Sheet

Window start:
Provider:
Webhook URL:
Driver:
CTO:
Evidence recorder:

Stage 1 precheck complete at:
Stage 2 provider config saved at:
Stage 3 MX/provider verified at:
Stage 4 webhook reachable at:

Happy-path test
- Sender:
- Recipient:
- Subject/Test ID:
- Send timestamp:
- Provider proof:
- Webhook proof:
- Persistence proof:
- Routing proof:
- Downstream proof:

Negative-path test
- Test type:
- Send timestamp:
- Failure/fallback proof:

Final outcome
- PASS / FAIL / INCOMPLETE
- Stop stage if not PASS:
- Decision taken: continue / pause / manual intake / rollback
- Decision owner:
- Decision timestamp:
- Missing proof items:
- Follow-up actions:
```

## 10. Relationship to Other Docs

- **EMA-169** gives the broader readiness sequence
- **EMA-175** defines the exact proof artifacts to capture
- **EMA-119** is the shorter command-sheet view
- **EMA-106** defines formal verification gates
- **EMA-112** defines continue/pause/manual/rollback decisions
- **EMA-97** handles incident triage when something breaks

## 11. Definition of Done

EMA-181 is complete when the team can run the first live inbound receive test from one operational sheet, capture proof at each gate, and hand the resulting evidence off without inventing sequence or documentation during the window.
