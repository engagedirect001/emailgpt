# Alpha Settlement Policy Matrix

**Document ID:** EMA-39  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-01  
**Purpose:** One canonical reference for day-1 alpha settlement operations

---

## 1. Overview

This document consolidates payout hold, refund, and dispute policies into a single operational reference. It synthesizes the payment PRD (EMA-PRD-06), alpha checklist (EMA-26), and exception runbook (EMA-34) into implementation-ready policy tables.

### Quick Reference

| Category | Key Metric |
|----------|------------|
| **Standard Hold** | 72 hours |
| **Payout Timing** | T+7 business days |
| **Refund SLA** | 24 hours decision |
| **Dispute Response** | 48 hours |

---

## 2. Payout Hold Policy Matrix

### 2.1 Hold Durations by Scenario

| Scenario | Hold Duration | Release Trigger | Notes |
|----------|---------------|-----------------|-------|
| **Standard completion** | 72 hours | Auto after hold | Quality review window |
| **First-time provider** | 7 days | Manual approval | Higher risk, build trust |
| **High-value task (>$500)** | 5 days | Manual approval | Additional review |
| **Quality concern flagged** | Until resolved | QA approval | May extend indefinitely |
| **Requester requested review** | +48 hours | Requester approval OR timeout | Max extension |
| **Dispute filed** | Until resolved | Dispute outcome | Funds frozen |
| **Fraud investigation** | Until cleared | Security approval | May result in clawback |
| **Provider account issue** | Until fixed | Account remediation | Bank details, verification |

### 2.2 Hold Decision Tree

```
Task Completed
     │
     ▼
┌─────────────────────┐
│ First-time provider?│
└──────────┬──────────┘
     ┌─────┴─────┐
    YES         NO
     │           │
     ▼           ▼
[7-day hold] ┌─────────────────────┐
             │ High-value (>$500)? │
             └──────────┬──────────┘
                  ┌─────┴─────┐
                 YES         NO
                  │           │
                  ▼           ▼
            [5-day hold] ┌─────────────────────┐
                         │ Quality concern?    │
                         └──────────┬──────────┘
                              ┌─────┴─────┐
                             YES         NO
                              │           │
                              ▼           ▼
                       [Hold until   [72-hour
                        resolved]    standard]
```

### 2.3 Hold Extension Policy

| Condition | Extension | Max Total Hold | Approval |
|-----------|-----------|----------------|----------|
| Requester review request | +48 hours | 5 days | Auto |
| Quality team escalation | +72 hours | 7 days | QA Lead |
| Dispute filed | Indefinite | Until resolved | N/A |
| Ops investigation | +7 days | 14 days | COO |

---

## 3. Refund Policy Matrix

### 3.1 Refund Outcomes by Stage

| Stage | Requester Action | Refund Outcome | Provider Payout |
|-------|------------------|----------------|-----------------|
| **Pre-authorization** | Cancels | 100% (no charge made) | N/A |
| **Post-auth, pre-work** | Cancels | 100% (void auth) | N/A |
| **Work in progress** | Cancels | Pro-rata (work done) | Pro-rata (work done) |
| **Work complete, pending review** | Cancels | 80% max | 20% minimum |
| **Accepted delivery** | N/A | No refund (standard) | 100% |

### 3.2 Refund Outcomes by Exception Type

| Exception | Refund to Requester | Provider Payout | Owner |
|-----------|---------------------|-----------------|-------|
| **Task not started** (provider no-show) | 100% | 0% | Ops Lead |
| **Complete failure** (no deliverable) | 100% | 0% | Ops Lead |
| **Partial failure** (incomplete work) | Pro-rata | Pro-rata | Ops Lead |
| **Quality failure** (unusable) | 100% after failed rework | 0% | Ops Lead |
| **Wrong deliverable** (scope mismatch) | 100% after failed rework | 0% | Ops Lead |
| **Missed ETA** (< 24h delay) | 0-10% goodwill | 100% | Ops Lead |
| **Missed ETA** (24-48h delay) | 10-20% | 80-90% | Ops Lead |
| **Missed ETA** (> 48h delay) | 20%+ OR cancel | 80% max | COO |
| **Buyer's remorse** (no fault) | 0% (standard) | 100% | Ops Lead |
| **Fraud (requester)** | 0% | 100% | COO |
| **Fraud (provider)** | 100% | 0% + ban | COO |

### 3.3 Refund Approval Thresholds

| Amount | Approver | SLA | Notes |
|--------|----------|-----|-------|
| < $50 | Ops Lead | Same day | Auto-approve eligible |
| $50 - $200 | Ops Lead | 24 hours | Document rationale |
| $200 - $500 | Ops Lead + COO review | 24 hours | COO notified |
| $500 - $2000 | COO approval | 48 hours | Must document |
| > $2000 | CEO approval | 72 hours | Escalation required |

### 3.4 Pro-Rata Calculation

```
Pro-rata refund = Total charge × (1 - Completion percentage)

Completion percentage determined by:
1. Milestones completed / Total milestones (if defined)
2. OR Time spent / Estimated time (with caps)
3. OR Ops Lead judgment (document rationale)

Minimum provider payout: 20% of quote (if any work delivered)
Maximum pro-rata refund: 80% (if any work delivered)
```

---

## 4. Dispute Policy Matrix

### 4.1 Dispute Severity Classification

| Severity | Criteria | Owner | Response SLA | Resolution SLA |
|----------|----------|-------|--------------|----------------|
| **Critical** | > $1000, legal threat, fraud | COO | 1 hour | 24 hours |
| **High** | $500-1000, repeat issue, provider escalation | Ops Lead + COO | 4 hours | 48 hours |
| **Medium** | $100-500, standard dispute | Ops Lead | 8 hours | 72 hours |
| **Low** | < $100, minor issue | Ops Lead | 24 hours | 5 days |

### 4.2 Dispute Type → Financial Action

| Dispute Type | Investigation | Likely Outcome | Provider Impact |
|--------------|---------------|----------------|-----------------|
| **Price dispute** (pre-work) | Quote review | Adjust or cancel | None |
| **Price dispute** (post-work) | Value assessment | Partial credit (max 20%) | Full payout |
| **Quality dispute** | Work review | Revision OR refund | Warning if fault |
| **Non-delivery** | Log review | Full refund | No payout + warning |
| **Scope dispute** | Spec review | Mediate OR partial refund | Case-by-case |
| **ETA dispute** | Timeline review | Discount OR cancel | Coaching |
| **Communication dispute** | Thread review | Goodwill credit | Coaching |
| **Unauthorized charge** | Auth verification | Refund if invalid | N/A |
| **Provider quality complaint** | Work review | Mediate | Coaching OR warning |
| **Provider payment complaint** | Payout audit | Release OR escalate | N/A |

### 4.3 Dispute Resolution Matrix

| Dispute Outcome | Requester | Provider | Platform |
|-----------------|-----------|----------|----------|
| **Requester wins** | Full/partial refund | No/partial payout | No fee |
| **Provider wins** | No refund | Full payout | Full fee |
| **Split decision** | Partial refund | Partial payout | Partial fee |
| **Goodwill resolution** | Credit (not refund) | Full payout | Platform absorbs |
| **Fraud confirmed** | Full refund + credit | Ban + clawback | Report |

### 4.4 Escalation Thresholds

| Escalate to COO | Escalate to CEO |
|-----------------|-----------------|
| Amount > $500 | Amount > $2000 |
| Legal threat received | Legal action filed |
| Provider threatens to leave | Partner/VIP customer |
| 3rd occurrence same issue | Media/PR risk |
| Policy exception needed | Security breach |
| Fraud suspected | Fraud confirmed |

---

## 5. Financial Action Summary

### 5.1 Provider Payout Scenarios

| Scenario | Payout % | Timing | Notes |
|----------|----------|--------|-------|
| Happy path (accepted) | 100% | T+7 after hold | Standard |
| Requester cancels pre-work | 0% | N/A | No work done |
| Requester cancels mid-work | Pro-rata | T+7 after resolution | Min 20% if work done |
| Quality issue (provider fault) | 0-50% | After resolution | Depends on rework |
| Quality issue (spec unclear) | 75-100% | After resolution | Shared responsibility |
| Dispute won by provider | 100% | T+7 after resolution | Released from hold |
| Dispute lost by provider | 0% | N/A | Refund to requester |
| Fraud by provider | 0% + clawback | Immediate | Account banned |

### 5.2 Platform Fee Handling

| Scenario | Platform Fee |
|----------|--------------|
| Successful task | 10% of transaction |
| Full refund (provider fault) | Fee refunded to requester |
| Full refund (platform fault) | Fee refunded to requester |
| Partial refund | Pro-rata fee refund |
| Dispute - requester wins | Fee refunded |
| Dispute - provider wins | Fee retained |
| Goodwill credit | Platform absorbs (no fee impact) |

---

## 6. SLA Summary Table

| Process | Acknowledge | Decision | Resolution | Owner |
|---------|-------------|----------|------------|-------|
| Standard refund | 4 hours | 24 hours | 48 hours | Ops Lead |
| Urgent refund (> $500) | 1 hour | 24 hours | 48 hours | COO |
| Critical dispute | 1 hour | 4 hours | 24 hours | COO |
| High dispute | 4 hours | 24 hours | 48 hours | Ops Lead |
| Medium dispute | 8 hours | 48 hours | 72 hours | Ops Lead |
| Low dispute | 24 hours | 72 hours | 5 days | Ops Lead |
| Payout inquiry | 4 hours | 24 hours | 48 hours | Ops Lead |
| Fraud investigation | 1 hour | 24 hours | 72 hours | COO |

---

## 7. Implementation Checklist

### 7.1 Day-1 Alpha Requirements

| Item | Owner | Status |
|------|-------|--------|
| Hold duration rules in system | CTO | ⬜ |
| Refund processing workflow | Ops | ⬜ |
| Dispute tracking sheet | Ops | ⬜ |
| SLA monitoring alerts | CTO | ⬜ |
| Escalation contact list | COO | ⬜ |
| Team trained on matrix | COO | ⬜ |

### 7.2 Quick Reference Cards

**For Ops Lead desk:**
```
REFUND QUICK GUIDE
------------------
< $50: Approve immediately (if eligible)
$50-500: Document + approve
> $500: Escalate to COO

HOLD QUICK GUIDE
----------------
Standard: 72 hours
First-time: 7 days
High-value: 5 days
Dispute: Hold until resolved
```

---

## 8. Change Log

| Date | Change | Author |
|------|--------|--------|
| 2026-05-01 | Initial version | COO |

---

## Appendix A: Decision Examples

### Example 1: Partial Completion Refund
- **Task**: Research project, $300
- **Situation**: Provider completed 60%, requester cancels
- **Outcome**: $120 refund (40%), $180 provider payout (60%)
- **Fee**: $18 refunded, $12 retained

### Example 2: Quality Dispute
- **Task**: Content writing, $150
- **Situation**: Requester claims poor quality
- **Investigation**: Work acceptable but not excellent
- **Outcome**: $30 goodwill credit (20%), full provider payout
- **Platform**: Absorbs $30 from reserve

### Example 3: Provider No-Show
- **Task**: Data analysis, $500
- **Situation**: Provider accepted, never delivered
- **Outcome**: 100% refund, 0% provider payout
- **Provider**: Warning + quality score impact

---

*Document Version: 1.0*  
*Last Updated: 2026-05-01*  
*Review: Weekly during alpha*
