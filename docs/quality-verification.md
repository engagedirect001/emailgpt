# EmailGPT Quality Verification & Acceptance Workflow
*Created: 2026-04-28*
*Issue: EMA-PRD-07*

## Executive Summary

This document defines the quality verification and acceptance workflow for EmailGPT task execution, including automated checks, user acceptance, manual QA sampling, failure handling, and structured outcome capture for reputation scoring.

---

## 1. Automated Acceptance Checks

### Pre-Execution Validation
- Task parameters validation
- Capability compatibility check
- Rate limit enforcement
- Security policy compliance

### Post-Execution Validation
- Output format verification
- Schema compliance check
- Completeness scoring
- Error log analysis

### Metrics
| Check | Threshold | Action |
|-------|-----------|--------|
| Schema Error Rate | >5% | Auto-fail |
| Response Latency | >99th percentile | Flag for review |
| Error Rate | >1% | Trigger QA |
| Completeness | <90% | Request rework |

---

## 2. User Acceptance Flow

### For High-Stakes Tasks
- User approval required for >$500 value tasks
- Sample review for sensitive operations
- A/B test comparison for model changes

### User Actions
- Approve: Task completes, reputation +1
- Request Changes: Rework with feedback
- Reject: Task failed, reputation -2

---

## 3. Manual QA Sampling

### Sampling Triggers
- New partner onboarding
- Low reputation score (<3.0)
- Complaint received
- Random audit (5% sample)

### QA Process
1. Task flagged for review
2. Human reviewer assigned
3. Output evaluated against rubric
4. Score recorded (1-5 stars)
5. Feedback provided to partner

---

## 4. Failure & Rework States

### Failure Types
- **Validation Fail**: Pre-execution check failed
- **Execution Error**: Runtime exception
- **Timeout**: Exceeded deadline
- **Rejection**: User rejected output
- **Quality Fail**: QA score <3 stars

### Rework Workflow
```
FAIL -> ANALYZE -> ASSIGN REWORK -> RE-EXECUTE -> VERIFY
```

### Escalation Triggers
- 3rd failure on same task
- Partner error rate >10%
- Critical task failure

---

## 5. Structured Outcome Capture

### Outcome Schema
```typescript
interface TaskOutcome {
  taskId: string;
  executionId: string;
  
  // Verification results
  automatedChecks: CheckResult[];
  userAcceptance?: UserDecision;
  qaReview?: QAReview;
  
  // Scoring
  qualityScore: number; // 0-1
  latencyScore: number;
  reliabilityScore: number;
  
  // Metadata
  completedAt: timestamp;
  verifiedAt: timestamp;
}
```

### Reputation Feed
- All outcomes feed reputation graph
- Weighted by task value and complexity
- Time-decay on older scores

---

## Implementation Phases

### Alpha
- Basic automated checks
- Manual QA for all tasks
- Simple pass/fail outcomes

### Beta
- User acceptance hooks
- Sample-based QA (20%)
- Structured outcome capture

### GA
- Full automated verification
- Intelligent sampling
- Real-time reputation updates
