# EMA-25, Alpha Implementation Sprint Board

## Goal
Turn the completed EMA-17 through EMA-24 PRDs into an execution-ready alpha board with a clear build order, cutline, and owner map.

## Alpha principle
Ship the smallest version that can reliably handle one inbound email, produce a scoped quote, route the task to the right executor, verify output quality, and safely settle payment.

## Recommended build sequence

| Slice | Owner | Depends on | Alpha scope | Acceptance signal | Cut if constrained? |
|---|---|---|---|---|---|
| 1. Email intake and task spec extraction | CTO + CPO | None | Receive inbound email, parse task spec, extract constraints, trigger clarification loop | 80%+ of test emails convert into structured task specs with no manual schema rewrite | No |
| 2. Clarification and quote packaging | CPO + CRO | Slice 1 | Max 2 clarification rounds, normalized quote request payload, confidence tier attached | User receives a clear quote package with scope, ETA, price, and confidence | No |
| 3. Routing MVP and executor handoff | CTO | Slices 1-2 | Route between first-party AI, invite-only partner agents, and manual human fallback | Same task spec can be handed to one of the three executor classes with explicit routing reason | No |
| 4. Manual quote ops and confidence calibration | CRO | Slices 1-3 | Human-reviewed pricing/confidence workflow before full automation | Team can produce consistent quotes and log outcomes for calibration improvement | No |
| 5. Payment authorization and payout hold | COO | Slices 2-4 | Stripe Connect auth/capture, delayed payout, refund and dispute path | Successful end-to-end payment test with delayed settlement and manual refund path | No |
| 6. Acceptance and exception handling | CPO + COO | Slices 3-5 | Email-based acceptance, timeout behavior, rejection/escalation flow | Completed task can be accepted, disputed, or escalated without ad hoc operator logic | No |
| 7. Trust and safety enforcement | CTO + COO | Slices 1-6 | Injection defense, outbound filtering, abuse checks, restricted task rejection | Unsafe tasks are blocked before quote or send | No |
| 8. Reputation logging and lightweight ops UI | CTO + CPO | Slices 3-7 | Minimal reputation event capture and exception visibility, not full platform UI | Operator can inspect failures and see executor outcome history | Yes, narrow to internal-only tooling |
| 9. Partner onboarding packet and launch narrative | CMO | Slices 3-7 | Minimal partner pack aligned to actual alpha workflow | One real partner conversation can be run from the materials alone | Yes |

## Alpha must-haves
1. Inbound email routing and structured task spec.
2. Clarification loop with clear quote package.
3. Routing MVP with at least one path each for first-party AI, partner agent, and manual fallback.
4. Manual quote-ops workflow with logged confidence reasoning.
5. Stripe auth/capture plus delayed payout hold.
6. Email-based acceptance and exception handling.
7. Trust and safety guardrails at intake and outbound execution.

## Beta or defer cuts
1. Full auction sophistication beyond basic quote collection.
2. Broad reputation graph visualizations.
3. Rich authenticated exception web UI beyond internal operator tooling.
4. Large-scale partner onboarding automation.
5. Automatic assignment for human providers in low-confidence scenarios.

## Cross-functional blockers to watch
1. **Spec-to-quote handoff ambiguity**: if task specs are inconsistent, pricing and routing both degrade.
2. **Routing scope creep**: alpha should prefer deterministic routing logic over general orchestration.
3. **Payments vs acceptance timing**: payout release rules must align with dispute and acceptance windows.
4. **Safety vs UX friction**: clarification loops and safety checks cannot turn every task into manual review.
5. **Operator burden**: if alpha requires too many bespoke human interventions, launch quality will be noisy.

## Recommended next-step package by exec
- **CTO:** lock the MVP boundary for slices 1, 3, and 7, then sequence engineering work around deterministic handoffs.
- **CPO:** define the exact spec schema, clarification prompts, and email acceptance states.
- **COO:** operationalize payments, disputes, and exception ownership for day-1 alpha.
- **CRO:** run manual quoting and confidence calibration before automation is trusted.
- **CMO:** align partner onboarding and market narrative to the actual alpha workflow, not future-state ambitions.

## Suggested sprint framing
### Sprint A, Foundation
- Slices 1-2
- Exit criteria: structured task spec plus quote-ready package

### Sprint B, Execution path
- Slices 3-4
- Exit criteria: quote can route to executor with logged confidence rationale

### Sprint C, Commercial safety
- Slices 5-7
- Exit criteria: payment, acceptance, and safety controls work end to end

### Sprint D, Launch support
- Slices 8-9
- Exit criteria: internal exception visibility and partner-facing launch materials exist

## Executive readout
If capacity tightens, do not cut intake, routing, payments, acceptance, or safety. Cut UI polish, advanced reputation features, and partner automation first.