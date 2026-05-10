# Paid Alpha Delivery Acceptance Rubric by Task Type

**Issue:** EMA-73  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Implementation-Ready  

---

## 1. Overview

This rubric turns the paid alpha quality workflow into a compact operator decision tool for real delivery review.

**Purpose:** Help operators decide consistently whether a deliverable should be:
- **PASS** → send to customer
- **REVISE** → return to executor
- **ESCALATE** → hold and route to ops lead

**Applies to:**
- A1 Cold Outreach Starter
- A2 Follow-Up Sequence
- A3 Sales Email Template Pack
- A4 Investor Outreach Kit
- A5 Customer Win-Back Campaign

---

## 2. Universal Decision Framework

## 2.1 Core Gates

A task can only PASS if all 4 gates pass:

1. **Scope Gate**
   - Deliverables match purchased bundle
   - Requested items are present
   - No obvious missing components

2. **Quality Gate**
   - Writing quality is professionally acceptable
   - Output is coherent and usable
   - No placeholder tokens or obvious defects

3. **Risk Gate**
   - No factual claims that appear invented or unsafe
   - No compliance or reputational red flags
   - No severe mismatch with customer constraints

4. **Intent Gate**
   - Deliverable actually supports the customer goal
   - CTA and audience fit the use case
   - Tone is appropriate for recipient context

If any gate fails:
- **Fixable quickly** → REVISE
- **High-risk / unclear ownership / likely customer harm** → ESCALATE

---

## 3. Rating Model

Operators score each task on 5 dimensions, 1 to 5.

| Dimension | Question |
|----------|----------|
| Scope Fit | Did we deliver what was sold? |
| Goal Fit | Will this likely help the customer achieve the stated objective? |
| Writing Quality | Is the output polished and professional? |
| Audience Fit | Does tone/message fit the intended audience? |
| Risk Confidence | Are factual, brand, and compliance risks low enough to send? |

## 3.1 Thresholds

| Outcome | Rule |
|--------|------|
| **PASS** | No failed critical checks, no dimension <4, average ≥4.2 |
| **REVISE** | Any fixable issue, any dimension =3, average 3.0-4.1 |
| **ESCALATE** | Any critical-risk issue, any dimension ≤2, or factual/compliance concern |

---

## 4. Critical Checks by Task Type

## 4.1 A1 Cold Outreach Starter

### Must Pass
- 3 distinct outreach variants delivered
- 5 subject lines delivered
- CTA is clear in each version
- No spammy language, false urgency, or exaggerated claims
- Audience targeting is plausible for stated target profile
- Personalization hooks exist if customer provided inputs

### PASS if
- Variants are meaningfully different in angle
- Copy feels sendable without operator embarrassment
- No invented customer proof points or fake metrics

### REVISE if
- Variants are too similar
- Tone is off but fixable
- CTA is vague or weak
- Personalization hooks are generic despite available inputs

### ESCALATE if
- Claims appear fabricated
- Messaging creates legal/reputation risk
- Deliverable targets a clearly wrong audience

---

## 4.2 A2 Follow-Up Sequence

### Must Pass
- 3 follow-ups + 1 break-up email delivered
- Each email adds a new reason/value to respond
- References original outreach context correctly
- Sequence timing guidance included
- Tone is persistent, not annoying

### PASS if
- Sequence escalates logically
- Each message is shorter or tighter over time
- Final break-up feels respectful and clean

### REVISE if
- One or more follow-ups repeat the same message
- Sequence tone becomes pushy
- Break-up email is awkward or too aggressive

### ESCALATE if
- Original outreach context is materially misunderstood
- Sequence risks customer reputation with harassment-like follow-ups

---

## 4.3 A3 Sales Email Template Pack

### Must Pass
- 5 templates delivered
- Variables clearly marked and reusable
- Usage guide included
- Sample/example included
- Templates align to stated sales process context

### PASS if
- Templates are reusable without hand-holding
- Variable names are clear and sensible
- Set feels cohesive and complete

### REVISE if
- Variables are unclear or inconsistent
- Templates are too generic for the stated use case
- Usage guidance is thin or confusing

### ESCALATE if
- Templates would create recurring execution risk if used broadly
- Core template logic is wrong for the customer’s sales motion

---

## 4.4 A4 Investor Outreach Kit

### Must Pass
- All promised components delivered
- Metrics and company details match customer-provided inputs
- Tone is founder-to-investor credible
- Warm intro requests are low-friction and socially appropriate
- No invented traction or fundraising details

### PASS if
- Ask is clear and realistic
- Story is concise and believable
- Materials feel tailored to fundraising context

### REVISE if
- Investor tone is too salesy or hype-heavy
- Metrics are buried or poorly framed
- Warm intro copy creates too much burden on introducer

### ESCALATE if
- Any factual financing/traction claim cannot be validated from provided inputs
- The copy could materially misrepresent the business

---

## 4.5 A5 Customer Win-Back Campaign

### Must Pass
- 4 win-back emails delivered
- Segmentation guidance included
- Return value proposition is clear
- Tone is inviting, not guilt-based or manipulative
- Survey email is concise and usable

### PASS if
- Sequence shows empathy and recognizes prior relationship
- Offers/incentives are framed clearly
- Win-back logic fits likely churn scenarios

### REVISE if
- Emails sound generic or transactional
- Offer framing is muddy
- Segmentation guidance is too vague to use

### ESCALATE if
- Messaging could worsen churn perception or brand trust
- Suggested offers conflict with customer constraints or likely economics

---

## 5. Confidence, Factual Risk, and Constraints Overlay

## 5.1 Confidence Overlay

Operators must explicitly assign confidence before delivery:

| Confidence | Meaning | Default Action |
|-----------|---------|----------------|
| High | Low uncertainty, fully grounded in inputs | PASS allowed |
| Medium | Small uncertainties, still likely usable | PASS or REVISE |
| Low | Major assumptions or weak grounding | REVISE or ESCALATE |

**Rule:** No task with **Low** confidence may PASS.

## 5.2 Factual Risk Overlay

| Risk Level | Examples | Action |
|-----------|----------|--------|
| Low | Generic messaging, no sensitive claims | PASS allowed |
| Medium | Light claims based on supplied data | REVISE if unclear |
| High | Fundraising metrics, customer claims, compliance-sensitive statements | ESCALATE if not grounded |

## 5.3 Customer-Specific Constraint Overlay

If customer provided explicit constraints, they override default rubric preferences.

Examples:
- Customer asked for “formal, no hype” → even good outreach fails if too casual
- Customer said “do not mention pricing” → mentioning discounts is a revise/escalate issue
- Customer needs regulated-industry caution → operator should escalate if copy is too assertive

**Rule:** Missing a customer-specific hard constraint automatically prevents PASS.

---

## 6. Compact Operator Rubric Card

```text
DELIVERY ACCEPTANCE RUBRIC

STEP 1: Check critical bundle items
- Are all promised deliverables present?
- Does it match the bundle scope?
- Any missing required components?

STEP 2: Score 1-5
- Scope Fit
- Goal Fit
- Writing Quality
- Audience Fit
- Risk Confidence

STEP 3: Apply overlays
- Confidence = High / Medium / Low
- Factual Risk = Low / Medium / High
- Customer constraints respected? Yes / No

DECISION
PASS
- No critical failures
- No score below 4
- Avg >= 4.2
- Confidence not Low
- No high-risk factual/compliance concern

REVISE
- Fixable issue
- Any score = 3
- Avg 3.0-4.1
- Constraint miss that can be corrected quickly

ESCALATE
- Any score <= 2
- High factual/compliance/reputation risk
- Major scope mismatch
- Customer-specific hard constraint violated in risky way
```

---

## 7. Example Decision Scenarios

## Example 1: PASS
**Bundle:** A1 Cold Outreach Starter  
**Situation:** 3 clearly different emails, 5 good subject lines, solid CTA, professional tone, no risky claims.  
**Scores:** 5, 4, 4, 4, 5  
**Confidence:** High  
**Decision:** PASS

## Example 2: REVISE
**Bundle:** A3 Sales Email Template Pack  
**Situation:** 5 templates delivered, but variable names are inconsistent and usage guide is weak.  
**Scores:** 4, 4, 3, 4, 4  
**Confidence:** Medium  
**Decision:** REVISE

## Example 3: ESCALATE
**Bundle:** A4 Investor Outreach Kit  
**Situation:** Copy references growth metrics not clearly present in customer inputs.  
**Scores:** 4, 4, 4, 4, 2  
**Confidence:** Low  
**Decision:** ESCALATE

---

## 8. Implementation Notes

### For Ops
- Use this rubric after the base QA checklist, not instead of it
- Keep reviews under 10 minutes per task at alpha volume
- Record final decision + confidence + risk level for calibration

### For Engineering
Suggested review record shape:

```typescript
interface DeliveryAcceptanceReview {
  taskId: string;
  bundleType: "A1" | "A2" | "A3" | "A4" | "A5";
  reviewerId: string;
  createdAt: ISO8601;
  scores: {
    scopeFit: 1 | 2 | 3 | 4 | 5;
    goalFit: 1 | 2 | 3 | 4 | 5;
    writingQuality: 1 | 2 | 3 | 4 | 5;
    audienceFit: 1 | 2 | 3 | 4 | 5;
    riskConfidence: 1 | 2 | 3 | 4 | 5;
  };
  confidence: "high" | "medium" | "low";
  factualRisk: "low" | "medium" | "high";
  customerConstraintViolation: boolean;
  criticalFailures: string[];
  decision: "pass" | "revise" | "escalate";
  notes?: string;
}
```

---

## 9. Acceptance Criteria for This Rubric

- [ ] Operators can apply it in under 10 minutes per task
- [ ] Pass / revise / escalate thresholds are explicit
- [ ] Confidence and factual risk materially affect decisions
- [ ] Customer-specific constraints are handled consistently
- [ ] Each paid alpha bundle has bundle-specific must-pass checks
