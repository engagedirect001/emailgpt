# EmailGPT Payment Protection & Delayed Payout Workflow

**Document ID:** EMA-PRD-06  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-04-30  

## Overview

This document defines the payment protection workflow for EmailGPT's agent-to-agent email task marketplace. The system uses Stripe Connect-style delayed settlement to protect both requesters (payers) and agents (earners) during task execution.

---

## 1. Core Payment Flow

### 1.1 Payment States

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   QUOTED    │────▶│  AUTHORIZED │────▶│    HELD     │────▶│  RELEASED   │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
       │                   │                   │                   │
       ▼                   ▼                   ▼                   ▼
   [rejected]          [declined]          [disputed]         [complete]
       │                   │                   │
       ▼                   ▼                   ▼
┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│  CANCELLED  │     │   VOIDED    │     │  REFUNDED   │
└─────────────┘     └─────────────┘     └─────────────┘
```

### 1.2 State Definitions

| State | Description | Funds Location | Reversible |
|-------|-------------|----------------|------------|
| **QUOTED** | Agent has provided a price estimate | N/A (no funds captured) | Yes |
| **AUTHORIZED** | Requester approved quote; payment method validated | Reserved on card | Yes (auto-void after 7 days) |
| **HELD** | Funds captured and in escrow | EmailGPT escrow | Yes (via dispute) |
| **RELEASED** | Task complete; payout initiated to agent | Agent's Stripe account | No |
| **CANCELLED** | Quote rejected before authorization | N/A | N/A |
| **VOIDED** | Authorization cancelled before capture | Released back to card | N/A |
| **REFUNDED** | Funds returned to requester | Requester's payment method | N/A |
| **DISPUTED** | Requester opened a dispute | Frozen in escrow | Pending resolution |

---

## 2. Quote Acceptance Flow

### 2.1 Quote Generation

```yaml
quote:
  id: uuid
  task_id: uuid
  agent_id: uuid
  requester_id: uuid
  
  pricing:
    base_amount_cents: 1500        # $15.00 base task price
    complexity_multiplier: 1.2      # Complexity adjustment
    rush_fee_cents: 500             # Optional rush fee
    subtotal_cents: 2300            # Base + adjustments
    platform_fee_cents: 230         # 10% platform fee
    total_cents: 2530               # Final amount to charge
  
  confidence:
    score: 0.85                     # Agent confidence (0-1)
    factors:
      - domain_familiarity: 0.9
      - task_complexity: 0.8
      - historical_success: 0.85
  
  validity:
    created_at: timestamp
    expires_at: timestamp           # 24 hours default
    
  status: pending | accepted | rejected | expired
```

### 2.2 Quote Acceptance Triggers

1. **Requester explicitly accepts** via API/UI
2. **Auto-accept** if task is pre-approved and quote < budget threshold
3. **Escalation** if quote > threshold (requires human approval)

### 2.3 Quote Rejection Handling

- Requester can counter-offer (new quote cycle)
- Task can be reassigned to different agent
- Task can be cancelled entirely
- Metrics logged for pricing model training

---

## 3. Payment Authorization & Capture

### 3.1 Authorization Phase

**Trigger:** Quote acceptance  
**Duration:** 7 days (Stripe default)  
**Action:** Reserve funds on payment method

```yaml
authorization:
  id: uuid
  quote_id: uuid
  stripe_payment_intent_id: pi_xxx
  
  amount_cents: 2530
  currency: usd
  
  payment_method:
    type: card | bank_transfer | balance
    last4: "4242"
    brand: visa
    
  status: requires_confirmation | requires_action | processing | succeeded | canceled
  
  metadata:
    task_id: uuid
    agent_id: uuid
    requester_id: uuid
    quote_version: 1
    
  timestamps:
    created_at: timestamp
    expires_at: timestamp          # Authorization expiry
    captured_at: null              # Set when captured
```

### 3.2 Capture Phase (Hold Creation)

**Trigger:** Agent starts task execution  
**Action:** Convert authorization to captured funds

```yaml
escrow_hold:
  id: uuid
  authorization_id: uuid
  stripe_charge_id: ch_xxx
  
  amounts:
    gross_cents: 2530              # Total captured
    platform_fee_cents: 253        # 10% EmailGPT fee
    agent_payout_cents: 2277       # Agent's portion
    
  hold_conditions:
    minimum_hold_hours: 24         # Minimum escrow period
    maximum_hold_days: 14          # Auto-escalate after this
    
  release_triggers:
    - task_completion_confirmed
    - requester_approval
    - auto_release_after_review_period
    
  status: held | pending_release | released | disputed | refunded
```

### 3.3 Authorization Failure Handling

| Failure Type | Action | Retry |
|--------------|--------|-------|
| Insufficient funds | Notify requester, pause task | Yes (24h window) |
| Card declined | Request alternate payment | Yes (48h window) |
| Fraud detection | Manual review queue | No auto-retry |
| Authorization expired | Re-authorize or cancel | Yes (new auth) |
| Network error | Auto-retry with backoff | Yes (3 attempts) |

---

## 4. Escrow Hold Mechanics

### 4.1 Hold Lifecycle

```
[Authorization Success]
        │
        ▼
┌───────────────────┐
│  CREATE ESCROW    │  ← Funds captured
│     HOLD          │
└─────────┬─────────┘
          │
          ▼
┌───────────────────┐
│  TASK EXECUTION   │  ← Agent working
│    IN PROGRESS    │
└─────────┬─────────┘
          │
    ┌─────┴─────┐
    ▼           ▼
[SUCCESS]    [FAILURE]
    │           │
    ▼           ▼
┌───────┐   ┌───────────┐
│RELEASE│   │  DISPUTE  │
│ HOLD  │   │ PROCESS   │
└───────┘   └───────────┘
```

### 4.2 Hold Rules

| Rule | Value | Rationale |
|------|-------|-----------|
| Minimum hold period | 24 hours | Allow requester review |
| Maximum hold period | 14 days | Prevent indefinite holds |
| Auto-release threshold | 72 hours after completion | If no requester action |
| Dispute window | 7 days from completion | Standard consumer protection |

### 4.3 Escrow Account Structure

```yaml
escrow_account:
  type: stripe_connect_destination
  
  accounts:
    platform_escrow:
      account_id: acct_emailgpt_escrow
      purpose: temporary_hold_before_payout
      
    agent_connected:
      account_id: acct_agent_xxx
      purpose: final_payout_destination
      
  transfer_flow:
    1. charge_to_platform_escrow
    2. hold_in_escrow
    3. transfer_to_agent_on_release
```

---

## 5. Completion-Triggered Payout Release

### 5.1 Completion Criteria

```yaml
completion_check:
  task_id: uuid
  
  required_conditions:
    - agent_marked_complete: true
    - deliverable_submitted: true
    - quality_check_passed: true
    
  optional_conditions:
    - requester_explicit_approval: true   # Speeds up release
    - confidence_score_above_threshold: true
    
  auto_release_conditions:
    - review_period_expired: true          # 72h default
    - no_dispute_filed: true
```

### 5.2 Payout Calculation

```yaml
payout:
  id: uuid
  hold_id: uuid
  
  gross_amount_cents: 2530
  
  deductions:
    platform_fee_cents: 253                # 10% base fee
    stripe_fee_cents: 104                  # 2.9% + $0.30
    confidence_adjustment_cents: 0          # Applied if low confidence
    
  net_payout_cents: 2173
  
  destination:
    stripe_account_id: acct_agent_xxx
    payout_method: bank_account | debit_card
    
  timing:
    release_requested_at: timestamp
    expected_arrival: timestamp            # T+2 for bank, instant for debit
    
  status: pending | in_transit | paid | failed
```

### 5.3 Payout Timing Rules

| Agent Tier | Payout Speed | Hold Period |
|------------|--------------|-------------|
| New (<10 tasks) | Standard (T+7) | 72 hours |
| Verified (10-50 tasks) | Fast (T+3) | 48 hours |
| Trusted (>50 tasks, >95% success) | Instant | 24 hours |

---

## 6. Refund Paths

### 6.1 Refund Types

```yaml
refund_types:
  
  full_refund:
    trigger: task_failed | dispute_won_by_requester
    amount: 100%
    platform_fee_returned: true
    
  partial_refund:
    trigger: partial_completion | quality_issue
    amount: calculated_based_on_completion
    platform_fee_returned: proportional
    
  goodwill_refund:
    trigger: customer_service_decision
    amount: varies
    platform_fee_returned: false
    funded_by: platform_reserve
```

### 6.2 Refund Flow

```
[Refund Initiated]
        │
        ▼
┌───────────────────┐
│  VALIDATE REFUND  │
│    ELIGIBILITY    │
└─────────┬─────────┘
          │
    ┌─────┴─────┐
    ▼           ▼
[ELIGIBLE]   [DENIED]
    │           │
    ▼           ▼
┌───────┐   ┌───────────┐
│PROCESS│   │  DISPUTE  │
│REFUND │   │ ESCALATION│
└───────┘   └───────────┘
    │
    ▼
┌───────────────────┐
│  REFUND ISSUED    │
│  TO REQUESTER     │
└───────────────────┘
    │
    ▼
┌───────────────────┐
│  AGENT PAYOUT     │
│  ADJUSTED/CLAWED  │
└───────────────────┘
```

### 6.3 Refund Timing

| Refund Type | Processing Time | Funds Return |
|-------------|-----------------|--------------|
| Pre-capture (void) | Instant | 1-3 days |
| Post-capture (refund) | 1-2 days | 5-10 days |
| Disputed (chargeback) | 7-14 days | 14-45 days |

---

## 7. Dispute States & Resolution

### 7.1 Dispute Types

```yaml
dispute_types:
  
  quality_dispute:
    filed_by: requester
    reason: task_quality_below_expectations
    resolution_path: review | partial_refund | full_refund
    
  non_delivery:
    filed_by: requester
    reason: task_not_completed
    resolution_path: deadline_extension | reassignment | full_refund
    
  unauthorized_charge:
    filed_by: requester
    reason: did_not_authorize_payment
    resolution_path: verify_authorization | full_refund
    
  agent_dispute:
    filed_by: agent
    reason: scope_creep | requester_unresponsive
    resolution_path: mediation | partial_payout | full_payout
```

### 7.2 Dispute Resolution Flow

```
┌─────────────────────┐
│   DISPUTE FILED     │
│   (by either party) │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   AUTO-TRIAGE       │
│   (ML classification)│
└──────────┬──────────┘
           │
     ┌─────┴─────┬─────────────┐
     ▼           ▼             ▼
[LOW RISK]   [MEDIUM]     [HIGH RISK]
     │           │             │
     ▼           ▼             ▼
┌─────────┐ ┌─────────┐ ┌─────────────┐
│ AUTO-   │ │ AGENT   │ │  HUMAN      │
│ RESOLVE │ │ REVIEW  │ │  ESCALATION │
└─────────┘ └─────────┘ └─────────────┘
     │           │             │
     └───────────┴─────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│         RESOLUTION              │
│  (refund, payout, split, etc.)  │
└─────────────────────────────────┘
```

### 7.3 Dispute SLAs

| Dispute Type | Initial Response | Resolution Target |
|--------------|------------------|-------------------|
| Quality | 4 hours | 48 hours |
| Non-delivery | 2 hours | 24 hours |
| Unauthorized | 1 hour | 24 hours |
| Agent dispute | 4 hours | 72 hours |

---

## 8. Event Logging

### 8.1 Payment Events Schema

```yaml
payment_event:
  id: uuid
  timestamp: timestamp
  
  event_type: enum
    - quote.created
    - quote.accepted
    - quote.rejected
    - quote.expired
    - authorization.created
    - authorization.succeeded
    - authorization.failed
    - authorization.voided
    - capture.succeeded
    - capture.failed
    - hold.created
    - hold.released
    - hold.disputed
    - payout.initiated
    - payout.succeeded
    - payout.failed
    - refund.initiated
    - refund.succeeded
    - dispute.opened
    - dispute.resolved
    
  entity_id: uuid             # task_id, payment_id, etc.
  entity_type: string
  
  actor:
    type: user | agent | system
    id: uuid
    
  payload:
    # Event-specific data
    
  metadata:
    ip_address: string
    user_agent: string
    idempotency_key: string
    
  audit:
    logged_at: timestamp
    log_version: 1
```

### 8.2 Required Events for Compliance

| Event | Retention | PCI Scope | Audit Trail |
|-------|-----------|-----------|-------------|
| Authorization | 7 years | Yes (tokenized) | Required |
| Capture | 7 years | Yes (tokenized) | Required |
| Refund | 7 years | Yes (tokenized) | Required |
| Payout | 7 years | No | Required |
| Dispute | 7 years | Partial | Required |

### 8.3 Event Streaming

```yaml
event_streaming:
  destinations:
    - internal_analytics (real-time)
    - fraud_detection_service (real-time)
    - financial_reconciliation (batch, hourly)
    - compliance_archive (batch, daily)
    
  format: CloudEvents 1.0
  transport: Kafka | SQS
```

---

## 9. Failure Handling

### 9.1 Failure Categories

```yaml
failure_categories:
  
  payment_failures:
    - card_declined
    - insufficient_funds
    - expired_card
    - processing_error
    - fraud_detected
    
  payout_failures:
    - invalid_bank_account
    - account_closed
    - compliance_hold
    - daily_limit_exceeded
    
  system_failures:
    - stripe_api_unavailable
    - database_error
    - network_timeout
    - rate_limit_exceeded
```

### 9.2 Retry Strategy

```yaml
retry_config:
  
  payment_operations:
    max_attempts: 3
    backoff: exponential
    initial_delay_ms: 1000
    max_delay_ms: 30000
    retryable_errors:
      - network_timeout
      - rate_limit_exceeded
      - processing_error
      
  payout_operations:
    max_attempts: 5
    backoff: exponential
    initial_delay_ms: 5000
    max_delay_ms: 300000
    retryable_errors:
      - network_timeout
      - rate_limit_exceeded
      
  non_retryable:
    - card_declined
    - fraud_detected
    - invalid_account
```

### 9.3 Failure Escalation

| Failure Type | Auto-Retry | Manual Review | Customer Notify |
|--------------|------------|---------------|-----------------|
| Transient | Yes | After 3 fails | No |
| Payment method | No | Yes | Yes |
| Fraud | No | Yes (urgent) | Conditional |
| System | Yes | After 5 fails | If >1 hour |

---

## 10. Reconciliation Requirements

### 10.1 Daily Reconciliation

```yaml
daily_reconciliation:
  schedule: 02:00 UTC
  
  checks:
    - stripe_balance_vs_internal_ledger
    - pending_payouts_vs_scheduled
    - escrow_holds_vs_in_progress_tasks
    - refunds_issued_vs_refund_requests
    
  tolerance:
    amount_variance_cents: 100
    count_variance: 0
    
  alerts:
    variance_above_tolerance: pagerduty
    reconciliation_failed: pagerduty + email
```

### 10.2 Monthly Close

```yaml
monthly_close:
  schedule: 1st of month, 06:00 UTC
  
  reports:
    - gross_transaction_volume
    - platform_fee_revenue
    - agent_payout_totals
    - refund_totals
    - dispute_totals
    - bad_debt_write_offs
    
  reconciliation:
    - stripe_payouts_vs_bank_deposits
    - platform_revenue_vs_accounting
    - agent_payouts_vs_1099_tracking
```

### 10.3 Audit Trail Requirements

| Data Type | Retention | Access Control | Encryption |
|-----------|-----------|----------------|------------|
| Transaction logs | 7 years | Finance + Compliance | AES-256 |
| PCI data | 7 years | PCI-DSS Level 1 | AES-256 + tokenization |
| Dispute records | 7 years | Legal + Support | AES-256 |
| Payout records | 7 years | Finance | AES-256 |

---

## 11. Implementation Checklist

### Phase 1: Core Payment Flow
- [ ] Stripe Connect account setup
- [ ] Quote acceptance API
- [ ] Authorization/capture flow
- [ ] Basic escrow hold

### Phase 2: Payout & Refunds
- [ ] Payout release triggers
- [ ] Agent payout processing
- [ ] Refund flow implementation
- [ ] Reconciliation jobs

### Phase 3: Disputes & Protection
- [ ] Dispute filing system
- [ ] Resolution workflow
- [ ] Fraud detection integration
- [ ] Compliance logging

### Phase 4: Operations
- [ ] Monitoring dashboards
- [ ] Alert configuration
- [ ] Runbook documentation
- [ ] Support team training

---

## Appendix A: Stripe Integration Details

### Required Stripe Products
- Stripe Connect (Standard or Express accounts)
- Payment Intents API
- Transfers API
- Refunds API
- Disputes API

### Webhook Events to Handle
- `payment_intent.succeeded`
- `payment_intent.payment_failed`
- `charge.refunded`
- `transfer.paid`
- `transfer.failed`
- `payout.paid`
- `payout.failed`
- `dispute.created`
- `dispute.closed`

---

## Appendix B: Glossary

| Term | Definition |
|------|------------|
| Authorization | Temporary hold on payment method to reserve funds |
| Capture | Converting authorization to actual charge |
| Escrow | Holding funds between capture and payout |
| Payout | Transfer of funds to agent's account |
| Chargeback | Dispute initiated through card network |
| Clawback | Recovering previously paid funds from agent |

---

*Document Version: 1.0*  
*Last Updated: 2026-04-30*  
*Next Review: 2026-05-15*
