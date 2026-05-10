# EMA-33, Alpha Execution State Machine

## Purpose
Define one canonical lifecycle for EmailGPT alpha from inbound request through payout release.

## Design principle
Use the smallest shared state model that product, engineering, and ops can all follow. Alpha may still include manual steps, but the system should expose the same state transitions whether the action is automated or operator-driven.

## Canonical states

| State | Meaning | Owner | Exit trigger |
|---|---|---|---|
| `received` | Inbound email accepted and stored | Intake system | Parsing begins |
| `spec_drafting` | Task spec is being extracted from email thread | Intake system | Draft spec created |
| `clarification_needed` | Missing inputs or ambiguous scope require user response | Product flow / user | User replies or request timed out |
| `spec_ready` | Canonical task spec is complete enough to quote | Product system | Quote preparation starts |
| `quote_preparing` | Price, ETA, executor lane, and confidence are being prepared | Quote ops / pricing | Quote approved for send |
| `quote_sent` | User has received quote package | User | Accept, reject, revise, or timeout |
| `quote_revision_needed` | User asked for changes or clarified scope after quote | Quote ops | Revised quote resent or request declined |
| `quote_accepted` | User accepted quote and commercial authorization is allowed | Billing system | Payment auth succeeds |
| `payment_authorized` | Payment method authorized or credits reserved | Billing / ops | Routing begins |
| `routing` | System choosing executor lane | Routing system | Executor assigned |
| `assigned` | Task assigned to first-party AI, partner agent, or human provider | Routing / ops | Execution begins |
| `in_execution` | Executor is performing the work | Executor | Draft output delivered |
| `qa_review` | Output checked against task spec and quality rules | QA / ops | Pass, revise, or fail |
| `user_acceptance_pending` | User review required before settlement | User | Accept, dispute, or timeout |
| `completed` | Task accepted or auto-accepted per alpha rule | System / ops | Payout hold countdown starts |
| `disputed` | User challenged outcome, price, or fulfillment | Ops | Resolved in favor of retry, refund, or accept |
| `refund_pending` | Refund decision approved and processing | Billing / ops | Refund completed |
| `payout_on_hold` | Executor payout delayed through hold window | Billing | Hold window expires without unresolved dispute |
| `payout_released` | Executor payout released | Billing | Terminal |
| `cancelled` | Request cancelled before execution settlement | Ops / user | Terminal |
| `failed` | Task could not be completed within alpha rules | Ops / system | Retry, refund, or cancel decision |

## Primary happy-path transitions
1. `received` → `spec_drafting`
2. `spec_drafting` → `clarification_needed` or `spec_ready`
3. `clarification_needed` → `spec_ready`, `cancelled`, or `failed`
4. `spec_ready` → `quote_preparing`
5. `quote_preparing` → `quote_sent`
6. `quote_sent` → `quote_revision_needed`, `quote_accepted`, `cancelled`, or `failed`
7. `quote_revision_needed` → `quote_preparing`
8. `quote_accepted` → `payment_authorized`
9. `payment_authorized` → `routing`
10. `routing` → `assigned`
11. `assigned` → `in_execution`
12. `in_execution` → `qa_review`
13. `qa_review` → `user_acceptance_pending`, `in_execution`, `failed`, or `disputed`
14. `user_acceptance_pending` → `completed`, `disputed`, or auto-accept timeout to `completed`
15. `completed` → `payout_on_hold`
16. `payout_on_hold` → `payout_released`

## Manual alpha overrides
These states may be advanced manually during alpha, but only with an audit note:
- `quote_preparing`
- `routing`
- `assigned`
- `qa_review`
- `disputed`
- `refund_pending`

## Failure and exception paths
### Clarification timeout
`clarification_needed` → `cancelled`
- Trigger: no user reply after defined follow-up cadence
- Owner: product/ops

### Payment failure
`quote_accepted` → `failed`
- Trigger: authorization failure or credit reservation failure
- Owner: billing/ops

### Executor failure
`in_execution` → `failed` or back to `routing`
- Trigger: executor declines, misses SLA, or output unusable
- Owner: ops/routing

### Quality failure
`qa_review` → `in_execution` or `disputed`
- Trigger: output fails acceptance checks
- Owner: QA/ops

### Dispute path
`completed` or `user_acceptance_pending` → `disputed`
- Then either:
  - `disputed` → `in_execution` for rework
  - `disputed` → `refund_pending`
  - `disputed` → `completed` if resolved without refund

### Refund resolution
`refund_pending` → `cancelled` or `completed`
- If fully refunded before acceptance, prefer `cancelled`
- If partially refunded after useful delivery, may return to `completed`

## Event model
| Event | Causes transition |
|---|---|
| `email_received` | start at `received` |
| `spec_extracted` | `spec_drafting` → `spec_ready` |
| `clarification_requested` | `spec_drafting` → `clarification_needed` |
| `clarification_received` | `clarification_needed` → `spec_ready` |
| `quote_generated` | `spec_ready` → `quote_preparing` |
| `quote_sent` | `quote_preparing` → `quote_sent` |
| `quote_accepted_by_user` | `quote_sent` → `quote_accepted` |
| `payment_authorized` | `quote_accepted` → `payment_authorized` |
| `executor_selected` | `routing` → `assigned` |
| `execution_started` | `assigned` → `in_execution` |
| `output_submitted` | `in_execution` → `qa_review` |
| `qa_passed` | `qa_review` → `user_acceptance_pending` or `completed` |
| `qa_failed` | `qa_review` → `in_execution` or `failed` |
| `user_accepted` | `user_acceptance_pending` → `completed` |
| `user_disputed` | `user_acceptance_pending` or `completed` → `disputed` |
| `hold_window_elapsed` | `payout_on_hold` → `payout_released` |
| `refund_approved` | `disputed` → `refund_pending` |

## Alpha cuts vs later phases
### Alpha must be productized
- intake through `spec_ready`
- quote send/accept
- payment authorization
- routing selection
- execution tracking
- QA and acceptance
- dispute and payout hold visibility

### Alpha can stay manual behind the scenes
- confidence override review
- executor reassignment
- dispute adjudication
- refund approval
- payout release confirmation

## Shared implementation rules
1. Every state transition should log timestamp, actor, and reason.
2. Manual transitions require a note or reason code.
3. No payout release while state is `disputed` or `refund_pending`.
4. Routing cannot begin until payment is authorized, unless a manual exception is explicitly recorded.
5. Acceptance timeout rules must be consistent with payout hold timing.

## Minimum handoff outputs by stage
- `spec_ready`: canonical task spec
- `quote_sent`: quote package with price, ETA, confidence, lane
- `assigned`: executor record and routing rationale
- `qa_review`: pass/fail note against acceptance criteria
- `completed`: acceptance artifact or timeout basis
- `payout_released`: settlement record