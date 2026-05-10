# EmailGPT Pricing, ETA & Confidence Engine

## Overview

This document defines the quoting engine that returns upfront cost, ETA, and calibrated probability of success for each executor option in the EmailGPT marketplace.

---

## 1. Executor Classification System

### 1.1 Executor Classes

| Class | Description | Base Success Rate | Cost Multiplier | Typical ETA |
|-------|-------------|-------------------|-----------------|-------------|
| **S-Tier** | Premium verified executors (enterprise APIs, managed services) | 95-99% | 3.0x | 1-5 min |
| **A-Tier** | High-reliability executors (established providers, good track record) | 85-94% | 1.5x | 5-15 min |
| **B-Tier** | Standard executors (community agents, moderate reliability) | 70-84% | 1.0x | 15-45 min |
| **C-Tier** | Budget executors (new agents, limited track record) | 50-69% | 0.5x | 30-120 min |
| **D-Tier** | Experimental (unverified, alpha features) | 30-49% | 0.25x | 60+ min |

### 1.2 Executor Scoring Formula

```
Executor Score = (Success Rate × 0.4) + 
                 (Speed Score × 0.25) + 
                 (Cost Efficiency × 0.2) + 
                 (User Rating × 0.15)

Where:
- Success Rate = successful_tasks / total_tasks (last 90 days)
- Speed Score = baseline_eta / actual_average_eta
- Cost Efficiency = median_cost / actual_cost
- User Rating = average 5-star rating (normalized to 0-1)
```

---

## 2. Pricing Engine

### 2.1 Base Cost Calculation

```python
def calculate_base_cost(task_complexity, executor_class, market_demand):
    """
    Calculate upfront cost for task execution
    """
    complexity_factors = {
        'simple': 1.0,      # Single API call, no auth needed
        'standard': 2.5,    # Multi-step, basic auth
        'complex': 5.0,     # Multi-system, oauth required
        'enterprise': 12.0  # VPN, custom infra, compliance
    }
    
    class_multipliers = {
        'S': 3.0,
        'A': 1.5,
        'B': 1.0,
        'C': 0.5,
        'D': 0.25
    }
    
    demand_multiplier = 1.0 + (market_demand - 0.5) * 0.4  # +/- 20%
    
    base_cost = (BASE_RATE * complexity_factors[task_complexity] * 
                 class_multipliers[executor_class] * demand_multiplier)
    
    return round(base_cost, 4)
```

### 2.2 Dynamic Pricing Adjustments

| Factor | Adjustment | Trigger |
|--------|------------|---------|
| Rush delivery | +50% | ETA < 5 minutes |
| Off-hours | +25% | 22:00-06:00 UTC |
| High demand | +10-100% | Queue depth > 10 |
| Bulk discount | -15% | 100+ tasks/day |
| Loyalty discount | -5-20% | Tasks completed: 10/50/100/500 |

### 2.3 Price Floors & Ceilings

- **Minimum**: $0.001 (1/10th of a cent) - prevents spam
- **Maximum**: $100.00 per task - prevents runaway costs
- **Enterprise override**: Custom contracts bypass ceilings

---

## 3. ETA Prediction Engine

### 3.1 ETA Components

```
Total ETA = Queue Wait Time + 
            Setup Time + 
            Execution Time + 
            Verification Time +
            Buffer
```

| Component | Calculation | Description |
|-----------|-------------|-------------|
| Queue Wait | queue_depth × avg_task_duration | Time waiting in executor queue |
| Setup Time | 2-30s depending on executor | Auth, env setup, network latency |
| Execution | Historical average for task type | Actual processing time |
| Verification | 1-5s | Success/failure confirmation |
| Buffer | 20% of total | Contingency for variance |

### 3.2 ETA Confidence Intervals

| Confidence Level | Formula | Use Case |
|------------------|---------|----------|
| 50% (Median) | historical_median | Best guess estimate |
| 80% | median + 1.28 × std_dev | Standard SLA |
| 95% | median + 1.96 × std_dev | Guaranteed SLA (+ refund if missed) |
| 99% | median + 2.58 × std_dev | Enterprise SLAs |

### 3.3 Real-Time ETA Updates

ETAs are updated every 10 seconds based on:
- Current executor queue depth
- Recent performance trends (last 10 tasks)
- Network/dependency health checks
- Executor heartbeat status

---

## 4. Confidence Engine

### 4.1 Success Probability Calculation

```python
def calculate_success_probability(executor_id, task_type, context):
    """
    Calculate calibrated probability of task success
    """
    # Historical performance for this executor + task type combo
    historical_rate = get_historical_success_rate(executor_id, task_type, days=30)
    
    # Task complexity adjustment
    complexity_factor = get_complexity_factor(task_type)
    
    # Context adjustments
    context_boost = 0.0
    if context.get('retry_attempt', 0) > 0:
        context_boost -= 0.15  # Each retry reduces confidence
    if context.get('off_hours', False):
        context_boost -= 0.05
    if context.get('high_demand_period', False):
        context_boost -= 0.10
    
    # Executor health check
    health_factor = get_executor_health_score(executor_id)
    
    # Brier-calibrated adjustment
    calibration_offset = get_calibration_offset(executor_id)
    
    raw_probability = (historical_rate * complexity_factor * health_factor) + context_boost
    calibrated = raw_probability + calibration_offset
    
    return clamp(calibrated, 0.05, 0.999)  # Never 0% or 100%
```

### 4.2 Confidence Calibration

Calibration ensures predicted probabilities match actual outcomes over time.

**Brier Score** (lower is better):
```
Brier Score = (1/N) × Σ(predicted - actual)²

Interpretation:
- 0.00 = Perfect predictions
- 0.25 = Random guessing (binary)
- 1.00 = Worst possible
```

**Calibration Curve**:
| Predicted Confidence | Expected Actual Success | Tolerance |
|---------------------|------------------------|-----------|
| 50% | 45-55% | ±5% |
| 70% | 65-75% | ±5% |
| 90% | 85-95% | ±5% |
| 95% | 92-98% | ±3% |

### 4.3 Fallback Logic for Sparse Data

When historical data is insufficient (< 10 similar tasks):

1. **Class-Level Fallback**: Use executor class average
2. **Task-Type Fallback**: Use task type average across all executors
3. **Conservative Default**: 65% with wide confidence interval
4. **Exploration Mode**: Assign 20% of tasks to low-data executors to gather data

---

## 5. Quote Response Format

```json
{
  "quote_id": "quote_abc123",
  "task_id": "task_xyz789",
  "timestamp": "2026-04-29T12:34:56Z",
  "valid_until": "2026-04-29T12:39:56Z",
  
  "options": [
    {
      "executor_id": "exec_s_tier_1",
      "executor_class": "S",
      "pricing": {
        "base_cost": 0.1500,
        "currency": "USD",
        "estimated_total": 0.1650,
        "price_components": {
          "base": 0.1500,
          "rush_fee": 0.0150,
          "discount": 0.0
        }
      },
      "eta": {
        "best_case_seconds": 45,
        "expected_seconds": 120,
        "worst_case_seconds": 240,
        "confidence_80": 180,
        "confidence_95": 300
      },
      "success_probability": {
        "point_estimate": 0.97,
        "confidence_interval": [0.94, 0.99],
        "calibration_score": 0.92
      },
      "score": 0.95,
      "recommended": true
    },
    {
      "executor_id": "exec_b_tier_3",
      "executor_class": "B",
      "pricing": {
        "base_cost": 0.0500,
        "currency": "USD",
        "estimated_total": 0.0500
      },
      "eta": {
        "best_case_seconds": 120,
        "expected_seconds": 600,
        "worst_case_seconds": 1800
      },
      "success_probability": {
        "point_estimate": 0.78,
        "confidence_interval": [0.70, 0.85],
        "calibration_score": 0.88,
        "note": "sparse_data_fallback"
      },
      "score": 0.72,
      "recommended": false
    }
  ],
  
  "recommendation": {
    "best_value": "exec_b_tier_3",
