# Manual Alpha Customer Risk Escalation Matrix

**Document ID:** EMA-232  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give the team a lightweight, consistent way to escalate customer delivery risks by severity and owner

---

## 1. Goal

Use this matrix when a customer delivery risk needs a clear response path.

It should help the team:
- classify risk severity quickly,
- assign the right default owner,
- respond within the right time window,
- escalate through a predictable path,
- keep review expectations clear.

---

## 2. Severity Bands

| Severity | Meaning | Default Owner | Initial Response Time | Escalation Path | Review Expectation |
|----------|---------|---------------|-----------------------|-----------------|-------------------|
| S1 | Low risk, limited customer impact, no immediate milestone threat | Delivery Owner | Same business day | Delivery Owner → COO if it grows | Review in weekly ops rhythm |
| S2 | Moderate risk, could affect milestone timing or require customer coordination | Delivery Owner | Within 4 business hours | Delivery Owner → COO | Review at next checkpoint and weekly review |
| S3 | High risk, strong chance of milestone slip, customer trust concern, or repeated issue | COO | Within 1 business hour | Delivery Owner → COO → CRO/CPO as relevant | Review daily until stabilized |
| S4 | Critical risk, active delivery failure, major trust/payment risk, or no credible path to next milestone | COO | Immediate, target under 30 minutes | Delivery Owner → COO → Founder and relevant exec | Review continuously until controlled |

---

## 3. Severity Guidance

### S1
Use when:
- issue is contained,
- workaround exists,
- customer impact is low,
- next milestone is not threatened.

### S2
Use when:
- timing may slip,
- customer input or decision is needed,
- mitigation exists but needs active coordination.

### S3
Use when:
- milestone delivery is at real risk,
- trust or expectation gap is growing,
- blocker is recurring or unresolved,
- multiple teams may need coordination.

### S4
Use when:
- delivery is materially failing,
- customer relationship is at risk now,
- payment, trust, or alpha viability is threatened,
- no safe path exists without executive attention.

---

## 4. Functional Escalation Owner Rules

Use the severity band plus the risk type to choose the right escalation partner:
- **COO**: delivery execution, coordination, staffing, operational gaps
- **CRO**: commercial expectation risk, account trust, commitment mismatch
- **CPO**: scope ambiguity, product-fit concern, quality definition mismatch
- **Founder**: critical customer trust, strategic account risk, payment/reputation exposure

If more than one function is involved, COO remains the coordinating owner unless Founder takes over directly.

---

## 5. Minimum Escalation Record

For every S2+ risk, capture:
- customer
- risk summary
- current severity
- current owner
- customer impact
- next milestone impact
- mitigation in progress
- next review time
- who was escalated to

---

## 6. Review Expectations

- **S1**: review in weekly operating review
- **S2**: review at next checkpoint and weekly review until cleared
- **S3**: review daily until reduced to S2 or lower
- **S4**: maintain active follow-up until immediate risk is controlled

Do not downgrade severity without a visible change in risk facts.

---

## 7. Alignment Notes

Use together with:
- `docs/operations/CUSTOMER_RISK_REGISTER_TEMPLATE.md`
- `docs/operations/RISK_REVIEW_CADENCE_TEMPLATE.md`
- `docs/operations/CUSTOMER_STATUS_BOARD_TEMPLATE.md`
- `docs/operations/DELIVERY_CHECKPOINT_AGENDA.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
