# Paid Alpha Incident Command Flow

**Document ID:** EMA-422  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Define the incident command flow for launch-week exceptions during live inbound operations

---

## 1. When To Enter Incident Command

Enter incident command when live inbound tasks:
- fail repeatedly
- route incorrectly
- create safety or quality concerns
- threaten customer trust or launch credibility

The first responder opens the incident, but COO becomes the operational incident lead unless explicitly reassigned.

---

## 2. Severity Owners

| Severity | Example | Command Owner | Supporting Owners |
|---|---|---|---|
| Sev 1 | lost tasks, wrong customer outcome, safety risk | COO | CTO, Founder, functional owner |
| Sev 2 | repeated routing failure, processing instability, major delay | COO | CTO, CRO or CPO as needed |
| Sev 3 | contained single-path exception, manual workaround available | COO | relevant functional owner |

CTO owns technical diagnosis. COO owns operating rhythm, containment, and decision clarity.

---

## 3. Command Flow

1. declare severity
2. assign command owner
3. preserve raw evidence and current customer impact
4. decide contain, pause, rollback, or continue under watch
5. assign one owner per action
6. set the next update time immediately

---

## 4. Communication Cadence

- **Sev 1**: updates every 5 to 10 minutes until stable
- **Sev 2**: updates every 15 minutes until contained
- **Sev 3**: updates each review cycle or at the next meaningful change

Each update should state:
- current severity
- known impact
- containment status
- next owner action
- next update time

---

## 5. Stop-Ship Triggers

Stop or pause launch progression if:
- task loss cannot be ruled out
- customer-facing misroutes are happening
- safety or quality failure is live and uncontained
- the team cannot explain system state confidently
- repeated exceptions show the launch path is unstable

Prefer controlled stop-ship over silent degradation.

---

## 6. Operator Rule

During launch week, incident command is about forcing clarity fast. One owner, one severity, one next update time.

---

## 7. Source Alignment

Built from:
- `docs/operations/INBOUND_FIRST_50_TASKS_EXCEPTION_TRIAGE_LADDER.md`
- `docs/operations/ALPHA_INCIDENT_RESPONSE_RHYTHM.md`
- `docs/operations/PAID_ALPHA_SUPPORT_ESCALATION_RUNBOOK.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
