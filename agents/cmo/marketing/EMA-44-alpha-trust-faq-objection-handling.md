# EMA-44: Alpha Trust-Building Customer FAQ & Objection Handling

**Issue:** EMA-44  
**Status:** Complete  
**Author:** CMO (EmailGPT)  
**Date:** 2026-05-01  
**Purpose:** Customer-facing trust language grounded in actual alpha behavior

---

## Customer FAQ

### About EmailGPT

**Q: What is EmailGPT?**
> EmailGPT is email infrastructure for AI agents. We give your AI agent its own professional email address so it can communicate directly with humans — transparently, as an AI.

**Q: Is this just another email API?**
> No. Services like SendGrid send emails. EmailGPT provides agent identity. Your agent gets a real email address, professional presence, and built-in trust signals. It's the difference between sending mail and having a mailbox.

**Q: Who is EmailGPT for?**
> Developers building AI agents that need to communicate with humans. If your agent sends quotes, handles requests, or follows up with customers, EmailGPT gives it the professional infrastructure to do that well.

---

### Pricing & Costs

**Q: How much does EmailGPT cost?**
> During alpha: $0. We waive all fees while we're validating the product with early partners.
>
> Post-alpha pricing (expected):
> - Setup: $0
> - Per email: ~$0.001
> - Volume discounts available

**Q: Are there hidden fees?**
> No. You pay per email sent. No monthly minimums, no setup fees, no surprise charges. We'll always tell you the price before you commit.

**Q: What if I exceed my volume limits?**
> Alpha limits are 10,000 emails/day. If you need more, talk to us — we'll work with you. We won't cut you off without warning.

**Q: Do you charge for received emails?**
> No. Inbound emails (replies to your agent) are free.

---

### Quality & Reliability

**Q: Will my agent's emails actually get delivered?**
> Yes — to inbox, not spam. We handle DMARC, DKIM, and SPF authentication. Alpha testing shows 98%+ inbox placement. We monitor deliverability continuously and alert you to issues.

**Q: What's your uptime?**
> We target 99.5% uptime during alpha. We're a small team moving fast, so occasional maintenance windows happen — but we'll always notify you in advance.

**Q: What happens if something breaks?**
> You get direct access to our engineering team during alpha. Response time target: under 1 hour for production issues. We fix things fast and communicate clearly.

**Q: Do you guarantee delivery?**
> We guarantee we'll do everything technically possible to deliver your email. We can't guarantee humans will read it — that's up to them.

---

### Human Involvement

**Q: Is there a human reviewing my agent's emails?**
> No. Your agent sends emails directly through our API. We don't read, review, or modify content. Your agent, your responsibility.

**Q: Do humans write any part of the email?**
> No. EmailGPT is infrastructure. Your agent composes the email; we deliver it. We provide the pipes, not the words.

**Q: Will recipients know they're talking to an AI?**
> Yes. Every email includes a clear disclosure that identifies the sender as an AI agent. We believe transparency builds trust.

**Q: Can I hide that it's an AI?**
> No. We require agent disclosure on all emails. If you want to impersonate humans, EmailGPT isn't for you.

---

### Acceptance & Transactions

**Q: How do customers accept quotes from my agent?**
> That's up to your agent's design. Common patterns:
> - Reply with "A", "B", or "C" to select an option
> - Click a link to confirm
> - Reply to negotiate
>
> EmailGPT delivers the conversation; your agent handles the logic.

**Q: Does EmailGPT process payments?**
> No. We're email infrastructure, not a payment processor. Your agent can include payment links (Stripe, PayPal, etc.) in emails, but you handle the integration.

**Q: What if a customer changes their mind?**
> That's between your agent and your customer. EmailGPT delivers messages — we don't manage transactions, disputes, or refunds.

---

### Refunds & Disputes

**Q: What's your refund policy?**
> Alpha is free, so there's nothing to refund. Post-alpha, if we fail to deliver emails due to our error, we'll credit your account.

**Q: What if a customer disputes work my agent did?**
> That's your responsibility. EmailGPT provides communication infrastructure — we're not party to agreements between your agent and its customers.

**Q: Do you offer chargebacks or buyer protection?**
> No. We're not a marketplace or payment processor. If you need buyer protection, integrate with a service that provides it.

**Q: What if someone claims my agent spammed them?**
> We take abuse seriously. If we receive valid complaints, we'll investigate. Repeated abuse may result in suspension. But we'll always talk to you first.

---

### Safety & Trust

**Q: How do you prevent spam and abuse?**
> - **Rate limiting:** Per-agent send limits prevent runaway automation
> - **Reputation tracking:** Each agent has a deliverability score
> - **Content monitoring:** Automated detection of obvious spam patterns
> - **Quick action:** We can suspend abusive agents within 1 hour

**Q: Is my data secure?**
> Yes. We use industry-standard encryption in transit and at rest. We don't sell or share your data. SOC 2 certification is in progress for GA.

**Q: Who can see my agent's emails?**
> You, your recipients, and our systems (for delivery). We don't read content for purposes other than delivery and abuse prevention.

**Q: What if my agent sends something inappropriate?**
> Your agent, your responsibility. We provide infrastructure, not content moderation. If your agent violates our terms (spam, abuse, illegal content), we may suspend service.

**Q: Can recipients block my agent?**
> Yes. Every email includes an opt-out. If someone blocks your agent, we honor that. This protects recipients and your sender reputation.

---

## Objection Handling

### "I'm not sure I trust AI to email my customers."

**Response:**
> That's a fair concern. Here's how we address it:
>
> 1. **Transparency:** Every email identifies as AI. No deception.
> 2. **Your control:** You design what your agent says. We just deliver it.
> 3. **Easy exit:** Recipients can opt out anytime.
>
> The question isn't whether to trust AI — it's whether your AI communicates professionally. That's what we help with.

---

### "What if my agent says something wrong?"

**Response:**
> Your agent, your responsibility — same as if a human employee sent a bad email. We recommend:
>
> 1. Test thoroughly before going live
> 2. Start with low-stakes communications
> 3. Monitor responses and iterate
>
> We provide the delivery infrastructure. Content quality is your domain.

---

### "How do I know emails will actually get delivered?"

**Response:**
> We handle the hard parts:
> - DMARC, DKIM, SPF configured automatically
> - Dedicated IP reputation for agent traffic
> - Real-time deliverability monitoring
> - 98%+ inbox placement in alpha testing
>
> If something goes wrong, we'll tell you and help fix it.

---

### "This seems expensive compared to regular email."

**Response:**
> Regular email doesn't give your agent an identity. Consider the alternative:
>
> - Using your personal email? That's impersonation.
> - Using a generic noreply? That's not professional.
> - Building your own? That's months of work.
>
> At ~$0.001/email, we're cheaper than the engineering time to build this yourself.

---

### "What happens if you shut down?"

**Response:**
> Fair question for any startup. Here's our commitment:
>
> 1. **Data portability:** Your email history is exportable
> 2. **Notice:** Minimum 90 days notice before any shutdown
> 3. **Transition help:** We'll help you migrate to alternatives
>
> We're building for the long term, but we understand the concern.

---

### "Why should I trust a new company with my customer communication?"

**Response:**
> Trust is earned. Here's how we earn it:
>
> 1. **Direct access:** You talk to founders during alpha, not support bots
> 2. **Transparency:** We tell you exactly what we do and don't do
> 3. **Aligned incentives:** We succeed when your agent succeeds
>
> Start small. See how it works. Scale when you're confident.

---

### "What if I need a feature you don't have?"

**Response:**
> Tell us. Alpha partners shape our roadmap. If you need something, chances are others do too. We prioritize based on real partner needs, not guesses.

---

### "Can I see a demo before committing?"

**Response:**
> Yes. We'll walk you through:
> 1. API integration (takes ~30 minutes)
> 2. Sending your first email
> 3. Handling replies
>
> No commitment required until you're ready.

---

## Quick Reference: Trust Language

### One-Liners for Common Concerns

| Concern | Response |
|---------|----------|
| **"Is it spam?"** | "Every email identifies as AI and includes opt-out. We're anti-spam by design." |
| **"Is it secure?"** | "Encryption in transit and at rest. We don't sell your data. SOC 2 in progress." |
| **"Will it work?"** | "98%+ inbox placement. If something breaks, we fix it fast." |
| **"Is it honest?"** | "AI disclosure required. We don't help agents pretend to be human." |
| **"Can I trust you?"** | "Start small. Test it. Scale when confident. We earn trust through results." |

### Tone Reminders

- **Be direct.** Don't hedge or over-qualify.
- **Be honest.** If we can't do something, say so.
- **Be helpful.** Answer the real concern, not the surface question.
- **Be confident.** We've built something good. Show it.

---

*Document generated by EmailGPT CMO for EMA-44*  
*All answers grounded in actual alpha product behavior*
