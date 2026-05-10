# Customer Activation Checklist, Payment Received to First Task Live

**Document ID:** EMA-87  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Give ops one clean activation path from successful payment through first task launch

---

## 1. Goal

This checklist starts after payment is received or successfully authorized and ends when the customer's first task is live.

It is designed to prevent dropped handoffs across sales, ops, product, and support during the first paid alpha cohort.

Success means:
- payment is confirmed,
- customer assets are complete,
- execution owner is assigned,
- customer knows timing and next step,
- first task launches without ambiguity.

---

## 2. Activation Stages

| Stage | Outcome | Primary Owner |
|------|---------|---------------|
| 1. Payment confirmed | Customer is financially cleared to activate | COO |
| 2. Activation packet complete | Customer inputs and operating details collected | COO |
| 3. Internal readiness confirmed | Team aligned on execution path | COO |
| 4. Kickoff confirmed | Customer has launch timing and expectations | CRO |
| 5. First task prepared | Task is ready to enter live execution | COO |
| 6. First task live | Customer is fully activated | COO |

---

## 3. Stage-by-Stage Checklist

### 3.1 Stage 1, Payment Confirmed

**Owner:** COO  
**Goal:** confirm payment is real, usable, and correctly linked to the customer/task.

- [ ] Payment captured or authorized successfully
- [ ] Customer/payment record matches quote or package
- [ ] Billing contact confirmed
- [ ] Payment method logged (Stripe / invoice / hybrid)
- [ ] Refund/dispute risk flags checked
- [ ] Ledger entry created or updated
- [ ] Customer marked financially cleared for activation

**Evidence required:**
- payment reference ID,
- captured or authorized amount,
- matching quote/package,
- customer identity confirmation.

**Do not advance if:**
- payment amount mismatches quote,
- authorization failed,
- payer identity unclear,
- unresolved payment anomaly exists.

---

### 3.2 Stage 2, Activation Packet Complete

**Owner:** COO  
**Support:** CRO, CPO if product setup required

Collect the minimum information required to run the first task well.

- [ ] First task use case confirmed
- [ ] Success criteria documented
- [ ] Required files, links, data, or credentials collected
- [ ] Constraints documented (brand, tone, legal, safety, turnaround)
- [ ] Primary customer contact and timezone confirmed
- [ ] Approval or review stakeholders identified
- [ ] Preferred communication channel confirmed
- [ ] Escalation contact confirmed

**Required activation packet fields:**

| Field | Value |
|------|-------|
| Customer / company | |
| Primary contact | |
| Billing contact | |
| Payment reference | |
| First use case | |
| First task brief | |
| Success criteria | |
| Constraints | |
| Stakeholders | |
| Preferred update cadence | |
| Escalation contact | |

---

### 3.3 Stage 3, Internal Readiness Confirmed

**Owner:** COO  
**Participants:** CRO, CPO, Founder as needed

- [ ] Commercial promises reviewed
- [ ] First-task execution owner assigned
- [ ] Product/routing setup reviewed
- [ ] Support/escalation path confirmed
- [ ] Risk flags reviewed
- [ ] Launch date agreed internally
- [ ] First follow-up checkpoint scheduled

**Single-owner rule:**
- Customer relationship and expectation-setting → **CRO**
- Activation and task readiness → **COO**
- Product/routing issues → **CPO**
- Strategic exception or trust-sensitive account → **Founder**

**Evidence required:**
- named owner,
- target launch time,
- known risks and fallback path.

---

### 3.4 Stage 4, Kickoff Confirmed

**Owner:** CRO  
**Support:** COO

- [ ] Welcome / activation confirmation sent
- [ ] Customer told payment is received and activation is underway
- [ ] First-task process explained
- [ ] Next milestone and timing given
- [ ] Missing inputs clearly requested, if any
- [ ] Customer confirms readiness or open questions resolved

**Minimum kickoff message must include:**
1. payment confirmed,
2. what happens next,
3. what we still need from customer,
4. next update time,
5. contact path if anything feels off.

---

### 3.5 Stage 5, First Task Prepared

**Owner:** COO

- [ ] Task entered into internal tracker/system
- [ ] Provider or execution path assigned
- [ ] Customer inputs verified complete
- [ ] Scope reviewed for ambiguity
- [ ] Quality/risk check completed
- [ ] Fallback path defined if task stalls
- [ ] Customer-facing owner ready for updates

**Readiness evidence:**
- task ID,
- assignee,
- complete brief,
- no blocking asset gap.

---

### 3.6 Stage 6, First Task Live

**Owner:** COO  
**Support:** CRO

- [ ] First task moved to active execution
- [ ] Customer notified task is live
- [ ] First status checkpoint scheduled
- [ ] Support and escalation owner visible internally
- [ ] Activation tracker marked complete

At this point, customer activation is complete and the account moves into standard support/delivery operations.

---

## 4. Recovery Paths

### 4.1 Missing Assets

If required customer inputs are missing:
- [ ] pause launch,
- [ ] send explicit missing-items request,
- [ ] set follow-up deadline,
- [ ] keep account in activation, not live,
- [ ] escalate to CRO if customer goes silent.

### 4.2 Delayed Kickoff

If launch timing slips:
- [ ] send same-day customer update,
- [ ] state new expected timing,
- [ ] explain whether blocker is internal or input-related,
- [ ] escalate to COO if delay exceeds one business day,
- [ ] escalate to Founder if trust risk is high.

### 4.3 Payment Anomaly

If payment issue appears after close:
- [ ] freeze activation,
- [ ] confirm actual payment state,
- [ ] reconcile against quote and ledger,
- [ ] resolve before first task launch,
- [ ] do not activate on ambiguous funds.

---

## 5. Communication Rules

| Moment | Owner | Rule |
|--------|-------|------|
| Payment received | COO/CRO | Confirm activation path begins |
| Missing inputs | CRO | Ask clearly, with deadline |
| Launch timing confirmed | CRO | Give exact next step and timing |
| Delay or blocker | CRO + COO | Update same business day |
| First task live | COO | Confirm active execution |

Rule: do not leave a paid customer without an update for more than one business day while still in activation.

---

## 6. Definition of Ready for First Task Live

Do not launch until all are true:

- [ ] Payment confirmed and reconciled
- [ ] Activation packet complete
- [ ] Internal owner assigned
- [ ] Customer kickoff confirmed
- [ ] First-task scope is unambiguous
- [ ] Required assets received
- [ ] Support/escalation path known

---

## 7. Related Documents

Use alongside:
- `docs/operations/FIRST_CUSTOMER_ONBOARDING_CHECKLIST.md`
- `docs/operations/PAYMENT_ACTIVATION_CHECKLIST.md`
- `docs/operations/MANUAL_PAYOUT_LEDGER.md`
- `docs/operations/PAID_ALPHA_SUPPORT_ESCALATION_RUNBOOK.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
