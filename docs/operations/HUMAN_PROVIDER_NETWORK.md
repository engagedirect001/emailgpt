# Human Provider Network - Operational Plan

**Document ID:** EMA-21  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-01  
**Timeline:** Beta Q4 2026 | GA Q1 2027

## 1. Overview

The Human Provider Network (HPN) is EmailGPT's marketplace of vetted professionals who execute tasks that require human judgment, expertise, or capabilities beyond AI agents. This document defines the operational framework for building, managing, and scaling the network.

### 1.1 Key Metrics

| Metric | Beta Target | GA Target |
|--------|-------------|-----------|
| Total Providers | 50 | 200 |
| Verticals | 2 | 3 |
| Avg Response Time | < 4 hours | < 2 hours |
| Task Completion Rate | > 90% | > 95% |
| Quality Score | > 4.0/5.0 | > 4.5/5.0 |

### 1.2 Target Verticals

| Vertical | Description | Provider Profile | Beta | GA |
|----------|-------------|------------------|------|-----|
| **Research** | Market research, competitive analysis, data gathering | Analysts, researchers, domain experts | ✅ | ✅ |
| **Recruiting** | Candidate sourcing, screening, outreach | Recruiters, HR professionals | ✅ | ✅ |
| **Contract Review** | Legal document review, redlining, compliance | Paralegals, contract specialists | - | ✅ |

---

## 2. Provider Lifecycle

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
│   INVITED   │────▶│  APPLIED    │────▶│   VETTED    │────▶│   ACTIVE    │
└─────────────┘     └─────────────┘     └─────────────┘     └─────────────┘
                           │                   │                   │
                           ▼                   ▼                   ▼
                    ┌─────────────┐     ┌─────────────┐     ┌─────────────┐
                    │  REJECTED   │     │   WAITLIST  │     │  SUSPENDED  │
                    └─────────────┘     └─────────────┘     └─────────────┘
                                                                   │
                                                                   ▼
                                                            ┌─────────────┐
                                                            │  CHURNED    │
                                                            └─────────────┘
```

### 2.1 Provider States

| State | Description | Allowed Actions |
|-------|-------------|-----------------|
| **INVITED** | Received invitation, not yet applied | Complete application |
| **APPLIED** | Submitted application, pending review | Await vetting |
| **VETTED** | Passed vetting, pending activation | Accept terms, set up payout |
| **ACTIVE** | Can bid on and execute tasks | Bid, execute, withdraw |
| **SUSPENDED** | Temporarily disabled (quality/compliance) | Appeal, remediate |
| **WAITLIST** | Qualified but capacity full | Wait for opening |
| **REJECTED** | Did not pass vetting | Reapply after 90 days |
| **CHURNED** | Inactive > 90 days or voluntary exit | Reapply |

---

## 3. Provider Onboarding

### 3.1 Invitation Process

```yaml
invitation:
  sources:
    - referral:
        description: Existing provider referral
        bonus: $50 per successful referral
        limit: 5 per provider per month
        
    - direct_outreach:
        description: COO/ops team identifies candidates
        channels:
          - LinkedIn recruiter
          - Industry associations
          - Professional networks
          
    - application:
        description: Inbound via website (invite-only waitlist)
        conversion_target: 5% of waitlist per month
        
  invitation_content:
    - personalized_intro
    - vertical_specific_opportunity_overview
    - earning_potential_estimate
    - next_steps_cta
    
  expiry: 14 days
  reminder_schedule: [3, 7, 12] days
```

### 3.2 Application Requirements

| Vertical | Required Documents | Verification |
|----------|-------------------|--------------|
| **Research** | Resume/CV, Portfolio (2+ samples), LinkedIn | Manual review |
| **Recruiting** | Resume/CV, Placement history, LinkedIn | Manual + reference check |
| **Contract Review** | Resume/CV, Credentials, Work samples | Manual + credential verify |

### 3.3 Application Form Fields

```yaml
application_form:
  
  personal:
    - full_legal_name: required
    - email: required, verified
    - phone: required
    - location: required (city, country, timezone)
    - linkedin_url: required
    
  professional:
    - verticals: required, multi-select
    - years_experience: required, number
    - current_role: required
    - employer: optional
    - hourly_rate_expectation: required, range
    - weekly_availability_hours: required, range
    
  verification:
    - identity_document: required (gov ID)
    - w9_or_w8ben: required (for US tax)
    - background_check_consent: required
    
  samples:
    - work_samples: required, 2-5 files
    - portfolio_url: optional
    
  references:
    - professional_references: required, 2 minimum
```

---

## 4. Vetting Process

### 4.1 Vetting Stages

```
┌─────────────────┐
│  1. AUTO-SCREEN │  ← Eligibility check (location, experience)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  2. DOC REVIEW  │  ← Resume, samples, credentials
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  3. SKILL TEST  │  ← Vertical-specific assessment
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  4. INTERVIEW   │  ← Video call (15-30 min)
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  5. BACKGROUND  │  ← Identity + background check
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  6. ACTIVATION  │  ← Accept terms, payout setup
└─────────────────┘
```

### 4.2 Vetting Criteria

| Criterion | Weight | Minimum | Description |
|-----------|--------|---------|-------------|
| **Experience** | 20% | 2+ years | Relevant professional experience |
| **Skill Test** | 30% | 70% score | Vertical-specific assessment |
| **Work Samples** | 25% | 3.5/5 rating | Quality of submitted work |
| **Interview** | 15% | Pass | Communication, professionalism |
| **References** | 10% | 2 positive | Professional reference checks |

### 4.3 Skill Tests by Vertical

```yaml
skill_tests:
  
  research:
    format: timed_exercise
    duration: 60_minutes
    components:
      - source_identification: 20%
      - data_synthesis: 30%
      - report_writing: 30%
      - citation_accuracy: 20%
    passing_score: 70%
    
  recruiting:
    format: simulation
    duration: 45_minutes
    components:
      - candidate_sourcing: 25%
      - outreach_writing: 25%
      - screening_questions: 25%
      - boolean_search: 25%
    passing_score: 70%
    
  contract_review:
    format: document_analysis
    duration: 90_minutes
    components:
      - issue_spotting: 30%
      - redline_accuracy: 30%
      - risk_assessment: 20%
      - summary_writing: 20%
    passing_score: 75%
```

### 4.4 Vetting SLAs

| Stage | Target Duration | Max Duration |
|-------|-----------------|--------------|
| Auto-screen | Immediate | 24 hours |
| Document review | 2 business days | 5 business days |
| Skill test scheduling | 3 business days | 7 business days |
| Interview | 5 business days | 10 business days |
| Background check | 3 business days | 7 business days |
| **Total** | **~2 weeks** | **~4 weeks** |

---

## 5. Task Assignment

### 5.1 Assignment Modes

```yaml
assignment_modes:
  
  auto_assign:
    trigger: confidence_score >= 0.85
    criteria:
      - provider_vertical_match: true
      - provider_available: true
      - provider_quality_score: >= 4.0
      - provider_load: < 80%
    notification: instant_push + email
    acceptance_window: 2_hours
    fallback: open_bidding
    
  open_bidding:
    trigger: confidence_score < 0.85 OR auto_assign_timeout
    visibility: all_qualified_providers
    bid_window: 4_hours
    selection_criteria:
      - price: 40%
      - provider_rating: 30%
      - availability: 20%
      - specialization_match: 10%
    max_bids: 10
    
  direct_request:
    trigger: requester_specifies_provider
    requires: provider_acceptance
    premium: +15% platform_fee
```

### 5.2 Provider Matching Algorithm

```yaml
matching_score:
  
  factors:
    vertical_match:
      weight: 0.30
      scoring: exact_match=1.0, related=0.5, none=0.0
      
    skill_alignment:
      weight: 0.25
      scoring: cosine_similarity(task_skills, provider_skills)
      
    quality_score:
      weight: 0.20
      scoring: historical_rating / 5.0
      
    availability:
      weight: 0.15
      scoring: available_hours / required_hours
      
    price_competitiveness:
      weight: 0.10
      scoring: 1 - (provider_rate / market_rate)
      
  minimum_threshold: 0.60
  auto_assign_threshold: 0.85
```

### 5.3 Load Balancing

```yaml
load_balancing:
  
  provider_limits:
    concurrent_tasks_max: 5
    weekly_hours_max: 40
    monthly_earnings_cap: $10,000  # Anti-dependency
    
  distribution_rules:
    - new_provider_boost: +20% match score for first 30 days
    - inactive_provider_boost: +10% if no task in 7 days
    - top_performer_priority: -10% to prevent burnout
    
  overflow_handling:
    - expand_to_waitlist_providers
    - extend_deadline_with_requester_consent
    - escalate_to_ops_team
```

---

## 6. Quality Management

### 6.1 Quality Metrics

```yaml
quality_metrics:
  
  task_level:
    - completion_rate: tasks_completed / tasks_accepted
    - on_time_rate: tasks_on_time / tasks_completed
    - quality_score: avg(requester_ratings)
    - revision_rate: tasks_with_revisions / tasks_completed
    
  provider_level:
    - overall_rating: weighted_avg(task_ratings)
    - consistency_score: 1 - stddev(task_ratings)
    - response_time_avg: avg(time_to_accept)
    - cancellation_rate: tasks_cancelled / tasks_accepted
    
  network_level:
    - fill_rate: tasks_assigned / tasks_posted
    - avg_completion_time: avg(task_durations)
    - nps: net_promoter_score(requester_surveys)
    - provider_retention: providers_active_90d / providers_total
```

### 6.2 Quality Tiers

| Tier | Rating | Benefits | Requirements |
|------|--------|----------|--------------|
| **Elite** | 4.8+ | Priority matching, +10% rate, badge | 50+ tasks, <5% revision rate |
| **Verified** | 4.5+ | Standard matching | 20+ tasks, <10% revision rate |
| **Standard** | 4.0+ | Basic access | Vetting complete |
| **Probation** | <4.0 | Limited tasks, coaching | Must improve within 30 days |

### 6.3 Quality Enforcement

```yaml
quality_enforcement:
  
  warnings:
    trigger: rating < 4.0 OR revision_rate > 15%
    action: email_warning + coaching_offer
    escalation: 2 warnings in 30 days → review
    
  suspension:
    triggers:
      - rating < 3.5 sustained 30 days
      - 3+ cancelled tasks in 30 days
      - requester_complaint_escalation
      - terms_of_service_violation
    duration: 7-30 days based on severity
    reinstatement: remediation_plan_completion
    
  termination:
    triggers:
      - rating < 3.0 sustained 60 days
      - fraud_detected
      - repeated_tos_violations
      - failed_background_recheck
    appeal_window: 14 days
```

---

## 7. Provider Economics

### 7.1 Pricing Model

```yaml
pricing:
  
  provider_rates:
    research:
      min: $25/hour
      max: $150/hour
      median: $50/hour
      
    recruiting:
      min: $30/hour
      max: $200/hour
      median: $75/hour
      
    contract_review:
      min: $50/hour
      max: $300/hour
      median: $100/hour
      
  platform_fees:
    base: 15%
    elite_discount: -5%
    new_provider_discount: -5% (first 30 days)
    
  payment_terms:
    payout_trigger: task_completion_approved
    payout_timing: T+3 (standard), instant (Elite)
    payment_methods: bank_transfer, paypal, wise
```

### 7.2 Incentive Programs

```yaml
incentives:
  
  referral_bonus:
    amount: $50
    trigger: referred_provider_completes_5_tasks
    limit: 5 per month per provider
    
  quality_bonus:
    elite_quarterly: $200
    perfect_month: $50 (5+ tasks, 5.0 rating)
    
  retention_bonus:
    6_month: $100
    12_month: $250
    
  volume_bonus:
    tier_1: 20+ tasks/month → +2% rate
    tier_2: 40+ tasks/month → +5% rate
```

---

## 8. Operational Processes

### 8.1 Weekly Operations

| Day | Activity | Owner |
|-----|----------|-------|
| Monday | Review weekend escalations | Ops Lead |
| Tuesday | New provider interviews | Ops Team |
| Wednesday | Quality review (suspensions, warnings) | QA Lead |
| Thursday | Provider communications (newsletter) | Ops Lead |
| Friday | Metrics review, weekend prep | COO |

### 8.2 Monthly Operations

| Week | Activity | Owner |
|------|----------|-------|
| Week 1 | Payout reconciliation | Finance |
| Week 2 | Provider feedback surveys | Ops |
| Week 2 | Tier promotions/demotions | QA |
| Week 3 | Capacity planning | COO |
| Week 4 | Network health report | COO |

### 8.3 Escalation Matrix

| Issue | L1 (Ops) | L2 (Ops Lead) | L3 (COO) |
|-------|----------|---------------|----------|
| Task dispute | ✅ | If >$500 | If >$2000 |
| Provider complaint | ✅ | If legal threat | Always |
| Quality issue | ✅ | If suspension | If termination |
| Fraud suspected | Escalate | ✅ | If confirmed |
| Media/PR risk | Escalate | Escalate | ✅ |

---

## 9. Technology Requirements

### 9.1 Provider Portal Features

| Feature | Beta | GA |
|---------|------|-----|
| Task browsing & bidding | ✅ | ✅ |
| Real-time notifications | ✅ | ✅ |
| Earnings dashboard | ✅ | ✅ |
| Quality scorecard | ✅ | ✅ |
| Messaging with requesters | ✅ | ✅ |
| Mobile app | - | ✅ |
| Skill certifications | - | ✅ |
| Availability calendar | - | ✅ |

### 9.2 Admin Tools

| Tool | Purpose | Priority |
|------|---------|----------|
| Provider CRM | Lifecycle management | P0 |
| Vetting workflow | Application processing | P0 |
| Quality dashboard | Metrics & alerts | P0 |
| Assignment engine | Matching & routing | P0 |
| Payout system | Provider payments | P0 |
| Dispute resolution | Escalation handling | P1 |
| Analytics | Network health | P1 |

---

## 10. Risk Management

### 10.1 Key Risks

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| Provider fraud | Medium | High | Background checks, monitoring |
| Quality degradation | Medium | High | Tier system, enforcement |
| Provider churn | High | Medium | Retention programs, competitive rates |
| Capacity shortage | Medium | High | Waitlist, rapid onboarding |
| Requester disputes | High | Medium | Clear SLAs, mediation process |

### 10.2 Compliance Requirements

| Requirement | Status | Owner |
|-------------|--------|-------|
| Independent contractor classification | In progress | Legal |
| W-9/W-8BEN collection | Ready | Finance |
| Background check consent | Ready | Ops |
| Data privacy (GDPR/CCPA) | In progress | Legal |
| Anti-fraud monitoring | In progress | Eng |

---

## 11. Launch Plan

### 11.1 Beta Launch (Q4 2026)

| Milestone | Date | Success Criteria |
|-----------|------|------------------|
| Ops team hired | Oct 1 | 2 FTE onboarded |
| Provider portal MVP | Oct 15 | Core features live |
| First 25 providers | Nov 1 | Research + Recruiting |
| 50 providers | Dec 1 | Beta target met |
| 100 tasks completed | Dec 15 | Proof of concept |

### 11.2 GA Launch (Q1 2027)

| Milestone | Date | Success Criteria |
|-----------|------|------------------|
| Contract Review vertical | Jan 15 | 20 providers |
| Mobile app | Feb 1 | iOS + Android |
| 200 providers | Mar 1 | GA target met |
| 1000 tasks/month | Mar 31 | Sustainable volume |

---

## 12. Functional Requirements Mapping

| Requirement ID | Description | Section |
|----------------|-------------|---------|
| FR-HUMAN-001 | Invite-only vetted professionals | §3, §4 |
| FR-HUMAN-002 | 200 professionals across 3 verticals | §1.1, §1.2 |
| FR-HUMAN-003 | Automatic assignment for high-confidence | §5.1 |
| FR-HUMAN-004 | Provider onboarding flow | §3 |
| FR-HUMAN-005 | Quality management system | §6 |

---

## Appendix A: Provider Agreement Summary

Key terms for provider independent contractor agreement:
- Independent contractor status (not employee)
- Confidentiality obligations
- IP assignment for work product
- Non-solicitation (requesters) for 12 months
- Background check consent
- Quality standards acknowledgment
- Termination with 24-hour notice

---

## Appendix B: Vetting Scorecard Template

| Criterion | Weight | Score (1-5) | Weighted |
|-----------|--------|-------------|----------|
| Experience | 20% | | |
| Skill Test | 30% | | |
| Work Samples | 25% | | |
| Interview | 15% | | |
| References | 10% | | |
| **Total** | **100%** | | |

Minimum passing score: 3.5/5.0 weighted average

---

*Document Version: 1.0*  
*Last Updated: 2026-05-01*  
*Next Review: 2026-05-15*
