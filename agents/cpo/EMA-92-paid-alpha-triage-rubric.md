# Top-Five Paid Alpha Request Triage Rubric

**Issue:** EMA-92  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Purpose

This rubric helps operators classify incoming paid alpha requests quickly and consistently before quoting or routing.

**Use it to answer 4 questions fast:**
1. What request type is this?
2. Is it ready, ambiguous, or blocked?
3. What risk level does it carry?
4. Where should it go next?

---

## 2. The Top Five Request Types

| Type | Bundle | Typical customer ask |
|---|---|---|
| Cold outbound | A1 | “Write first-touch outreach to prospects” |
| Follow-up sequence | A2 | “Write follow-ups for leads who didn’t reply” |
| Sales template pack | A3 | “Create reusable templates for our sales team” |
| Investor outreach | A4 | “Help us email investors / ask for intros” |
| Win-back campaign | A5 | “Write emails to re-engage churned customers” |

---

## 3. Triage Outcomes

| Outcome | Meaning | Next step |
|---|---|---|
| **Ready** | Enough info to quote or route | Quote or move to onboarding |
| **Ambiguous** | Likely in-scope, but needs 1 short clarification | Send first clarification move |
| **Blocked** | Missing critical info or too risky to proceed | Hold until required inputs arrive |

---

## 4. Universal Triage Checks

Before classifying by type, ask:

### 4.1 Readiness checks
- Is the customer asking for a known paid alpha bundle?
- Do we know the objective?
- Do we know the audience?
- Do we know the desired CTA or success action?
- Do we have the minimum bundle-specific inputs?

### 4.2 Ambiguity checks
- Is the customer request understandable but underspecified?
- Could one short question unblock it?
- Is tone/context fuzzy but not fatal?

### 4.3 Risk checks
- Are there unsupported factual claims involved?
- Is this fundraising, compliance-sensitive, or reputation-sensitive?
- Are customer-specific constraints missing but important?

### 4.4 Routing checks
- Should this go to quote now?
- Should it go back for clarification?
- Should ops escalate before quoting?

---

## 5. Triage Rubric by Request Type

## 5.1 Cold Outbound (A1)

### Ready if
- target audience is clear
- offer/product is clear
- CTA is clear
- value proposition exists

### Ambiguous if
- target audience is too broad
- value proposition is vague
- CTA is implied but not stated

### Blocked if
- no audience
- no product/service context
- no objective beyond “write some emails”

### Risk flags
- **Low risk** by default
- **Medium risk** if customer wants strong claims or named proof without sources

### Routing
- Ready → Quote A1
- Ambiguous → Clarify once
- Blocked → Hold

### First clarification move
“Who exactly are these emails for, what are you offering them, and what do you want them to do after reading?”

---

## 5.2 Follow-Up Sequence (A2)

### Ready if
- original outreach email is available
- follow-up goal is clear
- audience/context is known

### Ambiguous if
- original email exists but goal is vague
- no preferred tone for persistence

### Blocked if
- original email is missing
- no context for what the follow-up is following up on

### Risk flags
- **Low risk** normally
- **Medium risk** if follow-ups could feel harassing or brand-damaging

### Routing
- Ready → Quote A2
- Ambiguous → Ask for follow-up goal
- Blocked → Request original email and context

### First clarification move
“Please paste the original outreach email and tell us what you want the recipient to do now, reply, book time, or something else.”

---

## 5.3 Sales Template Pack (A3)

### Ready if
- sales use cases are identified
- product context is clear
- template priorities are clear enough to scope

### Ambiguous if
- they want “templates” but haven’t said for which situations
- tone is unclear

### Blocked if
- no sales context at all
- no clue which templates matter most

### Risk flags
- **Low risk** by default
- **Medium risk** if they need templates in regulated or tightly scripted contexts

### Routing
- Ready → Quote A3
- Ambiguous → Narrow template list
- Blocked → Request sales-stage context

### First clarification move
“What exact sales situations do you want templates for first, for example cold outreach, follow-up, proposal send, or post-meeting?”

---

## 5.4 Investor Outreach (A4)

### Ready if
- company stage is clear
- traction metrics are provided
- round details are provided
- investor profile is defined

### Ambiguous if
- investor target is somewhat broad
- founder story exists but is not crisp

### Blocked if
- no usable metrics
- no raise context
- customer wants investor copy but cannot say what can be claimed

### Risk flags
- **High risk** by default because of factual and reputation sensitivity
- escalate if claims are unsupported

### Routing
- Ready → Quote A4 with factual-risk note
- Ambiguous → Clarify once, then reassess
- Blocked → Hold until metrics/round details provided

### First clarification move
“What exact traction numbers, raise details, and investor target profile can we safely use in the outreach?”

---

## 5.5 Customer Win-Back (A5)

### Ready if
- churn/inactivity context is known
- target segment is defined
- return value proposition exists

### Ambiguous if
- customer wants win-back but has not said whether offers/discounts are allowed
- churn reason is fuzzy but not essential

### Blocked if
- no segment definition
- no reason/value for return
- no context for why users left or what changed

### Risk flags
- **Medium risk** by default because tone can damage trust
- escalate if incentives conflict with customer economics or policy

### Routing
- Ready → Quote A5
- Ambiguous → Clarify churn/offer strategy
- Blocked → Hold until segment and offer context exist

### First clarification move
“Who are you trying to win back first, why did they leave if known, and are we allowed to use a discount or should we lead with product value only?”

---

## 6. Compact Operator Scoring

Use this quick scoring model during triage:

| Dimension | Score 0 | Score 1 | Score 2 |
|---|---|---|---|
| Objective clarity | Missing | Partial | Clear |
| Audience clarity | Missing | Partial | Clear |
| Input completeness | Missing critical input | Some gaps | Enough to proceed |
| Risk grounding | Unsupported risky claims | Some uncertainty | Adequately grounded |

### Interpretation
- **7-8** → Ready
- **4-6** → Ambiguous, clarify once
- **0-3** → Blocked

**Override rule:** Any high factual-risk request with unsupported claims cannot be Ready, even if score is high.

---

## 7. Routing Flags

Operators should attach one or more routing flags:

| Flag | Meaning |
|---|---|
| `quote_ready` | Enough info to price |
| `needs_clarification` | Send one short follow-up |
| `blocked_missing_inputs` | Cannot proceed without more info |
| `high_factual_risk` | Needs extra scrutiny |
| `constraint_sensitive` | Customer constraints materially affect output |
| `ops_escalation` | Human ops lead should review before routing |

---

## 8. Fast Triage Card

```text
1. Identify request type
   A1 outbound / A2 follow-up / A3 templates / A4 investor / A5 win-back

2. Check minimums
   objective + audience + CTA + product context + bundle-specific input

3. Score clarity
   objective / audience / inputs / risk grounding

4. Assign state
   7-8 = Ready
   4-6 = Ambiguous
   0-3 = Blocked

5. Apply overrides
   unsupported investor/factual claims = not Ready
   missing original outreach for follow-up = Blocked
   no segment or return value for win-back = Blocked

6. Route
   Quote now / Clarify once / Hold / Escalate
```

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Operators can classify the five most common paid alpha requests consistently
- [ ] Readiness, ambiguity, and blocked states are explicit
- [ ] Risk and routing flags are operationally usable
- [ ] Each request type has one reusable first clarification move
