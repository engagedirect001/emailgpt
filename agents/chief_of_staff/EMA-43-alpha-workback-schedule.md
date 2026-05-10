# EMA-43, Alpha Workback Schedule

## Purpose
Convert the current EmailGPT alpha artifact set into a concrete coordination plan from spec-ready to launch-ready.

## Assumption
The product direction and alpha operating model are now defined well enough that the next phase is execution sequencing, integration, and launch-readiness validation.

## Workback structure

### Phase 1, Lock the operating model
**Goal:** freeze the core alpha workflow so implementation does not drift.

| Milestone | Owner | Depends on | Output |
|---|---|---|---|
| Canonical task spec confirmed | CPO | EMA-32 | final task schema and clarification prompts |
| Execution lifecycle confirmed | CTO | EMA-33 | state machine and lifecycle events |
| Acceptance criteria baseline confirmed | CPO | EMA-41 | reusable QA and acceptance library |
| Payment/dispute policy confirmed | COO | EMA-39 | settlement policy matrix |

**Risk to watch:** teams building to different assumptions around acceptance, disputes, or payout timing.

### Phase 2, Sequence implementation
**Goal:** make the engineering and ops handoffs explicit.

| Milestone | Owner | Depends on | Output |
|---|---|---|---|
| Intake and quote payload handoff aligned | CTO + CPO + CRO | Phase 1 | spec-to-quote implementation handoff |
| Routing and event ownership aligned | CTO | EMA-40, EMA-45 | milestone plan for routing, logging, and executor handoff |
| Quote review and escalation process aligned | CRO | EMA-30, EMA-36, EMA-45 | quote ops workflow in practice |
| Exception and settlement workflows aligned | COO | EMA-34, EMA-39 | runbook plus settlement handling |

**Risk to watch:** engineering path gets blocked by undefined ops rules, or ops path gets blocked by missing product states.

### Phase 3, Validate launch surfaces
**Goal:** ensure external promise matches internal reality.

| Milestone | Owner | Depends on | Output |
|---|---|---|---|
| Founder decision memo ready | CEO | EMA-37, EMA-42 | concise launch-governance view |
| Customer narrative aligned to actual flow | CMO | EMA-38, EMA-44 | launch narrative and FAQ |
| Partner/customer trust language reviewed against exception policies | CMO + COO | EMA-39, EMA-44 | externally safe promise set |

**Risk to watch:** messaging outruns actual alpha behavior.

### Phase 4, Launch-readiness review
**Goal:** run the final internal alpha readiness check.

| Milestone | Owner | Depends on | Output |
|---|---|---|---|
| Operating review template filled with current evidence | Chief of Staff | EMA-35 plus all prior phases | weekly launch-readiness review |
| Hard gates reviewed | CEO + Chief of Staff | all major artifacts | go / cut / delay recommendation |
| Open blockers assigned owners and dates | Chief of Staff | review meeting | final dependency tracker |

## Recommended timing model
### This week
1. Freeze the operating model artifacts, spec, lifecycle, acceptance, settlement.
2. Convert documentation into implementation milestones and handoffs.
3. Identify any missing owner or unresolved dependency.

### Next week
1. Validate the integration between intake, quote, routing, acceptance, and disputes.
2. Review whether messaging and customer promise still match real workflow.
3. Fill the operating review template with evidence from implementation progress.

### Pre-launch gate
1. Review hard launch gates only.
2. Cut anything nonessential that threatens reliable alpha execution.
3. Confirm owner for exceptions, disputes, refund handling, and payout release.

## Critical dependencies
1. **CPO to CTO:** canonical task spec and acceptance library must be stable before downstream instrumentation hardens.
2. **CTO to COO:** lifecycle and event model must be stable before exception and payout operations are finalized.
3. **CRO to CMO:** quote approval and calibration rules must inform any customer-facing confidence language.
4. **COO to CEO:** settlement and dispute policy must be understood before final launch posture is set.

## Likely blocking handoffs
- ambiguity around when acceptance auto-completes
- disagreement on payout hold release conditions
- mismatch between trust messaging and actual manual intervention level
- lack of one owner on cross-functional launch gates

## Coordination rule
If a milestone is blocked for more than one review cycle, Chief of Staff should escalate immediately and force either a cut, explicit workaround, or dated owner commitment.

## Definition of ready-to-launch
- the alpha workflow is frozen enough to implement consistently
- each critical handoff has an owner
- customer promise is aligned to operational reality
- exception and settlement behavior are explicit
- open risks are visible and attached to a mitigation or cut decision