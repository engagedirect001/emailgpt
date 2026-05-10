# First-Week Customer Operations Scoreboard & Exception Log

**Document ID:** EMA-94  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Give ops a simple live operating view of paid alpha customers, delivery progress, payout status, and exceptions

---

## 1. Overview

This scoreboard is the minimum control view for the first paid alpha week.

It should answer four questions quickly:
1. Which customers are active?
2. Where is each customer in activation and delivery?
3. Is money settled, held, or at risk?
4. Which exceptions need action now?

The goal is to eliminate ad hoc status tracking.

---

## 2. Customer Operations Scoreboard

Use one row per customer account.

### 2.1 Required Scoreboard Fields

| Column | Description |
|--------|-------------|
| Account ID | Internal customer/account ID |
| Customer Name | Customer or company |
| Owner | CRO or account owner |
| Activation State | Not started / payment confirmed / onboarding / kickoff confirmed / first task live |
| First Task ID | Current primary task reference |
| Delivery State | Not started / queued / in progress / delivered / blocked |
| Payment State | Pending / authorized / captured / anomaly / refunded |
| Payout State | Not due / pending hold / ready for review / approved / paid / held |
| Exception State | None / watch / active / escalated |
| Current Risk Level | Green / yellow / red |
| Last Customer Update | Timestamp/date of latest outbound customer update |
| Next Milestone | Next promised step |
| Next Milestone Due | Due date/time |
| Internal Owner | Person/role currently driving next action |
| Notes | Freeform notes |

### 2.2 Suggested State Definitions

#### Activation State
- **Not started**: customer paid intent exists but no activation work started
- **Payment confirmed**: funds verified and cleared to proceed
- **Onboarding**: activation packet or inputs still in progress
- **Kickoff confirmed**: launch timing communicated to customer
- **First task live**: account fully active in execution

#### Delivery State
- **Not started**: no task prepared
- **Queued**: task ready, waiting to launch
- **In progress**: task actively executing
- **Delivered**: first task delivered
- **Blocked**: task cannot proceed without intervention

#### Payment State
- **Pending**: invoice/auth not yet final
- **Authorized**: payment hold placed
- **Captured**: funds collected successfully
- **Anomaly**: mismatch or failure detected
- **Refunded**: full or partial refund already issued

#### Payout State
- **Not due**: no provider settlement yet
- **Pending hold**: inside standard or special hold window
- **Ready for review**: evidence complete, awaiting payout review
- **Approved**: ready for batch release
- **Paid**: payout sent
- **Held**: payout blocked by dispute/quality/fraud/risk

#### Exception State
- **None**: no action required
- **Watch**: minor issue, monitor only
- **Active**: issue requires owner action
- **Escalated**: issue moved to COO/founder/CPO/CRO escalation path

---

## 3. CSV Scoreboard Template

```csv
Account ID,Customer Name,Owner,Activation State,First Task ID,Delivery State,Payment State,Payout State,Exception State,Current Risk Level,Last Customer Update,Next Milestone,Next Milestone Due,Internal Owner,Notes
ACC-001,,,,,Not started,Pending,Not due,None,Green,,,,,
```

---

## 4. Exception Log

Use one row per material issue or exception event.

### 4.1 Required Exception Fields

| Column | Description |
|--------|-------------|
| Exception ID | EXC-YYYYMMDD-001 |
| Account ID | Linked customer/account |
| Customer Name | Customer or company |
| Task ID | Related task |
| Category | See categories below |
| Severity | Low / medium / high / critical |
| Opened At | When issue started |
| Owner | Who owns resolution now |
| Customer Impact | None / low / medium / high |
| Financial Impact | $ amount or none |
| Status | Open / monitoring / resolved / escalated |
| Root Cause Area | Customer / ops / provider / product / payment |
| Next Action | Immediate next step |
| Next Action Due | Due date/time |
| Resolution Summary | Final outcome |
| Notes | Freeform notes |

### 4.2 Exception Categories for Paid Alpha

Use these categories:
- Payment anomaly
- Missing activation assets
- Delayed kickoff
- Delivery miss
- Quality issue
- Refund request
- Payout hold
- Customer silence / no response
- Product/routing failure
- Communication miss
- Strategic escalation

### 4.3 Severity Guide

| Severity | Definition |
|----------|------------|
| Low | Minor issue, no immediate customer trust risk |
| Medium | Customer or delivery friction, contained |
| High | Real risk to delivery, money, or customer satisfaction |
| Critical | Immediate reputational, financial, or strategic risk |

---

## 5. Daily Operating Use

### 5.1 Morning Review

Every day, ops should review:
- all accounts with `Current Risk Level = red`
- all accounts with `Exception State = active` or `escalated`
- all rows with `Next Milestone Due` today
- all accounts with no customer update in >1 business day
- all payment anomalies or held payouts

### 5.2 End-of-Day Check

Before end of day:
- [ ] every active account has a clear next milestone
- [ ] every exception has an owner
- [ ] every overdue customer update has been sent
- [ ] payment/payout anomalies are logged
- [ ] escalations are explicit, not implied

---

## 6. Simple Status Logic

### 6.1 Risk Rules

Set **Green** when:
- no active exception,
- next milestone is on track,
- customer updated recently,
- payment state normal.

Set **Yellow** when:
- asset gap exists,
- kickoff or delivery timing may slip,
- minor payment or support issue exists.

Set **Red** when:
- payment anomaly exists,
- launch or delivery blocked,
- customer trust is at risk,
- refund/dispute/escalation is active.

### 6.2 Escalation Rules

Escalate exception rows when:
- high-value customer is affected
- payment mismatch is unresolved
- first task is blocked >1 business day
- customer threatens churn, chargeback, or public complaint
- payout release cannot be justified with evidence

---

## 7. Recommended Minimal Workflow

1. Add customer to scoreboard once payment is confirmed.
2. Update scoreboard row at every meaningful handoff.
3. Open exception row immediately when an issue becomes material.
4. Keep only one current internal owner per next action.
5. Resolve or escalate before issue ages silently.

---

## 8. Related Documents

Use alongside:
- `docs/operations/CUSTOMER_ACTIVATION_CHECKLIST.md`
- `docs/operations/FIRST_CUSTOMER_ONBOARDING_CHECKLIST.md`
- `docs/operations/MANUAL_PAYOUT_LEDGER.md`
- `docs/operations/PAID_ALPHA_SUPPORT_ESCALATION_RUNBOOK.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
