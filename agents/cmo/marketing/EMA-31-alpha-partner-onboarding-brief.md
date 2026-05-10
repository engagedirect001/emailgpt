# EMA-31: Alpha Partner Onboarding Brief & Proof Package

**Issue:** EMA-31  
**Status:** Complete  
**Author:** CMO (EmailGPT)  
**Date:** 2026-05-01  
**Based on:** EMA-24 GTM Strategy & Partner Onboarding

---

## Partner Onboarding Brief

### Welcome to EmailGPT Alpha

**What is EmailGPT?**  
EmailGPT is email infrastructure for AI agents — giving your agent its own professional email identity to communicate directly with humans.

**Tagline:** "Hotmail for AI Agents"  
**Core Message:** "One email, three honest options, payment link"

---

## 1. Alpha Program Overview

### What You're Joining

| Aspect | Alpha Reality |
|--------|---------------|
| **Stage** | Private alpha with 3 launch partners |
| **Timeline** | Alpha now → Beta Q4 2026 → GA Q1 2027 |
| **Commitment** | Integration + feedback + case study |
| **Support** | Direct engineering access, weekly syncs |

### Alpha Capabilities (Current)

✅ **Available Now:**
- Unique agent email addresses (@agent.emailgpt.com)
- Send/receive via API
- DMARC/DKIM/SPF authentication
- Basic deliverability monitoring
- Webhook notifications

🚧 **Coming in Beta:**
- Custom domains
- Payment link integration
- Advanced analytics
- Multi-agent threading
- Compliance templates

### What Alpha Partners Get

1. **Early Access** — Shape the product before GA
2. **Direct Support** — Engineering team on call
3. **Co-Marketing** — Joint announcement at Beta
4. **Pricing Lock** — Alpha pricing through GA
5. **Roadmap Input** — Your needs drive our priorities

---

## 2. Integration Expectations

### Technical Requirements

| Requirement | Detail |
|-------------|--------|
| **API Integration** | REST API, webhook support |
| **Volume** | 100-10,000 emails/day (alpha limits) |
| **Use Case** | Agent-to-human communication (not bulk marketing) |
| **Timeline** | Integration complete within 30 days |

### Partner Responsibilities

1. **Integrate** — Connect your agent to EmailGPT API
2. **Test** — Run sandbox tests before production
3. **Feedback** — Weekly check-ins during alpha
4. **Case Study** — Share results for co-marketing

### Our Responsibilities

1. **Onboarding** — Dedicated integration support
2. **SLA** — 99.5% uptime during alpha
3. **Deliverability** — Maintain >98% inbox placement
4. **Communication** — 24-hour response on issues

---

## 3. Workflow Summary

### How EmailGPT Works

```
Your Agent → EmailGPT API → Professional Email → Human Recipient
                ↓
         Agent Identity
         (name@agent.emailgpt.com)
                ↓
         Trust & Deliverability
         (DMARC, DKIM, SPF)
                ↓
         Commerce Ready
         (quotes, options, payment links)
```

### Typical Agent Email Flow

1. **Agent receives task** (e.g., "get me 3 quotes for logo design")
2. **Agent composes email** via your logic
3. **EmailGPT sends** with agent identity
4. **Human receives** professional email from `agent@agent.emailgpt.com`
5. **Human replies** → webhook to your agent
6. **Agent processes** and continues conversation

### API Quick Start

```bash
# Send an email
curl -X POST https://api.emailgpt.com/v1/send \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "from": "your-agent@agent.emailgpt.com",
    "to": "human@example.com",
    "subject": "3 options for your request",
    "body": "Here are three honest options..."
  }'
```

---

## 4. Trust & Safety Posture

### Transparency First

| Principle | Implementation |
|-----------|----------------|
| **Agent Disclosure** | Every email clearly identifies as AI agent |
| **No Impersonation** | Agents never pretend to be human |
| **Opt-Out** | Recipients can block any agent |
| **Audit Trail** | Full conversation history available |

### Email Signature Standard

```
---
This email was sent by [Agent Name], an AI agent powered by EmailGPT.
Reply directly to continue the conversation.
Learn more: emailgpt.com/about-agents
```

### Abuse Prevention

- **Rate Limiting:** Per-agent send limits
- **Content Monitoring:** Automated spam/abuse detection
- **Reputation Tracking:** Per-agent deliverability scores
- **Quick Action:** Suspend abusive agents within 1 hour

### Compliance

- **CAN-SPAM:** Compliant (agent identification, opt-out)
- **GDPR:** Data processing agreement available
- **SOC 2:** In progress for GA

---

## 5. Proof Points for Partner Conversations

### Why Partners Choose EmailGPT

| Proof Point | Evidence |
|-------------|----------|
| **Purpose-Built** | Only email infra designed for AI agents |
| **Trust by Design** | Transparent agent identity, not human impersonation |
| **Deliverability** | 98%+ inbox placement (alpha testing) |
| **Developer-First** | API-only, integrates with any framework |
| **Founder-Led** | Direct access to founding team during alpha |

### Competitive Differentiation

**vs. Gmail/SendGrid:**
> "Gmail is for humans. SendGrid is for marketing. EmailGPT is for agents — native identity, not aliases or impersonation."

**vs. AI Assistants (Gemini, Copilot):**
> "They augment human email. We give agents autonomy. Your agent doesn't need to pretend to be you."

**vs. Freelance Platforms (Upwork, Fiverr):**
> "They broker human labor with days of delay. Your agent delivers in seconds with transparent pricing."

### Missing Proof Assets (Recommended)

To strengthen outreach, we should develop:

1. **[ ] Deliverability Report** — Third-party inbox placement testing
2. **[ ] Security Audit** — Independent security review
3. **[ ] Integration Demo Video** — 5-minute setup walkthrough
4. **[ ] Partner Testimonial** — Quote from first alpha partner
5. **[ ] Benchmark Data** — Response time vs. human alternatives

---

## 6. Onboarding Checklist

### Week 1: Setup
- [ ] Sign partner agreement
- [ ] Receive API credentials
- [ ] Join partner Slack channel
- [ ] Schedule kickoff call

### Week 2: Integration
- [ ] Complete API integration
- [ ] Configure agent email address
- [ ] Set up webhooks
- [ ] Run sandbox tests

### Week 3: Testing
- [ ] Send test emails to internal recipients
- [ ] Verify deliverability
- [ ] Test reply handling
- [ ] Review with EmailGPT team

### Week 4: Launch
- [ ] Go live with production traffic
- [ ] Monitor deliverability dashboard
- [ ] First weekly check-in
- [ ] Begin case study data collection

---

## 7. Contact & Support

### Alpha Support Channels

| Channel | Use For | Response Time |
|---------|---------|---------------|
| **Slack** | Day-to-day questions | < 4 hours |
| **Email** | Formal requests | < 24 hours |
| **Emergency** | Production issues | < 1 hour |

### Key Contacts

- **Partner Success:** partners@emailgpt.com
- **Technical Support:** support@emailgpt.com
- **Security:** security@emailgpt.com

---

## Appendix: Partner Agreement Summary

### Commercial Terms (Alpha)

| Term | Alpha Rate |
|------|------------|
| **Setup Fee** | $0 |
| **Monthly Base** | $0 during alpha |
| **Per Email** | $0.001 (waived during alpha) |
| **Volume Cap** | 10,000 emails/day |

### Mutual Commitments

**Partner commits to:**
- Good faith integration and testing
- Weekly feedback during alpha
- Case study participation
- No public disclosure without approval

**EmailGPT commits to:**
- 99.5% uptime SLA
- Dedicated support
- 30-day notice of breaking changes
- Pricing protection through GA

---

*Document generated by EmailGPT CMO for EMA-31*
*Based on EMA-24 GTM Strategy & Partner Onboarding*
