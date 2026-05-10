# EMA-29: Alpha Implementation Cut - Routing & Partner API MVP

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-01  
**Owner:** CTO  
**Source PRDs:** EMA-14, EMA-17, EMA-18, EMA-PRD-03

---

## 1. Executive Summary

This document defines the **minimum viable implementation cut** for the EmailGPT routing and partner API stack for alpha. The goal is to reduce EMA-14, EMA-17, EMA-18, and EMA-PRD-03 to the **smallest credible alpha build** that demonstrates end-to-end flow:

```
Email Ingest → Spec Extraction → Quote Generation → Routing → Task Execution
```

**Alpha Philosophy:** Ship the happy path. Defer edge cases, advanced features, and partner complexity until beta.

---

## 2. MVP Scope Definition

### 2.1 What's IN (Alpha)

| Component | Scope | Notes |
|-----------|-------|-------|
| **Email Gateway** | Receive emails at `assistant@emailgpt.io` | Single MX, webhook-based |
| **Routing Tokens** | Plus-addressed tokens only | `assistant+task_XXX@emailgpt.io` |
| **Spec Extraction** | Single-pass LLM extraction | No clarification loop |
| **Quote Generation** | Fixed pricing, instant quote | No partner bidding |
| **Routing** | First-party AI only | No partner/human routing |
| **Task Execution** | 4 approved task families | `email_draft`, `research_quick`, `writing_assist`, `summarization` |
| **Status Updates** | Basic progress tracking | In-progress, completed, failed |
| **Email Response** | Completion notification | Single email back to user |

### 2.2 What's DEFERRED (Beta/GA)

| Feature | Reason for Deferral | Target |
|---------|---------------------|--------|
| **Clarification Loop** | Complexity; alpha users can re-email | Beta |
| **Partner API (EMA-14)** | Requires partner onboarding | Beta |
| **Auction System** | No partners = no auction | Beta |
| **Multi-option Quotes** | Single executor = single quote | Beta |
| **Human Escalation** | Operational complexity | Beta |
| **Regulated Task Families** | Legal/licensing complexity | GA |
| **Spam/DMARC Filtering** | Can use provider-level | Beta |
| **Attachment OCR** | LLM handles text; OCR is nice-to-have | Beta |
| **Rate Limiting (EMA-10)** | Use provider rate limits initially | Beta |
| **Full Audit Logging** | Basic logs sufficient | Beta |

---

## 3. Service Boundaries Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                          ALPHA ARCHITECTURE                              │
│                                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐   │
│  │                    EMAIL GATEWAY SERVICE                          │   │
│  │                                                                   │   │
│  │   ┌─────────────┐    ┌─────────────┐    ┌──────────────────┐    │   │
│  │   │   Webhook   │───>│   Parser    │───>│  Token Router    │    │   │
│  │   │   Receiver  │    │  (Headers,  │    │  (new vs reply)  │    │   │
│  │   │             │    │   Body)     │    │                  │    │   │
│  │   └─────────────┘    └─────────────┘    └────────┬─────────┘    │   │
│  │                                                  │               │   │
│  └──────────────────────────────────────────────────┼───────────────┘   │
│                                                     │                    │
│  ┌──────────────────────────────────────────────────▼───────────────┐   │
│  │                    SPEC EXTRACTOR SERVICE                         │   │
│  │                                                                   │   │
│  │   ┌─────────────────┐    ┌─────────────────┐                     │   │
│  │   │   LLM Parser    │───>│   Task Spec     │                     │   │
│  │   │  (Single Pass)  │    │   Assembler     │                     │   │
│  │   └─────────────────┘    └────────┬────────┘                     │   │
│  │                                   │                              │   │
│  └───────────────────────────────────┼──────────────────────────────┘   │
│                                      │                                   │
│  ┌───────────────────────────────────▼──────────────────────────────┐   │
│  │                    ROUTING SERVICE                                │   │
│  │                                                                   │   │
│  │   ┌─────────────────┐    ┌─────────────────┐                     │   │
│  │   │  Task Classifier│───>│  Quote Generator │                    │   │
│  │   │  (Family/Type)  │    │  (Fixed Pricing) │                    │   │
│  │   └─────────────────┘    └────────┬─────────┘                    │   │
│  │                                   │                              │   │
│  └───────────────────────────────────┼──────────────────────────────┘   │
│                                      │                                   │
│  ┌───────────────────────────────────▼──────────────────────────────┐   │
│  │                    AI EXECUTOR SERVICE                            │   │
│  │                                                                   │   │
│  │   ┌─────────────────┐    ┌─────────────────┐                     │   │
│  │   │   Task Queue    │───>│   LLM Executor  │                     │   │
│  │   │   (In-Memory)   │    │   (GPT-4/Claude)│                     │   │
│  │   └─────────────────┘    └────────┬─────────┘                    │   │
│  │                                   │                              │   │
│  └───────────────────────────────────┼──────────────────────────────┘   │
│                                      │                                   │
│  ┌───────────────────────────────────▼──────────────────────────────┐   │
│  │                    EMAIL SENDER SERVICE                           │   │
│  │                                                                   │   │
│  │   ┌─────────────────┐    ┌─────────────────┐                     │   │
│  │   │   Composer      │───>│   SMTP Sender   │                     │   │
│  │   │   (Templates)   │    │   (SendGrid)    │                     │   │
│  │   └─────────────────┘    └─────────────────┘                     │   │
│  │                                                                   │   │
│  └───────────────────────────────────────────────────────────────────┘   │
│                                                                          │
│  ┌───────────────────────────────────────────────────────────────────┐   │
│  │                    DATA LAYER (PostgreSQL)                        │   │
│  │    • inbound_emails • task_specs • task_executions • outbound_emails │   │
│  └───────────────────────────────────────────────────────────────────┘   │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 4. Key Endpoints for Alpha

### 4.1 Email Gateway API (2 endpoints)

| Endpoint | Method | Description | From Full Spec |
|----------|--------|-------------|----------------|
| `/api/v1/gateway/inbound/webhook` | POST | Receive inbound email from provider | EMA-17 |
| `/api/v1/gateway/outbound` | POST | Queue outbound email | EMA-17 |

**DEFERRED:** `/api/v1/gateway/inbound` (manual submission), list endpoints, status polling

### 4.2 Spec Extractor API (2 endpoints)

| Endpoint | Method | Description | From Full Spec |
|----------|--------|-------------|----------------|
| `/api/v1/specs/extract` | POST | Trigger extraction for email | EMA-17 |
| `/api/v1/specs/{specId}` | GET | Get task specification | EMA-17 |

**DEFERRED:** Clarification endpoints, list endpoints, PATCH updates

### 4.3 Routing API (2 endpoints)

| Endpoint | Method | Description | From Full Spec |
|----------|--------|-------------|----------------|
| `/api/v1/routing/evaluate` | POST | Get routing decision | EMA-PRD-03 |
| `/api/v1/routing/{routingId}/status` | GET | Get execution status | EMA-PRD-03 |

**DEFERRED:** `/api/v1/routing/{id}/select` (auto-select in alpha), partner endpoints

### 4.4 Execution API (2 endpoints)

| Endpoint | Method | Description | From Full Spec |
|----------|--------|-------------|----------------|
| `/api/v1/tasks/{taskId}` | GET | Get task status | EMA-18 |
| `/api/v1/tasks/{taskId}/result` | GET | Get task deliverable | EMA-18 |

**DEFERRED:** Partner callbacks, auction endpoints, admin endpoints

**Total Alpha Endpoints: 8** (vs 40+ in full specs)

---

## 5. Build Order / Sequencing

### Phase 1: Email Pipeline (Week 1-2)

```
Week 1:
├── Day 1-2: Email provider setup (SendGrid/Postmark inbound webhook)
├── Day 3-4: Webhook receiver + basic parsing
└── Day 5: Token generation (plus-addressed format)

Week 2:
├── Day 1-2: Outbound email sending
├── Day 3-4: Threading (In-Reply-To, References)
└── Day 5: Integration test (send email → receive email back)
```

**Deliverable:** Email round-trip working

### Phase 2: Spec Extraction (Week 3-4)

```
Week 3:
├── Day 1-2: LLM integration (Claude/GPT-4)
├── Day 3-4: Extraction prompt engineering
└── Day 5: TaskSpec schema + persistence

Week 4:
├── Day 1-2: Intent classification (4 families)
├── Day 3-4: Confidence scoring (simplified)
└── Day 5: Integration (email → parsed spec)
```

**Deliverable:** Inbound email parsed to structured TaskSpec

### Phase 3: Routing & Execution (Week 5-6)

```
Week 5:
├── Day 1-2: Task family eligibility (always first-party AI)
├── Day 3-4: Fixed pricing quote generation
└── Day 5: Auto-acceptance (no user selection in alpha)

Week 6:
├── Day 1-2: AI Executor queue + worker
├── Day 3-4: Task execution with LLM
└── Day 5: Result persistence + completion email
```

**Deliverable:** End-to-end flow working

### Phase 4: Polish & Deploy (Week 7-8)

```
Week 7:
├── Day 1-2: Error handling + retry logic
├── Day 3-4: Basic logging + monitoring
└── Day 5: Load testing (target: 100 emails/hour)

Week 8:
├── Day 1-2: Documentation + runbook
├── Day 3-4: Staging deployment
└── Day 5: Alpha launch
```

**Deliverable:** Production-ready alpha

---

## 6. Simplified Data Model

### 6.1 Alpha Database Schema (PostgreSQL)

```sql
-- Inbound emails (simplified from EMA-17)
CREATE TABLE inbound_emails (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  received_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
  
  from_address VARCHAR(320) NOT NULL,
  subject TEXT NOT NULL,
  body_text TEXT NOT NULL,
  
  routing_token VARCHAR(128),
  task_id UUID,
  
  status VARCHAR(20) DEFAULT 'received',  -- received, processed, failed
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Task specifications (simplified from EMA-17)
CREATE TABLE task_specs (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  email_id UUID NOT NULL REFERENCES inbound_emails(id),
  
  task_family VARCHAR(50) NOT NULL,      -- email_draft, research_quick, etc.
  objective TEXT NOT NULL,
  deliverables JSONB DEFAULT '[]',
  constraints JSONB DEFAULT '{}',
  
  parse_confidence DECIMAL(3,2) NOT NULL,
  status VARCHAR(20) DEFAULT 'parsed',   -- parsed, executing, completed, failed
  
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Task executions (simplified from EMA-18)
CREATE TABLE task_executions (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  task_spec_id UUID NOT NULL REFERENCES task_specs(id),
  
  executor_type VARCHAR(20) DEFAULT 'first_party_ai',
  
  status VARCHAR(20) DEFAULT 'queued',   -- queued, executing, completed, failed
  progress INTEGER DEFAULT 0,
  
  result_text TEXT,
  result_metadata JSONB,
  
  started_at TIMESTAMPTZ,
  completed_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Outbound emails (simplified from EMA-17)
CREATE TABLE outbound_emails (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  task_id UUID,
  
  to_address VARCHAR(320) NOT NULL,
  subject TEXT NOT NULL,
  body_text TEXT NOT NULL,
  
  in_reply_to VARCHAR(255),
  
  status VARCHAR(20) DEFAULT 'queued',   -- queued, sent, failed
  sent_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_emails_status ON inbound_emails(status);
CREATE INDEX idx_specs_status ON task_specs(status);
CREATE INDEX idx_executions_status ON task_executions(status);
CREATE INDEX idx_outbound_status ON outbound_emails(status);
```

**Table Count:** 4 (vs 15+ in full specs)

### 6.2 No Redis Required for Alpha

- Task queue: Use PostgreSQL with `FOR UPDATE SKIP LOCKED`
- Token cache: Query DB directly (low volume)
- Rate limiting: Defer to provider

---

## 7. Deferred Items List

### 7.1 Deferred to Beta

| Item | Full Spec Source | Beta Priority |
|------|-----------------|---------------|
| Clarification loop (2 rounds) | EMA-17 §5 | P1 |
| Partner registration API | EMA-18 §4 | P1 |
| Partner credential verification | EMA-14 §9, EMA-18 §4.2 | P1 |
| Auction/bidding system | EMA-18 §5 | P1 |
| Multi-option quotes | EMA-PRD-03 §6 | P2 |
| Human escalation paths | EMA-PRD-03 §7 | P2 |
| Status callbacks (partner) | EMA-14 §5, EMA-18 §4.6 | P2 |
| Spam/DKIM/DMARC validation | EMA-17 §3.1.2 | P2 |
| Rate limiting (EMA-10) | EMA-17 §8.3 | P3 |
| Full audit trails (EMA-11) | EMA-17 §8.4 | P3 |

### 7.2 Deferred to GA

| Item | Full Spec Source | GA Priority |
|------|-----------------|-------------|
| Regulated task families | EMA-18 §3.3, EMA-PRD-03 §5.2 | P1 |
| License verification APIs | EMA-PRD-03 §5.2 | P1 |
| Partner health monitoring | EMA-18 §4.5 | P2 |
| Self-service partner portal | EMA-18 §10.3 | P2 |
| Dispute resolution | EMA-18 §10.3 | P3 |
| Advanced analytics | EMA-18 §10.3 | P3 |

### 7.3 Out of Scope (May Never Build)

| Item | Reason |
|------|--------|
| Subdomain token routing | Plus-addressed sufficient |
| Multiple MX failover | Single provider adequate |
| Custom partner pricing models | Fixed pricing for simplicity |
| Healthcare task family | Regulatory complexity extreme |

---

## 8. Technical Risks & Simplifications

### 8.1 Risks

| Risk | Impact | Mitigation |
|------|--------|------------|
| **LLM extraction accuracy** | Poor specs → bad execution | Manual review for alpha users; collect data for prompt tuning |
| **Email deliverability** | Completion emails go to spam | Use established provider (SendGrid); warm up domain |
| **Infinite loops** | Reply parsing fails → re-extraction | Check routing token; max 3 replies per thread |
| **Cost overruns** | Expensive LLM calls | Budget alerts; per-task cost caps; use GPT-4o-mini for classification |
| **Provider downtime** | Email/LLM unavailable | Retry queue with backoff; manual intervention path |

### 8.2 Simplifications

| Full Spec Feature | Alpha Simplification |
|-------------------|---------------------|
| 3 routing token mechanisms | Plus-addressed only |
| 5-stage extraction pipeline | Single LLM call |
| 2-round clarification loop | Proceed with best-effort |
| Competitive auction | Fixed pricing, auto-accept |
| Partner/human routing | First-party AI only |
| Task family registry | Hardcoded 4 families |
| Complex scoring algorithm | Simple eligibility check |
| Full observability stack | Console logging + basic metrics |

---

## 9. Estimated Effort

| Component | Effort | Engineers | Notes |
|-----------|--------|-----------|-------|
| **Email Gateway** | 2 weeks | 1 | Webhook + sender setup |
| **Spec Extractor** | 2 weeks | 1 | LLM integration + parsing |
| **Routing Service** | 1 week | 1 | Simplified; mostly pass-through |
| **AI Executor** | 1 week | 1 | Queue + LLM execution |
| **Integration** | 1 week | 1 | End-to-end testing |
| **Deploy + Polish** | 1 week | 1 | Infra, docs, monitoring |
| **TOTAL** | **8 weeks** | **1-2** | Single engineer can build MVP |

---

## 10. Success Criteria for Alpha

### 10.1 Functional

- [ ] User sends email to `assistant@emailgpt.io`
- [ ] System extracts task intent with >70% accuracy
- [ ] Task executes within 5 minutes (email_draft, research_quick)
- [ ] User receives completion email with deliverable
- [ ] Reply threading works (user can reply to add context)

### 10.2 Non-Functional

- [ ] Handles 100 emails/hour sustained
- [ ] P99 latency < 30 seconds (email to response)
- [ ] 99% uptime during alpha period
- [ ] No data loss (emails stored before processing)

### 10.3 Learning Goals

- [ ] Understand extraction accuracy across task types
- [ ] Identify top clarification-needed scenarios (for beta)
- [ ] Validate pricing assumptions
- [ ] Collect user feedback for routing preferences

---

## 11. Migration Path to Beta

When alpha succeeds, expand incrementally:

```
Alpha (Now)                    Beta (+3 months)
────────────────────────────────────────────────────
First-party AI only      ───→  + Partner integration
Fixed pricing            ───→  + Dynamic quotes
4 task families          ───→  + 8 task families
No clarification         ───→  + 2-round clarification
Auto-accept quotes       ───→  + User selection
Basic logging            ───→  + Full audit trails
```

**Key:** Alpha schema is subset of beta schema. No breaking changes.

---

## Appendix A: Alpha Task Family Definitions

```yaml
task_families:
  email_draft:
    description: "Compose or revise emails"
    example_requests:
      - "Draft a follow-up email to John about the proposal"
      - "Write a thank you email for the interview"
    execution_time: 1-2 minutes
    price: $0.00 (alpha)

  research_quick:
    description: "Quick information lookup and synthesis"
    example_requests:
      - "Find 5 competitors to Acme Corp in the CRM space"
      - "What are the latest trends in sustainable packaging?"
    execution_time: 2-5 minutes
    price: $0.00 (alpha)

  writing_assist:
    description: "General content creation"
    example_requests:
      - "Write a blog outline about remote work productivity"
      - "Create 5 social media post ideas for our product launch"
    execution_time: 2-5 minutes
    price: $0.00 (alpha)

  summarization:
    description: "Summarize documents or information"
    example_requests:
      - "Summarize this meeting transcript"
      - "Give me key points from this article"
    execution_time: 1-3 minutes
    price: $0.00 (alpha)
```

---

## Appendix B: Alpha LLM Prompt (Spec Extraction)

```text
You are a task specification extractor for an email assistant service.
Parse the following email and extract a structured task specification.

<email>
From: {{from}}
Subject: {{subject}}
Body:
{{body}}
</email>

Extract JSON with these fields:
{
  "task_family": "email_draft|research_quick|writing_assist|summarization|unknown",
  "objective": "Clear statement of what the user wants",
  "deliverables": ["List of expected outputs"],
  "constraints": {
    "deadline": "ISO8601 or null",
    "word_count": "number or null",
    "tone": "professional|casual|friendly|null"
  },
  "confidence": 0.0-1.0
}

Rules:
1. If task doesn't fit known families, use "unknown"
2. Extract only explicit information, don't invent
3. Set confidence based on clarity of request
4. If request is ambiguous, note in objective
```

---

## Appendix C: Sequence Diagram (Alpha Happy Path)

```
User                Gateway          Extractor        Router          Executor        Sender
 │                    │                 │               │                │              │
 │──── Email ────────>│                 │               │                │              │
 │                    │── Parse ───────>│               │                │              │
 │                    │                 │── TaskSpec ──>│                │              │
 │                    │                 │               │── Auto-Quote ─>│              │
 │                    │                 │               │                │── Execute ──>│
 │                    │                 │               │                │              │
 │                    │                 │               │                │<── Result ───│
 │                    │                 │               │                │              │
 │                    │                 │               │                │── Compose ──>│
 │<─────────────────── Completion Email ───────────────────────────────────────────────│
 │                    │                 │               │                │              │
```

---

*Implementation cut approved for alpha engineering.*  
*CTO | EmailGPT | 2026-05-01*
