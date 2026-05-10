# Alpha Acceptance Criteria Library

**Issue:** EMA-41  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Implementation-Ready  

---

## 1. Overview

This document defines reusable acceptance criteria for the top alpha task families. Each task family has:
- **Mandatory checks:** Must pass for acceptance (automated + human QA)
- **Quality signals:** Optional indicators of excellence (used for scoring, not blocking)

---

## 2. Priority Task Families for Alpha

| Rank | Task Family | Alpha Priority | Rationale |
|------|-------------|----------------|-----------|
| 1 | `cold_outreach` | P0 | Core use case — prospecting emails |
| 2 | `email_draft` | P0 | General email composition |
| 3 | `follow_up` | P0 | High-value — closing loops |
| 4 | `response_draft` | P1 | Reply assistance |
| 5 | `template_creation` | P1 | Reusable assets |
| 6 | `email_campaign` | P2 | Multi-email sequences (beta scope) |

---

## 3. Acceptance Criteria by Task Family

### 3.1 Cold Outreach (`cold_outreach`)

**Description:** First-touch emails to prospects who haven't engaged before.

#### Mandatory Checks (Must Pass)

| ID | Check | Type | Verifiable |
|----|-------|------|------------|
| CO-M01 | Subject line present and ≤60 characters | Automated | ✅ |
| CO-M02 | Email body present and ≥50 words | Automated | ✅ |
| CO-M03 | Clear call-to-action (CTA) present | Automated + Human | ⚠️ |
| CO-M04 | No placeholder/template tokens visible (e.g., `{{name}}` unresolved) | Automated | ✅ |
| CO-M05 | No spelling/grammar errors (≤2 minor issues) | Automated | ✅ |
| CO-M06 | Appropriate professional tone | Human QA | ❌ |
| CO-M07 | No prohibited content (spam triggers, false claims) | Automated | ✅ |
| CO-M08 | Personalization hooks present (if recipient info provided) | Automated | ✅ |

#### Quality Signals (Scoring)

| ID | Signal | Weight | Target |
|----|--------|--------|--------|
| CO-Q01 | Subject line includes personalization or curiosity hook | 15% | Yes |
| CO-Q02 | Opening line references recipient context | 20% | Yes |
| CO-Q03 | Value proposition clear within first 2 sentences | 20% | Yes |
| CO-Q04 | CTA is specific and low-friction | 15% | Yes |
| CO-Q05 | Email length optimal (75-150 words) | 10% | 75-150 |
| CO-Q06 | No more than 1 link | 10% | ≤1 |
| CO-Q07 | Signature/closer appropriate | 10% | Yes |

#### Example Pass/Fail

**PASS:**
```
Subject: Quick question about Acme's payment flow

Hi Sarah,

I noticed Acme just raised a Series B — congrats! As you scale, 
payment processing often becomes a bottleneck.

We built a payment API that handles 10x volume with zero code changes. 
Companies like [similar company] cut integration time by 60%.

Would a 15-minute call next week make sense to see if it's a fit?

Best,
[Name]
```

**FAIL (CO-M03, CO-M06):**
```
Subject: AMAZING OPPORTUNITY!!!

Hey there,

We have the BEST product you've ever seen. It does everything!!!

Click here to learn more: [link] [link] [link]

Buy now!
```

---

### 3.2 Email Draft (`email_draft`)

**Description:** General-purpose single email composition.

#### Mandatory Checks (Must Pass)

| ID | Check | Type | Verifiable |
|----|-------|------|------------|
| ED-M01 | Subject line present (if requested or implied) | Automated | ✅ |
| ED-M02 | Email body addresses stated objective | Human QA | ❌ |
| ED-M03 | Tone matches request (formal/casual/etc.) | Human QA | ❌ |
| ED-M04 | No spelling/grammar errors (≤2 minor issues) | Automated | ✅ |
| ED-M05 | Length within ±30% of target (if specified) | Automated | ✅ |
| ED-M06 | All requested elements included | Human QA | ❌ |
| ED-M07 | No placeholder tokens visible | Automated | ✅ |

#### Quality Signals (Scoring)

| ID | Signal | Weight | Target |
|----|--------|--------|--------|
| ED-Q01 | Clear structure (greeting, body, close) | 20% | Yes |
| ED-Q02 | Key message in first paragraph | 20% | Yes |
| ED-Q03 | Appropriate formality level | 15% | Match request |
| ED-Q04 | Concise — no unnecessary filler | 15% | Yes |
| ED-Q05 | Action items/next steps clear (if applicable) | 15% | Yes |
| ED-Q06 | Professional signature suggestion | 15% | Yes |

---

### 3.3 Follow-Up (`follow_up`)

**Description:** Emails that continue a prior conversation or check in after no response.

#### Mandatory Checks (Must Pass)

| ID | Check | Type | Verifiable |
|----|-------|------|------------|
| FU-M01 | References prior context/conversation | Automated + Human | ⚠️ |
| FU-M02 | Clear purpose for follow-up stated | Human QA | ❌ |
| FU-M03 | Appropriate urgency level | Human QA | ❌ |
| FU-M04 | Not overly aggressive or pushy | Human QA | ❌ |
| FU-M05 | No spelling/grammar errors | Automated | ✅ |
| FU-M06 | Includes next step or CTA | Automated + Human | ⚠️ |

#### Quality Signals (Scoring)

| ID | Signal | Weight | Target |
|----|--------|--------|--------|
| FU-Q01 | Adds new value (not just "checking in") | 25% | Yes |
| FU-Q02 | Acknowledges recipient's time | 15% | Yes |
| FU-Q03 | Provides easy out/alternative | 15% | Yes |
| FU-Q04 | Shorter than original email | 15% | Yes |
| FU-Q05 | Clear timeline/deadline if relevant | 15% | Yes |
| FU-Q06 | Maintains relationship tone | 15% | Yes |

#### Follow-Up Sequence Guidelines

| Follow-Up # | Wait Time | Tone Shift |
|-------------|-----------|------------|
| 1st | 3-5 days | Friendly reminder |
| 2nd | 5-7 days | Add new value/angle |
| 3rd | 7-14 days | Soft close / break-up |

---

### 3.4 Response Draft (`response_draft`)

**Description:** Reply to a received email.

#### Mandatory Checks (Must Pass)

| ID | Check | Type | Verifiable |
|----|-------|------|------------|
| RD-M01 | Addresses all questions/points from original email | Human QA | ❌ |
| RD-M02 | Tone matches original sender's tone | Human QA | ❌ |
| RD-M03 | No spelling/grammar errors | Automated | ✅ |
| RD-M04 | Response makes sense in context | Human QA | ❌ |
| RD-M05 | Appropriate greeting for reply context | Automated | ✅ |
| RD-M06 | Clear on any action items | Human QA | ❌ |

#### Quality Signals (Scoring)

| ID | Signal | Weight | Target |
|----|--------|--------|--------|
| RD-Q01 | Acknowledges sender's points before responding | 20% | Yes |
| RD-Q02 | Organized response (numbered if multiple points) | 20% | Yes |
| RD-Q03 | Anticipates follow-up questions | 15% | Yes |
| RD-Q04 | Appropriate response length | 15% | Yes |
| RD-Q05 | Maintains thread continuity | 15% | Yes |
| RD-Q06 | Professional close | 15% | Yes |

---

### 3.5 Template Creation (`template_creation`)

**Description:** Reusable email template with variable placeholders.

#### Mandatory Checks (Must Pass)

| ID | Check | Type | Verifiable |
|----|-------|------|------------|
| TC-M01 | All variable placeholders clearly marked (e.g., `{{variable}}`) | Automated | ✅ |
| TC-M02 | Placeholder names are descriptive | Human QA | ❌ |
| TC-M03 | Template works with sample data | Automated | ✅ |
| TC-M04 | Instructions for use included | Human QA | ❌ |
| TC-M05 | No hardcoded values that should be variables | Human QA | ❌ |
| TC-M06 | Template achieves stated purpose | Human QA | ❌ |

#### Quality Signals (Scoring)

| ID | Signal | Weight | Target |
|----|--------|--------|--------|
| TC-Q01 | Minimal required variables (not over-parameterized) | 20% | Yes |
| TC-Q02 | Default values suggested where appropriate | 15% | Yes |
| TC-Q03 | Multiple tone variants provided (if requested) | 15% | If requested |
| TC-Q04 | Character count guidance for variables | 15% | Yes |
| TC-Q05 | Example filled-in version included | 20% | Yes |
| TC-Q06 | Edge case handling noted | 15% | Yes |

#### Template Output Format

```
TEMPLATE:
---------
Subject: {{subject_line}}

Hi {{recipient_name}},

{{opening_line}}

{{main_body}}

{{call_to_action}}

Best,
{{sender_name}}
{{sender_title}}

---------
VARIABLES:
- recipient_name: First name of recipient (e.g., "Sarah")
- subject_line: Email subject (max 60 chars)
- opening_line: Personalized opener (1-2 sentences)
- main_body: Core message (2-4 sentences)
- call_to_action: Clear next step (1 sentence)
- sender_name: Your name
- sender_title: Your role/company

EXAMPLE (FILLED):
---------
Subject: Quick question about your Q4 plans

Hi Sarah,

I saw Acme is expanding into Europe — exciting times!

As you scale internationally, payment localization often becomes tricky. 
We help companies like yours accept 135+ currencies with one integration.

Would a 15-minute call next week work to see if we can help?

Best,
Alex
Head of Partnerships, PayCo
```

---

### 3.6 Email Campaign (`email_campaign`) [Beta]

**Description:** Multi-email sequence with defined cadence.

#### Mandatory Checks (Must Pass)

| ID | Check | Type | Verifiable |
|----|-------|------|------------|
| EC-M01 | All emails in sequence present | Automated | ✅ |
| EC-M02 | Each email has clear purpose in sequence | Human QA | ❌ |
| EC-M03 | Logical progression between emails | Human QA | ❌ |
| EC-M04 | Cadence/timing specified | Automated | ✅ |
| EC-M05 | Unsubscribe/opt-out mentioned (if required) | Automated | ✅ |
| EC-M06 | Each email passes individual email_draft checks | Automated + Human | ⚠️ |

#### Quality Signals (Scoring)

| ID | Signal | Weight | Target |
|----|--------|--------|--------|
| EC-Q01 | Value builds across sequence | 25% | Yes |
| EC-Q02 | No repetitive content between emails | 20% | Yes |
| EC-Q03 | Appropriate escalation of urgency | 15% | Yes |
| EC-Q04 | Exit points for engaged recipients | 15% | Yes |
| EC-Q05 | A/B variants suggested | 15% | Optional |
| EC-Q06 | Analytics tracking guidance | 10% | Optional |

---

## 4. Automated Check Implementation

### 4.1 Check Functions

```typescript
interface CheckResult {
  checkId: string;
  passed: boolean;
  score?: number;           // 0-100 for quality signals
  details: string;
  evidence?: string;
}

// Example automated checks
const automatedChecks = {
  subjectLineLength: (email: Email): CheckResult => ({
    checkId: "CO-M01",
    passed: email.subject.length > 0 && email.subject.length <= 60,
    details: `Subject: ${email.subject.length} chars`,
    evidence: email.subject
  }),
  
  minWordCount: (email: Email, min: number): CheckResult => {
    const wordCount = email.body.split(/\s+/).length;
    return {
      checkId: "CO-M02",
      passed: wordCount >= min,
      details: `Word count: ${wordCount} (min: ${min})`,
    };
  },
  
  noPlaceholderTokens: (email: Email): CheckResult => {
    const placeholders = email.body.match(/\{\{[^}]+\}\}/g) || [];
    return {
      checkId: "CO-M04",
      passed: placeholders.length === 0,
      details: placeholders.length > 0 
        ? `Found unresolved: ${placeholders.join(", ")}` 
        : "No placeholders found",
    };
  },
  
  spellingGrammar: async (email: Email): Promise<CheckResult> => {
    const issues = await spellCheck(email.body);
    return {
      checkId: "CO-M05",
      passed: issues.length <= 2,
      details: `${issues.length} issues found`,
      evidence: issues.slice(0, 5).join("; ")
    };
  },
  
  spamTriggerWords: (email: Email): CheckResult => {
    const triggers = ["FREE", "GUARANTEED", "ACT NOW", "LIMITED TIME", 
                      "CLICK HERE", "BUY NOW", "$$", "!!!"];
    const found = triggers.filter(t => 
      email.subject.toUpperCase().includes(t) || 
      email.body.toUpperCase().includes(t)
    );
    return {
      checkId: "CO-M07",
      passed: found.length === 0,
      details: found.length > 0 ? `Spam triggers: ${found.join(", ")}` : "Clean",
    };
  }
};
```

### 4.2 Human QA Checklist UI

For checks requiring human judgment, present QA reviewers with:

```
┌─────────────────────────────────────────────────────────────────┐
│  QA REVIEW: Cold Outreach Email                                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  MANDATORY CHECKS:                                               │
│  [✓] CO-M01: Subject line ≤60 chars (AUTO PASS)                 │
│  [✓] CO-M02: Body ≥50 words (AUTO PASS)                         │
│  [ ] CO-M03: Clear CTA present?                    [PASS] [FAIL] │
│  [✓] CO-M04: No placeholder tokens (AUTO PASS)                  │
│  [✓] CO-M05: Spelling/grammar OK (AUTO PASS)                    │
│  [ ] CO-M06: Professional tone?                    [PASS] [FAIL] │
│  [✓] CO-M07: No prohibited content (AUTO PASS)                  │
│  [ ] CO-M08: Personalization present?              [PASS] [FAIL] │
│                                                                  │
│  QUALITY SIGNALS (rate 1-5):                                     │
│  [ ] CO-Q01: Subject personalization       ☆☆☆☆☆                │
│  [ ] CO-Q02: Opening references context    ☆☆☆☆☆                │
│  [ ] CO-Q03: Clear value prop              ☆☆☆☆☆                │
│  [ ] CO-Q04: Specific low-friction CTA     ☆☆☆☆☆                │
│  [ ] CO-Q05: Optimal length                ☆☆☆☆☆                │
│                                                                  │
│  Notes: _____________________________________________            │
│                                                                  │
│  Overall: [APPROVE] [REQUEST REVISIONS] [REJECT]                │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 5. Scoring Algorithm

### 5.1 Pass/Fail Determination

```typescript
function determineAcceptance(results: CheckResult[], taskFamily: TaskFamily): AcceptanceDecision {
  const mandatory = results.filter(r => isMandatory(r.checkId, taskFamily));
  const allMandatoryPassed = mandatory.every(r => r.passed);
  
  if (!allMandatoryPassed) {
    return {
      accepted: false,
      reason: "mandatory_check_failed",
      failedChecks: mandatory.filter(r => !r.passed).map(r => r.checkId)
    };
  }
  
  // Calculate quality score
  const qualitySignals = results.filter(r => isQualitySignal(r.checkId, taskFamily));
  const qualityScore = calculateWeightedScore(qualitySignals, taskFamily);
  
  return {
    accepted: true,
    qualityScore,
    tier: qualityScore >= 90 ? "excellent" : qualityScore >= 70 ? "good" : "acceptable"
  };
}
```

### 5.2 Quality Score Calculation

```typescript
function calculateWeightedScore(signals: CheckResult[], taskFamily: TaskFamily): number {
  const weights = getWeights(taskFamily);
  let totalWeight = 0;
  let weightedSum = 0;
  
  for (const signal of signals) {
    const weight = weights[signal.checkId] || 0;
    totalWeight += weight;
    weightedSum += (signal.score || 0) * weight;
  }
  
  return totalWeight > 0 ? weightedSum / totalWeight : 0;
}
```

---

## 6. Implementation Checklist

### For CTO (Engineering)

- [ ] Implement automated check functions (Section 4.1)
- [ ] Build QA review UI with checklist (Section 4.2)
- [ ] Create scoring algorithm (Section 5)
- [ ] Store check results with task deliverables
- [ ] Expose quality scores in task completion API

### For COO (Operations)

- [ ] Train QA team on mandatory vs quality signal distinction
- [ ] Set up QA sampling rates per task family
- [ ] Define escalation path for borderline cases
- [ ] Create QA calibration process (reviewers align on standards)

### Acceptance Criteria

- [ ] All mandatory checks implemented for P0 task families
- [ ] Quality signals scorable in QA UI
- [ ] Pass/fail determination automated where possible
- [ ] Quality score visible in acceptance flow
- [ ] QA can add notes for revision requests

---

## Appendix: Quick Reference Card

| Task Family | Key Mandatory Checks | Key Quality Signals |
|-------------|---------------------|---------------------|
| cold_outreach | CTA present, professional tone, no spam | Personalized opener, clear value prop |
| email_draft | Addresses objective, matches tone | Clear structure, concise |
| follow_up | References context, not pushy | Adds new value, provides easy out |
| response_draft | Addresses all points, matches tone | Organized, anticipates follow-ups |
| template_creation | Variables marked, instructions included | Minimal variables, example included |
| email_campaign | Sequence complete, logical progression | Value builds, no repetition |
