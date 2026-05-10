# Live Quality Review & Acceptance Workflow for Paid Alpha

**Issue:** EMA-61  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Implementation-Ready  
**Scope:** First paid alpha tasks (Bundles A1-A5)  

---

## 1. Overview

This document defines the exact operator workflow for reviewing and accepting paid alpha tasks. Designed for a small team at launch scale.

**Workflow Principles:**
1. **Lightweight:** Minimal steps, fast turnaround
2. **Consistent:** Same process for all alpha bundles
3. **Clear ownership:** Every step has a single owner
4. **Fast feedback:** Customer knows status within hours, not days

---

## 2. Workflow Summary

```
┌─────────────────────────────────────────────────────────────────┐
│                    QUALITY REVIEW WORKFLOW                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  TASK COMPLETED BY EXECUTOR                                      │
│            │                                                     │
│            ▼                                                     │
│  ┌─────────────────────┐                                        │
│  │  1. AUTO CHECKS     │  ← Automated (instant)                 │
│  │     (2 min)         │                                        │
│  └──────────┬──────────┘                                        │
│             │                                                    │
│      Pass? ─┼─ No → Return to Executor                          │
│             │                                                    │
│             ▼ Yes                                                │
│  ┌─────────────────────┐                                        │
│  │  2. QA REVIEW       │  ← Human QA (required for alpha)       │
│  │     (≤2 hours)      │                                        │
│  └──────────┬──────────┘                                        │
│             │                                                    │
│      Pass? ─┼─ No → Return to Executor with notes               │
│             │                                                    │
│             ▼ Yes                                                │
│  ┌─────────────────────┐                                        │
│  │  3. CUSTOMER REVIEW │  ← Customer acceptance (48h)           │
│  │     (≤48 hours)     │                                        │
│  └──────────┬──────────┘                                        │
│             │                                                    │
│      ┌──────┼──────┬──────────┐                                 │
│      │      │      │          │                                 │
│      ▼      ▼      ▼          ▼                                 │
│   ACCEPT  REVISE  REJECT   TIMEOUT                              │
│      │      │      │          │                                 │
│      ▼      ▼      ▼          ▼                                 │
│   DONE   REWORK  ESCALATE  AUTO-ACCEPT                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 3. Step 1: Automated Checks

**Owner:** System  
**SLA:** Instant (< 2 minutes)  
**Trigger:** Executor marks task as complete

### 3.1 Checks by Bundle

| Check | A1 | A2 | A3 | A4 | A5 | Auto |
|-------|----|----|----|----|----| ---- |
| Deliverable count correct | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Subject lines ≤60 chars | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Body word count in range | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| No unresolved `{{tokens}}` | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Spell check (≤2 errors) | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| No spam trigger words | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |
| All files present | ✅ | ✅ | ✅ | ✅ | ✅ | ✅ |

### 3.2 Outcomes

| Result | Action |
|--------|--------|
| **All pass** | Proceed to QA Review |
| **Any fail** | Return to executor with failure list |

### 3.3 Return to Executor Format

```
AUTO CHECK FAILED

Task: [Bundle A1] Cold Outreach for Acme Corp
Failures:
- ❌ Subject line "Your amazing opportunity awaits!!!" is 40 chars but contains spam trigger "!!!"
- ❌ Email 2 has {{company_name}} unresolved

Please fix and resubmit.
```

---

## 4. Step 2: QA Review

**Owner:** QA Operator (human)  
**SLA:** ≤2 hours during business hours  
**Trigger:** Auto checks pass

### 4.1 QA Review Checklist

For **every** alpha task, QA reviews:

```
┌─────────────────────────────────────────────────────────────────┐
│  QA REVIEW CHECKLIST                                             │
│  Task: ____________  Bundle: ____  Reviewer: ____________       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  MANDATORY (all must pass):                                      │
│  [ ] Deliverables match customer request                        │
│  [ ] Tone appropriate for audience                               │
│  [ ] Clear call-to-action present                                │
│  [ ] No factual errors or nonsense                               │
│  [ ] Professional quality (would send to my own customers)       │
│                                                                  │
│  QUALITY SCORING (1-5):                                          │
│  [ ] Relevance to customer's stated goal      ___/5             │
│  [ ] Writing quality                          ___/5             │
│  [ ] Personalization/customization            ___/5             │
│  [ ] Overall impression                       ___/5             │
│                                                                  │
│  DECISION:                                                       │
│  ( ) APPROVE - Ready for customer                                │
│  ( ) REVISE  - Return to executor with notes                    │
│  ( ) REJECT  - Cannot be fixed, escalate                        │
│                                                                  │
│  Notes: ________________________________________________        │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 4.2 QA Decision Rules

| Scenario | Decision | Action |
|----------|----------|--------|
| All mandatory pass, avg score ≥3.5 | APPROVE | Proceed to customer |
| Minor issues, fixable | REVISE | Return with specific feedback |
| Major issues, customer request misunderstood | REVISE | Return with clarification |
| Fundamentally wrong, can't fix | REJECT | Escalate to ops lead |

### 4.3 QA Feedback Format

**For REVISE:**
```
QA REVISION REQUESTED

Task: [Bundle A1] Cold Outreach for Acme Corp
Reviewer: [QA Name]

Issues:
1. Email 2 tone is too casual — customer requested "professional"
2. CTA asks for "a call" but customer wanted demo booking link

Please address these points and resubmit.
```

### 4.4 QA Escalation

If QA marks REJECT:
1. Immediate Slack alert to ops lead
2. Ops lead reviews within 1 hour
3. Decision: reassign executor OR contact customer

---

## 5. Step 3: Customer Review

**Owner:** Customer  
**SLA:** 48 hours to respond  
**Trigger:** QA approves

### 5.1 Delivery Email

```
From: deliveries@emailgpt.io
To: [customer_email]
Subject: ✅ Your [Bundle Name] is ready!

Hi [customer_name],

Great news — your [bundle_name] is complete!

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[DELIVERABLE PREVIEW]

[Inline preview of first email or summary]

[Attachments or "View All" link]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

NEXT STEPS:

✓ Reply "ACCEPT" or "LOOKS GOOD" to approve
✎ Reply with feedback for revisions (1 round included)
✗ Reply "REJECT" if this doesn't meet your needs

If we don't hear back within 48 hours, we'll assume
you're happy and mark this complete.

Questions? Just reply to this email.

— The EmailGPT Team
```

### 5.2 Customer Response Parsing

| Response | Keywords | Action |
|----------|----------|--------|
| **Accept** | "accept", "approve", "looks good", "perfect", "thanks", "👍" | Mark complete, capture payment |
| **Revise** | Contains feedback without reject keywords | Route to revision |
| **Reject** | "reject", "refund", "not what I asked" | Route to escalation |
| **Unclear** | None of the above | Send clarification request |
| **No response** | 48h timeout | Auto-accept |

### 5.3 Revision Flow

**One revision round included in all bundles:**

1. Customer provides feedback
2. Feedback parsed and sent to executor
3. Executor revises within 24 hours
4. Back through QA review (expedited: 1 hour)
5. Re-deliver to customer
6. Second revision request → offer options:
   - Accept current version
   - Pay for additional revision ($25)
   - Request refund

### 5.4 Timeout Flow

```
T+0h:   Delivery email sent
T+24h:  Reminder email sent
        Subject: "⏰ Your [bundle] is waiting for review"
T+47h:  Final reminder
        Subject: "⚠️ Auto-accepting in 1 hour"
T+48h:  Auto-accept
        - Payment captured
        - Confirmation email sent
        - Task marked complete
```

---

## 6. Escalation Paths

### 6.1 When to Escalate

| Trigger | Owner | SLA |
|---------|-------|-----|
| QA rejects task | Ops Lead | 1 hour |
| Customer rejects after revision | Ops Lead | 2 hours |
| Customer requests refund | Ops Lead | 4 hours |
| Customer complaint (any channel) | Ops Lead | 1 hour |

### 6.2 Escalation Actions

| Scenario | Options |
|----------|---------|
| Quality issue | Reassign to senior executor, apologize, expedite |
| Scope mismatch | Clarify scope, offer partial refund or redo |
| Customer unhappy post-revision | Full refund OR offer additional revision free |
| Executor repeated issues | Flag for review, potential removal |

---

## 7. Metrics & Tracking

### 7.1 Per-Task Tracking

| Field | Captured At |
|-------|-------------|
| Task ID | Creation |
| Bundle type | Creation |
| Customer ID | Creation |
| Executor ID | Assignment |
| Auto-check pass/fail | Step 1 |
| QA reviewer | Step 2 |
| QA score (avg) | Step 2 |
| QA decision | Step 2 |
| Customer response | Step 3 |
| Revision count | Step 3 |
| Final outcome | Completion |
| Total turnaround time | Completion |

### 7.2 Weekly Metrics Dashboard

| Metric | Target | Alert Threshold |
|--------|--------|-----------------|
| Auto-check pass rate | ≥90% | <80% |
| QA first-pass approval | ≥80% | <70% |
| Customer acceptance rate | ≥85% | <75% |
| Revision request rate | ≤20% | >30% |
| Refund rate | ≤5% | >10% |
| Avg turnaround (order→delivery) | ≤24h (A1), ≤48h (A2-3), ≤72h (A4-5) | +50% |

---

## 8. Roles & Responsibilities

### 8.1 Role Matrix

| Role | Step 1 | Step 2 | Step 3 | Escalation |
|------|--------|--------|--------|------------|
| Executor | Fix failures | Fix revisions | - | - |
| QA Operator | - | Review & decide | - | Flag issues |
| Ops Lead | - | - | Handle escalations | Final decisions |
| System | Run checks | Route tasks | Parse responses | Send alerts |

### 8.2 Alpha Launch Team

| Role | Person/Agent | Backup |
|------|--------------|--------|
| QA Operator | TBD | TBD |
| Ops Lead | TBD | Anand (founder) |
| Executor Pool | AI agents | - |

---

## 9. Implementation Checklist

### Pre-Launch

- [ ] Auto-check functions deployed and tested
- [ ] QA checklist template in shared doc
- [ ] Delivery email templates configured
- [ ] Response parsing rules tested
- [ ] Escalation Slack channel created
- [ ] Metrics dashboard set up
- [ ] QA operator trained on process

### Per-Task Workflow

- [ ] Executor completes task
- [ ] Auto-checks run
- [ ] QA reviews within 2h SLA
- [ ] Delivery email sent
- [ ] Customer response monitored
- [ ] Outcome logged

---

## 10. Quick Reference Card

```
┌─────────────────────────────────────────────────────────────────┐
│              QUALITY WORKFLOW QUICK REFERENCE                    │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  STEP 1: AUTO-CHECKS (instant)                                   │
│  • Deliverable count, formatting, spelling, spam words          │
│  • Pass → QA Review | Fail → Back to executor                   │
│                                                                  │
│  STEP 2: QA REVIEW (≤2 hours)                                    │
│  • Human review against 5 mandatory criteria                    │
│  • Approve → Customer | Revise → Executor | Reject → Escalate   │
│                                                                  │
│  STEP 3: CUSTOMER REVIEW (≤48 hours)                             │
│  • Delivery email with preview + accept/revise/reject options   │
│  • Accept → Done | Revise → 1 round included | Reject → Escalate│
│  • No response 48h → Auto-accept                                 │
│                                                                  │
│  ESCALATION: Ops Lead (1-4h SLA depending on severity)          │
│                                                                  │
│  METRICS TARGETS:                                                │
│  • QA first-pass: ≥80%  • Customer accept: ≥85%  • Refund: ≤5% │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```
