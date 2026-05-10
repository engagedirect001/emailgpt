# Manual Payout Ledger & Reconciliation Template

**Document ID:** EMA-81  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Give ops one standard ledger and reconciliation workflow for paid alpha settlements

---

## 1. Overview

This template is the minimum finance control layer for paid alpha. It is optimized for low transaction volume and manual review.

It tracks:
- customer payment state,
- provider payout obligation,
- hold and release status,
- reconciliation exceptions,
- approval evidence before funds move.

Use this with:
- `docs/operations/SETTLEMENT_POLICY_MATRIX.md`
- `docs/operations/PAYMENT_ACTIVATION_CHECKLIST.md`
- `docs/operations/ALPHA_OPERATOR_RUNBOOK.md`

---

## 2. Ledger Structure

One row per task payment event.

### 2.1 Required Fields

| Column | Description |
|--------|-------------|
| Ledger ID | Unique record ID, e.g. LEDGER-YYYYMMDD-001 |
| Task ID | Internal task reference |
| Customer Name | Customer / account |
| Customer Email | Billing contact |
| Provider Name | Assigned provider/operator |
| Provider ID | Internal provider reference |
| Quote Amount | Total approved charge |
| Currency | USD for alpha unless stated otherwise |
| Payment Method | Stripe / invoice / bank transfer |
| Auth Status | Not started / authorized / failed / released |
| Auth Date | Date payment was authorized |
| Capture Status | Pending / captured / failed / refunded partial / refunded full |
| Capture Date | Date funds captured |
| Gross Cash In | Total customer cash collected |
| Platform Fee | Platform retained amount |
| Provider Gross Obligation | Provider amount before holds/adjustments |
| Hold Reason | Standard / first-time / dispute / quality / fraud / none |
| Hold Until | Date eligible for release |
| Adjustment Type | None / partial refund / credit / penalty / goodwill |
| Adjustment Amount | Financial adjustment amount |
| Net Provider Payout | Actual provider payment due |
| Payout Status | Pending / approved / paid / held / cancelled |
| Payout Batch ID | Weekly batch reference |
| Payout Date | Date funds released |
| Reconciliation Status | Unreviewed / matched / exception / resolved |
| Evidence Complete | Yes / No |
| Approval Owner | Ops / COO / Founder |
| Notes | Freeform exception notes |

---

## 3. CSV Template

Use the following column order for the working ledger:

```csv
Ledger ID,Task ID,Customer Name,Customer Email,Provider Name,Provider ID,Quote Amount,Currency,Payment Method,Auth Status,Auth Date,Capture Status,Capture Date,Gross Cash In,Platform Fee,Provider Gross Obligation,Hold Reason,Hold Until,Adjustment Type,Adjustment Amount,Net Provider Payout,Payout Status,Payout Batch ID,Payout Date,Reconciliation Status,Evidence Complete,Approval Owner,Notes
```

---

## 4. Reconciliation Cadence

### 4.1 Daily Review

Perform once each business day:
- review new authorizations,
- review captures from prior 24h,
- identify failed captures or mismatches,
- flag tasks with missing evidence,
- confirm open holds are still valid.

### 4.2 Weekly Settlement Review

Perform before payout batch release:
1. Pull all completed tasks eligible for payout.
2. Confirm captured cash matches quote or approved adjusted amount.
3. Confirm refund/credit adjustments are reflected.
4. Confirm hold rules applied correctly.
5. Confirm provider net payout matches settlement policy.
6. Mark each row matched or exception.
7. Submit payout batch for COO approval.

---

## 5. Evidence Package Before Releasing Funds

A payout row is not releasable until all minimum evidence exists.

### 5.1 Required Evidence

- [ ] Customer accepted quote or payment terms
- [ ] Successful authorization/capture visible in payment system
- [ ] Task marked complete or accepted
- [ ] No unresolved dispute, refund request, or quality hold
- [ ] Any manual adjustment documented with rationale
- [ ] Provider payout amount calculated and checked
- [ ] Approval owner recorded

### 5.2 Extra Evidence for Exceptions

If there was a hold, refund, or dispute:
- [ ] Exception log entry linked
- [ ] Decision note recorded
- [ ] Customer-facing resolution documented
- [ ] Adjustment reflected in ledger row

---

## 6. Exception Handling Rules

### 6.1 Mark as Exception If

Set `Reconciliation Status = exception` when:
- captured amount does not match quote,
- provider payout does not match formula,
- refund processed but not reflected,
- payout released before evidence complete,
- hold expired without explicit release decision,
- task completion status conflicts with cash status.

### 6.2 Exception Workflow

1. Freeze payout on affected row.
2. Add clear note describing mismatch.
3. Assign owner for fix.
4. Resolve payment/task status mismatch.
5. Recalculate net provider payout.
6. Mark row `resolved` only after COO review if money changed.

---

## 7. Simple Payout Logic

### 7.1 Formula

```text
Net Provider Payout = Provider Gross Obligation - Adjustment Amount
```

Where:
- Provider Gross Obligation = Quote Amount - Platform Fee
- Adjustment Amount = refund-related clawback, quality penalty, or approved reduction

### 7.2 Alpha Rules

- No payout if capture failed
- No payout if full refund issued
- Hold payout during dispute
- First-time providers may have extended hold
- Manual approval required before payout batch sent

---

## 8. Batch Control Template

Use one batch summary per payout run.

| Field | Value |
|------|-------|
| Payout Batch ID | BATCH-YYYYMMDD-01 |
| Batch Date | |
| Rows Included | |
| Total Gross Cash In | |
| Total Platform Fees | |
| Total Net Provider Payout | |
| Holds Excluded | |
| Exceptions Excluded | |
| Prepared By | |
| Approved By | |
| Released At | |

---

## 9. Minimal Operating Procedure

### Daily
- [ ] Update ledger for all new charges and captures
- [ ] Review exception rows
- [ ] Confirm holds and refunds are current

### Weekly
- [ ] Prepare payout batch
- [ ] Reconcile all candidate rows
- [ ] Get COO approval
- [ ] Release payouts
- [ ] Mark payout dates and statuses

---

## 10. Definition of Done for a Settled Row

A ledger row is fully settled only when:
- [ ] payment outcome is final,
- [ ] all holds resolved,
- [ ] provider payout released or intentionally cancelled,
- [ ] reconciliation status is `matched` or `resolved`,
- [ ] notes explain any non-standard handling.

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
