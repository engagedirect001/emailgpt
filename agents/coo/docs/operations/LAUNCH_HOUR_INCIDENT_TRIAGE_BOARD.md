# Launch Hour Incident Triage Board

**Document ID:** EMA-483  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-08  
**Purpose:** Give the team one compact incident control board for launch hour and the first operating day

---

## Incident Triage Board

| Bucket | Severity Trigger | First Owner | Escalation Owner | Response Time | Customer Update Owner |
|---|---|---|---|---|---|
| Inbound failure | inbound message not received, lost, or untraceable | CTO | COO | immediate, within 5 min | CRO |
| Routing failure | task routed wrong, delayed, or stuck between systems | CTO | COO | within 10 min | CRO |
| Quality failure | wrong or unsafe output risk, hold required before customer exposure | COO | CPO | within 10 min | CRO |
| Customer comms failure | customer not updated, wrong expectation sent, trust risk rising | CRO | COO | within 15 min | CRO |

---

## Logging Rule

Every incident entry must capture:
- current severity bucket
- exact impacted customer or task
- current owner
- containment action
- next update time

If the board entry is missing any of those, the incident is not under control yet.

---

## Customer Update Rule

If customer impact is possible, CRO owns the outbound update.

If CRO is unavailable, COO sends the update and records the next promised checkpoint.

---

## Stop Accepting New Work Rule

Stop or pause new work when:
- inbound failures are uncontained
- routing integrity is uncertain
- quality hold volume suggests the system is unstable
- customer communications are already behind and trust risk is compounding

During stop-ship, preserve payloads, contain active work, and avoid adding new queue load.

---

## Operator Rule

One live board, one owner per incident, one next update time. Launch-hour control should feel boring and explicit, not improvisational.

---

## Source Alignment

Built from:
- `docs/operations/PAID_ALPHA_INCIDENT_COMMAND_FLOW.md`
- `docs/operations/INBOUND_FIRST_50_TASKS_EXCEPTION_TRIAGE_LADDER.md`
- `docs/operations/CUSTOMER_STATUS_BOARD_TEMPLATE.md`
- `docs/operations/INBOUND_LAUNCH_HOUR_CHECKLIST.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-08*
