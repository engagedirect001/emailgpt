# PRD v3: Reputation Graph & Exception Web UI

**Issue:** EMA-20  
**Author:** CPO  
**Date:** 2026-05-01  
**Status:** Draft  
**Timeline:** Beta Q4 2026, GA Q1 2027  

---

## 1. Executive Summary

This PRD defines two interconnected systems:

1. **Reputation Graph:** A calibrated trust system tracking executor performance, user satisfaction, and prediction accuracy across task families.

2. **Exception Web UI:** A minimal authenticated web interface for handling edge cases that require human intervention—payment issues, disputes, and agent handoff.

These systems work together to build trust, enable intelligent task routing, and provide graceful degradation when automation fails.

---

## 2. Reputation Graph

### 2.1 Overview

The Reputation Graph is a multi-dimensional trust system that:
- Tracks executor performance by task family
- Measures user satisfaction over time
- Maintains calibration curves for prediction accuracy
- Enables intelligent task routing and pricing

### 2.2 Data Model

```typescript
interface ExecutorReputation {
  executorId: string;                  // Executor agent/human ID
  executorClass: ExecutorClass;        // ai_agent, ai_human_hybrid, human_specialist
  
  // Overall metrics
  overallScore: number;                // 0-100 composite score
  totalTasksCompleted: number;
  totalTasksFailed: number;
  memberSince: ISO8601;
  lastActiveAt: ISO8601;
  
  // Per task-family breakdown
  taskFamilyScores: TaskFamilyScore[];
  
  // Calibration data
  calibration: CalibrationData;
  
  // Trend data
  trend: TrendData;
  
  // Status
  status: ExecutorStatus;
  flags: ExecutorFlag[];
}

interface TaskFamilyScore {
  taskFamily: TaskFamily;              // email_campaign, cold_outreach, etc.
  
  // Volume
  tasksCompleted: number;
  tasksInProgress: number;
  
  // Success metrics
  successRate: number;                 // 0-1
  onTimeRate: number;                  // 0-1
  firstAttemptPassRate: number;        // 0-1, no rework needed
  
  // Quality metrics
  avgQualityScore: number;             // 0-100
  avgUserSatisfaction: number;         // 1-5 scale
  
  // Efficiency
  avgCompletionTime: number;           // Minutes
  avgCostEfficiency: number;           // Actual/quoted ratio
  
  // Confidence
  sampleSize: number;
  confidenceLevel: number;             // 0-1, based on sample size
  lastUpdated: ISO8601;
}

type TaskFamily =
  | "email_campaign"
  | "cold_outreach"
  | "customer_followup"
  | "support_response"
  | "newsletter"
  | "partner_coordination"
  | "research_outreach"
  | "other";

interface CalibrationData {
  // Success probability calibration
  successCalibration: {
    buckets: CalibrationBucket[];
    brierScore: number;
    isWellCalibrated: boolean;         // Brier < 0.25
  };
  
  // ETA calibration
  etaCalibration: {
    meanError: number;                 // (actual - predicted) / predicted
    percentOnTime: number;
    isWellCalibrated: boolean;         // meanError < 0.2
  };
  
  // Price calibration
  priceCalibration: {
    meanError: number;
    percentWithin25: number;
    isWellCalibrated: boolean;
  };
  
  lastCalibrated: ISO8601;
  nextCalibrationDue: ISO8601;
}

interface CalibrationBucket {
  predictedRange: [number, number];    // e.g., [0.7, 0.8]
  actualRate: number;                  // Observed success rate
  sampleSize: number;
  calibrationError: number;            // |predicted_midpoint - actual|
}

interface TrendData {
  // 7-day trend
  weekOverWeek: {
    successRateChange: number;         // Percentage points
    qualityScoreChange: number;
    volumeChange: number;
    direction: "improving" | "stable" | "declining";
  };
  
  // 30-day trend
  monthOverMonth: {
    successRateChange: number;
    qualityScoreChange: number;
    volumeChange: number;
    direction: "improving" | "stable" | "declining";
  };
}

type ExecutorStatus =
  | "active"                           // In good standing
  | "probation"                        // Under review
  | "suspended"                        // Temporarily blocked
  | "retired";                         // No longer active

interface ExecutorFlag {
  type: FlagType;
  reason: string;
  createdAt: ISO8601;
  expiresAt?: ISO8601;
  resolvedAt?: ISO8601;
}

type FlagType =
  | "quality_concern"                  // Recent quality drops
  | "calibration_drift"                // Predictions becoming unreliable
  | "capacity_issue"                   // Overloaded, missing deadlines
  | "policy_violation"                 // Broke platform rules
  | "dispute_pending";                 // Active dispute
```

### 2.3 User Satisfaction

```typescript
interface UserSatisfactionProfile {
  userId: string;
  
  // Overall satisfaction
  avgSatisfaction: number;             // 1-5 scale
  npsScore: number;                    // -100 to 100
  totalTasksRequested: number;
  totalTasksCompleted: number;
  
  // Per-executor feedback
  executorRatings: ExecutorRating[];
  
  // Preferences (learned)
  preferences: UserPreferences;
  
  // Engagement
  repeatRate: number;                  // % of users who return
  avgTasksPerMonth: number;
  churnRisk: "low" | "medium" | "high";
}

interface ExecutorRating {
  executorId: string;
  taskId: string;
  rating: number;                      // 1-5
  feedback?: string;
  categories: {
    quality: number;                   // 1-5
    speed: number;
    communication: number;
    value: number;
  };
  createdAt: ISO8601;
  helpful: boolean;                    // Did user find resolution helpful?
}

interface UserPreferences {
  preferredExecutorClass?: ExecutorClass;
  qualityVsSpeedBias: number;          // -1 (speed) to 1 (quality)
  pricesSensitivity: "low" | "medium" | "high";
  communicationStyle: "minimal" | "regular" | "detailed";
  riskTolerance: "conservative" | "moderate" | "aggressive";
}
```

### 2.4 Reputation Scoring Algorithm

```
OverallScore = weighted_average(
  successRate × 0.30,
  qualityScore × 0.25,
  onTimeRate × 0.15,
  userSatisfaction × 0.15,
  calibrationAccuracy × 0.10,
  trend × 0.05
)

where:
  - successRate: Tasks completed / tasks attempted
  - qualityScore: Avg automated + human QA scores (normalized 0-100)
  - onTimeRate: Tasks delivered within quoted ETA
  - userSatisfaction: Avg user rating (normalized 0-100)
  - calibrationAccuracy: 1 - brierScore (normalized)
  - trend: Bonus/penalty for improving/declining trajectory
```

### 2.5 Task Routing Integration

The Reputation Graph feeds into task routing:

```typescript
interface RoutingDecision {
  taskSpecId: string;
  taskFamily: TaskFamily;
  
  // Candidate executors ranked
  rankedExecutors: RankedExecutor[];
  
  // Routing factors
  factors: {
    reputationWeight: number;          // 0.4
    availabilityWeight: number;        // 0.3
    priceWeight: number;               // 0.2
    userPreferenceWeight: number;      // 0.1
  };
  
  // Final selection
  selectedExecutor: string;
  selectionReason: string;
}

interface RankedExecutor {
  executorId: string;
  compositeScore: number;              // 0-100
  
  breakdown: {
    reputationScore: number;
    availabilityScore: number;
    priceScore: number;
    preferenceScore: number;
  };
  
  eligible: boolean;
  ineligibilityReason?: string;
}
```

### 2.6 API Endpoints

```
GET /api/v1/reputation/executors/{id}
  - Get executor reputation profile

GET /api/v1/reputation/executors/{id}/history
  - Get historical reputation data
  - Query: { period: "7d" | "30d" | "90d" | "1y" }

GET /api/v1/reputation/executors?taskFamily={family}&minScore={score}
  - List executors by task family and minimum score

GET /api/v1/reputation/users/{id}
  - Get user satisfaction profile

POST /api/v1/reputation/ratings
  - Submit user rating for completed task
  - Body: ExecutorRating

GET /api/v1/reputation/calibration/{executorId}
  - Get calibration data for executor

POST /api/v1/reputation/recalibrate/{executorId}
  - Trigger manual recalibration (admin)

GET /api/v1/routing/candidates?taskSpecId={id}
  - Get ranked executor candidates for task
```

---

## 3. Exception Web UI

### 3.1 Overview

The Exception Web UI is a minimal authenticated web interface for handling cases that cannot be resolved through email or automated flows:

- Payment issues (failed charges, refunds, disputes)
- Task disputes (quality disagreements, scope conflicts)
- Agent handoff (transfer from AI to human, escalations)
- Account management (settings, preferences, history)

### 3.2 Design Principles

1. **Minimal Surface:** Only what email can't handle
2. **Authenticated:** Secure login, session management
3. **Mobile-First:** Works on all devices
4. **Fast Resolution:** Get users back to email flow ASAP
5. **Audit Trail:** Every action logged

### 3.3 User Flows

#### 3.3.1 Payment Issue Flow

```
1. User receives email: "Payment failed for task #123"
2. Email contains magic link to Web UI
3. User clicks → lands on /payments/issue/{id}
4. UI shows:
   - Task summary
   - Payment details
   - Failure reason
   - Resolution options:
     a. Update payment method
     b. Retry with existing method
     c. Cancel task (if not started)
     d. Contact support
5. User resolves → confirmation email sent
6. Return to email-based flow
```

#### 3.3.2 Dispute Flow

```
1. User submits revision request via email
2. If revision limit exceeded OR dispute flag raised:
   - Email: "Let's resolve this together" + magic link
3. User clicks → lands on /disputes/{id}
4. UI shows:
   - Original task spec
   - Deliverable preview
   - Acceptance criteria checklist
   - Chat thread history
   - Resolution options:
     a. Accept with modifications
     b. Request specific changes (enumerate)
     c. Request refund
     d. Escalate to human mediator
5. Resolution tracked, outcome emailed
```

#### 3.3.3 Agent Handoff Flow

```
1. AI agent determines handoff needed:
   - Complexity exceeded
   - User explicitly requested human
   - Safety/compliance concern
   - Repeated failures
2. Email: "Connecting you with a specialist" + magic link
3. User clicks → lands on /handoff/{id}
4. UI shows:
   - Task context summary
   - What AI attempted
   - Specialist assignment (or queue position)
   - Live chat widget (if specialist available)
   - Estimated response time
5. Handoff completes → return to email updates
```

### 3.4 Page Structure

```
/                           → Dashboard (task list, notifications)
/login                      → Magic link login
/auth/callback              → OAuth callback (if enabled)

/tasks                      → Task history
/tasks/{id}                 → Task detail + actions

/payments                   → Payment history
/payments/methods           → Manage payment methods
/payments/issue/{id}        → Resolve payment issue

/disputes                   → Active disputes
/disputes/{id}              → Dispute resolution interface
/disputes/{id}/evidence     → Upload supporting evidence

/handoff/{id}               → Agent handoff interface

/settings                   → Account settings
/settings/preferences       → Communication preferences
/settings/notifications     → Notification settings

/support                    → Help center
/support/ticket/{id}        → Support ticket detail
```

### 3.5 Data Model

```typescript
interface WebSession {
  id: string;
  userId: string;
  createdAt: ISO8601;
  expiresAt: ISO8601;
  lastActivityAt: ISO8601;
  
  // Session metadata
  ipAddress: string;
  userAgent: string;
  deviceType: "desktop" | "mobile" | "tablet";
  
  // Magic link tracking
  magicLinkId?: string;
  magicLinkContext?: MagicLinkContext;
}

interface MagicLinkContext {
  purpose: "payment_issue" | "dispute" | "handoff" | "login";
  resourceType: string;
  resourceId: string;
  expiresAt: ISO8601;
  usedAt?: ISO8601;
}

interface Dispute {
  id: string;
  taskId: string;
  userId: string;
  executorId: string;
  
  // Dispute details
  category: DisputeCategory;
  description: string;
  evidence: Evidence[];
  
  // Status
  status: DisputeStatus;
  assignedTo?: string;                 // Mediator ID
  
  // Resolution
  resolution?: {
    outcome: DisputeOutcome;
    summary: string;
    refundAmount?: number;
    creditAmount?: number;
    resolvedBy: string;
    resolvedAt: ISO8601;
  };
  
  // Timeline
  createdAt: ISO8601;
  updatedAt: ISO8601;
  slaDeadline: ISO8601;
}

type DisputeCategory =
  | "quality"                          // Work doesn't meet standards
  | "scope"                            // Scope disagreement
  | "deadline"                         // Missed deadline
  | "communication"                    // Poor communication
  | "billing"                          // Incorrect charges
  | "other";

type DisputeStatus =
  | "open"
  | "under_review"
  | "awaiting_user"
  | "awaiting_executor"
  | "mediation"
  | "resolved"
  | "closed";

type DisputeOutcome =
  | "user_favor"                       // Full refund/redo
  | "executor_favor"                   // No action
  | "compromise"                       // Partial refund/credit
  | "withdrawn";                       // User withdrew

interface Evidence {
  id: string;
  type: "screenshot" | "document" | "email" | "other";
  filename: string;
  url: string;
  uploadedBy: string;
  uploadedAt: ISO8601;
}

interface AgentHandoff {
  id: string;
  taskId: string;
  userId: string;
  
  // Handoff context
  fromAgentId: string;
  toAgentId?: string;                  // Null if queued
  reason: HandoffReason;
  contextSummary: string;
  
  // Status
  status: HandoffStatus;
  queuePosition?: number;
  estimatedWaitMinutes?: number;
  
  // Communication
  chatEnabled: boolean;
  chatMessages: ChatMessage[];
  
  // Timeline
  createdAt: ISO8601;
  assignedAt?: ISO8601;
  completedAt?: ISO8601;
}

type HandoffReason =
  | "complexity"
  | "user_request"
  | "safety_concern"
  | "repeated_failure"
  | "escalation"
  | "specialist_required";

type HandoffStatus =
  | "queued"
  | "assigned"
  | "in_progress"
  | "completed"
  | "cancelled";

interface ChatMessage {
  id: string;
  handoffId: string;
  senderType: "user" | "agent" | "system";
  senderId: string;
  content: string;
  attachments?: string[];
  createdAt: ISO8601;
  readAt?: ISO8601;
}
```

### 3.6 Authentication

#### 3.6.1 Magic Link (Primary)

```
1. User clicks link in email
2. Link contains signed token: /auth/magic?token={jwt}
3. Token contains:
   - userId
   - purpose (payment_issue, dispute, etc.)
   - resourceId
   - expiresAt (default: 1 hour)
4. Server validates token, creates session
5. User redirected to relevant page
6. Session expires after 24 hours of inactivity
```

#### 3.6.2 Password (Optional)

Users can optionally set a password for direct login:
- Not required for magic link access
- Enables direct dashboard access
- Required for sensitive operations (payment method changes)

### 3.7 API Endpoints

```
# Authentication
POST /api/v1/auth/magic-link
  - Generate magic link
  - Body: { email: string, purpose: string, resourceId?: string }

GET /api/v1/auth/verify?token={token}
  - Verify magic link token

POST /api/v1/auth/logout
  - End session

# Disputes
GET /api/v1/disputes
  - List user's disputes

POST /api/v1/disputes
  - Create dispute
  - Body: Dispute

GET /api/v1/disputes/{id}
  - Get dispute details

PATCH /api/v1/disputes/{id}
  - Update dispute (add evidence, respond)

POST /api/v1/disputes/{id}/resolve
  - Submit resolution (for mediators)

# Handoffs
GET /api/v1/handoffs/{id}
  - Get handoff status

POST /api/v1/handoffs/{id}/messages
  - Send chat message

GET /api/v1/handoffs/{id}/messages
  - Get chat history

# Payments (Web UI specific)
GET /api/v1/payments/methods
  - List payment methods

POST /api/v1/payments/methods
  - Add payment method

DELETE /api/v1/payments/methods/{id}
  - Remove payment method

POST /api/v1/payments/issues/{id}/resolve
  - Resolve payment issue
  - Body: { action: "retry" | "update_method" | "cancel" }
```

---

## 4. Functional Requirements

### 4.1 Reputation Graph Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|----|-------------|----------|---------------------|
| FR-REP-001 | Track per-executor success rate by task family | P0 | Updated within 1 hour of task completion |
| FR-REP-002 | Maintain calibration curves | P0 | Weekly recalibration, Brier score < 0.25 |
| FR-REP-003 | Calculate user satisfaction scores | P1 | Based on ratings + implicit signals |
| FR-REP-004 | Feed routing decisions | P0 | Top 3 executors ranked within 2s |

### 4.2 Exception Web UI Requirements

| ID | Requirement | Priority | Acceptance Criteria |
|----|-------------|----------|---------------------|
| FR-WEBUI-001 | Magic link authentication | P0 | Links valid for 1 hour, single-use |
| FR-WEBUI-002 | Dispute resolution flow | P0 | Resolution within 48h SLA |
| FR-WEBUI-003 | Agent handoff interface | P1 | Queue position visible, ETA shown |

---

## 5. Non-Functional Requirements

### 5.1 Performance

| Metric | Target |
|--------|--------|
| Reputation query latency | p95 < 200ms |
| Web UI page load | p95 < 2s |
| Magic link generation | p95 < 500ms |
| Chat message delivery | p95 < 1s |

### 5.2 Security

| Requirement | Implementation |
|-------------|----------------|
| Authentication | Magic links + optional password |
| Session management | JWT, 24h expiry, secure cookies |
| Data encryption | TLS 1.3, AES-256 at rest |
| Audit logging | All mutations logged |
| Rate limiting | 10 magic links/hour per email |

### 5.3 Availability

| Metric | Target |
|--------|--------|
| Reputation service uptime | 99.9% |
| Web UI uptime | 99.5% |
| Data consistency | Eventually consistent (< 1 min) |

---

## 6. Integration Points

### 6.1 Dependencies

| System | Integration |
|--------|-------------|
| Task Execution | Receives completion events for reputation updates |
| Quality Verification | QA scores feed into reputation |
| Pricing Engine | Reputation affects price calibration |
| Billing Service | Payment issue handling |
| Notification Service | Magic link delivery, status updates |

### 6.2 Events

```
# Reputation events
ExecutorReputationUpdated    → Routing, Pricing
UserSatisfactionUpdated      → Analytics, Churn prediction
CalibrationCompleted         → Pricing recalibration
ExecutorFlagged              → Alerts, Admin review

# Web UI events
DisputeCreated               → Alerts, SLA tracking
DisputeResolved              → Billing, Reputation
HandoffInitiated             → Agent assignment
HandoffCompleted             → Task resumption
PaymentIssueResolved         → Billing, Task resumption
```

---

## 7. Risks & Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Reputation gaming | Medium | High | Blind sampling, cross-validation, anomaly detection |
| Magic link phishing | Low | High | Short expiry, single-use, domain verification |
| Dispute volume spike | Medium | Medium | Tiered SLAs, automated triage, mediator scaling |
| Chat abuse | Low | Low | Rate limiting, content filtering, block capability |

---

## 8. Launch Checklist

### Beta (Q4 2026)
- [ ] Reputation scoring for AI agents
- [ ] Basic calibration tracking
- [ ] Magic link authentication
- [ ] Payment issue resolution UI
- [ ] Simple dispute flow

### GA (Q1 2027)
- [ ] Full reputation graph with trends
- [ ] User satisfaction tracking
- [ ] Routing integration
- [ ] Agent handoff with live chat
- [ ] Dispute mediation workflow
- [ ] Mobile-optimized UI

---

## 9. Open Questions

1. **Reputation decay:** Should old performance data decay over time?
2. **Public profiles:** Do executors get public reputation pages?
3. **Dispute SLA tiers:** Different SLAs for different customer tiers?
4. **Chat hours:** 24/7 or business hours only for live handoff?
5. **Self-service refunds:** Below what threshold can users self-refund?

---

## Appendix A: Reputation Score Examples

**High-Performing Executor:**
```json
{
  "executorId": "exec_abc123",
  "overallScore": 94,
  "taskFamilyScores": [
    {
      "taskFamily": "email_campaign",
      "successRate": 0.96,
      "avgQualityScore": 92,
      "avgUserSatisfaction": 4.7,
      "tasksCompleted": 247,
      "confidenceLevel": 0.98
    }
  ],
  "calibration": {
    "successCalibration": {
      "brierScore": 0.08,
      "isWellCalibrated": true
    }
  },
  "trend": {
    "weekOverWeek": {
      "direction": "stable"
    }
  },
  "status": "active",
  "flags": []
}
```

**Struggling Executor (flagged):**
```json
{
  "executorId": "exec_xyz789",
  "overallScore": 61,
  "taskFamilyScores": [
    {
      "taskFamily": "cold_outreach",
      "successRate": 0.72,
      "avgQualityScore": 65,
      "avgUserSatisfaction": 3.2,
      "tasksCompleted": 43,
      "confidenceLevel": 0.85
    }
  ],
  "calibration": {
    "successCalibration": {
      "brierScore": 0.31,
      "isWellCalibrated": false
    }
  },
  "trend": {
    "weekOverWeek": {
      "direction": "declining"
    }
  },
  "status": "probation",
  "flags": [
    {
      "type": "quality_concern",
      "reason": "Quality score dropped 15 points in 2 weeks",
      "createdAt": "2026-04-28T10:00:00Z"
    }
  ]
}
```
