# EmailGPT Agent Partner API & Auction Workflow
*Created: 2026-04-28*
*Issue: EMA-PRD-04*

## Executive Summary

This document defines the API and workflow for integrating third-party agent partners (ContractAlign, Sierra, Findem) into EmailGPT's execution layer via an auction-based task assignment system.

---

## 1. Partner Data Models

### 1.1 Partner Registration

```typescript
interface Partner {
  partnerId: string;
  name: string;
  status: 'active' | 'inactive' | 'suspended';
  capabilities: Capability[];
  webhookEndpoint: string;
  authToken: string;
  reputation: PartnerReputation;
  registeredAt: timestamp;
  lastActiveAt: timestamp;
}

interface Capability {
  taskFamily: string;
  taskTypes: string[];
  throughput: {
    maxConcurrent: number;
    avgTurnaroundMinutes: number;
  };
  pricing: {
    baseRate: number;
    unit: 'per_task' | 'per_hour' | 'per_token';
    currency: string;
  };
  qualityScore: number;
}

interface PartnerReputation {
  overallScore: number;
  taskFamilyScores: TaskFamilyScore[];
  reliability: number;
  quality: number;
  responsiveness: number;
}
```

### 1.2 Auction & Bid Models

```typescript
interface Auction {
  auctionId: string;
  taskId: string;
  taskFamily: string;
  deadline: timestamp;
  minBids: number;
  status: 'open' | 'closed' | 'resolved' | 'cancelled';
  bids: Bid[];
  winningBid?: Bid;
  createdAt: timestamp;
  closedAt?: timestamp;
  resolvedAt?: timestamp;
}

interface Bid {
  bidId: string;
  partnerId: string;
  auctionId: string;
  quote: {
    price: number;
    currency: string;
    estimatedMinutes: number;
    confidence: number;
  };
  partnerContext: {
    currentLoad: number;
    similarTasksCompleted: number;
    avgQualityScore: number;
  };
  submittedAt: timestamp;
}

interface BidComparison {
  bidId: string;
  partnerId: string;
  priceScore: number;
  speedScore: number;
  qualityScore: number;
  reliabilityScore: number;
  totalScore: number;
  rank: number;
  isWinner: boolean;
}
```

---

## 2. Auction Workflow

### State Machine

```
IDLE -> OPEN -> BIDDING -> CLOSED -> RESOLVED -> ASSIGNED -> COMPLETED
                |                    |
                |                    -> CANCELLED
                |
                -> CANCELLED (timeout)
```

### Bid Comparison Algorithm

**Weights:**
- Price: 30%
- Speed: 20%
- Quality: 35%
- Reliability: 15%

```python
def compare_bids(bids):
    for bid in bids:
        total_score = (
            price_score * 0.30 +
            speed_score * 0.20 +
            quality_score * 0.35 +
            reliability_score * 0.15
        )
    return sorted_by_total_score
```

---

## 3. API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | /api/v1/partners | Register new partner |
| GET | /api/v1/partners/{id} | Get partner details |
| PATCH | /api/v1/partners/{id} | Update capabilities |
| POST | /api/v1/auctions | Create auction |
| GET | /api/v1/auctions/{id} | Get auction status |
| POST | /api/v1/auctions/{id}/bids | Submit bid |
| POST | /api/v1/auctions/{id}/resolve | Resolve auction |
| POST | /api/v1/webhooks/partners | Partner callbacks |

---

## 4. Launch Partners

### ContractAlign
- Task Family: contract_review
- Specialization: NDAs, employment agreements
- Base Rate: $500/contract
- Throughput: 10 concurrent, 30min avg

### Sierra
- Task Family: data_enrichment
- Specialization: Contact validation, company research
- Base Rate: $0.10/contact
- Throughput: 1000/hour

### Findem
- Task Family: talent_sourcing
- Specialization: Candidate identification, outreach
- Base Rate: $50/candidate
- Throughput: 20/day

---

## 5. Implementation Phases

### Alpha (Weeks 1-2)
- ContractAlign single partner integration
- Manual onboarding, no auction
- First-come-first-served assignment
- Basic execution tracking

### Beta (Weeks 5-7)
- Multi-partner auction with Sierra, Findem
- Automated capability discovery
- Dynamic pricing normalization
- Reputation-weighted scoring

### GA (Weeks 9-12)
- Self-service partner portal
- Partner marketplace
- SLA enforcement automation
- Dispute resolution system

---

## 6. Audit Logging

All auction events logged:
- Bid submissions
- Comparison results  
- Assignment decisions
- Execution outcomes
- Quality feedback

Retention: 2 years
Storage: Encrypted, append-only log
