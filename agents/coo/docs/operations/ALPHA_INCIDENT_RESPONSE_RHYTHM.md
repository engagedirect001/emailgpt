# Alpha Incident Response Rhythm

**Document ID:** EMA-281  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give the team a lightweight incident-response rhythm for gateway outages and customer-impacting degradation during alpha

---

## 1. Operating Rule

For alpha, treat repeated short outages and customer-impacting degradation as operating incidents the same day.

Do not wait for a full postmortem process before restoring service and updating affected customers.

---

## 2. Detection Triggers

Open the incident rhythm when any of these happen:
- gateway outage blocks message flow or core customer path
- restart/recovery loop repeats
- customer-facing latency or failure materially degrades service
- paid alpha delivery is blocked by unavailable system behavior
- multiple customers or one high-priority customer are impacted

If detection is uncertain, open the incident rhythm anyway and downgrade later.

---

## 3. Owner-on-Call Behavior

### Primary owner
- **COO** owns incident coordination and customer impact tracking

### Functional owner path
- **CTO / engineering** owns technical diagnosis and restore action
- **COO** owns status rhythm, workaround tracking, and escalation
- **Founder** joins if trust, payment, or launch-critical customer impact rises

### First 15 minutes
- confirm incident exists
- name coordinator
- name technical owner
- identify affected customer path
- set next internal checkpoint time

---

## 4. Customer-Facing Checkpoints

### First customer-impact checkpoint
Send or prepare a customer update when:
- outage or degradation affects active paid alpha work
- timing or delivery confidence changes materially
- recovery will not be immediate

### Update rhythm
- first checkpoint: as soon as material impact is clear
- next checkpoint: every 30 to 60 minutes while impact remains active
- closeout checkpoint: when service is confirmed restored or workaround is in place

### Minimum customer update content
- what is affected
- what the team is doing now
- next expected update time
- whether delivery timing is at risk

Do not go silent during a customer-impacting incident.

---

## 5. Workaround Paths

If the gateway is unstable, choose the safest temporary path:
- pause non-critical sends
- prioritize active paid alpha customer work only
- switch to manual tracking and communication where possible
- defer lower-priority tasks until service stabilizes
- route urgent decision/risk items through COO directly

Use workaround mode only if it is safer than pushing through unstable behavior.

---

## 6. Recovery Confirmation

Do not declare recovery based only on one successful restart.

Recovery is confirmed when:
- the technical owner says the service path is back
- the blocked customer path is tested once end-to-end
- no repeat outage occurs in the immediate watch window
- affected customer updates are sent if timing changed

If the issue repeats shortly after recovery, reopen the incident immediately.

---

## 7. Incident Rhythm Cadence

### Open incident
- set checkpoint cadence immediately
- keep a short incident note live

### While active
At each checkpoint confirm:
- current system status
- affected customers
- workaround status
- next technical action
- next customer update time
- whether escalation level changed

### Close incident
Before closing:
- confirm restore or workaround stability
- confirm customer communication is complete
- record next follow-up if residual risk remains

---

## 8. Escalation Rules

Escalate immediately if:
- outage repeats after restart
- paid alpha delivery is blocked without workaround
- customer trust risk turns Red
- multiple customers are affected
- payment or critical routing path is impacted
- no credible restore path exists in the next checkpoint window

Default path:
- CTO for technical restore
- COO for ops coordination
- Founder for trust, payment, or strategic customer risk

---

## 9. Post-Incident Note

After each incident, record:
- date/time opened
- trigger
- affected customer path
- owner(s)
- workaround used
- recovery time
- customer impact
- follow-up action to reduce recurrence

Keep this short and operational, not a heavy postmortem.

---

## 10. Source Alignment

Built from:
- recent gateway restart pattern
- `docs/operations/PAID_ALPHA_SUPPORT_ESCALATION_RUNBOOK.md`
- `docs/operations/CUSTOMER_SUPPORT_PLAYBOOK.md`
- `docs/operations/CUSTOMER_BLOCKER_ESCALATION_MATRIX.md`
- `docs/operations/CUSTOMER_RISK_ESCALATION_MATRIX.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
