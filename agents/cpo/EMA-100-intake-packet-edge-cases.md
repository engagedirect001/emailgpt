# Canonical Intake Packet Examples with Routing and Quote Edge Cases

**Issue:** EMA-100  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Purpose

This document gives the team worked examples for how paid alpha requests should move from intake to:
- extracted task spec
- routing choice
- quote range
- confidence assessment
- clarification or escalation decision

These examples are meant to calibrate real operator behavior before paid alpha traffic starts.

---

## 2. Example Set Overview

| Example | Type | Shape | Outcome |
|---|---|---|---|
| Example A | Simple | clear, low-risk outbound request | Quote now |
| Example B | Ambiguous | likely in-scope, missing key specificity | Clarify before quote |
| Example C | Risky | high factual / reputational sensitivity | Clarify + elevate risk handling |

---

## 3. Example A: Simple, Quote-Ready Request

## 3.1 Raw Intake Packet

```yaml
customer_name: Anand
customer_email: anand@example.com
bundle_type: A1
request_title: "Cold outreach to fintech CTOs"
objective: "Book intro calls with fintech CTOs for EmailGPT"
target_audience: "CTOs at Series A-B fintech startups"
desired_cta: "Reply or book a 15-minute intro call"
product_description: "EmailGPT provides managed email accounts and workflows for AI agents"
value_proposition: "Faster agent deployment with reliable send/receive email infrastructure"
brand_or_tone_guidance: "Professional, concise, not hypey"
reference_links:
  - "https://emailgpt.io"
personalization_inputs: "Mention that the target companies are growing and likely need automated ops tooling"
```

## 3.2 Extracted Task Spec

```yaml
request_type: cold_outbound
bundle: A1
objective: book intro calls
audience: fintech CTOs, Series A-B
cta: reply or book call
core_context: Email infrastructure for AI agents
constraints:
  tone: professional
  avoid: hypey language
assets:
  site_link: present
risk:
  factual_risk: low
  confidence: high
```

## 3.3 Routing Choice

**Route:** `quote_ready` → A1 Cold Outreach Starter  
**Why:** All minimum inputs are present, task fits canonical A1 pattern, low factual risk.

## 3.4 Quote Range

**Expected quote:** $49 fixed bundle price  
**Why not higher:** No unusual complexity, no extra research requirement, no high-risk claims.

## 3.5 Confidence Reasoning

**Confidence: High**
- objective clear
- audience clear
- CTA clear
- offer understandable
- tone constraint explicit

## 3.6 Clarification Loop

**Not required before quoting or routing.**

---

## 4. Example B: Ambiguous Request, Clarify Before Quote

## 4.1 Raw Intake Packet

```yaml
customer_name: Maya
customer_email: maya@example.com
bundle_type: A3
request_title: "Need sales templates"
objective: "Help our team reach more customers"
target_audience: "B2B buyers"
desired_cta: "Get more replies"
product_description: "We sell workflow software"
value_proposition: "Makes teams more efficient"
```

## 4.2 Extracted Task Spec

```yaml
request_type: template_pack
bundle: A3
objective: improve outbound / sales communication
audience: generic B2B buyers
cta: get replies
core_context: workflow software
constraints: {}
risk:
  factual_risk: low
  confidence: medium-low
ambiguities:
  - unknown sales stages to cover
  - audience too broad
  - no template priority list
```

## 4.3 Routing Choice

**Route:** `needs_clarification`  
**Why:** Request fits A3 in principle, but operator cannot quote or packetize well without knowing which templates matter most.

## 4.4 Quote Range

**Provisional quote range:** $99 base likely, but do not confirm yet  
**Why:** Probably A3, but scope could widen or narrow depending on template types requested.

## 4.5 Confidence Reasoning

**Confidence: Medium-Low**
- bundle type chosen, but request is underspecified
- audience too generic
- “sales templates” could mean multiple stages and use cases

## 4.6 First Clarification Move

> “Which exact 5 sales situations do you want templates for first, for example cold outreach, follow-up, proposal send, post-meeting, or win-back?”

## 4.7 Clarification Outcome Rules

- If customer names 3-5 concrete use cases → quote A3
- If customer asks for a broader multi-stage sequence + special variants → consider expanded scope / possible upsell
- If customer cannot define use cases → do not quote yet

---

## 5. Example C: Risky Request, Clarify and Flag Before Quote

## 5.1 Raw Intake Packet

```yaml
customer_name: Leo
customer_email: leo@example.com
bundle_type: A4
request_title: "Investor outreach for our raise"
objective: "Get investor meetings quickly"
target_audience: "Seed investors"
desired_cta: "Book meetings"
product_description: "AI workflow platform for operations teams"
value_proposition: "Faster automation deployment"
company_stage: "seed"
traction_metrics: "Growing fast"
round_details: "Raising now"
investor_profile: "Top seed funds"
brand_or_tone_guidance: "Confident"
```

## 5.2 Extracted Task Spec

```yaml
request_type: investor_outreach
bundle: A4
objective: book investor meetings
audience: seed investors
cta: meeting request
core_context: AI workflow platform
constraints:
  tone: confident
risk:
  factual_risk: high
  confidence: low-medium
ambiguities:
  - no usable traction metrics
  - no round size/details
  - no precise investor profile
```

## 5.3 Routing Choice

**Route:** `needs_clarification` + `high_factual_risk` flag  
**Why:** This is in-scope A4, but the request cannot be safely quoted/executed using vague fundraising claims.

## 5.4 Quote Range

**Expected quote after clarification:** likely $149 A4 fixed bundle  
**Current quote state:** do not finalize until claims are grounded.

## 5.5 Confidence Reasoning

**Confidence: Low-Medium**
- we know the job type
- we do not know what can actually be claimed
- investor messaging has high reputational risk

## 5.6 First Clarification Move

> “What exact metrics, round details, and investor target profile can we safely use in the outreach? Please provide only claims you’re comfortable having stated directly.”

## 5.7 Escalation / Risk Handling

- If customer supplies concrete metrics and round details → proceed with A4 quote
- If customer insists on vague hype without grounding → escalate or decline
- If customer wants operator-invented framing beyond inputs → do not route to execution

---

## 6. Optional Fourth Example: Scope-Mismatch Request

## 6.1 Raw Intake Packet

```yaml
customer_name: Sara
customer_email: sara@example.com
bundle_type: A1
request_title: "Need outbound emails plus list of 200 leads and CRM import"
objective: "Start outbound campaign"
target_audience: "HR leaders at mid-market companies"
desired_cta: "Book demos"
product_description: "Recruiting automation software"
value_proposition: "Cuts screening time in half"
```

## 6.2 Extracted Task Spec

```yaml
request_type: outbound_plus_list_build
bundle: A1_selected_but_scope_exceeds_bundle
risk:
  factual_risk: low
  confidence: high on mismatch
```

## 6.3 Routing Choice

**Route:** `blocked_missing_scope_alignment`  
**Why:** A1 only covers outreach copy, not lead list building or CRM import.

## 6.4 Quote Behavior

Do not quote the selected bundle as-is.

## 6.5 First Clarification Move

> “Our A1 bundle covers outreach copy only. Do you want us to scope just the email copy now, or do you want a broader package that includes list-building work?”

---

## 7. Calibration Rules Across Examples

## 7.1 When to Quote Immediately
Quote immediately only when:
- request maps clearly to one canonical bundle
- required inputs are present
- no unsupported high-risk claims are involved
- operator could hand packet to execution without guessing

## 7.2 When to Clarify Before Quote
Clarify before quote when:
- request is likely in-scope but underspecified
- one short question would materially improve scope accuracy
- bundle is probably right but not locked

## 7.3 When to Hold or Escalate
Hold or escalate when:
- request exceeds bundle scope
- factual risk is high and inputs are weak
- customer asks for claims or outputs that should not be improvised

---

## 8. Fast Operator Comparison Table

| Example | Request Type | Readiness | Risk | Quote Action | Next Move |
|---|---|---|---|---|---|
| A | Cold outbound | Ready | Low | Quote A1 now | Route to onboarding |
| B | Template pack | Ambiguous | Low | Hold quote | Ask 1 clarifying question |
| C | Investor outreach | Ambiguous / risky | High | Do not finalize | Clarify metrics + raise details |
| D | Scope mismatch | Blocked | Low | Do not quote selected bundle | Re-scope request |

---

## 9. Acceptance Criteria for This Deliverable

- [ ] At least 3 realistic intake examples are provided
- [ ] Each example shows task-spec extraction, routing, quote behavior, and confidence reasoning
- [ ] Clarification loops are explicit where needed
- [ ] Examples match the current paid alpha workflow and bundle structure
