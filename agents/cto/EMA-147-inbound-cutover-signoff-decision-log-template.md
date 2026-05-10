# EMA-147 Inbound Cutover Signoff Decision Log Template

## Purpose
Use this log to record each inbound cutover decision, test window, or go live attempt so the team has a durable record of evidence, signoff, and rollback choices.

## One row per decision event

| Date (UTC) | Window / Attempt | Environment | Trigger | Evidence reviewed | Signoff result | Missing evidence / blocker | Rollback choice | Owner | Next action | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| YYYY-MM-DD HH:MM | Dry run 1 / production cutover / rollback review | staging / production | scheduled test / incident / final go live | checklist links, logs, screenshots, mailbox proof | approve / hold / rollback / retry | DNS not propagated, mailbox auth incomplete, routing mismatch, missing inbox proof | none / keep old flow / revert MX / pause traffic | name | exact next step + due time | short context |

## Required fields
- **Window / Attempt**: unique label for this cutover decision
- **Environment**: staging or production
- **Trigger**: why this signoff happened now
- **Evidence reviewed**: direct references to the evidence checklist, screenshots, logs, and live tests
- **Signoff result**: one of `approve`, `hold`, `rollback`, or `retry`
- **Missing evidence / blocker**: explicit gap if not approved
- **Rollback choice**: exact fallback action if issues appear
- **Owner**: who owns the next move
- **Next action**: concrete follow-up with time expectation

## Result meanings
- **approve**: enough evidence exists to proceed or remain live
- **hold**: do not cut over yet, blocker must be cleared first
- **rollback**: revert because cutover created unacceptable risk
- **retry**: attempt again after a bounded fix, without declaring full readiness

## Lightweight operating rules
1. No signoff event is complete without a recorded outcome.
2. If evidence is incomplete, list the exact missing proof instead of using vague notes.
3. If production risk increases, document rollback choice before retrying.
4. Link back to the evidence checklist and signoff template whenever possible.
5. Keep entries short, but specific enough that another operator can reconstruct the decision.

## Example entry
| Date (UTC) | Window / Attempt | Environment | Trigger | Evidence reviewed | Signoff result | Missing evidence / blocker | Rollback choice | Owner | Next action | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-05-03 16:05 | Production readiness review 1 | production | founder cutover checkpoint | evidence checklist v1, mailbox receive test, routing screenshot | hold | DNS provider access still unavailable, no final live inbox receive proof | keep current manual workaround, no MX change | CTO | request access handoff and rerun receive test within 24h | technical stack ready except external provider access |
