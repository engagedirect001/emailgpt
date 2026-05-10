# Launch Week Quality Review Queue Policy

**Document ID:** EMA-427  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Define how the first paid-alpha review queue should prioritize, sample, and escalate work for quality control during launch week

---

## 1. Queue Ordering

Prioritize review in this order:
1. high-risk customer or founder-visible tasks
2. first-seen workflow types or new automation paths
3. tasks with exceptions, retries, or operator uncertainty
4. routine low-risk tasks with no anomaly signals

When in doubt, sort toward customer trust risk, not throughput.

---

## 2. Batch Review Cadence

Use short review batches during launch week:
- every 15 minutes during active launch windows
- every 30 minutes once the path is stable
- immediate ad hoc review if error rate or uncertainty spikes

Each batch should answer:
- what changed
- what looks risky
- whether sampling rate should increase

---

## 3. Manual Spot-Check Criteria

Spot-check manually when:
- a workflow type is new or recently changed
- the task touched a sensitive customer path
- the system showed retries, delay, or inconsistent output
- the operator feels uncertain about the result
- a similar task recently failed

For launch week, bias toward extra spot-checks on new patterns.

---

## 4. Escalation Rule

Escalate to the quality/ops lead immediately if:
- multiple tasks show the same quality defect
- the queue reveals a pattern that could affect trust
- a spot-check suggests the automation result may be wrong but not obviously failing

Escalate to Founder when the defect changes launch risk, customer trust, or the go/no-go posture.

---

## 5. Operator Rule

Launch-week quality review is not a passive queue. It is an active control surface. Increase scrutiny when novelty or uncertainty rises, and relax only after stable evidence.

---

## 6. Source Alignment

Built from:
- `docs/operations/ALPHA_EXCEPTION_QUEUE_PLAYBOOK.md`
- `docs/operations/RISK_REVIEW_CADENCE_TEMPLATE.md`
- `docs/operations/INBOUND_LAUNCH_HOUR_CHECKLIST.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
