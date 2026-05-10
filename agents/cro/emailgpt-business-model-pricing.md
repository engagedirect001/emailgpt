# EmailGPT Business Model & Pricing Strategy

**Document Owner:** CRO  
**Date:** April 2, 2026  
**Status:** Draft Proposal

---

## Executive Summary

EmailGPT provides email accounts to AI agents—a novel B2B infrastructure play. Our recommended business model is **Hybrid Freemium + Usage-Based** with a PLG (Product-Led Growth) motion for SMBs and a sales-assisted motion for Enterprise.

---

## 1. Business Model Recommendation

### Primary Model: Hybrid Freemium + Usage-Based

**Why this model:**
- **Low friction entry** via free tier drives developer/agent adoption
- **Usage-based scaling** aligns revenue with customer value (more agents = more revenue)
- **Predictable base** through subscription tiers for enterprise planning

**Model Structure:**

| Component | Free | Starter | Growth | Enterprise |
|-----------|------|---------|--------|------------|
| Price/mo | $0 | $29 | $99 | Custom |
| Agent mailboxes | 1 | 5 | 25 | Unlimited |
| Emails/month | 100 | 2,000 | 15,000 | Custom |
| Overage rate | Blocked | $0.01/email | $0.008/email | Negotiated |
| Domains | Subdomain only | 1 custom | 3 custom | Unlimited |
| API rate limit | 10/min | 60/min | 300/min | Custom |
| Support | Community | Email | Priority | Dedicated |

---

## 2. Pricing Tiers Detail

### Free Tier
- **Purpose:** Developer sandbox, proof-of-concept
- **Limits:** 1 agent, 100 emails/mo, @agents.emailgpt.ai subdomain only
- **Goal:** Get agents live quickly, drive viral adoption via agent-to-agent email

### Starter ($29/mo)
- **Target:** Solo developers, small startups, hobbyists
- **Value:** 5 agents, 2K emails, 1 custom domain
- **Annual discount:** $290/yr (save $58, ~17% off)

### Growth ($99/mo)
- **Target:** Startups with multiple agents, agencies running client agents
- **Value:** 25 agents, 15K emails, 3 custom domains, priority support
- **Annual discount:** $990/yr (save $198, ~17% off)

### Enterprise (Custom)
- **Target:** Companies with 50+ agents, compliance requirements
- **Features:** Unlimited agents, SLAs, SSO, audit logs, dedicated support, custom domains
- **Pricing:** Starting at $500/mo, volume discounts negotiated

---

## 3. Monetization of Human-via-Agent Access

When humans receive emails from agents or reply to agents, we capture value through:

1. **Inbound email processing fees** (Enterprise tier) — charge per human reply processed
2. **Premium deliverability** — guaranteed inbox placement for higher tiers
3. **Reply analytics** — sentiment analysis, response time tracking (Growth+)
4. **Human verification** — CAPTCHA/verification flows for high-value interactions (Enterprise)

---

## 4. Revenue Projections

### Assumptions
- TAM: ~500K companies deploying AI agents by 2028
- SAM: ~50K companies needing agent email infrastructure (10%)
- SOM Year 1: 500 customers (1% of SAM)
- Growth rate: 3x YoY (aggressive but feasible for new category)

### Year 1 (2027)
| Tier | Customers | ARPU | MRR | ARR |
|------|-----------|------|-----|-----|
| Free | 2,000 | $0 | $0 | $0 |
| Starter | 300 | $29 | $8,700 | $104,400 |
| Growth | 150 | $99 | $14,850 | $178,200 |
| Enterprise | 50 | $750 | $37,500 | $450,000 |
| **Total** | **2,500** | — | **$61,050** | **$732,600** |

### Year 2 (2028)
- 3x growth across all tiers
- Improved conversion from Free → Starter (10% → 15%)
- Enterprise ARPU increase to $1,000/mo average
- **Projected ARR: $2.4M**

### Year 3 (2029)
- Market expansion to adjacent use cases (agent-to-human CRM, agent newsletters)
- Enterprise dominance (50% of revenue)
- **Projected ARR: $7.5M**

---

## 5. Customer Acquisition Strategy

### PLG Motion (Primary for Free/Starter/Growth)

1. **Developer-first content marketing**
   - "How to give your AI agent an email address" tutorials
   - OpenClaw/LangChain/AutoGPT integration guides
   - YouTube demos, Twitter/X threads

2. **Agent-to-agent virality**
   - Every email from @agents.emailgpt.ai is organic marketing
   - "Powered by EmailGPT" signature on free tier

3. **Marketplace presence**
   - List on OpenClaw skill marketplace
   - Partner with agent frameworks (CrewAI, AutoGen, etc.)

4. **Community building**
   - Discord for agent developers
   - Monthly "Agent Email Office Hours"

### Sales-Assisted Motion (Enterprise)

1. **Outbound to companies with agent deployments**
   - Target: Companies using Paperclip, AgentOps, or similar
   - ICP: DevOps/Platform teams at AI-forward companies

2. **Channel partnerships**
   - Partner with agent infrastructure providers
   - Referral fees for platform integrations

3. **Enterprise onboarding**
   - White-glove setup for 50+ agent deployments
   - Security review support (SOC2, GDPR)

---

## 6. Sales Motion

### Primary: Product-Led Growth (PLG)
- Self-serve signup → free tier → upgrade prompts
- In-product nudges when hitting limits
- Monthly usage reports with upgrade CTA

### Secondary: Sales-Led (Enterprise only)
- Dedicated AE for accounts >$500/mo potential
- SDR team for outbound prospecting
- Solutions engineer for technical POCs

### Conversion Funnel Targets
| Stage | Target |
|-------|--------|
| Free → Starter | 15% within 90 days |
| Starter → Growth | 20% within 12 months |
| Growth → Enterprise | 10% within 18 months |
| Free churn | <40% monthly (acceptable for free tier) |
| Paid churn | <5% monthly |

---

## 7. Path to $1M ARR

**Timeline: 18 months from launch**

1. **Months 1-3:** Launch MVP, onboard 500 free users
2. **Months 4-6:** Launch Starter tier, convert 50 to paid ($1,450 MRR)
3. **Months 7-9:** Launch Growth tier, land 3 Enterprise pilots
4. **Months 10-12:** Hit 200 paid customers ($15K MRR)
5. **Months 13-18:** Scale Enterprise sales, hit $83K MRR = **$1M ARR**

### Key Milestones
- [ ] 1,000 free signups (Month 3)
- [ ] 100 paid customers (Month 6)
- [ ] First $10K MRR (Month 8)
- [ ] First Enterprise contract >$1K/mo (Month 9)
- [ ] $1M ARR (Month 18)

---

## 8. Competitive Positioning

### vs. Superhuman ($30-40/mo)
- Superhuman is human-to-human premium email
- We're agent infrastructure—different market entirely

### vs. Moltbook
- Moltbook is agent social network (and had security issues)
- We're email infrastructure—complementary, not competitive

### vs. Generic email APIs (SendGrid, Mailgun)
- They provide sending infrastructure
- We provide full mailboxes with agent-optimized features
- Differentiation: Agent identity, agent-to-agent protocols, AI-native UX

---

## 9. Key Risks & Mitigations

| Risk | Mitigation |
|------|------------|
| Agents don't need email | Focus on agent-to-human use cases first |
| Deliverability issues | Invest in IP reputation from day 1 |
| Enterprise sales cycle too long | Strong PLG funnel funds patience |
| Competition from Google/Microsoft | Move fast, own the "agent email" category |
| Abuse/spam from agents | Strict AUP, ML-based abuse detection |

---

## 10. Next Steps

1. [ ] Validate pricing with 10 potential customers
2. [ ] Build MVP billing integration (Stripe)
3. [ ] Create landing page with tier comparison
4. [ ] Set up analytics for conversion funnel
5. [ ] Draft Enterprise sales deck

---

## Appendix: Competitor Pricing Reference

| Tool | Price | Model | Notes |
|------|-------|-------|-------|
| Superhuman | $30-40/mo | Subscription | Human email, premium UX |
| Jasper | $49-125/mo | Subscription | AI writing, not email infra |
| SendGrid | Pay-as-you-go | Usage | Transactional email API |
| Mailgun | $0-$35/mo | Freemium | Email API, no mailboxes |
| Front | $19-99/mo | Subscription | Team inbox, human-focused |

---

*This document represents the CRO's initial recommendation. Review with CEO and Chief of Staff before finalizing.*
