# EMA-163: Inbound Cutover Dependency Map from DNS Access to Live Receive Proof

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Primary References:** EMA-90, EMA-106, EMA-119, EMA-126, EMA-133, EMA-112, EMA-97

## 1. Objective

Map the exact dependency chain from founder-controlled DNS and provider access through the first proven live inbound receive result.

This document is not another runbook. It is the dependency view that shows:
- what must happen before what
- which steps are internal vs external
- which steps are reversible vs risky
- where the first founder or operator decision is required

## 2. Outcome to Reach

The inbound blocker path is complete only when the team can prove:
1. the domain is pointed at the intended provider
2. the provider is forwarding to the intended webhook
3. the backend receives the webhook
4. the message persists exactly once
5. routing handoff is visible
6. the first valid inbound message produces a routed task or equivalent downstream success

## 3. Dependency Chain at a Glance

```text
Founder access to DNS/provider
  -> provider/domain setup can be performed
  -> MX + route/host config can be applied
  -> provider can accept inbound mail for @emailgpt.io
  -> provider can forward to EmailGPT webhook
  -> public webhook endpoint must be reachable
  -> parser/normalization must succeed
  -> inbound persistence must succeed exactly once
  -> known-recipient routing handoff must be visible
  -> first routed task or equivalent downstream success must be visible
  -> inbound can be declared proven live
```

## 4. Dependency Table

| Seq | Dependency step | Depends on | Owner type | Internal / External | Reversible? | Proof of completion |
|---|---|---|---|---|---|---|
| 1 | DNS access to `emailgpt.io` | founder/operator credentials | Founder | External | N/A | login/access confirmed |
| 2 | Provider account access (Mailgun preferred, SendGrid fallback) | provider credentials | Founder | External | N/A | login/access confirmed |
| 3 | Chosen provider decision | 1, 2 | Founder + CTO | Mixed | Yes | provider selected |
| 4 | Production webhook URL confirmed | environment readiness | CTO | Internal | Yes | exact HTTPS URL recorded |
| 5 | Public TLS and endpoint reachability confirmed | 4 | CTO | Internal | Yes | successful public reachability check |
| 6 | Logs and DB visibility ready | environment readiness | CTO / operator | Internal | Yes | live log + persistence checks available |
| 7 | Known-good test recipient exists | recipient/routing setup | CTO | Internal | Yes | test address recorded |
| 8 | Provider domain setup entered | 1, 2, 3 | Founder | External | Yes | provider domain present |
| 9 | MX / SPF and related provider DNS values applied | 1, 3, 8 | Founder | External | Yes, with propagation delay | DNS values entered |
| 10 | Provider route/host points to exact webhook | 3, 4, 8 | Founder + CTO | Mixed | Yes | active route/host proof |
| 11 | Provider domain/route verifies active | 8, 9, 10 | Provider system | External | Yes | provider active/verified state |
| 12 | MX resolves to intended provider | 9 | DNS propagation | External | Yes, with propagation delay | `dig emailgpt.io MX` output |
| 13 | Provider can deliver test traffic to webhook | 5, 10, 11, 12 | Provider + backend | Mixed | Yes | provider-forwarded webhook hit |
| 14 | Parser and normalization succeed | 13 | CTO | Internal | Yes | accepted happy-path test |
| 15 | Inbound record persists exactly once | 14, 6 | CTO | Internal | Yes | persistence proof |
| 16 | Negative-path failure is visible | 13, 6 | CTO | Internal | Yes | explicit unknown-recipient or malformed result |
| 17 | Routing handoff is visible | 15 | CTO | Internal | Yes | routing trace / event |
| 18 | First routed task or equivalent downstream success appears | 17 | CTO | Internal | Yes | task / queue / downstream record |
| 19 | Evidence packet is complete | 12-18 | CTO / operator | Internal | Yes | EMA-126 evidence set |
| 20 | Final GREEN / NOT GREEN signoff decision | 19 | Founder + CTO | Mixed | Yes | EMA-133 signoff result |

## 5. Earliest Founder or Operator Decision Point

The earliest true decision gate is **Step 3: chosen provider decision**.

Why this is the first real decision:
- DNS and provider access are prerequisites, but they are access dependencies, not technical choices
- once access exists, the team must choose whether to proceed with **Mailgun** or **SendGrid fallback**
- that choice determines the MX values, provider UI steps, webhook path used, and rollback specifics

The earliest operator readiness decision comes immediately after that:
- **Step 4 through Step 7** must be confirmed before any external DNS/provider change is made
- if webhook URL, TLS, logs, DB visibility, or test recipient are not ready, cutover should not start

## 6. External vs Internal Dependency Split

## 6.1 External dependencies

These are outside direct CTO control and are the main blockers on the path:
- DNS access for `emailgpt.io`
- provider account access
- provider verification state
- DNS propagation timing
- provider ability to forward inbound traffic

## 6.2 Internal dependencies

These are under team control and can be staged before access is granted:
- webhook URL confirmation
- endpoint reachability
- TLS validity
- logs and DB visibility
- known test recipient setup
- replay pack readiness
- verification, rollback, evidence, and signoff artifacts
- routing visibility and first-task verification path

## 7. Reversibility Map

## 7.1 Easy to reverse

These are low-risk and should be prepared first:
- choosing provider before cutover starts
- confirming webhook URL
- staging logs and DB checks
- preparing tests and evidence templates
- adjusting route/host configuration before live traffic

## 7.2 Reversible, but with coordination cost

These require care because propagation or live exposure can create timing risk:
- changing MX records
- enabling provider route/host rules
- changing the production webhook target after provider setup

## 7.3 High-risk if left ambiguous

These are the stages where the team should prefer pause, manual intake, or rollback over optimism:
- provider accepted mail but webhook is unreachable
- webhook accepted request but no persistence exists
- persisted message disappears before routing
- first routed task cannot be proven

Those are the points where **visibility matters more than staying automated**, consistent with EMA-112.

## 8. Critical Path Only

If the team wants the shortest path to proof, the critical path is:

1. founder provides DNS access and provider access
2. choose provider, default Mailgun
3. confirm production webhook URL, TLS, logs, DB, test recipient
4. enter provider domain + route and apply MX
5. wait until provider active and MX resolves correctly
6. send one happy-path test
7. prove webhook receipt
8. prove exactly-once persistence
9. prove routing handoff
10. prove first routed task
11. capture negative-path evidence
12. complete signoff

Everything else is supportive, not on the shortest proof path.

## 9. Where the Standing Blocker Actually Lives

The long-standing inbound blocker is not primarily in parser design or signoff docs now.

It sits at the boundary between:
- **external access**: DNS/provider credentials and provider activation
- **live execution**: actually applying the provider and DNS changes in a real cutover window

That means the remaining block on EMA-53 is best described as:
- **founder-controlled access + live execution dependency**, with the internal readiness work now largely staged

## 10. Recommended Use of This Map

Use this dependency map in three ways:

1. **Before cutover**
   - confirm which dependencies are already satisfied
   - isolate which remaining blockers are truly external

2. **During planning**
   - keep work focused on the next unsatisfied dependency, not on already-complete internal docs

3. **During execution**
   - if the cutover stalls, identify the exact broken dependency and jump to:
   - EMA-119 for live commands
   - EMA-106 for verification gates
   - EMA-112 for continue/pause/manual/rollback choice
   - EMA-97 for incident handling

## 11. Minimal Dependency Snapshot for Founder Review

If the founder wants the shortest blocker summary, it is this:

```text
Remaining external dependencies to prove inbound live:
1. DNS access to emailgpt.io
2. Mailgun or SendGrid account access
3. provider choice confirmation
4. live cutover window to apply MX + route settings

Internal dependencies already mostly staged:
- webhook/cutover runbook
- verification checklist
- rollback matrix
- evidence checklist
- signoff form

Proof of success still required after access is granted:
- webhook receipt
- exactly-once persistence
- visible routing handoff
- first routed task
```

## 12. Definition of Done

EMA-163 is complete when the team can see the inbound blocker path as one dependency chain, clearly separated into:
- external access dependencies
- internal readiness dependencies
- reversible configuration steps
- final proof-of-live gates

This map is meant to reduce thrash and make the next real blocker obvious.