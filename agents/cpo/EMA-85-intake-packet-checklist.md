# Customer Intake Packet Checklist for Quotes, Onboarding, and Delivery Kickoff

**Issue:** EMA-85  
**Author:** CPO  
**Date:** 2026-05-03  
**Status:** Implementation-Ready  

---

## 1. Purpose

This checklist helps operators decide whether a paid alpha request is:
- **Ready to quote**
- **Ready to onboard**
- **Ready for delivery kickoff**
- Or still needs clarification

It connects the intake schema and canonical task packets to the real operator handoff moments.

---

## 2. The Three Readiness Gates

## Gate 1: Ready to Quote
Use this gate before pricing or confirming the bundle.

## Gate 2: Ready to Onboard
Use this gate after the customer agrees to move forward and before execution setup.

## Gate 3: Ready for Delivery Kickoff
Use this gate immediately before routing to an executor.

---

## 3. Universal Checklist

### 3.1 Ready to Quote

A request is **Ready to Quote** only if all of the following are present:

| Item | Required | Notes |
|---|---|---|
| Customer name | Yes | Human contact |
| Customer email | Yes | Response + approval contact |
| Bundle or request type | Yes | A1-A5 or equivalent mapped type |
| Clear objective | Yes | What outcome they want |
| Target audience | Yes | Who the email is for |
| Desired CTA | Yes | What recipient should do |
| Product/service context | Yes | What is being offered |
| Bundle-specific core inputs | Yes | Varies by request type |

**Optional but helpful for quote quality:**
- Brand/tone guidance
- Reference links
- Good examples
- Requested deadline
- Existing copy/assets

**Do not quote yet if missing:**
- Objective
- Audience
- CTA
- Product context
- Required bundle-specific inputs

---

### 3.2 Ready to Onboard

A request is **Ready to Onboard** only if quote-level data is complete **plus**:

| Item | Required | Notes |
|---|---|---|
| Confirmed bundle selection | Yes | Final scope locked |
| Price approved | Yes | Customer accepted quote |
| Primary delivery contact | Yes | Who receives deliverables |
| Revision contact / escalation contact | Yes | Can be same person |
| Key constraints captured | Yes | Must include / must avoid |
| Supporting source assets uploaded or linked | If referenced | Needed before execution |
| Risk review completed | Yes | Confidence / factual risk noted |

**Optional but helpful:**
- Brand guide
- Persona notes
- Past campaign examples
- Existing templates

**Do not onboard yet if:**
- Quote was accepted but source assets referenced by customer are still missing
- Customer-specific hard constraints are still ambiguous
- Factual risk is high and grounding inputs are incomplete

---

### 3.3 Ready for Delivery Kickoff

A request is **Ready for Delivery Kickoff** only if onboarding is complete **plus**:

| Item | Required | Notes |
|---|---|---|
| Canonical task packet created | Yes | Structured execution packet |
| Clarifications resolved | Yes | Or formally accepted assumptions recorded |
| Completion checks attached | Yes | Bundle-specific delivery criteria |
| Risk flags documented | Yes | Confidence, factual risk, constraints |
| Operator notes added | If needed | Edge cases, assumptions |
| Deadline / turnaround set | Yes | Actual delivery expectation |
| Executor handoff packet ready | Yes | Clean enough to execute directly |

**Do not kickoff if:**
- Operator still has unresolved clarification questions
- Completion checks are unclear
- Risk is high and not acknowledged/escalated
- Task packet cannot stand alone for execution

---

## 4. Request-Type Checklists

## 4.1 A1 Cold Outbound to Prospects

### Required for Quote
- target audience profile
- offer / product description
- value proposition
- CTA

### Required for Onboarding
- tone preference (or operator default)
- any must-avoid claims
- site/product references if customer expects specificity

### Required for Kickoff
- canonical audience description
- approved product framing
- completion checks: 3 variants + 5 subject lines + clear CTA

### Clarification Prompts
- “Who exactly is the target buyer?”
- “What action do you want the recipient to take?”
- “What should the recipient care about most?”

---

## 4.2 A2 Follow-Up Sequence

### Required for Quote
- original outreach email
- original goal / CTA
- follow-up objective

### Required for Onboarding
- any known objection or angle to add
- desired tone of persistence

### Required for Kickoff
- original email attached in packet
- sequence timing expectations included
- completion checks: 3 follow-ups + 1 break-up, each with a new angle

### Clarification Prompts
- “Please paste the original outreach email.”
- “Should the follow-up push for reply, meeting, or referral?”
- “Any new value or update we should include?”

---

## 4.3 A3 Sales Template Pack

### Required for Quote
- product context
- sales process context
- top template priorities

### Required for Onboarding
- preferred voice / tone
- any existing templates to align with

### Required for Kickoff
- named template list locked
- variable style agreed
- completion checks: 5 templates + guide + example

### Clarification Prompts
- “Which exact 5 sales situations matter most?”
- “Should these be formal or startup-casual?”
- “Do you want outbound only, or multiple stages?”

---

## 4.4 A4 Investor Outreach Kit

### Required for Quote
- company stage
- traction metrics
- round details
- investor profile

### Required for Onboarding
- founder positioning notes
- approved metrics / claims list
- any intro-path context

### Required for Kickoff
- factual grounding checked
- sensitive claims explicitly sourced
- completion checks: cold outreach + intro asks + follow-ups + update template

### Clarification Prompts
- “What exact metrics can we safely cite?”
- “What round are you raising and how much?”
- “Which investor profile are we optimizing for?”

**Special rule:** high factual risk means onboarding is incomplete until metrics/claims are grounded.

---

## 4.5 A5 Customer Win-Back Campaign

### Required for Quote
- churn context
- customer segments
- product context
- return value proposition

### Required for Onboarding
- allowed offers / incentives
- any brand constraints around tone or discounts

### Required for Kickoff
- segment assumptions recorded
- offer/no-offer strategy locked
- completion checks: 4 emails + segmentation guidance + survey

### Clarification Prompts
- “Why did these users churn or disengage, if known?”
- “Are discounts allowed, or should we lead with product value?”
- “Which customer segments matter most to win back first?”

---

## 5. Clarify vs Block Rules

## Clarify
Use clarification when the request is still directionally clear and a short answer would unblock progress.

Examples:
- Tone not specified
- CTA somewhat vague
- Missing reference link
- Need a tighter audience description

## Block
Block when quote/onboarding/kickoff would require risky assumptions.

Examples:
- No objective
- No audience
- No original email for follow-up work
- No traction metrics for investor outreach
- No product context at all
- Customer references assets that were never provided but are required

---

## 6. Compact Operator Checklist Card

```text
READY TO QUOTE?
[ ] Customer name + email
[ ] Bundle/request type
[ ] Objective
[ ] Audience
[ ] CTA
[ ] Product/service context
[ ] Bundle-specific required inputs

READY TO ONBOARD?
[ ] Bundle confirmed
[ ] Price approved
[ ] Delivery + revision contacts
[ ] Key constraints captured
[ ] Assets gathered if needed
[ ] Risk review completed

READY FOR KICKOFF?
[ ] Canonical task packet created
[ ] Clarifications resolved
[ ] Completion checks attached
[ ] Risk flags documented
[ ] Deadline set
[ ] Executor packet is self-contained
```

---

## 7. Suggested Status Logic

| State | Meaning |
|---|---|
| quote_ready | Can price now |
| quote_blocked | Missing core quote inputs |
| onboarding_ready | Can move into setup |
| onboarding_blocked | Commercially approved but missing launch data |
| kickoff_ready | Can route to executor now |
| kickoff_blocked | Setup done but execution packet still incomplete |

---

## 8. Engineering / Ops Notes

### Ops
- Use this checklist as the operator QA gate before each stage change.
- Do not let “helpful assumptions” replace required quote or kickoff inputs.

### Engineering
Suggested object model:

```typescript
interface IntakeReadinessChecklist {
  taskId: string;
  requestType: string;
  quoteReady: boolean;
  onboardingReady: boolean;
  kickoffReady: boolean;
  missingForQuote: string[];
  missingForOnboarding: string[];
  missingForKickoff: string[];
  clarificationQuestions: string[];
  blockedReasons: string[];
}
```

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Operators can decide quote vs onboarding vs kickoff readiness consistently
- [ ] Required vs optional inputs are explicit by request type
- [ ] Clarification prompts are reusable in real operations
- [ ] Blocking conditions are clearly distinct from clarifiable gaps
