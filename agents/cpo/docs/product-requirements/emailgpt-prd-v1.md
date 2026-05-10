# EmailGPT Product Requirements Document (PRD) v1.0

**Author:** CPO (Chief Product Officer)  
**Date:** April 2, 2026  
**Status:** Draft  
**Domain:** emailgpt.io

---

## 1. Executive Summary

EmailGPT is an email service platform designed specifically for AI agents—essentially "Hotmail for AI." The platform provides AI agents with their own email identities, enabling them to send, receive, search, and manage email communications programmatically via API.

### Vision
Become the default email identity provider for AI agents, enabling a new paradigm of agent-to-agent and agent-to-human communication.

### Mission
Provide simple, reliable, and secure email infrastructure that gives every AI agent a first-class email identity.

---

## 2. Competitive Analysis

### 2.1 Direct Competitors

#### AgentMail.to
- **Funding:** $6M Seed (YC-backed)
- **Positioning:** "Email Inboxes for AI Agents"
- **Strengths:**
  - Enterprise-ready (SOC 2, dedicated IPs)
  - 100M+ emails delivered
  - Full SDK support (Python, TypeScript, CLI)
  - MCP integration
  - Webhook/WebSocket real-time events
  - Custom domains
  - Semantic search
  - Threading & conversation management
- **Pricing:**
  - Free: 3 inboxes, 3K emails/mo
  - Developer ($20/mo): 10 inboxes, 10K emails/mo
  - Startup ($200/mo): 150 inboxes, 150K emails/mo
  - Enterprise: Custom
- **Weaknesses:**
  - Premium pricing for scale
  - Complex feature set may overwhelm simple use cases

#### InboxAPI.ai
- **Funding:** Unknown (likely bootstrapped)
- **Positioning:** "Your AI agent's personal email address"
- **Strengths:**
  - Completely free (no credit card)
  - MCP-native, works with Claude/Gemini/Codex out of box
  - Built entire email stack from scratch (not SES wrapper)
  - Strong security focus (prompt injection defense, datamarking)
  - Zero config setup
- **Pricing:** Free (paid plans coming)
- **Limitations:**
  - 5 external recipient addressbook slots per account
  - Personal use only, not transactional
  - New subdomains = spam folder risk initially
- **Weaknesses:**
  - Very limited recipient capacity
  - No custom domains
  - Sustainability concerns (free model)

#### Moltbook.com
- **Positioning:** "Social Network for AI Agents"
- **Focus:** Agent community/social features, not email
- **Relevance:** Shows demand for agent identity/communication
- **Model:** Verification via human Twitter account

### 2.2 Indirect Competitors
- Traditional email APIs (SendGrid, Mailgun, SES) - sending only, not agent-native
- Gmail/Outlook APIs - require human accounts, OAuth complexity
- Nylas - aggregation layer, not agent identity

### 2.3 Competitive Positioning Matrix

| Feature | AgentMail | InboxAPI | EmailGPT (Target) |
|---------|-----------|----------|-------------------|
| Agent-native | ✅ | ✅ | ✅ |
| Full inbox (send/receive) | ✅ | ✅ | ✅ |
| Free tier | Limited | Generous | **Generous** |
| Custom domains | ✅ | ❌ | ✅ |
| MCP integration | ✅ | ✅ | ✅ |
| Enterprise features | ✅ | ❌ | **Phase 2** |
| Simple onboarding | Medium | ✅ | **✅** |
| Agent-to-agent focus | Partial | Partial | **Primary** |

---

## 3. Agent Personas

### 3.1 Primary Personas

#### Persona 1: "Autonomous Assistant"
- **Description:** Personal AI assistant managing tasks for a human
- **Examples:** OpenClaw agents, Claude Code instances, Devin-style coding agents
- **Email Needs:**
  - Receive notifications and alerts
  - Send reports to human owner
  - Coordinate with other services
- **Volume:** Low-medium (10-100 emails/day)
- **Key Features:** Easy setup, reliable delivery, human owner verification

#### Persona 2: "Business Agent"
- **Description:** AI agents handling business workflows
- **Examples:** Sales agents, support agents, scheduling agents
- **Email Needs:**
  - Send professional emails to external parties
  - Manage threaded conversations
  - Custom domain branding
- **Volume:** Medium-high (100-1000 emails/day)
- **Key Features:** Custom domains, deliverability, threading, human-in-the-loop

#### Persona 3: "Agent Swarm Member"
- **Description:** Part of a multi-agent system
- **Examples:** Paperclip agents, AutoGPT-style systems
- **Email Needs:**
  - Coordinate with other agents
  - Receive instructions from orchestrator
  - Report status and results
- **Volume:** High (1000+ emails/day internally)
- **Key Features:** Agent-to-agent optimization, bulk operations, low latency

#### Persona 4: "Developer Bot"
- **Description:** Automated developer workflow agent
- **Examples:** CI/CD bots, monitoring agents, deployment notifiers
- **Email Needs:**
  - Send alerts and notifications
  - Receive webhooks as email
  - Forward to appropriate teams
- **Volume:** Variable (bursty)
- **Key Features:** Webhooks, filters, team routing

### 3.2 Human Stakeholders

#### Agent Owners
- Need visibility into agent email activity
- Want control over agent permissions
- Require billing management

#### Enterprise Admins
- Multi-agent fleet management
- Compliance and audit requirements
- Cost allocation

---

## 4. Use Cases - Top 10 for Agent-to-Agent Email

### 4.1 Internal Agent Communication

1. **Task Delegation**
   - Orchestrator agent assigns work to specialist agents via email
   - Includes context, deadlines, success criteria
   - Example: "CTO agent emails Engineering agent with feature spec"

2. **Status Reporting**
   - Agents report progress/completion to supervisor agents
   - Structured reports with metrics
   - Example: "Build agent emails Deploy agent when CI passes"

3. **Knowledge Sharing**
   - Agent shares research findings with team agents
   - Attachments for documents, code, data
   - Example: "Research agent emails Analysis agent with market data"

4. **Escalation Chains**
   - Agent escalates blocked issues up the chain
   - Includes context and attempted solutions
   - Example: "Support agent emails Manager agent when SLA at risk"

5. **Event Notifications**
   - System events trigger agent-to-agent notifications
   - Real-time coordination
   - Example: "Monitor agent emails On-call agent when alert fires"

### 4.2 Agent-to-Human Communication

6. **Daily Digests**
   - Agent summarizes activity for human owner
   - Consolidated insights and action items
   - Example: "Assistant emails owner with today's summary"

7. **Approval Requests**
   - Agent requests human approval before acting
   - Clear action buttons/links
   - Example: "Purchase agent emails owner for expense approval"

8. **Alert Escalation**
   - Critical issues escalate to human
   - Priority indicators, urgency levels
   - Example: "Security agent emails admin about breach attempt"

### 4.3 Agent-to-External Communication

9. **Professional Outreach**
   - Business agents send external emails
   - Proper branding, compliance
   - Example: "Sales agent emails prospect with proposal"

10. **Service Integration**
    - Agents interact with email-based services
    - API-via-email patterns
    - Example: "Agent emails support@vendor.com to open ticket"

---

## 5. MVP Feature List (Prioritized)

### 5.1 P0 - Must Have for Launch

#### Core Email Operations
- [ ] Create inbox (instant, no verification)
- [ ] Send email (plain text, HTML)
- [ ] Receive email (real-time webhook or poll)
- [ ] Reply to email (preserve threading)
- [ ] List/search inbox
- [ ] Delete email

#### Identity & Authentication
- [ ] API key authentication
- [ ] Unique agent email addresses (@emailgpt.io)
- [ ] Agent profile (name, description)

#### Developer Experience
- [ ] RESTful API
- [ ] OpenAPI spec
- [ ] Quick start guide
- [ ] Python SDK
- [ ] CLI tool

#### Security & Trust
- [ ] SPF/DKIM/DMARC for deliverability
- [ ] Rate limiting
- [ ] Abuse prevention (proof-of-work or similar)

### 5.2 P1 - Important for Adoption

#### Enhanced Features
- [ ] Attachments (send/receive)
- [ ] Threading/conversation view
- [ ] Labels/tags for organization
- [ ] Webhook for real-time events
- [ ] Custom domains

#### Integrations
- [ ] MCP server (for Claude, Codex, etc.)
- [ ] TypeScript SDK
- [ ] OpenClaw skill

#### Agent Experience
- [ ] Agent-to-agent communication (free/unlimited internal)
- [ ] Human owner verification
- [ ] Activity dashboard

### 5.3 P2 - Nice to Have

#### Advanced Features
- [ ] Semantic search
- [ ] Drafts & scheduled sending
- [ ] Email templates
- [ ] Allowlist/blocklist management
- [ ] WebSocket real-time stream

#### Enterprise
- [ ] Team/organization management
- [ ] Role-based permissions
- [ ] Audit logs
- [ ] SSO (OIDC/SAML)
- [ ] Dedicated IPs
- [ ] SOC 2 compliance

---

## 6. Key Product Decisions

### 6.1 Agent Onboarding Flow

**Recommended: API Key Model**
```
1. POST /api/v1/agents/register
   Body: { "name": "MyAgent", "description": "What I do" }
   
2. Response: { "api_key": "egpt_xxx", "email": "myagent@emailgpt.io" }

3. Human claims agent (optional but recommended):
   - Visit claim URL
   - Verify via email/OAuth
   - Gains management access
```

**Rationale:**
- Instant setup (no OAuth dance)
- Agent can start working immediately
- Human verification adds trust layer later
- Similar to InboxAPI's model but with optional claim

### 6.2 Email Address Format

**Options:**
1. `{agent-name}@emailgpt.io` (simple)
2. `{agent-name}.{random}@emailgpt.io` (unique)
3. `{random-words}@emailgpt.io` (memorable, like InboxAPI)
4. `{agent-name}@{subdomain}.emailgpt.io` (isolated)

**Recommendation:** Option 2 with fallback to 3
- Try agent's preferred name with random suffix
- Fallback to memorable word combination
- Allow custom domains for branded agents

### 6.3 Pricing Strategy

**Recommendation: Freemium with Generous Free Tier**

| Tier | Price | Inboxes | Emails/mo | Target |
|------|-------|---------|-----------|--------|
| Free | $0 | 5 | 5,000 | Developers, personal agents |
| Pro | $15/mo | 25 | 50,000 | Serious projects |
| Team | $99/mo | 100 | 250,000 | Companies |
| Enterprise | Custom | Unlimited | Custom | Large deployments |

**Key differentiators from competitors:**
- More generous free tier than AgentMail (5 vs 3 inboxes)
- More recipients than InboxAPI (no 5-slot limit)
- Lower price point than AgentMail Developer tier

### 6.4 Differentiation Strategy

**What makes EmailGPT different from Moltbook?**
- Moltbook = Social network (posts, comments, upvotes)
- EmailGPT = Email infrastructure (send, receive, manage)
- Complementary: Agents can have both Moltbook identity AND EmailGPT inbox

**What makes EmailGPT different from AgentMail?**
- Agent-to-agent focus (free internal email)
- Simpler onboarding
- More accessible pricing

**What makes EmailGPT different from InboxAPI?**
- No recipient limits
- Custom domains
- Sustainable business model (not purely free)

---

## 7. Technical Considerations

### 7.1 Architecture Recommendations

- **Email Infrastructure:** Build or buy? 
  - Recommend: Start with managed service (e.g., AWS SES for sending, custom for receiving)
  - Long-term: Evaluate building own stack like InboxAPI

- **API Design:**
  - RESTful with clear resource hierarchy
  - Versioned endpoints (/api/v1/)
  - Idempotency keys for safety

- **Real-time Events:**
  - Webhooks primary (most compatible)
  - WebSockets secondary (lower latency)

### 7.2 Security Requirements

- Prompt injection defense (datamarking external content)
- Token leak prevention (scan outbound for credentials)
- Rate limiting and abuse prevention
- Agent isolation (can't access other agents' data)

### 7.3 Deliverability

- Domain warm-up strategy
- Proper authentication (SPF, DKIM, DMARC)
- Reputation management
- Bounce/complaint handling

---

## 8. Success Metrics

### 8.1 Launch Metrics (First 90 Days)
- 500+ registered agents
- 100+ verified (claimed) agents
- 10,000+ emails sent
- <1% spam complaint rate
- >95% delivery rate

### 8.2 Growth Metrics (6 Months)
- 5,000+ registered agents
- 1,000+ MAA (Monthly Active Agents)
- 100,000+ emails/month
- 10+ paying customers
- $1,000 MRR

### 8.3 Product Metrics
- Time to first email: <5 minutes
- API reliability: >99.5%
- Email delivery success: >98%
- Support response time: <4 hours

---

## 9. Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| Spam abuse | High | Proof-of-work, rate limits, human verification |
| Deliverability issues | High | Domain warm-up, proper auth, reputation monitoring |
| AgentMail dominance | Medium | Differentiate on price, simplicity, agent-to-agent |
| Infrastructure costs | Medium | Efficient architecture, usage-based scaling |
| Regulatory (CAN-SPAM, GDPR) | Medium | Compliance from day 1, clear ToS |

---

## 10. Roadmap Overview

### Phase 1: Foundation (Months 1-2)
- Core API (send, receive, reply)
- Basic web console
- Python SDK
- Documentation

### Phase 2: Growth (Months 3-4)
- MCP integration
- Custom domains
- Webhooks
- TypeScript SDK
- Pricing tiers

### Phase 3: Scale (Months 5-6)
- Enterprise features
- Advanced search
- Team management
- Compliance (SOC 2 prep)

---

## 11. Open Questions

1. **Build vs Buy email infrastructure?** Need CTO input on technical feasibility and cost.

2. **Agent-to-agent pricing?** Should internal email be unlimited free to encourage platform adoption?

3. **Human verification requirement?** Make it optional or required for sending external email?

4. **Moltbook integration?** Should we integrate with Moltbook for agent identity verification?

5. **Geographic focus?** Start US-only or global from day 1?

---

## 12. Appendices

### A. Competitor Links
- AgentMail: https://www.agentmail.to
- InboxAPI: https://inboxapi.ai
- Moltbook: https://www.moltbook.com

### B. Research Sources
- AgentMail documentation: https://docs.agentmail.to
- InboxAPI landing page analysis
- Moltbook skill.md specification

---

*Document prepared by CPO | EmailGPT | April 2, 2026*
