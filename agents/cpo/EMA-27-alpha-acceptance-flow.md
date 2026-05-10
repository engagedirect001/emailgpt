# Alpha Email-Based Acceptance & Exception Flow

**Issue:** EMA-27  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Implementation-Ready  
**Dependencies:** EMA-19 (Pricing/Quality), EMA-20 (Reputation/WebUI)  

---

## 1. Overview

This spec defines the email-native flow for task acceptance after completion, including exception handling for rejection, timeout, clarification, and escalation scenarios.

**Design Principles:**
1. Email-first: User never needs to leave their inbox for happy path
2. Graceful degradation: Web UI only for true exceptions
3. Clear deadlines: Every state has a timeout
4. Payment protection: No charge until acceptance

---

## 2. Happy Path: Acceptance Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    HAPPY PATH (80% of tasks)                     │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. Task Completed                                               │
│     └─→ Automated QV passes                                     │
│                                                                  │
│  2. Delivery Email Sent                                          │
│     Subject: "✅ Your task is ready: [Task Title]"              │
│     Contains: Deliverable preview/attachment + Accept/Reject    │
│                                                                  │
│  3. User Reviews (within 48h)                                    │
│     └─→ Replies "ACCEPT" or "APPROVE" or "LGTM" or "👍"         │
│                                                                  │
│  4. Acceptance Confirmed                                         │
│     └─→ Payment captured                                        │
│     └─→ Task marked complete                                    │
│     └─→ Confirmation email sent                                 │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 2.1 Delivery Email Template

```
From: tasks@emailgpt.com
To: {user_email}
Subject: ✅ Your task is ready: {task_title}
Reply-To: accept-{task_id}@emailgpt.com

Hi {user_name},

Your task "{task_title}" is complete!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

DELIVERABLE PREVIEW:
{deliverable_preview_or_summary}

[Attachment: {deliverable_filename}]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

TO ACCEPT: Reply with "ACCEPT" or "APPROVE"
TO REQUEST CHANGES: Reply with your feedback
TO REJECT: Reply with "REJECT" and reason

Response deadline: {deadline_48h_from_now}
If no response by deadline, this will be auto-accepted.

Task ID: {task_id}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 2.2 Acceptance Keywords

The system recognizes these reply patterns as acceptance:
- `ACCEPT` / `ACCEPTED` / `APPROVE` / `APPROVED`
- `LGTM` / `Looks good` / `Looks great`
- `👍` / `✅` / `Perfect` / `Great` / `Thanks`
- Any reply starting with `Yes` without rejection keywords

---

## 3. Rejection Path

```
┌─────────────────────────────────────────────────────────────────┐
│                    REJECTION PATH                                │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. User Replies with Rejection                                  │
│     "REJECT" or "This doesn't work because..."                  │
│                                                                  │
│  2. System Parses Rejection                                      │
│     └─→ If clear reason: proceed to rework                      │
│     └─→ If unclear: send clarification request                  │
│                                                                  │
│  3. Rework Initiated (up to 2 iterations)                        │
│     └─→ Executor receives feedback                              │
│     └─→ Revised deliverable created                             │
│     └─→ Return to Delivery Email                                │
│                                                                  │
│  4. If Rework Exhausted                                          │
│     └─→ Escalate to dispute (Web UI)                            │
│     └─→ Or auto-refund if under threshold                       │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 3.1 Rejection Email Response

```
From: tasks@emailgpt.com
To: {user_email}
Subject: Re: ✅ Your task is ready: {task_title}

Hi {user_name},

Got it — we're working on revisions based on your feedback:

YOUR FEEDBACK:
"{user_feedback}"

We'll have a revised version to you within {revised_eta}.

This is revision {n} of {max_revisions} included with your task.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 3.2 Rework Exhausted Email

```
From: tasks@emailgpt.com
To: {user_email}
Subject: Re: ✅ Your task is ready: {task_title}

Hi {user_name},

We've done our best with {max_revisions} revision rounds, but 
it seems we're not meeting your needs.

YOUR OPTIONS:
1. Accept the current version (reply "ACCEPT")
2. Request a refund (reply "REFUND")
3. Speak with a specialist: {web_ui_link}

We want to make this right.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 4. Timeout Path

```
┌─────────────────────────────────────────────────────────────────┐
│                    TIMEOUT PATH                                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Timeline:                                                       │
│  T+0h:   Delivery email sent                                    │
│  T+24h:  Reminder email sent                                    │
│  T+47h:  Final reminder (1h warning)                            │
│  T+48h:  Auto-accept triggered                                  │
│                                                                  │
│  Auto-Accept Logic:                                              │
│  - Standard tier: Auto-accept at T+48h                          │
│  - Enhanced tier: Extend to T+72h, then auto-accept             │
│  - Premium tier: No auto-accept; escalate to human outreach     │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 4.1 Reminder Email (T+24h)

```
From: tasks@emailgpt.com
To: {user_email}
Subject: ⏰ Reminder: Your task awaits review — {task_title}

Hi {user_name},

Your completed task "{task_title}" is waiting for your review.

Reply "ACCEPT" to approve, or let us know if you need changes.

If we don't hear back by {deadline}, it will be auto-accepted.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 4.2 Final Reminder (T+47h)

```
From: tasks@emailgpt.com
To: {user_email}
Subject: ⚠️ 1 hour left: Task auto-accepts soon — {task_title}

Hi {user_name},

Last call! Your task "{task_title}" will be auto-accepted in 1 hour.

Reply now if you need changes, otherwise you're all set.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 4.3 Auto-Accept Confirmation

```
From: tasks@emailgpt.com
To: {user_email}
Subject: ✅ Task auto-accepted: {task_title}

Hi {user_name},

Your task "{task_title}" has been auto-accepted as we didn't 
receive a response within 48 hours.

Payment of {amount} has been processed.

If you have any issues with this delivery, reply to this email 
within 7 days for support.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 5. Escalation Path

```
┌─────────────────────────────────────────────────────────────────┐
│                    ESCALATION PATH                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Escalation Triggers:                                            │
│  - User replies "HELP" or "ESCALATE" or "SPEAK TO HUMAN"        │
│  - Rework iterations exhausted + user unsatisfied               │
│  - Payment dispute initiated                                    │
│  - Safety/compliance flag raised                                │
│  - Premium tier with no response                                │
│                                                                  │
│  Escalation Flow:                                                │
│  1. Magic link email sent → Web UI dispute page                 │
│  2. User describes issue in structured form                     │
│  3. Human mediator assigned (SLA: 4h response)                  │
│  4. Resolution via Web UI chat + email updates                  │
│  5. Outcome: Accept / Partial Refund / Full Refund              │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 5.1 Escalation Email

```
From: tasks@emailgpt.com
To: {user_email}
Subject: 🤝 Let's resolve this together — {task_title}

Hi {user_name},

We're here to help sort this out. A specialist will review 
your case within 4 hours.

To share more details or chat with our team:
{magic_link_to_dispute_ui}

You can also reply to this email with any additional context.

We'll keep you updated every step of the way.

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 6. Clarification Path

```
┌─────────────────────────────────────────────────────────────────┐
│                    CLARIFICATION PATH                            │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Triggers:                                                       │
│  - User reply is ambiguous (not clear accept/reject)            │
│  - User asks a question about the deliverable                   │
│  - User provides partial feedback                               │
│                                                                  │
│  Flow:                                                           │
│  1. AI parses intent with confidence score                      │
│  2. If confidence < 0.7: send clarification request             │
│  3. User clarifies via email reply                              │
│  4. Route to appropriate path (accept/reject/escalate)          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 6.1 Clarification Email

```
From: tasks@emailgpt.com
To: {user_email}
Subject: Re: ✅ Your task is ready: {task_title}

Hi {user_name},

Thanks for your reply! Just to make sure we understand correctly:

YOUR MESSAGE:
"{user_message}"

Please confirm:
- Reply "ACCEPT" if you're happy with the deliverable
- Reply "REVISE" with specific changes needed
- Reply "REJECT" if this doesn't meet your needs

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 7. State Machine

```
                    ┌──────────────┐
                    │   DELIVERED  │
                    └──────┬───────┘
                           │
           ┌───────────────┼───────────────┐
           │               │               │
           ▼               ▼               ▼
    ┌──────────┐    ┌──────────┐    ┌──────────┐
    │ ACCEPTED │    │ REJECTED │    │ TIMEOUT  │
    └────┬─────┘    └────┬─────┘    └────┬─────┘
         │               │               │
         ▼               ▼               ▼
    ┌──────────┐    ┌──────────┐    ┌──────────┐
    │ COMPLETE │    │ REWORK   │    │AUTO-ACCPT│
    │(payment) │    │ (1 of 2) │    │(payment) │
    └──────────┘    └────┬─────┘    └──────────┘
                         │
              ┌──────────┴──────────┐
              │                     │
              ▼                     ▼
        ┌──────────┐          ┌──────────┐
        │ ACCEPTED │          │ REWORK   │
        │          │          │ (2 of 2) │
        └──────────┘          └────┬─────┘
                                   │
                    ┌──────────────┴──────────────┐
                    │              │              │
                    ▼              ▼              ▼
              ┌──────────┐  ┌──────────┐   ┌──────────┐
              │ ACCEPTED │  │ ESCALATE │   │AUTO-REFND│
              │          │  │ (Web UI) │   │(<$25)    │
              └──────────┘  └──────────┘   └──────────┘
```

---

## 8. Payment Integration

| Event | Payment Action |
|-------|----------------|
| Task submitted | Authorization hold |
| Delivery sent | Hold maintained |
| User accepts | Capture payment |
| Auto-accept | Capture payment |
| User rejects → rework | Hold maintained |
| User rejects → refund | Release hold |
| Escalation → user favor | Release hold |
| Escalation → compromise | Partial capture, release remainder |

### 8.1 Payment Protection Rules

1. **No capture before acceptance:** Payment only captured after explicit or auto-accept
2. **Auto-refund threshold:** Tasks under $25 auto-refund on rejection after rework exhausted
3. **Hold expiry:** Authorization holds expire after 7 days; re-auth if needed
4. **Dispute window:** 7 days post-acceptance for chargebacks

---

## 9. Quality Verification Sync

| QV Outcome | Acceptance Flow Impact |
|------------|------------------------|
| Automated pass | Proceed to delivery email |
| Automated fail | Return to executor, no delivery |
| Human QA pass | Proceed to delivery |
| Human QA fail | Return to executor with notes |
| Human QA escalate | Route to specialist review |

---

## 10. Alpha Constraints

For alpha launch, these simplifications apply:

| Feature | Alpha Behavior |
|---------|----------------|
| Tiers | Standard only (no Enhanced/Premium) |
| Rework | 2 iterations max |
| Auto-accept | 48h timeout |
| Auto-refund | <$25, no dispute |
| Escalation | Manual email triage (no live chat) |
| Payment | Stripe authorization + capture |

---

## 11. Acceptance Criteria

### 11.1 Happy Path
- [ ] User receives delivery email within 5 min of QV pass
- [ ] Reply with "ACCEPT" triggers payment capture within 1 min
- [ ] Confirmation email sent within 2 min of acceptance

### 11.2 Rejection Path
- [ ] Rejection keywords detected with >90% accuracy
- [ ] Rework request sent to executor within 5 min
- [ ] User notified of rework initiation within 2 min

### 11.3 Timeout Path
- [ ] Reminder at T+24h ± 5 min
- [ ] Final reminder at T+47h ± 5 min
- [ ] Auto-accept at T+48h ± 1 min
- [ ] Payment captured on auto-accept

### 11.4 Escalation Path
- [ ] Escalation keywords trigger magic link within 5 min
- [ ] Human mediator assigned within 4h (SLA)
- [ ] Resolution updates sent via email

### 11.5 Payment Integration
- [ ] Authorization hold created on task submission
- [ ] Hold maintained through rework cycles
- [ ] Capture/release matches acceptance outcome

---

## 12. Implementation Handoff

### For CTO (Engineering)
1. Email parsing service for intent detection (accept/reject/clarify/escalate)
2. State machine implementation matching Section 7
3. Stripe integration for auth/capture/release
4. Timer service for reminders and auto-accept
5. Magic link generation for Web UI handoff

### For COO (Operations)
1. Escalation triage process for alpha
2. Human mediator SLA tracking
3. Refund approval workflow for >$25 cases
4. Quality monitoring for auto-accept complaints

---

## Appendix: Email Address Routing

| Address Pattern | Purpose |
|-----------------|---------|
| `tasks@emailgpt.com` | General outbound |
| `accept-{task_id}@emailgpt.com` | Acceptance routing |
| `support-{ticket_id}@emailgpt.com` | Escalation replies |
| `noreply@emailgpt.com` | Confirmations only |
