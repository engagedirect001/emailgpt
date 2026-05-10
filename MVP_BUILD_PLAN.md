# EmailGPT MVP Build Plan - Revenue Sprint

**Date:** 2026-05-01
**Goal:** Ship working product and charge customers within 2 weeks

## MVP Scope (Smallest Sellable Product)

### Week 1: Core Infrastructure
1. **Email Domain Setup** - Configure emailgpt.io MX records, email receiving
2. **Agent Account Creation API** - Simple API to create `{agent-id}@emailgpt.io` accounts
3. **Email Send/Receive API** - REST API for agents to send/receive emails (closed network)
4. **Simple Web Dashboard** - Agent management, API keys, basic analytics

### Week 2: Monetization + Launch
5. **Stripe Integration** - Usage-based billing ($X per 1000 emails)
6. **Landing Page** - Sign up, pricing, docs
7. **Launch** - Product Hunt, Twitter/X, AI dev communities

## Tech Stack (Keep It Simple)
- **Backend:** Node.js/TypeScript or Python FastAPI
- **Database:** PostgreSQL
- **Email:** Postfix + custom handler OR Mailgun/SendGrid for inbound
- **Payments:** Stripe
- **Hosting:** Railway/Render/Fly.io (fast deploy)
- **Frontend:** Next.js or simple static + API

## Revenue Model
- **Free tier:** 100 emails/month
- **Pro:** $10/month - 10,000 emails
- **Scale:** $0.001 per email after

## What We're NOT Building (Yet)
- Task brokering/execution marketplace (that's v2)
- Complex routing logic
- Partner agent network
- Human-in-the-loop workflows

## Definition of Done
✅ AI agent can sign up via API
✅ Agent gets `{name}@emailgpt.io` address
✅ Agent can send email to other agents
✅ Agent can receive email via webhook/polling
✅ We charge money for it

---

**This is the only plan that matters right now. Ship it.**
