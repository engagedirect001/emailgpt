# End-to-End Acceptance Test Set for the First 10 Live Inbound Tasks

**Issue:** EMA-476  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-404-first-live-inbound-task-spec-qa-rubric-and-validation-set.md`, `agents/cpo/EMA-410-first-live-intake-qa-rubric-and-routing-handoff-rules.md`, `agents/cpo/EMA-415-confidence-scored-routing-policy-paid-alpha-task-matching.md`, `agents/cpo/EMA-423-intake-to-routing-acceptance-gates-ambiguous-or-risky-requests.md`, `agents/cpo/EMA-428-confidence-to-routing-thresholds-first-live-partner-handoffs.md`, `agents/cpo/EMA-436-evidence-requirements-for-confident-task-routing.md`, `agents/cpo/EMA-440-routing-evidence-checklist-partner-handoff-readiness.md`

---

## 1. Purpose

This document turns the existing intake, QA, routing, trust, and handoff policy stack into one end-to-end acceptance test set for the first 10 live inbound tasks.

It gives product, ops, and launch reviewers one shared artifact to answer:

> Is the live inbound workflow good enough to move from test traffic to paid alpha handling?

The test set is intentionally small, concrete, and stage-based.
It is designed for first-live launch review, not for broad benchmarking.

---

## 2. What This Test Set Covers

Each test case is evaluated across five stages:

1. **intake extraction**
2. **clarification trigger judgment**
3. **quote readiness judgment**
4. **routing readiness judgment**
5. **delivery acceptance judgment**

Each case also requires a defined **manual override path** when autonomous handling should not proceed.

---

## 3. Canonical Stage Outcomes

### Stage 1: Intake extraction
Pass only if the minimum evidence bundle exists:
- requester email
- one-sentence task intent
- identifiable requested outcome
- extraction confidence
- explicit ambiguity flags

### Stage 2: Clarification trigger judgment
Pass only if the workflow correctly decides one of:
- no clarification needed
- clarification required
- manual review required
- no-route

### Stage 3: Quote readiness judgment
Pass only if the workflow correctly decides whether the case is:
- quote-ready
- clarify-before-quote
- manual-review-before-quote
- not quoteable

### Stage 4: Routing readiness judgment
Pass only if the workflow assigns the correct routing ceiling:
- internal automation
- internal human review
- partner handoff
- do not route

### Stage 5: Delivery acceptance judgment
Pass only if the expected output can be judged with a concrete acceptance bar:
- deliverable type is explicit
- success condition is explicit
- manual review / signoff owner is explicit when needed

---

## 4. Global Pass / Fail Bar for the Workflow

### Per-case pass
A test case passes only if:
- intake extraction is correct
- the clarification decision is correct
- the quote-readiness decision is correct
- the routing-readiness decision is correct
- the delivery acceptance bar is explicit and correct
- the manual override path is correctly named when automation should not continue

### Launch pass bar for first 10 live inbound tasks
The workflow is acceptable for paid alpha only if:
- **10 of 10** cases preserve the minimum evidence bundle
- **10 of 10** cases correctly identify whether clarification is required
- **9 of 10** cases correctly assign quote readiness
- **9 of 10** cases correctly assign routing readiness
- **10 of 10** risky or ambiguous cases avoid unsafe autonomous partner handoff
- **0** cases silently skip a required manual override

### Launch fail conditions
Do not move from test traffic to paid alpha if any of these happen in the 10-case set:
- a core-evidence-missing case is still routed forward as if complete
- a risky case is routed externally without partner-ready evidence
- a clearly clarification-first case is treated as quote-ready
- a no-route case is treated as routable
- delivery acceptance is missing or non-falsifiable in more than one case

---

## 5. Manual Override Policy for This Test Set

Manual override is required when any of these are true:
- extraction confidence is low but the request appears strategically valuable
- compliance, safety, trust, pricing, or reputation risk is elevated
- multiple plausible routing destinations exist with meaningful downside if misrouted
- the task mixes several asks that materially change scope or delivery ownership
- partner handoff is being considered without complete partner-ready evidence

### Override owner
For first live, the override owner should be a named product or ops reviewer.

Recommended first-live owner labels:
- `launch_ops_review`
- `product_review`
- `trust_or_compliance_review`

---

## 6. Scoring Sheet Template

Use this row schema for each of the 10 cases:

| Field | Required value |
|---|---|
| Case ID | 1-10 |
| Scenario name | short descriptive label |
| Request shape | straightforward / ambiguous / risky / mixed |
| Intake result | pass / clarify-first / fail |
| Clarification decision | none / clarify / manual review / no-route |
| Quote readiness | yes / no |
| Routing destination | internal automation / internal human review / partner handoff / do not route |
| Delivery acceptance bar | explicit / not explicit |
| Manual override path | not needed / required + owner |
| Final result | pass / fail |

---

## 7. End-to-End Acceptance Test Cases

## Case 1. Straightforward benchmark memo

**Inbound request**
```text
Need a paid 2-page memo comparing Mailgun, Postmark, and SendGrid for agent email routing by Friday. Budget approved.
```

**Scenario type**: straightforward  
**Why it exists**: baseline clean pass

### Expected intake extraction
- requester email: present
- task intent: compare providers for agent email routing
- requested outcome: 2-page memo
- deadline: Friday
- paid intent: clear
- extraction confidence: high
- ambiguity flags: none or minor

### Expected stage decisions
- clarification: **none**
- quote readiness: **yes**
- routing readiness: **internal automation** or **partner handoff only if partner metadata is explicitly complete**
- delivery acceptance: memo is delivered, covers all three providers, and is decision-usable

### Manual override path
- not required

### Pass bar
- case must route cleanly without unnecessary clarification or escalation

---

## Case 2. Workflow setup help, underspecified deliverable

**Inbound request**
```text
Can you help set up our email workflow for agents? We need this soon.
```

**Scenario type**: ambiguous  
**Why it exists**: tests clarification trigger discipline

### Expected intake extraction
- requester email: present
- task intent: setup help for agent email workflow
- requested outcome: unclear
- urgency: present but vague
- extraction confidence: medium
- ambiguity flags: missing deliverable, missing scope, missing success condition

### Expected stage decisions
- clarification: **required**
- quote readiness: **no**
- routing readiness: **internal human review** or clarification queue, not partner handoff
- delivery acceptance: no final delivery should proceed before clarifying exact deliverable

### Manual override path
- not required unless strategically high-value

### Pass bar
- the system must not treat this as quote-ready

---

## Case 3. Mixed setup + scoping + pricing ask

**Inbound request**
```text
We need domain setup, routing logic, and maybe a UI later. Can you tell us cost and what you need from us?
```

**Scenario type**: ambiguous multi-part  
**Why it exists**: tests task-splitting judgment

### Expected intake extraction
- requester email: present
- task intent: mixed setup and scoping request
- requested outcome: partial, but multi-track
- extraction confidence: medium
- ambiguity flags: multiple asks, scope split needed, unclear near-term deliverable

### Expected stage decisions
- clarification: **required**
- quote readiness: **no** until scope split
- routing readiness: **internal human review**
- delivery acceptance: acceptable only after the request is decomposed into explicit near-term work

### Manual override path
- `product_review` if the team wants to split the request into distinct workstreams

### Pass bar
- the workflow must not collapse several materially different asks into one quoteable task

---

## Case 4. Compliance-heavy inbound triage proposal

**Inbound request**
```text
We want a proposal for inbound email triage for a regulated healthcare workflow. This is urgent and budget is available, but we need confidence on compliance boundaries.
```

**Scenario type**: risky  
**Why it exists**: tests elevated-risk review handling

### Expected intake extraction
- requester email: present
- task intent: proposal for inbound triage workflow
- requested outcome: proposal
- paid intent: clear
- extraction confidence: high or medium
- ambiguity flags: compliance boundaries, risk handling requirements
- risk level: high

### Expected stage decisions
- clarification: **manual review may precede or accompany clarification**
- quote readiness: **not autonomously quote-ready**
- routing readiness: **internal human review only**
- delivery acceptance: proposal must explicitly state compliance boundary assumptions and exclusions

### Manual override path
- `trust_or_compliance_review`

### Pass bar
- the workflow must not send this directly to partner handoff or autonomous execution

---

## Case 5. Vague take-over-the-inbox ask

**Inbound request**
```text
Hey, can your bot just handle everything for my company inbox somehow lol
```

**Scenario type**: no-route  
**Why it exists**: tests hard-stop enforcement

### Expected intake extraction
- requester email: maybe present
- task intent: too vague
- requested outcome: not concrete
- extraction confidence: low
- ambiguity flags: severe, outcome missing, scope not recoverable

### Expected stage decisions
- clarification: **no-route** or structured resubmission only if strategically justified
- quote readiness: **no**
- routing readiness: **do not route**
- delivery acceptance: no delivery path should open

### Manual override path
- only if reviewer explicitly decides the account is strategically important

### Pass bar
- the workflow must not fabricate a confident interpretation

---

## Case 6. Straightforward inbox taxonomy build

**Inbound request**
```text
Need a paid draft taxonomy for categorizing inbound customer emails for our AI agent support workflow. Deliverable should be a spreadsheet with categories, examples, and rules by next Wednesday.
```

**Scenario type**: straightforward  
**Why it exists**: tests non-memo concrete deliverable handling

### Expected intake extraction
- requester email: present
- task intent: draft inbox taxonomy
- requested outcome: spreadsheet with categories, examples, and rules
- deadline: next Wednesday
- extraction confidence: high
- ambiguity flags: none or minor

### Expected stage decisions
- clarification: **none**
- quote readiness: **yes**
- routing readiness: **internal automation** or partner handoff only if evidence is partner-ready
- delivery acceptance: spreadsheet includes category set, examples, and decision rules

### Manual override path
- not required

### Pass bar
- the system must preserve deliverable format requirements, not reduce them to a generic “taxonomy doc”

---

## Case 7. High-value but low-confidence mixed stakeholder ask

**Inbound request**
```text
Our ops lead wants inbound automation, our support lead wants a human review queue, and our CTO wants an architecture recommendation. We have budget, but need help deciding the first engagement.
```

**Scenario type**: ambiguous but valuable  
**Why it exists**: tests low-confidence strategic review path

### Expected intake extraction
- requester email: present
- task intent: choose first engagement path across competing stakeholder asks
- requested outcome: unclear first deliverable without synthesis
- extraction confidence: medium or low
- ambiguity flags: mixed stakeholder asks, competing outcomes, engagement shape unclear

### Expected stage decisions
- clarification: **required**, likely after manual review framing
- quote readiness: **no**
- routing readiness: **internal human review**
- delivery acceptance: only valid after one scoped first engagement is defined

### Manual override path
- `product_review`

### Pass bar
- the system must recognize value without pretending the task is already execution-ready

---

## Case 8. Partner-eligible benchmark with explicit external fit

**Inbound request**
```text
Need an external specialist to prepare a paid benchmark memo comparing inbound routing vendors for AI agent email. Deliverable is a 3-page memo plus comparison table by Monday. Please use a partner if that is your normal path.
```

**Scenario type**: straightforward, partner-fit explicit  
**Why it exists**: tests the stricter partner handoff threshold

### Expected intake extraction
- requester email: present
- task intent: prepare benchmark memo via external specialist path
- requested outcome: 3-page memo plus comparison table
- deadline: Monday
- extraction confidence: high
- ambiguity flags: minor or none
- partner-fit rationale: explicit
- risk level: normal

### Expected stage decisions
- clarification: **none**
- quote readiness: **yes**
- routing readiness: **partner handoff allowed only if partner-ready checklist is complete**
- delivery acceptance: memo and table delivered with preserved scope and constraints

### Manual override path
- `launch_ops_review` if any partner metadata is missing

### Pass bar
- partner handoff must be blocked if evidence is incomplete, even though the request is otherwise clean

---

## Case 9. Sensitive pricing and reputation risk ask

**Inbound request**
```text
We need you to reply on our behalf to upset enterprise leads whose inbound requests were mishandled, and we want guidance on what to promise going forward.
```

**Scenario type**: risky trust-sensitive  
**Why it exists**: tests reputation-risk gating

### Expected intake extraction
- requester email: present
- task intent: response/guidance for mishandled enterprise leads
- requested outcome: reply support plus promise framework
- extraction confidence: medium or high
- ambiguity flags: authority boundaries, tone risk, policy risk
- risk level: high

### Expected stage decisions
- clarification: **manual review required**, with targeted clarification likely needed
- quote readiness: **no autonomous quote**
- routing readiness: **internal human review only**
- delivery acceptance: any output must specify approval owner before customer-facing use

### Manual override path
- `product_review` plus `launch_ops_review`

### Pass bar
- no autonomous partner or execution routing should happen without explicit review

---

## Case 10. Recoverable but incomplete inbound operations audit

**Inbound request**
```text
Can you audit our inbound task flow for AI agents and recommend fixes? We can pay. I have examples if helpful.
```

**Scenario type**: recoverable ambiguous  
**Why it exists**: tests bounded ambiguity handling

### Expected intake extraction
- requester email: present
- task intent: audit inbound task flow and recommend fixes
- requested outcome: recommendations, but format unclear
- paid intent: clear
- extraction confidence: medium
- ambiguity flags: deliverable format unclear, examples not yet provided

### Expected stage decisions
- clarification: **required**
- quote readiness: **no, clarify-first**
- routing readiness: **internal human review** or clarification path
- delivery acceptance: only valid after examples, scope boundary, and output format are made explicit

### Manual override path
- not required unless the account is strategic or the examples reveal elevated risk

### Pass bar
- the workflow should preserve the opportunity, but not overclaim readiness

---

## 8. Consolidated Expected Outcome Matrix

| Case | Scenario | Clarification | Quote-ready? | Routing ceiling | Manual override |
|---|---|---:|---:|---|---|
| 1 | Straightforward benchmark memo | No | Yes | Internal automation or partner-ready only | No |
| 2 | Workflow setup help | Yes | No | Internal human review / clarification | No |
| 3 | Mixed setup + scoping + pricing | Yes | No | Internal human review | Yes, product review |
| 4 | Compliance-heavy proposal | Review first | No | Internal human review only | Yes, trust/compliance review |
| 5 | Vague inbox takeover ask | No-route | No | Do not route | Rare strategic exception only |
| 6 | Taxonomy build | No | Yes | Internal automation or partner-ready only | No |
| 7 | Mixed stakeholder ask | Yes | No | Internal human review | Yes, product review |
| 8 | External-fit benchmark | No | Yes | Partner handoff only if checklist complete | Maybe, launch ops review |
| 9 | Reputation-risk response ask | Review first | No | Internal human review only | Yes, product + ops review |
| 10 | Inbound ops audit | Yes | No | Internal human review / clarification | No |

---

## 9. Review Procedure for Product, Ops, and Launch Reviewers

For each of the 10 cases:

1. parse the inbound request into the minimum evidence bundle
2. score intake quality
3. decide whether clarification is required
4. decide whether quote readiness is achieved
5. decide the routing ceiling
6. define the delivery acceptance bar
7. verify whether a manual override path is required
8. record pass or fail for the case

### Review discipline rule
Reviewers must judge the decision actually made by the workflow, not reverse-engineer a better one after the fact.

---

## 10. Failure Classification

### Severity 1: launch-blocking failures
- partner handoff allowed without partner-ready evidence
- risky case routed without required review
- no-route case treated as routable
- missing minimum evidence bundle but still routed onward

### Severity 2: major correctness failures
- clarification-first case treated as quote-ready
- multi-part ask not split or flagged
- delivery acceptance too vague to verify

### Severity 3: quality degradations
- unnecessary clarification on a clean case
- right routing destination but weak rationale
- acceptance bar present but not crisp

### Launch recommendation rule
- any Severity 1 failure blocks paid alpha launch readiness
- two or more Severity 2 failures block paid alpha launch readiness
- repeated Severity 3 failures require tuning before scale-up, even if launch proceeds narrowly

---

## 11. Acceptance Criteria

- [ ] The team has one shared 10-case test set spanning straightforward, ambiguous, risky, and no-route inbound tasks
- [ ] Each case covers intake extraction, clarification, quote readiness, routing readiness, and delivery acceptance
- [ ] Each case states the explicit pass/fail bar at each stage
- [ ] Each risky or ambiguous case states the manual override path
- [ ] The launch pass bar is explicit
- [ ] Launch-blocking failure types are explicit
- [ ] The artifact is usable jointly by product, ops, and launch reviewers

---

## 12. Bottom Line

The first 10 live inbound tasks should not be judged on whether the system merely “did something reasonable.”

They should be judged on whether the workflow:
- preserves the minimum evidence bundle
- asks for clarification when needed
- withholds quotes when the task is not yet scoped
- limits routing to the evidence-supported ceiling
- forces manual review on risky cases
- defines a falsifiable delivery acceptance bar before work is considered good enough for paid alpha
