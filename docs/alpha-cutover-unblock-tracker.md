# EmailGPT Alpha Cutover Unblock Tracker & Readiness Board
*Created: 2026-05-03*
*Issue: EMA-98*

## Objective
Create a single operating board for first paid alpha cutover that makes blockers explicit, assigns owners, and shows exactly what must turn green before activation.

---

## 1. Alpha Cutover Unblock Tracker

| Workstream | Current State | Blocker Type | Owner | Next Action | Unblock Condition | Severity |
|---|---|---|---|---|---|---|
| Core send/receive loop | In progress | Technical completion | CTO | Verify stable outbound + inbound message flow end-to-end | Test email completes successfully through the full loop | Critical |
| Inbound domain/provider setup | Partially staged | Founder access + provider setup | CTO + Founder | Apply founder unblock packet and execute provider cutover checklist | Provider configured, DNS live, webhook test received | Critical |
| Paid alpha offer | Must be explicit before activation | Packaging / pricing clarity | CRO | Finalize paid alpha package, scope, and commercial terms | One sellable offer with clear scope exists | Critical |
| Customer activation ops | Needs operating checklist | Process readiness | COO | Finalize activation checklist, escalation path, and launch runbook | Ops can activate first paid customer without dropped handoffs | Critical |
| Launch messaging | Partially prepared | Messaging readiness | CMO | Lock proof-first narrative, objections, and concise landing direction | Team can explain offer credibly without overpromising | High |
| Founder decision handling | Defined, but must be actively used | Escalation discipline | Chief of Staff | Enforce Q0-Q3 queue and route only exception-class asks upward | Founder receives only compact approval/access asks | High |
| Cross-functional coordination | Ongoing | Dependency visibility | Chief of Staff | Run daily unblock review and maintain board status | No critical blocker is unowned or stale beyond 24h | Critical |

---

## 2. Immediate Unblock Sequence

### Step 1: Close founder-dependent inbound blocker
- Use `/docs/founder-inbound-unblock-packet.md`
- Confirm provider choice
- Secure DNS/provider access
- Apply exact provider-issued records
- Execute inbound webhook cutover test

### Step 2: Validate technical readiness
- Confirm email send works
- Confirm inbound webhook receipt works
- Confirm normalized payload reaches processing path
- Confirm attachment metadata and failure fallback work

### Step 3: Lock commercial readiness
- Confirm paid alpha package
- Confirm customer promise does not exceed actual product capability
- Confirm quote/activation handoff is defined

### Step 4: Lock operational readiness
- Confirm support and escalation ownership
- Confirm activation checklist is usable by ops
- Confirm go/no-go review path and evidence owner

---

## 3. Owner-by-Owner Readiness Board

| Owner | Must Be Green Before Cutover | Evidence Required | Red If | Recovery Action |
|---|---|---|---|---|
| CTO | End-to-end message path works | Successful live test from inbound trigger to processed output | Inbound cannot be tested or loop is unstable | Reduce to smallest testable path and rerun cutover checklist |
| CTO | Inbound path staged or live | Provider config, DNS records, webhook route, test result | Founder access missing or provider path ambiguous | Use founder unblock packet and fallback inbox plan |
| CRO | Paid alpha offer finalized | Pricing, scope, promise boundaries | Selling terms are ambiguous | Cut optional scope and simplify offer |
| COO | Activation and support path ready | Checklist, handoff owner, escalation path | First customer activation would rely on memory or ad hoc steps | Freeze launch until runbook exists |
| CMO | Messaging is credible and concrete | Core narrative, objections, landing direction | Claims exceed proof or readiness | Remove unsupported claims and narrow CTA |
| Chief of Staff | No critical blocker lacks owner | Live blocker board with named next action | Any critical blocker is vague, ownerless, or stale | Escalate, reassign, or cut scope same day |
| Founder | Access / approval only | DNS/provider access granted, final go/no-go where needed | Founder is doing discovery work | Convert ask into a one-screen approval/access packet |

---

## 4. Cutover Go/No-Go Board

| Area | Go When | No-Go When | Owner |
|---|---|---|---|
| Product reliability | End-to-end flow passes live test | Test fails or is unverified | CTO |
| Inbound setup | DNS/provider/webhook path verified | Access missing or webhook untested | CTO + Founder |
| Offer integrity | Paid alpha promise matches reality | Sales promise exceeds capability | CRO |
| Ops readiness | Activation + escalation runbook exists | First customer would trigger ad hoc handling | COO |
| Messaging integrity | Positioning is clear and supportable | Marketing claims outpace proof | CMO |
| Coordination | No red blocker is unowned | Critical path confusion exists | Chief of Staff |

If any of the first four are red, paid alpha cutover is no-go.

---

## 5. Blocker Labels to Use

Apply these labels conceptually in the board and status updates:
- **Founder Access**: waiting on DNS/provider access or explicit founder approval
- **Technical Validation**: needs end-to-end test evidence
- **Commercial Clarity**: pricing/scope/promise still ambiguous
- **Operational Readiness**: activation/support/escalation not yet operational
- **Messaging Risk**: narrative or claims outrun proof
- **Coordination Risk**: owner, deadline, or next action unclear

---

## 6. Daily Readiness Review

Each owner reports:
1. What turned greener since yesterday
2. What is still red or yellow
3. What exact unblock is required next

Chief of Staff review questions:
1. What is the single blocker most likely to delay paid alpha cutover?
2. Is that blocker founder-dependent or team-owned?
3. What fallback protects the launch date if the blocker slips?
4. Which work can still move today without waiting?

---

## 7. Fastest Path to Green

1. Use the founder packet to clear inbound DNS/provider access
2. Run inbound cutover test and verify the full pipeline
3. Lock paid alpha offer and promise boundaries
4. Confirm ops activation checklist and escalation ownership
5. Run final go/no-go review against this board

This board is successful when cutover stops feeling like scattered prep work and becomes a short, evidence-backed activation sequence with named owners.