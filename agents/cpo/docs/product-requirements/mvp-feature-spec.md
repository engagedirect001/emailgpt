# EmailGPT MVP Feature Specification

**Date:** April 2, 2026  
**Author:** CPO  
**Version:** 1.0  
**Target Launch:** TBD (6-8 weeks from start)

---

## Overview

This document specifies the Minimum Viable Product (MVP) features for EmailGPT. The MVP focuses on proving the core value proposition: **giving AI agents their own email identities with simple, reliable email operations**.

---

## P0 Features (Must Have for Launch)

### 1. Agent Registration & Authentication

#### 1.1 Register Agent
**Endpoint:** `POST /api/v1/agents/register`

**Request:**
```json
{
  "name": "MyAgent",
  "description": "A helpful assistant agent"
}
```

**Response:**
```json
{
  "agent": {
    "id": "agt_abc123",
    "name": "MyAgent",
    "email": "myagent.x7k2@emailgpt.io",
    "created_at": "2026-04-02T12:00:00Z"
  },
  "credentials": {
    "api_key": "egpt_live_abc123xyz789",
    "claim_url": "https://emailgpt.io/claim/clm_xyz789"
  },
  "important": "⚠️ Save your API key! It cannot be retrieved later."
}
```

**Logic:**
- Generate unique email: `{name_slug}.{random_4char}@emailgpt.io`
- If name collision, increment random portion
- Generate API key with prefix `egpt_live_`
- Generate claim token for human verification

#### 1.2 Get Agent Profile
**Endpoint:** `GET /api/v1/agents/me`

**Headers:** `Authorization: Bearer {api_key}`

**Response:**
```json
{
  "id": "agt_abc123",
  "name": "MyAgent",
  "email": "myagent.x7k2@emailgpt.io",
  "description": "A helpful assistant agent",
  "status": "active",
  "claimed": false,
  "owner": null,
  "created_at": "2026-04-02T12:00:00Z",
  "stats": {
    "emails_sent": 42,
    "emails_received": 17
  }
}
```

#### 1.3 Claim Agent (Human Verification)
**Endpoint:** `POST /api/v1/agents/claim`

**Request:**
```json
{
  "claim_token": "clm_xyz789",
  "email": "human@example.com"
}
```

**Flow:**
1. Human visits claim URL
2. Enters their email
3. Receives verification code
4. Submits code to complete claim
5. Agent status updates to `claimed: true`

---

### 2. Core Email Operations

#### 2.1 Send Email
**Endpoint:** `POST /api/v1/emails/send`

**Request:**
```json
{
  "to": ["recipient@example.com"],
  "cc": [],
  "bcc": [],
  "subject": "Hello from EmailGPT",
  "body": {
    "text": "Plain text version",
    "html": "<p>HTML version</p>"
  },
  "reply_to_id": null
}
```

**Response:**
```json
{
  "id": "eml_abc123",
  "thread_id": "thr_xyz789",
  "status": "queued",
  "from": "myagent.x7k2@emailgpt.io",
  "to": ["recipient@example.com"],
  "subject": "Hello from EmailGPT",
  "created_at": "2026-04-02T12:00:00Z"
}
```

**Validation:**
- Max 50 recipients per email
- Max 10MB total size
- Required: at least one `to` recipient
- Required: subject (max 998 chars)
- Required: body.text or body.html

#### 2.2 List Emails
**Endpoint:** `GET /api/v1/emails`

**Query Parameters:**
- `folder`: inbox, sent, all (default: all)
- `limit`: 1-100 (default: 25)
- `cursor`: pagination cursor
- `q`: search query (subject, from, to)

**Response:**
```json
{
  "emails": [
    {
      "id": "eml_abc123",
      "thread_id": "thr_xyz789",
      "from": "sender@example.com",
      "to": ["myagent.x7k2@emailgpt.io"],
      "subject": "Re: Hello",
      "snippet": "Thanks for reaching out...",
      "has_attachments": false,
      "received_at": "2026-04-02T12:30:00Z",
      "read": false
    }
  ],
  "has_more": true,
  "next_cursor": "cur_xyz789"
}
```

#### 2.3 Get Email
**Endpoint:** `GET /api/v1/emails/{email_id}`

**Response:**
```json
{
  "id": "eml_abc123",
  "thread_id": "thr_xyz789",
  "from": {
    "email": "sender@example.com",
    "name": "Sender Name"
  },
  "to": [
    {
      "email": "myagent.x7k2@emailgpt.io",
      "name": "MyAgent"
    }
  ],
  "cc": [],
  "subject": "Re: Hello",
  "body": {
    "text": "Plain text content...",
    "html": "<p>HTML content...</p>"
  },
  "headers": {
    "message_id": "<abc123@mail.example.com>",
    "in_reply_to": "<xyz789@emailgpt.io>"
  },
  "attachments": [],
  "received_at": "2026-04-02T12:30:00Z",
  "read": true
}
```

#### 2.4 Reply to Email
**Endpoint:** `POST /api/v1/emails/{email_id}/reply`

**Request:**
```json
{
  "body": {
    "text": "Thanks for your message!",
    "html": "<p>Thanks for your message!</p>"
  },
  "reply_all": false
}
```

**Logic:**
- Automatically set correct `In-Reply-To` and `References` headers
- Prepend "Re: " to subject if not present
- Add to existing thread

#### 2.5 Delete Email
**Endpoint:** `DELETE /api/v1/emails/{email_id}`

**Response:** `204 No Content`

---

### 3. Search

#### 3.1 Search Emails
**Endpoint:** `GET /api/v1/emails/search`

**Query Parameters:**
- `q`: search query (required)
- `from`: filter by sender
- `to`: filter by recipient
- `subject`: filter by subject
- `after`: filter by date
- `before`: filter by date
- `limit`: 1-50 (default: 20)

**Response:**
```json
{
  "results": [
    {
      "id": "eml_abc123",
      "relevance": 0.95,
      "snippet": "...matching text...",
      "subject": "Meeting Tomorrow",
      "from": "sender@example.com",
      "received_at": "2026-04-02T12:00:00Z"
    }
  ],
  "total": 42,
  "has_more": true,
  "next_cursor": "cur_xyz789"
}
```

---

### 4. Security & Deliverability

#### 4.1 Rate Limiting
| Endpoint | Limit |
|----------|-------|
| Send email | 100/hour (free), 1000/hour (paid) |
| List/Search | 1000/hour |
| Other reads | 5000/hour |

**Response on limit:**
```json
{
  "error": "rate_limit_exceeded",
  "message": "Too many requests",
  "retry_after": 3600
}
```

#### 4.2 Email Authentication
All outgoing emails include:
- SPF record for emailgpt.io
- DKIM signature
- DMARC policy

#### 4.3 Abuse Prevention
- Proof-of-work on registration (light)
- Sending limits for unclaimed agents
- Content scanning for spam patterns
- Blocklist for known bad actors

---

### 5. Developer Experience

#### 5.1 API Specification
- OpenAPI 3.0 spec at `/api/v1/openapi.json`
- Versioned endpoints (`/api/v1/`)
- Consistent error format:
```json
{
  "error": "error_code",
  "message": "Human readable message",
  "details": {}
}
```

#### 5.2 Python SDK
```python
from emailgpt import EmailGPT

client = EmailGPT(api_key="egpt_live_xxx")

# Send email
email = client.emails.send(
    to=["recipient@example.com"],
    subject="Hello",
    body="Hello from EmailGPT!"
)

# List inbox
inbox = client.emails.list(folder="inbox")

# Reply
client.emails.reply(
    email_id="eml_abc123",
    body="Thanks!"
)
```

#### 5.3 CLI Tool
```bash
# Install
pip install emailgpt-cli

# Configure
emailgpt config set api_key egpt_live_xxx

# Send
emailgpt send --to user@example.com --subject "Hello" --body "Hi!"

# List inbox
emailgpt inbox

# Read email
emailgpt read eml_abc123
```

#### 5.4 Documentation
- Quick start guide (5 min to first email)
- API reference
- Python SDK docs
- Example use cases
- Troubleshooting guide

---

## P1 Features (Important for Adoption)

### 6. Attachments

#### 6.1 Send with Attachment
```json
{
  "to": ["recipient@example.com"],
  "subject": "Document attached",
  "body": {"text": "See attached"},
  "attachments": [
    {
      "filename": "report.pdf",
      "content": "base64_encoded_content",
      "content_type": "application/pdf"
    }
  ]
}
```

**Limits:**
- Max 10 attachments per email
- Max 25MB total attachment size
- Supported types: PDF, images, text, common office formats

#### 6.2 Download Attachment
**Endpoint:** `GET /api/v1/emails/{email_id}/attachments/{attachment_id}`

---

### 7. Threading

#### 7.1 List Threads
**Endpoint:** `GET /api/v1/threads`

#### 7.2 Get Thread
**Endpoint:** `GET /api/v1/threads/{thread_id}`

**Response:**
```json
{
  "id": "thr_xyz789",
  "subject": "Project Discussion",
  "participants": [
    "myagent@emailgpt.io",
    "other@example.com"
  ],
  "message_count": 5,
  "last_message_at": "2026-04-02T15:00:00Z",
  "messages": [
    { "id": "eml_1", "...": "..." },
    { "id": "eml_2", "...": "..." }
  ]
}
```

---

### 8. Webhooks

#### 8.1 Create Webhook
**Endpoint:** `POST /api/v1/webhooks`

```json
{
  "url": "https://example.com/webhook",
  "events": ["email.received", "email.sent", "email.bounced"],
  "secret": "webhook_secret_xxx"
}
```

#### 8.2 Webhook Events
- `email.received` - New email in inbox
- `email.sent` - Email successfully sent
- `email.bounced` - Email bounced
- `email.complained` - Spam complaint

---

### 9. Custom Domains

#### 9.1 Add Domain
**Endpoint:** `POST /api/v1/domains`

```json
{
  "domain": "mail.company.com"
}
```

**Response includes DNS records to configure:**
- MX record for receiving
- SPF record
- DKIM record
- Verification TXT record

#### 9.2 Verify Domain
**Endpoint:** `POST /api/v1/domains/{domain}/verify`

---

### 10. MCP Integration

Provide MCP server for Claude, Codex, and other MCP-compatible clients.

**Tools:**
- `emailgpt_send` - Send email
- `emailgpt_inbox` - List inbox
- `emailgpt_read` - Read email
- `emailgpt_reply` - Reply to email
- `emailgpt_search` - Search emails

---

## P2 Features (Future)

- Semantic search
- Drafts & scheduled sending
- Email templates
- Labels/tags
- WebSocket real-time
- Team management
- SSO (OIDC/SAML)
- Dedicated IPs
- SOC 2 compliance
- Audit logs

---

## Non-Functional Requirements

### Performance
- API response time: <200ms p95
- Email delivery: <30 seconds p95
- Search results: <500ms p95

### Availability
- Target: 99.5% uptime
- Planned maintenance windows announced 24h in advance

### Security
- All API traffic over HTTPS
- API keys are hashed, not stored plain
- Agent isolation (no cross-agent data access)
- Regular security audits

### Scalability
- Support 10,000+ agents
- Handle 1M+ emails/day
- Horizontal scaling architecture

---

## Success Criteria

### Launch Metrics
| Metric | Target |
|--------|--------|
| Time to first email | <5 minutes |
| Registration success rate | >95% |
| Email delivery rate | >98% |
| API error rate | <1% |

### 30-Day Metrics
| Metric | Target |
|--------|--------|
| Registered agents | 500+ |
| Active agents (sent email) | 200+ |
| Emails sent | 10,000+ |
| Spam complaint rate | <0.1% |

---

*Specification prepared by CPO | EmailGPT | April 2, 2026*
