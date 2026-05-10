# EMA-PRD-03: Executor Routing Layer - Technical Specification

**Version:** 1.0  
**Status:** Draft  
**Date:** 2026-04-29  
**Owner:** CTO (ecf6deba-d33c-447b-93a7-7b7dbbe80b7b)

---

## 1. Executive Summary

This specification defines the technical architecture for the EmailGPT Executor Routing Layer.

**Purpose:** Intelligently route tasks to first-party AI agents, specialized partner agents, or human providers based on task classification, regulatory requirements, and user preferences.

**Scope:**
- Task classification and scoring
- Eligibility rule evaluation
- Multi-option quote presentation
- Human escalation paths
- Audit and compliance logging

---

## 2. Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                     REQUEST PIPELINE                              │
│                                                                   │
│  ┌─────────────┐    ┌─────────────────┐    ┌────────────────┐ │
│  │ Task Intake │───>│ Task Classifier │───>│ Router Engine  │ │
│  └─────────────┘    └─────────────────┘    └───────┬────────┘ │
│                                                     │           │
│  ┌─────────────┐    ┌─────────────────┐          │           │
│  │ User        │───>│ Quote Generator │<─────────┘            │
│  │ Preferences │    └─────────────────┘                       │
│  └─────────────┘                                              │
└─────────────────────────────────────────────────────────────────┘
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
       ┌──────────┐   ┌──────────┐   ┌──────────┐
       │  First   │   │ Partner  │   │  Human   │
       │ Party AI │   │  Agents  │   │Providers │
       └──────────┘   └──────────┘   └──────────┘
```

---

## 3. Task Classification System

### 3.1 Task Family Taxonomy

| Family ID | Description | Default Target | Regulated |
|-----------|-------------|---------------|-----------|
| `email_draft` | Compose/revise emails | First-party AI | No |
| `schedule_mgmt` | Calendar coordination | First-party AI | No |
| `research_quick` | Quick information lookup | First-party AI | No |
| `writing_assist` | Content creation help | First-party AI | No |
| `customer_support` | Support ticket handling | First-party AI | No |
| `legal_review` | Contract/legal review | Partner AI | Yes |
| `tax_preparation` | Tax filing services | Human/Partner | Yes |
| `financial_planning` | Investment advice | Human/Partner | Yes |
| `healthcare_triage` | Medical inquiries | Human | Yes |
| `compliance_audit` | Regulatory compliance | Human | Yes |

### 3.2 Complexity Matrix

| Domain | Low (1-3) | Medium (4-6) | High (7-8) | Critical (9-10) |
|--------|-----------|--------------|------------|-----------------|
| **Legal** | Template review | Contract analysis | Litigation review | Settlement negotiation |
| **Tax** | Data entry | Filing prep | Multi-jurisdiction | Audit defense |
| **Financial** | Budget tracking | Portfolio review | Estate planning | M&A advice |
| **Healthcare** | Appointment booking | Symptom checking | Care coordination | Diagnosis |

### 3.3 Risk Classification

```typescript
enum RiskLevel {
  LOW = 1,        // Routine automation
  MEDIUM = 2,     // Business impact, needs QA
  HIGH = 3,       // Regulated, licensed required
  CRITICAL = 4    // Life/safety, multi-verification
}
```

---

## 4. Routing Algorithm

### 4.1 Decision Matrix

| Task Family | Urgency | Budget | User Pref | Decision |
|-------------|---------|--------|-----------|----------|
| email_draft | Any | Any | ai | First-party AI |
| legal_review | high | >$500 | fastest | Partner AI |
| tax_prep | low | <$200 | cheapest | Human (junior) |
| financial | any | any | human | Human |
| healthcare | urgent | any | any | Human + escalation |

### 4.2 Scoring Formula

```
EXECUTOR_SCORE = Σ(weight_i × metric_value_i)

Metrics:
- expertise_match:    weight 0.35 (domain expertise alignment)
- availability:         weight 0.20 (immediate vs scheduled)
- cost_efficiency:      weight 0.20 (normalized to budget)
- historical_quality:   weight 0.15 (past performance)
- user_preference:      weight 0.10 (explicit preferences)

Constraint Check:
if task.requires_license and !executor.has_license:
    score = -1 (disqualified)
```

---

## 5. Task-Family Eligibility Rules

### 5.1 Rule Schema

```yaml
eligibility:
  task_family: "tax_preparation"
  
  executors:
    first_party_ai:
      eligible: false
      reason: "Regulated profession - licensing required"
      exceptions: []  # No exceptions
    
    partner_agents:
      eligible: true
      conditions:
        - certification: "enrolled_agent_or_cpa"
        - jurisdictions: ["us", "ca"]
        - max_complexity: 7
        - e_o_insurance: true
      
    human_providers:
      eligible: true
      conditions:
        - license_verified: true
        - rating_min: 4.5
        - completed_jobs: 10+
        - languages: "en"
```

### 5.2 Guardrails for High-Risk Categories

| Category | Guardrails | Required Verification |
|----------|------------|----------------------|
| **Legal** | Licensed attorney/jurisdiction match | Bar lookup API, malpractice insurance |
| **Tax** | IRS PTIN or CPA license | IRS verification API |
| **Medical** | MD/DO/PA in relevant specialty | State medical board lookup |
| **Financial** | SEC/licensed advisor | FINRA broker check |
| **HR/Compliance** | SHRM certification or legal | Credential validation |

---

## 6. Multi-Option Quote Presentation

### 6.1 Quote Structure

```json
{
  "task_id": "task_abc123",
  "routing_id": "route_def456",
  "options": [
    {
      "option_id": "opt_1",
      "executor_type": "first_party_ai",
      "provider_id": "emailgpt_general_v2",
      "quote": {
        "price": 0.00,
        "currency": "USD",
        "estimated_time": "5 mins",
        "delivery_guarantee": "99.9%"
      },
      "rationale": "Fastest option, suitable for your task"
    },
    {
      "option_id": "opt_2",
      "executor_type": "partner_agent",
      "provider_id": "legal_ai_corp",
      "quote": {
        "price": 45.00,
        "currency": "USD",
        "estimated_time": "2 hours",
        "delivery_guarantee": "95%"
      },
      "rationale": "Domain expertise in contract law"
    },
    {
      "option_id": "opt_3",
      "executor_type": "human_provider",
      "provider_id": "human_atty_789",
      "quote": {
        "price": 250.00,
        "currency": "USD",
        "estimated_time": "24 hours",
        "delivery_guarantee": "100%"
      },
      "rationale": "Attorney review for high-stakes contracts"
    }
  ],
  "recommendation": "opt_2",
  "user_may_select": ["opt_1", "opt_2", "opt_3"]
}
```

### 6.2 Selection Timeout

- Default timeout: **5 minutes**
- If no selection: Apply **recommendation**
- Urgent tasks (< 1 hour deadline): Auto-select fastest eligible

---

## 7. Partner Agent Integration

### 7.1 Partner Registration API

```typescript
interface PartnerRegistration {
  partner_id: string;
  capabilities: TaskFamily[];
  credentials: {
    licenses: License[];
    certifications: Certification[];
    insurance: InsurancePolicy;
  };
  pricing: {
    model: "per_task" | "per_hour" | "subscription";
    rates: RateCard;
  };
  availability: {
    response_time_sla: number;
    capacity_concurrent: number;
    timezone_coverage: string[];
  };
  quality_sla: {
    accuracy_min: number;
    satisfaction_min: number;
    revision_policy: string;
  };
}
```

### 7.2 Partner Status Tracking

| Status | Description | Actions Available |
|--------|-------------|-------------------|
| `pending_verification` | Partner registration submitted | Manual review |
| `verified` | Credentials verified | Enable routing |
| `active` | Receiving tasks | All operations |
| `paused` | Temporarily unavailable | Resume only |
| `suspended` | Quality/compliance issue | Appeal process |
| `terminated` | Partnership ended | Archive only |

### 7.3 EMA-14 Partner API Integration

This routing layer integrates with the Partner API defined in EMA-14:

1. **Quote Request Flow**: Router calls `POST /quotes` with task classification
2. **Task Handoff**: After user selection, `POST /tasks` creates the work item
3. **Status Callbacks**: Partner pushes updates via `POST /callbacks/status`
4. **Completion**: Final payload via `POST /callbacks/final`

---

## 8. Routing Decision Tree

```
START
  │
  ├─► Is task family REGULATED?
  │     │
  │     ├─► YES ─► First-party AI DISQUALIFIED
  │     │           │
  │     │           ├─► Check Partner Agents
  │     │           │     └─► Licensed for jurisdiction? ──► ELIGIBLE
  │     │           │
  │     │           └─► Check Human Providers
  │     │                 └─► Verified credentials? ──► ELIGIBLE
  │     │
  │     └─► NO ─► All executor types initially ELIGIBLE
  │
  ├─► Apply COMPLEXITY filter
  │     │
  │     ├─► Complexity > 7 ──► Remove first-party AI
  │     └─► Complexity ≤ 7 ──► Continue
  │
  ├─► Apply USER PREFERENCE filter
  │     │
  │     ├─► "ai_only" ──► Remove humans
  │     ├─► "human_only" ──► Remove AI/partners
  │     └─► "any" ──► Continue
  │
  ├─► Apply BUDGET filter
  │     │
  │     └─► Remove options exceeding budget cap
  │
  ├─► Calculate EXECUTOR_SCORE for remaining options
  │
  └─► Generate QUOTE OPTIONS (max 3)
        │
        └─► Present to user with RECOMMENDATION
```

---

## 9. Guardrails Implementation

### 9.1 Hard Blocks (Cannot Override)

| Condition | Blocked Executor | Rationale |
|-----------|------------------|------------|
| task.requires_license && !executor.licensed | Partner AI, Human | Legal liability |
| task.jurisdiction != executor.jurisdiction | All non-matching | Regulatory compliance |
| task.pii_level == "extreme" && !executor.soc2 | All non-compliant | Data protection |
| task.healthcare_related && !executor.hipaa | All non-compliant | HIPAA violation |

### 9.2 Soft Blocks (User Can Override)

| Condition | Warning | Override Requires |
|-----------|---------|-------------------|
| First task with new partner | "Unvetted provider" | User acknowledgment |
| Price significantly above average | "High cost option" | Budget confirmation |
| Low historical rating | "Below 4.0 rating" | Explicit selection |
| Extended deadline miss risk | "May miss deadline" | Deadline flexibility |

### 9.3 Audit Requirements

All routing decisions must log:

```json
{
  "routing_id": "route_xyz",
  "timestamp": "2026-04-30T16:45:00Z",
  "task_id": "task_abc",
  "task_family": "legal_review",
  "risk_level": 3,
  "eligible_executors": ["partner_1", "human_2", "human_3"],
  "disqualified_executors": [
    {"id": "first_party_ai", "reason": "regulated_category"}
  ],
  "scores": [
    {"executor": "partner_1", "score": 0.85},
    {"executor": "human_2", "score": 0.72},
    {"executor": "human_3", "score": 0.68}
  ],
  "recommendation": "partner_1",
  "user_selection": "human_2",
  "override_reason": "Prefers human attorney"
}
```

---

## 10. API Endpoints

### 10.1 Routing Request

```http
POST /api/routing/evaluate
Content-Type: application/json

{
  "task_id": "task_abc123",
  "task_family": "legal_review",
  "complexity": 6,
  "jurisdiction": "US-CA",
  "urgency": "normal",
  "budget_cap": 500,
  "user_preferences": {
    "executor_type": "any",
    "speed_vs_cost": "balanced"
  }
}
```

### 10.2 Quote Selection

```http
POST /api/routing/{routing_id}/select
Content-Type: application/json

{
  "selected_option": "opt_2",
  "override_warnings": false
}
```

### 10.3 Execution Status

```http
GET /api/routing/{routing_id}/status

Response:
{
  "routing_id": "route_def456",
  "status": "in_progress",
  "executor": "partner_1",
  "progress_percent": 45,
  "estimated_completion": "2026-04-30T18:00:00Z"
}
```

---

## 11. Implementation Milestones

| Milestone | Description | Target |
|-----------|-------------|--------|
| M1 | Core routing engine + first-party AI only | Week 1 |
| M2 | Partner API integration (EMA-14) | Week 2 |
| M3 | Human provider marketplace | Week 3 |
| M4 | Multi-option quote presentation | Week 4 |
| M5 | Guardrails + audit logging | Week 5 |
| M6 | Load testing + GA | Week 6 |

---

## 12. Open Questions

1. **Pricing arbitration**: How to handle disputes when partner quotes differ significantly?
2. **Fallback behavior**: What happens if all executors become unavailable mid-task?
3. **Quality scoring**: How to bootstrap ratings for new partners?
4. **SLA enforcement**: Automated vs manual remediation for missed SLAs?

---

## Appendix A: Related Documents

- EMA-14: Partner API Contract and Onboarding Requirements
- EMA-10: Rate Limiting Specification
- EMA-11: Audit Trails Specification
- EMA-8: Prompt Injection Defenses
- EMA-9: Outbound Filtering Specification