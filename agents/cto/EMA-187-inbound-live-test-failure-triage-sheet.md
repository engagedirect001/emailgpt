# EMA-187: Inbound Live-Test Failure Triage Sheet for First Receive Attempt

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Primary References:** EMA-181, EMA-175, EMA-97, EMA-112, EMA-106

## 1. Objective

Provide a real-time failure triage sheet for the **first live inbound receive attempt**.

This document is the failure-handling companion to the live-test run sheet. It is designed for the moment a live test does **not** behave as expected and the team needs to respond without improvising.

It answers one question:

**If the first live receive attempt fails at any stage, what should the team check immediately, what proof should be captured, who owns the next move, and should the team continue, pause, switch to manual intake, or roll back?**

## 2. When to Use This

Use this sheet when:
- the first live inbound receive attempt is in progress or has just failed
- a gate in EMA-181 does not pass clearly
- the team needs to isolate the failure stage fast
- the team needs a real-time containment decision

Do not use this as the main run sheet. Use EMA-181 to run the window, and use this document when a stage breaks or becomes ambiguous.

## 3. Operating Rule

When a live test fails:
1. stop advancing the run sheet
2. classify the failed stage
3. capture the minimum evidence before changing too much
4. choose the smallest safe containment action
5. re-test the smallest repaired stage first
6. only then re-run the end-to-end happy path

Do not keep advancing the cutover sequence while the failed stage is still ambiguous.

## 4. Live Failure Roles

| Role | Responsibility |
|---|---|
| CTO | classify failure stage, call technical next step, decide continue/pause/manual/rollback recommendation |
| Founder / operator | fix provider or DNS-side problems and approve rollback-impacting changes |
| Evidence recorder | capture timestamps, screenshots, failing signals, chosen containment, and retest results |

## 5. Immediate Failure Capture Block

Before deeper debugging, record these once:

```text
Failure capture block
- Window timestamp:
- Stage that failed:
- Sender:
- Recipient:
- Subject / Test ID:
- Provider:
- Expected result:
- Actual observed result:
- Live exposure risk: yes / no
- Decision owner:
```

This prevents the first failure from turning into an untraceable anecdote.

## 6. Failure Stages to Classify First

Use one of these stages only:
1. provider or DNS state
2. webhook transport
3. accepted message but no persistence
4. negative-path handling failure
5. routing handoff failure
6. downstream success/task creation failure
7. multi-stage ambiguity

## 7. Stage-by-Stage Triage Sheet

## Stage A: Provider or DNS state failure

Typical symptoms:
- provider domain not verified
- route/host not active
- `dig emailgpt.io MX` wrong
- provider route points to wrong webhook URL
- provider accepted state is unclear

Immediate checks:
- verify provider domain active/verified status
- verify route/host target matches exact webhook URL
- run `dig emailgpt.io MX`
- compare MX against intended provider values

Capture:
- provider status screenshot or note
- route/host screenshot or note
- `dig` output
- timestamp of the check

Owner:
- Founder / operator for provider or DNS fixes
- CTO for target-value verification

Decision guidance:
- **Pause** if no live exposure exists yet
- **Switch to manual intake** if live mail may arrive and provider state is unreliable
- **Full rollback** only if live exposure exists and the current provider path is actively unsafe

Next smallest retest:
- re-run provider active + MX verification only

---

## Stage B: Webhook transport failure

Typical symptoms:
- provider forwarded or attempted delivery but no app log hit appears
- transport error, timeout, TLS issue, 404, or 502
- repeated non-2xx on `/inbound/mailgun` or `/inbound/sendgrid`

Immediate checks:
- verify public endpoint reachability
- confirm correct inbound endpoint path
- inspect app logs for transport or error responses
- verify whether provider saw timeout versus explicit non-2xx

Capture:
- provider delivery event
- endpoint/path used
- transport error or HTTP result if visible
- one relevant log excerpt
- timestamp of failure

Owner:
- CTO

Decision guidance:
- **Pause** if still in pre-exposure testing
- **Switch to manual intake** if live mail may already arrive
- **Full rollback** if the provider is actively forwarding into a persistently broken endpoint

Next smallest retest:
- one minimal reachability probe or provider-side delivery test

---

## Stage C: Accepted but not persisted

Typical symptoms:
- provider forwarded successfully
- webhook appears accepted or reached app logs
- no `inbound_emails` record exists
- duplicate or malformed persistence behavior appears

Immediate checks:
- inspect logs for normalization or persistence errors
- confirm whether exactly one inbound record was created
- verify no duplicate rows exist for the same test
- confirm subject/body/metadata shape if a row exists

Capture:
- log excerpt around persistence
- DB row id or explicit absence of row
- exactly-once result
- timestamp of persistence check

Owner:
- CTO

Decision guidance:
- **Switch to manual intake immediately** if live exposure exists
- **Pause** if this is still contained to a safe test window
- **Full rollback** is favored if accepted traffic cannot be stored reliably and live mail may continue

Next smallest retest:
- one fresh happy-path test through persistence only

---

## Stage D: Negative-path handling failure

Typical symptoms:
- unknown-recipient or malformed-input test disappears silently
- reject/fallback path is not explicit
- operator cannot explain what happened to the negative-path message

Immediate checks:
- inspect logs for reject/fallback events
- confirm whether a visible error or fallback path exists
- verify whether the message was persisted, rejected, or dropped silently

Capture:
- negative-path test identity
- one log or operator note showing the actual outcome
- timestamp of the negative-path check

Owner:
- CTO

Decision guidance:
- **Pause**
- do not call the live attempt healthy while failure handling is silent
- manual intake may still be appropriate if other stages are live and inbound requests could arrive

Next smallest retest:
- re-run one negative-path test only

---

## Stage E: Routing handoff failure

Typical symptoms:
- message persisted but no `routing.payload_built`, `routing.dispatched`, or equivalent signal
- routing outcome cannot be explained
- message appears to vanish between persistence and routing

Immediate checks:
- confirm persistence record exists
- inspect routing traces or equivalent downstream signals
- verify whether there was a route, fallback, reject, or no signal at all

Capture:
- persistence reference
- missing or present routing trace excerpt
- routing timestamp if any
- correlation id if available

Owner:
- CTO

Decision guidance:
- **Switch to manual intake** if live exposure exists
- otherwise **Pause**
- **Full rollback** is reasonable if the path is live and routing trust is broken broadly

Next smallest retest:
- one fresh happy-path test from persistence into routing only

---

## Stage F: Downstream success or task creation failure

Typical symptoms:
- routing appears to happen
- no routed task, queue item, or downstream execution artifact appears
- end-to-end success cannot be proven

Immediate checks:
- inspect downstream task or queue records
- verify whether routing ended in success, fallback, reject, or silent gap
- confirm whether the happy-path message advanced past routing

Capture:
- downstream record reference or explicit absence
- timestamp of downstream check
- operator note on whether user-visible handling would now require manual fallback

Owner:
- CTO

Decision guidance:
- **Switch to manual intake immediately** if live mail may arrive
- **Pause** if safely contained to a no-exposure window
- **Full rollback** if the automated path remains active and cannot produce trustworthy downstream handling

Next smallest retest:
- one fresh happy-path test from routing into downstream outcome only

---

## Stage G: Multi-stage ambiguity

Typical symptoms:
- more than one stage is unclear at once
- logs, provider state, and downstream evidence conflict
- the team cannot say where the message actually stopped

Immediate checks:
- stop additional traffic
- capture current provider signal, webhook signal, persistence state, and routing state
- reduce the question to the earliest clearly failing stage

Capture:
- one short timeline block with each stage marked known / unknown
- current containment decision and owner

Owner:
- CTO with Founder if rollback-impacting changes are possible

Decision guidance:
- **Switch to manual intake** if messages may arrive
- **Full rollback** is favored if the live automated path is active and the team cannot localize the failure safely
- **Pause** only if there is truly no live exposure risk

Next smallest retest:
- the earliest stage that can be tested in isolation

## 8. Compact Continue / Pause / Manual / Rollback Table

| Failure stage | Continue | Pause | Manual intake | Full rollback |
|---|---|---|---|---|
| Provider or DNS state issue |  | Yes | Maybe if live | Maybe if unsafe live path |
| Webhook transport broken |  | Yes | Yes if live | Yes if persistent live failure |
| Accepted but not persisted |  | Maybe | Yes | Yes if live |
| Negative-path silent failure |  | Yes | Maybe | Rare |
| Routing handoff missing |  | Yes | Yes if live | Maybe |
| No downstream success artifact |  | Maybe | Yes | Yes if live |
| Multi-stage ambiguity |  | Maybe | Yes | Yes if live |

## 9. Evidence to Capture Per Failure

At minimum, every failed live test should leave:
- test identity block
- failed stage classification
- provider state or provider event note
- webhook evidence or explicit absence
- persistence evidence or explicit absence
- routing evidence or explicit absence
- containment decision
- decision owner
- timestamp of decision
- planned retest stage

## 10. Compact Live Triage Template

```text
Inbound Live-Test Failure Triage

Failure capture
- Stage failed:
- Sender:
- Recipient:
- Subject/Test ID:
- Provider:
- Expected result:
- Actual result:
- Live exposure risk: yes / no

Checks run
- Provider/DNS check:
- Webhook check:
- Persistence check:
- Routing check:
- Downstream check:

Evidence captured
- Provider proof:
- Webhook proof:
- Persistence proof:
- Routing proof:
- Downstream proof:

Decision
- Classification:
- Decision: continue / pause / manual intake / rollback
- Decision owner:
- Decision timestamp:
- Smallest retest stage:
- Follow-up action:
```

## 11. Relationship to Other Docs

- **EMA-181** is the main live-test run sheet
- **EMA-175** defines the proof pack to gather during the first live attempt
- **EMA-97** provides the broader inbound incident-response structure
- **EMA-112** gives the rollback-choice matrix
- **EMA-106** defines the forward verification gates

## 12. Definition of Done

EMA-187 is complete when the team can take the first failed live inbound test, classify the failure quickly, capture the right evidence, assign the right owner, and choose continue / pause / manual intake / rollback without improvising the triage path.
