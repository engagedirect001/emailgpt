# EmailGPT Reputation System & Calibration Dataset
*Created: 2026-04-28*
*Issue: EMA-PRD-08*

## Executive Summary

This document defines the data structures and services for tracking executor performance by task family, task outcomes, satisfaction, turnaround, and predicted-vs-actual success. This system is foundational to EmailGPT's product moat.

---

## 1. Core Data Models

### 1.1 Reputation Score Schema

```typescript
interface AgentReputation {
  agentId: string;              // Unique agent identifier
  taskFamily: string;           // Email routing, content generation, etc.
  
  // Core scores (0.0 - 1.0)
  qualityScore: number;         // Overall task quality
  reliabilityScore: number;      // Consistency across tasks
  speedScore: number;           // Turnaround time performance
  satisfactionScore: number;    // User feedback rating
  
  // Metadata
  totalExecutions: number;      // Total tasks completed
  successfulExecutions: number; // Tasks meeting success criteria
  averageTurnaroundMs: number;  // Average completion time
  lastUpdated: timestamp;         // Score freshness
  
  // Derived metrics
  confidenceInterval: [number, number]; // Statistical confidence
  volatilityIndex: number;      // Score stability over time
}
```

### 1.2 Calibration Dataset Schema

```typescript
interface CalibrationSample {
  id: string;
  
  // Execution context
  agentId: string;
  taskFamily: string;
  taskType: string;
  inputHash: string;
  
  // Predicted values
  predictedDifficulty: number;  // 1-10 scale
  predictedSuccessRate: number; // 0.0 - 1.0
  predictedTurnaroundMs: number;
  
  // Actual outcomes
  actualSuccess: boolean;
  actualQualityScore: number;
  actualTurnaroundMs: number;
  actualCost: number;           // Compute/resources used
  
  // Feedback
  userSatisfaction: number;     // 1-5 stars
  reviewFlags: string[];        // Quality concerns
  
  // Metadata
  createdAt: timestamp;
  includedInTraining: boolean;
}
```

### 1.3 Execution Record Schema

```typescript
interface ExecutionRecord {
  id: string;
  agentId: string;
  taskFamily: string;
  
  // Timing
  submittedAt: timestamp;
  startedAt: timestamp;
  completedAt: timestamp;
  
  // Execution details
  status: 'pending' | 'running' | 'success' | 'failure' | 'timeout';
  result: any;
  errorLog: string | null;
  
  // Resource usage
  computeCost: number;
  tokensUsed: number;
  apiCalls: number;
  
  // Reputation delta
  reputationImpact: ReputationDelta;
}

interface ReputationDelta {
  qualityChange: number;
  reliabilityChange: number;
  speedChange: number;
  scoresUpdated: boolean;
}
```

---

## 2. Service Architecture

### 2.1 Reputation Service

```python
class ReputationService:
    """
    Core service for calculating and maintaining agent reputation scores.
    """
    
    def calculate_quality_score(self, executions: List[ExecutionRecord]) -> float:
        """
        Calculate quality score based on:
        - Task completion success rate
        - User satisfaction ratings
        - Peer review validation
        """
        pass
    
    def calculate_reliability_score(self, executions: List[ExecutionRecord]) -> float:
        """
        Calculate reliability score based on:
        - Variance in quality scores
        - Consistency across similar tasks
        - Failure rate patterns
        """
        pass
    
    def update_agent_reputation(self, agent_id: str, execution: ExecutionRecord) -> AgentReputation:
        """
        Update reputation scores after new execution.
        Returns updated reputation object.
        """
        pass
    
    def get_reputation_for_task_family(self, agent_id: str, task_family: str) -> Optional[AgentReputation]:
        """
        Get reputation specific to a task family.
        Falls back to general reputation if no specific data.
        """
        pass
```

### 2.2 Calibration Service

```python
class CalibrationService:
    """
    Service for building and maintaining calibration dataset.
    """
    
    def record_execution_prediction(
        self, 
        agent_id: str, 
        task: Task, 
        prediction: Prediction
    ) -> CalibrationSample:
        """
        Store predicted values before execution.
        Returns sample ID for later correlation.
        """
        pass
    
    def record_execution_outcome(
        self, 
        sample_id: str, 
        outcome: ExecutionOutcome
    ) -> CalibrationSample:
        """
        Update calibration sample with actual execution results.
        """
        pass
    
    def calculate_calibration_drift(self, agent_id: str, task_family: str) -> CalibrationDrift:
        """
        Calculate difference between predicted and actual outcomes.
        Used to adjust prediction models.
        """
        pass
    
    def export_training_dataset(self, filters: DatasetFilters) -> Dataset:
        """
        Export calibration data for model retraining.
        """
        pass
```

### 2.3 Ingestion Pipeline

```python
class ReputationIngestionPipeline:
    """
    Pipeline for processing execution events into reputation updates.
    """
    
    def process_execution_complete(self, event: ExecutionCompleteEvent):
        """
        Handle execution completion event.
        1. Calculate execution quality metrics
        2. Update agent reputation scores
        3. Store calibration sample
        4. Trigger alerts if needed
        """
        pass
    
    def process_satisfaction_feedback(self, event: SatisfactionFeedbackEvent):
        """
        Handle user satisfaction feedback.
        Updates satisfaction score component.
        """
        pass
    
    def process_quality_review(self, event: QualityReviewEvent):
        """
        Handle manual quality review outcomes.
        Used for dispute resolution and score correction.
        """
        pass
```

---

## 3. API Endpoints

### 3.1 Reputation Endpoints

```http
# Get agent reputation
GET /api/agents/{agentId}/reputation
Response: AgentReputation

# Get reputation for specific task family
GET /api/agents/{agentId}/reputation?taskFamily=email-routing
Response: AgentReputation

# Get reputation history
GET /api/agents/{agentId}/reputation/history?days=30
Response: ReputationTimeseries

# Compare agents for task
POST /api/tasks/{taskId}/compare-agents
Body: { agentIds: string[] }
Response: AgentComparison[]
```

### 3.2 Calibration Endpoints

```http
# Record execution prediction (pre-execution)
POST /api/calibration/predictions
Body: {
  agentId: string,
  taskId: string,
  taskFamily: string,
  predictedDifficulty: number,
  predictedSuccessRate: number,
  predictedTurnaroundMs: number
}
Response: { calibrationSampleId: string }

# Record execution outcome (post-execution)
PATCH /api/calibration/predictions/{sampleId}/outcome
Body: {
  actualSuccess: boolean,
  actualQualityScore: number,
  actualTurnaroundMs: number,
  userSatisfaction: number
}

# Get calibration metrics
GET /api/calibration/metrics?agentId={id}&taskFamily={family}
Response: {
  predictionAccuracy: number,
  avgPredictionError: number,
  calibrationDrift: number,
  sampleSize: number
}
```

---

## 4. Implementation Phases

### Phase 1: Alpha (Weeks 1-2)
- [ ] Create execution_records table
- [ ] Implement basic reputation scoring (quality only)
- [ ] Build satisfaction feedback capture
- [ ] Minimal calibration dataset (manual logging)
- [ ] Simple reputation API (read-only)

**Success Criteria:**
- Basic reputation scores calculated for all executions
- Feedback capture rate > 50%

### Phase 2: Beta (Weeks 5-7)
- [ ]