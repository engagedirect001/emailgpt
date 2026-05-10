# Paid Alpha Intake Form & Task Specification Schema

**Issue:** EMA-64  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Implementation-Ready  

---

## 1. Overview

This document defines the minimum intake form and canonical task specification schema required to accept, route, and deliver paid alpha tasks reliably.

**Goal:** No paid task enters execution without enough structured information to quote, route, review, and accept it.

**Design principles:**
1. Keep intake short enough for real customers to complete.
2. Capture only the minimum needed to execute reliably.
3. Separate hard blockers from clarifiable gaps.
4. Produce one canonical task spec for ops, QA, and engineering.

---

## 2. Intake Form Structure

## 2.1 Customer-Facing Intake Form

### Section A: Contact & Account

| Field | Type | Required | Notes |
|------|------|----------|------|
| customer_name | text | Yes | Primary contact |
| customer_email | email | Yes | Delivery + approval contact |
| company_name | text | No | Helpful for context |
| role | text | No | Founder, sales lead, etc. |

### Section B: Task Request

| Field | Type | Required | Notes |
|------|------|----------|------|
| bundle_type | enum | Yes | A1, A2, A3, A4, A5 |
| task_title | text | Yes | Short human-readable label |
| objective | textarea | Yes | What outcome customer wants |
| target_audience | textarea | Yes | Who the emails are for |
| desired_call_to_action | text | Yes | Reply, book call, demo, etc. |
| urgency | enum | Yes | standard, urgent, flexible |
| requested_deadline | datetime | No | Optional explicit deadline |

### Section C: Inputs & Assets

| Field | Type | Required | Notes |
|------|------|----------|------|
| product_description | textarea | Yes | What customer is selling/offering |
| value_proposition | textarea | Yes | Why recipient should care |
| brand_or_tone_guidance | textarea | No | Voice/tone preferences |
| examples_of_good_copy | file/url list | No | Prior examples |
| source_materials | file/url list | No | Decks, docs, notes |
| links_to_reference | url list | No | Website, pricing, product |

### Section D: Task-Specific Fields

#### If bundle_type = A1 Cold Outreach Starter
| Field | Type | Required |
|------|------|----------|
| recipient_profile | textarea | Yes |
| personalization_inputs | textarea | No |

#### If bundle_type = A2 Follow-Up Sequence
| Field | Type | Required |
|------|------|----------|
| original_outreach_email | textarea/file | Yes |
| follow_up_goal | text | Yes |

#### If bundle_type = A3 Sales Email Template Pack
| Field | Type | Required |
|------|------|----------|
| sales_process_context | textarea | Yes |
| template_priorities | multi-select | Yes |

#### If bundle_type = A4 Investor Outreach Kit
| Field | Type | Required |
|------|------|----------|
| company_stage | enum | Yes |
| traction_metrics | textarea | Yes |
| round_details | textarea | Yes |
| investor_profile | textarea | Yes |

#### If bundle_type = A5 Customer Win-Back Campaign
| Field | Type | Required |
|------|------|----------|
| churn_context | textarea | Yes |
| offer_options | textarea | No |
| customer_segments | textarea | Yes |

### Section E: Constraints & Acceptance

| Field | Type | Required | Notes |
|------|------|----------|------|
| hard_constraints | textarea | No | Must include/exclude |
| legal_or_compliance_constraints | textarea | No | Industry limits |
| acceptance_notes | textarea | No | Customer-specific success conditions |
| revision_contact | email | No | If different from primary |

---

## 3. Canonical Paid Alpha TaskSpec Schema

```typescript
interface PaidAlphaTaskSpec {
  id: string;
  version: number;
  createdAt: ISO8601;
  updatedAt: ISO8601;

  customer: {
    name: string;
    email: string;
    companyName?: string;
    role?: string;
  };

  commercial: {
    bundleType: "A1" | "A2" | "A3" | "A4" | "A5";
    bundleName: string;
    priceUsd: number;
    revisionRoundsIncluded: number;    // default: 1
  };

  task: {
    title: string;
    objective: string;
    targetAudience: string;
    desiredCallToAction: string;
    urgency: "standard" | "urgent" | "flexible";
    requestedDeadline?: ISO8601;
    inferredDeadline: ISO8601;
  };

  contentContext: {
    productDescription: string;
    valueProposition: string;
    brandOrToneGuidance?: string;
    hardConstraints?: string[];
    legalOrComplianceConstraints?: string[];
  };

  assets: {
    examplesOfGoodCopy?: AssetRef[];
    sourceMaterials?: AssetRef[];
    referenceLinks?: string[];
  };

  bundleInputs:
    | A1ColdOutreachInputs
    | A2FollowUpInputs
    | A3TemplatePackInputs
    | A4InvestorOutreachInputs
    | A5WinBackInputs;

  acceptance: {
    standardCriteria: AcceptanceCriterion[];
    customerSpecificNotes?: string;
    deliveryContactEmail: string;
  };

  intakeDecision: {
    status: "ready" | "needs_clarification" | "blocked";
    blockingReasons: string[];
    clarificationQuestions: string[];
    operatorNotes?: string;
  };
}

interface AssetRef {
  name: string;
  type: "file" | "url" | "text";
  value: string;
}

interface AcceptanceCriterion {
  id: string;
  description: string;
  type: "mandatory" | "quality";
  source: "bundle_standard" | "customer_specific";
}

interface A1ColdOutreachInputs {
  type: "A1";
  recipientProfile: string;
  personalizationInputs?: string;
}

interface A2FollowUpInputs {
  type: "A2";
  originalOutreachEmail: string;
  followUpGoal: string;
}

interface A3TemplatePackInputs {
  type: "A3";
  salesProcessContext: string;
  templatePriorities: string[];
}

interface A4InvestorOutreachInputs {
  type: "A4";
  companyStage: "pre_seed" | "seed" | "series_a" | "series_b_plus";
  tractionMetrics: string;
  roundDetails: string;
  investorProfile: string;
}

interface A5WinBackInputs {
  type: "A5";
  churnContext: string;
  offerOptions?: string;
  customerSegments: string;
}
```

---

## 4. Required vs Optional Rules

## 4.1 Hard Required for Valid Intake

A paid alpha task cannot proceed unless all of the following exist:

- customer_name
- customer_email
- bundle_type
- task_title
- objective
- target_audience
- desired_call_to_action
- urgency
- product_description
- value_proposition
- all bundle-specific required fields

## 4.2 Optional but Useful

These improve quality but do not block intake:

- company_name
- role
- requested_deadline
- brand_or_tone_guidance
- examples_of_good_copy
- source_materials
- links_to_reference
- hard_constraints
- legal_or_compliance_constraints
- acceptance_notes
- revision_contact
- personalization_inputs (A1)
- offer_options (A5)

---

## 5. Intake Decision Rules

## 5.1 Ready

Mark intake as `ready` when:
- All hard required fields are present
- Bundle-specific required fields are present
- Objective and audience are understandable
- No direct contradictions in request

## 5.2 Needs Clarification

Mark intake as `needs_clarification` when task can likely proceed after a short operator follow-up.

Examples:
- Objective too vague: “Need some emails for outreach”
- CTA unclear: “Help us contact prospects”
- Tone ambiguous but non-critical
- Missing optional context that would materially improve quality

### Clarification SLA
- Operator sends clarification request within 2 business hours
- Customer gets max 1 structured clarification email before task is considered blocked

### Clarification Questions Examples
- “What do you want the recipient to do after reading this email?”
- “Who exactly is the audience for this outreach, by role or company type?”
- “Please paste the original outreach email so we can draft follow-ups against it.”

## 5.3 Blocked

Mark intake as `blocked` when execution cannot proceed safely or reliably.

Blocking conditions:
- Missing bundle_type
- Missing objective
- Missing target_audience
- Missing product_description or value_proposition
- Missing required bundle-specific fields
- Customer requests work outside bundle scope without choosing a different bundle
- Compliance-sensitive request with no usable constraints/context
- Contradictory instructions that would materially change output

### Blocked Response Template

```
We can’t start this task yet because we’re missing required inputs:
- [missing field 1]
- [missing field 2]

Please reply with those details and we’ll resume intake.
```

---

## 6. Bundle-to-Acceptance Mapping

## A1 Cold Outreach Starter
Standard criteria attached at intake:
- 3 distinct variants delivered
- 5 subject lines delivered
- Professional tone unless otherwise requested
- Clear CTA in each version

## A2 Follow-Up Sequence
Standard criteria attached at intake:
- 3 follow-up emails + 1 break-up email
- Each adds a new angle/value
- References original outreach context
- Timing guide included

## A3 Sales Email Template Pack
Standard criteria attached at intake:
- 5 templates delivered
- Variables clearly marked
- Usage guide included
- Sample/example included

## A4 Investor Outreach Kit
Standard criteria attached at intake:
- Cold outreach variants delivered
- Warm intro templates included
- Follow-up sequence included
- Investor update template included

## A5 Customer Win-Back Campaign
Standard criteria attached at intake:
- 4 win-back emails delivered
- Segmentation guide included
- Offer variants included where provided
- Survey email included

---

## 7. Operator Intake Workflow

```
1. New paid alpha order received
2. Operator reviews form submission
3. Validate hard required fields
4. Validate bundle-specific fields
5. Assign intake status:
   - Ready
   - Needs clarification
   - Blocked
6. Generate canonical PaidAlphaTaskSpec
7. Attach bundle-standard acceptance criteria
8. Pass to routing / execution
```

### Operator SLA
- Ready tasks validated within 1 business hour
- Clarification requests sent within 2 business hours
- Blocked tasks communicated within 2 business hours

---

## 8. Engineering Handoff Notes

### Product Requirements
- Intake UI should dynamically show bundle-specific fields based on bundle_type
- Required fields should be validated client-side and server-side
- Operator view should show missing required fields clearly
- Canonical TaskSpec should be stored as structured JSON, not free text only

### API Shape

```typescript
POST /api/intake/paid-alpha
GET /api/intake/paid-alpha/{id}
PATCH /api/intake/paid-alpha/{id}
POST /api/intake/paid-alpha/{id}/clarify
POST /api/intake/paid-alpha/{id}/approve
```

---

## 9. Acceptance Criteria for This Spec

- [ ] Every paid alpha bundle has a minimum valid intake definition
- [ ] Required vs optional fields are unambiguous
- [ ] Blocking vs clarifiable gaps are explicit
- [ ] Engineering can implement the form without guessing field behavior
- [ ] Ops can decide whether a task is ready, clarifiable, or blocked

---

## 10. Quick Reference

### Minimum Valid Intake =
Customer + Bundle + Objective + Audience + CTA + Product Context + Bundle-Specific Inputs

### Do Not Block For =
Tone guidance, examples, reference links, optional constraints

### Must Block For =
Missing objective, audience, bundle selection, product context, or required bundle inputs
