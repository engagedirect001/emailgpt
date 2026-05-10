# EmailGPT Exception-Handling Web Console & Operator Workflows
*Created: 2026-04-29*
*Issue: EMA-PRD-10*

## Executive Summary

This document defines the exception-handling web console and operator workflows for EmailGPT, including error classification, operator alerts, escalation paths, and manual remediation procedures.

---

## 1. Exception Classification

### Error Categories

| Category | Severity | Auto-Retry | Operator Alert |
|----------|----------|------------|----------------|
| Validation Error | Low | No | No |
| Timeout | Medium | Yes (1x) | If retry fails |
| Execution Error | High | No | Immediate |
| Partner Failure | High | No | Immediate |
| Security Violation | Critical | No | Immediate + Escalate |

### Error Metadata
```typescript
interface Exception {
  exceptionId: string;
  taskId: string;
  category: ErrorCategory;
  severity: Severity;
  
  // Context
  errorMessage: string;
  stackTrace?: string;
  partnerId?: string;
  
  // State
  status: 'open' | 'investigating' | 'resolved' | 'escalated';
  assignedTo?: string; // operatorId
  
  // Timestamps
  occurredAt: timestamp;
  acknowledgedAt?: timestamp;
  resolvedAt?: timestamp;
}
```

---

## 2. Operator Web Console

### Dashboard Views

#### Exception Queue
- Filter by: category, severity, status, time range
- Sort by: severity, age, task value
- Bulk actions: assign, acknowledge, resolve

#### Exception Detail
- Full error context
- Task execution history
- Related exceptions
- Resolution actions

#### Metrics Panel
- Exceptions by category (24h, 7d, 30d)
- MTTR (Mean Time To Resolution)
- Escalation rate
- Operator workload

### Key Actions
- **Acknowledge**: Claim exception for investigation
- **Retry**: Re-run task with same parameters
- **Rework**: Re-run with modified parameters
- **Escalate**: Pass to senior operator/dev team
- **Resolve**: Close with outcome notes
- **Blackhole**: Suppress similar future alerts

---

## 3. Alerting & Routing

### Alert Channels
- Dashboard notification (all)
- Email (high/critical)
- Slack (critical)
- PagerDuty (security violations)

### Routing Rules
```yaml
routing:
  security_violation:
    - notify: security-team
    - escalate_after: 5min
    
  partner_failure:
    - notify: partner-ops
    - retry: false
    - check_partner_status: true
    
  execution_error:
    - assign: round_robin
    - sla: 30min
```

---

## 4. Escalation Paths

### Level 1: Operator
- First response within 15 min
- Can retry, rework, or escalate
- SLA: 30 min resolution

### Level 2: Senior Operator  
- Complex issues, pattern failures
- Partner communication
- SLA: 2 hour resolution

### Level 3: Engineering
- System-level issues
- Bug fixes required
- No SLA, track to completion

### Auto-Escalation Triggers
- Unacknowledged after 15 min
- 3+ retries with same error
- Partner unavailable > 1 hour
- Affecting > 10 active tasks

---

## 5. Manual Remediation Workflows

### Retry Workflow
```
Exception -> Operator Review -> Retry Task -> Monitor -> Resolve
```

### Rework Workflow
```
Exception -> Operator Review -> Edit Parameters -> Re-execute -> Verify -> Resolve
```

### Partner Bypass Workflow
```
Partner Failure -> Check Health -> If Unhealthy -> Route to Internal Queue -> Notify Partner -> Resolve
```

### Security Incident Workflow
```
Security Violation -> Immediate Lockdown -> Alert Security Team -> Investigation -> Resolution Report
```

---

## 6. Runbook Templates

### Template: Partner Timeout
1. Check partner status dashboard
2. If degraded, route to internal fallback
3. Notify partner via webhook
4. Monitor recovery
5. Resolve when partner healthy

### Template: Schema Validation Fail
1. Review task input vs schema
2. Check for recent schema changes
3. If schema bug, escalate to engineering
4. If input error, mark as validation fail
5. Update documentation if needed

### Template: Rate Limit Hit
1. Check current load vs limits
2. Enable throttling if sustained
3. Review burst configurations
4. Consider capacity increase
5. Monitor for 1 hour post-resolution

---

## 7. Metrics & Reporting

### Key Metrics
- **MTTR**: Mean time to resolution (target: <30min)
- **Escalation Rate**: % escalated (target: <10%)
- **Reopen Rate**: % resolved then reopened (target: <5%)
- **Operator Load**: Exceptions per operator per day

### Weekly Report
- Exception volume by category
- Trending issues
- Partner reliability scores
- Action items for engineering

