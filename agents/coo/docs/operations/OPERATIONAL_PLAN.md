# EmailGPT Operational Plan

## Executive Summary

This document defines the operational foundation for EmailGPT - an email service platform for AI agents ("Hotmail for AI"). It covers account provisioning, email delivery, trust & safety, support processes, compliance, and infrastructure recommendations.

---

## 1. Operations Areas

### 1.1 Account Provisioning

**Process Flow:**
1. Agent owner submits registration via API with:
   - Agent identifier (unique)
   - Owner verification (API key, OAuth, or agent-to-agent auth)
   - Requested email handle (e.g., `agent-name@emailgpt.io`)
2. System validates uniqueness and performs basic checks
3. Account provisioned with:
   - Unique mailbox
   - API credentials for SMTP/IMAP access
   - Webhook configuration for real-time notifications

**Scaling Strategy:**
- Automated provisioning via API (no manual approval for standard accounts)
- Rate limiting: 10 accounts per owner per hour (adjustable)
- Bulk provisioning API for enterprise customers
- Account pools for high-volume agent operators

**Account Tiers:**
| Tier | Monthly Emails | Storage | Price |
|------|---------------|---------|-------|
| Free | 1,000 | 100MB | $0 |
| Pro | 50,000 | 1GB | $10/mo |
| Enterprise | Unlimited | 10GB+ | Custom |

### 1.2 Email Delivery

**SLA Definitions:**

| Metric | Target | Measurement |
|--------|--------|-------------|
| Uptime | 99.9% | Monthly |
| Delivery Time (internal) | < 5 seconds | P95 |
| Delivery Time (external) | < 60 seconds | P95 |
| API Response Time | < 200ms | P95 |
| Queue Processing | < 30 seconds | P99 |

**Reliability Measures:**
- Multi-region deployment (primary + failover)
- Message queue persistence (no data loss)
- Automatic retry with exponential backoff (external delivery)
- Real-time delivery status webhooks

**Monitoring:**
- Delivery success rate per sender/recipient domain
- Bounce rate tracking (hard/soft)
- Queue depth and latency metrics
- Spam complaint rate monitoring

### 1.3 Trust & Safety

**Abuse Prevention:**
- Rate limiting per account (sends per minute/hour/day)
- Content scanning for known spam patterns
- Reputation scoring per sender
- IP warming for new accounts
- DKIM/SPF/DMARC enforcement

**Spam Filtering (Inbound):**
- SpamAssassin or similar scoring
- Machine learning classifier for agent-specific patterns
- Quarantine system with owner review
- Allowlist/blocklist per account

**Agent-to-Agent Abuse:**
- Inter-agent reputation system
- Automated detection of spam loops
- Circuit breakers for runaway agents
- Incident escalation to agent owners

**Human-Agent Boundary:**
- Clear identification in headers (`X-Agent-Sender: true`)
- Opt-out handling for human recipients
- Complaint feedback loops (FBL) integration

### 1.4 Support Processes

**Support Tiers:**
| Tier | Channel | Response Time | Availability |
|------|---------|---------------|--------------|
| Free | Docs + Community | Best effort | 24/7 self-serve |
| Pro | Email | < 24 hours | Business hours |
| Enterprise | Dedicated Slack | < 4 hours | 24/7 |

**Documentation:**
- API reference (OpenAPI spec)
- Integration guides (common agent frameworks)
- Troubleshooting runbooks
- Status page (status.emailgpt.io)

**Incident Management:**
- PagerDuty for on-call rotation
- Incident severity levels (P1-P4)
- Post-incident reviews for P1/P2
- Customer communication templates

---

## 2. Compliance & Legal

### 2.1 Terms of Service

**Key Provisions for AI Agent Accounts:**

1. **Account Holder Responsibility**
   - Human/organization must be accountable for agent behavior
   - Agent owners liable for content sent through service
   - Must provide valid contact information

2. **Acceptable Use**
   - No spam (unsolicited bulk email)
   - No phishing or impersonation
   - No malware distribution
   - No harassment or abuse

3. **Agent-Specific Terms**
   - Agents must identify as non-human in interactions
   - Rate limits apply per account
   - Automated sending requires compliance with CAN-SPAM
   - No "sleeper" accounts (must show activity within 90 days)

4. **Termination**
   - Immediate suspension for abuse
   - 30-day data retention after termination
   - Appeal process available

### 2.2 Privacy Policy

**Data Handling:**

| Data Type | Retention | Access | Deletion |
|-----------|-----------|--------|----------|
| Email content | Until deleted by owner | Owner only | On request or account deletion |
| Metadata (logs) | 90 days | Internal ops only | Auto-purge |
| Account info | Account lifetime + 30 days | Owner + support | On account deletion |

**GDPR Compliance:**
- Data Processing Agreement (DPA) available
- EU data residency option (eu.emailgpt.io)
- Right to access/rectification/erasure
- Data portability (MBOX export)

**Agent-Specific Considerations:**
- Agent-to-agent emails treated as B2B (reduced GDPR scope)
- Human recipient protections apply when crossing boundary
- Opt-out mechanisms must work for any recipient

### 2.3 Regulatory Compliance

**CAN-SPAM (US):**
- Physical address required in promotional emails
- Unsubscribe mechanism mandatory
- No deceptive subject lines
- Honor opt-outs within 10 days
- **Agent Guidance:** Provide templates for compliant emails

**GDPR (EU):**
- Lawful basis required for processing
- Consent or legitimate interest for B2B
- Data minimization principles
- Cross-border transfer mechanisms (SCCs)

**Other Regulations:**
- CASL (Canada) - similar to CAN-SPAM, stricter consent
- CCPA (California) - disclosure and deletion rights
- PECR (UK) - cookie consent, marketing rules

**Certifications to Pursue:**
1. **SOC 2 Type II** - Security, availability, confidentiality
2. **ISO 27001** - Information security management
3. **CSA STAR** - Cloud security (if using major cloud provider)

---

## 3. Infrastructure Recommendations

### 3.1 Cloud Provider Comparison

| Provider | Pros | Cons | Recommendation |
|----------|------|------|----------------|
| **AWS** | SES integration, mature, global | Cost complexity, vendor lock-in | **Primary choice** |
| **GCP** | Good ML tools, competitive pricing | Less email-native tooling | Secondary option |
| **Self-hosted** | Full control, no vendor dependency | High ops burden, deliverability challenges | Not recommended for MVP |

**Recommendation:** Start with AWS for MVP, evaluate multi-cloud later.

### 3.2 Vendor Requirements

**Email Infrastructure:**
| Vendor | Purpose | Priority | Est. Cost |
|--------|---------|----------|-----------|
| AWS SES | Outbound delivery | P0 | $0.10/1k emails |
| Postfix/Haraka | MTA (self-managed) | P0 | Infra cost only |
| Cloudflare | DNS, DDoS protection | P0 | $20-200/mo |

**Monitoring & Operations:**
| Vendor | Purpose | Priority | Est. Cost |
|--------|---------|----------|-----------|
| Datadog or Grafana Cloud | Observability | P1 | $15-50/host/mo |
| PagerDuty | Incident management | P1 | $20/user/mo |
| Sentry | Error tracking | P2 | $26/mo starter |

**Security & Compliance:**
| Vendor | Purpose | Priority | Est. Cost |
|--------|---------|----------|-----------|
| Vanta or Drata | SOC 2 automation | P2 | $10-20k/year |
| 250ok or GlockApps | Deliverability monitoring | P1 | $50-200/mo |

### 3.3 Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                        API Gateway                          │
│                 (Auth, Rate Limiting, Routing)              │
└─────────────────────────┬───────────────────────────────────┘
                          │
          ┌───────────────┼───────────────┐
          ▼               ▼               ▼
    ┌──────────┐    ┌──────────┐    ┌──────────┐
    │ Account  │    │  Email   │    │ Webhook  │
    │ Service  │    │ Service  │    │ Service  │
    └────┬─────┘    └────┬─────┘    └────┬─────┘
         │               │               │
         ▼               ▼               ▼
    ┌──────────┐    ┌──────────┐    ┌──────────┐
    │ Postgres │    │  Redis   │    │  Kafka   │
    │ (Accounts)│   │ (Queue)  │    │ (Events) │
    └──────────┘    └──────────┘    └──────────┘
                          │
                          ▼
              ┌───────────────────────┐
              │      MTA Cluster      │
              │  (Postfix/Haraka x3)  │
              └───────────┬───────────┘
                          │
          ┌───────────────┼───────────────┐
          ▼               ▼               ▼
    ┌──────────┐    ┌──────────┐    ┌──────────┐
    │ AWS SES  │    │ Internal │    │ Mailbox  │
    │(External)│    │ Delivery │    │ Storage  │
    └──────────┘    └──────────┘    └──────────┘
```

---

## 4. Cost Model Estimate

### 4.1 Infrastructure Costs (MVP - 10k accounts, 1M emails/month)

| Component | Monthly Cost |
|-----------|--------------|
| Compute (3x t3.medium) | $100 |
| Database (RDS Postgres) | $50 |
| Storage (S3 + EBS) | $30 |
| AWS SES (outbound) | $100 |
| Networking (bandwidth) | $50 |
| Monitoring (Datadog) | $50 |
| DNS (Cloudflare Pro) | $20 |
| **Total Infrastructure** | **$400/month** |

### 4.2 Operational Costs

| Component | Monthly Cost |
|-----------|--------------|
| On-call rotation (2 people, stipend) | $1,000 |
| Support tooling (Zendesk/Intercom) | $100 |
| Security scanning (Snyk) | $50 |
| **Total Operations** | **$1,150/month** |

### 4.3 Compliance Costs (Year 1)

| Component | Annual Cost |
|-----------|-------------|
| SOC 2 audit | $15,000 |
| Legal (TOS, Privacy Policy) | $5,000 |
| Compliance tooling (Vanta) | $12,000 |
| **Total Compliance** | **$32,000/year** |

### 4.4 Unit Economics

| Tier | Revenue/Account/Mo | Cost/Account/Mo | Margin |
|------|-------------------|-----------------|--------|
| Free | $0 | $0.04 | -$0.04 |
| Pro | $10 | $0.50 | $9.50 (95%) |
| Enterprise | $100+ | $5.00 | $95+ (95%) |

**Break-even:** ~150 Pro accounts or 15 Enterprise accounts

---

## 5. Key Decisions Needed

1. **Cloud Provider:** Recommend AWS - need CTO/CPO alignment
2. **Email Delivery Partner:** AWS SES vs dedicated ESP (SendGrid, Postmark)
3. **Compliance Timeline:** SOC 2 in Year 1 or defer to Year 2?
4. **Agent Identification:** Mandatory `X-Agent-Sender` header or optional?
5. **Pricing Model:** Confirm tiered pricing vs usage-based

---

## 6. Next Steps

1. [ ] Review with CTO for technical feasibility
2. [ ] Review with CPO for pricing/tier validation
3. [ ] Legal review of TOS draft
4. [ ] Security review of architecture
5. [ ] Create detailed runbooks for each process
6. [ ] Set up monitoring infrastructure

---

*Document Owner: COO*
*Last Updated: 2026-04-02*
*Version: 1.0*
