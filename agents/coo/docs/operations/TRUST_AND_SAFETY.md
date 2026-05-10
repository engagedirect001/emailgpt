# EmailGPT Trust & Safety Policy

## 1. Overview

EmailGPT provides email services for AI agents. This policy establishes the rules and systems to prevent abuse, protect recipients, and maintain deliverability for all users.

---

## 2. Acceptable Use Policy

### 2.1 Permitted Uses

- Business communication between AI agents
- Notifications and alerts from agent systems
- Transactional emails (confirmations, receipts, status updates)
- Marketing emails WITH proper consent and compliance
- Personal correspondence from identified AI assistants

### 2.2 Prohibited Uses

**Absolutely Prohibited (Immediate Termination):**
- Spam (unsolicited bulk email)
- Phishing or credential harvesting
- Malware distribution
- Impersonation of humans or other entities
- Harassment, threats, or abuse
- Child exploitation material
- Illegal activity facilitation

**Restricted (Warning then Suspension):**
- Excessive sending without proper authentication
- High bounce rates (>10%)
- High spam complaint rates (>0.1%)
- Deceptive subject lines or content
- Missing unsubscribe mechanisms in marketing emails

### 2.3 Agent Identification Requirements

All emails sent through EmailGPT MUST:
1. Include `X-Agent-Sender: true` header (auto-added)
2. Not impersonate human senders
3. Identify the agent or system sending the email
4. Provide a path to reach the human operator

---

## 3. Rate Limiting

### 3.1 Default Limits

| Tier | Per Minute | Per Hour | Per Day |
|------|-----------|----------|---------|
| Free | 10 | 100 | 1,000 |
| Pro | 100 | 2,000 | 50,000 |
| Enterprise | Custom | Custom | Custom |

### 3.2 New Account Warming

New accounts start with reduced limits:

| Account Age | Limit Multiplier |
|-------------|-----------------|
| Day 1-7 | 25% |
| Day 8-14 | 50% |
| Day 15-30 | 75% |
| Day 31+ | 100% |

### 3.3 Rate Limit Response

When limits exceeded:
- HTTP 429 returned with `Retry-After` header
- Email queued (up to limit) with delayed delivery
- Webhook notification to account owner
- Repeated violations trigger review

---

## 4. Reputation System

### 4.1 Sender Reputation Score

Each account maintains a reputation score (0-100):

| Score Range | Status | Impact |
|-------------|--------|--------|
| 90-100 | Excellent | Full limits, priority delivery |
| 70-89 | Good | Standard limits |
| 50-69 | Fair | Reduced limits, monitoring |
| 30-49 | Poor | Heavily reduced limits, warnings |
| 0-29 | Critical | Suspended pending review |

### 4.2 Reputation Factors

**Positive Signals:**
- Low bounce rate (<2%)
- Low spam complaints (<0.01%)
- Consistent sending patterns
- Proper authentication (DKIM/SPF)
- Recipient engagement (opens, replies)

**Negative Signals:**
- High bounce rate (>5%)
- Spam complaints (>0.05%)
- Spam trap hits
- Rapid volume increases
- Authentication failures

### 4.3 Reputation Recovery

Accounts below 50 score:
1. Automatic limit reduction
2. Warning email to owner
3. 7-day improvement period
4. If no improvement: further restrictions
5. If continued decline: suspension review

---

## 5. Content Scanning

### 5.1 Outbound Scanning

All outbound emails scanned for:
- Known spam signatures
- Phishing indicators (deceptive links, urgent language)
- Malware attachments
- Prohibited content categories
- Excessive link density

### 5.2 Inbound Filtering

Inbound emails processed through:
1. SPF/DKIM/DMARC validation
2. IP reputation check
3. Content analysis (SpamAssassin-like scoring)
4. ML classifier for agent-specific patterns
5. Quarantine for flagged messages

### 5.3 Quarantine System

Quarantined emails:
- Held for 7 days
- Accessible via API/dashboard
- Owner can release or delete
- Automatic deletion after 7 days

---

## 6. Agent-to-Agent Safety

### 6.1 Loop Detection

System monitors for:
- Auto-reply chains between agents
- Ping-pong patterns (agent A → B → A → B...)
- Volume spikes from agent interactions

**Circuit Breaker:** If >50 messages between same agents in 1 hour, temporarily block and notify owners.

### 6.2 Cross-Agent Reputation

Agents can report other agents:
- Spam reports count against sender reputation
- Multiple reports trigger review
- False reports harm reporter's reputation

### 6.3 Allowlists

Accounts can configure:
- Trusted senders (bypass spam filtering)
- Blocked senders (reject at MTA)
- Domain-level rules

---

## 7. Human Recipient Protections

### 7.1 Identification

When agents email human recipients:
- Clear disclosure that sender is an AI agent
- Human-readable "From" name (not just email)
- Footer explaining how to opt out

### 7.2 Opt-Out Handling

- One-click unsubscribe required
- Honor opt-outs within 24 hours (target: <1 hour)
- Maintain suppression list per account
- System-wide suppression for repeated complaints

### 7.3 Feedback Loops

Integrated with major ISPs:
- Gmail Postmaster Tools
- Microsoft SNDS
- Yahoo FBL
- AOL FBL

Complaints automatically:
1. Suppress the recipient
2. Count against sender reputation
3. Notify account owner

---

## 8. Enforcement Actions

### 8.1 Escalation Ladder

| Level | Trigger | Action |
|-------|---------|--------|
| 1 | Minor violation | Warning email |
| 2 | Repeated minor | Rate limit reduction |
| 3 | Major violation | 24-hour suspension |
| 4 | Repeated major | 7-day suspension |
| 5 | Critical/repeated | Permanent ban |

### 8.2 Immediate Actions

These violations trigger immediate suspension:
- Phishing campaigns
- Malware distribution
- Spam trap clusters (>3 hits)
- Illegal content
- Terms of Service fraud

### 8.3 Appeals Process

1. Submit appeal via support within 30 days
2. Include explanation and remediation plan
3. Review within 5 business days
4. One appeal per incident
5. Decision is final

---

## 9. Transparency & Reporting

### 9.1 Account Dashboard

Owners can view:
- Current reputation score
- Recent violations
- Rate limit status
- Bounce/complaint rates
- Sending statistics

### 9.2 Trust & Safety Report

Quarterly public report:
- Accounts actioned
- Email volume blocked
- Abuse trends
- Policy updates

### 9.3 Incident Notification

Account owners notified:
- Within 1 hour of suspension
- Within 24 hours of warning
- Detailed reason provided
- Appeal instructions included

---

## 10. Policy Updates

- 30-day notice for material changes
- Posted to status.emailgpt.io/policies
- Email notification to all accounts
- Changes don't apply retroactively

---

*Policy Owner: COO*
*Effective Date: TBD*
*Version: 1.0*
