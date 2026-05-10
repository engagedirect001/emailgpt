# PRD: Brokered Email Intake, Task Spec Extraction, and Clarification Loop

**Issue:** EMA-PRD-01  
**Author:** Chief of Staff  
**Date:** 2026-04-30  
**Status:** Draft  

---

## 1. Overview

This PRD defines the end-to-end intake pipeline for **assistant@emailgpt.io** — the brokered email address that receives task requests from external requesters and routes them to the EMA (Email Marketing Agent) network for execution.

### 1.1 Problem Statement

Requesters send unstructured or semi-structured emails to `assistant@emailgpt.io`. These emails must be:
1. Ingested reliably
2. Parsed into a structured **Task Spec**
3. Validated for completeness (acceptance criteria, constraints)
4. Clarified with the requester if underspecified (max 2 rounds)
5. Handed off for quote generation

Without a robust intake pipeline, task requests will fail silently, generate incorrect quotes, or require excessive human intervention.

### 1.2 Success Metrics

| Metric | Target |
|--------|--------|
| Parse success rate | ≥ 95% of well-formed requests |
| Clarification loops triggered | ≤ 30% of requests (ideally 10-15%) |
| Avg clarification rounds per request | < 1.2 |
| Time from email receipt to Task Spec ready | < 5 min (no clarification) / < 24h (with clarification) |
| Malformed request detection rate | ≥ 99% |

---

## 2. Data Model

### 2.1 Inbound Email

```typescript
interface InboundEmail {
  id: string;                    // UUID
  receivedAt: ISO8601;
  from: EmailAddress;
  to: EmailAddress[];            // Should include assistant@emailgpt.io
  cc?: EmailAddress[];
  subject: string;
  bodyText: string;
  bodyHtml?: string;
  attachments: Attachment[];
  threadId?: string;             // For reply threading
  inReplyTo?: string;            // Message-ID of parent
  headers: Record<string, string>;
}

interface Attachment {
  id: string;
  filename: string;
  mimeType: string;
  sizeBytes: number;
  storageRef: string;            // S3/GCS reference
  extractedText?: string;        // For PDFs, docs
  metadata?: Record<string, any>;
}
```

### 2.2 Task Spec

```typescript
interface TaskSpec {
  id: string;                    // UUID
  sourceEmailId: string;
  requesterId: string;           // Derived from email address
  createdAt: ISO8601;
  updatedAt: ISO8601;
  
  // Core task definition
  taskType: TaskType;            // "email_campaign", "cold_outreach", "newsletter", etc.
  objective: string;             // What the requester wants to achieve
  deliverables: Deliverable[];   // What artifacts to produce
  
  // Acceptance criteria
  acceptanceCriteria: AcceptanceCriterion[];
  
  // Constraints
  constraints: TaskConstraints;
  
  // Attachments & references
  attachmentRefs: string[];      // Attachment IDs
  externalUrls: string[];        // URLs mentioned in request
  
  // Pipeline state
  status: TaskSpecStatus;
  clarificationState?: ClarificationState;
  parseConfidence: number;       // 0-1 confidence score
  ambiguities: Ambiguity[];      // Detected ambiguities
  
  // Audit
  parseVersion: string;          // Parser version used
  parseLog: ParseLogEntry[];
}

type TaskSpecStatus = 
  | "parsing"
  | "needs_clarification"
  | "awaiting_clarification_response"
  | "clarification_timeout"
  | "ready_for_quote"
  | "rejected"
  | "error";

interface AcceptanceCriterion {
  id: string;
  description: string;
  measurable: boolean;
  extractedFrom: "explicit" | "inferred" | "clarified";
  confidence: number;
}

interface TaskConstraints {
  deadline?: ISO8601;
  budget?: { amount: number; currency: string };
  volumeTarget?: { min?: number; max?: number; unit: string };
  tone?: string;
  brandGuidelines?: string;
  exclusions?: string[];
  requiredTools?: string[];
  prohibitedTools?: string[];
}

interface Deliverable {
  type: string;                  // "email_copy", "subject_lines", "campaign_report", etc.
  quantity?: number;
  format?: string;
  description?: string;
}
```

### 2.3 Clarification State

```typescript
interface ClarificationState {
  round: 1 | 2;
  questions: ClarificationQuestion[];
  sentAt: ISO8601;
  responseDeadline: ISO8601;
  responseReceivedAt?: ISO8601;
  responseEmailId?: string;
  parsedAnswers?: Record<string, string>;
}

interface ClarificationQuestion {
  id: string;
  category: "objective" | "deliverable" | "constraint" | "acceptance" | "attachment";
  question: string;
  required: boolean;
  defaultValue?: string;
  choices?: string[];            // For multiple-choice clarifications
}

interface Ambiguity {
  field: string;
  issue: string;
  suggestedQuestion?: string;
  severity: "blocking" | "degraded" | "minor";
}
```

---

## 3. Service Architecture

### 3.1 Service Boundaries

```
┌─────────────────────────────────────────────────────────────────┐
│                      Email Ingestion Service                     │
│  - Receives from email provider webhook/polling                  │
│  - Validates sender, spam filtering                              │
│  - Stores raw email, extracts attachments                        │
│  - Emits InboundEmailReceived event                              │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Task Parser Service                         │
│  - Consumes InboundEmailReceived                                 │
│  - Runs LLM-based extraction pipeline                            │
│  - Produces TaskSpec with confidence scores                      │
│  - Detects ambiguities, missing fields                           │
│  - Emits TaskSpecCreated or TaskSpecNeedsClarification           │
└──────────────────────────┬──────────────────────────────────────┘
                           │
              ┌────────────┴────────────┐
              │                         │
              ▼                         ▼
┌─────────────────────────┐  ┌─────────────────────────────────────┐
│   Clarification Service  │  │         Quote Generation Service    │
│  - Sends clarification   │  │  (Downstream - not in this PRD)     │
│    emails                │  │                                     │
│  - Tracks response       │  │                                     │
│    windows               │  │                                     │
│  - Merges answers        │  │                                     │
│  - Max 2 rounds          │  │                                     │
└──────────────────────────┘  └─────────────────────────────────────┘
```

### 3.2 API Endpoints

#### Email Ingestion Service

```
POST /api/v1/intake/webhook
  - Receives email provider webhooks
  - Returns 202 Accepted immediately
  - Async processing

GET /api/v1/intake/emails/{id}
  - Returns InboundEmail record

GET /api/v1/intake/emails/{id}/attachments/{attachmentId}
  - Returns attachment metadata + signed download URL
```

#### Task Parser Service

```
POST /api/v1/taskspecs
  - Manual trigger for parsing an email
  - Body: { emailId: string }
  - Returns TaskSpec

GET /api/v1/taskspecs/{id}
  - Returns TaskSpec with current state

GET /api/v1/taskspecs?status={status}&requesterId={id}
  - List/filter task specs

PATCH /api/v1/taskspecs/{id}
  - Update task spec (e.g., after clarification merge)
```

#### Clarification Service

```
POST /api/v1/clarifications
  - Initiates clarification round
  - Body: { taskSpecId: string, questions: ClarificationQuestion[] }
  - Sends email, returns ClarificationState

GET /api/v1/clarifications/{taskSpecId}
  - Returns current clarification state

POST /api/v1/clarifications/{taskSpecId}/response
  - Webhook for clarification response received
  - Triggers answer parsing and TaskSpec update
```

---

## 4. Intake Pipeline Flow

### 4.1 Happy Path

```
1. Email arrives at assistant@emailgpt.io
2. Email Ingestion Service:
   a. Validates sender (not spam, not blocked)
   b. Stores email record
   c. Extracts attachments to object storage
   d. Runs OCR/text extraction on PDFs
   e. Emits InboundEmailReceived event
3. Task Parser Service:
   a. Receives event
   b. Runs LLM extraction:
      - Task type classification
      - Objective extraction
      - Deliverables identification
      - Acceptance criteria extraction
      - Constraints parsing
      - Attachment relevance assessment
   c. Calculates parse confidence
   d. If confidence ≥ 0.85 and no blocking ambiguities:
      - Status → ready_for_quote
      - Emit TaskSpecReady event
   e. Else:
      - Status → needs_clarification
      - Generate clarification questions
      - Emit TaskSpecNeedsClarification event
4. Quote Generation Service picks up TaskSpecReady events
```

### 4.2 Clarification Path

```
1. TaskSpecNeedsClarification event received
2. Clarification Service:
   a. Generates clarification email
   b. Sends to requester
   c. Status → awaiting_clarification_response
   d. Sets response deadline (default: 48h)
3. Requester replies to clarification email
4. Email Ingestion recognizes reply (thread matching)
5. Clarification Service:
   a. Parses answers from reply
   b. Merges into TaskSpec
   c. Re-runs confidence calculation
   d. If still unclear AND round < 2:
      - Increment round
      - Generate round 2 questions
      - Repeat from step 2
   e. If round == 2 or confidence now sufficient:
      - Status → ready_for_quote OR rejected
      - Emit appropriate event
6. If response deadline passes:
   a. Status → clarification_timeout
   b. Emit TaskSpecTimedOut event
   c. Send timeout notification to requester
```

---

## 5. Error Handling

### 5.1 Malformed Request Detection

| Error Type | Detection | Response |
|------------|-----------|----------|
| Empty body | No parseable content | Reject with "Please provide task details" |
| Wrong recipient | Not for assistant@ | Ignore or forward |
| Spam | Spam score > threshold | Silent drop, log |
| Blocked sender | On blocklist | Silent drop, log |
| Oversized attachments | > 25MB total | Reject with size guidance |
| Unsupported attachment type | Executable, archive | Reject with allowed types |
| Circular reference | Reply to own clarification | Detect and handle gracefully |

### 5.2 Parse Failures

| Failure | Handling |
|---------|----------|
| LLM timeout | Retry 2x, then queue for manual review |
| LLM refusal | Flag for content review |
| Contradictory requirements | Generate clarification question |
| Multiple distinct tasks | Split into separate TaskSpecs |
| No discernible task | Send "Could you clarify what you'd like us to do?" |

### 5.3 Clarification Failures

| Failure | Handling |
|---------|----------|
| Response timeout | Mark timeout, notify requester, offer retry |
| Unhelpful response | "Thank you, but we still need..." (counts as round) |
| Max rounds exceeded | Move to manual review queue |
| Requester asks to cancel | Mark rejected, confirm cancellation |

---

## 6. Attachment Handling

### 6.1 Supported Types

| Category | Types | Processing |
|----------|-------|------------|
| Documents | PDF, DOCX, TXT, MD | Text extraction, store original |
| Images | PNG, JPG, GIF | Store, optional OCR |
| Spreadsheets | XLSX, CSV | Parse structure, extract data |
| Presentations | PPTX | Extract text per slide |

### 6.2 Processing Pipeline

```
1. Extract attachment from email
2. Validate type and size
3. Upload to object storage
4. Queue for processing:
   a. PDF → OCR + text extraction
   b. DOCX → pandoc conversion
   c. Images → optional OCR
   d. Spreadsheets → parse to JSON
5. Store extracted text/data
6. Link to TaskSpec
```

### 6.3 Size Limits

- Single attachment: 10MB
- Total per email: 25MB
- If exceeded: Reject with guidance to use file sharing link

---

## 7. Security & Privacy

### 7.1 Data Handling

- All emails encrypted at rest (AES-256)
- Attachments encrypted in object storage
- PII detection and flagging
- Retention: 90 days after task completion, then archive

### 7.2 Access Control

- Only intake services can write to email/taskspec tables
- Downstream services read via API with service tokens
- Audit logging on all access

### 7.3 Spam & Abuse Prevention

- Rate limiting: 10 requests/hour per sender (initially)
- Spam filtering via provider + custom rules
- Blocklist for abusive senders
- Content moderation for illegal/harmful requests

---

## 8. Observability

### 8.1 Metrics

```
intake_emails_received_total{status="accepted|rejected|spam"}
intake_parse_duration_seconds
intake_parse_confidence_histogram
intake_clarification_rounds_histogram
intake_clarification_timeout_total
intake_taskspec_status{status="..."}
```

### 8.2 Alerts

| Condition | Severity | Action |
|-----------|----------|--------|
| Parse failure rate > 10% | Warning | Investigate LLM issues |
| Avg parse time > 30s | Warning | Scale or optimize |
| Clarification timeout rate > 50% | Info | Review question quality |
| Spam rate spike | Warning | Check email config |

---

## 9. Launch Checklist

- [ ] Email provider integration (SendGrid/Postmark)
- [ ] Object storage for attachments (S3)
- [ ] LLM extraction prompts tested and tuned
- [ ] Clarification email templates approved
- [ ] Rate limiting configured
- [ ] Monitoring dashboards deployed
- [ ] Runbook for common failures documented
- [ ] Load testing completed (target: 100 emails/hour)

---

## 10. Open Questions

1. **Pricing visibility in intake?** Should we surface preliminary pricing during clarification, or wait until formal quote?
2. **Multi-language support?** Initial scope: English only. Timeline for expansion?
3. **Requester identity verification?** Beyond email validation, any KYC requirements?
4. **SLA for clarification response?** 48h default — configurable per requester tier?

---

## Appendix A: Example Task Spec Extraction

**Input Email:**
```
Subject: Need email campaign for product launch

Hi,

We're launching our new SaaS product on June 15th and need a 3-email 
drip campaign to our existing customers (about 5,000 contacts). 

The emails should:
- Announce the new features
- Offer early access discount (20% off)
- Drive sign-ups for the launch webinar

Budget is around $500. Need drafts by June 1st.

Attached is our brand guidelines PDF.

Thanks,
Sarah
```

**Extracted Task Spec:**
```json
{
  "taskType": "email_campaign",
  "objective": "Launch drip campaign for new SaaS product to existing customers",
  "deliverables": [
    { "type": "email_copy", "quantity": 3, "description": "Drip campaign emails" }
  ],
  "acceptanceCriteria": [
    { "description": "Announce new features", "measurable": false, "extractedFrom": "explicit" },
    { "description": "Include 20% early access discount offer", "measurable": true, "extractedFrom": "explicit" },
    { "description": "Include webinar sign-up CTA", "measurable": true, "extractedFrom": "explicit" }
  ],
  "constraints": {
    "deadline": "2026-06-01",
    "budget": { "amount": 500, "currency": "USD" },
    "volumeTarget": { "min": 5000, "max": 5000, "unit": "contacts" }
  },
  "parseConfidence": 0.92,
  "ambiguities": []
}
```
