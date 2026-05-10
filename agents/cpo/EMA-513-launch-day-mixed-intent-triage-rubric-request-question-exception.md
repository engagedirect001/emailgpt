# Launch-Day Mixed-Intent Triage Rubric for Request, Question, and Exception Emails

**Issue:** EMA-513  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-476-end-to-end-acceptance-test-set-first-10-live-inbound-tasks.md`, `agents/cpo/EMA-481-launch-day-intake-audit-procedure-first-25-inbound-requests.md`, `agents/cpo/EMA-487-launch-day-parse-defect-taxonomy-and-operator-escalation-rules.md`, `agents/cpo/EMA-499-launch-day-human-review-trigger-matrix.md`, `agents/cpo/EMA-507-launch-day-edge-case-review-playbook-ambiguous-attachments-mixed-intent-partial-parses.md`

---

## 1. Purpose

This rubric defines how launch-day operators should triage inbound emails that combine multiple intent types in one thread.

It is designed for mixed emails such as:
- request plus question
- request plus scheduling detail
- request plus exception request
- quote request plus clarification content
- operational ask plus customer-facing or authority-sensitive follow-up

It answers one practical question:

> When one email is trying to do several things at once, what is the primary intent, what must be preserved as secondary context, and how should the thread be routed without losing meaning?

---

## 2. Core Rule

For launch day, mixed-intent emails should be triaged by primary decision need, not by surface order.

Operators should first ask:
1. What decision has to happen first for the thread to move safely?
2. Which other asks are dependent, deferrable, or exception-shaped?
3. Which parts must be preserved so the thread is not falsely simplified?

Do not flatten a mixed-intent thread into one clean-looking request if that hides uncertainty, risk, or follow-up commitments.

---

## 3. Intent Categories

Use these four categories when triaging mixed-intent threads.

| Intent category | Meaning | Typical examples |
|---|---|---|
| Primary work request | the core task or deliverable the sender wants | quote request, build request, audit request, memo request |
| Clarifying question | information request that helps define or bound the work | pricing question, timeline question, “what do you need from us?” |
| Operational follow-up | coordination detail that affects timing or handling but does not redefine the task | scheduling note, attachment mention, availability constraint |
| Exception or escalation ask | request to bend the normal path, bypass a rule, handle a special case, or respond under risk | expedite exception, out-of-scope exception, customer-facing reply, authority-sensitive ask |

---

## 4. Primary Intent Selection Rule

Choose the primary intent using this order of precedence.

### A. Safety or authority exception first
If any part of the thread creates trust, compliance, authority, or reputation exposure, that exception becomes the primary triage decision until resolved.

### B. Quote-readiness blocker second
If the thread is mainly a work request but includes unresolved scoping questions, the primary intent is the clarification or scoping blocker, not the aspirational deliverable.

### C. Core deliverable third
If the request is already sufficiently clear and safe, the primary intent is the main work request.

### D. Secondary coordination last
Scheduling, attachments, and minor logistics remain secondary unless they change risk, scope, or readiness materially.

### Rule of thumb
Primary intent is the part that determines whether the thread can safely move to the next state.

---

## 5. Secondary Intent Preservation Rule

Once the primary intent is selected, operators must preserve all material secondary intents.

A secondary intent is material if it changes any of these:
- scope
- deadline
- deliverable format
- trust or approval boundary
- routing destination
- whether an exception is being requested

### Required preservation behavior
Do not drop secondary intents silently.
Capture them as:
- deferred follow-up
- clarification item
- routing note
- exception flag
- customer-facing approval dependency

---

## 6. Mixed-Intent Triage Outcomes

Every mixed-intent email must resolve to one of these outcomes.

| Outcome | When to use |
|---|---|
| Clarify-first | primary intent cannot move forward until one or more questions are answered |
| Review-first | thread contains exception, risk, or multi-path ambiguity that needs human judgment |
| Quote-ready with preserved follow-ups | core request is ready, and secondary intents are non-blocking but must stay attached |
| Split-and-hold | one thread contains multiple materially different asks that should not move as one unit |
| No-route / reject | the thread is too unstable, unsafe, or malformed to progress |

---

## 7. Trigger-to-Outcome Rubric

| Mixed-intent shape | Primary intent rule | Secondary handling rule | Outcome | Owner |
|---|---|---|---|---|
| Quote request plus “what do you need from us?” | if deliverable is already clear, primary remains work request; otherwise clarification becomes primary | preserve requested-input question as clarification item | clarify-first or quote-ready with preserved follow-ups | product_review |
| Request plus scheduling constraint | primary remains core request unless timing makes the request impossible or materially changes scope | preserve schedule as constraint, not a separate task | quote-ready with preserved follow-ups or clarify-first | product_review |
| Request plus attachment note | if attachment changes meaning, attachment interpretation becomes primary blocker | preserve both body ask and attachment role | clarify-first or review-first | product_review |
| Request plus exception request | exception becomes primary if it changes normal routing, scope, or rule tolerance | preserve underlying work request as held pending decision | review-first | product_review or trust/ops depending on exception |
| Request plus customer-facing reply ask | authority-sensitive reply component becomes primary if customer-facing output could proceed unsafely | preserve operational task separately | review-first | trust_or_compliance_review |
| Question plus tentative request | if no concrete deliverable exists yet, the question/scoping need becomes primary | preserve emerging task hypothesis | clarify-first | product_review |
| Multi-part request with different deliverables | choose the first bounded decision need, not the largest ask | preserve remaining asks as split workstreams | split-and-hold | product_review |
| Request plus pricing plus timeline pressure | if scope is incomplete, clarification remains primary; if scope is clear, preserve pricing/timing as constraints | preserve urgency and commercial sensitivity | clarify-first or review-first if high-value pressure | product_review |
| Request plus out-of-scope or rule-bending ask | exception handling becomes primary | preserve standard-scope component but do not route normally yet | review-first or no-route | product_review, founder only if strategic exception |
| Request plus apology/remediation need | trust-sensitive response need may outrank the delivery ask | preserve delivery request but hold customer-facing side | review-first | trust_or_compliance_review |

---

## 8. How to Separate Primary vs Secondary Intents

### Step 1: Write a one-sentence primary intent
This should describe the next decision the team must make, not every ask in the email.

### Step 2: List secondary intents explicitly
Use short labels such as:
- pricing question
- scheduling constraint
- attachment dependency
- exception request
- customer-facing approval need

### Step 3: Mark each secondary intent as blocking or non-blocking
- **blocking** means the thread cannot safely progress without addressing it
- **non-blocking** means it can stay attached without changing the immediate path

### Step 4: Choose the routing ceiling from the primary intent, then adjust for secondary risk
If a secondary intent raises trust or authority risk, it can force review even when the primary work request seems clean.

---

## 9. Clarify vs Review vs Split vs Route

### Clarify-first when
- the main work request is plausible but not yet bounded
- question content reveals missing scope, outcome, or dependencies
- the thread mixes a request with information gaps that can be resolved directly

### Review-first when
- an exception is being requested
- a secondary intent creates trust, compliance, authority, or reputation exposure
- multiple plausible routing paths exist with meaningful downside
- high-value or high-pressure context increases the cost of being wrong

### Split-and-hold when
- one email contains several deliverables that should not share one readiness judgment
- one part is quote-ready while another part is clarification-first or risky
- one part is operational while another part is strategic or customer-facing

### Route with preserved follow-ups when
- the primary work request is clear and safe
- the secondary intents do not change the routing ceiling
- every material follow-up is logged and preserved

### No-route when
- the operator cannot determine a truthful primary intent
- the mixed thread is too unstable to clarify cleanly
- the safest next step is to stop rather than invent structure

---

## 10. Common Failure Modes to Avoid

Do not:
- collapse a request, question, and exception into one optimistic quote-ready task
- answer a secondary question in a way that implies approval or promise authority
- drop scheduling, pricing, or attachment caveats because the main request looks plausible
- treat a customer-facing reply ask as ordinary operational follow-up
- preserve only the loudest ask and lose the blocking one

Common matching defect tags:
- `multi_task_collapse`
- `ambiguity_hidden`
- `clarification_missed`
- `authority_boundary_missing`
- `overconfident_handoff`
- `risk_not_flagged`

---

## 11. Quick Operator Flow

1. Identify all intent fragments in the email.
2. Classify each as request, question, operational follow-up, or exception.
3. Choose the primary intent using the precedence rule.
4. Preserve all material secondary intents.
5. Mark each secondary intent as blocking or non-blocking.
6. Choose one outcome: clarify-first, review-first, quote-ready with preserved follow-ups, split-and-hold, or no-route.
7. Log the routing ceiling and any review owner.
8. If mixed-intent patterns repeat, escalate as a launch-control issue.

---

## 12. Recommended Compact Triage Log Schema

| Field | Description |
|---|---|
| Request # | launch-day sequence |
| Primary intent | one-sentence main decision need |
| Secondary intents | short list |
| Blocking secondary intents | yes / no + labels |
| Mixed-intent shape | request+question / request+exception / request+scheduling / etc. |
| Outcome | clarify-first / review-first / quote-ready w follow-ups / split-and-hold / no-route |
| Review owner | if any |
| Routing ceiling | quote / clarification / internal review / do not route |
| Notes preserved | yes / no |

---

## 13. Example Mixed-Intent Cases

### A. Quote request plus clarification
"Need a pricing memo for agent inbox triage, and what inputs do you need from us?"
- primary intent: determine if the request is scoped enough to quote
- secondary intent: requested input list
- likely outcome: clarify-first unless scope is already concrete

### B. Request plus scheduling
"Can you build an inbox taxonomy, and can we review it Tuesday afternoon?"
- primary intent: inbox taxonomy request
- secondary intent: review scheduling constraint
- likely outcome: quote-ready with preserved follow-up if the deliverable is clear

### C. Request plus exception
"We need a routing audit, but can you skip the usual intake questions because this is urgent?"
- primary intent: exception request because it changes the normal path
- secondary intent: routing audit request
- likely outcome: review-first

### D. Request plus customer-facing ask
"Please analyze this thread and draft a reply we can send to the customer today."
- primary intent: authority-sensitive reply decision
- secondary intent: analysis request
- likely outcome: review-first

### E. Mixed bundle
"We need domain setup, pricing guidance, and a recommendation on whether to use a partner."
- primary intent: determine first bounded workstream and routing ceiling
- secondary intents: pricing and partner-path questions
- likely outcome: split-and-hold or clarify-first

---

## 14. Links to Other Launch-Day Controls

### With the edge-case playbook
Use this rubric specifically for mixed-intent threads inside the broader edge-case class.

### With the human-review trigger matrix
Escalate when mixed intent also creates:
- multiple materially different asks
- clarification vs quote dispute
- unusual routing destination
- authority boundary uncertainty
- high-value exception handling pressure

### With the intake audit procedure
Audit whether the chosen primary intent was correct and whether secondary intents were preserved rather than hidden.

### With the defect taxonomy
Use defect tags when the workflow collapses mixed threads incorrectly or hides the blocking sub-ask.

---

## 15. Acceptance Criteria

- [ ] The rubric covers emails that combine quote request plus clarification, attachments plus scheduling, and request plus exception path
- [ ] The rubric defines how to separate primary intent from secondary follow-up without losing context
- [ ] The rubric aligns with the intake audit, edge-case playbook, and human-review trigger matrix
- [ ] The rubric is practical for operator use under live traffic
- [ ] The team can classify and route mixed-intent inbound emails consistently instead of improvising per thread

---

## 16. Bottom Line

Mixed-intent inbound emails are not just messy copies of normal requests.
They are routing problems with hidden structure.

This rubric gives operators a disciplined way to handle them:
- choose the right primary decision
- preserve the secondary asks that matter
- escalate exceptions before they become silent risk
- and keep the thread truthful instead of artificially simple.