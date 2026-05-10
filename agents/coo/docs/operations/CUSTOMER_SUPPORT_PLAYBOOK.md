# Day-1 Customer Support & Refund Resolution Playbook

**Document ID:** EMA-49  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-01  
**Audience:** Alpha Support Team

---

## 1. Overview

This playbook defines how to handle customer issues during paid alpha. It focuses on customer-facing actions first, then internal settlement. Designed for a small team where one person may handle both.

### 1.1 Key Principle

**Customer first, settlement second.**

1. Acknowledge the customer within SLA
2. Resolve or set expectations
3. Then handle internal payout/refund mechanics

### 1.2 Support Channels (Alpha)

| Channel | Response SLA | Owner |
|---------|--------------|-------|
| support@emailgpt.io | 4 hours | Ops Lead |
| In-app chat/ticket | 4 hours | Ops Lead |
| Escalation (urgent) | 1 hour | COO |

### 1.3 Quick Reference

| Issue Type | Customer SLA | Resolution SLA |
|------------|--------------|----------------|
| Payment confusion | 4 hours | Same day |
| Dissatisfaction | 4 hours | 24 hours |
| Delivery miss | 2 hours | 24 hours |
| Refund request | 4 hours | 24-48 hours |
| Dispute escalation | 1 hour | 24-72 hours |

---

## 2. Issue Type Workflows

### 2.1 Payment Confusion

**Definition:** Customer doesn't understand a charge, sees unexpected amount, or has billing questions.

**Common Triggers:**
- "What is this charge?"
- "I was charged twice"
- "The amount is wrong"
- "When will I be charged?"

**Workflow:**

```
┌─────────────────────────────────────────────────────────┐
│ STEP 1: ACKNOWLEDGE (SLA: 4 hours)                      │
│ "Thanks for reaching out. I'm looking into this now."  │
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 2: INVESTIGATE                                      │
│ - Pull transaction history (Stripe)                      │
│ - Check task history and quotes                          │
│ - Verify amounts match quotes                            │
└─────────────────────────┬───────────────────────────────┘
                          │
            ┌─────────────┴─────────────┐
            ▼                           ▼
      [CHARGE VALID]             [CHARGE ERROR]
            │                           │
            ▼                           ▼
┌──────────────────────┐    ┌──────────────────────────┐
│ STEP 3A: EXPLAIN     │    │ STEP 3B: CORRECT         │
│ - Show quote details │    │ - Apologize              │
│ - Link to task       │    │ - Process refund/adjust  │
│ - Offer breakdown    │    │ - Explain what happened  │
└──────────────────────┘    └──────────────────────────┘
```

**Response Templates:**

*Valid charge:*
```
Hi [Name],

I looked into this and can explain the charge:

- Task: [Task name/ID]
- Quote accepted: [Date]
- Amount: $[X] (breakdown: $[base] task + $[fee] platform fee)
- Charged: [Date]

You can see the full details in your dashboard: [link]

Let me know if you have any other questions!

Best,
[Support]
```

*Charge error:*
```
Hi [Name],

You're right — there was an error with this charge. I apologize for the confusion.

I've [processed a refund / corrected the amount]. You should see $[X] back in your account within 5-10 business days.

Here's what happened: [brief explanation]

Thank you for your patience, and sorry again for the inconvenience.

Best,
[Support]
```

**Internal Action:** Log in Exception Log. If error, document root cause.

---

### 2.2 Customer Dissatisfaction

**Definition:** Customer unhappy with result but not requesting refund (yet).

**Common Triggers:**
- "This isn't what I asked for"
- "The quality is poor"
- "I expected more"
- "This doesn't meet my needs"

**Workflow:**

```
┌─────────────────────────────────────────────────────────┐
│ STEP 1: ACKNOWLEDGE & EMPATHIZE (SLA: 4 hours)          │
│ "I'm sorry to hear this didn't meet your expectations." │
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 2: UNDERSTAND THE GAP                               │
│ - What specifically didn't work?                         │
│ - Was the spec clear?                                    │
│ - Is this fixable?                                       │
└─────────────────────────┬───────────────────────────────┘
                          │
            ┌─────────────┴─────────────┐
            ▼                           ▼
      [FIXABLE]                   [NOT FIXABLE]
            │                           │
            ▼                           ▼
┌──────────────────────┐    ┌──────────────────────────┐
│ STEP 3A: OFFER FIX   │    │ STEP 3B: OFFER OPTIONS   │
│ - Free revision      │    │ - Goodwill credit        │
│ - Clarify scope      │    │ - Partial refund         │
│ - Set new ETA        │    │ - Full refund (if valid) │
└──────────────────────┘    └──────────────────────────┘
```

**Response Templates:**

*Offering revision:*
```
Hi [Name],

I'm sorry this didn't hit the mark. I'd like to make it right.

Based on your feedback, here's what I understand needs to change:
- [Issue 1]
- [Issue 2]

I can have this revised by [date] at no extra cost. Does that work for you?

Best,
[Support]
```

*Offering options:*
```
Hi [Name],

I understand this didn't meet your expectations, and I'm sorry for that.

Here are some options:
1. We can apply a $[X] credit to your account for future tasks
2. I can process a [partial/full] refund of $[X]

Let me know which works best for you, or if there's another way I can help.

Best,
[Support]
```

**Resolution Matrix:**

| Gap Type | First Offer | If Rejected |
|----------|-------------|-------------|
| Spec unclear (our fault) | Free revision | Full refund |
| Spec unclear (shared) | Free revision | 50% refund |
| Quality below standard | Free revision | Full refund |
| Subjective preference | Goodwill credit (10%) | No further |
| Scope creep (customer) | Explain scope | Offer paid revision |

**Internal Action:** Log dissatisfaction. If revision, track to completion. If recurring pattern, escalate to COO.

---

### 2.3 Delivery Miss

**Definition:** Task not delivered by promised ETA.

**Common Triggers:**
- "Where is my deliverable?"
- "It's late"
- "I needed this by [date]"
- System alert: ETA passed

**Workflow:**

```
┌─────────────────────────────────────────────────────────┐
│ STEP 1: PROACTIVE NOTIFY (if possible) OR ACKNOWLEDGE   │
│ SLA: 2 hours from ETA pass                              │
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 2: GET STATUS FROM PROVIDER                         │
│ - What's the actual progress?                            │
│ - Realistic new ETA?                                     │
│ - Any blockers?                                          │
└─────────────────────────┬───────────────────────────────┘
                          │
            ┌─────────────┴─────────────┐
            ▼                           ▼
      [WILL DELIVER]             [CANNOT DELIVER]
            │                           │
            ▼                           ▼
┌──────────────────────┐    ┌──────────────────────────┐
│ STEP 3A: UPDATE      │    │ STEP 3B: RECOVER         │
│ - New ETA            │    │ - Offer reassignment     │
│ - Offer compensation │    │ - OR full refund         │
│ - Apologize          │    │ - Apologize              │
└──────────────────────┘    └──────────────────────────┘
```

**Response Templates:**

*Update with new ETA:*
```
Hi [Name],

I apologize — your task is running behind schedule. Here's the current status:

- Original ETA: [date]
- New ETA: [date]
- Reason: [brief explanation]

As a thank you for your patience, I'm applying a [10/15/20]% discount to this task.

If the new timeline doesn't work for you, let me know and we can discuss alternatives.

Best,
[Support]
```

*Cannot deliver:*
```
Hi [Name],

I'm very sorry, but we won't be able to complete your task as planned. [Brief explanation if appropriate]

Here are your options:
1. We reassign to another provider (new ETA: [date])
2. Full refund processed immediately

I sincerely apologize for the inconvenience. Which would you prefer?

Best,
[Support]
```

**Compensation Schedule:**

| Delay | Customer Compensation | Provider Impact |
|-------|----------------------|-----------------|
| < 24 hours | 10% discount | Coaching |
| 24-48 hours | 15% discount | Warning |
| > 48 hours | 20% discount OR cancel | Review |
| Cannot complete | Full refund | No payout |

**Internal Action:** Log delay. Update provider reliability score. If pattern, escalate.

---

### 2.4 Refund Request

**Definition:** Customer explicitly asks for money back.

**Common Triggers:**
- "I want a refund"
- "Please cancel and refund"
- "I want my money back"

**Workflow:**

```
┌─────────────────────────────────────────────────────────┐
│ STEP 1: ACKNOWLEDGE (SLA: 4 hours)                      │
│ "I've received your refund request and am reviewing it."│
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 2: ASSESS ELIGIBILITY                               │
│ - Task status (pre-work? in-progress? complete?)         │
│ - Valid reason?                                          │
│ - Policy allows?                                         │
└─────────────────────────┬───────────────────────────────┘
                          │
            ┌─────────────┴─────────────┐
            ▼                           ▼
      [ELIGIBLE]                  [NOT ELIGIBLE]
            │                           │
            ▼                           ▼
┌──────────────────────┐    ┌──────────────────────────┐
│ STEP 3A: PROCESS     │    │ STEP 3B: EXPLAIN + OFFER │
│ - Confirm amount     │    │ - Why not eligible       │
│ - Process refund     │    │ - Alternative options    │
│ - Confirm to customer│    │ - Escalation path        │
└──────────────────────┘    └──────────────────────────┘
```

**Eligibility Quick Check:**

| Situation | Refund Eligible? | Amount |
|-----------|------------------|--------|
| Task not started | ✅ Yes | 100% |
| Task in progress (cancel) | ✅ Yes | Pro-rata |
| Complete, quality issue | ✅ Yes (after review) | Per quality flow |
| Complete, accepted | ❌ No | 0% |
| Complete, auto-accepted (timeout) | ⚠️ Case-by-case | 0-50% |
| Changed mind (no fault) | ❌ No | 0% (offer credit) |

**Response Templates:**

*Approved refund:*
```
Hi [Name],

I've approved your refund request. Here are the details:

- Original charge: $[X]
- Refund amount: $[Y]
- Reason: [brief]
- Timeline: 5-10 business days to appear in your account

The refund has been processed. Is there anything else I can help with?

Best,
[Support]
```

*Denied refund:*
```
Hi [Name],

I've reviewed your refund request. Unfortunately, I'm not able to process a refund in this case because [reason — e.g., "the task was completed and accepted"].

However, I want to help. Here are some options:
1. A $[X] account credit for a future task
2. If there's a specific issue with the delivery, I can arrange a revision

Would either of these work for you? If you feel this decision is unfair, you can request an escalation and our team lead will review.

Best,
[Support]
```

**Approval Authority:**

| Amount | Approver | Notes |
|--------|----------|-------|
| < $50 | Ops Lead | Same-day decision |
| $50-500 | Ops Lead | Document rationale |
| $500-2000 | COO | 48h decision |
| > $2000 | CEO | 72h decision |

**Internal Action:** 
1. Log refund decision
2. Process via Stripe
3. Adjust provider payout if applicable
4. Update Exception Log

---

### 2.5 Dispute Escalation

**Definition:** Customer escalates after initial resolution unsatisfactory, threatens action, or dispute becomes adversarial.

**Escalation Triggers:**
- "I want to speak to a manager"
- "I'm going to file a chargeback"
- "I'll report you to [authority]"
- "This is unacceptable" (after resolution offered)
- Legal language ("lawyer", "sue", "legal action")
- 2+ back-and-forth without resolution

**Workflow:**

```
┌─────────────────────────────────────────────────────────┐
│ STEP 1: ESCALATE INTERNALLY (SLA: 1 hour)               │
│ - Tag COO immediately                                    │
│ - Do NOT make promises you can't keep                    │
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 2: ACKNOWLEDGE TO CUSTOMER                          │
│ "I'm escalating this to our team lead for review."      │
└─────────────────────────┬───────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────┐
│ STEP 3: COO REVIEWS                                      │
│ - Full thread history                                    │
│ - Transaction details                                    │
│ - Policy check                                           │
│ - Risk assessment                                        │
└─────────────────────────┬───────────────────────────────┘
                          │
            ┌─────────────┼─────────────┐
            ▼             ▼             ▼
      [RESOLVE]     [HOLD FIRM]    [ESCALATE TO CEO]
            │             │             │
            ▼             ▼             ▼
┌───────────────┐ ┌───────────────┐ ┌───────────────┐
│ Make customer │ │ Explain final │ │ CEO decision  │
│ whole + extra │ │ position      │ │ within 24h    │
└───────────────┘ └───────────────┘ └───────────────┘
```

**Response Template (Escalation Acknowledgment):**

```
Hi [Name],

I understand you're frustrated, and I apologize that we haven't resolved this to your satisfaction yet.

I'm escalating this to our team lead, who will personally review your case. You'll hear back within [24 hours].

Thank you for your patience.

Best,
[Support]
```

**COO Decision Framework:**

| Factor | Lean Toward Resolve | Lean Toward Hold Firm |
|--------|--------------------|-----------------------|
| Customer is right | ✓ | |
| Policy was unclear | ✓ | |
| High LTV customer | ✓ | |
| Our error involved | ✓ | |
| Customer unreasonable | | ✓ |
| Policy was clear | | ✓ |
| Precedent risk | | ✓ |
| Fraud indicators | | ✓ |

**Escalate to CEO when:**
- Amount > $2000
- Legal action threatened or initiated
- Media/social media risk
- VIP/partner customer
- COO uncertain

**Internal Action:** 
1. Full documentation in Exception Log
2. Decision record if policy exception
3. Post-mortem if systemic issue

---

## 3. Customer-Facing vs Internal Actions

### 3.1 Timing Principle

| Action | When |
|--------|------|
| Customer acknowledgment | Within SLA (same day) |
| Customer resolution offer | Within 24h |
| Internal settlement | After customer resolved |
| Provider notification | After customer resolved |
| Payout adjustment | After dispute closed |

### 3.2 Action Separation

**DO in Customer Thread:**
- Acknowledge
- Apologize
- Explain what happened
- Offer resolution
- Confirm outcome

**DO NOT in Customer Thread:**
- Blame provider by name
- Discuss internal payout details
- Promise things requiring approval
- Share internal policies verbatim

**DO Internally (After Customer):**
- Log exception
- Adjust payouts
- Notify/coach provider
- Process refund mechanics
- Update metrics

---

## 4. SLA Summary

| Issue Type | Acknowledge | First Response | Resolution |
|------------|-------------|----------------|------------|
| Payment confusion | 4h | 4h | Same day |
| Dissatisfaction | 4h | 4h | 24h |
| Delivery miss | 2h | 2h | 24h |
| Refund (< $500) | 4h | 24h | 48h |
| Refund (> $500) | 4h | 24h | 48-72h |
| Escalation | 1h | 1h | 24-72h |

---

## 5. Tools & Templates

### 5.1 Support Tools (Alpha)

| Tool | Purpose |
|------|---------|
| Gmail (support@) | Inbound tickets |
| Stripe Dashboard | Payment lookup, refunds |
| Task Database | History, status |
| Exception Log | Decision tracking |
| Slack #alpha-support | Team coordination |

### 5.2 Template Library

All templates in Section 2 workflows. Quick links:
- Payment valid → 2.1
- Payment error → 2.1
- Offering revision → 2.2
- Offering options → 2.2
- ETA update → 2.3
- Cannot deliver → 2.3
- Approved refund → 2.4
- Denied refund → 2.4
- Escalation ack → 2.5

### 5.3 Daily Checklist

```
□ Clear overnight tickets (by 10am)
□ Check open exceptions
□ Follow up on pending resolutions
□ Process approved refunds
□ Update Exception Log
□ EOD summary (if escalations)
```

---

## 6. Escalation Contacts

| Role | Slack | Email | When |
|------|-------|-------|------|
| Ops Lead | @opslead | ops@emailgpt.io | First line |
| COO | @coo | coo@emailgpt.io | > $500, legal, stuck |
| CEO (Anand) | @anand | anand@emailgpt.io | > $2000, CEO request |

---

## 7. Metrics to Track

### 7.1 Support Health

| Metric | Target | Track |
|--------|--------|-------|
| First response time | < 4h | Daily |
| Resolution time | < 24h | Daily |
| Customer satisfaction | > 4.0/5 | Weekly |
| Escalation rate | < 10% | Weekly |
| Refund rate | < 5% | Weekly |

### 7.2 Red Flags

Escalate to COO if:
- 3+ unresolved tickets > 24h old
- Same issue type 3+ times/week
- Customer satisfaction dropping
- Refund rate > 10%

---

*Document Version: 1.0*  
*Last Updated: 2026-05-01*  
*Review: Weekly during alpha*
