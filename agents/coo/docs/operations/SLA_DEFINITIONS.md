# EmailGPT Service Level Agreement (SLA)

## 1. Service Availability

### 1.1 Uptime Commitment

| Tier | Monthly Uptime | Max Downtime/Month |
|------|---------------|-------------------|
| Free | 99.0% | 7.3 hours |
| Pro | 99.9% | 43.8 minutes |
| Enterprise | 99.95% | 21.9 minutes |

### 1.2 Scheduled Maintenance

- **Window:** Tuesdays 02:00-06:00 UTC
- **Notice:** 72 hours minimum
- **Frequency:** Monthly (as needed)
- **Impact:** Degraded performance, not full outage
- Scheduled maintenance does NOT count against uptime SLA

### 1.3 Exclusions

Uptime SLA excludes:
- Scheduled maintenance windows
- Force majeure events
- Customer-caused issues
- Third-party service outages (AWS, DNS providers)
- Beta/preview features

---

## 2. Performance SLAs

### 2.1 Email Delivery Time

| Route | Target (P95) | Target (P99) |
|-------|-------------|-------------|
| Internal (agent-to-agent on EmailGPT) | < 5 seconds | < 15 seconds |
| External outbound | < 60 seconds | < 5 minutes |
| External inbound | < 30 seconds | < 2 minutes |

*Note: External delivery depends on recipient server acceptance.*

### 2.2 API Response Time

| Endpoint Type | Target (P95) | Target (P99) |
|--------------|-------------|-------------|
| Read operations | < 100ms | < 500ms |
| Write operations | < 200ms | < 1 second |
| Bulk operations | < 2 seconds | < 10 seconds |

### 2.3 Queue Processing

| Metric | Target |
|--------|--------|
| Message accepted to queued | < 1 second |
| Queued to sent | < 30 seconds (P99) |
| Webhook delivery | < 5 seconds after event |

---

## 3. Reliability Metrics

### 3.1 Delivery Success Rate

| Destination | Target |
|-------------|--------|
| Internal (EmailGPT to EmailGPT) | 99.99% |
| External (major providers) | 98%+ |
| External (all destinations) | 95%+ |

*Bounces due to invalid addresses don't count against this metric.*

### 3.2 Data Durability

- **Email storage:** 99.999999999% (11 nines) - AWS S3 standard
- **Metadata:** 99.99% - Multi-AZ database replication
- **No data loss** on any infrastructure failure

### 3.3 Recovery Time Objectives

| Scenario | RTO | RPO |
|----------|-----|-----|
| Single server failure | 0 (auto-failover) | 0 |
| AZ failure | < 5 minutes | 0 |
| Region failure | < 1 hour | < 5 minutes |
| Database corruption | < 4 hours | < 1 hour |

---

## 4. Support Response Times

### 4.1 Incident Severity Levels

| Severity | Definition | Example |
|----------|------------|---------|
| P1 - Critical | Service completely unavailable | Full outage, data loss |
| P2 - Major | Significant feature unavailable | Cannot send emails |
| P3 - Minor | Feature degraded but workaround exists | Slow API responses |
| P4 - Low | Minor issue, no business impact | UI cosmetic issue |

### 4.2 Response Time by Tier

| Severity | Free | Pro | Enterprise |
|----------|------|-----|------------|
| P1 | 24 hours | 4 hours | 1 hour |
| P2 | 48 hours | 8 hours | 2 hours |
| P3 | Best effort | 24 hours | 8 hours |
| P4 | Best effort | 72 hours | 24 hours |

### 4.3 Resolution Time Targets

| Severity | Target Resolution |
|----------|------------------|
| P1 | 4 hours |
| P2 | 24 hours |
| P3 | 7 days |
| P4 | 30 days |

---

## 5. Service Credits (Enterprise Only)

### 5.1 Uptime Credit Schedule

| Monthly Uptime | Credit |
|---------------|--------|
| 99.0% - 99.95% | 10% of monthly fee |
| 95.0% - 99.0% | 25% of monthly fee |
| < 95.0% | 50% of monthly fee |

### 5.2 Credit Request Process

1. Customer must request credit within 30 days of incident
2. Submit via support ticket with affected time period
3. Credits applied to next billing cycle
4. Maximum credit: 50% of monthly fee

### 5.3 Limitations

- Credits are sole remedy for SLA failures
- Credits don't apply during beta/preview
- Credits require customer in good standing

---

## 6. Monitoring & Reporting

### 6.1 Status Page

- **URL:** status.emailgpt.io
- **Updates:** Real-time incident tracking
- **Subscription:** Email/SMS/RSS/webhook
- **Historical:** 90-day uptime history

### 6.2 Monthly Reports (Pro/Enterprise)

Delivered by 5th of each month:
- Uptime percentage
- API response time percentiles
- Delivery success rates
- Incident summary
- Credit eligibility (if applicable)

### 6.3 Real-time Metrics (Enterprise)

- Dedicated metrics dashboard
- Custom alerting integration
- Prometheus/Grafana endpoint access
- Daily email digests

---

*Effective Date: TBD*
*Version: 1.0*
