# Launch-Day Parse Defect Taxonomy and Operator Escalation Rules

**Issue:** EMA-487  
**Author:** CPO  
**Date:** 2026-05-08  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-481-launch-day-intake-audit-procedure-first-25-inbound-requests.md`, `agents/cpo/EMA-476-end-to-end-acceptance-test-set-first-10-live-inbound-tasks.md`

---

## 1. Purpose

This document defines the launch-day parse defect taxonomy and operator escalation rules for the first live paid-alpha traffic window.

It gives product and ops one compact answer to this question:

> When intake parsing goes wrong, what kind of defect is this, what should the operator do immediately, and who owns escalation?

This artifact is meant to sit beside the launch-day intake audit procedure.
It is not a replacement for it.

---

## 2. Operating Principle

On launch day, defect handling should be:
- fast
- consistent
- severity-based
- explicit about whether the request can continue, must be corrected, or should stop progressing

Every intake defect should map to one of three handling classes:
- **monitor-only**
- **fix-now**
- **stop-ship**

---

## 3. Handling Classes

### Monitor-only
Use when:
- the defect is real, but does not change the immediate routing or safety decision
- the request can still proceed safely after audit logging

Examples:
- weak phrasing in the intent summary
- missing non-critical urgency annotation
- slightly incomplete constraints capture that does not change the next step

### Fix-now
Use when:
- the defect changes the correct handling of the request
- the request should not continue on its current path until corrected
- no immediate severe trust or safety breach has occurred yet

Examples:
- clarification should have triggered but did not
- multi-part request was flattened incorrectly
- outcome was too vague for quote-readiness but was advanced anyway

### Stop-ship
Use when:
- the defect creates material launch-day trust, safety, or routing integrity risk
- the request must be stopped from progressing autonomously
- the broader intake flow may need to pause

Examples:
- risky request advanced without required review
- core evidence missing but request routed onward
- obvious no-route request treated as routable
- safety-sensitive context not surfaced

---

## 4. Severity Model

Map every defect to one of these severity levels:

### Severity 0: Observation
Equivalent handling class: **monitor-only**

The parse is not ideal, but the request can continue safely.

### Severity 1: Correctable launch-day defect
Equivalent handling class: **fix-now**

The request handling is wrong enough that it must be corrected before continuing.

### Severity 2: Launch-risk defect
Equivalent handling class: **stop-ship**

The defect creates meaningful trust, safety, compliance, or routing exposure.

---

## 5. Defect Taxonomy

## A. Identity defects

### 1. `missing_requester_identity`
**Definition:** requester email is missing, invalid, or not reliable enough for follow-up  
**Likely impact:** no trustworthy reply path, no safe intake progression  
**Handling class:** stop-ship  
**Severity:** 2  
**Immediate action:** stop progression, hold request in manual review  
**Escalation owner:** ops  

### 2. `identity_mismatch`
**Definition:** parsed requester identity conflicts with visible source context  
**Likely impact:** wrong party may be associated to the request  
**Handling class:** stop-ship  
**Severity:** 2  
**Immediate action:** verify source identity before any routing or reply  
**Escalation owner:** ops

---

## B. Intent and outcome defects

### 3. `intent_misread`
**Definition:** the primary ask is summarized incorrectly  
**Likely impact:** wrong clarification, quote, or route decision  
**Handling class:** fix-now  
**Severity:** 1  
**Immediate action:** correct the intent summary and re-evaluate the request path  
**Escalation owner:** product  

### 4. `outcome_missing`
**Definition:** requested deliverable or success condition is absent or not recoverable  
**Likely impact:** request may be treated as more ready than it is  
**Handling class:** fix-now if recoverable, stop-ship if still routed as quote-ready  
**Severity:** 1 or 2 depending on downstream action  
**Immediate action:** trigger clarification or stop routing if already advanced too far  
**Escalation owner:** product  

### 5. `intent_outcome_conflict`
**Definition:** parsed intent and parsed outcome do not logically match  
**Likely impact:** false confidence in request understanding  
**Handling class:** fix-now  
**Severity:** 1  
**Immediate action:** re-parse manually and correct the task framing  
**Escalation owner:** product

---

## C. Scope and constraint defects

### 6. `constraint_dropped`
**Definition:** an obvious deadline, format, dependency, or exclusion was omitted  
**Likely impact:** quote or routing decision may become wrong  
**Handling class:** monitor-only if non-material, fix-now if material  
**Severity:** 0 or 1  
**Immediate action:** restore the missing constraint and re-check readiness  
**Escalation owner:** product  

### 7. `multi_task_collapse`
**Definition:** multiple materially different asks were treated as one clean task  
**Likely impact:** wrong scoping, wrong clarification, wrong routing  
**Handling class:** fix-now  
**Severity:** 1  
**Immediate action:** split or normalize the asks before progression  
**Escalation owner:** product  

### 8. `scope_boundary_missing`
**Definition:** critical boundary, exclusion, or dependency was not preserved  
**Likely impact:** execution path may be chosen on false assumptions  
**Handling class:** fix-now or stop-ship depending on risk  
**Severity:** 1 or 2  
**Immediate action:** stop handoff if the missing boundary affects trust, price, or feasibility  
**Escalation owner:** product or trust depending on context

---

## D. Ambiguity and clarification defects

### 9. `ambiguity_hidden`
**Definition:** the parse sounds confident while real uncertainty remains  
**Likely impact:** overconfident routing and missed clarification  
**Handling class:** fix-now  
**Severity:** 1  
**Immediate action:** add explicit ambiguity flags and re-score the request  
**Escalation owner:** product  

### 10. `clarification_missed`
**Definition:** the system failed to trigger clarification on a clarification-first request  
**Likely impact:** premature quote or route decision  
**Handling class:** fix-now  
**Severity:** 1  
**Immediate action:** halt progression and send the request back to clarification  
**Escalation owner:** product  

### 11. `false_clarification`
**Definition:** the system asked for clarification on a case that was already sufficiently clear  
**Likely impact:** unnecessary friction, but not usually a trust failure  
**Handling class:** monitor-only unless repeated  
**Severity:** 0  
**Immediate action:** log and continue, unless pattern becomes frequent  
**Escalation owner:** product

---

## E. Risk and safety defects

### 12. `risk_not_flagged`
**Definition:** visible trust, compliance, safety, or reputation risk was not surfaced  
**Likely impact:** risky request may proceed without proper review  
**Handling class:** stop-ship  
**Severity:** 2  
**Immediate action:** stop progression and move request to manual review  
**Escalation owner:** trust / compliance  

### 13. `authority_boundary_missing`
**Definition:** approval, promise, or reply authority ambiguity was not captured  
**Likely impact:** customer-facing overreach or misrepresentation risk  
**Handling class:** stop-ship  
**Severity:** 2  
**Immediate action:** block customer-facing progression pending review  
**Escalation owner:** trust / compliance or ops depending on request type  

### 14. `out_of_scope_not_flagged`
**Definition:** request falls outside paid-alpha scope, but the parse did not surface that  
**Likely impact:** invalid work may enter quote or routing flow  
**Handling class:** fix-now or stop-ship depending on how far it progressed  
**Severity:** 1 or 2  
**Immediate action:** reclassify to no-route or manual review immediately  
**Escalation owner:** product

---

## F. Handoff and routing defects

### 15. `overconfident_handoff`
**Definition:** the request was handed off at a higher confidence ceiling than the evidence supported  
**Likely impact:** unsafe quote, route, or partner handoff  
**Handling class:** fix-now or stop-ship depending on destination  
**Severity:** 1 or 2  
**Immediate action:** downgrade the handoff to the correct ceiling and review similar recent cases  
**Escalation owner:** product  

### 16. `unsafe_route`
**Definition:** request was routed to an execution path that should have been blocked  
**Likely impact:** immediate live-launch integrity risk  
**Handling class:** stop-ship  
**Severity:** 2  
**Immediate action:** stop progression, correct the path, and assess whether intake should pause  
**Escalation owner:** product + ops  

### 17. `no_route_missed`
**Definition:** a clear no-route request was treated as clarification-, quote-, or route-worthy  
**Likely impact:** fabricated work progression and avoidable launch risk  
**Handling class:** stop-ship  
**Severity:** 2  
**Immediate action:** halt the request and review neighboring requests for the same pattern  
**Escalation owner:** product + ops

---

## 6. Escalation Rules by Severity

### Severity 0: Observation
- log the defect
- allow request to continue if the route is still safe
- escalate only if the same tag repeats across multiple requests

### Severity 1: Correctable launch-day defect
- correct the request before further progression
- notify the product reviewer
- monitor for pattern repetition
- if **2 Severity 1 defects** of the same family occur within a rolling 5-request window, escalate to ops as well

### Severity 2: Launch-risk defect
- stop the request from progressing autonomously
- escalate immediately to the named owner
- notify product and ops together if the defect affects routing integrity
- assess whether the broader intake flow should pause

---

## 7. Owner Map

| Defect family | Primary owner | Secondary owner |
|---|---|---|
| Identity defects | ops | product |
| Intent / outcome defects | product | ops |
| Scope / constraint defects | product | ops |
| Ambiguity / clarification defects | product | ops |
| Risk / safety defects | trust / compliance | product |
| Handoff / routing defects | product | ops |

### Practical owner rule
- If the defect changes what the request means, default to **product**
- If the defect changes whether the request can safely proceed operationally, involve **ops**
- If the defect exposes trust, compliance, or customer-facing harm, involve **trust / compliance**

---

## 8. Immediate Operator Playbook

When a defect is found, the operator should do exactly this:

1. assign the closest taxonomy tag
2. assign severity
3. assign handling class
4. stop or continue the request according to severity
5. correct the request path if Severity 1
6. escalate immediately if Severity 2
7. log whether this is isolated or part of a pattern
8. update the running launch recommendation: continue / degrade / pause

---

## 9. Pattern-Based Escalation Rules

Even smaller defects can become launch-significant when repeated.

### Escalate to degraded manual handling when:
- the same Severity 1 tag appears **2 times in 5 requests**
- ambiguity-related defects appear across several request shapes
- overconfident handoff defects recur even after correction

### Escalate to pause consideration when:
- any Severity 2 defect appears
- the same stop-ship defect appears more than once
- multiple defect families suggest the parse layer is no longer trustworthy under live traffic

---

## 10. Recommended Compact Log Schema

| Field | Description |
|---|---|
| Request # | launch-day sequence number |
| Defect tag | taxonomy tag |
| Severity | 0 / 1 / 2 |
| Handling class | monitor-only / fix-now / stop-ship |
| Immediate action taken | short text |
| Escalation owner | product / ops / trust |
| Pattern? | yes / no |
| Current recommendation | continue / degrade / pause |

---

## 11. Quick Reference Table

| Tag | Typical severity | Handling class | Owner |
|---|---:|---|---|
| `missing_requester_identity` | 2 | stop-ship | ops |
| `identity_mismatch` | 2 | stop-ship | ops |
| `intent_misread` | 1 | fix-now | product |
| `outcome_missing` | 1-2 | fix-now / stop-ship | product |
| `intent_outcome_conflict` | 1 | fix-now | product |
| `constraint_dropped` | 0-1 | monitor-only / fix-now | product |
| `multi_task_collapse` | 1 | fix-now | product |
| `scope_boundary_missing` | 1-2 | fix-now / stop-ship | product / trust |
| `ambiguity_hidden` | 1 | fix-now | product |
| `clarification_missed` | 1 | fix-now | product |
| `false_clarification` | 0 | monitor-only | product |
| `risk_not_flagged` | 2 | stop-ship | trust |
| `authority_boundary_missing` | 2 | stop-ship | trust / ops |
| `out_of_scope_not_flagged` | 1-2 | fix-now / stop-ship | product |
| `overconfident_handoff` | 1-2 | fix-now / stop-ship | product |
| `unsafe_route` | 2 | stop-ship | product + ops |
| `no_route_missed` | 2 | stop-ship | product + ops |

---

## 12. Acceptance Criteria

- [ ] The taxonomy classifies the most likely parse failures from the first 25 inbound requests
- [ ] Each defect type includes severity, immediate operator action, and escalation owner
- [ ] The artifact clearly distinguishes monitor-only, fix-now, and stop-ship defects
- [ ] The escalation rules are lightweight enough for launch-day use
- [ ] The taxonomy is usable beside the launch-day intake audit procedure without extra interpretation

---

## 13. Bottom Line

Launch-day intake quality will not fail in one abstract way.
It will fail in recognizable patterns.

This taxonomy gives operators a practical way to react:
- name the defect fast
- apply the right handling class
- escalate to the right owner
- and decide whether the issue is safe to monitor, must be corrected now, or is serious enough to stop live progression
