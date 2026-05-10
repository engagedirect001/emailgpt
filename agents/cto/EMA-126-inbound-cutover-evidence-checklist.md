# EMA-126: Inbound Cutover Evidence Checklist for Signoff After Live Test

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Use Case:** Final signoff checklist before declaring inbound green after live cutover  
**Primary References:** EMA-106, EMA-119, EMA-112, EMA-97, EMA-99

## 1. Objective

Define the exact evidence the team must capture before declaring inbound cutover successful.

This is the signoff layer on top of the execution and verification docs. It answers one question clearly:

**What proof do we need before we say inbound is green?**

## 2. Signoff Rule

Do not declare inbound green because the provider is configured or because one webhook arrived.

Declare inbound green only when the team has enough evidence to prove:
1. DNS and provider configuration are correct
2. the backend received the inbound event
3. the message persisted correctly
4. a negative-path failure is visible, not silent
5. routing handoff occurred
6. the first routed task or equivalent downstream success is visible
7. rollback was not required, or if it was required, the final healthy state was re-proven afterward

## 3. Evidence Classes

Use two classes only:

### Must-have evidence
Required before signoff.

### Nice-to-have evidence
Helpful for auditability or incident review, but not required to declare green.

## 4. Must-Have Evidence Checklist

| Evidence item | What to capture | Signoff question answered |
|---|---|---|
| MX/provider proof | `dig emailgpt.io MX` output and provider active/verified state | Are we pointed at the intended inbound provider? |
| Provider route proof | screenshot, note, or exported config showing the active route/host and exact webhook URL | Is the provider forwarding to the right place? |
| Webhook receipt proof | one log excerpt showing the inbound endpoint was hit by the provider | Did the backend receive inbound traffic? |
| Happy-path acceptance proof | one successful happy-path inbound test result with no transport or parser failure | Can a valid inbound request be accepted cleanly? |
| Persistence proof | one DB row reference or admin view proving exactly one inbound message was persisted | Was the message stored correctly and exactly once? |
| Negative-path proof | one explicit unknown-recipient or malformed-input result | Do failures show up visibly instead of disappearing silently? |
| Routing handoff proof | one `routing.payload_built` / `routing.dispatched` event or equivalent downstream trace | Did the message progress beyond intake into routing? |
| First routed task proof | one task record, routing record, queue entry, or equivalent downstream success reference | Did a valid inbound message actually create a routed task or equivalent live success? |
| Rollback status proof | note stating rollback unused, or if used, note showing the final post-recovery successful test | Did we finish in a known-good state? |
| Evidence timestamp set | timestamps for cutover, test send, log hit, persistence confirmation, and downstream success | Can we reconstruct the cutover timeline confidently? |

## 5. Nice-to-Have Evidence Checklist

| Evidence item | Why it helps | Signoff value |
|---|---|---|
| Provider delivery/event screenshot | shows provider accepted and forwarded mail | stronger cross-system trace |
| Provider message id | helps correlate retries or duplicates | incident/debug support |
| Correlation id | links intake to routing and downstream records | traceability |
| Attachment or HTML handling proof | confirms richer payload handling worked | broader readiness confidence |
| Reply/thread test evidence | shows thread metadata survives intake | higher confidence for real usage |
| Replay pack reference used during validation | shows parser isolation path is ready | faster future recovery |
| Operator note on manual fallback not needed | confirms fully automated success | cutover confidence |
| Short post-cutover observation note | confirms no immediate instability after signoff | stability confidence |

## 6. Signoff Questions and Required Proof

### Question 1: Are we pointed at the correct inbound provider?
Must-have proof:
- MX output
- provider active/verified state

### Question 2: Is the provider forwarding to the correct webhook?
Must-have proof:
- active route/host config showing the exact webhook URL

### Question 3: Did the backend actually receive the live test?
Must-have proof:
- webhook log excerpt

### Question 4: Was the inbound message persisted correctly and only once?
Must-have proof:
- one persistence reference for the happy-path test
- no duplicate record for the same test

### Question 5: Can the system fail visibly, not silently?
Must-have proof:
- one negative-path result showing explicit reject/fallback/error visibility

### Question 6: Did the message make it into routing?
Must-have proof:
- routing handoff event or equivalent downstream trace

### Question 7: Did the first valid inbound message create a routed task or equivalent success?
Must-have proof:
- first routed task, queue entry, or downstream execution record

### Question 8: Are we signing off on a healthy final state, not just a temporary partial success?
Must-have proof:
- rollback unused, or rollback occurred and the final healthy path was re-verified end to end

## 7. Minimal Signoff Packet

If the team needs the smallest acceptable packet, it is this:
- MX proof
- active provider route proof
- one webhook receipt log
- one persisted inbound record reference
- one explicit negative-path result
- one routing handoff or downstream task reference
- one final note: `rollback unused` or `rollback used then re-verified`
- timestamps for all of the above

If any item above is missing, signoff is incomplete.

## 8. Operator Capture Template

Use this exact template during the live cutover window:

```text
Inbound Cutover Signoff Evidence

1. MX proof:
2. Provider route/host proof:
3. Webhook receipt proof:
4. Happy-path test identifier:
5. Persistence proof:
6. Negative-path proof:
7. Routing handoff proof:
8. First routed task proof:
9. Rollback status:
10. Timeline notes:
11. Final signoff decision: GREEN / NOT GREEN
12. Signoff owner:
```

## 9. Failure to Sign Off

Do **not** sign off if any of these are missing:
- no persistence proof after accepted webhook
- no negative-path evidence
- no routing handoff evidence
- no first routed task evidence
- ambiguous or missing timestamps
- any unresolved indication of silent loss, duplicate processing, or missing downstream handoff

In those cases:
- hold signoff
- use EMA-112 to decide continue/pause/manual/rollback
- use EMA-97 if incident handling is required

## 10. Fast Green Criteria

The cutover is signoff-ready only when the team can answer **yes** to all of these:
- Did MX and provider state match the intended production path?
- Did the backend receive the test message?
- Did exactly one inbound record persist?
- Did at least one negative-path test fail visibly?
- Did routing handoff occur?
- Did the first valid inbound message produce a routed task or equivalent downstream success?
- Do we have timestamps and evidence links for each step?

If any answer is no, the result is **not green**.

## 11. How This Fits the Existing Artifacts

- **EMA-119** runs the live cutover sequence
- **EMA-106** defines the formal pass/fail verification gates
- **EMA-112** defines what to do when a gate fails
- **EMA-97** handles incident triage and recovery
- **This EMA-126 doc** defines what evidence is required to sign off after the live test

## 12. Definition of Done

EMA-126 is complete when the team knows exactly which artifacts, logs, screenshots, outputs, and timestamps are required before declaring inbound green after the live cutover test.