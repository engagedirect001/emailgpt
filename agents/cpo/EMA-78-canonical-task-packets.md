# Canonical Task Packet Examples for Paid Alpha

**Issue:** EMA-78  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Overview

This document converts the intake schema and delivery workflow into compact, reusable operator task packets for the five paid alpha request types most likely to arrive first.

**Goal:** An operator should be able to turn a common paid request into a clean execution packet in minutes, not by rewriting the brief from scratch.

---

## 2. The 5 Most Likely Paid Alpha Request Types

| Request Type | Maps To | Likelihood | Why first |
|---|---|---:|---|
| Cold outbound to prospects | A1 | High | Fastest path to obvious value |
| Follow-up sequence for no-response leads | A2 | High | Natural upsell from cold outbound |
| Sales template pack for repeat use | A3 | High | Clear reusable asset request |
| Investor outreach emails | A4 | Medium | Founder-heavy early demand |
| Customer win-back emails | A5 | Medium | Common lifecycle use case |

---

## 3. Canonical Packet Structure

Every operator packet should follow this structure:

```yaml
packet_id: string
bundle_type: A1|A2|A3|A4|A5
request_type: string
customer:
  name: string
  email: string
  company: string?
objective:
  primary_goal: string
  success_condition: string
audience:
  who: string
  context: string
core_inputs:
  required: []
  optional: []
constraints:
  tone: string?
  must_include: []
  must_avoid: []
  compliance_notes: []
clarification:
  needed: true|false
  questions: []
risk:
  confidence: high|medium|low
  factual_risk: low|medium|high
  escalation_flags: []
deliverable:
  output_spec: []
  completion_checks: []
operator_notes: string?
```

---

## 4. Packet Example 1: Cold Outbound to Prospects

### 4.1 Use Case
Founder or sales lead wants first-touch outreach to a target customer segment.

### 4.2 Canonical Packet

```yaml
packet_id: pkt_a1_cold_outbound_001
bundle_type: A1
request_type: cold_outbound_to_prospects
customer:
  name: "Anand"
  email: "anand@example.com"
  company: "EmailGPT"
objective:
  primary_goal: "Book intro calls with CTOs at fintech startups"
  success_condition: "Recipient replies or books a meeting"
audience:
  who: "CTOs at Series A-B fintech startups"
  context: "Outbound email to cold prospects who do not know the sender"
core_inputs:
  required:
    - product description
    - value proposition
    - target audience profile
    - desired CTA
  optional:
    - personalization notes
    - examples of prior good outreach
    - links to site/product
constraints:
  tone: "professional, concise, credible"
  must_include:
    - clear CTA
    - one strong value proposition
  must_avoid:
    - hype language
    - fake proof points
    - more than one ask
  compliance_notes: []
clarification:
  needed: false
  questions: []
risk:
  confidence: high
  factual_risk: low
  escalation_flags: []
deliverable:
  output_spec:
    - 3 distinct cold email variants
    - 5 subject lines
    - short personalization guidance
  completion_checks:
    - variants materially different
    - CTA clear in each
    - no invented customer logos or metrics
```

### 4.3 Clarification Prompts if Needed
- “Who exactly is the target buyer, by role and company stage?”
- “What action do you want the recipient to take after reading?”
- “What one thing makes your offer worth replying to?”

### 4.4 Packet Adjustment Rules
- **Low confidence:** add clarification round before execution.
- **High factual risk:** if customer mentions proof, require source material.
- **Strong customer constraints:** if customer says “no salesy tone,” enforce in completion checks.

---

## 5. Packet Example 2: Follow-Up Sequence for No-Response Leads

### 5.1 Use Case
Customer already sent an initial email and wants follow-ups for non-responders.

### 5.2 Canonical Packet

```yaml
packet_id: pkt_a2_followup_001
bundle_type: A2
request_type: no_response_followup_sequence
customer:
  name: "Anand"
  email: "anand@example.com"
objective:
  primary_goal: "Increase response rate from prospects who ignored first outreach"
  success_condition: "Prospect replies or accepts a meeting"
audience:
  who: "Cold prospects already contacted once"
  context: "Follow-up to an existing outreach thread"
core_inputs:
  required:
    - original outreach email
    - original CTA
    - follow-up goal
  optional:
    - known prospect objections
    - alternate angle/value add
constraints:
  tone: "persistent but respectful"
  must_include:
    - reference to earlier outreach
    - new reason to respond
  must_avoid:
    - guilt language
    - repeated copy from original outreach
  compliance_notes: []
clarification:
  needed: false
  questions: []
risk:
  confidence: high
  factual_risk: low
  escalation_flags: []
deliverable:
  output_spec:
    - 3 follow-up emails
    - 1 break-up email
    - timing recommendations
  completion_checks:
    - each email adds a new angle
    - sequence is not repetitive
    - break-up email is respectful
```

### 5.3 Clarification Prompts if Needed
- “Please paste the original outreach email so follow-ups stay consistent.”
- “Do you want the follow-ups to push for a meeting, reply, or referral?”
- “Is there any new value or update we should add in the sequence?”

### 5.4 Packet Adjustment Rules
- **Low confidence:** block until original email is provided.
- **Customer constraint:** if they want “very short,” add max word count check.

---

## 6. Packet Example 3: Sales Template Pack

### 6.1 Use Case
Customer wants reusable templates for repeat sales activity.

### 6.2 Canonical Packet

```yaml
packet_id: pkt_a3_templates_001
bundle_type: A3
request_type: reusable_sales_template_pack
customer:
  name: "Anand"
  email: "anand@example.com"
objective:
  primary_goal: "Give sales team reusable templates for common touchpoints"
  success_condition: "Templates can be used repeatedly with light editing"
audience:
  who: "Prospects at multiple stages of sales cycle"
  context: "Internal sales enablement asset"
core_inputs:
  required:
    - product description
    - sales process context
    - template priorities
  optional:
    - existing templates
    - brand voice guide
constraints:
  tone: "consistent, practical"
  must_include:
    - clear variable markers
    - usage notes
  must_avoid:
    - vague variables
    - one-off copy disguised as template
  compliance_notes: []
clarification:
  needed: false
  questions: []
risk:
  confidence: high
  factual_risk: low
  escalation_flags: []
deliverable:
  output_spec:
    - 5 templates
    - variable guide
    - use-case guide
    - example filled-in version
  completion_checks:
    - variables clearly named
    - templates reusable without confusion
    - guide explains when to use each
```

### 6.3 Clarification Prompts if Needed
- “Which 5 sales situations matter most right now?”
- “Should these templates be more formal or startup-casual?”
- “Do you want templates for outbound, follow-up, proposal send, or all three?”

### 6.4 Packet Adjustment Rules
- **Medium confidence:** narrow template set before execution.
- **Customer-specific constraint:** if there is a legal review requirement, escalate before delivery.

---

## 7. Packet Example 4: Investor Outreach Emails

### 7.1 Use Case
Founder wants investor outreach and intro support for a raise.

### 7.2 Canonical Packet

```yaml
packet_id: pkt_a4_investor_001
bundle_type: A4
request_type: investor_outreach_kit
customer:
  name: "Anand"
  email: "anand@example.com"
  company: "EmailGPT"
objective:
  primary_goal: "Secure investor meetings for current fundraising round"
  success_condition: "Investor replies or agrees to meeting"
audience:
  who: "Seed-stage SaaS and infrastructure investors"
  context: "Cold investor outreach plus warm intro requests"
core_inputs:
  required:
    - company stage
    - traction metrics
    - round details
    - investor profile
  optional:
    - founder story notes
    - warm intro list
    - existing investor updates
constraints:
  tone: "credible, concise, founder-level"
  must_include:
    - clear raise context
    - grounded traction summary
    - specific ask
  must_avoid:
    - inflated metrics
    - fake urgency
    - overhyped language
  compliance_notes:
    - no unsupported claims about revenue, growth, or customer logos
clarification:
  needed: false
  questions: []
risk:
  confidence: medium
  factual_risk: high
  escalation_flags:
    - fundraising claims must match provided inputs
deliverable:
  output_spec:
    - 3 cold investor emails
    - 2 warm intro requests
    - 3 follow-up emails
    - 1 investor update template
  completion_checks:
    - all metrics grounded in provided data
    - tone is investor-appropriate
    - intro asks are low-friction
```

### 7.3 Clarification Prompts if Needed
- “What exact round are you raising, and how much?”
- “Which traction numbers can we safely cite?”
- “What kind of investor are you targeting by stage or thesis?”

### 7.4 Packet Adjustment Rules
- **Low confidence or missing metrics:** block or escalate.
- **High factual risk:** mandatory QA scrutiny before customer delivery.

---

## 8. Packet Example 5: Customer Win-Back Emails

### 8.1 Use Case
Customer wants to re-engage churned or inactive users.

### 8.2 Canonical Packet

```yaml
packet_id: pkt_a5_winback_001
bundle_type: A5
request_type: customer_winback_campaign
customer:
  name: "Anand"
  email: "anand@example.com"
objective:
  primary_goal: "Bring churned users back into active usage"
  success_condition: "User re-engages, replies, or redeems offer"
audience:
  who: "Recently churned or inactive customers"
  context: "Lifecycle retention / reactivation"
core_inputs:
  required:
    - churn context
    - customer segments
    - product description
    - value proposition for return
  optional:
    - offer options
    - prior churn reasons
    - prior win-back attempts
constraints:
  tone: "empathetic, respectful, useful"
  must_include:
    - clear reason to return
    - acknowledgment of prior relationship
  must_avoid:
    - guilt language
    - misleading urgency
    - irrelevant discounts
  compliance_notes: []
clarification:
  needed: false
  questions: []
risk:
  confidence: medium
  factual_risk: medium
  escalation_flags: []
deliverable:
  output_spec:
    - 4 win-back emails
    - segmentation guidance
    - 2 offer variants if applicable
    - survey email
  completion_checks:
    - sequence is empathetic and not manipulative
    - segmentation is actionable
    - survey is short and usable
```

### 8.3 Clarification Prompts if Needed
- “Why did these users churn or go inactive, if known?”
- “Do you want to lead with product improvements, discount, or simple check-in?”
- “Which segments matter most to recover first?”

### 8.4 Packet Adjustment Rules
- **Medium confidence:** keep messaging more general and less assumptive.
- **Customer-specific constraints:** if no discounts allowed, enforce that in packet checks.

---

## 9. Operator Use Rules

### 9.1 When to Use These Packets
Use a canonical packet when:
- Request matches one of the 5 common patterns
- Bundle scope is already clear
- Required inputs exist or can be clarified quickly

### 9.2 When to Deviate
Do not force-fit a packet if:
- Request spans multiple bundles
- Request includes heavy compliance risk
- Customer objective is materially different from the packet archetype
- Required factual inputs are missing for high-risk work

### 9.3 Packet Outcome States
- **Ready:** packet complete, route to execution
- **Clarify:** send 1 short operator clarification
- **Escalate:** send to ops lead before execution

---

## 10. Quick Reference Table

| Type | Required inputs | Main risk | Completion focus |
|---|---|---|---|
| Cold outbound | audience, offer, CTA | weak differentiation | distinct variants + clear CTA |
| Follow-up | original email, goal | repetition / pushiness | new angle each step |
| Template pack | sales context, priorities | poor reusability | clear variables + guides |
| Investor outreach | metrics, round, profile | invented claims | factual grounding |
| Win-back | churn context, segments | manipulative tone | empathy + clear return value |

---

## 11. Acceptance Criteria for This Deliverable

- [ ] Five likely paid alpha request types are covered
- [ ] Each example includes packet structure, required inputs, clarification prompts, and completion checks
- [ ] Confidence, factual risk, and customer constraints clearly change operator behavior
- [ ] Packets are compact enough to be reused operationally
