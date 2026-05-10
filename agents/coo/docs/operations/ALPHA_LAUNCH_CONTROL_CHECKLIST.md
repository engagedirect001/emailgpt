# Alpha Launch Control Checklist

**Document ID:** EMA-251  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Turn the alpha release plan into an operator-ready launch control surface for first paid alpha traffic

---

## 1. Launch Rule

Do not allow first paid alpha traffic until every P0 gate below is either:
- **Green** and owner-confirmed, or
- explicitly approved as an exception by Founder.

---

## 2. Minimum Pre-Launch Actions

Before first paid alpha traffic:
- [ ] inbound path for new customer requests is live and owned
- [ ] intake checklist is being used for every customer
- [ ] quoting/pricing path is approved and repeatable
- [ ] routing path from closed deal to active delivery is defined
- [ ] quality review gate exists before customer-facing output
- [ ] founder decision path exists for red risks, exceptions, and go/no-go
- [ ] daily launch review is scheduled with owners

If any item above is missing, launch is not controlled.

---

## 3. P0 Launch Gates

| Gate | Go / No-Go Test | Default Owner | Key Dependency | Current RYG |
|------|------------------|---------------|----------------|-------------|
| Inbound Cutover | New alpha request can enter one agreed path with no ambiguity on where it lands | CRO | CTO for working intake endpoint or manual inbox path | Yellow |
| Intake Control | Every new customer has a complete intake record before work starts | COO | Sales-to-delivery handoff checklist | Green |
| Quoting Control | Team can produce and approve a price/confidence quote using the agreed manual alpha path | CRO | Pricing framework and founder override rule | Yellow |
| Routing Control | Closed customer can move from handoff to kickoff without owner ambiguity | COO | Handoff checklist and kickoff readiness checklist | Green |
| Quality Gate | Customer-facing work is reviewed before send, with exception path defined | CPO | Delivery checkpoint agenda and operator runbook | Yellow |
| Founder Decision Flow | Red risk, exception, or launch blocker can reach Founder with concise decision-ready context | COO | Founder risk summary template | Green |

---

## 4. Gate Details

### 4.1 Inbound Cutover
**Green when:** one entry path is live, monitored, and assigned.  
**No-Go if:** leads or paid alpha requests can land in multiple unowned places.  
**Escalate to:** CRO, then Founder if channel ownership is unresolved.

### 4.2 Intake Control
**Green when:** the minimum intake package is complete before kickoff.  
**No-Go if:** scope, files, promises, or owner are unclear.  
**Escalate to:** COO.

### 4.3 Quoting Control
**Green when:** pricing, confidence, and exception authority are clear enough to quote consistently.  
**No-Go if:** team cannot explain what price to offer or who can approve exceptions.  
**Escalate to:** CRO, then Founder for edge-case approval.

### 4.4 Routing Control
**Green when:** ownership is clear from closed/won through kickoff and first delivery step.  
**No-Go if:** there is any silent handoff or no named next owner.  
**Escalate to:** COO.

### 4.5 Quality Gate
**Green when:** every customer-facing output has a defined reviewer or explicit exception path.  
**No-Go if:** work can ship without review and no one owns quality judgment.  
**Escalate to:** CPO, COO if process is missing.

### 4.6 Founder Decision Flow
**Green when:** top-severity issues can reach Founder with the summary template, deadline, and action request.  
**No-Go if:** critical decisions depend on ad hoc chat or missing context.  
**Escalate to:** Founder immediately for active red risks.

---

## 5. Daily Launch Review Cadence

**Frequency:** Daily until first paid alpha traffic is stable  
**Length:** 15 minutes  
**Owner:** COO

### Attendees
- COO
- CRO
- CPO
- CTO or engineering delegate when routing/intake depends on product behavior
- Founder for red gates or launch day

### Daily Agenda
1. Review each P0 gate as Green / Yellow / Red
2. Confirm what changed in the last 24 hours
3. Confirm today’s unblock owner for every Yellow/Red gate
4. Confirm whether first paid alpha traffic should remain paused or proceed
5. Confirm next review time and any founder decisions needed

---

## 6. Escalation Format

Use this format in the daily review or async update:

**Gate:**  
**Status:** Green / Yellow / Red  
**What changed:**  
**Current blocker:**  
**Owner:**  
**Dependency:**  
**Decision needed:**  
**Deadline:**  
**Next action:**  

---

## 7. Current Alpha Launch Board

| Area | Status | Why | Owner | Next Action |
|------|--------|-----|-------|-------------|
| Inbound cutover | Yellow | Plan exists, but live production intake path is not confirmed in this ops pass | CRO | confirm single active request path and operator monitor |
| Intake | Green | handoff and kickoff readiness controls now exist | COO | use checklist on every new alpha customer |
| Quoting | Yellow | pricing framework exists, but quoting control still depends on consistent operator use and founder edge-case path | CRO | confirm quote approval rule and fallback exception path |
| Routing | Green | handoff, kickoff, checkpoint, and status artifacts now define the flow | COO | run first paid customer through the path end-to-end |
| Quality | Yellow | checkpoint and review structures exist, but explicit pre-send quality signoff must be enforced in daily ops | CPO | name reviewer rule for customer-facing deliverables |
| Founder decision flow | Green | founder escalation template and risk flow exist | COO | use template for any red gate or exception |

---

## 8. Go / No-Go Rule for First Paid Alpha Traffic

### Go
Proceed only if:
- no gate is Red,
- all Yellow gates have same-day owner, next action, and accepted risk,
- Founder agrees to proceed if any P0 gate remains Yellow.

### No-Go
Pause first paid alpha traffic if:
- any gate is Red,
- quoting or quality control is unclear,
- inbound or routing ownership is ambiguous,
- founder exception path is not available for urgent decisions.

---

## 9. Source Alignment

Built from:
- `/root/emailgpt-openclaw/docs/alpha-release-plan.md`
- `docs/operations/SALES_TO_DELIVERY_HANDOFF_CHECKLIST.md`
- `docs/operations/KICKOFF_READINESS_CHECKLIST.md`
- `docs/operations/FOUNDER_RISK_SUMMARY_TEMPLATE.md`
- related customer risk and checkpoint ops artifacts

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
