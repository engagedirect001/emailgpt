# Alpha Payments and Settlement Ops Checklist

**Document ID:** EMA-263  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give the operator a manual-but-safe payments flow from quote acceptance through delivery closeout

---

## 1. Operating Rule

For paid alpha, use the simplest safe flow:
1. quote approved,
2. payment authorized,
3. manual review before capture,
4. capture when work starts,
5. hold funds through delivery and QA window,
6. release or adjust at closeout.

Do not improvise a different payment path without COO approval.

---

## 2. Quote Acceptance to Work Start

Before work starts:
- [ ] quote amount and scope are documented
- [ ] owner for customer communication is clear
- [ ] payment is **authorized**, not yet freely settled for payout
- [ ] any special pricing promise or exception is documented
- [ ] customer understands the first deliverable and timing

### Payment rule
- use **authorize first** at quote acceptance
- move to **capture** when work actually starts or the first committed execution step begins
- if work will not start, do not leave stale authorizations unmanaged

---

## 3. If Scope Changes After Quote Acceptance

If scope changes after acceptance:
- [ ] stop and classify the change as minor clarification or material scope change
- [ ] if minor, document it and continue
- [ ] if material, do not continue under the old quote silently
- [ ] update price, timeline, or both before more work is done
- [ ] if customer does not accept the new terms, pause work and route to COO/CRO

### Material change examples
- new deliverable class
- larger volume than quoted
- tighter delivery timeline
- quality bar meaningfully higher than agreed

---

## 4. Refund and Credit Decision Points

### Use a refund when
- work did not start
- provider no-show or complete failure
- quality failure remains unresolved after rework
- wrong deliverable or major scope miss

### Use a credit or goodwill adjustment when
- customer impact exists but full refund is not warranted
- delivery is late but usable
- issue is relationship-sensitive and platform should absorb part of the cost

### Practical approval rule
- under $50: Ops Lead discretion
- $50 to $500: Ops Lead with COO visibility
- over $500: COO approval
- any dispute, fraud, or trust-sensitive case: COO approval

Do not promise refund outcomes to the customer before approval if the case is above threshold or disputed.

---

## 5. Handoff Between Quote, Execution, and Closeout

### Quote to execution handoff
- [ ] quote accepted
- [ ] payment authorized
- [ ] scope and first milestone recorded
- [ ] delivery owner named
- [ ] any exception noted

### Execution to closeout handoff
- [ ] capture confirmed
- [ ] delivery result reviewed
- [ ] QA outcome recorded
- [ ] any refund/credit decision recorded
- [ ] payout hold status recorded
- [ ] next settlement action assigned

### Closeout rule
A task is not financially closed until:
- customer outcome is accepted or resolved,
- refund/credit decision is complete,
- payout hold decision is clear,
- next settlement step is assigned.

---

## 6. Settlement Rules at Closeout

Use the alpha defaults already in force:
- standard hold: **72 hours**
- payout timing: **T+7 business days**
- first-time/high-risk cases: longer manual hold as needed
- dispute or quality concern: hold until resolved

Before releasing payout:
- [ ] no active dispute
- [ ] no unresolved QA concern
- [ ] no missing refund/credit decision
- [ ] payout amount matches final resolved outcome

---

## 7. Daily Payment Exceptions Queue

Review daily:
- authorizations not yet captured
- captures that failed or need retry
- tasks with scope change after quote acceptance
- refunds awaiting decision
- credits/goodwill promises not yet recorded
- payouts on hold beyond standard window
- disputes or chargeback signals
- tasks marked complete but not financially closed

For each exception, record:
- owner
- current blocker
- next action
- deadline

---

## 8. Go / No-Go Payment Rule

### Go
Proceed only if:
- quote and scope are clear,
- payment status is correct for the stage,
- owner is clear,
- no unresolved pricing or trust exception exists.

### No-Go
Pause if:
- scope changed materially without updated approval,
- payment status is ambiguous,
- customer is promised something not reflected in the quote,
- refund or dispute risk is active and unowned.

---

## 9. Source Alignment

Built from:
- `docs/operations/PAYMENT_ALPHA_CHECKLIST.md`
- `docs/operations/SETTLEMENT_POLICY_MATRIX.md`
- existing alpha handoff, QA, and launch-control materials

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
