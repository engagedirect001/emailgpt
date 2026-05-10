# Paid Alpha Payment Activation & Manual Settlement Checklist

**Document ID:** EMA-60  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-01  
**Purpose:** Enable founder to decide how first customer payment will be collected and reconciled

---

## Executive Summary

### Recommendation: Hybrid Approach (Stripe + Manual Oversight)

| Option | Pros | Cons | Recommendation |
|--------|------|------|----------------|
| **Stripe only** | Automated, scalable | Setup time, testing needed | ❌ Not for day-1 |
| **Manual invoicing** | Zero integration risk | Doesn't scale, no card auth | ❌ Not for real alpha |
| **Hybrid** | Stripe collects, humans verify | Some manual work | ✅ **Recommended** |

**Why Hybrid?**
- Stripe handles payment collection (cards, compliance, receipts)
- Manual verification catches errors before payout
- Can migrate to full automation once patterns are known
- Safest path for <50 transactions in first cohort

---

## 1. Pre-Activation Checklist

### 1.1 Stripe Account Ready

| # | Item | Owner | Status |
|---|------|-------|--------|
| 1 | Stripe account activated (not test mode) | CTO | ⬜ |
| 2 | Business verification complete | CEO | ⬜ |
| 3 | Bank account linked and verified | CEO | ⬜ |
| 4 | API keys generated (restricted, not publishable) | CTO | ⬜ |
| 5 | Webhook endpoint configured and tested | CTO | ⬜ |
| 6 | Test transactions completed successfully | CTO | ⬜ |

### 1.2 Legal & Compliance

| # | Item | Owner | Status |
|---|------|-------|--------|
| 7 | Terms of Service published | CEO | ⬜ |
| 8 | Privacy Policy published | CEO | ⬜ |
| 9 | Refund policy documented | COO | ✅ (EMA-39) |
| 10 | Customer agreement includes payment terms | CEO | ⬜ |

### 1.3 Operational Readiness

| # | Item | Owner | Status |
|---|------|-------|--------|
| 11 | Support email monitored | Ops | ⬜ |
| 12 | Refund process documented | COO | ✅ (EMA-49) |
| 13 | Dispute process documented | COO | ✅ (EMA-34) |
| 14 | On-call rotation defined | COO | ⬜ |
| 15 | Exception log created | Ops | ⬜ |

### 1.4 First Customer Prerequisites

Before charging **any** customer:

| # | Check | Who Verifies |
|---|-------|--------------|
| A | Customer has accepted ToS | System |
| B | Quote accepted in writing (email/dashboard) | Ops |
| C | Task scope documented | System |
| D | Provider assigned and confirmed | Ops |
| E | Founder aware (first 10 customers) | CEO notified |

---

## 2. Payment Collection Path

### 2.1 Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                    PAID ALPHA PAYMENT FLOW                       │
└─────────────────────────────────────────────────────────────────┘

QUOTE ACCEPTED
      │
      ▼
┌─────────────────┐
│ CREATE PAYMENT  │ ← Stripe PaymentIntent
│ INTENT          │   (manual_capture mode)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ AUTHORIZE CARD  │ ← Customer card charged (held, not captured)
│ (hold funds)    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ TASK EXECUTION  │ ← Provider works on task
│                 │
└────────┬────────┘
         │
    ┌────┴────┐
    ▼         ▼
[COMPLETE]  [FAIL/CANCEL]
    │              │
    ▼              ▼
┌─────────────┐  ┌─────────────┐
│ MANUAL      │  │ VOID AUTH   │ ← No charge to customer
│ REVIEW      │  │ (release)   │
│ (Ops Lead)  │  └─────────────┘
└──────┬──────┘
       │
       ▼
┌─────────────────┐
│ CAPTURE PAYMENT │ ← Funds actually collected
│ (after review)  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ MANUAL PAYOUT   │ ← T+7, after hold period
│ (weekly batch)  │
└─────────────────┘
```

### 2.2 Key Decision: Manual Capture

**Why manual capture mode?**
- Authorization holds funds but doesn't charge until we say
- Gives 7 days to verify task completion before capturing
- If task fails, we release the hold (no refund needed)
- Customer sees pending charge, then either capture or release

**Authorization window:** 7 days (Stripe standard)

### 2.3 Collection Steps

| Step | Action | Owner | Timing |
|------|--------|-------|--------|
| 1 | Create PaymentIntent | System | On quote accept |
| 2 | Authorize card | System | Immediate |
| 3 | Verify authorization success | Ops | < 1 hour |
| 4 | Task execution | Provider | Per quote |
| 5 | Completion review | Ops | < 24 hours |
| 6 | Capture decision | Ops Lead | Same day |
| 7 | Capture or release | Ops Lead | Manual action |
| 8 | Payout approval | COO | Weekly |
| 9 | Execute payout | Ops | T+7 |

---

## 3. Settlement Checklist (First Week)

### 3.1 Daily Checks

| Time | Check | Owner | Action if Fail |
|------|-------|-------|----------------|
| 9 AM | Open authorizations > 5 days old | Ops | Capture or release decision |
| 9 AM | Failed captures overnight | Ops | Retry or escalate |
| 9 AM | New disputes received | Ops | Start response SLA |
| 5 PM | All completed tasks have capture decision | Ops | Clear backlog |
| 5 PM | Exception log updated | Ops | Document any issues |

### 3.2 Weekly Settlement Batch

**Day: Every Friday (or day before if holiday)**

| # | Step | Owner | Check |
|---|------|-------|-------|
| 1 | Pull all completed tasks from previous week | Ops | List generated |
| 2 | Verify each has successful capture | Ops | No pending auths |
| 3 | Match captures to provider work | Ops | All reconciled |
| 4 | Calculate provider payouts | System | Amounts verified |
| 5 | Apply any holds (quality, dispute, first-time) | Ops | Holds flagged |
| 6 | Generate payout batch | Ops | Spreadsheet ready |
| 7 | COO approval | COO | Signed off |
| 8 | Execute payouts | Ops | Transfers initiated |
| 9 | Confirm payout receipt (spot check) | Ops | No failures |

### 3.3 Reconciliation Spreadsheet (First Week)

Maintain manually for first cohort:

| Column | Description |
|--------|-------------|
| Task ID | Internal reference |
| Customer | Name/email |
| Provider | Name/email |
| Quote Amount | Agreed price |
| Auth Date | When authorized |
| Auth Status | Success/Failed |
| Capture Date | When captured |
| Capture Amount | Actual charge |
| Platform Fee | Our take |
| Provider Payout | Their take |
| Payout Date | When paid |
| Payout Status | Pending/Complete/Held |
| Notes | Any exceptions |

---

## 4. Refund & Exception Handling

### 4.1 Refund Path (Alpha)

| Scenario | Action | Stripe Operation |
|----------|--------|------------------|
| Auth only, task cancelled | Release authorization | Cancel PaymentIntent |
| Captured, quality issue | Full/partial refund | Create Refund |
| Captured, dispute filed | Hold payout, respond | Dispute response |

### 4.2 Manual Refund Process

```
1. Verify refund eligibility (per EMA-39)
2. Document reason in Exception Log
3. Get approval (per threshold)
4. Process in Stripe Dashboard
5. Confirm customer received
6. Adjust provider payout if needed
7. Update reconciliation spreadsheet
```

### 4.3 First-Week Exception Alerts

Escalate to COO immediately if:
- [ ] Any authorization fails
- [ ] Any capture fails
- [ ] Any dispute filed
- [ ] Customer complains about charge
- [ ] Provider complains about payout
- [ ] Amounts don't reconcile

---

## 5. Go-Live Checklist

### Day Before First Charge

| # | Item | Owner | Done |
|---|------|-------|------|
| 1 | All Section 1 items complete | COO | ⬜ |
| 2 | Test authorization with real card (self) | CTO | ⬜ |
| 3 | Test capture with real card (self) | CTO | ⬜ |
| 4 | Test refund with real card (self) | CTO | ⬜ |
| 5 | Reconciliation spreadsheet created | Ops | ⬜ |
| 6 | Support email tested | Ops | ⬜ |
| 7 | On-call phone working | Ops | ⬜ |
| 8 | CEO confirms go-live | CEO | ⬜ |

### First Charge (Founder Present)

| # | Step | Who |
|---|------|-----|
| 1 | Customer accepts quote | Customer |
| 2 | Authorization created | System |
| 3 | Verify in Stripe Dashboard | Ops + CEO |
| 4 | Provider completes task | Provider |
| 5 | Quality review | Ops |
| 6 | Capture decision | Ops + CEO |
| 7 | Capture executed | Ops |
| 8 | Verify in Stripe Dashboard | Ops + CEO |
| 9 | Customer receipt sent | System |
| 10 | Log in reconciliation sheet | Ops |

---

## 6. Fallback: Manual Invoice Path

If Stripe integration blocked, use manual invoicing:

### 6.1 When to Use

- Stripe account verification delayed
- Technical integration issue
- Customer prefers invoice
- High-value custom deal

### 6.2 Manual Invoice Process

```
1. Create invoice (Stripe Invoice or PDF)
2. Send to customer email
3. Customer pays via link or bank transfer
4. Confirm payment received
5. Mark task as paid in system
6. Proceed with task execution
7. Manual payout to provider
```

### 6.3 Manual Invoice Limitations

| Issue | Impact |
|-------|--------|
| No card pre-authorization | Risk of non-payment |
| Payment delay | Cash flow impact |
| Manual tracking | Error prone |
| No automated receipts | More customer questions |

**Recommendation:** Only use for exceptional cases. Default to Stripe.

---

## 7. Metrics to Track (First Week)

| Metric | Target | Track |
|--------|--------|-------|
| Authorization success rate | > 95% | Per transaction |
| Capture success rate | > 99% | Per transaction |
| Time to capture (after completion) | < 24h | Average |
| Refund rate | < 5% | Weekly |
| Reconciliation accuracy | 100% | Weekly |
| Disputes | 0 | Cumulative |

---

## 8. Decision for Founder

### Ready to Charge When:

1. ✅ Stripe account verified and tested
2. ✅ Legal documents published
3. ✅ Operations team trained
4. ✅ First transaction tested end-to-end
5. ✅ CEO confirms go-live

### Founder Action Required:

- [ ] Review this checklist
- [ ] Confirm Stripe vs manual vs hybrid decision
- [ ] Sign off on go-live date
- [ ] Be available for first real charge

---

## Appendix: Quick Reference

### Stripe Dashboard Actions

| Action | Path |
|--------|------|
| View PaymentIntent | Payments → [ID] |
| Capture authorized payment | Payments → [ID] → Capture |
| Cancel authorization | Payments → [ID] → Cancel |
| Issue refund | Payments → [ID] → Refund |
| View disputes | Disputes |
| Create payout | Payouts → Pay out funds |

### Key Contacts

| Role | Purpose |
|------|---------|
| CEO (Anand) | Go-live approval, first charge presence |
| CTO | Stripe integration, technical issues |
| COO | Payout approval, escalations |
| Ops Lead | Daily operations, refunds |

---

*Document Version: 1.0*  
*Last Updated: 2026-05-01*  
*Review: Before each cohort expansion*
