# Manual Inbound Fallback SOP for Pre-Cutover Paid Alpha Operations

**Document ID:** EMA-101  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Safely operate paid alpha customer requests before inbound automation or domain cutover is fully live

---

## 1. Overview

This SOP is the manual fallback path for inbound customer requests when automated intake is not yet reliable.

It covers:
- request capture,
- acknowledgement,
- triage,
- handoff,
- exception logging,
- failure recovery.

The goal is to keep customer momentum intact even if inbound automation is not ready.

---

## 2. Operating Principle

Until cutover is live, assume inbound reliability is manual-first.

Rules:
1. Every inbound request gets a human acknowledgment.
2. Every inbound request gets one named owner.
3. Every request is logged in the first-week ops scoreboard.
4. Any missing or failed handoff becomes an exception, not tribal knowledge.

---

## 3. Intake Channels

### 3.1 Allowed Manual Intake Sources

| Source | How to Handle | Default Owner |
|--------|---------------|---------------|
| Shared support inbox | Log immediately and acknowledge | CRO |
| Founder forward | Log immediately, assign owner | COO |
| Sales handoff email/DM | Convert into tracker row | CRO |
| Direct customer email | Acknowledge and triage | CRO |
| Slack/text/manual referral | Create manual intake record | COO |

### 3.2 Minimum Intake Record

For every inbound request, capture:
- Request ID
- Received timestamp
- Customer name / company
- Contact method
- Customer contact info
- Request summary
- Request type
- Assigned owner
- Priority
- Next action due

---

## 4. Manual Inbound Workflow

```text
REQUEST ARRIVES
  ↓
1. CAPTURE IN MANUAL TRACKER
  ↓
2. ACKNOWLEDGE CUSTOMER
  ↓
3. TRIAGE REQUEST TYPE + PRIORITY
  ↓
4. ASSIGN SINGLE OWNER
  ↓
5. CREATE / UPDATE SCOREBOARD ROW
  ↓
6. HAND OFF TO EXECUTION OWNER
  ↓
7. UPDATE CUSTOMER ON NEXT STEP
  ↓
8. LOG ANY FAILURE OR DELAY AS EXCEPTION
```

---

## 5. Step-by-Step SOP

### 5.1 Step 1, Capture the Request

**Owner:** whoever first sees the request

- [ ] Create intake row immediately
- [ ] Add timestamp and source channel
- [ ] Summarize request in one sentence
- [ ] Link to any payment/account/task record if known
- [ ] Mark temporary owner until handoff is complete

**Rule:** if it is not logged, it does not exist.

### 5.2 Step 2, Acknowledge the Customer

**Owner:** CRO by default, COO if urgent/operational

Acknowledgement SLA:
- urgent or revenue-sensitive: **within 1 hour**
- normal paid alpha request: **within 4 hours**

**Template:**

```text
Hi [Name],

Thanks, we received this and are reviewing it now. We’ll follow up by [time] with the next step.

Best,
[Name]
```

### 5.3 Step 3, Triage the Request

Classify into one of:
- New task request
- Activation/onboarding question
- Delivery status question
- Payment/refund issue
- Product/routing issue
- Escalation/complaint

Assign priority:
- **P1**: customer blocked, payment issue, trust risk
- **P2**: active task friction or onboarding dependency
- **P3**: routine request or clarification

### 5.4 Step 4, Assign Single Owner

| Request Type | Owner |
|-------------|-------|
| Commercial / relationship | CRO |
| Activation / delivery / payout | COO |
| Product / routing / workflow bug | CPO |
| Strategic customer or sensitive escalation | Founder + COO |

Do not leave “shared ownership” on a live request.

### 5.5 Step 5, Update the Scoreboard

Add or update the customer in:
- `first_week_customer_ops_scoreboard.csv`
- exception log if any issue already exists

Minimum fields to update:
- Activation State
- Delivery State
- Exception State
- Current Risk Level
- Internal Owner
- Next Milestone
- Next Milestone Due

### 5.6 Step 6, Handoff to Execution Owner

Before handoff is complete, confirm:
- [ ] owner explicitly accepted the handoff
- [ ] request context is written, not verbal only
- [ ] next action and deadline are clear
- [ ] customer-facing owner remains clear

### 5.7 Step 7, Send Customer Next Step

Once the internal handoff is real, send:
- what happens next,
- who is handling it,
- when the customer will hear back.

### 5.8 Step 8, Log Exceptions and Failures

Open an exception row if:
- acknowledgement SLA missed,
- no owner assigned,
- payment/account context missing,
- customer had to repeat request,
- manual handoff failed,
- request sat idle with no next milestone.

---

## 6. Failure Handoffs

### 6.1 If No One Responds Internally

- escalate to COO within same business day
- keep CRO as customer-facing owner
- set risk to yellow or red
- open exception row

### 6.2 If Customer Context Is Missing

- pause execution handoff
- request missing information immediately
- keep request in triage state
- log as activation or inbound exception

### 6.3 If Payment Context Is Unclear

- do not promise launch or execution
- verify against payment ledger
- escalate to COO
- mark payment state anomaly if unresolved

### 6.4 If Automation Suddenly Resumes Mid-Flow

- do not switch silently
- keep manual owner until request is fully handed over
- reconcile the automated record to the manual tracker
- close the manual row only after confirmation

---

## 7. Exception Logging Categories

Use these categories in the exception log:
- Missed acknowledgement
- Missing owner
- Broken handoff
- Payment ambiguity
- Missing customer asset
- Intake duplication
- Routing/product gap
- Customer complaint/escalation

---

## 8. SLA Summary

| Step | SLA |
|------|-----|
| Capture request | Immediate / same touch |
| Customer acknowledgement | 1h urgent, 4h normal |
| Owner assignment | Same business day |
| Scoreboard update | Same business day |
| Customer next-step update | Same day once triaged |

---

## 9. Compatibility with First-Week Ops Scoreboard

This SOP is designed to work with:
- `docs/operations/FIRST_WEEK_CUSTOMER_OPS_SCOREBOARD.md`
- `docs/operations/first_week_customer_ops_scoreboard.csv`
- `docs/operations/first_week_exception_log.csv`

Manual inbound requests should always produce either:
1. a new scoreboard row, or
2. an update to an existing row plus an exception entry if something is off.

---

## 10. End-of-Day Manual Inbound Check

Before end of day:
- [ ] every inbound request has an owner
- [ ] every customer has received a response if owed one
- [ ] every open request has a next milestone
- [ ] every failed handoff is logged as an exception
- [ ] no paid alpha request is sitting only in someone’s inbox

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
