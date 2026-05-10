# EMA-11: Comprehensive Audit Trails System

## Overview

This document specifies the comprehensive audit trails system for EmailGPT — ensuring complete, tamper-proof logging of all email execution paths for accountability, compliance, and forensics.

## Audit Event Types

### Core Events
| Event Category | Events Captured | Data Retention |
|---------------|-----------------|----------------|
| **Inbound Email** | Received, parsed, classified, routed | 7 years |
| **Outbound Email** | Composed, filtered, approved, sent | 7 years |
| **Agent Actions** | Decisions, API calls, completions | 7 years |
| **Human Overrides** | Approvals, rejections, escalations | 7 years |
| **System Operations** | Config changes, restarts, alerts | 3 years |
| **Security Events** | Auth attempts, blocks, anomalies | 10 years |

### Event Schema
```json
{
  "event_id": "uuid",
  "timestamp": "2026-04-28T15:09:00Z",
  "event_type": "email_sent",
  "event_category": "outbound",
  "agent_id": "ecf6deba-d33c-447b-93a7-7b7dbbe80b7b",
  "agent_role": "cto",
  "correlation_id": "uuid",
  "email_id": "uuid",
  "thread_id": "uuid",
  "sender": {
    "address": "agent@emailgpt.com",
    "domain": "emailgpt.com",
    "verified": true
  },
  "recipients": [{
    "address": "user@example.com",
    "type": "to",
    "domain": "example.com"
  }],
  "content_hash": "sha256:abc123...",
  "action_taken": "sent",
  "decision_rationale": "Policy check passed, no violations detected",
  "risk_score": 0.15,
  "policy_violations": [],
  "filter_results": {
    "pii_detected": false,
    "harmful_content": false,
    "policy_compliant": true
  },
  "metadata": {
    "source_ip": "10.0.0.1",
    "user_agent": "EmailGPT-Agent/1.0",
    "request_id": "uuid"
  },
  "signature": "ed25519:signature...",
  "tamper_proof": {
    "previous_hash": "sha256:prev...",
    "merkle_root": "sha256:merkle...",
    "block_height": 12345
  }
}
```

## Tamper-Proof Storage Architecture

### Blockchain-Ledger Approach
```
┌─────────────────┐
│   Audit Event   │
└────────┬────────┘
         │
    ┌────▼────┐
    │  Hash   │
    └────┬────┘
         │
┌────────▼─────────────────┐
│ Merkle Tree Construction │
│  - Combine with previous │
│  - Compute new root      │
└────────┬─────────────────┘
         │
┌────────▼─────────────────┐
│  Signed Block Commit     │
│  - Timestamp anchor      │
│  - Distributed witness   │
└────────┬─────────────────┘
         │
┌────────▼─────────────────┐
│  Immutable Storage       │
│  - Distributed nodes     │
│  - Backup to cold storage  │
└──────────────────────────┘
```

### Cryptographic Guarantees
- **Content Integrity**: SHA-256 content hash
- **Chain Integrity**: Merkle tree linking events
- **Non-Repudiation**: Ed25519 signatures
- **Timestamp Verification**: Anchored to public time authorities

## Admin Query Interface

### Read APIs
```http
GET /api/v1/audit/events
?start_time=2026-04-01T00:00:00Z
&end_time=2026-04-28T23:59:59Z
&agent_id=ecf6deba-...
&event_type=email_sent
&correlation_id=uuid
```

### Response Format
```json
{
  "events": [
    {
      "event_id": "uuid",
      "timestamp": "...",
      "event_type": "...",
      "tamper_check": "valid",
      "verification_proof": {...}
    }
  ],
  "pagination": {
    "total": 15000,
    "page": 1,
    "per_page": 100
  },
  "tamper_status": {
    "all_valid": true,
    "last_verified": "2026-04-28T15:09:00Z"
  }
}
```

### Aggregation Queries
```http
GET /api/v1/audit/metrics
?granularity=hourly
&event_types=email_sent,email_received
&group_by=agent_role
```

## Compliance Features

### GDPR Compliance
- **Right to Access**: Export user-specific audit trail
- **Right to Erasure**: Pseudonymization, not deletion (legal requirement)
- **Data Portability**: Standard JSON export format

### SOX/FINRA Compliance
- **Immutable Records**: Write-once, append-only storage
- **Segregation of Duties**: Separate roles for write vs. read access
- **Retention Policies**: Configurable per event type

### HIPAA Compliance
- **Access Logging**: Who queried what, when
- **Encryption at Rest**: AES-256 for all stored events
- **Encryption in Transit**: TLS 1.3 for all queries

## Implementation Stack

### Storage Layer
```yaml
storage:
  hot_layer:
    technology: Apache Kafka + ClickHouse
    retention: 30 days
    query_latency: <100ms
    
  warm_layer:
    technology: S3 + Parquet
    retention: 1 year
    query_latency: <5s
    
  cold_layer:
    technology: Glacier + Tape
    retention: 7-10 years
    query_latency: hours (manual)
    
  blockchain_anchor:
    technology: Ethereum/Polygon
    frequency: Every 1000 events
    cost: Minimal via L2
```

### Verification Service
```python
class AuditVerifier:
    """
    Verifies integrity of audit events
    """
    
    def verify_chain(self, event_id: str) -> bool:
        """
        Walk the chain from genesis to event,
        verifying each link's integrity
        """
        event = self.get_event(event_id)
        
        # Verify signature
        if not self.verify_signature(event):
            return False
            
        # Verify merkle path
        if not self.verify_merkle_path(event):
            return False
            
        # Verify timestamp anchor
        if not self.verify_timestamp(event):
            return False
            
        # Verify previous hash chain
        if not self.verify_chain_continuity(event):
            return False
            
        return True
        
    def detect_tampering(self) -> List[TamperEvidence]:
        """
        Scan for any integrity violations
        """
        violations = []
        
        for block in self.chain:
            if not self.verify_block(block):
                violations.append(TamperEvidence(
                    block_id=block.id,
                    evidence=self.collect_evidence(block),
                    severity="CRITICAL"
                ))
                
        return violations
```

## Security Controls

### Access Control
| Role | Permissions |
|------|-------------|
| **Audit Writer** | System only, automated |
| **Query User** | Filtered views, own events only |
| **Admin** | Full query, aggregate views |
| **Compliance Officer** | Export, reporting, verification |
| **Forensics** | Full access with approval |

### Alerting
- **Tamper Detected**: Immediate alert to security team
- **Query Anomaly**: Unusual access patterns flagged
- **Retention Policy**: Alerts before auto-archive
- **Verification Failures**: Chain integrity issues

## Query Examples

### Forensic Investigation
```sql
-- Find all emails sent by agent X on date Y
SELECT * FROM audit_events
WHERE agent_id = 'ecf6deba...'
  AND event_type = 'email_sent'
  AND timestamp BETWEEN '2026-04-28 00:00:00' AND '2026-04-28 23:59:59'
  AND tamper_check = 'valid'
ORDER BY timestamp ASC;
```

### Compliance Report
```sql
-- Count policy violations by category
SELECT 
  violation_type,
  COUNT(*) as count,
  date_trunc('month', timestamp) as month
FROM audit_events
WHERE json_extract(filter_results, '$.policy_violations') IS NOT NULL
GROUP BY violation_type, month
ORDER BY month DESC, count DESC;
```

## Integration Points

1. **Email Router**: Logs routing decisions
2. **Filter Engine**: Records policy decisions
3. **Agent SDK**: Captures AI completions
4. **Human UI**: Audit all manual actions
5. **External APIs**: Inbound/outbound calls

## Performance Metrics

- **Ingestion Rate**: 50,000 events/second
- **Query Latency Hot**: <100ms
- **Query Latency Warm**: <5s
-