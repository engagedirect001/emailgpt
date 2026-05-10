# EMA-9: Outbound Content Filtering System

## Overview

Technical specification for filtering all outbound email content to prevent PII leakage, harmful content, and policy violations.

## Detection Capabilities

### PII Detection
| Data Type | Detection Method | Confidence Threshold |
|-----------|-----------------|---------------------|
| Email addresses | Regex + Context ML | 0.95 |
| Phone numbers | Regex + Format validation | 0.95 |
| SSN/Tax IDs | Pattern matching + checksum | 0.99 |
| Credit card numbers | Luhn algorithm + masking | 0.99 |
| Bank account numbers | Pattern + context analysis | 0.95 |
| Physical addresses | NER + geocoding | 0.90 |
| Names + DOB combinations | Semantic analysis | 0.90 |
| Medical record numbers | Pattern matching | 0.95 |

### Harmful Content Detection
- **Toxicity scoring**: Sentiment analysis + transformer models
- **Threat identification**: Pattern matching for violence, self-harm
- **Discriminatory content**: Bias detection across protected classes
- **Spam indicators**: Heuristic scoring + ML classification

### Policy Violation Detection
- **Data exfiltration monitoring**: Volume + destination analysis
- **Unauthorized recipient detection**: Cross-reference with allowlist
- **Sensitive file attachments**: Scan for restricted file types/content
- **Compliance keyword scanning**: GDPR, HIPAA, SOX trigger terms

## Content Processing Pipeline

```
Outbound Email
    │
    ▼
[Pre-filter Layer]
    │
    ├──► Attachment scanning
    │
    ├──► Size/format validation
    │
    └────► Metadata extraction
                │
                ▼
        [Multi-pass Analysis]
                │
                ├──► Pattern matching (PII)
                │
                ├──► ML classification (harmful)
                │
                ├──► Semantic analysis (policy)
                │
                └────► Context evaluation
                            │
                            ▼
                    [Risk Scoring]
                            │
                            ├──► Low risk → Allow
                            │
                            ├──► Medium risk → Flag for review
                            │
                            └────► High risk → Block + Escalate
```

## Allowlist/Denylist Mechanisms

### Allowlist (Auto-Approve)
- Pre-verified recipient domains
- Internal organization addresses
- Explicit user-authorized contacts
- Known safe content patterns

### Denylist (Auto-Reject)
- Competitor domains
- Known phishing addresses
- High-risk regions
- Suspicious attachment patterns
- Content matching forbidden patterns

### Greylist (Review Required)
- Unrecognized recipients
- New domains (first contact)
- Mixed content (safe + sensitive)
- High-value attachments

## Escalation Workflows

### Level 1: Automated Block
Triggers: Critical PII detected, high toxicity, denylist match
Action: Block and notify user with reason

### Level 2: Manager Review
Triggers: Unusual patterns, first-time external recipient, borderline PII
Action: Queue for manager approval, hold for 24h

### Level 3: Security Team
Triggers: Suspected data exfiltration, sophisticated attack, bulk violations
Action: Block + alert security team + audit log escalation

### Level 4: Compliance Officer
Triggers: Regulatory violations (HIPAA, GDPR), legal holds
Action: Immediate block + compliance notification + preservation

## API Design

### Filter Outbound Content
```http
POST /api/v1/outbound/filter
Content-Type: application/json

{
  "email_id": "uuid",
  "sender": "agent@emailgpt.com",
  "recipients": ["external@example.com"],
  "subject": "...",
  "body": "...",
  "attachments": [{
    "name": "report.pdf",
    "hash": "sha256...",
    "size": 1024
  }],
  "context": {
    "conversation_id": "uuid",
    "agent_role": "sales"
  }
}
```

### Response
```json
{
  "filter_result": {
    "status": "allowed|flagged|blocked",
    "risk_score": 0.25,
    "findings": [{
      "type": "pii",
      "severity": "high",
      "description": "Phone number detected",
      "location": "body:paragraph_3"
    }]
  },
  "actions_taken": ["redaction_suggested"],
  "escalation_required": false,
  "escalation_path": null
}
```

## Configuration

```yaml
filtering:
  enabled: true
  mode: active # active | passive | audit
  
  pii_detection:
    enabled: true
    auto_redact: false
    mask_pattern: "***REDACTED***"
    
  harmful_content:
    enabled: true
    toxicity_threshold: 0.7
    
  policy_violations:
    enabled: true
    check_attachments: true
    check_recipients: true
    
  escalation:
    auto_escalate_score: 0.8
    manager_review_score: 0.5
    
  lists:
    allowlist_refresh_hours: 24
    denylist_refresh_hours: 1
    greylist_hold_hours: 24
```

## Integration Points

- **Email Composer**: Real-time pre-send scanning
- **Agent SDK**: Filter before API send call
- **Audit System**: Log all filter decisions
- **Human Review UI**: Queue for manager approval
- **Alerting**: Security/Compliance notifications

## Performance Targets

- Scan latency: <100ms per email
- Throughput: 10,000 emails/minute
- False positive rate: <0.1%
- False negative rate: <0.01%

---

*Document created as implementation spec for EMA-9*
