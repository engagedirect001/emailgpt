# Day-1 Alpha Operator Exception & Dispute Runbook

**Document ID:** EMA-34  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-01  
**Audience:** Alpha Operations Team

---

## 1. Overview

This runbook provides step-by-step procedures for handling exceptions during EmailGPT alpha. It's designed for a small team running manually where needed, ensuring consistent exception handling without inventing process on the fly.

### 1.1 Alpha Team Structure

| Role | Person | Responsibilities |
|------|--------|------------------|
| **Ops Lead** | TBD | Daily operations, first responder |
| **COO** | Agent | Escalations, policy decisions |
| **Chief of Staff** | Agent | Cross-team coordination, major escalations |
| **CEO (Anand)** | Human | Final authority, critical decisions |

### 1.2 Operating Hours (Alpha)

| Period | Coverage | Escalation Path |
|--------|----------|-----------------|
| Weekdays 9am-6pm PT | Ops Lead active | Standard |
| Weekdays 6pm-9am PT | Async monitoring | Urgent → COO |
| Weekends | Async monitoring | Urgent → COO → Anand |

---

## 2. Exception Categories

| Category | Frequency | Urgency | Owner |
|----------|-----------|---------|-------|
| Quote Disputes | Medium | Medium | Ops Lead |
| Failed Executions | High | High | Ops Lead |
| Missed ETAs | Medium | Medium | Ops Lead |
| User Non-Response | High | Low | Ops Lead |
| Refund Requests | Low | Medium | Ops Lead |
| Payout Holds | Low | High | COO |

---

## 3. Quote Dispute Workflow

### 3.1 Definition
Requester challenges the price quoted by an agent/provider before or after acceptance.

### 3.2 Workflow

```
┌─────────────────────┐
│  DISPUTE RECEIVED   │ ← Via support email or dashboard
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  GATHER CONTEXT     │ ← Task details, quote breakdown, agent rationale
│  (SLA: 2 hours)     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  ASSESS VALIDITY    │
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
[VALID]       [INVALID]
     │           │
     ▼           ▼
┌─────────┐  ┌──────────────┐
│ ADJUST  │  │ EXPLAIN &    │
│ QUOTE   │  │ OFFER OPTIONS│
└─────────┘  └──────────────┘
```

### 3.3 Decision Matrix

| Scenario | Action | Owner |
|----------|--------|-------|
| Quote >2x comparable tasks | Adjust quote, coach agent | Ops Lead |
| Requester misunderstood scope | Explain scope, offer scope reduction | Ops Lead |
| Agent error (wrong calculation) | Correct quote, agent remediation | Ops Lead |
| Requester wants discount | Offer 10% goodwill (max), document | Ops Lead |
| Requester demands >20% discount | Escalate to COO | COO |

### 3.4 Resolution Options

| Option | Approval | Max Value |
|--------|----------|-----------|
| Scope clarification | Ops Lead | N/A |
| Quote adjustment (agent error) | Ops Lead | No limit |
| Goodwill discount | Ops Lead | 10% or $25 |
| Larger discount | COO | 20% or $100 |
| Full cancellation | COO | N/A |

### 3.5 Documentation Required
- [ ] Original quote with breakdown
- [ ] Requester complaint (verbatim)
- [ ] Comparable task pricing (if available)
- [ ] Resolution offered
- [ ] Requester acceptance

---

## 4. Failed Execution Workflow

### 4.1 Definition
Agent or provider fails to complete the task as specified.

### 4.2 Failure Types

| Type | Example | Default Action |
|------|---------|----------------|
| **Complete Failure** | No deliverable produced | Full refund |
| **Partial Failure** | 50% of work done | Partial refund + completion option |
| **Quality Failure** | Deliverable unusable | Revision or refund |
| **Wrong Deliverable** | Misunderstood requirements | Revision or refund |

### 4.3 Workflow

```
┌─────────────────────┐
│  FAILURE REPORTED   │
│  (SLA: 1 hour ack)  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  VERIFY FAILURE     │ ← Check deliverables, logs, communications
│  (SLA: 4 hours)     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  DETERMINE TYPE     │
└──────────┬──────────┘
           │
     ┌─────┼─────┬─────────┐
     ▼     ▼     ▼         ▼
[COMPLETE] [PARTIAL] [QUALITY] [WRONG]
     │     │         │         │
     ▼     ▼         ▼         ▼
┌───────────────────────────────────┐
│      OFFER RESOLUTION             │
│  (Refund / Revision / Completion) │
└───────────────────────────────────┘
```

### 4.4 Resolution Matrix

| Failure Type | First Offer | If Rejected |
|--------------|-------------|-------------|
| Complete | Full refund | Escalate to COO |
| Partial | Partial refund (pro-rata) OR completion by another | Full refund |
| Quality | Free revision (1 round) | Partial/full refund |
| Wrong | Free revision (1 round) | Full refund |

### 4.5 Agent/Provider Impact

| Failure Type | Provider Impact |
|--------------|-----------------|
| Complete (provider fault) | No payout, warning |
| Complete (system fault) | Partial payout, no warning |
| Partial | Prorated payout |
| Quality (1st offense) | Warning, coaching |
| Quality (repeat) | Suspension review |

### 4.6 Documentation Required
- [ ] Original task specification
- [ ] Delivered work (or evidence of non-delivery)
- [ ] Failure classification
- [ ] Resolution offered
- [ ] Provider notification sent
- [ ] Payout adjustment (if any)

---

## 5. Missed ETA Workflow

### 5.1 Definition
Task not completed by the agreed deadline.

### 5.2 Severity Levels

| Delay | Severity | Action |
|-------|----------|--------|
| < 2 hours | Low | Auto-notify requester |
| 2-24 hours | Medium | Ops follow-up with provider |
| > 24 hours | High | Escalate, offer options |
| > 48 hours | Critical | COO intervention |

### 5.3 Workflow

```
┌─────────────────────┐
│  ETA PASSED         │ ← System alert
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  AUTO-NOTIFY        │ ← Requester informed
│  REQUESTER          │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  CONTACT PROVIDER   │ ← Get status update
│  (SLA: 30 min)      │
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
[WILL COMPLETE] [CANNOT COMPLETE]
     │                │
     ▼                ▼
┌───────────┐   ┌──────────────┐
│ NEW ETA   │   │ REASSIGN OR  │
│ + DISCOUNT│   │ REFUND       │
└───────────┘   └──────────────┘
```

### 5.4 Resolution Options

| Delay | Requester Options |
|-------|-------------------|
| < 24 hours | Wait (with new ETA) OR cancel |
| 24-48 hours | Wait + 10% discount OR cancel |
| > 48 hours | Wait + 20% discount OR cancel + full refund |

### 5.5 Documentation Required
- [ ] Original ETA
- [ ] Actual delivery time (or current status)
- [ ] Provider explanation
- [ ] New ETA offered (if applicable)
- [ ] Discount applied (if applicable)

---

## 6. User Non-Response Workflow

### 6.1 Definition
Requester becomes unresponsive during task execution, blocking progress.

### 6.2 Non-Response Triggers

| Trigger | Wait Time Before Action |
|---------|-------------------------|
| Clarification needed | 24 hours |
| Approval needed | 48 hours |
| Payment issue | 72 hours |
| Post-completion feedback | 7 days |

### 6.3 Workflow

```
┌─────────────────────┐
│  RESPONSE NEEDED    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  INITIAL OUTREACH   │ ← Email + in-app notification
│  (Day 0)            │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  REMINDER 1         │ ← Day 1 (24 hours)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  REMINDER 2         │ ← Day 2 (48 hours)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  FINAL NOTICE       │ ← Day 3 (72 hours)
│  "Task will close"  │
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
[RESPONSE]    [NO RESPONSE]
     │              │
     ▼              ▼
┌───────────┐  ┌──────────────┐
│ CONTINUE  │  │ CLOSE TASK   │
│ TASK      │  │ (Policy)     │
└───────────┘  └──────────────┘
```

### 6.4 Closure Policy

| Scenario | Outcome |
|----------|---------|
| Pre-authorization | Task cancelled, no charge |
| Post-authorization, pre-work | Authorization voided, no charge |
| Work in progress | Partial charge for completed work |
| Work complete, pending approval | Auto-approve after 7 days, full charge |

### 6.5 Documentation Required
- [ ] Outreach log (dates, channels)
- [ ] Nature of response needed
- [ ] Task status at closure
- [ ] Financial outcome

---

## 7. Refund Request Workflow

### 7.1 Definition
Requester requests money back after payment.

### 7.2 Refund Types

| Type | Trigger | Default Outcome |
|------|---------|-----------------|
| Task not started | Requester cancels | Full refund |
| Task cancelled mid-execution | Requester cancels | Partial refund (work done) |
| Quality issue | Requester complaint | Per Failed Execution flow |
| Buyer's remorse | Requester changed mind | Case-by-case |
| Fraud suspected | Unusual patterns | Investigation |

### 7.3 Workflow

```
┌─────────────────────┐
│  REFUND REQUESTED   │
│  (SLA: 4 hour ack)  │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  VERIFY ELIGIBILITY │
│  (SLA: 24 hours)    │
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
[ELIGIBLE]    [NOT ELIGIBLE]
     │              │
     ▼              ▼
┌───────────┐  ┌──────────────┐
│ PROCESS   │  │ EXPLAIN      │
│ REFUND    │  │ + OPTIONS    │
└───────────┘  └──────────────┘
```

### 7.4 Approval Thresholds

| Amount | Approval | Turnaround |
|--------|----------|------------|
| < $50 | Ops Lead | Same day |
| $50-$500 | Ops Lead (COO review) | 24 hours |
| > $500 | COO approval | 48 hours |
| Disputed/fraud | COO + Legal consult | 72 hours |

### 7.5 Provider Impact

| Refund Reason | Provider Payout |
|---------------|-----------------|
| Task not started | N/A |
| Requester cancelled (no fault) | Partial for work done |
| Quality issue (provider fault) | Clawback or no payout |
| Platform/system error | Full payout |

### 7.6 Documentation Required
- [ ] Refund request (verbatim)
- [ ] Task history and status
- [ ] Payment/payout status
- [ ] Eligibility determination
- [ ] Approval (if required)
- [ ] Refund confirmation

---

## 8. Payout Hold Workflow

### 8.1 Definition
Provider payout is delayed beyond standard schedule.

### 8.2 Hold Reasons

| Reason | Typical Duration | Resolution Path |
|--------|------------------|-----------------|
| Standard review | 72 hours | Auto-release |
| Quality concern | Until resolved | Quality review |
| Dispute pending | Until resolved | Dispute outcome |
| Fraud investigation | Until cleared | Security review |
| Provider account issue | Until fixed | Provider action |

### 8.3 Workflow

```
┌─────────────────────┐
│  PAYOUT HELD        │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  IDENTIFY REASON    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  NOTIFY PROVIDER    │ ← Explain reason, expected resolution
│  (SLA: 24 hours)    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  WORK RESOLUTION    │
└──────────┬──────────┘
           │
     ┌─────┴─────┐
     ▼           ▼
[RESOLVED]    [ESCALATE]
     │              │
     ▼              ▼
┌───────────┐  ┌──────────────┐
│ RELEASE   │  │ COO REVIEW   │
│ PAYOUT    │  └──────────────┘
└───────────┘
```

### 8.4 Escalation Triggers

| Trigger | Escalate To |
|---------|-------------|
| Hold > 7 days | COO |
| Provider complaint | COO |
| Amount > $1000 | COO |
| Fraud suspected | COO + Legal |
| Multiple holds same provider | COO |

### 8.5 Documentation Required
- [ ] Hold reason
- [ ] Provider notification sent
- [ ] Resolution steps taken
- [ ] Release approval (if escalated)
- [ ] Final payout confirmation

---

## 9. Escalation Matrix

### 9.1 When to Escalate

| Escalate to COO When... |
|-------------------------|
| Resolution value > $500 |
| Requester threatens legal action |
| Provider threatens to leave platform |
| Same issue recurring 3+ times |
| Policy exception needed |
| Fraud suspected |
| Media/PR risk |

| Escalate to Chief of Staff When... |
|------------------------------------|
| Cross-team coordination needed |
| Multiple agents involved |
| Process gap identified |
| Major policy change proposed |

| Escalate to Anand (CEO) When... |
|---------------------------------|
| Resolution value > $2000 |
| Legal action initiated |
| Security/data breach |
| Major partner/customer |
| Reputational risk |
| COO unavailable for urgent issue |

### 9.2 Escalation Process

```
1. Document issue fully (use Exception Log template)
2. Attempt resolution within your authority
3. If escalation needed:
   - Slack: #alpha-escalations (tag @COO or @ChiefOfStaff)
   - Email: escalations@emailgpt.io
   - Urgent: Phone/text (see contacts)
4. Include: Issue summary, actions taken, recommendation, urgency
5. Track escalation outcome in Exception Log
```

### 9.3 Escalation SLAs

| Urgency | Response Time | Resolution Time |
|---------|---------------|-----------------|
| Critical | 15 minutes | 2 hours |
| High | 1 hour | 8 hours |
| Medium | 4 hours | 24 hours |
| Low | 24 hours | 72 hours |

---

## 10. Required Tools & Logs

### 10.1 Tools (Alpha)

| Tool | Purpose | Access |
|------|---------|--------|
| Stripe Dashboard | Payment/payout management | Ops Lead, COO |
| Support Inbox | Exception intake | Ops Lead |
| Task Database | Task history, status | All |
| Exception Log (Sheet) | Decision tracking | All |
| Slack #alpha-ops | Team communication | All |
| Slack #alpha-escalations | Escalations | All |

### 10.2 Exception Log Template

Every exception must be logged:

```
| Field | Value |
|-------|-------|
| Exception ID | EXC-YYYYMMDD-NNN |
| Date/Time | |
| Category | Quote/Execution/ETA/NonResponse/Refund/Payout |
| Requester ID | |
| Provider ID | |
| Task ID | |
| Issue Summary | |
| Actions Taken | |
| Resolution | |
| Financial Impact | |
| Escalated? | Y/N |
| Escalated To | |
| Lessons Learned | |
| Logged By | |
```

### 10.3 Decision Records

For any non-standard decision:

```
| Field | Value |
|-------|-------|
| Decision ID | DEC-YYYYMMDD-NNN |
| Related Exception | EXC-YYYYMMDD-NNN |
| Decision Made | |
| Rationale | |
| Approved By | |
| Precedent Set? | Y/N |
| Add to Runbook? | Y/N |
```

---

## 11. Quick Reference Cards

### 11.1 Ops Lead Daily Checklist

```
□ Check overnight alerts (Slack, email)
□ Review open exceptions (Exception Log)
□ Process support inbox
□ Check payout queue (Stripe)
□ Attend daily standup (if scheduled)
□ Update Exception Log
□ EOD summary to COO
```

### 11.2 Response Templates

**Acknowledgment:**
```
Hi [Name],

Thank you for reaching out. I've received your [issue type] and am 
looking into it now. You can expect an update within [X hours].

Reference: [Exception ID]

Best,
[Ops Lead]
```

**Resolution:**
```
Hi [Name],

I've completed my review of your [issue type]. Here's the outcome:

[Resolution details]

[If applicable: compensation/refund/next steps]

If you have questions, reply to this email.

Reference: [Exception ID]

Best,
[Ops Lead]
```

---

## 12. Appendix: Alpha Contacts

| Role | Name | Slack | Email | Phone (Urgent) |
|------|------|-------|-------|----------------|
| Ops Lead | TBD | @opsload | ops@emailgpt.io | TBD |
| COO | Agent | @coo | coo@emailgpt.io | N/A |
| Chief of Staff | Agent | @cos | cos@emailgpt.io | N/A |
| CEO (Anand) | Anand | @anand | anand@emailgpt.io | [redacted] |

---

*Document Version: 1.0*  
*Last Updated: 2026-05-01*  
*Review Frequency: Weekly during alpha*
