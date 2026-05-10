# EMA-175: Inbound Cutover Proof Pack Checklist for the First Live Receive Attempt

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Primary References:** EMA-126, EMA-133, EMA-169, EMA-119, EMA-106, EMA-112, EMA-97

## 1. Objective

Define the exact proof pack the team must capture during the **first live inbound receive attempt**.

This is narrower than the general signoff evidence checklist. It is the operational capture list for the first real live test window, with an emphasis on:
- screenshots
- logs
- timestamps
- mailbox/provider state
- routing state
- explicit pass/fail capture

The goal is simple:

**When the first live receive attempt finishes, the team should know exactly which proof artifacts to gather, what format they should be in, and which ones are required versus optional.**

## 2. When to Use This

Use this checklist:
- after access is regained
- during the first true live inbound receive attempt
- alongside EMA-169 and EMA-119
- before filling the final GREEN / NOT GREEN signoff form

Do not use this as the main cutover sequence. Use it as the evidence capture layer while the sequence is being executed.

## 3. Proof Pack Rule

A first live attempt is **not considered well-captured** unless the team can reconstruct:
1. what provider/DNS state was active
2. what test was sent and when
3. what the provider did
4. what the webhook received
5. what persisted
6. what routing decided
7. what downstream task or failure result happened
8. whether the outcome was pass, fail, or incomplete

If those cannot be reconstructed from the evidence pack, the live attempt is under-documented even if parts of it succeeded.

## 4. Evidence Classes

Use two classes only:

### Must-have proof
Required for the first live attempt to be considered usable for a go/no-go decision.

### Nice-to-have proof
Improves traceability and postmortem quality, but does not block the attempt record by itself.

## 5. Must-Have Proof Pack Checklist

## 5.1 Provider and DNS state proof

Capture:
- [ ] `dig emailgpt.io MX` output
- [ ] provider domain active/verified state
- [ ] provider route/host target showing the exact webhook URL
- [ ] timestamp when provider/DNS state was checked

Why it matters:
- proves the live attempt was aimed at the intended provider and webhook, not an assumed configuration

Minimum acceptable format:
- terminal output copy for MX
- screenshot or exported note for provider route/host and verification state

---

## 5.2 Live-attempt test identity proof

Capture:
- [ ] exact test recipient address used
- [ ] sender address used
- [ ] subject line or test identifier
- [ ] send timestamp
- [ ] whether this was happy-path or negative-path

Why it matters:
- lets the team correlate the provider, webhook, persistence, routing, and downstream records to the same attempt

Minimum acceptable format:
- one written test identifier block in notes or issue comment

Recommended template:

```text
Test ID:
Path type: happy-path / negative-path
Sender:
Recipient:
Subject:
Send timestamp:
Expected result:
```

---

## 5.3 Provider delivery proof

Capture:
- [ ] provider dashboard indication that the message was accepted or forwarded
- [ ] provider event or activity log screenshot/note
- [ ] provider message id if available
- [ ] timestamp of provider acceptance/forward

Why it matters:
- proves whether failure happened before or after provider handoff

Minimum acceptable format:
- one provider event screenshot or explicit event note

---

## 5.4 Webhook receipt proof

Capture:
- [ ] one application log excerpt showing the inbound endpoint was hit
- [ ] path used (`/inbound/mailgun` or `/inbound/sendgrid`)
- [ ] HTTP result if visible
- [ ] receipt timestamp

Why it matters:
- proves the backend actually received the live attempt

Minimum acceptable format:
- one log excerpt with timestamp and endpoint path

---

## 5.5 Persistence proof

Capture:
- [ ] one DB row reference or admin-view record for the inbound message
- [ ] message stored exactly once
- [ ] basic subject/body/metadata look correct enough for downstream use
- [ ] persistence timestamp

Why it matters:
- accepted webhook traffic is not trustworthy if persistence cannot be proven

Minimum acceptable format:
- DB row id, query result excerpt, or admin record reference

---

## 5.6 Negative-path proof

Capture:
- [ ] one explicit unknown-recipient or malformed-input result
- [ ] visible reject/fallback/error path
- [ ] timestamp of that negative-path result

Why it matters:
- the first live attempt is not fully convincing if happy-path works but failure behavior is silent

Minimum acceptable format:
- one log excerpt or operator note proving explicit failure handling

---

## 5.7 Routing state proof

Capture:
- [ ] one routing handoff signal such as `routing.payload_built` or `routing.dispatched`, or equivalent trace
- [ ] route, fallback, or reject outcome
- [ ] routing timestamp
- [ ] correlation id or linkage if available

Why it matters:
- proves the inbound message progressed beyond intake into routing logic

Minimum acceptable format:
- one downstream trace excerpt tied to the live test

---

## 5.8 Downstream success or failure proof

Capture:
- [ ] first routed task record, queue record, route decision, or equivalent downstream execution artifact for the happy-path test
- [ ] if no success, the exact blocking failure stage and stop decision
- [ ] timestamp of downstream outcome

Why it matters:
- this is the boundary between “we saw an inbound webhook” and “the system actually worked end to end”

Minimum acceptable format:
- one downstream record reference or one explicit failure-stage note

---

## 5.9 Pass / fail capture

Capture:
- [ ] final result of the first live attempt: PASS / FAIL / INCOMPLETE
- [ ] if fail or incomplete, the exact stage where it stopped
- [ ] operator decision taken: continue / pause / manual intake / rollback
- [ ] decision timestamp

Why it matters:
- prevents the first live attempt from becoming an ambiguous anecdote

Minimum acceptable format:
- one explicit final decision note in the pack

Recommended template:

```text
First live attempt result:
- PASS / FAIL / INCOMPLETE

Stopped stage (if not PASS):
Decision taken:
Decision owner:
Decision timestamp:
```

---

## 5.10 Timeline proof

Capture at minimum these timestamps:
- [ ] provider/DNS configuration check time
- [ ] test send time
- [ ] provider accepted/forwarded time
- [ ] webhook hit time
- [ ] persistence confirmation time
- [ ] routing confirmation time
- [ ] first routed task or failure decision time

Why it matters:
- the team should be able to reconstruct sequence order without guesswork

Minimum acceptable format:
- one timeline block in notes or issue comment

## 6. Nice-to-Have Proof Pack Checklist

Capture these when practical:
- [ ] screenshot of provider route settings page
- [ ] screenshot of provider delivery activity detail
- [ ] full raw webhook payload reference if safely stored
- [ ] correlation id linking intake to routing
- [ ] provider message id
- [ ] attachment-handling proof if attachments were tested
- [ ] HTML/multipart handling proof if tested
- [ ] reply/thread behavior proof if tested
- [ ] short operator note stating whether manual fallback was needed
- [ ] short post-attempt stability note after a brief observation window

## 7. Compact First-Live Attempt Proof Pack Template

Use this exact template during the live attempt:

```text
Inbound First Live Attempt Proof Pack

A. Attempt identity
1. Test ID:
2. Path type: happy-path / negative-path
3. Sender:
4. Recipient:
5. Subject:
6. Send timestamp:

B. Provider and DNS state
7. MX proof:
8. Provider verified/active proof:
9. Provider route/host proof:
10. Provider message id:
11. Provider forward timestamp:

C. Backend intake
12. Webhook receipt proof:
13. Endpoint path:
14. Receipt timestamp:

D. Persistence
15. Persistence proof:
16. Exactly-once confirmed: yes / no
17. Persistence timestamp:

E. Failure visibility
18. Negative-path proof:
19. Negative-path timestamp:

F. Routing and downstream
20. Routing handoff proof:
21. Downstream task / queue / route proof:
22. Routing/downstream timestamp:

G. Decision
23. First live attempt result: PASS / FAIL / INCOMPLETE
24. Stop stage if not PASS:
25. Decision taken: continue / pause / manual intake / rollback
26. Decision owner:
27. Decision timestamp:

H. Notes
28. Missing proof items:
29. Nice-to-have proof captured:
30. Follow-up actions:
```

## 8. First-Live Attempt Failure Rules

The proof pack is incomplete if any of these are missing:
- no test identity block
- no MX/provider state proof
- no webhook receipt proof after claimed success
- no persistence proof for a claimed happy-path success
- no routing or downstream outcome proof
- no final pass/fail/incomplete decision
- no timestamps sufficient to reconstruct the attempt

If any of those are missing:
- the attempt may still be useful operationally
- but it is **not** a complete proof pack for go/no-go decision quality

## 9. Relationship to Existing Artifacts

- **EMA-169** tells the team what order to execute after access returns
- **EMA-119** is the live execution command sheet
- **EMA-106** defines the formal verification gates
- **EMA-126** defines the signoff evidence expectations
- **EMA-133** is the final approver form
- **This EMA-175 doc** defines the concrete first-live-attempt proof pack to gather during the first real test window

## 10. Recommended Use During the Window

Use the docs in this order:
1. run the sequence from EMA-169
2. operate from EMA-119 during the window
3. capture proof continuously with this EMA-175 checklist
4. verify pass/fail gates with EMA-106
5. use EMA-112 / EMA-97 if a stage fails
6. convert the gathered proof into EMA-126 and EMA-133 signoff artifacts

## 11. Definition of Done

EMA-175 is complete when the team knows exactly what screenshots, logs, timestamps, provider state, mailbox state, routing state, and pass/fail notes to capture during the first live inbound receive attempt, with a clear split between must-have proof and nice-to-have proof.