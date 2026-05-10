# PRD v3: Pricing Engine & Quality Verification

**Issue:** EMA-19  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Draft  
**Timeline:** Alpha Q3 2026, GA Q1 2027  

---

## 1. Executive Summary

This PRD defines the **Pricing Engine** and **Quality Verification** systems for EmailGPT's brokered email task marketplace. These components are critical for:

1. **Pricing Engine:** Generating upfront price and ETA estimates with calibrated success probability, enabling transparent pricing before task execution begins.

2. **Quality Verification:** Ensuring delivered work meets acceptance criteria through automated checks, human QA sampling, and explicit user acceptance flows.

**Target:** ≥80% calibration accuracy by GA (Q1 2027)

---

## 2. Pricing Engine

### 2.1 Overview

The Pricing Engine generates quotes before task execution, providing:
- **Price estimate** (with confidence interval)
- **ETA estimate** (with confidence interval)
- **Success probability** per executor class
- **Risk factors** that may affect delivery

### 2.2 Data Model

```typescript
interface PriceQuote {
  id: string;                          // UUID
  taskSpecId: string;                  // Reference to TaskSpec
  createdAt: ISO8601;
  expiresAt: ISO8601;                  // Quote validity window (default: 24h)
  
  // Price estimate
  price: {
    amount: number;                    // In cents
    currency: string;                  // USD
    confidence: number;                // 0-1 confidence score
    lowerBound: number;                // 90% CI lower bound
    upperBound: number;                // 90% CI upper bound
  };
  
  // ETA estimate
  eta: {
    durationMinutes: number;           // Expected duration
    confidence: number;                // 0-1 confidence score
    lowerBound: number;                // 90% CI lower (minutes)
    upperBound: number;                // 90% CI upper (minutes)
  };
  
  // Success probability by executor
  executorOptions: ExecutorOption[];
  
  // Risk assessment
  riskFactors: RiskFactor[];
  
  // Quote status
  status: QuoteStatus;
  acceptedAt?: ISO8601;
  rejectedAt?: ISO8601;
  rejectionReason?: string;
}

interface ExecutorOption {
  executorClass: ExecutorClass;        // "ai_agent" | "ai_human_hybrid" | "human_specialist"
  price: number;                       // In cents
  etaMinutes: number;
  successProbability: number;          // 0-1, calibrated
  qualityTier: "standard" | "premium";
  available: boolean;
  capacityScore: number;               // 0-1, current availability
}

type ExecutorClass = 
  | "ai_agent"                         // Fully autonomous AI execution
  | "ai_human_hybrid"                  // AI with human review/edit
  | "human_specialist";                // Human-led with AI assist

interface RiskFactor {
  category: RiskCategory;
  description: string;
  severity: "low" | "medium" | "high";
  mitigationAvailable: boolean;
  mitigationCost?: number;             // Additional cost to mitigate
}

type RiskCategory =
  | "complexity"                       // Task complexity above typical
  | "ambiguity"                        // Remaining unclear requirements
  | "deadline"                         // Tight timeline
  | "volume"                           // Large scale task
  | "domain"                           // Specialized domain knowledge
  | "compliance"                       // Regulatory/compliance requirements
  | "reputation"                       // High-stakes brand impact
  | "novelty";                         // First-time task pattern

type QuoteStatus =
  | "pending"                          // Awaiting user decision
  | "accepted"                         // User accepted, ready for execution
  | "rejected"                         // User declined
  | "expired"                          // Validity window passed
  | "superseded";                      // Replaced by updated quote
```

### 2.3 Pricing Factors

#### 2.3.1 Base Price Components

| Factor | Description | Weight |
|--------|-------------|--------|
| Task type | Email campaign, outreach, support, etc. | 30% |
| Volume | Number of emails, contacts, iterations | 25% |
| Complexity | Custom requirements, integrations | 20% |
| Timeline | Rush jobs cost more | 15% |
| Quality tier | Standard vs premium | 10% |

#### 2.3.2 Dynamic Adjustments

| Adjustment | Trigger | Impact |
|------------|---------|--------|
| Demand surge | High platform load | +10-30% |
| Off-peak | Low demand periods | -5-15% |
| Repeat customer | >3 successful tasks | -5-10% |
| Complexity premium | Ambiguity score > 0.7 | +15-25% |
| Rush fee | Deadline < 24h | +25-50% |

### 2.4 Calibration System

#### 2.4.1 Calibration Metrics

```typescript
interface CalibrationMetrics {
  period: "daily" | "weekly" | "monthly";
  startDate: ISO8601;
  endDate: ISO8601;
  
  // Price calibration
  priceAccuracy: {
    meanError: number;                 // Avg (actual - predicted) / predicted
    medianError: number;
    percentWithin10: number;           // % of quotes within 10% of actual
    percentWithin25: number;           // % of quotes within 25% of actual
  };
  
  // ETA calibration
  etaAccuracy: {
    meanError: number;                 // Avg (actual - predicted) / predicted
    medianError: number;
    percentOnTime: number;             // % delivered within quoted ETA
    percentWithin2x: number;           // % delivered within 2x quoted ETA
  };
  
  // Success probability calibration
  successCalibration: {
    buckets: CalibrationBucket[];      // 0-10%, 10-20%, ..., 90-100%
    brierScore: number;                // Lower is better
    calibrationScore: number;          // Target: ≥0.80
  };
}

interface CalibrationBucket {
  predictedRange: [number, number];    // e.g., [0.8, 0.9]
  actualSuccessRate: number;           // Observed success rate
  sampleSize: number;
  calibrationError: number;            // |predicted - actual|
}
```

#### 2.4.2 Calibration Process

1. **Data Collection:** Track all quotes and actual outcomes
2. **Bucket Analysis:** Group predictions by probability range
3. **Error Calculation:** Compare predicted vs actual per bucket
4. **Model Update:** Retrain pricing model weekly
5. **Monitoring:** Alert if calibration drops below 75%

### 2.5 API Endpoints

```
POST /api/v1/quotes
  - Generate quote for a TaskSpec
  - Body: { taskSpecId: string, executorPreference?: ExecutorClass }
  - Returns: PriceQuote

GET /api/v1/quotes/{id}
  - Retrieve quote details

POST /api/v1/quotes/{id}/accept
  - Accept quote and trigger execution
  - Returns: { taskId: string, startedAt: ISO8601 }

POST /api/v1/quotes/{id}/reject
  - Reject quote
  - Body: { reason?: string }

GET /api/v1/quotes?taskSpecId={id}&status={status}
  - List quotes with filters

GET /api/v1/pricing/calibration
  - Get current calibration metrics
  - Query: { period: "daily" | "weekly" | "monthly" }
```

---

## 3. Quality Verification

### 3.1 Overview

Quality Verification ensures delivered work meets acceptance criteria through a multi-layer approach:

1. **Automated Checks:** Rule-based and AI-powered validation
2. **Human QA Sampling:** Expert review of random samples
3. **User Acceptance:** Explicit approval for high-stakes tasks

### 3.2 Data Model

```typescript
interface QualityVerification {
  id: string;                          // UUID
  taskId: string;                      // Reference to executed task
  deliverableId: string;               // Specific deliverable being verified
  createdAt: ISO8601;
  completedAt?: ISO8601;
  
  // Verification stages
  automatedCheck: AutomatedCheckResult;
  humanQaReview?: HumanQaReview;
  userAcceptance?: UserAcceptance;
  
  // Overall result
  status: VerificationStatus;
  finalScore: number;                  // 0-100
  passedCriteria: string[];            // IDs of passed acceptance criteria
  failedCriteria: string[];            // IDs of failed acceptance criteria
  
  // Rework tracking
  reworkRequired: boolean;
  reworkIterations: number;
  maxReworkIterations: number;         // Default: 2
}

type VerificationStatus =
  | "pending_automated"
  | "pending_human_qa"
  | "pending_user_acceptance"
  | "passed"
  | "failed"
  | "rework_in_progress"
  | "escalated";

interface AutomatedCheckResult {
  runAt: ISO8601;
  durationMs: number;
  
  checks: AutomatedCheck[];
  overallScore: number;                // 0-100
  passed: boolean;                     // Score >= threshold (default: 70)
  
  // AI-powered analysis
  aiAnalysis?: {
    qualityScore: number;
    issues: QualityIssue[];
    suggestions: string[];
  };
}

interface AutomatedCheck {
  id: string;
  name: string;
  category: CheckCategory;
  weight: number;                      // 0-1, sums to 1
  
  passed: boolean;
  score: number;                       // 0-100
  details: string;
  evidence?: string;                   // Supporting data
}

type CheckCategory =
  | "format"                           // Structure, formatting requirements
  | "content"                          // Content quality, relevance
  | "completeness"                     // All deliverables present
  | "accuracy"                         // Factual accuracy (where verifiable)
  | "compliance"                       // Policy/guideline adherence
  | "safety";                          // No harmful content

interface QualityIssue {
  severity: "critical" | "major" | "minor";
  category: CheckCategory;
  description: string;
  location?: string;                   // Where in the deliverable
  suggestedFix?: string;
  autoFixable: boolean;
}

interface HumanQaReview {
  reviewerId: string;                  // QA specialist ID
  assignedAt: ISO8601;
  completedAt?: ISO8601;
  slaDeadline: ISO8601;               // Must complete within SLA
  
  scores: {
    overall: number;                   // 1-5 scale
    accuracy: number;
    completeness: number;
    professionalism: number;
    brandAlignment: number;
  };
  
  feedback: string;
  issues: QualityIssue[];
  recommendation: "approve" | "rework" | "reject";
}

interface UserAcceptance {
  requestedAt: ISO8601;
  respondedAt?: ISO8601;
  deadline: ISO8601;                   // Auto-approve after deadline
  
  status: "pending" | "approved" | "revision_requested" | "rejected";
  feedback?: string;
  revisionRequests?: RevisionRequest[];
}

interface RevisionRequest {
  id: string;
  description: string;
  priority: "must_fix" | "nice_to_have";
  status: "open" | "addressed" | "wont_fix";
}
```

### 3.3 Verification Tiers

| Tier | Automated | Human QA | User Acceptance | Use Case |
|------|-----------|----------|-----------------|----------|
| **Standard** | ✅ Always | 🎲 5% sample | ❌ Optional | Low-stakes, routine tasks |
| **Enhanced** | ✅ Always | 🎲 25% sample | ✅ Required | Medium-stakes, visible work |
| **Premium** | ✅ Always | ✅ 100% review | ✅ Required | High-stakes, brand-critical |

### 3.4 Automated Check Suite

#### 3.4.1 Format Checks
- [ ] Correct file format(s) delivered
- [ ] Expected structure/template followed
- [ ] Character/word count within bounds
- [ ] No corrupted files or encoding issues

#### 3.4.2 Content Checks
- [ ] Subject lines present and appropriate length
- [ ] Body content matches task objective
- [ ] Personalization tokens valid (no {{broken_tokens}})
- [ ] Links valid and not broken
- [ ] Attachments referenced are present

#### 3.4.3 Compliance Checks
- [ ] No prohibited words/phrases (per brand guidelines)
- [ ] CAN-SPAM compliance (unsubscribe, physical address)
- [ ] GDPR compliance (consent references where required)
- [ ] No PII leakage
- [ ] Tone matches brand voice

#### 3.4.4 Safety Checks
- [ ] No harmful/offensive content
- [ ] No misinformation
- [ ] No impersonation attempts
- [ ] No malicious links/attachments
- [ ] Rate limit compliance (not spam-like)

### 3.5 Human QA Process

```
1. Task completes automated checks
2. Sampling decision:
   - Roll random number [0, 1]
   - If < sample_rate for tier, queue for human QA
3. Assignment:
   - Route to QA specialist with matching domain expertise
   - Set SLA deadline (default: 4 hours)
4. Review:
   - QA reviews against acceptance criteria
   - Scores on 5-point scale per dimension
   - Documents any issues
   - Makes recommendation
5. Resolution:
   - Approve: Proceed to user acceptance (if required)
   - Rework: Return to executor with feedback
   - Reject: Escalate to task owner, issue refund
```

### 3.6 User Acceptance Flow

```
1. Deliverable passes automated + human QA (if sampled)
2. For Enhanced/Premium tiers:
   - Email user with deliverable preview
   - Include "Approve" / "Request Revision" / "Reject" CTAs
   - Set deadline (default: 48h)
3. User response:
   - Approve: Task marked complete, payment finalized
   - Revision: Up to 2 revision rounds included
   - Reject: Escalate, investigate, potential refund
4. No response by deadline:
   - Auto-approve for Standard tier
   - Extend deadline + reminder for Enhanced/Premium
```

### 3.7 API Endpoints

```
GET /api/v1/tasks/{taskId}/verification
  - Get verification status for a task

POST /api/v1/tasks/{taskId}/verification/automated
  - Trigger automated checks (usually automatic)

POST /api/v1/tasks/{taskId}/verification/qa-review
  - Assign to human QA queue

GET /api/v1/qa/queue
  - List pending QA reviews (for QA specialists)

POST /api/v1/qa/reviews/{id}
  - Submit QA review
  - Body: HumanQaReview

POST /api/v1/tasks/{taskId}/acceptance
  - Submit user acceptance decision
  - Body: { status: "approved" | "revision_requested" | "rejected", feedback?: string }

GET /api/v1/quality/metrics
  - Get quality metrics dashboard data
  - Query: { period, taskType?, executorClass? }
```

---

## 4. Functional Requirements

### 4.1 Pricing Engine Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|----|-------------|----------|---------------------|
| FR-PRICE-001 | Generate price quote within 5 seconds | P0 | 95th percentile < 5s |
| FR-PRICE-002 | Provide confidence intervals | P0 | 90% CI on price and ETA |
| FR-PRICE-003 | Support multiple executor options | P1 | ≥2 options per quote |
| FR-PRICE-004 | Quote validity window | P0 | Configurable, default 24h |
| FR-PRICE-005 | Calibration tracking | P0 | Weekly recalibration, ≥80% accuracy |

### 4.2 Quality Verification Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|----|-------------|----------|---------------------|
| FR-QV-001 | Automated checks on all deliverables | P0 | 100% coverage |
| FR-QV-002 | Human QA sampling | P0 | Configurable rate per tier |
| FR-QV-003 | User acceptance flow | P1 | For Enhanced/Premium tiers |
| FR-QV-004 | Rework support | P0 | Up to 2 iterations |
| FR-QV-005 | Quality metrics dashboard | P1 | Daily/weekly/monthly views |

---

## 5. Non-Functional Requirements

### 5.1 Performance

| Metric | Target |
|--------|--------|
| Quote generation latency | p95 < 5s |
| Automated check latency | p95 < 30s per deliverable |
| Human QA SLA | 95% within 4 hours |
| User acceptance response | 80% within 24 hours |

### 5.2 Reliability

| Metric | Target |
|--------|--------|
| Pricing service uptime | 99.9% |
| QV service uptime | 99.9% |
| Quote accuracy | ≥80% within 25% of actual |
| Calibration score | ≥0.80 |

### 5.3 Scalability

| Dimension | Initial | GA Target |
|-----------|---------|-----------|
| Quotes/day | 100 | 10,000 |
| QA reviews/day | 20 | 1,000 |
| Concurrent automated checks | 10 | 500 |

---

## 6. Integration Points

### 6.1 Dependencies

| System | Integration |
|--------|-------------|
| Task Parser | Receives TaskSpec for quote generation |
| Executor Network | Queries capacity, assigns tasks |
| Billing Service | Quote acceptance triggers billing |
| Notification Service | User acceptance emails, QA alerts |
| Analytics | Calibration data, quality metrics |

### 6.2 Events Emitted

```
QuoteGenerated         → Analytics, Audit
QuoteAccepted          → Billing, Executor, Notifications
QuoteRejected          → Analytics
QuoteExpired           → Analytics
AutomatedCheckComplete → QA Router, Analytics
HumanQaComplete        → User Acceptance, Analytics
UserAcceptanceComplete → Billing, Task Completion
QualityIssueDetected   → Alerts, Rework Queue
```

---

## 7. Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Pricing model under/over-estimates | Medium | High | Weekly recalibration, confidence intervals |
| QA bottleneck at scale | Medium | Medium | Automated pre-filtering, QA pool scaling |
| User acceptance abandonment | High | Medium | Auto-approve with grace period, reminders |
| Calibration drift | Low | High | Continuous monitoring, alerts at 75% |
| Gaming by executors | Low | High | Blind QA sampling, cross-executor benchmarking |

---

## 8. Launch Checklist

### Alpha (Q3 2026)
- [ ] Basic pricing model with task type + volume factors
- [ ] Manual calibration (weekly spreadsheet review)
- [ ] Automated checks: format, completeness, safety
- [ ] Human QA for 100% of tasks (small volume)
- [ ] Simple user acceptance via email

### GA (Q1 2027)
- [ ] ML-based pricing with dynamic adjustments
- [ ] Automated calibration pipeline
- [ ] Full automated check suite
- [ ] Tiered QA sampling (5%/25%/100%)
- [ ] Self-service user acceptance portal
- [ ] Quality metrics dashboard

---

## 9. Open Questions

1. **Pricing transparency:** How much of the pricing formula do we expose to users?
2. **Executor selection:** User chooses executor class, or we recommend based on task?
3. **Refund policy:** Partial refunds for partial delivery? Thresholds?
4. **QA specialist sourcing:** In-house team or crowd-sourced with certification?
5. **Appeal process:** What if user disagrees with QA assessment?

---

## Appendix A: Example Price Quote

```json
{
  "id": "qt_abc123",
  "taskSpecId": "ts_xyz789",
  "price": {
    "amount": 4500,
    "currency": "USD",
    "confidence": 0.85,
    "lowerBound": 3600,
    "upperBound": 5400
  },
  "eta": {
    "durationMinutes": 120,
    "confidence": 0.80,
    "lowerBound": 90,
    "upperBound": 180
  },
  "executorOptions": [
    {
      "executorClass": "ai_agent",
      "price": 3500,
      "etaMinutes": 60,
      "successProbability": 0.78,
      "qualityTier": "standard",
      "available": true
    },
    {
      "executorClass": "ai_human_hybrid",
      "price": 4500,
      "etaMinutes": 120,
      "successProbability": 0.92,
      "qualityTier": "premium",
      "available": true
    }
  ],
  "riskFactors": [
    {
      "category": "complexity",
      "description": "Task requires custom tone matching",
      "severity": "medium",
      "mitigationAvailable": true,
      "mitigationCost": 500
    }
  ],
  "status": "pending",
  "expiresAt": "2026-05-02T03:20:00Z"
}
```
