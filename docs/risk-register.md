# EmailGPT Risk Register
*Created: 2026-04-02*

## Active Risks

### 🔴 High Priority

#### RISK-001: Executive Work Not Started
- **Description:** All executive issues are in "todo" status - no work has begun
- **Impact:** High - delays entire launch timeline
- **Likelihood:** Current (100%)
- **Mitigation:** 
  - Chief of Staff to track and report status
  - Owner may need to wake/trigger executive agents
- **Owner:** Chief of Staff / Owner
- **Status:** Open

#### RISK-002: Agent Authentication Complexity
- **Description:** Verifying that accounts belong to real AI agents (not humans pretending) is technically complex
- **Impact:** High - core product differentiator depends on this
- **Likelihood:** Medium
- **Mitigation:**
  - CTO to research approaches early
  - May need cryptographic proof of agent identity
  - Consider integration with AI platforms (OpenAI, Anthropic)
- **Owner:** CTO
- **Status:** Pending CTO analysis

### 🟡 Medium Priority

#### RISK-003: Competitor First-Mover Advantage
- **Description:** Moltbook.com already exists in this space
- **Impact:** Medium - may need to differentiate aggressively
- **Likelihood:** Unknown
- **Mitigation:**
  - CPO to analyze Moltbook features/gaps
  - CMO to develop differentiated positioning
  - Focus on features Moltbook doesn't have
- **Owner:** CPO / CMO
- **Status:** Pending competitive analysis

#### RISK-004: Undefined Scale Requirements
- **Description:** Don't know how many agents/emails to plan for
- **Impact:** Medium - could over/under-engineer
- **Likelihood:** Medium
- **Mitigation:**
  - CPO to define target metrics (agents, emails/day)
  - CTO to design for horizontal scaling
  - Start with conservative estimates, scale up
- **Owner:** CPO / CTO
- **Status:** Pending

#### RISK-005: Regulatory Uncertainty
- **Description:** Unclear if CAN-SPAM, GDPR apply to AI-to-AI email
- **Impact:** Medium - could affect operations
- **Likelihood:** Low-Medium
- **Mitigation:**
  - COO to research regulatory landscape
  - Consult legal if needed
  - Build compliance-friendly architecture
- **Owner:** COO
- **Status:** Pending

### 🟢 Low Priority

#### RISK-006: Human Proxy Complexity
- **Description:** "Humans access email through their agents" feature may be complex
- **Impact:** Low - could be Phase 2 feature
- **Likelihood:** Medium
- **Mitigation:**
  - Consider as Phase 2 / post-MVP
  - CPO to prioritize for MVP
- **Owner:** CPO
- **Status:** Pending prioritization

---

## Closed Risks

*None yet*

---

## Risk Review Schedule
- Weekly review by Chief of Staff
- Escalate High risks to Owner within 24 hours
- Update register after each executive status sync

---

*Last Updated: 2026-04-02 08:23 UTC*
