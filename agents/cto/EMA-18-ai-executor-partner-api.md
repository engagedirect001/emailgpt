# EMA-18: AI Executor Runtime & Agent Partner API

**Version:** 1.0  
**Status:** Draft  
**Date:** 2026-05-01  
**Owner:** CTO (ecf6deba-d33c-447b-93a7-7b7dbbe80b7b)  
**Timeline:** Alpha Q3 2026, Beta Q4 2026

---

## 1. Executive Summary

This specification defines the AI Executor Runtime and Agent Partner API for EmailGPT. It establishes:

1. **AI Executor Runtime**: First-party agent execution environment for approved task families
2. **Agent Partner API**: Integration framework for specialized agents (Sierra, Findem, ContractAlign)
3. **Auction System**: Competitive bidding and optimal routing mechanism

### Scope

| Component | Description | FR Reference |
|-----------|-------------|--------------|
| AI Executor Runtime | First-party task execution engine | FR-AIEXEC-001 to FR-AIEXEC-004 |
| Partner Registration | Agent onboarding and verification | FR-PARTNER-001 to FR-PARTNER-006 |
| Auction System | Quote collection and routing | FR-AUCTION-001 to FR-AUCTION-004 |

### Related Specifications

- **EMA-14**: Partner API Contract and Onboarding Requirements
- **EMA-PRD-03**: Executor Routing Layer
- **EMA-10**: Rate Limiting
- **EMA-11**: Audit Trails

---

## 2. AI Executor Runtime Architecture

### 2.1 System Overview

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        AI EXECUTOR RUNTIME                               │
│                                                                         │
│  ┌──────────────┐    ┌──────────────┐    ┌──────────────────────────┐ │
│  │ Task Family  │    │   Executor   │    │    Capability Engine     │ │
│  │   Registry   │───>│   Manager    │───>│  (Model Selection, etc.) │ │
│  └──────────────┘    └──────────────┘    └──────────────────────────┘ │
│         │                   │                         │               │
│         │            ┌──────┴──────┐                  │               │
│         │            ▼             ▼                  │               │
│         │    ┌─────────────┐ ┌─────────────┐         │               │
│         │    │ First-Party │ │   Partner   │         │               │
│         │    │  Executors  │ │  Connector  │         │               │
│         │    └─────────────┘ └─────────────┘         │               │
│         │            │             │                  │               │
│  ┌──────▼──────────────────────────────────────────────────────────┐ │
│  │                     TASK QUEUE (Priority)                        │ │
│  └──────────────────────────────────────────────────────────────────┘ │
│                                │                                      │
│  ┌──────────────────────────────────────────────────────────────────┐ │
│  │                     AUDIT & COMPLIANCE LAYER                     │ │
│  └──────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────┘
                                │
              ┌─────────────────┼─────────────────┐
              ▼                 ▼                 ▼
       ┌───────────┐    ┌────────────┐    ┌────────────┐
       │   Sierra  │    │   Findem   │    │ Contract-  │
       │           │    │            │    │   Align    │
       └───────────┘    └────────────┘    └────────────┘
```

### 2.2 First-Party Executor Subsystem (FR-AIEXEC-001)

The AI Executor Runtime provides native execution for approved task families without external partner dependencies.

```typescript
interface AIExecutorRuntime {
  runtimeId: string;
  version: string;
  status: 'initializing' | 'healthy' | 'degraded' | 'shutdown';
  
  // Capacity management
  capacity: {
    maxConcurrentTasks: number;      // Default: 1000
    currentLoad: number;
    queueDepth: number;
    avgLatencyMs: number;
  };
  
  // Model configuration
  models: {
    primary: string;                  // e.g., "gpt-4-turbo"
    fallback: string;                 // e.g., "gpt-3.5-turbo"
    specialized: Map<TaskFamily, string>;
  };
  
  // Health metrics
  health: {
    uptime: number;
    successRate: number;
    errorRate: number;
    p99LatencyMs: number;
  };
}
```

### 2.3 Executor Process Lifecycle (FR-AIEXEC-002)

```
┌─────────┐    ┌──────────┐    ┌───────────┐    ┌───────────┐    ┌──────────┐
│ RECEIVE │───>│ VALIDATE │───>│  EXECUTE  │───>│  VERIFY   │───>│ COMPLETE │
└─────────┘    └──────────┘    └───────────┘    └───────────┘    └──────────┘
     │              │                │                │               │
     │         ┌────┴────┐      ┌────┴────┐      ┌────┴────┐         │
     │         ▼         ▼      ▼         ▼      ▼         ▼         │
     │      REJECT    ESCALATE  ERROR   TIMEOUT  FAIL   REVISION     │
     │         │         │        │         │      │         │       │
     └─────────┴─────────┴────────┴─────────┴──────┴─────────┴───────┘
                              (Error Handling)
```

**State Transitions:**

| State | Description | Next States |
|-------|-------------|-------------|
| `received` | Task accepted into queue | `validating`, `rejected` |
| `validating` | Checking task family approval | `queued`, `rejected`, `escalated` |
| `queued` | Awaiting executor capacity | `executing` |
| `executing` | Active processing | `verifying`, `error`, `timeout` |
| `verifying` | Output quality check | `completed`, `revision`, `failed` |
| `completed` | Successfully finished | Terminal |
| `rejected` | Invalid/unapproved task | Terminal |
| `escalated` | Requires human/partner | Handoff to routing |
| `error` | Execution error | `queued` (retry), `failed` |
| `failed` | Unrecoverable failure | Terminal |

### 2.4 Resource Management (FR-AIEXEC-003)

```typescript
interface ExecutorResourceConfig {
  // Compute allocation
  compute: {
    cpuUnits: number;
    memoryMb: number;
    gpuEnabled: boolean;
  };
  
  // Rate limiting per task family
  rateLimits: {
    taskFamily: string;
    maxPerMinute: number;
    maxPerHour: number;
    maxConcurrent: number;
    burstAllowance: number;
  }[];
  
  // Cost controls
  costLimits: {
    maxTokensPerTask: number;
    maxCostPerTask: number;
    dailyBudget: number;
    alertThreshold: number;
  };
  
  // Timeout configuration
  timeouts: {
    taskFamily: string;
    softTimeoutMs: number;
    hardTimeoutMs: number;
    gracefulShutdownMs: number;
  }[];
}
```

### 2.5 Observability & Metrics (FR-AIEXEC-004)

```typescript
interface ExecutorMetrics {
  // Real-time counters
  counters: {
    tasksReceived: number;
    tasksCompleted: number;
    tasksFailed: number;
    tasksEscalated: number;
  };
  
  // Latency histograms (percentiles)
  latency: {
    p50Ms: number;
    p90Ms: number;
    p99Ms: number;
    p999Ms: number;
  };
  
  // Quality metrics
  quality: {
    outputAccuracy: number;        // 0-1 score
    revisionRate: number;          // % requiring revision
    userSatisfaction: number;      // Feedback-based
  };
  
  // Resource utilization
  utilization: {
    cpuPercent: number;
    memoryPercent: number;
    queueSaturation: number;
  };
}
```

---

## 3. Task Family Approval System

### 3.1 Task Family Registry

The approval system determines which task families the first-party AI executor can handle natively.

```typescript
interface TaskFamilyRegistry {
  families: TaskFamilyConfig[];
  defaultPolicy: 'allow' | 'deny';    // Default: deny
  lastUpdated: timestamp;
  version: number;
}

interface TaskFamilyConfig {
  familyId: string;
  displayName: string;
  description: string;
  
  // Approval status
  approval: {
    status: 'approved' | 'pending' | 'denied' | 'deprecated';
    approvedBy: string;
    approvedAt: timestamp;
    reviewDue: timestamp;
    conditions: string[];
  };
  
  // Execution parameters
  execution: {
    allowFirstParty: boolean;
    allowPartners: boolean;
    allowHumans: boolean;
    requiredCapabilities: string[];
    maxComplexity: number;
    regulated: boolean;
    licensingRequired: boolean;
  };
  
  // Quality requirements
  quality: {
    minConfidence: number;
    requiredVerification: 'none' | 'automated' | 'human';
    auditLevel: 'minimal' | 'standard' | 'comprehensive';
  };
}
```

### 3.2 Approved Task Families (First-Party AI)

| Family ID | Status | Max Complexity | Regulated | Notes |
|-----------|--------|----------------|-----------|-------|
| `email_draft` | ✅ Approved | 6 | No | Core functionality |
| `email_reply` | ✅ Approved | 6 | No | Context-aware responses |
| `schedule_mgmt` | ✅ Approved | 5 | No | Calendar operations |
| `research_quick` | ✅ Approved | 4 | No | Information lookup |
| `writing_assist` | ✅ Approved | 6 | No | Content creation |
| `summarization` | ✅ Approved | 5 | No | Document summaries |
| `translation` | ✅ Approved | 5 | No | Language translation |
| `data_formatting` | ✅ Approved | 4 | No | Data transformation |

### 3.3 Partner/Human-Only Task Families

| Family ID | Reason | Required Credentials |
|-----------|--------|---------------------|
| `legal_review` | Regulated | Bar license, malpractice insurance |
| `tax_preparation` | Regulated | CPA/EA, IRS PTIN |
| `financial_planning` | Regulated | Series 65/66, RIA |
| `medical_triage` | Regulated | MD/DO/PA/NP license |
| `compliance_audit` | High complexity | Domain certification |
| `contract_negotiation` | High stakes | Legal credentials |

### 3.4 Approval Workflow

```
┌─────────────┐    ┌──────────────┐    ┌─────────────┐    ┌──────────┐
│  PROPOSED   │───>│   REVIEW     │───>│   TESTING   │───>│ APPROVED │
└─────────────┘    └──────────────┘    └─────────────┘    └──────────┘
      │                   │                   │
      │            ┌──────┴──────┐     ┌──────┴──────┐
      │            ▼             ▼     ▼             ▼
      │         DENIED      MORE_INFO  FAILED    CONDITIONAL
      │            │             │       │           │
      └────────────┴─────────────┴───────┴───────────┘
```

**Review Criteria:**
1. Regulatory requirements assessment
2. Risk analysis (data sensitivity, outcome impact)
3. Quality benchmark testing (>95% accuracy required)
4. Latency requirements validation
5. Cost-benefit analysis

---

## 4. Agent Partner API

### 4.1 Partner Registration (FR-PARTNER-001)

```typescript
interface PartnerRegistrationRequest {
  // Organization details
  organization: {
    legalName: string;
    dba: string;
    taxId: string;
    jurisdiction: string;
    address: Address;
    website: string;
  };
  
  // Technical contact
  contacts: {
    technical: Contact;
    business: Contact;
    escalation: Contact;
  };
  
  // Capabilities declaration
  capabilities: PartnerCapability[];
  
  // Integration endpoints
  endpoints: {
    quoteEndpoint: string;          // POST /quotes
    taskEndpoint: string;           // POST /tasks
    statusEndpoint: string;         // GET /tasks/{id}
    webhookCallbackUrl: string;     // Receive callbacks
  };
  
  // Credentials
  credentials: {
    licenses: LicenseInfo[];
    certifications: CertificationInfo[];
    insurance: InsuranceInfo;
  };
  
  // Compliance
  compliance: {
    soc2Certified: boolean;
    gdprCompliant: boolean;
    hipaaCompliant: boolean;
    dataResidency: string[];
  };
}

interface PartnerCapability {
  taskFamily: string;
  taskTypes: string[];
  jurisdictions: string[];
  languages: string[];
  
  capacity: {
    maxConcurrent: number;
    avgTurnaroundMinutes: number;
    peakHoursUtc: number[];
  };
  
  pricing: {
    model: 'per_task' | 'per_hour' | 'per_token' | 'subscription';
    baseRate: number;
    currency: string;
    volumeDiscounts: VolumeDiscount[];
  };
  
  quality: {
    guaranteedAccuracy: number;
    avgSatisfactionScore: number;
    revisionPolicy: string;
  };
}
```

### 4.2 Partner Verification Flow (FR-PARTNER-002)

```
┌────────────────┐    ┌────────────────┐    ┌────────────────┐
│  SUBMITTED     │───>│   DOCUMENT     │───>│  CREDENTIAL    │
│                │    │   REVIEW       │    │  VERIFICATION  │
└────────────────┘    └────────────────┘    └────────────────┘
                              │                      │
                      ┌───────┴───────┐      ┌───────┴───────┐
                      ▼               ▼      ▼               ▼
               DOCS_INCOMPLETE   DOCS_OK   CREDS_INVALID  CREDS_VALID
                      │               │          │             │
                      │               │          │             ▼
                      │               │          │    ┌────────────────┐
                      │               │          │    │   TECHNICAL    │
                      │               │          │    │   INTEGRATION  │
                      │               │          │    └────────────────┘
                      │               │          │             │
                      │               │          │      ┌──────┴──────┐
                      │               │          │      ▼             ▼
                      │               │          │   TEST_PASS    TEST_FAIL
                      │               │          │      │             │
                      │               │          │      ▼             │
                      │               │          │ ┌──────────┐       │
                      │               │          │ │ APPROVED │       │
                      │               │          │ └──────────┘       │
                      │               │          │                    │
                      └───────────────┴──────────┴────────────────────┘
                                         (Rejection/Resubmit)
```

### 4.3 Partner Status Model (FR-PARTNER-003)

```typescript
enum PartnerStatus {
  PENDING_SUBMISSION = 'pending_submission',
  PENDING_VERIFICATION = 'pending_verification',
  VERIFICATION_FAILED = 'verification_failed',
  INTEGRATION_TESTING = 'integration_testing',
  ACTIVE = 'active',
  PAUSED = 'paused',
  SUSPENDED = 'suspended',
  TERMINATED = 'terminated'
}

interface PartnerStatusTransition {
  fromStatus: PartnerStatus;
  toStatus: PartnerStatus;
  trigger: string;
  requiredApproval: 'none' | 'system' | 'admin';
  notification: boolean;
}
```

### 4.4 Partner Capability Discovery (FR-PARTNER-004)

```typescript
interface CapabilityQuery {
  taskFamily: string;
  taskType?: string;
  jurisdiction?: string;
  urgency?: 'low' | 'normal' | 'high' | 'urgent';
  budget?: {
    max: number;
    currency: string;
  };
  requiredCapabilities?: string[];
}

interface CapabilityMatch {
  partnerId: string;
  partnerName: string;
  matchScore: number;           // 0-100
  
  capabilities: {
    taskFamily: string;
    supported: boolean;
    confidence: number;
  }[];
  
  availability: {
    currentLoad: number;        // 0-100%
    estimatedWaitMinutes: number;
    acceptingNewTasks: boolean;
  };
  
  pricing: {
    estimatedCost: number;
    currency: string;
    priceConfidence: number;    // 0-1
  };
  
  quality: {
    historicalAccuracy: number;
    satisfactionScore: number;
    onTimeDeliveryRate: number;
  };
}
```

### 4.5 Partner Health Monitoring (FR-PARTNER-005)

```typescript
interface PartnerHealthCheck {
  partnerId: string;
  timestamp: timestamp;
  
  connectivity: {
    quoteEndpointUp: boolean;
    taskEndpointUp: boolean;
    webhookDeliverable: boolean;
    latencyMs: number;
  };
  
  performance: {
    tasksLast24h: number;
    successRate: number;
    avgResponseTimeMs: number;
    errorRate: number;
  };
  
  sla: {
    quoteResponseSlaMs: number;
    quoteResponseActualMs: number;
    slaMet: boolean;
    slaViolations24h: number;
  };
  
  alerts: PartnerAlert[];
}

interface PartnerAlert {
  alertId: string;
  severity: 'info' | 'warning' | 'critical';
  type: string;
  message: string;
  timestamp: timestamp;
  acknowledged: boolean;
}
```

### 4.6 Partner Communication Protocol (FR-PARTNER-006)

**Outbound (EmailGPT → Partner):**

```typescript
// Quote request
POST /partner/{partnerId}/quotes
{
  "quoteRequestId": "qr_abc123",
  "taskFamily": "contract_review",
  "taskSpec": {
    "description": "NDA review for employment",
    "complexity": 5,
    "urgency": "normal",
    "jurisdiction": "US-CA",
    "attachments": ["doc_123"]
  },
  "budgetCap": {
    "amount": 500,
    "currency": "USD"
  },
  "deadline": "2026-05-02T18:00:00Z",
  "responseDeadline": "2026-05-01T04:00:00Z"
}

// Task handoff (after quote acceptance)
POST /partner/{partnerId}/tasks
{
  "taskId": "task_xyz789",
  "acceptedQuoteId": "quote_def456",
  "taskSpec": { ... },
  "attachments": [ ... ],
  "callbackUrl": "https://api.emailgpt.com/callbacks/tasks",
  "deadline": "2026-05-02T18:00:00Z"
}
```

**Inbound (Partner → EmailGPT):**

```typescript
// Status callback
POST /api/v1/callbacks/partner/status
{
  "taskId": "task_xyz789",
  "partnerId": "partner_abc",
  "status": "in_progress",
  "progress": 45,
  "estimatedCompletionTime": "2026-05-02T14:00:00Z",
  "notes": "Reviewing Section 3 confidentiality clauses"
}

// Completion callback
POST /api/v1/callbacks/partner/complete
{
  "taskId": "task_xyz789",
  "partnerId": "partner_abc",
  "status": "completed",
  "result": {
    "deliverables": ["doc_output_123"],
    "summary": "NDA review complete with 3 recommended changes",
    "metadata": { ... }
  },
  "actualCost": {
    "amount": 425,
    "currency": "USD"
  },
  "completedAt": "2026-05-02T12:30:00Z"
}
```

---

## 5. Auction System

### 5.1 Auction Model (FR-AUCTION-001)

```typescript
interface Auction {
  auctionId: string;
  taskId: string;
  
  // Task context
  task: {
    family: string;
    type: string;
    complexity: number;
    urgency: 'low' | 'normal' | 'high' | 'urgent';
    jurisdiction: string;
    deadline: timestamp;
  };
  
  // Auction parameters
  parameters: {
    minBids: number;              // Minimum bids before closing (default: 1)
    maxBids: number;              // Maximum bids to accept (default: 10)
    biddingWindowMs: number;      // Time window for bids (default: 30000)
    reservePrice?: number;        // Optional max price
    preferredPartners?: string[]; // Priority invitations
  };
  
  // State
  status: AuctionStatus;
  bids: Bid[];
  invitations: AuctionInvitation[];
  
  // Outcome
  winner?: {
    bidId: string;
    partnerId: string;
    selectedAt: timestamp;
    selectionReason: string;
  };
  
  // Timestamps
  createdAt: timestamp;
  openedAt?: timestamp;
  closedAt?: timestamp;
  resolvedAt?: timestamp;
}

enum AuctionStatus {
  DRAFT = 'draft',
  INVITING = 'inviting',
  BIDDING = 'bidding',
  CLOSED = 'closed',
  EVALUATING = 'evaluating',
  RESOLVED = 'resolved',
  CANCELLED = 'cancelled',
  EXPIRED = 'expired'
}
```

### 5.2 Bid Collection (FR-AUCTION-002)

```typescript
interface Bid {
  bidId: string;
  auctionId: string;
  partnerId: string;
  
  // Quote details
  quote: {
    price: number;
    currency: string;
    estimatedMinutes: number;
    confidence: number;           // 0-1 (partner's confidence in delivery)
    validUntil: timestamp;
  };
  
  // Partner context
  context: {
    currentLoad: number;          // 0-100%
    similarTasksCompleted: number;
    avgQualityScore: number;
    assignedExecutor?: string;    // Named expert if applicable
  };
  
  // Terms
  terms: {
    revisionPolicy: string;
    cancellationPolicy: string;
    guarantees: string[];
  };
  
  // Metadata
  submittedAt: timestamp;
  status: 'pending' | 'accepted' | 'rejected' | 'withdrawn';
}

interface AuctionInvitation {
  partnerId: string;
  sentAt: timestamp;
  respondedAt?: timestamp;
  response: 'pending' | 'accepted' | 'declined' | 'timeout';
  declineReason?: string;
}
```

### 5.3 Scoring Algorithm (FR-AUCTION-003)

```typescript
interface BidScoring {
  // Weight configuration (must sum to 1.0)
  weights: {
    price: number;          // Default: 0.30
    speed: number;          // Default: 0.20
    quality: number;        // Default: 0.35
    reliability: number;    // Default: 0.15
  };
  
  // Scoring functions
  scoreFunctions: {
    price: (bid: Bid, context: AuctionContext) => number;
    speed: (bid: Bid, context: AuctionContext) => number;
    quality: (bid: Bid, partnerHistory: PartnerHistory) => number;
    reliability: (bid: Bid, partnerHistory: PartnerHistory) => number;
  };
}

interface BidEvaluation {
  bidId: string;
  partnerId: string;
  
  // Individual scores (0-100)
  scores: {
    price: number;
    speed: number;
    quality: number;
    reliability: number;
  };
  
  // Weighted total
  totalScore: number;
  
  // Ranking
  rank: number;
  isWinner: boolean;
  
  // Evaluation details
  evaluation: {
    priceNormalized: number;      // vs. budget/average
    speedNormalized: number;      // vs. deadline/urgency
    qualityIndicators: string[];
    reliabilityIndicators: string[];
    bonuses: ScoringBonus[];
    penalties: ScoringPenalty[];
  };
}
```

**Scoring Formula:**

```
TOTAL_SCORE = Σ(weight_i × normalized_score_i) + bonuses - penalties

Where:
  price_score = 100 × (1 - (bid_price / reserve_price))
  speed_score = 100 × (1 - (estimated_time / deadline_time))
  quality_score = historical_accuracy × 100
  reliability_score = on_time_rate × 100

Bonuses:
  +5  if partner is preferred
  +3  if partner has domain specialization
  +2  if partner has capacity headroom

Penalties:
  -10 if partner has recent SLA violations
  -5  if partner's load > 80%
  -3  if bid confidence < 0.8
```

### 5.4 Winner Selection & Routing (FR-AUCTION-004)

```typescript
interface AuctionResolution {
  auctionId: string;
  
  // Selection outcome
  outcome: 'winner_selected' | 'no_eligible_bids' | 'cancelled' | 'expired';
  
  // Winner details (if selected)
  winner?: {
    bidId: string;
    partnerId: string;
    finalScore: number;
    acceptedQuote: {
      price: number;
      currency: string;
      estimatedMinutes: number;
    };
  };
  
  // Routing action
  routing: {
    action: 'assign_partner' | 'escalate_human' | 'first_party_fallback' | 'reject';
    target: string;
    reason: string;
  };
  
  // All bid rankings (for audit)
  rankings: BidEvaluation[];
  
  // Decision audit
  audit: {
    evaluatedAt: timestamp;
    evaluatedBy: 'system' | 'admin';
    algorithmVersion: string;
    overrideApplied: boolean;
    overrideReason?: string;
  };
}
```

**Routing Decision Tree:**

```
START
  │
  ├─► Any bids received?
  │     ├─► NO ──► Is first-party eligible?
  │     │           ├─► YES ──► Route to first-party AI
  │     │           └─► NO  ──► Escalate to human
  │     │
  │     └─► YES ──► Calculate scores
  │                   │
  │                   ├─► Winner score >= threshold?
  │                   │     ├─► YES ──► Assign to winner
  │                   │     └─► NO  ──► Consider fallback
  │                   │
  │                   └─► Multiple tied winners?
  │                         ├─► YES ──► Prefer by: reliability > speed > price
  │                         └─► NO  ──► Select highest score
  │
  └─► User override specified?
        ├─► YES ──► Honor user selection (if eligible)
        └─► NO  ──► Use algorithmic selection
```

---

## 6. Integration with EMA-14 Partner API Contract

### 6.1 API Contract Alignment

This specification implements the contract defined in EMA-14:

| EMA-14 Requirement | Implementation |
|-------------------|----------------|
| `POST /quotes` | Partner registration endpoint + webhook invocations |
| `POST /tasks` | Task handoff after auction resolution |
| `GET /tasks/{id}` | Partner status polling (optional) |
| `POST /callbacks/status` | Inbound status webhook handler |
| `POST /callbacks/final` | Inbound completion webhook handler |
| Auth model | Service-to-service API keys with HMAC signing |

### 6.2 Quote Schema Mapping

EMA-14 quote schema maps to auction bid:

```typescript
// EMA-14 Quote Response → Auction Bid
function mapQuoteToBid(quote: EMA14Quote, partnerId: string): Bid {
  return {
    bidId: generateBidId(),
    auctionId: quote.requestContext.auctionId,
    partnerId: partnerId,
    quote: {
      price: quote.price,
      currency: quote.currency,
      estimatedMinutes: quote.etaSeconds / 60,
      confidence: quote.confidence,
      validUntil: quote.expiresAt
    },
    context: {
      currentLoad: quote.partnerContext?.load || 0,
      similarTasksCompleted: quote.partnerContext?.experience || 0,
      avgQualityScore: quote.partnerContext?.qualityScore || 0
    },
    terms: {
      revisionPolicy: quote.terms?.revisions || 'standard',
      cancellationPolicy: quote.terms?.cancellation || 'standard',
      guarantees: quote.guarantees || []
    },
    submittedAt: new Date(),
    status: 'pending'
  };
}
```

### 6.3 Task Handoff Integration

```typescript
// After auction resolution, hand off to winning partner
async function executeTaskHandoff(
  resolution: AuctionResolution,
  taskSpec: TaskSpec
): Promise<TaskAssignment> {
  
  const partner = await getPartner(resolution.winner.partnerId);
  
  // EMA-14 compliant task handoff
  const handoff: EMA14TaskHandoff = {
    taskId: taskSpec.taskId,
    selectedQuoteId: resolution.winner.bidId,
    normalizedTaskSpec: taskSpec,
    attachments: taskSpec.attachments,
    deadline: taskSpec.deadline,
    contactChannel: taskSpec.escalationChannel,
    auditContext: {
      auctionId: resolution.auctionId,
      routingDecision: resolution.routing,
      timestamp: new Date().toISOString()
    },
    paymentAuthorizationState: 'authorized'
  };
  
  // POST to partner's task endpoint
  const response = await callPartnerAPI(
    partner.endpoints.taskEndpoint,
    'POST',
    handoff,
    partner.authConfig
  );
  
  return {
    taskId: taskSpec.taskId,
    partnerId: partner.partnerId,
    partnerTaskRef: response.partnerTaskId,
    status: 'assigned',
    assignedAt: new Date()
  };
}
```

---

## 7. API Endpoints

### 7.1 Partner Management

```http
# Register new partner
POST /api/v1/partners
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "organization": { ... },
  "capabilities": [ ... ],
  "endpoints": { ... },
  "credentials": { ... }
}

Response: 201 Created
{
  "partnerId": "partner_abc123",
  "status": "pending_verification",
  "verificationToken": "verify_xyz789",
  "nextSteps": [ ... ]
}
```

```http
# Get partner details
GET /api/v1/partners/{partnerId}
Authorization: Bearer {token}

Response: 200 OK
{
  "partnerId": "partner_abc123",
  "name": "ContractAlign",
  "status": "active",
  "capabilities": [ ... ],
  "reputation": { ... },
  "health": { ... }
}
```

```http
# Update partner capabilities
PATCH /api/v1/partners/{partnerId}/capabilities
Authorization: Bearer {partner_token}
Content-Type: application/json

{
  "capabilities": [ ... ]
}
```

```http
# Pause/resume partner
POST /api/v1/partners/{partnerId}/status
Authorization: Bearer {partner_token}
Content-Type: application/json

{
  "action": "pause",
  "reason": "Scheduled maintenance",
  "resumeAt": "2026-05-02T06:00:00Z"
}
```

### 7.2 Auction Management

```http
# Create auction for task
POST /api/v1/auctions
Authorization: Bearer {service_token}
Content-Type: application/json

{
  "taskId": "task_xyz789",
  "taskFamily": "contract_review",
  "taskSpec": { ... },
  "parameters": {
    "minBids": 2,
    "biddingWindowMs": 30000,
    "reservePrice": 500
  }
}

Response: 201 Created
{
  "auctionId": "auction_abc123",
  "status": "inviting",
  "invitedPartners": ["partner_1", "partner_2", "partner_3"],
  "biddingDeadline": "2026-05-01T04:00:30Z"
}
```

```http
# Get auction status
GET /api/v1/auctions/{auctionId}
Authorization: Bearer {token}

Response: 200 OK
{
  "auctionId": "auction_abc123",
  "status": "bidding",
  "bids": [ ... ],
  "remainingTimeMs": 15000
}
```

```http
# Submit bid (partner endpoint)
POST /api/v1/auctions/{auctionId}/bids
Authorization: Bearer {partner_token}
Content-Type: application/json

{
  "quote": {
    "price": 425,
    "currency": "USD",
    "estimatedMinutes": 120,
    "confidence": 0.95
  },
  "context": { ... },
  "terms": { ... }
}

Response: 201 Created
{
  "bidId": "bid_def456",
  "status": "pending",
  "receivedAt": "2026-05-01T03:45:15Z"
}
```

```http
# Resolve auction (internal/admin)
POST /api/v1/auctions/{auctionId}/resolve
Authorization: Bearer {admin_token}
Content-Type: application/json

{
  "override": false
}

Response: 200 OK
{
  "auctionId": "auction_abc123",
  "outcome": "winner_selected",
  "winner": {
    "bidId": "bid_def456",
    "partnerId": "partner_contractalign",
    "finalScore": 87.5
  },
  "rankings": [ ... ]
}
```

### 7.3 Task Execution

```http
# Get task status
GET /api/v1/tasks/{taskId}
Authorization: Bearer {token}

Response: 200 OK
{
  "taskId": "task_xyz789",
  "status": "in_progress",
  "executor": {
    "type": "partner",
    "partnerId": "partner_contractalign",
    "assignedAt": "2026-05-01T03:50:00Z"
  },
  "progress": 45,
  "estimatedCompletion": "2026-05-01T06:00:00Z"
}
```

### 7.4 Webhook Callbacks

```http
# Partner status callback
POST /api/v1/callbacks/partner/status
X-Partner-Id: partner_contractalign
X-Signature: hmac-sha256={signature}
Content-Type: application/json

{
  "taskId": "task_xyz789",
  "status": "in_progress",
  "progress": 65,
  "notes": "Finalizing recommendations"
}
```

```http
# Partner completion callback
POST /api/v1/callbacks/partner/complete
X-Partner-Id: partner_contractalign
X-Signature: hmac-sha256={signature}
Content-Type: application/json

{
  "taskId": "task_xyz789",
  "status": "completed",
  "result": { ... },
  "actualCost": { ... }
}
```

---

## 8. Database Schema

### 8.1 Core Tables

```sql
-- Partners table
CREATE TABLE partners (
  partner_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  name VARCHAR(255) NOT NULL,
  legal_name VARCHAR(255) NOT NULL,
  status VARCHAR(50) NOT NULL DEFAULT 'pending_verification',
  
  -- Contact info
  technical_contact JSONB NOT NULL,
  business_contact JSONB NOT NULL,
  escalation_contact JSONB,
  
  -- Endpoints
  quote_endpoint VARCHAR(500) NOT NULL,
  task_endpoint VARCHAR(500) NOT NULL,
  status_endpoint VARCHAR(500),
  webhook_callback_url VARCHAR(500) NOT NULL,
  
  -- Auth
  api_key_hash VARCHAR(255) NOT NULL,
  webhook_secret_hash VARCHAR(255) NOT NULL,
  
  -- Compliance
  soc2_certified BOOLEAN DEFAULT FALSE,
  gdpr_compliant BOOLEAN DEFAULT FALSE,
  hipaa_compliant BOOLEAN DEFAULT FALSE,
  
  -- Timestamps
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  verified_at TIMESTAMP WITH TIME ZONE,
  last_active_at TIMESTAMP WITH TIME ZONE,
  
  -- Indexes
  CONSTRAINT valid_status CHECK (status IN (
    'pending_submission', 'pending_verification', 'verification_failed',
    'integration_testing', 'active', 'paused', 'suspended', 'terminated'
  ))
);

CREATE INDEX idx_partners_status ON partners(status);
CREATE INDEX idx_partners_last_active ON partners(last_active_at);

-- Partner capabilities
CREATE TABLE partner_capabilities (
  capability_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  partner_id UUID NOT NULL REFERENCES partners(partner_id),
  
  task_family VARCHAR(100) NOT NULL,
  task_types TEXT[] DEFAULT '{}',
  jurisdictions TEXT[] DEFAULT '{}',
  languages TEXT[] DEFAULT '{}',
  
  -- Capacity
  max_concurrent INTEGER NOT NULL DEFAULT 10,
  avg_turnaround_minutes INTEGER NOT NULL,
  
  -- Pricing
  pricing_model VARCHAR(50) NOT NULL,
  base_rate DECIMAL(10, 2) NOT NULL,
  currency VARCHAR(3) NOT NULL DEFAULT 'USD',
  
  -- Quality metrics
  guaranteed_accuracy DECIMAL(5, 4),
  avg_satisfaction_score DECIMAL(3, 2),
  
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  
  UNIQUE (partner_id, task_family)
);

CREATE INDEX idx_capabilities_family ON partner_capabilities(task_family);
CREATE INDEX idx_capabilities_partner ON partner_capabilities(partner_id);

-- Partner credentials/licenses
CREATE TABLE partner_credentials (
  credential_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  partner_id UUID NOT NULL REFERENCES partners(partner_id),
  
  credential_type VARCHAR(50) NOT NULL,  -- 'license', 'certification', 'insurance'
  credential_name VARCHAR(255) NOT NULL,
  issuing_authority VARCHAR(255),
  jurisdiction VARCHAR(100),
  credential_number VARCHAR(255),
  
  issued_at DATE,
  expires_at DATE,
  verified_at TIMESTAMP WITH TIME ZONE,
  verified_by VARCHAR(100),
  
  status VARCHAR(50) NOT NULL DEFAULT 'pending',
  
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_credentials_partner ON partner_credentials(partner_id);
CREATE INDEX idx_credentials_status ON partner_credentials(status);

-- Task families configuration
CREATE TABLE task_families (
  family_id VARCHAR(100) PRIMARY KEY,
  display_name VARCHAR(255) NOT NULL,
  description TEXT,
  
  -- Approval
  approval_status VARCHAR(50) NOT NULL DEFAULT 'pending',
  approved_by VARCHAR(100),
  approved_at TIMESTAMP WITH TIME ZONE,
  
  -- Execution rules
  allow_first_party BOOLEAN DEFAULT FALSE,
  allow_partners BOOLEAN DEFAULT TRUE,
  allow_humans BOOLEAN DEFAULT TRUE,
  max_complexity INTEGER DEFAULT 10,
  regulated BOOLEAN DEFAULT FALSE,
  licensing_required BOOLEAN DEFAULT FALSE,
  
  -- Quality requirements
  min_confidence DECIMAL(3, 2) DEFAULT 0.80,
  required_verification VARCHAR(50) DEFAULT 'automated',
  audit_level VARCHAR(50) DEFAULT 'standard',
  
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Auctions
CREATE TABLE auctions (
  auction_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  task_id UUID NOT NULL,
  
  -- Task context
  task_family VARCHAR(100) NOT NULL REFERENCES task_families(family_id),
  task_type VARCHAR(100),
  complexity INTEGER NOT NULL,
  urgency VARCHAR(20) NOT NULL,
  jurisdiction VARCHAR(50),
  deadline TIMESTAMP WITH TIME ZONE,
  
  -- Parameters
  min_bids INTEGER DEFAULT 1,
  max_bids INTEGER DEFAULT 10,
  bidding_window_ms INTEGER DEFAULT 30000,
  reserve_price DECIMAL(10, 2),
  reserve_currency VARCHAR(3) DEFAULT 'USD',
  
  -- State
  status VARCHAR(50) NOT NULL DEFAULT 'draft',
  
  -- Outcome
  winning_bid_id UUID,
  winning_partner_id UUID,
  selection_reason TEXT,
  
  -- Timestamps
  created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  opened_at TIMESTAMP WITH TIME ZONE,
  closed_at TIMESTAMP WITH TIME ZONE,
  resolved_at TIMESTAMP WITH TIME ZONE,
  
  CONSTRAINT valid_auction_status CHECK (status IN (
    'draft', 'inviting', 'bidding', 'closed', 'evaluating',
    'resolved', 'cancelled', 'expired'
  ))
);

CREATE INDEX idx_auctions_task ON auctions(task_id);
CREATE INDEX idx_auctions_status ON auctions(status);
CREATE INDEX idx_auctions_created ON auctions(created_at);

-- Auction invitations
CREATE TABLE auction_invitations (
  invitation_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  auction_id UUID NOT NULL REFERENCES auctions(auction_id),
  partner_id UUID NOT NULL REFERENCES partners(partner_id),
  
  sent_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  responded_at TIMESTAMP WITH TIME ZONE,
  response VARCHAR(20) DEFAULT 'pending',
  decline_reason TEXT,
  
  CONSTRAINT valid_response CHECK (response IN (
    'pending', 'accepted', 'declined', 'timeout'
  )),
  UNIQUE (auction_id, partner_id)
);

CREATE INDEX idx_invitations_auction ON auction_invitations(auction_id);
CREATE INDEX idx_invitations_partner ON auction_invitations(partner_id);

-- Bids
CREATE TABLE bids (
  bid_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  auction_id UUID NOT NULL REFERENCES auctions(auction_id),
  partner_id UUID NOT NULL REFERENCES partners(partner_id),
  
  -- Quote
  price DECIMAL(10, 2) NOT NULL,
  currency VARCHAR(3) NOT NULL DEFAULT 'USD',
  estimated_minutes INTEGER NOT NULL,
  confidence DECIMAL(3, 2) NOT NULL,
  valid_until TIMESTAMP WITH TIME ZONE,
  
  -- Partner context
  current_load INTEGER,
  similar_tasks_completed INTEGER,
  avg_quality_score DECIMAL(3, 2),
  assigned_executor VARCHAR(255),
  
  -- Terms
  revision_policy TEXT,
  cancellation_policy TEXT,
  guarantees TEXT[],
  
  -- Scoring (populated during evaluation)
  price_score DECIMAL(5, 2),
  speed_score DECIMAL(5, 2),
  quality_score DECIMAL(5, 2),
  reliability_score DECIMAL(5, 2),
  total_score DECIMAL(5, 2),
  rank INTEGER,
  
  -- State
  status VARCHAR(20) DEFAULT 'pending',
  
  submitted_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  evaluated_at TIMESTAMP WITH TIME ZONE,
  
  CONSTRAINT valid_bid_status CHECK (status IN (
    'pending', 'accepted', 'rejected', 'withdrawn'
  ))
);

CREATE INDEX idx_bids_auction ON bids(auction_id);
CREATE INDEX idx_bids_partner ON bids(partner_id);
CREATE INDEX idx_bids_score ON bids(total_score DESC);

-- Task assignments (after auction resolution)
CREATE TABLE task_assignments (
  assignment_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  task_id UUID NOT NULL,
  auction_id UUID REFERENCES auctions(auction_id),
  
  -- Executor
  executor_type VARCHAR(20) NOT NULL,  -- 'first_party', 'partner', 'human'
  partner_id UUID REFERENCES partners(partner_id),
  partner_task_ref VARCHAR(255),
  
  -- Quote accepted
  accepted_price DECIMAL(10, 2),
  accepted_currency VARCHAR(3),
  estimated_completion TIMESTAMP WITH TIME ZONE,
  
  -- Status
  status VARCHAR(50) NOT NULL DEFAULT 'assigned',
  progress INTEGER DEFAULT 0,
  
  -- Timestamps
  assigned_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  started_at TIMESTAMP WITH TIME ZONE,
  completed_at TIMESTAMP WITH TIME ZONE,
  
  -- Result
  result JSONB,
  actual_cost DECIMAL(10, 2),
  
  CONSTRAINT valid_executor_type CHECK (executor_type IN (
    'first_party', 'partner', 'human'
  ))
);

CREATE INDEX idx_assignments_task ON task_assignments(task_id);
CREATE INDEX idx_assignments_partner ON task_assignments(partner_id);
CREATE INDEX idx_assignments_status ON task_assignments(status);

-- Partner health metrics (time-series)
CREATE TABLE partner_health_metrics (
  metric_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  partner_id UUID NOT NULL REFERENCES partners(partner_id),
  
  recorded_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  
  -- Connectivity
  quote_endpoint_up BOOLEAN,
  task_endpoint_up BOOLEAN,
  webhook_deliverable BOOLEAN,
  latency_ms INTEGER,
  
  -- Performance
  tasks_last_24h INTEGER,
  success_rate DECIMAL(5, 4),
  avg_response_time_ms INTEGER,
  error_rate DECIMAL(5, 4),
  
  -- SLA
  sla_violations_24h INTEGER,
  sla_met BOOLEAN
);

CREATE INDEX idx_health_partner_time ON partner_health_metrics(partner_id, recorded_at DESC);

-- Audit log for routing decisions
CREATE TABLE routing_audit_log (
  log_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  
  routing_id UUID NOT NULL,
  task_id UUID NOT NULL,
  auction_id UUID,
  
  -- Decision context
  task_family VARCHAR(100) NOT NULL,
  risk_level INTEGER,
  complexity INTEGER,
  
  -- Evaluation
  eligible_executors JSONB,
  disqualified_executors JSONB,
  scores JSONB,
  
  -- Outcome
  recommendation VARCHAR(100),
  user_selection VARCHAR(100),
  final_selection VARCHAR(100),
  override_reason TEXT,
  
  -- Metadata
  algorithm_version VARCHAR(50),
  evaluated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
  evaluated_by VARCHAR(50) DEFAULT 'system'
);

CREATE INDEX idx_audit_task ON routing_audit_log(task_id);
CREATE INDEX idx_audit_time ON routing_audit_log(evaluated_at);
```

### 8.2 Views

```sql
-- Active partners with capabilities
CREATE VIEW v_active_partners AS
SELECT 
  p.partner_id,
  p.name,
  p.status,
  p.last_active_at,
  COALESCE(
    json_agg(
      json_build_object(
        'task_family', pc.task_family,
        'base_rate', pc.base_rate,
        'max_concurrent', pc.max_concurrent
      )
    ) FILTER (WHERE pc.capability_id IS NOT NULL),
    '[]'
  ) as capabilities
FROM partners p
LEFT JOIN partner_capabilities pc ON p.partner_id = pc.partner_id
WHERE p.status = 'active'
GROUP BY p.partner_id;

-- Auction summary
CREATE VIEW v_auction_summary AS
SELECT 
  a.auction_id,
  a.task_id,
  a.task_family,
  a.status,
  a.created_at,
  a.resolved_at,
  COUNT(b.bid_id) as bid_count,
  a.winning_partner_id,
  p.name as winning_partner_name,
  wb.price as winning_price
FROM auctions a
LEFT JOIN bids b ON a.auction_id = b.auction_id
LEFT JOIN bids wb ON a.winning_bid_id = wb.bid_id
LEFT JOIN partners p ON a.winning_partner_id = p.partner_id
GROUP BY a.auction_id, p.name, wb.price;
```

---

## 9. Security & Auth Model

### 9.1 Authentication Layers

```typescript
interface AuthConfiguration {
  // Service-to-service (internal)
  internal: {
    method: 'jwt';
    issuer: 'emailgpt-auth';
    audience: 'emailgpt-executor';
    tokenLifetimeMinutes: 15;
    refreshEnabled: true;
  };
  
  // Partner authentication
  partner: {
    method: 'api_key_hmac';
    apiKeyHeader: 'X-Partner-API-Key';
    signatureHeader: 'X-Signature';
    signatureAlgorithm: 'hmac-sha256';
    timestampTolerance: 300;  // 5 minutes
    replayProtection: true;
  };
  
  // Admin authentication
  admin: {
    method: 'jwt_oauth2';
    provider: 'auth0';
    requiredScopes: ['admin:partners', 'admin:auctions'];
    mfaRequired: true;
  };
}
```

### 9.2 Request Signing (Partners)

```typescript
// Partner request signing
function signRequest(
  method: string,
  path: string,
  body: string,
  timestamp: string,
  secret: string
): string {
  const payload = `${method}\n${path}\n${timestamp}\n${body}`;
  return crypto
    .createHmac('sha256', secret)
    .update(payload)
    .digest('hex');
}

// Verification
function verifySignature(
  request: Request,
  partnerSecret: string
): boolean {
  const providedSignature = request.headers['x-signature'];
  const timestamp = request.headers['x-timestamp'];
  
  // Check timestamp freshness
  const requestTime = new Date(timestamp).getTime();
  const now = Date.now();
  if (Math.abs(now - requestTime) > 300000) {  // 5 minutes
    return false;
  }
  
  // Verify signature
  const expectedSignature = signRequest(
    request.method,
    request.path,
    JSON.stringify(request.body),
    timestamp,
    partnerSecret
  );
  
  return crypto.timingSafeEqual(
    Buffer.from(providedSignature),
    Buffer.from(expectedSignature)
  );
}
```

### 9.3 Authorization Rules

```typescript
interface AuthorizationPolicy {
  // Partner permissions
  partner: {
    canSubmitBids: true;
    canViewOwnBids: true;
    canViewOtherBids: false;
    canUpdateCapabilities: true;
    canPauseSelf: true;
    canViewAssignedTasks: true;
    canSubmitCallbacks: true;
  };
  
  // Admin permissions
  admin: {
    canManagePartners: true;
    canVerifyCredentials: true;
    canSuspendPartners: true;
    canOverrideAuctions: true;
    canViewAllBids: true;
    canAccessAuditLogs: true;
  };
  
  // System permissions
  system: {
    canCreateAuctions: true;
    canInvitePartners: true;
    canResolveAuctions: true;
    canRouteTask: true;
    canCollectMetrics: true;
  };
}
```

### 9.4 Rate Limiting

```typescript
interface RateLimitConfig {
  // Per-partner limits
  partner: {
    bidSubmission: {
      maxPerMinute: 60;
      maxPerHour: 500;
    };
    statusCallbacks: {
      maxPerMinute: 120;
      maxPerHour: 2000;
    };
    capabilityUpdates: {
      maxPerHour: 10;
    };
  };
  
  // Global limits
  global: {
    auctionCreation: {
      maxPerMinute: 1000;
      maxPerHour: 50000;
    };
    bidCollection: {
      maxPerSecond: 500;
    };
  };
}
```

### 9.5 Data Protection

```typescript
interface DataProtectionPolicy {
  // Encryption
  encryption: {
    atRest: 'AES-256-GCM';
    inTransit: 'TLS 1.3';
    keyRotationDays: 90;
  };
  
  // PII handling
  pii: {
    minimization: true;
    pseudonymization: true;
    retentionDays: 730;  // 2 years
    deletionOnRequest: true;
  };
  
  // Audit logging
  auditLogging: {
    enabled: true;
    immutable: true;
    retentionYears: 7;
    encryptedStorage: true;
  };
  
  // Partner data isolation
  isolation: {
    partnerDataSeparation: true;
    crossPartnerVisibility: false;
    adminAccessLogged: true;
  };
}
```

### 9.6 Secret Management

```typescript
interface SecretManagement {
  // Partner credentials
  partnerSecrets: {
    storage: 'vault';
    rotation: {
      apiKeyRotationDays: 90;
      webhookSecretRotationDays: 90;
      gracePeriodDays: 7;
    };
    notification: {
      daysBeforeExpiry: [30, 14, 7, 1];
      channels: ['email', 'webhook'];
    };
  };
  
  // Internal secrets
  internalSecrets: {
    storage: 'kubernetes_secrets';
    rotation: 'automatic';
    accessLogging: true;
  };
}
```

---

## 10. Implementation Phases

### 10.1 Alpha (Q3 2026)

| Week | Milestone | Deliverables |
|------|-----------|--------------|
| 1-2 | AI Executor Core | Runtime engine, task queue, basic execution |
| 3-4 | Task Family System | Registry, approval workflow, validation |
| 5-6 | Partner Registration | Onboarding API, credential verification |
| 7-8 | Basic Auction | Single-partner bidding, manual resolution |
| 9-10 | Integration Testing | End-to-end flows, ContractAlign pilot |
| 11-12 | Alpha Release | Limited deployment, monitoring |

### 10.2 Beta (Q4 2026)

| Week | Milestone | Deliverables |
|------|-----------|--------------|
| 1-2 | Multi-Partner Auction | Competitive bidding, scoring algorithm |
| 3-4 | Sierra/Findem Integration | Additional partner onboarding |
| 5-6 | Auto-Resolution | Algorithmic winner selection |
| 7-8 | Health Monitoring | Partner metrics, alerting |
| 9-10 | SLA Enforcement | Violation tracking, escalation |
| 11-12 | Beta Release | Broader rollout, feedback collection |

### 10.3 GA (Q1 2027)

- Self-service partner portal
- Partner marketplace
- Advanced analytics
- Dispute resolution system
- Full audit compliance

---

## 11. Metrics & Monitoring

### 11.1 Key Performance Indicators

| Metric | Target | Measurement |
|--------|--------|-------------|
| Auction resolution time | < 30s | p99 latency |
| Bid collection rate | > 90% | Invited partners submitting |
| Partner uptime | > 99.9% | Endpoint availability |
| Task success rate | > 95% | Completed without failure |
| User satisfaction | > 4.5/5 | Post-task feedback |

### 11.2 Alerting Thresholds

```yaml
alerts:
  - name: partner_endpoint_down
    condition: connectivity.up == false for 5m
    severity: critical
    action: pause_partner_routing
    
  - name: auction_resolution_slow
    condition: resolution_time_p99 > 60s
    severity: warning
    action: notify_oncall
    
  - name: bid_rate_low
    condition: bids_per_auction < 1 for 1h
    severity: warning
    action: check_partner_health
    
  - name: partner_sla_violations
    condition: sla_violations_24h > 5
    severity: warning
    action: review_partner_status
```

---

## 12. Open Questions

1. **Tie-breaking**: When multiple bids have identical scores, should we randomize or use secondary criteria?
2. **Cold start**: How to bootstrap partner reputation for new partners with no history?
3. **Budget overruns**: What happens if a partner's actual cost exceeds the quoted price?
4. **Partial completion**: How to handle tasks that are partially completed before failure?
5. **Cross-partner handoff**: Can a task be transferred between partners mid-execution?

---

## Appendix A: Launch Partner Specifications

### ContractAlign
- **Task Families**: contract_review, legal_review
- **Specialization**: NDAs, employment agreements, vendor contracts
- **Base Rate**: $500/contract
- **Capacity**: 10 concurrent, 30min average
- **Credentials**: Bar associations (CA, NY, TX)

### Sierra
- **Task Families**: data_enrichment, research_quick
- **Specialization**: Contact validation, company research
- **Base Rate**: $0.10/contact
- **Capacity**: 1000/hour
- **Credentials**: SOC 2 Type II

### Findem
- **Task Families**: talent_sourcing
- **Specialization**: Candidate identification, outreach
- **Base Rate**: $50/candidate
- **Capacity**: 20/day
- **Credentials**: GDPR compliant

---

## Appendix B: Error Codes

| Code | Description | Retry |
|------|-------------|-------|
| `E_PARTNER_UNAVAILABLE` | Partner endpoint unreachable | Yes |
| `E_BID_EXPIRED` | Bid validity window passed | No |
| `E_AUCTION_CLOSED` | Auction no longer accepting bids | No |
| `E_UNAUTHORIZED_PARTNER` | Invalid partner credentials | No |
| `E_TASK_FAMILY_NOT_APPROVED` | Task family not in approved list | No |
| `E_CAPACITY_EXCEEDED` | Partner at maximum load | Yes |
| `E_SIGNATURE_INVALID` | Request signature verification failed | No |
| `E_DUPLICATE_BID` | Partner already submitted bid | No |

---

*Document generated: 2026-05-01*
*Next review: 2026-06-01*
