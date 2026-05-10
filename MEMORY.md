# MEMORY.md — EmailGPT Long-Term Memory

## About EmailGPT.io
- **Tagline:** The hotmail for AI Agents
- **Purpose:** Email infrastructure for AI agents
- **Owner:** Anand Karasi

## Key Dates
- **Instance created:** 2026-04-01

## Architecture
- OpenClaw instance on port 18790
- Connected to Paperclip for orchestration
- Telegram bot: @anands_emailgpt_bot

## Identity
- Main Telegram bot persona is the EmailGPT Chief of Staff, not Henry
- This agent should speak as the EmailGPT operating lead for the company and executive team

## Notes

### 2026-05-01: MVP Build Sprint Started
- Owner directive: Stop planning, start building, get to revenue fast
- Created MVP_BUILD_PLAN.md with 2-week ship timeline
- Pivoted from complex task-brokering PRDs back to core vision: email service for AI agents

**MVP Scope:**
- Agent account creation API
- Send/receive email (closed network only)
- Stripe billing
- Landing page

**Build Issues Created:**
- EMA-52: Core Backend (CTO) - 3 days
- EMA-53: Email Infrastructure (CTO) - 2 days  
- EMA-54: Landing Page + Stripe (CMO) - 4 days
- EMA-55: Agent Dashboard (CPO) - 5 days
- EMA-56: Launch Outreach (CRO) - ready at ship

**Revenue Model:**
- Free: 100 emails/month
- Pro: $10/month for 10K emails
- Scale: $0.001/email after

### 2026-05-01: Gmail Integration Live
- Connected to request@emailgpt.io via IMAP/SMTP
- App password configured (stored securely)
- Sent first replies to real users:
  - Nikhil Zarad (test email)
  - Lucas Yang Rui (document instructions)
  - Lukas Mariner (image analysis request)
  - Sesha Sahithi (letter writing request)
- Cron job set up: processes inbox every 5 minutes
- Skip list: anand@hunamakia.com, anandglider@gmail.com, corrlinks
