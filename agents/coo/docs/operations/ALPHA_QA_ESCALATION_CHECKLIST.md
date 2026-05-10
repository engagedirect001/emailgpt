# Alpha QA and Escalation Operations Checklist

**Document ID:** EMA-255  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give paid alpha operators the smallest workable QA control loop for this week

---

## 1. Operating Rule

For paid alpha, **every customer-facing output gets manual QA before send**.

Do not send if any critical check fails or if ownership of the exception is unclear.

---

## 2. Pre-Send Checks

Before any customer-facing output is sent:
- [ ] correct customer and task context confirmed
- [ ] output matches the requested format or deliverable
- [ ] response is complete, not obviously partial or broken
- [ ] sensitive or risky action is consistent with current instructions
- [ ] no unresolved blocker or missing input is hidden in the output
- [ ] timeline, promise, and next step are accurate
- [ ] reviewer name and timestamp recorded

If any item fails, hold send and move to rework or escalation.

---

## 3. Trigger Manual Review Immediately When

Manual review is mandatory if any of the below is true:
- first deliverable for a paid alpha customer
- customer-facing output affects pricing, scope, timing, or trust
- output looks incomplete, inconsistent, or off-brief
- complaint, revision request, or confusion already exists
- this is rework after a prior fail
- this is a sensitive or high-stakes task

For paid alpha this week, default to review-all, not sample-only.

---

## 4. Rework and Escalation Path

### Rework
Use rework when the issue is fixable without cross-functional decision:
1. hold the send
2. name the defect clearly
3. assign owner for correction
4. rerun QA before send

### Escalate
Escalate instead of simple rework when:
- this is the 3rd failure on the same task
- quality issue affects trust, pricing, scope, or commitment
- root cause is unclear
- deadline is at risk
- reviewer and operator disagree on whether send is safe

### Escalation owner path
- **COO**: delivery execution, process, coordination failure
- **CPO**: quality bar, scope, or output-definition ambiguity
- **CRO**: pricing, promise, or customer expectation risk
- **Founder**: critical trust, payment, or top-severity customer risk

---

## 5. Customer-Facing Delay or Revision Handling

If QA blocks or rework delays the send:
- inform the customer the same business day if timing changes materially
- state that the team is reviewing for accuracy/quality
- give the next update time
- avoid sending low-confidence work just to stay fast

If revision is needed after send:
- acknowledge clearly
- state what is being corrected
- give owner and expected timing
- route to escalation if confidence or trust is weakening

---

## 6. Daily QA Metrics to Watch

Track daily for paid alpha:
- number of outputs reviewed
- number held before send
- number requiring rework
- number escalated
- repeat failures on the same task/customer
- same-day customer revision requests
- outputs sent without review, target should be zero

If rework or escalation count trends up, review root cause in daily ops.

---

## 7. Daily QA Review Cadence

**Frequency:** Daily  
**Owner:** COO  
**Length:** 10 to 15 minutes

Review:
- what failed QA yesterday
- what was reworked successfully
- what is still blocked
- whether any customer trust risk is rising
- whether reviewer capacity is enough for current paid alpha load

---

## 8. Go / No-Go QA Rule

### Go
Send only if:
- pre-send checks pass,
- reviewer approves,
- no unresolved trust or scope risk remains.

### No-Go
Do not send if:
- output is incomplete,
- facts, scope, timing, or pricing look wrong,
- rework is still pending,
- escalation is active and unresolved.

---

## 9. Source Alignment

Built from:
- `/root/emailgpt-openclaw/docs/quality-verification.md`
- current paid alpha launch and customer-risk operations artifacts

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
