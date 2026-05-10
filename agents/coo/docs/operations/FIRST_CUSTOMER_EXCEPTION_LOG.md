# First-Customer Exception Log Template with Escalation Triggers

**Document ID:** EMA-114  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Give the team one compact shared structure for live customer exceptions during manual alpha mode

---

## 1. Purpose

This template is for active customer exceptions, not general notes.

Use it when anything materially deviates from the happy path, including:
- customer delays or confusion,
- blocked tasks,
- missed milestones,
- payment anomalies,
- quality issues,
- escalation-worthy support events.

Goal: make exceptions visible, owned, and time-bound.

---

## 2. One-Row Exception Template

Use one row per exception event.

### 2.1 Required Fields

| Field | Description |
|------|-------------|
| Exception ID | EXC-YYYYMMDD-001 |
| Opened At | Timestamp issue was recognized |
| Account ID | Linked customer/account |
| Customer Name | Customer or company |
| Task ID | Linked task if applicable |
| Category | Type of exception |
| Severity | Low / medium / high / critical |
| Current Owner | Who owns resolution now |
| Customer Impact | None / low / medium / high |
| Financial Impact | None / amount at risk |
| Milestone at Risk | What promise, task, or payout is threatened |
| Next Action | Immediate next action |
| Next Action Due | Deadline for next action |
| Status | Open / monitoring / escalated / resolved |
| Escalation Rule | Trigger for next escalation |
| Escalate To | CRO / COO / CPO / Founder |
| Resolution Summary | Final outcome once closed |
| Notes | Any critical context |

---

## 3. CSV Template

```csv
Exception ID,Opened At,Account ID,Customer Name,Task ID,Category,Severity,Current Owner,Customer Impact,Financial Impact,Milestone at Risk,Next Action,Next Action Due,Status,Escalation Rule,Escalate To,Resolution Summary,Notes
EXC-YYYYMMDD-001,,,,,Missing asset,Low,,Low,None,,Clarify missing input,,Open,If no response by due time escalate,CRO,,
```

---

## 4. Exception Categories

Use these standard categories:
- Missing asset
- Delayed kickoff
- Task blocked
- Delivery miss
- Payment anomaly
- Refund request
- Payout hold
- Customer complaint
- Product/routing failure
- Communication miss
- Policy exception
- Strategic escalation

These should match daily ops and inbound fallback handling.

---

## 5. Severity Guide

| Severity | Use When |
|----------|----------|
| **Low** | contained issue, low trust risk, no near-term milestone damage |
| **Medium** | customer friction or internal blocker that can affect timing |
| **High** | live risk to delivery, trust, money, or launch timing |
| **Critical** | immediate reputational, financial, or strategic risk |

---

## 6. Escalation Triggers

### 6.1 Escalate to CRO When
- customer needs reassurance or expectation reset
- customer communication is delayed or unclear
- customer signals confusion or dissatisfaction

### 6.2 Escalate to COO When
- task is blocked without clear recovery path
- launch or milestone may slip by more than one business day
- payment, refund, or payout logic is unclear
- exception is high severity and operational

### 6.3 Escalate to CPO When
- root cause is product, routing, or workflow design
- manual workaround is masking a recurring product gap
- customer impact is tied to broken system behavior

### 6.4 Escalate to Founder When
- account is strategic or sensitive
- financial exposure is material
- customer trust or reputation is at risk
- legal, public, or policy-exception risk appears

---

## 7. Time-Based Escalation Rules

Use these defaults unless a stricter promise exists.

| Condition | Trigger |
|----------|---------|
| No owner assigned | escalate same business day |
| No customer acknowledgement | escalate at SLA breach |
| Next action missed | escalate at due time |
| Exception open > 1 business day without progress | escalate to COO |
| High severity unresolved by end of day | escalate to COO / Founder |
| Critical exception | immediate escalation |

---

## 8. Minimal Logging Rules

Every live exception must have:
- one owner,
- one next action,
- one due time,
- one escalation rule.

If any of those are missing, the log entry is incomplete.

---

## 9. Usage with Existing Ops Docs

Use this log together with:
- `docs/operations/FIRST_CUSTOMER_DAILY_OPS_RUNBOOK.md`
- `docs/operations/MANUAL_INBOUND_FALLBACK_SOP.md`
- `docs/operations/FIRST_WEEK_CUSTOMER_OPS_SCOREBOARD.md`

Recommended workflow:
1. open an exception row when a material issue appears,
2. update the scoreboard risk and exception state,
3. drive the next action from this log,
4. close only when resolution is recorded.

---

## 10. Example Entries

### Example 1, Missing Customer Asset
- Category: Missing asset
- Severity: Low
- Next Action: Request file from customer
- Escalation Rule: If no response by tomorrow noon, escalate to CRO

### Example 2, First Task Blocked
- Category: Task blocked
- Severity: High
- Next Action: confirm workaround or reassign owner
- Escalation Rule: If unresolved by end of day, escalate to COO

### Example 3, Payment Mismatch
- Category: Payment anomaly
- Severity: High
- Next Action: reconcile quote vs captured amount
- Escalation Rule: If mismatch unresolved within 4h, escalate to COO and pause launch

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
