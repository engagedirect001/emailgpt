# EMA-17: Email Gateway & Spec Extractor Technical Specification

**Version:** 1.0  
**Status:** Draft  
**Date:** 2026-05-01  
**Owner:** CTO (ecf6deba-d33c-447b-93a7-7b7dbbe80b7b)  
**Timeline:** Alpha Ready Q3 2026

---

## 1. Executive Summary

This specification defines the technical architecture for the EmailGPT Email Gateway and Spec Extractor system — the critical intake layer that receives task requests at `assistant@emailgpt.io`, parses natural-language requests into structured Task Specs, and manages clarification loops before handoff to quote generation.

**Scope:**
- Inbound email processing at `assistant@emailgpt.io`
- Per-user reply threads with task_id routing tokens
- Spec extraction pipeline with LLM integration
- Intent parsing and acceptance criteria extraction
- Clarification loop state machine (max 2 rounds)
- Outbound email delivery and threading

**Related PRD Requirements:**
- FR-INGEST-001 through FR-INGEST-005 (Email Gateway)
- FR-SPEC-001 through FR-SPEC-004 (Spec Extractor)

---

## 2. Architecture Overview

```
┌─────────────────────────────────────────────────────────────────────┐
│                        INBOUND EMAIL FLOW                            │
│                                                                      │
│  ┌──────────────┐    ┌─────────────────┐    ┌───────────────────┐  │
│  │   External   │───►│  Email Gateway  │───►│  Token Router     │  │
│  │   Requester  │    │  (MX/Webhook)   │    │  (task_id parse)  │  │
│  └──────────────┘    └─────────────────┘    └─────────┬─────────┘  │
│                                                       │             │
│  ┌───────────────────────────────────────────────────┘             │
│  │                                                                  │
│  ▼                                                                  │
│  ┌─────────────────┐    ┌─────────────────┐    ┌────────────────┐  │
│  │  Spec Extractor │───►│ Clarification   │───►│  Quote Ready   │  │
│  │  (LLM Parse)    │    │ Loop Manager    │    │  Handoff       │  │
│  └─────────────────┘    └─────────────────┘    └────────────────┘  │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                       OUTBOUND EMAIL FLOW                            │
│                                                                      │
│  ┌─────────────────┐    ┌─────────────────┐    ┌────────────────┐  │
│  │  Response       │───►│  Thread Manager │───►│  Email Send    │  │
│  │  Composer       │    │  (token embed)  │    │  Service       │  │
│  └─────────────────┘    └─────────────────┘    └────────────────┘  │
│                                                                      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 3. Email Gateway Architecture

### 3.1 Inbound Email Processing (FR-INGEST-001 through FR-INGEST-005)

#### 3.1.1 MX Record Configuration

```dns
emailgpt.io.    IN MX 10 mx1.emailgpt.io.
emailgpt.io.    IN MX 20 mx2.emailgpt.io.

mx1.emailgpt.io. IN A  <primary-ip>
mx2.emailgpt.io. IN A  <secondary-ip>
```

#### 3.1.2 Email Ingestion Pipeline

```
┌─────────────────────────────────────────────────────────────────┐
│                    EMAIL INGESTION PIPELINE                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. MX Receive     ─────► SMTP server accepts connection        │
│       │                                                          │
│       ▼                                                          │
│  2. Spam Filter    ─────► SpamAssassin + custom rules           │
│       │                                                          │
│       ▼                                                          │
│  3. Sender Verify  ─────► SPF/DKIM/DMARC validation             │
│       │                                                          │
│       ▼                                                          │
│  4. Rate Limit     ─────► Per-sender throttling (EMA-10)        │
│       │                                                          │
│       ▼                                                          │
│  5. Parse & Store  ─────► Extract headers, body, attachments    │
│       │                                                          │
│       ▼                                                          │
│  6. Route Token    ─────► Check for task_id in address/headers  │
│       │                                                          │
│       ├─── New Request ────► Spec Extractor                     │
│       │                                                          │
│       └─── Reply ──────────► Clarification Merge                │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

#### 3.1.3 Inbound Email Schema

```typescript
interface InboundEmail {
  id: string;                      // UUID v7 (time-sortable)
  receivedAt: ISO8601;
  rawMessageId: string;            // RFC 5322 Message-ID
  
  // Envelope
  envelopeFrom: string;
  envelopeTo: string[];
  
  // Headers
  from: EmailAddress;
  to: EmailAddress[];
  cc?: EmailAddress[];
  replyTo?: EmailAddress;
  subject: string;
  
  // Body
  bodyText: string;
  bodyHtml?: string;
  
  // Attachments
  attachments: Attachment[];
  totalAttachmentSize: number;
  
  // Threading
  threadId?: string;
  inReplyTo?: string;
  references?: string[];
  
  // Routing
  routingToken?: RoutingToken;
  isReply: boolean;
  
  // Validation
  spfResult: 'pass' | 'fail' | 'softfail' | 'neutral' | 'none';
  dkimResult: 'pass' | 'fail' | 'none';
  dmarcResult: 'pass' | 'fail' | 'none';
  spamScore: number;
  
  // Audit
  sourceIp: string;
  processingLog: ProcessingLogEntry[];
}

interface EmailAddress {
  address: string;
  displayName?: string;
  domain: string;
}

interface Attachment {
  id: string;
  filename: string;
  mimeType: string;
  sizeBytes: number;
  contentHash: string;            // SHA-256
  storageRef: string;             // S3/GCS object key
  extractedText?: string;
  ocrComplete: boolean;
  metadata?: Record<string, any>;
}

interface ProcessingLogEntry {
  stage: string;
  timestamp: ISO8601;
  duration_ms: number;
  result: 'pass' | 'fail' | 'skip';
  details?: Record<string, any>;
}
```

### 3.2 Task ID Routing Token Design

#### 3.2.1 Token Format

Routing tokens enable reply threading back to the originating task. Two mechanisms are supported:

**Mechanism 1: Plus-Addressed Tokens**
```
assistant+task_<base32_encoded_payload>@emailgpt.io

Example:
assistant+task_JBSWY3DPEHPK3PXP@emailgpt.io
```

**Mechanism 2: Subdomain Tokens**
```
<task_token>.assistant@emailgpt.io

Example:
t-abc123def.assistant@emailgpt.io
```

**Mechanism 3: Custom Header (Primary)**
```
X-EmailGPT-Task-ID: task_01HZ4X...
X-EmailGPT-Thread-ID: thread_01HZ4X...
```

#### 3.2.2 Token Payload Structure

```typescript
interface RoutingToken {
  version: 1;
  taskId: string;                  // UUID
  threadId: string;                // UUID
  requesterId: string;             // Requester identifier
  clarificationRound?: number;     // 0, 1, or 2
  expiresAt: ISO8601;              // Token expiration (7 days default)
  hmac: string;                    // HMAC-SHA256 signature
}

// Token encoding: Base32(JSON(RoutingToken))
// Max token length: 64 chars (fits email address constraints)
```

#### 3.2.3 Token Generation

```python
import hmac
import hashlib
import base64
from datetime import datetime, timedelta

def generate_routing_token(
    task_id: str,
    thread_id: str, 
    requester_id: str,
    clarification_round: int = 0,
    expires_in_days: int = 7
) -> str:
    payload = {
        "v": 1,
        "tid": task_id[:12],           # Truncated task ID
        "thd": thread_id[:8],          # Truncated thread ID
        "rid": requester_id[:8],       # Truncated requester ID
        "cr": clarification_round,
        "exp": int((datetime.utcnow() + timedelta(days=expires_in_days)).timestamp())
    }
    
    payload_bytes = json.dumps(payload, separators=(',', ':')).encode()
    signature = hmac.new(
        SECRET_KEY,
        payload_bytes,
        hashlib.sha256
    ).digest()[:8]
    
    token_bytes = payload_bytes + signature
    return base64.b32encode(token_bytes).decode().rstrip('=').lower()

def validate_routing_token(token: str) -> Optional[RoutingToken]:
    try:
        # Decode and validate HMAC
        token_bytes = base64.b32decode(token.upper() + '=' * (-len(token) % 8))
        payload_bytes = token_bytes[:-8]
        signature = token_bytes[-8:]
        
        expected_sig = hmac.new(
            SECRET_KEY,
            payload_bytes,
            hashlib.sha256
        ).digest()[:8]
        
        if not hmac.compare_digest(signature, expected_sig):
            return None
            
        payload = json.loads(payload_bytes)
        
        # Check expiration
        if payload['exp'] < datetime.utcnow().timestamp():
            return None
            
        return RoutingToken(**payload)
    except Exception:
        return None
```

#### 3.2.4 Reply Threading Logic

```
┌─────────────────────────────────────────────────────────────────┐
│                    REPLY ROUTING DECISION TREE                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  1. Check To: address for plus-addressed token                  │
│     └── assistant+task_XXX@emailgpt.io ──► Extract token        │
│                                                                  │
│  2. Check In-Reply-To header                                    │
│     └── Lookup Message-ID in sent_emails table                  │
│         └── Found ──► Get task_id from sent email               │
│                                                                  │
│  3. Check References header (chain)                             │
│     └── Walk chain, find first matching sent email              │
│                                                                  │
│  4. Check X-EmailGPT-Task-ID header                             │
│     └── Direct task routing (trusted internal only)             │
│                                                                  │
│  5. Check Subject line for [Task: XXX] pattern                  │
│     └── Parse embedded task reference                           │
│                                                                  │
│  6. No routing token found                                      │
│     └── Create new task, new thread                             │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 3.3 Outbound Email Flow

#### 3.3.1 Outbound Email Schema

```typescript
interface OutboundEmail {
  id: string;                      // UUID
  taskId: string;
  threadId: string;
  
  // Addressing
  from: EmailAddress;              // assistant@emailgpt.io or subdomain
  replyTo: EmailAddress;           // Includes routing token
  to: EmailAddress[];
  cc?: EmailAddress[];
  
  // Content
  subject: string;
  bodyText: string;
  bodyHtml?: string;
  attachments?: OutboundAttachment[];
  
  // Threading
  messageId: string;               // Generated Message-ID
  inReplyTo?: string;              // Parent Message-ID
  references?: string[];           // Thread chain
  
  // Headers
  customHeaders: Record<string, string>;
  
  // Delivery
  status: 'queued' | 'sending' | 'sent' | 'failed' | 'bounced';
  sentAt?: ISO8601;
  deliveryAttempts: DeliveryAttempt[];
  
  // Type
  emailType: 'clarification' | 'quote' | 'status_update' | 'completion' | 'error';
}

interface DeliveryAttempt {
  attemptedAt: ISO8601;
  provider: string;
  providerMessageId?: string;
  status: 'success' | 'temporary_failure' | 'permanent_failure';
  errorCode?: string;
  errorMessage?: string;
}
```

#### 3.3.2 Email Composition Rules

```typescript
function composeReplyEmail(
  task: TaskSpec,
  emailType: string,
  content: EmailContent
): OutboundEmail {
  const routingToken = generateRoutingToken(
    task.id,
    task.threadId,
    task.requesterId,
    task.clarificationState?.round || 0
  );
  
  return {
    from: {
      address: 'assistant@emailgpt.io',
      displayName: 'EmailGPT Assistant'
    },
    replyTo: {
      address: `assistant+task_${routingToken}@emailgpt.io`,
      displayName: 'EmailGPT Assistant'
    },
    to: [{ address: task.requesterEmail }],
    subject: formatSubject(task, emailType),
    messageId: generateMessageId(),
    inReplyTo: task.lastInboundMessageId,
    references: task.messageReferences,
    customHeaders: {
      'X-EmailGPT-Task-ID': task.id,
      'X-EmailGPT-Thread-ID': task.threadId,
      'X-EmailGPT-Email-Type': emailType,
      'List-Unsubscribe': `<mailto:unsubscribe+${routingToken}@emailgpt.io>`
    },
    ...content
  };
}
```

---

## 4. Spec Extractor Pipeline

### 4.1 Extraction Architecture (FR-SPEC-001 through FR-SPEC-004)

```
┌─────────────────────────────────────────────────────────────────┐
│                    SPEC EXTRACTION PIPELINE                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌───────────────┐                                              │
│  │ Inbound Email │                                              │
│  └───────┬───────┘                                              │
│          │                                                       │
│          ▼                                                       │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │ Stage 1: PREPROCESSING                                     │  │
│  │  • Text normalization (encoding, whitespace)               │  │
│  │  • Quote removal (previous emails in thread)               │  │
│  │  • Signature detection and removal                         │  │
│  │  • Attachment text extraction (OCR if needed)              │  │
│  └───────────────────────────────────────────────────────────┘  │
│          │                                                       │
│          ▼                                                       │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │ Stage 2: INTENT CLASSIFICATION                             │  │
│  │  • Primary intent (new_task, clarification_response,       │  │
│  │    cancellation, status_inquiry, other)                    │  │
│  │  • Task type classification                                │  │
│  │  • Urgency detection                                       │  │
│  └───────────────────────────────────────────────────────────┘  │
│          │                                                       │
│          ▼                                                       │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │ Stage 3: ENTITY EXTRACTION                                 │  │
│  │  • Objective/goal extraction                               │  │
│  │  • Deliverables identification                             │  │
│  │  • Constraints parsing (deadline, budget, volume)          │  │
│  │  • Acceptance criteria extraction                          │  │
│  │  • Required inputs identification                          │  │
│  └───────────────────────────────────────────────────────────┘  │
│          │                                                       │
│          ▼                                                       │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │ Stage 4: CONFIDENCE SCORING & AMBIGUITY DETECTION          │  │
│  │  • Per-field confidence scores                             │  │
│  │  • Contradiction detection                                 │  │
│  │  • Missing required field identification                   │  │
│  │  • Ambiguity categorization                                │  │
│  └───────────────────────────────────────────────────────────┘  │
│          │                                                       │
│          ▼                                                       │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │ Stage 5: TASK SPEC ASSEMBLY                                │  │
│  │  • Combine extracted entities                              │  │
│  │  • Generate clarification questions if needed              │  │
│  │  • Calculate overall parse confidence                      │  │
│  │  • Emit TaskSpec or trigger clarification                  │  │
│  └───────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 4.2 Task Spec Data Model

```typescript
interface TaskSpec {
  id: string;                      // UUID v7
  sourceEmailId: string;
  requesterId: string;
  requesterEmail: string;
  threadId: string;
  
  createdAt: ISO8601;
  updatedAt: ISO8601;
  
  // Classification
  intent: TaskIntent;
  taskType: TaskType;
  taskFamily: string;              // Maps to EMA-PRD-03 routing
  
  // Core extraction
  objective: ExtractedField<string>;
  deliverables: ExtractedField<Deliverable[]>;
  acceptanceCriteria: ExtractedField<AcceptanceCriterion[]>;
  constraints: ExtractedField<TaskConstraints>;
  requiredInputs: ExtractedField<RequiredInput[]>;
  
  // Attachments
  attachmentRefs: AttachmentRef[];
  
  // Quality metrics
  parseConfidence: number;         // 0.0 - 1.0
  ambiguities: Ambiguity[];
  fieldConfidences: Record<string, number>;
  
  // State machine
  status: TaskSpecStatus;
  clarificationState?: ClarificationState;
  
  // Audit trail
  parseVersion: string;
  llmModel: string;
  parseLog: ParseLogEntry[];
  
  // Downstream
  quotingReady: boolean;
  routingDecision?: RoutingDecision;
}

interface ExtractedField<T> {
  value: T;
  confidence: number;
  source: 'explicit' | 'inferred' | 'clarified' | 'default';
  sourceText?: string;
  sourceLocation?: { start: number; end: number };
}

type TaskIntent = 
  | 'new_task'
  | 'clarification_response'
  | 'modification'
  | 'cancellation'
  | 'status_inquiry'
  | 'feedback'
  | 'other';

type TaskType = 
  | 'email_campaign'
  | 'cold_outreach'
  | 'newsletter'
  | 'email_sequence'
  | 'single_email'
  | 'email_template'
  | 'research'
  | 'writing'
  | 'other';

type TaskSpecStatus = 
  | 'parsing'
  | 'parsed'
  | 'needs_clarification'
  | 'awaiting_clarification'
  | 'clarification_received'
  | 'clarification_timeout'
  | 'ready_for_quote'
  | 'rejected'
  | 'cancelled'
  | 'error';

interface AcceptanceCriterion {
  id: string;
  description: string;
  measurable: boolean;
  metric?: string;
  targetValue?: string;
  extractedFrom: 'explicit' | 'inferred' | 'clarified';
  confidence: number;
}

interface TaskConstraints {
  deadline?: {
    value: ISO8601;
    flexibility: 'hard' | 'soft' | 'preferred';
    confidence: number;
  };
  budget?: {
    amount: number;
    currency: string;
    flexibility: 'fixed' | 'range' | 'approximate';
    confidence: number;
  };
  volumeTarget?: {
    min?: number;
    max?: number;
    unit: string;
    confidence: number;
  };
  tone?: string;
  brandGuidelines?: string;
  exclusions?: string[];
  requiredTools?: string[];
  prohibitedTools?: string[];
}

interface RequiredInput {
  id: string;
  name: string;
  description: string;
  provided: boolean;
  attachmentId?: string;
  externalUrl?: string;
}

interface Ambiguity {
  id: string;
  field: string;
  issue: string;
  severity: 'blocking' | 'degraded' | 'minor';
  suggestedQuestion: string;
  choices?: string[];
  resolved: boolean;
  resolution?: string;
}
```

### 4.3 LLM Integration for Intent Parsing

#### 4.3.1 Model Configuration

```typescript
interface LLMConfig {
  // Primary model for extraction
  extractionModel: {
    provider: 'anthropic' | 'openai';
    model: 'claude-3-sonnet' | 'gpt-4-turbo';
    temperature: 0.1;
    maxTokens: 4096;
  };
  
  // Fast model for classification
  classificationModel: {
    provider: 'anthropic' | 'openai';
    model: 'claude-3-haiku' | 'gpt-4o-mini';
    temperature: 0.0;
    maxTokens: 256;
  };
  
  // Retry configuration
  maxRetries: 3;
  retryDelayMs: 1000;
  timeoutMs: 30000;
}
```

#### 4.3.2 Extraction Prompt Template

```typescript
const SPEC_EXTRACTION_PROMPT = `
You are a task specification extractor for an email marketing service. 
Analyze the following email and extract a structured task specification.

<email>
From: {{from}}
Subject: {{subject}}
Date: {{date}}

{{body}}
</email>

{{#if attachments}}
<attachments>
{{#each attachments}}
- {{filename}} ({{mimeType}}): {{extractedText}}
{{/each}}
</attachments>
{{/if}}

Extract the following information in JSON format:

{
  "intent": "new_task|clarification_response|modification|cancellation|status_inquiry|other",
  "taskType": "email_campaign|cold_outreach|newsletter|email_sequence|single_email|research|writing|other",
  "objective": {
    "value": "Clear statement of what the requester wants to achieve",
    "confidence": 0.0-1.0,
    "sourceText": "Quote from email supporting this extraction"
  },
  "deliverables": [
    {
      "type": "email_copy|subject_lines|template|report|etc",
      "quantity": number or null,
      "description": "Details about this deliverable"
    }
  ],
  "acceptanceCriteria": [
    {
      "description": "Criterion text",
      "measurable": true/false,
      "extractedFrom": "explicit|inferred"
    }
  ],
  "constraints": {
    "deadline": { "value": "ISO8601 or null", "flexibility": "hard|soft|preferred" },
    "budget": { "amount": number, "currency": "USD", "flexibility": "fixed|range|approximate" },
    "volumeTarget": { "min": number, "max": number, "unit": "emails|contacts|etc" },
    "tone": "professional|casual|friendly|etc or null",
    "exclusions": ["things to avoid"]
  },
  "requiredInputs": [
    {
      "name": "Input name",
      "description": "What is needed",
      "provided": true/false
    }
  ],
  "ambiguities": [
    {
      "field": "which field is ambiguous",
      "issue": "description of the ambiguity",
      "severity": "blocking|degraded|minor",
      "suggestedQuestion": "Question to ask for clarification"
    }
  ],
  "overallConfidence": 0.0-1.0
}

Rules:
1. Only extract information explicitly stated or strongly implied
2. Mark inferred values with lower confidence
3. Identify ALL blocking ambiguities that prevent quoting
4. Do not hallucinate requirements not present in the email
5. Handle vague language by flagging as ambiguous
`;
```

#### 4.3.3 Extraction Service

```typescript
class SpecExtractorService {
  private llmClient: LLMClient;
  private config: LLMConfig;
  
  async extractSpec(email: InboundEmail): Promise<TaskSpec> {
    // Stage 1: Preprocess
    const cleanedBody = await this.preprocess(email);
    
    // Stage 2: Intent classification (fast model)
    const intent = await this.classifyIntent(email.subject, cleanedBody);
    
    // Stage 3-4: Entity extraction with confidence (main model)
    const extraction = await this.runExtraction(email, cleanedBody);
    
    // Stage 5: Assembly
    const taskSpec = this.assembleTaskSpec(email, intent, extraction);
    
    // Determine if clarification needed
    if (this.needsClarification(taskSpec)) {
      taskSpec.status = 'needs_clarification';
      taskSpec.clarificationState = this.generateClarificationState(taskSpec);
    } else {
      taskSpec.status = 'ready_for_quote';
      taskSpec.quotingReady = true;
    }
    
    return taskSpec;
  }
  
  private needsClarification(spec: TaskSpec): boolean {
    // Check for blocking ambiguities
    const blockingAmbiguities = spec.ambiguities.filter(a => a.severity === 'blocking');
    if (blockingAmbiguities.length > 0) return true;
    
    // Check overall confidence
    if (spec.parseConfidence < 0.85) return true;
    
    // Check required fields
    if (!spec.objective.value || spec.objective.confidence < 0.7) return true;
    if (spec.deliverables.value.length === 0) return true;
    
    return false;
  }
  
  private async preprocess(email: InboundEmail): Promise<string> {
    let body = email.bodyText;
    
    // Remove quoted replies
    body = this.removeQuotedText(body);
    
    // Remove signatures
    body = this.removeSignature(body);
    
    // Normalize whitespace
    body = body.replace(/\s+/g, ' ').trim();
    
    return body;
  }
  
  private removeQuotedText(text: string): string {
    // Remove lines starting with >
    const lines = text.split('\n');
    const filtered = lines.filter(line => !line.trim().startsWith('>'));
    
    // Remove "On ... wrote:" blocks
    const onWrotePattern = /On .+ wrote:[\s\S]*$/i;
    return filtered.join('\n').replace(onWrotePattern, '').trim();
  }
}
```

---

## 5. Clarification Loop State Machine

### 5.1 State Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                 CLARIFICATION STATE MACHINE                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│                     ┌──────────────────┐                        │
│                     │  Email Received  │                        │
│                     └────────┬─────────┘                        │
│                              │                                   │
│                              ▼                                   │
│                     ┌──────────────────┐                        │
│                     │    Spec Parse    │                        │
│                     └────────┬─────────┘                        │
│                              │                                   │
│              ┌───────────────┼───────────────┐                  │
│              │               │               │                   │
│              ▼               ▼               ▼                   │
│       ┌────────────┐  ┌────────────┐  ┌────────────┐           │
│       │   Ready    │  │   Needs    │  │   Error    │           │
│       │ (≥0.85)    │  │  Clarify   │  │            │           │
│       └─────┬──────┘  └─────┬──────┘  └────────────┘           │
│             │               │                                    │
│             │               ▼                                    │
│             │        ┌──────────────────┐                       │
│             │        │ Send Clarif. #1  │                       │
│             │        │  (Round 1)       │                       │
│             │        └────────┬─────────┘                       │
│             │                 │                                  │
│             │    ┌────────────┼────────────┐                    │
│             │    │            │            │                     │
│             │    ▼            ▼            ▼                     │
│             │  ┌─────┐  ┌──────────┐  ┌──────────┐             │
│             │  │Reply│  │ Timeout  │  │  Cancel  │             │
│             │  │Recv │  │ (48h)    │  │          │             │
│             │  └──┬──┘  └────┬─────┘  └────┬─────┘             │
│             │     │          │             │                     │
│             │     ▼          │             │                     │
│             │  ┌─────────┐   │             │                     │
│             │  │ Merge   │   │             │                     │
│             │  │ Answers │   │             │                     │
│             │  └────┬────┘   │             │                     │
│             │       │        │             │                     │
│       ┌─────┼───────┤        │             │                     │
│       │     │       │        │             │                     │
│       ▼     ▼       ▼        ▼             ▼                     │
│   ┌──────┐ ┌────┐ ┌────────────┐  ┌─────────────┐              │
│   │Ready │ │R #2│ │Send Clarif│  │  Timeout/   │              │
│   │      │ │    │ │   #2      │  │  Cancelled  │              │
│   └──────┘ └─┬──┘ └─────┬─────┘  └─────────────┘              │
│              │          │                                       │
│              │     Same as Round 1 (max 2 rounds)              │
│              │          │                                       │
│              ▼          ▼                                       │
│         ┌──────────────────┐                                   │
│         │  Ready or Final  │                                   │
│         │   Timeout/Cancel │                                   │
│         └──────────────────┘                                   │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 5.2 Clarification State Model

```typescript
interface ClarificationState {
  taskSpecId: string;
  currentRound: 0 | 1 | 2;
  maxRounds: 2;
  
  rounds: ClarificationRound[];
  
  status: ClarificationStatus;
}

type ClarificationStatus =
  | 'not_needed'
  | 'round_1_pending'
  | 'round_1_sent'
  | 'round_1_awaiting'
  | 'round_1_received'
  | 'round_2_pending'
  | 'round_2_sent'
  | 'round_2_awaiting'
  | 'round_2_received'
  | 'complete'
  | 'timeout'
  | 'cancelled';

interface ClarificationRound {
  round: 1 | 2;
  questions: ClarificationQuestion[];
  
  // Outbound
  sentAt?: ISO8601;
  sentEmailId?: string;
  responseDeadline?: ISO8601;
  
  // Inbound
  responseReceivedAt?: ISO8601;
  responseEmailId?: string;
  parsedAnswers?: ParsedAnswer[];
  
  // Result
  resolvedAmbiguities: string[];  // Ambiguity IDs resolved
  newAmbiguities?: string[];      // Any new issues discovered
  confidenceImprovement: number;
}

interface ClarificationQuestion {
  id: string;
  ambiguityId: string;
  category: 'objective' | 'deliverable' | 'constraint' | 'acceptance' | 'input';
  question: string;
  required: boolean;
  questionType: 'open' | 'choice' | 'confirmation';
  choices?: string[];
  defaultValue?: string;
  priority: number;
}

interface ParsedAnswer {
  questionId: string;
  rawText: string;
  parsedValue: any;
  confidence: number;
  appliedTo: string;              // Field path in TaskSpec
}
```

### 5.3 Clarification Email Generation

```typescript
class ClarificationService {
  
  async sendClarification(taskSpec: TaskSpec): Promise<ClarificationRound> {
    const round = taskSpec.clarificationState?.currentRound || 0;
    const nextRound = round + 1;
    
    if (nextRound > 2) {
      throw new Error('Maximum clarification rounds exceeded');
    }
    
    // Generate questions from ambiguities
    const questions = this.generateQuestions(taskSpec, nextRound);
    
    // Compose email
    const email = this.composeClarificationEmail(taskSpec, questions, nextRound);
    
    // Send and track
    const sentEmail = await this.emailService.send(email);
    
    const roundState: ClarificationRound = {
      round: nextRound as 1 | 2,
      questions,
      sentAt: new Date().toISOString(),
      sentEmailId: sentEmail.id,
      responseDeadline: this.calculateDeadline(48),
      resolvedAmbiguities: [],
      confidenceImprovement: 0
    };
    
    // Update task spec
    await this.updateTaskSpecState(taskSpec.id, {
      status: 'awaiting_clarification',
      clarificationState: {
        ...taskSpec.clarificationState,
        currentRound: nextRound,
        status: `round_${nextRound}_awaiting` as ClarificationStatus,
        rounds: [...(taskSpec.clarificationState?.rounds || []), roundState]
      }
    });
    
    // Schedule timeout check
    await this.scheduleTimeoutCheck(taskSpec.id, roundState.responseDeadline);
    
    return roundState;
  }
  
  private generateQuestions(
    taskSpec: TaskSpec, 
    round: number
  ): ClarificationQuestion[] {
    const questions: ClarificationQuestion[] = [];
    
    // Sort ambiguities by severity and priority
    const unresolvedAmbiguities = taskSpec.ambiguities
      .filter(a => !a.resolved)
      .sort((a, b) => {
        const severityOrder = { blocking: 0, degraded: 1, minor: 2 };
        return severityOrder[a.severity] - severityOrder[b.severity];
      });
    
    // Limit questions per round (max 5)
    const maxQuestions = round === 1 ? 5 : 3;
    
    for (const ambiguity of unresolvedAmbiguities.slice(0, maxQuestions)) {
      questions.push({
        id: generateUUID(),
        ambiguityId: ambiguity.id,
        category: this.categorizeAmbiguity(ambiguity),
        question: ambiguity.suggestedQuestion,
        required: ambiguity.severity === 'blocking',
        questionType: ambiguity.choices ? 'choice' : 'open',
        choices: ambiguity.choices,
        priority: questions.length + 1
      });
    }
    
    return questions;
  }
  
  private composeClarificationEmail(
    taskSpec: TaskSpec,
    questions: ClarificationQuestion[],
    round: number
  ): OutboundEmail {
    const questionList = questions
      .map((q, i) => `${i + 1}. ${q.question}${q.required ? ' (required)' : ''}`)
      .join('\n');
    
    const bodyText = `
Hi ${taskSpec.requesterEmail.split('@')[0]},

Thank you for your request${round > 1 ? ' and your previous response' : ''}. 
To provide you with an accurate quote, I need a few clarifications:

${questionList}

Please reply to this email with your answers. You can simply number your 
responses to match the questions above.

${round === 2 ? 'Note: After this round, we will provide a quote based on the information available.' : ''}

Best regards,
EmailGPT Assistant

---
Task Reference: ${taskSpec.id.slice(0, 8)}
    `.trim();
    
    return composeReplyEmail(taskSpec, 'clarification', {
      subject: `Re: ${taskSpec.sourceSubject} - Quick Clarification Needed`,
      bodyText,
      bodyHtml: this.formatAsHtml(bodyText, questions)
    });
  }
  
  async processClarificationResponse(
    email: InboundEmail,
    taskSpec: TaskSpec
  ): Promise<TaskSpec> {
    const currentRound = taskSpec.clarificationState?.currentRound || 0;
    
    // Parse answers from response
    const parsedAnswers = await this.parseAnswers(
      email.bodyText,
      taskSpec.clarificationState?.rounds[currentRound - 1]?.questions || []
    );
    
    // Merge answers into task spec
    const updatedSpec = await this.mergeAnswers(taskSpec, parsedAnswers);
    
    // Re-evaluate confidence
    const newConfidence = this.recalculateConfidence(updatedSpec);
    
    // Update round state
    const roundUpdate: Partial<ClarificationRound> = {
      responseReceivedAt: new Date().toISOString(),
      responseEmailId: email.id,
      parsedAnswers,
      resolvedAmbiguities: this.findResolvedAmbiguities(taskSpec, parsedAnswers),
      confidenceImprovement: newConfidence - taskSpec.parseConfidence
    };
    
    // Determine next action
    if (newConfidence >= 0.85 || currentRound >= 2) {
      updatedSpec.status = 'ready_for_quote';
      updatedSpec.quotingReady = true;
      updatedSpec.clarificationState!.status = 'complete';
    } else {
      updatedSpec.status = 'needs_clarification';
      // Will trigger another round
    }
    
    updatedSpec.parseConfidence = newConfidence;
    
    return updatedSpec;
  }
}
```

### 5.4 Timeout Handling

```typescript
async function handleClarificationTimeout(taskSpecId: string): Promise<void> {
  const taskSpec = await getTaskSpec(taskSpecId);
  
  if (taskSpec.status !== 'awaiting_clarification') {
    return; // Already resolved
  }
  
  const currentRound = taskSpec.clarificationState?.currentRound || 0;
  
  // If round 1 timeout, try round 2 with different questions
  if (currentRound === 1 && taskSpec.parseConfidence >= 0.6) {
    // Mark round 1 as timed out
    await updateRoundStatus(taskSpec.id, 1, 'timeout');
    
    // Send final attempt
    await sendClarification(taskSpec);
    
    // Send timeout notification
    await sendEmail({
      to: taskSpec.requesterEmail,
      subject: `Re: ${taskSpec.sourceSubject} - Following Up`,
      bodyText: `
Hi,

We haven't heard back regarding our clarification questions. 
We're following up with a few final questions to finalize your quote.

[Questions...]

If we don't hear from you within 48 hours, we'll proceed with a quote 
based on the information we have.

Best regards,
EmailGPT Assistant
      `
    });
  } else {
    // Final timeout - proceed with what we have or reject
    if (taskSpec.parseConfidence >= 0.5) {
      taskSpec.status = 'ready_for_quote';
      taskSpec.quotingReady = true;
      // Add caveat about assumptions
      taskSpec.ambiguities.push({
        id: generateUUID(),
        field: '_global',
        issue: 'Quote based on incomplete information due to clarification timeout',
        severity: 'minor',
        suggestedQuestion: '',
        resolved: false
      });
    } else {
      taskSpec.status = 'clarification_timeout';
      
      await sendEmail({
        to: taskSpec.requesterEmail,
        subject: `Re: ${taskSpec.sourceSubject} - Unable to Process Request`,
        bodyText: `
Hi,

Unfortunately, we were unable to get the clarifications needed to 
process your request. Your request has been closed.

Please feel free to submit a new request with more details, and 
we'll be happy to help.

Best regards,
EmailGPT Assistant
        `
      });
    }
    
    taskSpec.clarificationState!.status = 'timeout';
    await saveTaskSpec(taskSpec);
  }
}
```

---

## 6. API Endpoints

### 6.1 Email Gateway API

```yaml
openapi: 3.0.0
info:
  title: EMA-17 Email Gateway API
  version: 1.0.0

paths:
  # Inbound webhook (from email provider)
  /api/v1/gateway/inbound/webhook:
    post:
      summary: Receive inbound email webhook
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/InboundWebhook'
      responses:
        '202':
          description: Accepted for processing
      security:
        - webhookSecret: []

  # Manual email submission
  /api/v1/gateway/inbound:
    post:
      summary: Submit email for processing
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/InboundEmailSubmission'
      responses:
        '201':
          description: Email accepted
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/InboundEmailResponse'

  # Get inbound email
  /api/v1/gateway/inbound/{emailId}:
    get:
      summary: Get inbound email details
      parameters:
        - name: emailId
          in: path
          required: true
          schema:
            type: string
      responses:
        '200':
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/InboundEmail'

  # List inbound emails
  /api/v1/gateway/inbound:
    get:
      summary: List inbound emails
      parameters:
        - name: requesterId
          in: query
          schema:
            type: string
        - name: status
          in: query
          schema:
            type: string
        - name: since
          in: query
          schema:
            type: string
            format: date-time
        - name: limit
          in: query
          schema:
            type: integer
            default: 50
      responses:
        '200':
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/InboundEmailSummary'

  # Send outbound email
  /api/v1/gateway/outbound:
    post:
      summary: Send outbound email
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/OutboundEmailRequest'
      responses:
        '202':
          description: Email queued for delivery

  # Get outbound email status
  /api/v1/gateway/outbound/{emailId}:
    get:
      summary: Get outbound email status
      responses:
        '200':
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/OutboundEmail'
```

### 6.2 Spec Extractor API

```yaml
paths:
  # Trigger extraction
  /api/v1/specs/extract:
    post:
      summary: Trigger spec extraction for an email
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                emailId:
                  type: string
                forceReparse:
                  type: boolean
                  default: false
      responses:
        '202':
          description: Extraction started
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ExtractionJob'

  # Get task spec
  /api/v1/specs/{specId}:
    get:
      summary: Get task specification
      responses:
        '200':
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/TaskSpec'
    
    patch:
      summary: Update task specification
      requestBody:
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/TaskSpecUpdate'
      responses:
        '200':
          description: Updated

  # List task specs
  /api/v1/specs:
    get:
      summary: List task specifications
      parameters:
        - name: status
          in: query
          schema:
            type: string
        - name: requesterId
          in: query
          schema:
            type: string
        - name: quotingReady
          in: query
          schema:
            type: boolean
      responses:
        '200':
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '#/components/schemas/TaskSpecSummary'

  # Clarification endpoints
  /api/v1/specs/{specId}/clarifications:
    post:
      summary: Initiate clarification round
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                customQuestions:
                  type: array
                  items:
                    $ref: '#/components/schemas/ClarificationQuestion'
      responses:
        '201':
          description: Clarification sent

    get:
      summary: Get clarification state
      responses:
        '200':
          content:
            application/json:
              schema:
                $ref: '#/components/schemas/ClarificationState'

  /api/v1/specs/{specId}/clarifications/response:
    post:
      summary: Process clarification response (webhook)
      requestBody:
        content:
          application/json:
            schema:
              type: object
              properties:
                emailId:
                  type: string
      responses:
        '200':
          description: Response processed
```

---

## 7. Database Schema

### 7.1 PostgreSQL Schema

```sql
-- Extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";

-- Enum types
CREATE TYPE email_status AS ENUM (
  'received', 'processing', 'processed', 'failed', 'spam', 'rejected'
);

CREATE TYPE task_spec_status AS ENUM (
  'parsing', 'parsed', 'needs_clarification', 'awaiting_clarification',
  'clarification_received', 'clarification_timeout', 'ready_for_quote',
  'rejected', 'cancelled', 'error'
);

CREATE TYPE clarification_status AS ENUM (
  'not_needed', 'round_1_pending', 'round_1_sent', 'round_1_awaiting',
  'round_1_received', 'round_2_pending', 'round_2_sent', 'round_2_awaiting',
  'round_2_received', 'complete', 'timeout', 'cancelled'
);

CREATE TYPE delivery_status AS ENUM (
  'queued', 'sending', 'sent', 'delivered', 'failed', 'bounced'
);

-- Inbound emails table
CREATE TABLE inbound_emails (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v7(),
  received_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  raw_message_id VARCHAR(998),  -- RFC 5322 limit
  
  -- Envelope
  envelope_from VARCHAR(320) NOT NULL,
  envelope_to VARCHAR(320)[] NOT NULL,
  
  -- Headers
  from_address VARCHAR(320) NOT NULL,
  from_display_name VARCHAR(255),
  to_addresses JSONB NOT NULL,
  cc_addresses JSONB,
  reply_to_address VARCHAR(320),
  subject TEXT NOT NULL,
  
  -- Body
  body_text TEXT,
  body_html TEXT,
  
  -- Threading
  thread_id UUID,
  in_reply_to VARCHAR(998),
  references_header TEXT[],
  
  -- Routing
  routing_token VARCHAR(128),
  routing_task_id UUID,
  is_reply BOOLEAN NOT NULL DEFAULT FALSE,
  
  -- Validation
  spf_result VARCHAR(20),
  dkim_result VARCHAR(20),
  dmarc_result VARCHAR(20),
  spam_score DECIMAL(5,2),
  
  -- Processing
  status email_status NOT NULL DEFAULT 'received',
  source_ip INET,
  processing_log JSONB,
  
  -- Metadata
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  
  -- Indexes
  CONSTRAINT valid_email_from CHECK (from_address ~* '^[^@]+@[^@]+$')
);

CREATE INDEX idx_inbound_emails_received_at ON inbound_emails(received_at DESC);
CREATE INDEX idx_inbound_emails_from ON inbound_emails(from_address);
CREATE INDEX idx_inbound_emails_thread ON inbound_emails(thread_id);
CREATE INDEX idx_inbound_emails_routing_task ON inbound_emails(routing_task_id);
CREATE INDEX idx_inbound_emails_status ON inbound_emails(status);
CREATE INDEX idx_inbound_emails_message_id ON inbound_emails(raw_message_id);

-- Attachments table
CREATE TABLE email_attachments (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v7(),
  email_id UUID NOT NULL REFERENCES inbound_emails(id) ON DELETE CASCADE,
  
  filename VARCHAR(255) NOT NULL,
  mime_type VARCHAR(127) NOT NULL,
  size_bytes BIGINT NOT NULL,
  content_hash VARCHAR(64) NOT NULL,  -- SHA-256
  storage_ref VARCHAR(512) NOT NULL,
  
  extracted_text TEXT,
  ocr_complete BOOLEAN NOT NULL DEFAULT FALSE,
  metadata JSONB,
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_attachments_email ON email_attachments(email_id);
CREATE INDEX idx_attachments_hash ON email_attachments(content_hash);

-- Task specifications table
CREATE TABLE task_specs (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v7(),
  source_email_id UUID NOT NULL REFERENCES inbound_emails(id),
  requester_id VARCHAR(128) NOT NULL,
  requester_email VARCHAR(320) NOT NULL,
  thread_id UUID NOT NULL,
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  
  -- Classification
  intent VARCHAR(50) NOT NULL,
  task_type VARCHAR(50) NOT NULL,
  task_family VARCHAR(50),
  
  -- Extracted data (JSONB for flexibility)
  objective JSONB NOT NULL,
  deliverables JSONB NOT NULL,
  acceptance_criteria JSONB NOT NULL DEFAULT '[]',
  constraints JSONB NOT NULL DEFAULT '{}',
  required_inputs JSONB NOT NULL DEFAULT '[]',
  
  -- Quality metrics
  parse_confidence DECIMAL(3,2) NOT NULL CHECK (parse_confidence BETWEEN 0 AND 1),
  ambiguities JSONB NOT NULL DEFAULT '[]',
  field_confidences JSONB NOT NULL DEFAULT '{}',
  
  -- State
  status task_spec_status NOT NULL DEFAULT 'parsing',
  quoting_ready BOOLEAN NOT NULL DEFAULT FALSE,
  
  -- Audit
  parse_version VARCHAR(20) NOT NULL,
  llm_model VARCHAR(50) NOT NULL,
  parse_log JSONB NOT NULL DEFAULT '[]',
  
  -- Source reference
  source_subject TEXT
);

CREATE INDEX idx_task_specs_requester ON task_specs(requester_id);
CREATE INDEX idx_task_specs_status ON task_specs(status);
CREATE INDEX idx_task_specs_quoting_ready ON task_specs(quoting_ready) WHERE quoting_ready = TRUE;
CREATE INDEX idx_task_specs_thread ON task_specs(thread_id);
CREATE INDEX idx_task_specs_created ON task_specs(created_at DESC);

-- Clarification state table
CREATE TABLE clarification_states (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v7(),
  task_spec_id UUID NOT NULL REFERENCES task_specs(id) ON DELETE CASCADE,
  
  current_round SMALLINT NOT NULL DEFAULT 0 CHECK (current_round BETWEEN 0 AND 2),
  max_rounds SMALLINT NOT NULL DEFAULT 2,
  status clarification_status NOT NULL DEFAULT 'not_needed',
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  
  CONSTRAINT one_state_per_spec UNIQUE (task_spec_id)
);

-- Clarification rounds table
CREATE TABLE clarification_rounds (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v7(),
  clarification_state_id UUID NOT NULL REFERENCES clarification_states(id) ON DELETE CASCADE,
  round_number SMALLINT NOT NULL CHECK (round_number BETWEEN 1 AND 2),
  
  -- Questions
  questions JSONB NOT NULL,
  
  -- Outbound
  sent_at TIMESTAMPTZ,
  sent_email_id UUID,
  response_deadline TIMESTAMPTZ,
  
  -- Inbound
  response_received_at TIMESTAMPTZ,
  response_email_id UUID,
  parsed_answers JSONB,
  
  -- Results
  resolved_ambiguity_ids TEXT[],
  new_ambiguities JSONB,
  confidence_improvement DECIMAL(3,2),
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  
  CONSTRAINT unique_round_per_state UNIQUE (clarification_state_id, round_number)
);

CREATE INDEX idx_clarification_rounds_deadline ON clarification_rounds(response_deadline) 
  WHERE response_received_at IS NULL;

-- Outbound emails table
CREATE TABLE outbound_emails (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v7(),
  task_id UUID,
  thread_id UUID NOT NULL,
  
  -- Addressing
  from_address VARCHAR(320) NOT NULL,
  from_display_name VARCHAR(255),
  reply_to_address VARCHAR(320),
  to_addresses JSONB NOT NULL,
  cc_addresses JSONB,
  
  -- Content
  subject TEXT NOT NULL,
  body_text TEXT NOT NULL,
  body_html TEXT,
  
  -- Threading
  message_id VARCHAR(998) NOT NULL,
  in_reply_to VARCHAR(998),
  references_header TEXT[],
  
  -- Routing
  routing_token VARCHAR(128),
  
  -- Headers
  custom_headers JSONB NOT NULL DEFAULT '{}',
  
  -- Delivery
  status delivery_status NOT NULL DEFAULT 'queued',
  email_type VARCHAR(50) NOT NULL,
  
  -- Tracking
  sent_at TIMESTAMPTZ,
  opened_at TIMESTAMPTZ,
  clicked_at TIMESTAMPTZ,
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_outbound_emails_task ON outbound_emails(task_id);
CREATE INDEX idx_outbound_emails_thread ON outbound_emails(thread_id);
CREATE INDEX idx_outbound_emails_status ON outbound_emails(status);
CREATE INDEX idx_outbound_emails_message_id ON outbound_emails(message_id);

-- Delivery attempts table
CREATE TABLE delivery_attempts (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v7(),
  outbound_email_id UUID NOT NULL REFERENCES outbound_emails(id) ON DELETE CASCADE,
  
  attempted_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  provider VARCHAR(50) NOT NULL,
  provider_message_id VARCHAR(255),
  
  status VARCHAR(50) NOT NULL,
  error_code VARCHAR(50),
  error_message TEXT,
  
  response_data JSONB
);

CREATE INDEX idx_delivery_attempts_email ON delivery_attempts(outbound_email_id);

-- Requesters table (for tracking and preferences)
CREATE TABLE requesters (
  id VARCHAR(128) PRIMARY KEY,
  email VARCHAR(320) NOT NULL UNIQUE,
  
  -- Profile
  display_name VARCHAR(255),
  company VARCHAR(255),
  
  -- Preferences
  preferred_response_time INTERVAL,
  timezone VARCHAR(50),
  
  -- Stats
  total_requests INTEGER NOT NULL DEFAULT 0,
  successful_tasks INTEGER NOT NULL DEFAULT 0,
  average_clarification_rounds DECIMAL(3,2),
  
  -- Trust
  trust_score DECIMAL(3,2) NOT NULL DEFAULT 0.5,
  is_verified BOOLEAN NOT NULL DEFAULT FALSE,
  is_blocked BOOLEAN NOT NULL DEFAULT FALSE,
  block_reason TEXT,
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX idx_requesters_email ON requesters(email);
CREATE INDEX idx_requesters_blocked ON requesters(is_blocked) WHERE is_blocked = TRUE;

-- Routing tokens table (for token validation and tracking)
CREATE TABLE routing_tokens (
  token VARCHAR(128) PRIMARY KEY,
  task_id UUID NOT NULL,
  thread_id UUID NOT NULL,
  requester_id VARCHAR(128) NOT NULL,
  clarification_round SMALLINT NOT NULL DEFAULT 0,
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  expires_at TIMESTAMPTZ NOT NULL,
  
  used_at TIMESTAMPTZ,
  use_count INTEGER NOT NULL DEFAULT 0
);

CREATE INDEX idx_routing_tokens_task ON routing_tokens(task_id);
CREATE INDEX idx_routing_tokens_expires ON routing_tokens(expires_at);

-- Audit log (integration with EMA-11)
CREATE TABLE gateway_audit_log (
  id UUID PRIMARY KEY DEFAULT uuid_generate_v7(),
  event_type VARCHAR(50) NOT NULL,
  
  email_id UUID,
  task_spec_id UUID,
  requester_id VARCHAR(128),
  
  event_data JSONB NOT NULL,
  
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  
  -- Tamper-proof fields (per EMA-11)
  content_hash VARCHAR(64) NOT NULL,
  previous_hash VARCHAR(64),
  signature VARCHAR(128)
);

CREATE INDEX idx_audit_log_type ON gateway_audit_log(event_type);
CREATE INDEX idx_audit_log_email ON gateway_audit_log(email_id);
CREATE INDEX idx_audit_log_task ON gateway_audit_log(task_spec_id);
CREATE INDEX idx_audit_log_created ON gateway_audit_log(created_at DESC);
```

### 7.2 Redis Schema (for caching and queues)

```
# Rate limiting per sender (EMA-10 integration)
ratelimit:sender:{email_hash} = {count} TTL 3600

# Active clarification deadlines (sorted set)
clarification:deadlines = {task_spec_id: deadline_timestamp}

# Email processing queue
queue:inbound:pending = [email_id, ...]
queue:outbound:pending = [email_id, ...]

# Token cache
token:cache:{token} = {task_id, thread_id, requester_id} TTL 604800

# Spec extraction job status
job:extraction:{job_id} = {status, progress, result}

# Thread lookup cache
thread:lookup:{message_id} = {thread_id, task_id} TTL 86400
```

---

## 8. Integration with Other EMA Components

### 8.1 Component Integration Map

```
┌─────────────────────────────────────────────────────────────────┐
│                    EMA SYSTEM INTEGRATION                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│  ┌─────────────┐                                                │
│  │  EMA-17     │                                                │
│  │  Gateway &  │                                                │
│  │  Extractor  │                                                │
│  └──────┬──────┘                                                │
│         │                                                        │
│    ┌────┴────────────────────────────────────────┐              │
│    │                                              │              │
│    ▼                                              ▼              │
│  ┌──────────────────┐                    ┌──────────────────┐  │
│  │  EMA-10          │                    │  EMA-11          │  │
│  │  Rate Limiting   │                    │  Audit Trails    │  │
│  │                  │                    │                  │  │
│  │  • Per-sender    │                    │  • Email events  │  │
│  │    throttling    │                    │  • Parse events  │  │
│  │  • Burst control │                    │  • Clarif events │  │
│  └──────────────────┘                    └──────────────────┘  │
│         │                                        │              │
│         │                                        │              │
│    ┌────┴────────────────────────────────────────┘              │
│    │                                                             │
│    ▼                                                             │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  EMA-PRD-03 Executor Routing                              │  │
│  │                                                           │  │
│  │  TaskSpec.ready_for_quote ──► Quote Generation            │  │
│  │  TaskSpec.task_family ──► Routing Decision                │  │
│  └──────────────────────────────────────────────────────────┘  │
│         │                                                        │
│         ▼                                                        │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │  EMA-14 Partner API                                       │  │
│  │                                                           │  │
│  │  • Task handoff after quote acceptance                    │  │
│  │  • Status updates flow back to gateway                    │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 8.2 Event Bus Integration

```typescript
// Events published by EMA-17
interface GatewayEvents {
  // Inbound email events
  'gateway.email.received': {
    emailId: string;
    from: string;
    subject: string;
    isReply: boolean;
    routingTaskId?: string;
  };
  
  'gateway.email.processed': {
    emailId: string;
    taskSpecId: string;
    status: 'success' | 'error';
  };
  
  'gateway.email.spam_detected': {
    emailId: string;
    spamScore: number;
    reason: string;
  };
  
  // Spec extraction events
  'spec.extraction.started': {
    taskSpecId: string;
    emailId: string;
  };
  
  'spec.extraction.completed': {
    taskSpecId: string;
    parseConfidence: number;
    needsClarification: boolean;
  };
  
  'spec.ready_for_quote': {
    taskSpecId: string;
    taskFamily: string;
    requesterId: string;
  };
  
  // Clarification events
  'clarification.sent': {
    taskSpecId: string;
    round: number;
    questionCount: number;
    deadline: string;
  };
  
  'clarification.received': {
    taskSpecId: string;
    round: number;
    confidenceImprovement: number;
  };
  
  'clarification.timeout': {
    taskSpecId: string;
    round: number;
    finalStatus: string;
  };
}

// Events consumed by EMA-17
interface ConsumedEvents {
  // From EMA-PRD-03 (Executor Routing)
  'quote.generated': {
    taskSpecId: string;
    quoteId: string;
    options: QuoteOption[];
  };
  
  'quote.selected': {
    taskSpecId: string;
    selectedOption: string;
  };
  
  // From execution layer
  'task.status_update': {
    taskId: string;
    status: string;
    progress: number;
    message?: string;
  };
  
  'task.completed': {
    taskId: string;
    deliverables: Deliverable[];
  };
}
```

### 8.3 Integration with EMA-10 (Rate Limiting)

```typescript
class RateLimitedGateway {
  private rateLimiter: EMA10RateLimiter;
  
  async processInboundEmail(email: InboundEmail): Promise<ProcessResult> {
    // Check rate limit before processing
    const senderKey = this.hashSenderEmail(email.from.address);
    
    const allowed = await this.rateLimiter.check({
      key: `gateway:inbound:${senderKey}`,
      limit: 10,          // 10 requests
      window: 3600,       // per hour
      cost: 1
    });
    
    if (!allowed.permitted) {
      // Log for audit
      await this.auditLog.record({
        event: 'rate_limit_exceeded',
        sender: email.from.address,
        resetAt: allowed.resetAt
      });
      
      // Send rate limit notification (once per window)
      if (!allowed.notificationSent) {
        await this.sendRateLimitEmail(email.from.address, allowed.resetAt);
      }
      
      return { status: 'rate_limited', retryAfter: allowed.resetAt };
    }
    
    return this.processEmail(email);
  }
}
```

### 8.4 Integration with EMA-11 (Audit Trails)

```typescript
class AuditedGateway {
  private auditService: EMA11AuditService;
  
  async recordEmailEvent(
    eventType: string,
    email: InboundEmail | OutboundEmail,
    details: Record<string, any>
  ): Promise<void> {
    await this.auditService.record({
      eventType: `gateway.${eventType}`,
      timestamp: new Date().toISOString(),
      
      // Core identifiers
      emailId: email.id,
      taskId: 'taskId' in email ? email.taskId : undefined,
      threadId: email.threadId,
      
      // Sender/recipient info
      sender: 'from' in email ? email.from : undefined,
      recipients: 'to' in email ? email.to : undefined,
      
      // Content hash (not content itself)
      contentHash: this.hashContent(email),
      
      // Event details
      details,
      
      // Risk assessment
      riskScore: this.assessRisk(email),
      
      // Tamper-proof chain
      previousHash: await this.auditService.getLastHash()
    });
  }
}
```

---

## 9. Observability

### 9.1 Metrics (Prometheus)

```yaml
# Gateway metrics
gateway_inbound_emails_total:
  type: counter
  labels: [status, is_reply, spam_detected]
  
gateway_inbound_processing_duration_seconds:
  type: histogram
  buckets: [0.1, 0.5, 1, 2, 5, 10, 30]

gateway_outbound_emails_total:
  type: counter
  labels: [type, status]

gateway_delivery_attempts_total:
  type: counter
  labels: [provider, status]

# Extraction metrics
spec_extraction_total:
  type: counter
  labels: [status, needs_clarification]

spec_extraction_duration_seconds:
  type: histogram
  buckets: [1, 2, 5, 10, 20, 30, 60]

spec_extraction_confidence:
  type: histogram
  buckets: [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]

# Clarification metrics
clarification_rounds_total:
  type: counter
  labels: [round, outcome]

clarification_response_time_hours:
  type: histogram
  buckets: [1, 4, 12, 24, 48, 72]

clarification_timeout_total:
  type: counter
  labels: [round]

# Queue metrics
queue_depth:
  type: gauge
  labels: [queue_name]

queue_processing_lag_seconds:
  type: gauge
  labels: [queue_name]
```

### 9.2 Alerts

```yaml
groups:
  - name: ema17_gateway
    rules:
      - alert: HighEmailProcessingLatency
        expr: histogram_quantile(0.95, gateway_inbound_processing_duration_seconds) > 10
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Email processing p95 latency above 10s"
          
      - alert: HighSpamRate
        expr: rate(gateway_inbound_emails_total{spam_detected="true"}[1h]) / rate(gateway_inbound_emails_total[1h]) > 0.3
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "Spam rate exceeds 30%"
          
      - alert: LowExtractionConfidence
        expr: histogram_quantile(0.5, spec_extraction_confidence) < 0.7
        for: 1h
        labels:
          severity: warning
        annotations:
          summary: "Median extraction confidence below 70%"
          
      - alert: HighClarificationRate
        expr: rate(clarification_rounds_total[1h]) / rate(spec_extraction_total[1h]) > 0.5
        for: 2h
        labels:
          severity: info
        annotations:
          summary: "More than 50% of specs need clarification"
          
      - alert: DeliveryFailureSpike
        expr: rate(gateway_delivery_attempts_total{status="permanent_failure"}[15m]) > 10
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "High rate of permanent delivery failures"
```

---

## 10. Implementation Milestones

| Milestone | Description | Target | Dependencies |
|-----------|-------------|--------|--------------|
| M1 | Email Gateway MVP (receive/send) | Week 1-2 | Email provider setup |
| M2 | Routing token system | Week 2 | M1 |
| M3 | Basic spec extraction (LLM integration) | Week 3-4 | LLM API access |
| M4 | Clarification loop (round 1) | Week 4-5 | M1, M3 |
| M5 | Full clarification state machine | Week 5-6 | M4 |
| M6 | EMA-10/EMA-11 integration | Week 6-7 | M1-M5 |
| M7 | EMA-PRD-03 integration (quote handoff) | Week 7-8 | M6 |
| M8 | Load testing & optimization | Week 8 | M1-M7 |
| M9 | Alpha release | Q3 2026 | All above |

---

## 11. Open Questions

1. **Multi-language support**: Should spec extraction support non-English emails initially, or defer to Phase 2?

2. **Attachment size handling**: For attachments exceeding limits, should we request cloud links or offer temporary upload?

3. **Partial clarification responses**: If requester answers only some questions, proceed with partial or re-ask?

4. **Thread merging**: When a requester sends follow-up emails before responding to clarification, how to merge context?

5. **Human escalation path**: At what confidence threshold should requests go to human review vs. auto-rejection?

---

## Appendix A: Related Documents

- EMA-PRD-01: Intake Pipeline PRD
- EMA-10: Rate Limiting Specification  
- EMA-11: Audit Trails Specification
- EMA-14: Partner API Contract
- EMA-PRD-03: Executor Routing Layer
- EmailGPT Technical Architecture

---

## Appendix B: Example Flows

### B.1 Happy Path (No Clarification)

```
1. User sends: "Need 5 email templates for our summer sale, $300 budget, by June 1"
2. Gateway receives, validates, stores
3. Extractor parses:
   - taskType: "email_template"
   - deliverables: [{type: "email_template", quantity: 5}]
   - constraints: {deadline: "2026-06-01", budget: {amount: 300, currency: "USD"}}
   - parseConfidence: 0.92
4. Status → ready_for_quote
5. Event emitted → EMA-PRD-03 picks up for quote generation
```

### B.2 Clarification Flow

```
1. User sends: "I need help with my email marketing"
2. Gateway receives, validates, stores
3. Extractor parses:
   - taskType: "email_campaign" (inferred)
   - objective: {value: "help with email marketing", confidence: 0.4}
   - deliverables: [] (none identified)
   - parseConfidence: 0.35
4. Status → needs_clarification
5. Clarification round 1 sent:
   - "What specific deliverables do you need? (e.g., campaign copy, templates, strategy)"
   - "Do you have a deadline or budget in mind?"
   - "How many emails or contacts are involved?"
6. User responds with details
7. Extractor merges answers, confidence → 0.88
8. Status → ready_for_quote
```

---

*Specification prepared by CTO Agent | EmailGPT | May 1, 2026*
