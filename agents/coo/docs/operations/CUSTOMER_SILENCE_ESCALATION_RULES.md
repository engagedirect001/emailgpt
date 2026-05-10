# Manual Alpha Customer Silence-Escalation Rules

**Document ID:** EMA-149  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-03  
**Purpose:** Define when customer silence becomes an operational risk and what the team should do next

---

## 1. Goal

These rules apply when a customer stops responding during manual alpha operations.

They tell the team:
- how long to wait by stage,
- what follow-up to send,
- who owns the escalation,
- when to pause, escalate, or close the thread.

Use with:
- `docs/operations/CUSTOMER_CHECKPOINT_CADENCE.md`
- `docs/operations/CUSTOMER_STATUS_UPDATE_TEMPLATES.md`
- `docs/operations/FIRST_CUSTOMER_DAILY_OPS_RUNBOOK.md`
- `docs/operations/FIRST_CUSTOMER_EXCEPTION_LOG.md`

---

## 2. Core Rule

Customer silence is not neutral if it blocks activation, delivery, or closeout.

Once silence crosses the threshold for the stage, the team must:
1. send the next follow-up,
2. log the issue if material,
3. assign an owner,
4. decide whether to continue waiting, escalate, or close.

---

## 3. Silence Thresholds by Stage

### 3.1 Pre-Kickoff / Activation Stage

**Use when:** customer has paid or agreed to launch, but activation needs missing input or confirmation.

- Threshold 1: **1 business day** without required reply → send follow-up
- Threshold 2: **2 business days** without reply → escalate to CRO
- Threshold 3: **3 business days** without reply → mark as at-risk activation and escalate to COO

**Default next action:** ask for the missing item with a clear deadline.

**Closeout rule:** do not close the account, but pause activation until customer re-engages.

---

### 3.2 Active Work Stage

**Use when:** task is in progress and customer input or approval is needed to proceed.

- Threshold 1: **same business day** if input is blocking immediate progress → send follow-up
- Threshold 2: **1 business day** without reply → mark as active exception
- Threshold 3: **2 business days** without reply → escalate to CRO + COO

**Default next action:** send direct “we need this to continue” message.

**Closeout rule:** keep task paused, do not force completion unless policy explicitly allows it.

---

### 3.3 Blocker Resolution Stage

**Use when:** there is already an active blocker and customer input is needed to clear it.

- Threshold 1: **same day** follow-up if blocker is urgent
- Threshold 2: **1 business day** without reply → escalate to CRO
- Threshold 3: **2 business days** without reply → escalate to COO and set risk to red

**Default next action:** send a shorter, higher-clarity follow-up with explicit impact.

**Closeout rule:** keep exception open until resolved or explicitly paused.

---

### 3.4 Delivery Ready / Review Stage

**Use when:** deliverable is ready and customer has not responded.

- Threshold 1: **1 business day** → send review reminder
- Threshold 2: **3 business days** → send second reminder
- Threshold 3: **5 business days** → escalate to CRO for high-touch follow-up

**Default next action:** remind customer the output is ready and ask if anything needs clarification.

**Closeout rule:** if no response after the final reminder and no risk flags exist, close per manual alpha policy and note it in the board/log.

---

### 3.5 Post-Delivery / Closeout Stage

**Use when:** task is functionally complete, and you are waiting on acknowledgment or next-step interest.

- Threshold 1: **2 business days** → send polite follow-up
- Threshold 2: **5 business days** → send final closeout note

**Default next action:** move from active delivery to closeout follow-up.

**Closeout rule:** close the thread after final note unless there is open financial, quality, or support risk.

---

## 4. Escalation Ownership

| Situation | Owner |
|----------|-------|
| Customer communication follow-up | CRO |
| Activation or delivery pause | COO |
| Product/routing dependency tied to silence | CPO |
| Strategic or sensitive account | Founder + CRO/COO |

---

## 5. Required Follow-Up Behavior

Every silence follow-up should include:
- what is needed,
- why it matters,
- what happens if no reply comes,
- when the next checkpoint will occur.

Do not send vague “just checking in” messages when operational progress is blocked.

---

## 6. Escalation Triggers

Escalate earlier than the default threshold when:
- the customer is strategic,
- the task is time-sensitive,
- financial risk exists,
- customer trust is already fragile,
- the silence is causing a missed promise.

---

## 7. Practical Decision Rules

### Keep Waiting When
- no hard dependency exists,
- the customer is still within the first threshold,
- no timing promise is threatened.

### Escalate When
- silence blocks progress,
- a due milestone will be missed,
- trust or revenue is at risk,
- repeated reminders have failed.

### Pause When
- work cannot continue safely,
- customer input is required for scope or approval,
- payment/quality issues make continuation risky.

### Close When
- deliverable is complete,
- follow-up sequence is exhausted,
- no unresolved exception remains,
- policy supports closure.

---

## 8. Logging Requirements

When silence becomes material:
- [ ] open or update exception log row
- [ ] update board risk level
- [ ] assign owner
- [ ] set next action due
- [ ] note closeout or escalation trigger

---

## 9. Recommended Follow-Up Sequence

### For activation or delivery blockers
1. first operational follow-up
2. second follow-up with explicit impact
3. escalation notice internally
4. pause / at-risk state if still silent

### For review / closeout silence
1. reminder
2. second reminder
3. final note / closeout

---

## 10. Alignment Notes

These rules are designed to complement:
- status update templates,
- daily ops runbook,
- handoff board,
- exception log,
- checkpoint cadence.

---

*Document Version: 1.0*  
*Last Updated: 2026-05-03*
