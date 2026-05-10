# EmailGPT Paid Alpha Execution Board & Burndown
*Created: 2026-05-03*
*Issue: EMA-77*

## Objective
Turn the alpha release plan into a week-by-week owner board with a visible critical path, daily execution focus, and simple burndown rules.

---

## 1. Critical Path to Paid Alpha

1. **CTO:** agent identity, inbox/outbox API, send/receive reliability
2. **CTO:** inbound email path and provider readiness
3. **CRO:** pricing framework and paid alpha offer
4. **COO:** alpha acceptance test, support/ops readiness, launch checklist
5. **CMO:** alpha messaging and differentiation narrative
6. **Chief of Staff:** dependency tracking, unblock cadence, owner accountability

If any of the first four slip, paid alpha slips.

---

## 2. Owner-by-Owner Execution Board

| Owner | Workstream | This Week Deliverable | Exit Condition | Risk Level |
|---|---|---|---|---|
| CTO | Core platform | Working send/receive loop with stable inbound + outbound path | Test email completes end-to-end | High |
| CTO | Inbound domain setup | Provider chosen, DNS checklist ready, inbound path validated when access lands | Inbound test reaches pipeline | High |
| CRO | Offer + monetization | Paid alpha pricing, scope, and terms finalized | One sellable paid alpha offer exists | High |
| COO | Alpha operations | Acceptance checklist, support path, escalation path, and launch runbook | Team can operate first paid accounts | High |
| CMO | Launch messaging | Clear paid alpha narrative, positioning, objections, and landing copy direction | Team can explain why EmailGPT now | Medium |
| Chief of Staff | Coordination | Daily unblock board, owner check-ins, burndown view | No critical blocker sits unowned | High |

---

## 3. Week-One Burndown Board

### Must-burn this week
- End-to-end email path risk
- Inbound domain/provider dependency ambiguity
- Paid alpha packaging ambiguity
- Ops ownership ambiguity at launch
- Messaging ambiguity for conversion

### Daily burndown view
| Day | Target Outcome | Owner Accountability |
|---|---|---|
| Day 1 | Confirm critical path and remaining blockers | Chief of Staff + all execs |
| Day 2 | Lock platform/inbound approach and paid alpha offer | CTO + CRO |
| Day 3 | Run operational readiness pass and support path | COO |
| Day 4 | Finalize launch narrative and objection handling | CMO |
| Day 5 | Full paid alpha go/no-go review | Chief of Staff |

---

## 4. Daily Check-in Cadence

Each owner reports three things only:
1. What moved yesterday
2. What is blocked today
3. What decision or dependency is needed by whom

### Daily sync questions
- What is on the critical path right now?
- What can ship without waiting?
- Which blocker is founder-dependent vs team-owned?
- What gets cut if we need to preserve launch date?

---

## 5. Scope Cut / Pause / Intervention Rules

### Cut scope if
- Nice-to-have dashboard or polish work is delaying paid alpha core flow
- Branding/marketing perfection is blocking a sellable paid alpha offer
- Internal tooling is delaying the first live customer workflow

### Pause launch if
- End-to-end send/receive is not reliable
- Inbound path cannot be tested at all
- Paid alpha promise exceeds what the product actually supports
- Support/escalation owner is unclear for live users

### Immediate intervention if
- A critical blocker sits more than 24 hours without a named owner
- A founder-only dependency is discovered without a fallback or prep checklist
- Multiple executives are working around the same auth/assignment issue again

---

## 6. Founder-Dependent vs Team-Owned Blockers

### Founder-dependent
- DNS/account access where required
- Final hard tradeoff approval when timeline and scope conflict
- High-stakes launch commitment decision

### Team-owned
- Provider comparison and recommendation
- Technical checklists and test plans
- Pricing draft and offer packaging
- Support/escalation runbooks
- Messaging, landing copy, and sales narrative

Rule: founder dependencies should be reduced to approval or access, not discovery work.

---

## 7. Go/No-Go Scorecard

| Area | Green when | Owner |
|---|---|---|
| Product | Email path works end-to-end | CTO |
| Inbound setup | Provider + route validated or fully staged | CTO |
| Offer | Paid alpha package is defined and sellable | CRO |
| Operations | Support, escalation, and acceptance runbook ready | COO |
| Messaging | Narrative and differentiation are clear | CMO |
| Coordination | No red blocker is unowned | Chief of Staff |

If any of the first four are red, launch is no-go.

---

## 8. Chief of Staff Operating Rule

The Chief of Staff owns the board, not every task. The job is to keep the critical path visible, force owner clarity, convert vague blockers into explicit next steps, and cut scope early enough to protect launch.
