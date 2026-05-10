# Alpha Payment Operations Checklist & Stripe Connect Readiness

**Document ID:** EMA-26  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-01  
**Based On:** EMA-PRD-06 (Payment Protection & Delayed Payout Workflow)

---

## Executive Summary

This document provides the implementation-ready checklist for launching EmailGPT's payment operations in alpha. It translates the payment PRD into actionable setup steps, identifies gating requirements, and documents operational risks.

**Alpha Timeline:** Target Q3 2026  
**Gating Review:** All P0 items must be complete before alpha launch

---

## 1. Stripe Connect Setup Checklist

### 1.1 Platform Account Setup

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 1.1.1 | Create Stripe platform account | CTO | None | ⬜ Pending | P0 |
| 1.1.2 | Complete Stripe Connect application | COO | 1.1.1 | ⬜ Pending | P0 |
| 1.1.3 | Submit platform verification documents | COO | 1.1.2 | ⬜ Pending | P0 |
| 1.1.4 | Configure platform branding | CMO | 1.1.2 | ⬜ Pending | P1 |
| 1.1.5 | Set up production API keys | CTO | 1.1.3 approved | ⬜ Pending | P0 |
| 1.1.6 | Configure webhook endpoints | CTO | 1.1.5 | ⬜ Pending | P0 |
| 1.1.7 | Set up Stripe Dashboard access for ops team | COO | 1.1.3 | ⬜ Pending | P0 |

### 1.2 Connect Account Model Selection

**Decision Required:** Express vs. Custom accounts

| Option | Pros | Cons | Recommendation |
|--------|------|------|----------------|
| **Express** | Fast onboarding, Stripe handles compliance, lower liability | Less control, Stripe branding | ✅ **Alpha** |
| **Custom** | Full control, white-label, custom flows | High compliance burden, slower | Future (post-GA) |

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 1.2.1 | Confirm Express account model for alpha | COO | Business decision | ⬜ Pending | P0 |
| 1.2.2 | Document account model limitations | COO | 1.2.1 | ⬜ Pending | P1 |
| 1.2.3 | Plan Custom account migration path | COO | 1.2.1 | ⬜ Pending | P2 |

### 1.3 Connected Account Onboarding

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 1.3.1 | Implement Express account creation API | CTO | 1.1.5 | ⬜ Pending | P0 |
| 1.3.2 | Build onboarding redirect flow | CTO | 1.3.1 | ⬜ Pending | P0 |
| 1.3.3 | Handle onboarding webhooks (account.updated) | CTO | 1.1.6 | ⬜ Pending | P0 |
| 1.3.4 | Store connected account status | CTO | 1.3.3 | ⬜ Pending | P0 |
| 1.3.5 | Build provider payout setup UI | CTO | 1.3.2 | ⬜ Pending | P0 |
| 1.3.6 | Test onboarding flow end-to-end | QA | 1.3.5 | ⬜ Pending | P0 |

---

## 2. Payment Flow Implementation

### 2.1 Quote & Authorization

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 2.1.1 | Implement quote creation API | CTO | Schema design | ⬜ Pending | P0 |
| 2.1.2 | Build PaymentIntent creation (authorize only) | CTO | 1.1.5 | ⬜ Pending | P0 |
| 2.1.3 | Handle 3D Secure / SCA flows | CTO | 2.1.2 | ⬜ Pending | P0 |
| 2.1.4 | Implement authorization expiry handling | CTO | 2.1.2 | ⬜ Pending | P1 |
| 2.1.5 | Build quote acceptance UI/API | CTO | 2.1.1 | ⬜ Pending | P0 |
| 2.1.6 | Test authorization flow with test cards | QA | 2.1.3 | ⬜ Pending | P0 |

### 2.2 Capture & Escrow

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 2.2.1 | Implement capture on task start | CTO | 2.1.2 | ⬜ Pending | P0 |
| 2.2.2 | Build escrow hold tracking | CTO | 2.2.1 | ⬜ Pending | P0 |
| 2.2.3 | Implement hold duration rules | CTO | 2.2.2 | ⬜ Pending | P1 |
| 2.2.4 | Build capture failure handling | CTO | 2.2.1 | ⬜ Pending | P0 |
| 2.2.5 | Test capture scenarios | QA | 2.2.4 | ⬜ Pending | P0 |

### 2.3 Payout Release

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 2.3.1 | Implement Transfer API to connected accounts | CTO | 1.3.4 | ⬜ Pending | P0 |
| 2.3.2 | Build completion-triggered release | CTO | 2.3.1 | ⬜ Pending | P0 |
| 2.3.3 | Implement payout fee calculation | CTO | 2.3.1 | ⬜ Pending | P0 |
| 2.3.4 | Handle transfer failures | CTO | 2.3.1 | ⬜ Pending | P0 |
| 2.3.5 | Build payout tracking dashboard | CTO | 2.3.2 | ⬜ Pending | P1 |
| 2.3.6 | Test payout flow end-to-end | QA | 2.3.4 | ⬜ Pending | P0 |

---

## 3. Payout Schedule Configuration

### 3.1 Alpha Payout Settings

| Setting | Alpha Value | Rationale | Post-Alpha |
|---------|-------------|-----------|------------|
| **Payout frequency** | Manual | Control during alpha | Daily automatic |
| **Minimum hold period** | 72 hours | Quality review time | 24-48 hours by tier |
| **Payout delay** | T+7 business days | Dispute buffer | T+3 to T+7 by tier |
| **Minimum payout** | $25 | Reduce transaction costs | $10 |

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 3.1.1 | Configure platform payout schedule | COO | 1.1.3 | ⬜ Pending | P0 |
| 3.1.2 | Document manual payout process | COO | 3.1.1 | ⬜ Pending | P0 |
| 3.1.3 | Set up payout approval workflow | COO | 3.1.1 | ⬜ Pending | P0 |
| 3.1.4 | Create payout runbook | COO | 3.1.2, 3.1.3 | ⬜ Pending | P0 |

---

## 4. Dispute Workflow

### 4.1 Dispute Handling Setup

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 4.1.1 | Configure dispute webhook handling | CTO | 1.1.6 | ⬜ Pending | P0 |
| 4.1.2 | Build dispute notification system | CTO | 4.1.1 | ⬜ Pending | P0 |
| 4.1.3 | Create dispute response templates | COO | None | ⬜ Pending | P0 |
| 4.1.4 | Define dispute SLAs (alpha) | COO | None | ⬜ Pending | P0 |
| 4.1.5 | Set up dispute tracking in ops dashboard | CTO | 4.1.1 | ⬜ Pending | P1 |
| 4.1.6 | Train ops team on dispute process | COO | 4.1.3, 4.1.4 | ⬜ Pending | P0 |

### 4.2 Alpha Dispute Process

```
┌─────────────────┐
│ DISPUTE OPENED  │ ← Stripe webhook
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ NOTIFY OPS TEAM │ ← Slack + email, <1 hour SLA
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ GATHER EVIDENCE │ ← Task logs, communications, deliverables
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ SUBMIT RESPONSE │ ← Via Stripe Dashboard (manual for alpha)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ TRACK OUTCOME   │ ← Update internal records
└─────────────────┘
```

### 4.3 Dispute SLAs (Alpha)

| Stage | SLA | Owner |
|-------|-----|-------|
| Detection | <1 hour from webhook | Automated |
| Triage | <4 hours | Ops |
| Evidence gathering | <24 hours | Ops + Provider |
| Response submission | <48 hours (well before Stripe deadline) | Ops |
| Outcome tracking | <24 hours after resolution | Ops |

---

## 5. Refund Handling

### 5.1 Refund Process Setup

| # | Task | Owner | Dependency | Status | Gating |
|---|------|-------|------------|--------|--------|
| 5.1.1 | Implement Refund API integration | CTO | 2.2.1 | ⬜ Pending | P0 |
| 5.1.2 | Build refund request workflow | CTO | 5.1.1 | ⬜ Pending | P0 |
| 5.1.3 | Define refund approval thresholds | COO | None | ⬜ Pending | P0 |
| 5.1.4 | Create refund policy document | COO | None | ⬜ Pending | P0 |
| 5.1.5 | Implement partial refund support | CTO | 5.1.1 | ⬜ Pending | P1 |
| 5.1.6 | Build refund tracking | CTO | 5.1.1 | ⬜ Pending | P1 |

### 5.2 Alpha Refund Thresholds

| Amount | Approval Required | Owner |
|--------|-------------------|-------|
| < $50 | Auto-approve (ops discretion) | Ops Lead |
| $50 - $500 | Ops Lead approval | COO escalation |
| > $500 | COO approval | CEO escalation |
| Any disputed | COO approval | Legal consultation |

---

## 6. Operational Ownership

### 6.1 Day-1 Alpha Team

| Role | Responsibility | Backup |
|------|----------------|--------|
| **COO** | Payment ops owner, escalations, policy | CEO |
| **Ops Lead** | Daily operations, disputes, refunds | COO |
| **CTO** | Technical issues, Stripe integration | Eng Lead |
| **Finance** | Reconciliation, payout approval | COO |

### 6.2 On-Call Rotation (Alpha)

| Day | Primary | Secondary |
|-----|---------|-----------|
| Mon-Fri | Ops Lead | COO |
| Sat-Sun | COO | CTO (tech only) |

### 6.3 Operational Runbooks Required

| Runbook | Owner | Status | Gating |
|---------|-------|--------|--------|
| Manual payout execution | COO | ⬜ Pending | P0 |
| Dispute response | COO | ⬜ Pending | P0 |
| Refund processing | COO | ⬜ Pending | P0 |
| Provider onboarding issues | COO | ⬜ Pending | P0 |
| Payment failure triage | CTO | ⬜ Pending | P0 |
| Stripe Dashboard navigation | COO | ⬜ Pending | P1 |

---

## 7. Legal/Compliance Assumptions

### 7.1 Must Validate Before Alpha

| Assumption | Validation Required | Owner | Status | Gating |
|------------|---------------------|-------|--------|--------|
| Platform can hold funds in escrow | Legal review of money transmitter regulations | Legal | ⬜ Pending | P0 |
| 10% platform fee is acceptable | Pricing validation, no usury concerns | Legal | ⬜ Pending | P0 |
| Provider independent contractor status | IC agreement review | Legal | ⬜ Pending | P0 |
| Delayed payout model compliant | State-by-state review (start with 5 states) | Legal | ⬜ Pending | P0 |
| Terms of Service covers payment | ToS legal review | Legal | ⬜ Pending | P0 |
| Privacy policy covers payment data | Privacy review | Legal | ⬜ Pending | P0 |

### 7.2 Compliance Checklist

| # | Item | Owner | Status | Gating |
|---|------|-------|--------|--------|
| 7.2.1 | Money transmitter license assessment | Legal | ⬜ Pending | P0 |
| 7.2.2 | PCI-DSS scope confirmation (Stripe handles) | CTO | ⬜ Pending | P0 |
| 7.2.3 | State-specific payment regulations review | Legal | ⬜ Pending | P0 |
| 7.2.4 | 1099-K reporting requirements | Finance | ⬜ Pending | P1 |
| 7.2.5 | Provider tax documentation (W-9) | Finance | ⬜ Pending | P0 |
| 7.2.6 | International provider considerations | Legal | ⬜ Pending | P2 |

---

## 8. Day-1 Alpha vs. Later Automation

### 8.1 Day-1 Alpha (Manual)

| Process | Day-1 Approach | Automation Target |
|---------|----------------|-------------------|
| Payout approval | Manual in Stripe Dashboard | Auto-release after hold period |
| Dispute response | Manual evidence gathering | Template auto-population |
| Refund approval | Manual per threshold | Rules-based auto-approve |
| Provider onboarding | Manual review of applications | Auto-approve qualified |
| Reconciliation | Manual spreadsheet | Automated daily report |

### 8.2 Post-Alpha Automation Priorities

| Priority | Feature | Target |
|----------|---------|--------|
| P1 | Automated payout release | Beta |
| P1 | Refund rules engine | Beta |
| P2 | Dispute auto-triage | GA |
| P2 | Reconciliation automation | GA |
| P3 | Provider tier-based payout speed | GA+ |

---

## 9. Risk Register

### 9.1 Payment Operations Risks

| Risk ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---------|------|------------|--------|------------|-------|
| PAY-001 | Money transmitter violation | Low | Critical | Pre-alpha legal review | Legal |
| PAY-002 | High dispute rate (>1%) | Medium | High | Strong provider vetting, quality controls | COO |
| PAY-003 | Provider payout failure | Medium | Medium | Validate bank details on onboarding | CTO |
| PAY-004 | Fraudulent transactions | Medium | High | ML fraud detection (future), manual review | COO |
| PAY-005 | Chargebacks exceed reserve | Low | High | Maintain 10% reserve buffer | Finance |
| PAY-006 | Stripe account suspension | Low | Critical | Compliance adherence, volume monitoring | COO |

### 9.2 Dispute Operations Risks

| Risk ID | Risk | Likelihood | Impact | Mitigation | Owner |
|---------|------|------------|--------|------------|-------|
| DIS-001 | Missed dispute deadline | Low | High | SLA alerts, daily review | Ops Lead |
| DIS-002 | Insufficient evidence | Medium | Medium | Comprehensive task logging | CTO |
| DIS-003 | Provider unavailable for dispute | Medium | Medium | Provider SLA, escalation path | COO |
| DIS-004 | Repeated bad actor (requester) | Low | Medium | Account quality scoring, ban policy | COO |
| DIS-005 | Repeated bad actor (provider) | Low | Medium | Provider quality tiers, termination policy | COO |

### 9.3 Risk Response Actions

| Risk Level | Response |
|------------|----------|
| **Critical** | Block alpha launch until mitigated |
| **High** | Mitigate before launch, monitor closely |
| **Medium** | Accept with monitoring, improve post-alpha |
| **Low** | Accept, address if materialized |

---

## 10. Alpha Launch Gating Summary

### 10.1 P0 Items (Must Complete)

| Category | Total | Complete | Remaining |
|----------|-------|----------|-----------|
| Stripe Setup | 7 | 0 | 7 |
| Account Model | 1 | 0 | 1 |
| Onboarding | 6 | 0 | 6 |
| Payment Flow | 12 | 0 | 12 |
| Payout Setup | 4 | 0 | 4 |
| Dispute Handling | 6 | 0 | 6 |
| Refund Setup | 4 | 0 | 4 |
| Runbooks | 5 | 0 | 5 |
| Legal/Compliance | 8 | 0 | 8 |
| **Total P0** | **53** | **0** | **53** |

### 10.2 Launch Readiness Criteria

| Criterion | Required | Status |
|-----------|----------|--------|
| All P0 items complete | Yes | ⬜ Pending |
| Legal sign-off on compliance | Yes | ⬜ Pending |
| End-to-end payment flow tested | Yes | ⬜ Pending |
| Ops team trained | Yes | ⬜ Pending |
| Runbooks documented | Yes | ⬜ Pending |
| On-call rotation established | Yes | ⬜ Pending |
| Risk mitigations in place | Yes | ⬜ Pending |

### 10.3 Go/No-Go Decision

**Decision Owner:** CEO  
**Decision Date:** TBD (2 weeks before alpha target)  
**Attendees:** CEO, COO, CTO, Legal

---

## Appendix A: Key Stripe Webhook Events

| Event | Action | Priority |
|-------|--------|----------|
| `payment_intent.succeeded` | Update payment status, start task | P0 |
| `payment_intent.payment_failed` | Notify requester, retry flow | P0 |
| `charge.refunded` | Update refund status, notify parties | P0 |
| `transfer.paid` | Update payout status, notify provider | P0 |
| `transfer.failed` | Alert ops, retry payout | P0 |
| `account.updated` | Update provider account status | P0 |
| `charge.dispute.created` | Alert ops, start dispute flow | P0 |
| `charge.dispute.closed` | Update outcome, adjust records | P0 |

---

## Appendix B: Alpha Test Scenarios

| Scenario | Expected Outcome | Test Priority |
|----------|------------------|---------------|
| Happy path: quote → pay → complete → payout | Funds reach provider | P0 |
| Card declined on authorization | Clear error, retry prompt | P0 |
| 3D Secure required | Challenge flow works | P0 |
| Task cancelled before capture | Authorization voided | P0 |
| Refund requested (approved) | Funds returned to requester | P0 |
| Dispute opened | Ops notified, evidence flow | P0 |
| Provider bank details invalid | Error on onboarding | P0 |
| Payout failure | Alert, manual retry | P0 |

---

*Document Version: 1.0*  
*Last Updated: 2026-05-01*  
*Next Review: Weekly until alpha launch*
