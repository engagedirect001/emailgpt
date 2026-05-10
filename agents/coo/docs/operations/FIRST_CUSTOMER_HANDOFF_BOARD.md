# First-Customer Handoff Board Template, Quote Accepted to Task Complete

**Document ID:** EMA-121  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Provide a shared board structure for manual alpha delivery flow from quote acceptance through closeout

---

## 1. Purpose

This board is the day-to-day handoff surface for the first paid alpha customers.

It should make four things obvious:
- where the customer is in the flow,
- who owns the current step,
- when the customer must be updated,
- whether an exception or escalation is active.

---

## 2. Board Columns

Use one card per customer task or active delivery flow.

### 2.1 Column Order

1. **Quote Accepted**
2. **Payment Confirmed**
3. **Activation Ready**
4. **Inputs Collected**
5. **Ready for Execution**
6. **In Progress**
7. **Customer Review / Delivery**
8. **Complete / Closed**
9. **Blocked / Exception**

### 2.2 Column Definitions

| Column | Meaning |
|--------|---------|
| Quote Accepted | Customer said yes, handoff flow begins |
| Payment Confirmed | Payment captured/authorized and cleared |
| Activation Ready | Internal owner assigned, activation path clear |
| Inputs Collected | Required customer assets and brief received |
| Ready for Execution | Task fully prepared, launch-ready |
| In Progress | Task actively executing |
| Customer Review / Delivery | Output delivered or awaiting customer confirmation |
| Complete / Closed | Work finished and no open exception remains |
| Blocked / Exception | Flow cannot proceed without intervention |

---

## 3. Card Fields

Each board card should include:

| Field | Description |
|------|-------------|
| Account ID | Customer/account reference |
| Customer Name | Customer or company |
| Task ID | Current task reference |
| Current Owner | Person/role who owns the next step |
| Customer Owner | CRO or customer-facing owner |
| Current State | Matching board column |
| Next Milestone | Next promised step |
| Next Milestone Due | Deadline for next step |
| Last Customer Update | Timestamp/date |
| Payment State | Pending / authorized / captured / anomaly |
| Exception Flag | None / watch / active / escalated |
| Risk Level | Green / yellow / red |
| Notes | Key context |

---

## 4. Handoff Rules by Column

### Quote Accepted → Payment Confirmed
- Owner: CRO to COO
- Handoff check: quote, customer contact, and billing path written down
- Customer update trigger: confirm next activation step

### Payment Confirmed → Activation Ready
- Owner: COO
- Handoff check: payment verified, ledger entry created, launch path viable
- Customer update trigger: confirm activation is underway

### Activation Ready → Inputs Collected
- Owner: COO
- Handoff check: required inputs identified and requested
- Customer update trigger: request missing assets with deadline

### Inputs Collected → Ready for Execution
- Owner: COO with CPO support if tooling/routing needed
- Handoff check: scope clear, inputs complete, owner assigned
- Customer update trigger: confirm expected launch timing

### Ready for Execution → In Progress
- Owner: COO
- Handoff check: task entered into tracker, execution owner confirmed
- Customer update trigger: notify task is live

### In Progress → Customer Review / Delivery
- Owner: COO, CRO supports communication
- Handoff check: deliverable ready and QA reviewed if needed
- Customer update trigger: share output or progress milestone

### Customer Review / Delivery → Complete / Closed
- Owner: COO
- Handoff check: customer accepted or delivery closed per policy
- Customer update trigger: send closeout / next-step message

### Any Column → Blocked / Exception
- Owner: whoever identifies block, then assigned resolver
- Handoff check: exception log row created, escalation rule set
- Customer update trigger: if timing, quality, or trust affected

---

## 5. Customer Update Triggers

Send a customer update when any of the following occurs:
- card moves into Payment Confirmed
- customer inputs are missing and block progress
- launch timing changes
- task moves into In Progress
- delivery reaches customer review
- card enters Blocked / Exception

Rule: no active card should go more than one business day without either progress or a customer update.

---

## 6. Exception Hooks

Move card to **Blocked / Exception** when:
- payment anomaly exists
- required inputs missing past due time
- task blocked without clear recovery path
- milestone will be missed
- customer complaint or escalation opens
- product/routing failure blocks execution

When moved there:
- [ ] create/update exception log row
- [ ] set risk level yellow or red
- [ ] assign current owner
- [ ] define next action due
- [ ] define escalation trigger

---

## 7. Minimal Manual Board Workflow

1. Create card when quote is accepted.
2. Move card only when the handoff condition is truly met.
3. Keep one current owner on every card.
4. Use exception log for details, not the board column alone.
5. Close card only when task and customer flow are truly complete.

---

## 8. Suggested CSV View

```csv
Account ID,Customer Name,Task ID,Current Owner,Customer Owner,Current State,Next Milestone,Next Milestone Due,Last Customer Update,Payment State,Exception Flag,Risk Level,Notes
ACC-001,,,,Quote Accepted,,,,,Pending,None,Green,
```

---

## 9. Alignment with Existing Ops Docs

Use together with:
- `docs/operations/FIRST_CUSTOMER_DAILY_OPS_RUNBOOK.md`
- `docs/operations/FIRST_CUSTOMER_EXCEPTION_LOG.md`
- `docs/operations/CUSTOMER_ACTIVATION_CHECKLIST.md`
- `docs/operations/MANUAL_INBOUND_FALLBACK_SOP.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
