# Canonical Alpha Task Spec Schema & Clarification Prompts

**Issue:** EMA-32  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Implementation-Ready  

---

## 1. Overview

This document defines the single source-of-truth task specification schema for EmailGPT alpha, plus the exact clarification prompts and decision rules for the max-2-round clarification loop.

**Design Principles:**
1. Minimal required fields — infer what you can
2. Explicit over implicit — no hidden magic
3. Implementation-ready — CTO can build from this directly

---

## 2. Canonical Task Spec Schema

```typescript
interface TaskSpec {
  // === IDENTITY ===
  id: string;                          // UUID, system-generated
  version: number;                     // Increments on each clarification round
  createdAt: ISO8601;
  updatedAt: ISO8601;
  
  // === SOURCE ===
  source: {
    channel: "email";                  // Alpha: email only
    messageId: string;                 // Original email message ID
    threadId?: string;                 // Email thread ID if part of conversation
    senderEmail: string;
    senderName?: string;
    receivedAt: ISO8601;
    rawBody: string;                   // Original email body (for audit)
  };
  
  // === OBJECTIVE (Required) ===
  objective: {
    summary: string;                   // 1-2 sentence task summary
    taskType: TaskType;                // Classified task type
    intent: string;                    // What the user wants to achieve
    successCriteria?: string;          // User-stated success definition
  };
  
  // === DELIVERABLE (Required) ===
  deliverable: {
    type: DeliverableType;
    format: DeliverableFormat;
    quantity?: number;                 // e.g., "5 emails", "1 template"
    description: string;               // What will be delivered
  };
  
  // === DEADLINE (Inferred if not stated) ===
  deadline: {
    requestedAt?: ISO8601;             // User-stated deadline
    inferredAt: ISO8601;               // System-inferred deadline
    source: "explicit" | "inferred";
    urgency: "asap" | "standard" | "flexible";
  };
  
  // === CONSTRAINTS (Optional) ===
  constraints: {
    tone?: ToneType;
    length?: LengthConstraint;
    audience?: string;
    brandVoice?: string;
    mustInclude?: string[];            // Required elements
    mustExclude?: string[];            // Prohibited elements
    language?: string;                 // Default: "en"
    other?: string[];                  // Free-form constraints
  };
  
  // === INPUTS (Optional) ===
  inputs: {
    attachments?: Attachment[];
    references?: string[];             // URLs, prior emails
    context?: string;                  // Background info
    examples?: string[];               // Sample outputs user provided
    recipients?: Recipient[];          // For outreach tasks
  };
  
  // === ACCEPTANCE CRITERIA (Inferred if not stated) ===
  acceptance: {
    criteria: AcceptanceCriterion[];
    source: "explicit" | "inferred" | "hybrid";
  };
  
  // === PROCESSING STATE ===
  parsing: {
    confidence: number;                // 0-1, overall parse confidence
    clarificationRound: 0 | 1 | 2;     // Current round (0 = no clarification yet)
    clarificationNeeded: boolean;
    missingFields: string[];           // Fields that need clarification
    ambiguousFields: string[];         // Fields with low confidence
  };
  
  // === PRICING INPUTS ===
  pricing: {
    estimatedComplexity: "low" | "medium" | "high";
    estimatedVolumeUnits: number;      // Normalized volume metric
    riskFactors: string[];
  };
}
```

### 2.1 Enums

```typescript
type TaskType =
  | "email_draft"              // Draft a single email
  | "email_campaign"           // Multi-email sequence
  | "cold_outreach"            // Outbound prospecting
  | "follow_up"                // Follow-up to prior conversation
  | "response_draft"           // Reply to received email
  | "template_creation"        // Reusable template
  | "list_generation"          // Find contacts/leads
  | "other";                   // Catch-all

type DeliverableType =
  | "email_copy"               // Email body text
  | "email_sequence"           // Ordered set of emails
  | "template"                 // Reusable template with variables
  | "contact_list"             // List of contacts
  | "report"                   // Analysis/summary document
  | "other";

type DeliverableFormat =
  | "plain_text"
  | "html"
  | "markdown"
  | "csv"
  | "json";

type ToneType =
  | "formal"
  | "professional"
  | "casual"
  | "friendly"
  | "urgent"
  | "persuasive"
  | "informative";

interface LengthConstraint {
  type: "words" | "sentences" | "paragraphs";
  min?: number;
  max?: number;
  target?: number;
}

interface Attachment {
  filename: string;
  mimeType: string;
  size: number;
  url: string;                         // Internal storage URL
}

interface Recipient {
  email?: string;
  name?: string;
  company?: string;
  role?: string;
  context?: string;                    // Relationship context
}

interface AcceptanceCriterion {
  id: string;
  description: string;
  type: "required" | "nice_to_have";
  verifiable: boolean;                 // Can be checked automatically
  source: "explicit" | "inferred";
}
```

---

## 3. Field Requirements

### 3.1 Required Fields

| Field | Required | Source |
|-------|----------|--------|
| `source.*` | Yes | System-captured |
| `objective.summary` | Yes | Parsed or clarified |
| `objective.taskType` | Yes | Classified |
| `objective.intent` | Yes | Parsed or clarified |
| `deliverable.type` | Yes | Classified |
| `deliverable.format` | Yes | Inferred or clarified |
| `deliverable.description` | Yes | Parsed |
| `deadline.inferredAt` | Yes | Always inferred |
| `acceptance.criteria` | Yes | Explicit or inferred |

### 3.2 Inference Rules

| Field | Inference Rule |
|-------|----------------|
| `deadline.inferredAt` | If not explicit: +48h for standard, +24h for urgent keywords |
| `deadline.urgency` | "asap" if contains urgency keywords, else "standard" |
| `deliverable.format` | Default: plain_text; html if mentions "formatting" |
| `constraints.tone` | Infer from context or default to "professional" |
| `constraints.language` | Detect from email language, default "en" |
| `acceptance.criteria` | Generate 3-5 based on task type + deliverable |

### 3.3 Urgency Keywords

```
ASAP triggers: "urgent", "asap", "immediately", "today", "rush", 
               "time-sensitive", "deadline", "EOD", "end of day"

Flexible triggers: "when you can", "no rush", "whenever", 
                   "low priority", "not urgent"
```

---

## 4. Clarification Loop

### 4.1 Decision Tree

```
┌─────────────────────────────────────────────────────────────────┐
│                    CLARIFICATION DECISION TREE                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. Parse incoming email → TaskSpec v0                          │
│                                                                  │
│  2. Calculate confidence scores:                                 │
│     - objective_confidence                                       │
│     - deliverable_confidence                                     │
│     - overall_confidence = min(obj, del)                        │
│                                                                  │
│  3. Decision:                                                    │
│     IF overall_confidence >= 0.8:                               │
│       → PROCEED to quote (no clarification needed)              │
│     ELIF clarificationRound < 2:                                │
│       → CLARIFY (send clarification email)                      │
│     ELSE:                                                        │
│       → PROCEED with best-effort spec + risk flag               │
│                                                                  │
│  4. On clarification response:                                   │
│     - Merge new info into TaskSpec                              │
│     - Increment clarificationRound                              │
│     - Return to step 2                                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 4.2 Confidence Scoring

```typescript
interface ConfidenceScores {
  objective: number;       // 0-1
  deliverable: number;     // 0-1
  deadline: number;        // 0-1
  constraints: number;     // 0-1
  overall: number;         // min(objective, deliverable)
}

// Scoring factors
const scoringFactors = {
  objective: {
    hasExplicitIntent: 0.4,
    taskTypeClassified: 0.3,
    successCriteriaStated: 0.2,
    noAmbiguousPronouns: 0.1
  },
  deliverable: {
    typeIdentified: 0.4,
    formatClear: 0.2,
    quantityStated: 0.2,
    descriptionComplete: 0.2
  }
};
```

### 4.3 Clarification Triggers

| Trigger | Threshold | Clarification Focus |
|---------|-----------|---------------------|
| Unclear objective | confidence < 0.6 | What + Why |
| Missing deliverable type | confidence < 0.5 | What format/output |
| Ambiguous quantity | "some", "a few" | How many exactly |
| Conflicting constraints | detected conflict | Which takes priority |
| Missing recipient info | outreach task, no recipients | Who to contact |

---

## 5. Clarification Prompts

### 5.1 Prompt Templates

#### Round 1: Missing Objective Clarity

```
Subject: Re: {original_subject} — Quick clarification needed

Hi {sender_name},

Thanks for your request! To make sure we deliver exactly what you need, 
I have a quick question:

{clarification_question}

For example:
{example_clarification}

Just reply to this email with your answer, and we'll get started right away.

Thanks!
EmailGPT
```

#### Round 2: Final Clarification (if Round 1 insufficient)

```
Subject: Re: {original_subject} — One more detail

Hi {sender_name},

Almost there! Just need one more piece of information:

{clarification_question}

If I don't hear back within 24 hours, I'll proceed with my best 
interpretation: {default_assumption}

Reply to confirm or correct this.

Thanks!
EmailGPT
```

### 5.2 Clarification Question Bank

#### Objective Clarification

| Scenario | Question | Example |
|----------|----------|---------|
| Unclear intent | "What's the main goal of this {task_type}?" | "Are you looking to inform, persuade, or request action?" |
| Missing audience | "Who will be receiving this email?" | "Is this for customers, prospects, or internal team?" |
| Vague success | "How will you know if this worked?" | "Are you hoping for replies, clicks, or awareness?" |

#### Deliverable Clarification

| Scenario | Question | Example |
|----------|----------|---------|
| Unclear format | "What format works best for you?" | "Should I send plain text, formatted HTML, or a template you can edit?" |
| Missing quantity | "How many {deliverable_type} do you need?" | "Would you like 1 email or a sequence of 3-5?" |
| Unclear scope | "Should this cover {scope_a} or {scope_b}?" | "Just the initial outreach, or follow-ups too?" |

#### Constraint Clarification

| Scenario | Question | Example |
|----------|----------|---------|
| Missing tone | "What tone should this have?" | "More formal/professional, or casual/friendly?" |
| Conflicting asks | "I noticed you mentioned both X and Y — which is more important?" | "Short and punchy, or detailed and thorough?" |
| Missing context | "Any background I should know?" | "Is there a prior conversation or relationship to reference?" |

### 5.3 Question Selection Logic

```typescript
function selectClarificationQuestion(spec: TaskSpec): ClarificationQuestion {
  const missing = spec.parsing.missingFields;
  const ambiguous = spec.parsing.ambiguousFields;
  
  // Priority order: objective > deliverable > constraints
  if (missing.includes('objective.intent') || ambiguous.includes('objective')) {
    return questionBank.objective.unclearIntent;
  }
  if (missing.includes('deliverable.type') || ambiguous.includes('deliverable')) {
    return questionBank.deliverable.unclearFormat;
  }
  if (missing.includes('inputs.recipients') && spec.objective.taskType === 'cold_outreach') {
    return questionBank.deliverable.missingRecipients;
  }
  if (ambiguous.includes('constraints.tone')) {
    return questionBank.constraints.missingTone;
  }
  
  // Fallback: generic clarification
  return questionBank.generic.anythingElse;
}
```

---

## 6. Example Flows

### 6.1 Clear Request (No Clarification)

**Input Email:**
```
Subject: Need sales outreach email

Hi, I need a cold email to send to CTOs at fintech startups. 
Should be professional but not stuffy, around 150 words. 
I want to introduce our payment API and get a meeting.
Deadline: end of week.
```

**Parsed TaskSpec:**
```json
{
  "objective": {
    "summary": "Cold outreach email to fintech CTOs for meeting",
    "taskType": "cold_outreach",
    "intent": "Introduce payment API and secure meeting",
    "successCriteria": "Get a meeting"
  },
  "deliverable": {
    "type": "email_copy",
    "format": "plain_text",
    "quantity": 1,
    "description": "Cold email for CTO outreach"
  },
  "deadline": {
    "requestedAt": "2026-05-02T23:59:59Z",
    "inferredAt": "2026-05-02T23:59:59Z",
    "source": "explicit",
    "urgency": "standard"
  },
  "constraints": {
    "tone": "professional",
    "length": { "type": "words", "target": 150 },
    "audience": "CTOs at fintech startups"
  },
  "parsing": {
    "confidence": 0.92,
    "clarificationRound": 0,
    "clarificationNeeded": false,
    "missingFields": [],
    "ambiguousFields": []
  }
}
```

**Result:** Proceed directly to quote generation.

---

### 6.2 Vague Request (1 Clarification Round)

**Input Email:**
```
Subject: email help

Can you write some emails for me? It's for a project.
```

**Initial Parse (confidence: 0.35):**
- Missing: intent, task type, deliverable type, quantity, audience
- Triggers clarification

**Clarification Email Sent:**
```
Subject: Re: email help — Quick clarification needed

Hi,

Thanks for reaching out! To make sure I write exactly what you need, 
could you tell me:

What's the main goal of these emails — are you trying to reach out 
to new people, follow up with existing contacts, or something else?

For example:
- "I need to reach out to potential customers"
- "I need to follow up with people who signed up"
- "I need to respond to customer questions"

Just reply with a quick description and we'll get started!

EmailGPT
```

**User Response:**
```
Oh sorry - I need to reach out to investors for my startup. 
Maybe 3 different versions to test.
```

**Updated TaskSpec (confidence: 0.85):**
```json
{
  "objective": {
    "summary": "Investor outreach emails for startup fundraising",
    "taskType": "cold_outreach",
    "intent": "Reach investors for startup"
  },
  "deliverable": {
    "type": "email_copy",
    "format": "plain_text",
    "quantity": 3,
    "description": "3 variant cold emails for investor outreach"
  },
  "parsing": {
    "confidence": 0.85,
    "clarificationRound": 1,
    "clarificationNeeded": false
  }
}
```

**Result:** Proceed to quote generation.

---

## 7. Implementation Checklist

### For CTO (Engineering)

- [ ] Implement TaskSpec data model (Section 2)
- [ ] Build email parser → TaskSpec transformer
- [ ] Implement confidence scoring (Section 4.2)
- [ ] Build clarification decision engine (Section 4.1)
- [ ] Create email templates for clarification (Section 5.1)
- [ ] Implement question selection logic (Section 5.3)
- [ ] Build TaskSpec merger for clarification responses
- [ ] Add API endpoints:
  - `POST /api/v1/taskspecs` — Create from email
  - `GET /api/v1/taskspecs/{id}` — Retrieve
  - `PATCH /api/v1/taskspecs/{id}` — Update from clarification
  - `POST /api/v1/taskspecs/{id}/clarify` — Trigger clarification

### Acceptance Criteria

- [ ] Emails with confidence ≥0.8 proceed without clarification
- [ ] Emails with confidence <0.8 trigger clarification (max 2 rounds)
- [ ] Clarification questions are contextually appropriate
- [ ] TaskSpec merger correctly integrates clarification responses
- [ ] System handles no-response to clarification (proceeds with defaults after 24h)
- [ ] All TaskSpecs have valid acceptance criteria (explicit or inferred)

---

## Appendix A: Acceptance Criteria Inference

When user doesn't state acceptance criteria, infer based on task type:

| Task Type | Inferred Criteria |
|-----------|-------------------|
| email_draft | Clear subject line, appropriate tone, no errors, addresses objective |
| cold_outreach | Compelling hook, clear CTA, appropriate length, personalization ready |
| follow_up | References prior context, clear next step, appropriate urgency |
| response_draft | Addresses all points, appropriate tone, actionable |
| template_creation | Variables clearly marked, instructions included, reusable |

## Appendix B: Default Values

| Field | Default |
|-------|---------|
| `deadline.urgency` | "standard" |
| `deadline.inferredAt` | now + 48h |
| `constraints.tone` | "professional" |
| `constraints.language` | "en" |
| `deliverable.format` | "plain_text" |
| `deliverable.quantity` | 1 |
