# EmailGPT Cost Model

## Executive Summary

This document provides detailed cost projections for EmailGPT operations at various scales.

---

## 1. Pricing Tiers

### 1.1 Proposed Pricing Structure

| Tier | Monthly Price | Included Emails | Storage | Support |
|------|--------------|-----------------|---------|---------|
| **Free** | $0 | 1,000 | 100 MB | Community |
| **Pro** | $10 | 50,000 | 1 GB | Email (24h) |
| **Business** | $50 | 250,000 | 5 GB | Email (8h) |
| **Enterprise** | Custom | Unlimited | Custom | Dedicated |

### 1.2 Overage Pricing

| Tier | Overage Rate |
|------|--------------|
| Free | Cannot exceed |
| Pro | $0.50 per 1,000 emails |
| Business | $0.30 per 1,000 emails |
| Enterprise | Negotiated |

---

## 2. Infrastructure Cost Model

### 2.1 Fixed Costs (Monthly)

| Component | MVP (10k accounts) | Growth (50k accounts) | Scale (200k accounts) |
|-----------|-------------------|----------------------|----------------------|
| Compute | $100 | $400 | $1,500 |
| Database | $50 | $200 | $800 |
| Cache (Redis) | $30 | $100 | $300 |
| Load Balancer | $20 | $40 | $100 |
| Monitoring | $50 | $150 | $400 |
| DNS/CDN | $20 | $50 | $100 |
| **Subtotal** | **$270** | **$940** | **$3,200** |

### 2.2 Variable Costs (Per 1M Emails)

| Component | Cost per 1M |
|-----------|-------------|
| AWS SES (outbound) | $100 |
| Bandwidth (inbound) | $10 |
| Storage (S3) | $5 |
| Processing (compute) | $20 |
| **Total per 1M** | **$135** |

### 2.3 Cost per Email

| Volume | Cost per Email |
|--------|---------------|
| 1M/month | $0.000135 |
| 10M/month | $0.000120 |
| 100M/month | $0.000100 |

---

## 3. Operational Costs

### 3.1 Personnel (Monthly)

| Role | MVP | Growth | Scale |
|------|-----|--------|-------|
| Engineering (on-call) | $500 | $2,000 | $5,000 |
| Support | $0 | $1,000 | $3,000 |
| Security/Compliance | $0 | $500 | $2,000 |
| **Subtotal** | **$500** | **$3,500** | **$10,000** |

*Note: These are stipends/allocations, not full salaries.*

### 3.2 Tooling (Monthly)

| Tool | MVP | Growth | Scale |
|------|-----|--------|-------|
| PagerDuty | $40 | $80 | $200 |
| Sentry | $26 | $50 | $100 |
| GlockApps | $59 | $100 | $200 |
| Status Page | $20 | $40 | $80 |
| Support System | $0 | $100 | $400 |
| **Subtotal** | **$145** | **$370** | **$980** |

### 3.3 Compliance (Annual, Amortized Monthly)

| Item | MVP | Growth | Scale |
|------|-----|--------|-------|
| SOC 2 | $0 | $1,000 | $1,500 |
| Legal | $200 | $400 | $800 |
| Insurance | $100 | $200 | $500 |
| **Subtotal** | **$300** | **$1,600** | **$2,800** |

---

## 4. Total Cost Projections

### 4.1 Monthly Operating Cost

| Category | MVP | Growth | Scale |
|----------|-----|--------|-------|
| Infrastructure | $270 | $940 | $3,200 |
| Variable (email) | $135 | $1,350 | $10,000 |
| Personnel | $500 | $3,500 | $10,000 |
| Tooling | $145 | $370 | $980 |
| Compliance | $300 | $1,600 | $2,800 |
| **Total** | **$1,350** | **$7,760** | **$26,980** |

### 4.2 Assumptions

| Metric | MVP | Growth | Scale |
|--------|-----|--------|-------|
| Total Accounts | 10,000 | 50,000 | 200,000 |
| Active Accounts | 2,000 | 12,000 | 60,000 |
| Emails/Month | 1M | 10M | 100M |
| Avg Emails/Active Account | 500 | 833 | 1,667 |

---

## 5. Unit Economics

### 5.1 Cost per Account

| Metric | MVP | Growth | Scale |
|--------|-----|--------|-------|
| Total Accounts | 10,000 | 50,000 | 200,000 |
| Monthly Cost | $1,350 | $7,760 | $26,980 |
| Cost/Account | $0.135 | $0.155 | $0.135 |
| Cost/Active Account | $0.675 | $0.647 | $0.450 |

### 5.2 Revenue per Account (Target Mix)

Assumed account distribution:
| Tier | MVP % | Growth % | Scale % |
|------|-------|----------|---------|
| Free | 90% | 85% | 80% |
| Pro | 8% | 12% | 15% |
| Business | 2% | 2.5% | 4% |
| Enterprise | 0% | 0.5% | 1% |

Revenue calculation:
| Stage | Free Rev | Pro Rev | Biz Rev | Ent Rev | Total Rev |
|-------|----------|---------|---------|---------|-----------|
| MVP | $0 | $800 | $100 | $0 | $900 |
| Growth | $0 | $6,000 | $625 | $2,500 | $9,125 |
| Scale | $0 | $30,000 | $4,000 | $20,000 | $54,000 |

### 5.3 Margin Analysis

| Stage | Revenue | Cost | Margin | Margin % |
|-------|---------|------|--------|----------|
| MVP | $900 | $1,350 | -$450 | -50% |
| Growth | $9,125 | $7,760 | $1,365 | 15% |
| Scale | $54,000 | $26,980 | $27,020 | 50% |

---

## 6. Break-Even Analysis

### 6.1 Monthly Break-Even

At MVP cost structure ($1,350/month):
- **Pro accounts needed:** 135 ($10 × 135 = $1,350)
- **Business accounts needed:** 27 ($50 × 27 = $1,350)
- **Mixed (80% Pro, 20% Business):** 108 Pro + 7 Business

### 6.2 Time to Break-Even

Assuming:
- 100 new accounts/month (MVP phase)
- 10% paid conversion rate
- 80/20 Pro/Business split

| Month | Total Accounts | Paid Accounts | Revenue | Profitable? |
|-------|---------------|---------------|---------|-------------|
| 1 | 100 | 10 | $120 | No |
| 3 | 300 | 30 | $360 | No |
| 6 | 600 | 60 | $720 | No |
| 12 | 1,200 | 120 | $1,440 | **Yes** |

**Break-even: ~11-12 months** at conservative growth

---

## 7. Sensitivity Analysis

### 7.1 Paid Conversion Rate Impact

| Conversion Rate | Accounts to Break Even | Monthly Revenue |
|-----------------|----------------------|-----------------|
| 5% | 2,700 | $1,350 |
| 10% | 1,350 | $1,350 |
| 15% | 900 | $1,350 |
| 20% | 675 | $1,350 |

### 7.2 Price Point Impact

If Pro tier priced at $15:
| Stage | Revenue Increase | New Margin |
|-------|-----------------|------------|
| MVP | +$400 | -4% |
| Growth | +$3,000 | 47% |
| Scale | +$15,000 | 78% |

### 7.3 Infrastructure Cost Reduction

If we optimize to -20% infra cost:
| Stage | Savings | New Margin |
|-------|---------|------------|
| MVP | $54 | -46% |
| Growth | $188 | 17% |
| Scale | $640 | 52% |

---

## 8. Investment Scenarios

### 8.1 Bootstrap (Minimal Investment)

- Target: Break-even in 12 months
- Focus: Pro tier customers
- Investment needed: ~$15,000 runway

### 8.2 Growth (Moderate Investment)

- Target: 50k accounts in 18 months
- Focus: Business + Enterprise
- Investment needed: ~$100,000 runway

### 8.3 Scale (Aggressive Investment)

- Target: Market leadership
- Focus: Land and expand
- Investment needed: $500,000+ runway

---

## 9. Key Metrics to Track

| Metric | Target (MVP) | Target (Growth) |
|--------|--------------|-----------------|
| CAC (Customer Acquisition Cost) | < $10 | < $50 |
| LTV (Lifetime Value) | > $100 | > $500 |
| LTV:CAC Ratio | > 3:1 | > 5:1 |
| Churn (Monthly) | < 5% | < 3% |
| Gross Margin | > 60% | > 70% |
| NDR (Net Dollar Retention) | > 100% | > 110% |

---

## 10. Recommendations

1. **Start lean:** MVP infrastructure is sufficient for first 10k accounts
2. **Focus on paid conversion:** 10%+ conversion rate critical for sustainability
3. **Enterprise early:** Even 1-2 Enterprise deals transform unit economics
4. **Monitor email volume:** Variable costs scale with usage, not accounts
5. **Automate operations:** Personnel costs are largest lever at scale

---

*Document Owner: COO*
*Last Updated: 2026-04-02*
