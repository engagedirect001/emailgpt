# EmailGPT Vendor Requirements

## Overview

This document outlines the vendor and service requirements for EmailGPT operations.

---

## 1. Critical (P0) - Required for MVP

### 1.1 Cloud Infrastructure Provider

**Requirement:** Scalable compute, storage, and networking

**Options:**
| Vendor | Pros | Cons | Decision |
|--------|------|------|----------|
| AWS | SES native, mature, global reach | Complex pricing | **Selected** |
| GCP | Good ML, competitive | Less email tooling | Backup |
| Azure | Enterprise features | Less startup-friendly | Not selected |

**AWS Services Needed:**
- EC2 or ECS (compute)
- RDS PostgreSQL (database)
- S3 (email storage)
- SES (outbound delivery)
- Route 53 or external DNS
- CloudWatch (basic monitoring)

**Estimated Cost:** $300-500/month at MVP scale

---

### 1.2 Email Delivery Service (Outbound)

**Requirement:** Reliable outbound email delivery with high deliverability

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| AWS SES | Integrated, cheap, good IP reputation | Limited analytics | $0.10/1k |
| SendGrid | Great analytics, warming tools | More expensive | $0.50/1k |
| Postmark | Excellent deliverability | Higher cost, transactional focus | $1.25/1k |

**Recommendation:** Start with **AWS SES** for cost efficiency. Evaluate SendGrid for marketing-heavy use cases later.

**Key Features Needed:**
- Dedicated IP option
- DKIM/SPF/DMARC support
- Bounce/complaint webhooks
- Sending statistics API

---

### 1.3 DNS & DDoS Protection

**Requirement:** Reliable DNS with security features

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| Cloudflare | DDoS protection, fast, free tier | Some email features locked | $0-200/mo |
| AWS Route 53 | Native integration | Basic DDoS only | ~$5/mo |
| NS1 | Advanced DNS features | Expensive | $100+/mo |

**Recommendation:** **Cloudflare Pro** ($20/mo)
- Fast global DNS
- DDoS protection included
- Email routing features
- WAF for API protection

---

### 1.4 MTA (Mail Transfer Agent)

**Requirement:** Self-managed MTA for SMTP/IMAP services

**Options:**
| Software | Pros | Cons | Cost |
|----------|------|------|------|
| Postfix | Battle-tested, documentation | Config complexity | Free |
| Haraka | Node.js, plugin ecosystem | Less mature | Free |
| Postal | All-in-one, web UI | Resource heavy | Free |

**Recommendation:** **Postfix** for reliability with Haraka plugins for custom logic.

---

## 2. Important (P1) - Required for Production

### 2.1 Observability & Monitoring

**Requirement:** Metrics, logs, tracing, alerting

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| Datadog | Full stack, great UX | Expensive at scale | $15/host |
| Grafana Cloud | Open source compatible | Some assembly required | $50+/mo |
| New Relic | Good APM | Complex pricing | Usage-based |

**Recommendation:** **Grafana Cloud** for MVP (cost-effective), migrate to **Datadog** when scaling.

**Requirements:**
- Infrastructure metrics (CPU, memory, disk)
- Application metrics (API latency, error rates)
- Email metrics (delivery rates, queue depth)
- Log aggregation and search
- Alerting with PagerDuty integration

---

### 2.2 Incident Management

**Requirement:** On-call scheduling and incident tracking

**Vendor:** **PagerDuty**
- On-call scheduling
- Alert routing and escalation
- Incident tracking
- Integrations with monitoring tools

**Pricing:** $20/user/month (Starter)

**Alternatives:** Opsgenie ($9/user), VictorOps

---

### 2.3 Email Deliverability Monitoring

**Requirement:** Monitor sender reputation and deliverability

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| 250ok (Validity) | Industry standard | Expensive | $200+/mo |
| GlockApps | Affordable, good coverage | Less comprehensive | $59/mo |
| Mail-tester | Simple, free tier | Manual testing | Free-$30 |

**Recommendation:** Start with **GlockApps** ($59/mo), upgrade to 250ok for Enterprise tier.

**Features Needed:**
- Inbox placement testing
- Spam score checking
- Blacklist monitoring
- DKIM/SPF validation
- IP reputation tracking

---

### 2.4 Error Tracking

**Requirement:** Application error tracking and debugging

**Vendor:** **Sentry**
- Error aggregation and deduplication
- Stack traces and context
- Performance monitoring
- Integration with alerting

**Pricing:** $26/month (Team)

---

## 3. Compliance (P2) - Required for Enterprise

### 3.1 SOC 2 Automation

**Requirement:** Automate SOC 2 compliance evidence collection

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| Vanta | Most comprehensive | Expensive | $10k+/yr |
| Drata | Good UX, competitive | Newer | $8k+/yr |
| Secureframe | Fast setup | Less integrations | $7k+/yr |

**Recommendation:** **Vanta** for comprehensive coverage if pursuing SOC 2 in Year 1.

---

### 3.2 Security Scanning

**Requirement:** Vulnerability scanning for code and dependencies

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| Snyk | Great DX, auto-fix | Per-project pricing | $50+/mo |
| GitHub Advanced Security | Native to GH | GitHub-only | $49/user/mo |
| Dependabot | Free, GitHub native | Basic features | Free |

**Recommendation:** **Dependabot** (free) initially, add **Snyk** for more coverage.

---

### 3.3 Legal Services

**Requirement:** Terms of Service, Privacy Policy, compliance review

**Options:**
- Traditional law firm: $300-500/hour
- Legal tech (Clerky, Stripe Atlas): ~$500 for templates
- Specialized (Cooley, Fenwick): Tech startup expertise

**Recommendation:** Use templates from **Clerky** or similar for MVP, engage law firm for Enterprise contracts.

**Budget:** $5,000-10,000 Year 1

---

## 4. Support (P3) - Nice to Have

### 4.1 Support Ticketing

**Requirement:** Customer support ticket management

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| Zendesk | Full-featured | Expensive, complex | $49+/agent |
| Intercom | Modern UX, chat-first | Pricey | $74+/seat |
| Linear | Dev-focused | Less support features | $8/user |

**Recommendation:** Start with **Linear** (already using for issues?), migrate to **Intercom** when customer base grows.

---

### 4.2 Status Page

**Requirement:** Public status page for customers

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| Statuspage (Atlassian) | Industry standard | Expensive | $79+/mo |
| Instatus | Modern, affordable | Less known | $20/mo |
| Cachet | Self-hosted, free | Maintenance burden | Free |

**Recommendation:** **Instatus** ($20/mo) for MVP.

---

### 4.3 Documentation

**Requirement:** API docs and knowledge base

**Options:**
| Vendor | Pros | Cons | Pricing |
|--------|------|------|---------|
| Readme | Beautiful API docs | Expensive | $99+/mo |
| GitBook | Good for KB | Limited API features | $8/user |
| Mintlify | Developer-focused | Newer | $120/mo |

**Recommendation:** Start with **GitBook** or self-hosted (Docusaurus), upgrade to **Readme** for API docs.

---

## 5. Summary: MVP Vendor Stack

| Category | Vendor | Monthly Cost |
|----------|--------|--------------|
| Cloud Infrastructure | AWS | $400 |
| Email Delivery | AWS SES | $50-100 |
| DNS/DDoS | Cloudflare Pro | $20 |
| Monitoring | Grafana Cloud | $50 |
| Incident Management | PagerDuty | $40 |
| Deliverability | GlockApps | $59 |
| Error Tracking | Sentry | $26 |
| Status Page | Instatus | $20 |
| **Total** | | **~$665-715/mo** |

---

## 6. Procurement Checklist

- [ ] AWS account setup with proper IAM
- [ ] SES production access request (requires review)
- [ ] Cloudflare Pro subscription
- [ ] Grafana Cloud organization
- [ ] PagerDuty team setup
- [ ] GlockApps account
- [ ] Sentry project
- [ ] Status page setup

---

*Document Owner: COO*
*Last Updated: 2026-04-02*
