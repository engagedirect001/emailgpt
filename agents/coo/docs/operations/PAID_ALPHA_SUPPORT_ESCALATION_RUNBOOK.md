# Paid Alpha Support & Escalation Ops Runbook

**Document ID:** EMA-66  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-01  
**Audience:** CRO, COO, CPO, Founder, Ops support coverage

---

## 1. Purpose

This runbook defines the minimum live support model for the first paid alpha cohort. It covers inbound customer questions, delivery-risk escalations, service recovery, and manual fallback when automation or routing breaks.

Core goal: handle early customer issues quickly and consistently, without ambiguity about ownership.

---

## 2. Operating Model

### 2.1 Support Principles

1. Acknowledge fast, even if the answer is incomplete.
2. Put one named owner on every live issue.
3. Separate customer communication from internal diagnosis.
4. Escalate on risk, not just on certainty.
5. Prefer recovery and clarity over policy debates in the customer thread.

### 2.2 Default Role Ownership

| Role | Primary Responsibility |
|------|------------------------|
| **CRO** | Frontline customer communication, expectation-setting, commercial recovery |
| **COO** | Exception handling, operational coordination, refund/payout decisions |
| **CPO** | Product/routing bugs, UX confusion, workflow gaps |
| **Founder** | High-risk customer situations, major goodwill decisions, reputational risk |

### 2.3 One-Issue Owner Rule

For every support issue, assign one live owner:
- Customer confusion, inbox handling, or relationship-sensitive recovery → **CRO**
- Payment/refund/settlement or provider execution issue → **COO**
- Product bug, routing failure, broken automation, or missing workflow → **CPO**
- Strategic customer, public risk, or >$2,000 financial exposure → **Founder**

---

## 3. Ticket Intake Workflow

### 3.1 Minimum Workflow

```
INBOUND QUESTION / PROBLEM
          │
          ▼
1. ACKNOWLEDGE CUSTOMER
          │
          ▼
2. CLASSIFY ISSUE TYPE
   - Payment / refund
   - Delivery / ETA / execution
   - Product confusion / bug
   - High-risk escalation
          │
          ▼
3. ASSIGN SINGLE OWNER
          │
          ▼
4. OPEN INTERNAL TRACKING ENTRY
          │
          ▼
5. RESOLVE OR ESCALATE
          │
          ▼
6. CONFIRM CUSTOMER OUTCOME
          │
          ▼
7. CLOSE + LOG LESSON
```

### 3.2 Required Tracking Fields

Every live issue must have at minimum:
- Support issue ID
- Customer name / email
- Task ID or quote ID
- Issue category
- Current owner
- Severity
- First response timestamp
- Latest customer update timestamp
- Current next action
- Resolution outcome

---

## 4. Issue Classification

### 4.1 Support Categories

| Category | Examples | Default Owner |
|----------|----------|---------------|
| **Billing / Payment** | Charge confusion, refund request, duplicate charge | COO |
| **Delivery / Execution** | Late work, wrong output, task stalled | COO |
| **Customer Support / Relationship** | Frustration, dissatisfaction, confidence loss | CRO |
| **Product / Routing** | Broken flow, missing status, assignment bug | CPO |
| **Executive Escalation** | Strategic customer, reputational threat, legal tone | Founder + COO |

### 4.2 Severity Levels

| Severity | Definition | Example |
|----------|------------|---------|
| **SEV-1 Critical** | Active financial, reputational, or customer-loss risk | Charge error, public complaint, VIP failure |
| **SEV-2 High** | Delivery risk or unresolved customer pain inside current cycle | Missed ETA, refund dispute, broken routing |
| **SEV-3 Medium** | Standard support issue with contained risk | Clarification, dissatisfaction, minor bug |
| **SEV-4 Low** | Routine question, no active risk | Receipt request, how-it-works question |

---

## 5. SLA Expectations

### 5.1 Customer-Facing SLAs

| Severity | Acknowledge | Update Cadence | Target Resolution |
|----------|-------------|----------------|-------------------|
| **SEV-1** | 30 min | Every 2 hours | Same day |
| **SEV-2** | 2 hours | Every business day or on change | 24 hours |
| **SEV-3** | 4 hours | Every business day | 48 hours |
| **SEV-4** | 1 business day | As needed | 3 business days |

### 5.2 Internal Escalation Triggers

Escalate immediately if:
- Customer threatens chargeback, legal action, or public posting
- Task is materially late and no credible recovery ETA exists
- Refund exposure exceeds approved threshold
- Payment collected does not match quote
- Automation/routing failure blocks customer visibility or delivery
- Same customer has 2+ issues in one week

---

## 6. Escalation Matrix

### 6.1 Functional Escalation

| Situation | Primary | Escalate To | Why |
|-----------|---------|-------------|-----|
| Customer asks for status / reassurance | CRO | COO if task risk | Keep communication clean |
| Refund request or payment confusion | COO | Founder if >$2,000 or precedent risk | Financial control |
| Delivery quality problem | COO | CRO for relationship handling, CPO if system-caused | Recovery + root cause |
| Routing / automation break | CPO | COO if customers impacted, Founder if cohort risk | Restore ops |
| Strategic or reputational issue | COO/CRO | Founder | Executive ownership |

### 6.2 Founder Escalation Thresholds

Escalate to Founder when any of the below is true:
- Financial exposure > $2,000
- High-value or lighthouse customer at risk
- Public reputational risk
- Threat of legal action or regulatory complaint
- Cross-functional conflict blocking customer resolution
- Decision requires policy exception beyond current runbooks

---

## 7. Standard Response Plays

### 7.1 Inbound Customer Question

**Owner:** CRO  
**Goal:** reassure, clarify, route accurately.

Steps:
1. Acknowledge within SLA.
2. Confirm task/customer context.
3. Classify issue.
4. Route to correct owner if needed.
5. Give next update time, not vague reassurance.

**Template:**

```text
Hi [Name],

Thanks for reaching out. I’m looking into this now and I’ll follow up by [time].

If you can share any extra context, I’ll include it in the review.

Best,
[Name]
```

### 7.2 Delivery Risk / Missed ETA

**Primary:** COO  
**Support:** CRO for customer comms

Steps:
1. Verify current status with provider/system.
2. Decide if recovery ETA is credible.
3. CRO updates customer with either:
   - new ETA + recovery action, or
   - reassignment / refund option.
4. Log provider/system cause.
5. Escalate to CPO if routing or product failure contributed.

### 7.3 Refund Request

**Primary:** COO  
**Support:** CRO for tone and communication

Steps:
1. Confirm request received.
2. Check eligibility against settlement policy.
3. Decide full refund, partial refund, credit, or denial.
4. Communicate customer outcome first.
5. Execute Stripe/internal settlement action.
6. Log financial impact.

### 7.4 Product / Routing Failure

**Primary:** CPO  
**Support:** COO for workarounds, CRO for customer updates

Steps:
1. Confirm whether failure is user-facing or internal only.
2. If customer-facing, CRO sends acknowledgement immediately.
3. CPO defines workaround or manual path.
4. COO keeps task moving manually if possible.
5. Record the workaround for repeat use.

### 7.5 Executive Escalation

**Primary:** COO  
**Escalate To:** Founder

Use when the issue affects trust, money, or reputation beyond normal support handling.

Required escalation packet:
- Customer / account name
- Task or payment reference
- What happened
- What has already been promised
- Current recommendation
- Decision deadline

---

## 8. Manual Fallback Procedures

### 8.1 If Support Routing Breaks

Fallback steps:
1. Use shared support inbox manually.
2. Create a manual tracker row for each live issue.
3. Assign owner in Slack/email immediately.
4. Reply from human-monitored inbox.
5. Backfill system records later.

### 8.2 If Task Status / Routing Is Wrong

Fallback steps:
1. Confirm actual owner manually.
2. Contact provider or operator directly.
3. Send customer manual status update.
4. Track next milestone in shared sheet.
5. Escalate root cause to CPO.

### 8.3 If Payment Automation Breaks

Fallback steps:
1. Pause automatic customer promises.
2. Verify Stripe/dashboard status manually.
3. COO decides whether to collect, release, or refund manually.
4. CRO communicates timing clearly to customer.
5. Reconcile manually in settlement sheet.

---

## 9. Service Recovery Framework

### 9.1 Recovery Ladder

| Issue Severity | Recovery Option |
|----------------|-----------------|
| Minor delay/confusion | Apology + clear next step |
| Moderate inconvenience | Apology + discount or credit |
| Failed delivery / major miss | Refund, credit, or redo path |
| High-trust event | Founder note + custom recovery |

### 9.2 Recovery Decision Rules

- Use **credit** when service value remains mostly intact.
- Use **discount** when delay/inconvenience occurred but output is still usable.
- Use **refund** when delivery failed, quality is unusable, or trust is broken.
- Use **founder intervention** when preserving the relationship matters more than strict policy.

---

## 10. Daily Operating Rhythm

### 10.1 Support Standup

During paid alpha, review daily:
- Open SEV-1 / SEV-2 issues
- Tickets older than SLA target
- Refunds pending action
- Routing or product failures from prior day
- Customers needing proactive follow-up today

### 10.2 End-of-Day Checklist

- [ ] All open customer issues have named owner
- [ ] All SEV-1 / SEV-2 issues have next step logged
- [ ] All customers awaiting updates received one
- [ ] Refund / settlement actions logged
- [ ] Product/ops root causes handed off to CPO/COO

---

## 11. Metrics to Watch

| Metric | Target | Owner |
|--------|--------|-------|
| First response time | < 4h blended | CRO |
| SEV-1 acknowledge time | < 30 min | CRO/COO |
| Support resolution time | < 48h median | COO |
| Refund turnaround | < 48h | COO |
| Repeated issue rate | < 10% | CPO/COO |
| Escalation rate | Monitor weekly | COO |

---

## 12. Related Documents

This runbook should be used with:
- `docs/operations/CUSTOMER_SUPPORT_PLAYBOOK.md`
- `docs/operations/SETTLEMENT_POLICY_MATRIX.md`
- `docs/operations/ALPHA_OPERATOR_RUNBOOK.md`
- `docs/operations/PAYMENT_ACTIVATION_CHECKLIST.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-01*  
*Review: Weekly during paid alpha*
