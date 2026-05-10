# First-Customer Daily Ops Runbook for Manual Alpha Mode

**Document ID:** EMA-108  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Give the founding team a concrete daily operating rhythm for first paid alpha customers before full automation is live

---

## 1. Purpose

This runbook converts the manual inbound fallback SOP and first-week scoreboard into a day-by-day operating loop.

Use it when:
- inbound automation is not fully live,
- customer volume is low,
- the team is operating manually,
- the first paid customers need reliable daily handling.

Primary goal: no customer request, task, or exception should drift silently between days.

---

## 2. Core Operating Rules

1. Every active customer has one named internal owner.
2. Every customer request gets logged the same day.
3. Every day ends with a clear next step for each live customer.
4. Every exception is visible in the scoreboard or exception log.
5. Silence is treated as risk, not as neutral status.

---

## 3. Daily Operating Rhythm

### 3.1 Morning Review, Start of Day

**Owner:** COO  
**Support:** CRO

Run this first:

- [ ] Review shared inbox and manual intake log
- [ ] Review active rows in customer ops scoreboard
- [ ] Review all open exceptions
- [ ] Check overdue milestones or customer updates
- [ ] Check payment anomalies, held payouts, or missing assets
- [ ] Confirm today’s owners and priorities

**Outputs:**
- updated priority list,
- red/yellow risk accounts identified,
- customers needing proactive update identified.

### 3.2 Midday Execution Check

**Owner:** COO

By mid-day:

- [ ] confirm each live customer has movement
- [ ] confirm any promised follow-ups were sent
- [ ] confirm active tasks are actually progressing
- [ ] escalate blocked items the same day
- [ ] update scoreboard states if facts changed

### 3.3 End-of-Day Closeout

**Owner:** COO  
**Support:** CRO

Before finishing the day:

- [ ] every active account has a next milestone
- [ ] every open exception has an owner
- [ ] every customer awaiting an update has received one
- [ ] every delayed or blocked item is logged
- [ ] tomorrow’s follow-ups are explicit

---

## 4. Live Customer Workflow Loop

```text
INBOUND / ACTIVE CUSTOMER WORK
  ↓
1. Capture or review latest signal
  ↓
2. Confirm owner and current state
  ↓
3. Take next operational action
  ↓
4. Update customer if needed
  ↓
5. Update scoreboard / exception log
  ↓
6. Set next milestone and due time
```

This loop should run every day for every active paid alpha customer.

---

## 5. Daily Work Buckets

### 5.1 Intake Review

Use the manual inbound SOP.

For every new inbound item:
- [ ] capture it in the intake log
- [ ] acknowledge within SLA
- [ ] classify request type
- [ ] assign one owner
- [ ] create or update scoreboard row

### 5.2 Customer Acknowledgement

SLA targets:
- urgent / trust-sensitive: **1 hour**
- normal paid alpha inbound: **4 hours**

If no full answer exists yet, send a holding update with next response time.

### 5.3 Execution Tracking

For each live customer:
- [ ] confirm activation state
- [ ] confirm delivery/task state
- [ ] confirm payment/payout state if relevant
- [ ] confirm next milestone due
- [ ] identify anything that could slip by tomorrow

### 5.4 Escalation Handling

Escalate the same day if:
- customer trust is at risk,
- task is blocked without clear owner,
- payment or payout mismatch appears,
- promised milestone will be missed,
- the customer had to ask twice for the same thing.

### 5.5 Closeout

A customer row can be quiet overnight only if:
- no update is owed,
- no milestone is overdue,
- no exception is open,
- tomorrow’s next action is clear.

---

## 6. Timing Targets

| Activity | Target |
|---------|--------|
| Morning inbox + scoreboard review | within first hour of day |
| Customer acknowledgement | 1h urgent, 4h standard |
| Midday active-customer check | by mid-day |
| Escalation on blocked item | same business day |
| End-of-day scoreboard cleanup | before signoff |

---

## 7. Handoff Rules

### 7.1 Owner Model

| Situation | Primary Owner |
|----------|---------------|
| Customer communication / reassurance | CRO |
| Activation / execution / payout / ops flow | COO |
| Product/routing/workflow bug | CPO |
| Strategic customer / reputational risk | Founder + COO |

### 7.2 Valid Handoff Requirements

A handoff is only real when:
- [ ] receiving owner is named,
- [ ] context is written,
- [ ] next action is clear,
- [ ] due time is clear,
- [ ] customer-facing owner stays clear.

If these are not true, the handoff is incomplete.

---

## 8. Exception Management

Open or update an exception row when:
- acknowledgement SLA missed,
- customer update missed,
- task blocked,
- payment anomaly appears,
- launch slips,
- quality concern appears,
- customer complains or escalates.

### 8.1 Exception Priority Rules

| Severity | Response |
|----------|----------|
| Low | log and monitor same day |
| Medium | assign owner and resolve within 1 business day |
| High | escalate same day |
| Critical | immediate COO/founder attention |

---

## 9. Manual Alpha Day Template

### Start of Day
- Inbox review
- Scoreboard review
- Exception review
- Prioritize live accounts

### During Day
- Acknowledge inbound
- Move live tasks forward
- Send updates promised today
- Escalate blockers immediately

### End of Day
- Update scoreboard
- Update exception log
- Confirm tomorrow’s next milestones
- Make sure no customer is waiting silently

---

## 10. References

Execute this runbook with:
- `docs/operations/MANUAL_INBOUND_FALLBACK_SOP.md`
- `docs/operations/FIRST_WEEK_CUSTOMER_OPS_SCOREBOARD.md`
- `docs/operations/first_week_customer_ops_scoreboard.csv`
- `docs/operations/first_week_exception_log.csv`
- `docs/operations/CUSTOMER_ACTIVATION_CHECKLIST.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
