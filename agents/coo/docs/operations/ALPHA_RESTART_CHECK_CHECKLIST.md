# Alpha Restart-Check Checklist

**Document ID:** EMA-287  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give the operator a fast post-outage validation checklist for inbound, quoting, and support paths

---

## 1. Operating Rule

Run this checklist after any gateway outage, restart loop, or customer-impacting degradation before declaring the system stable.

This is a minutes-level validation pass, not a full investigation.

---

## 2. Service Health Check

- [ ] gateway is back and reachable
- [ ] core service path is responding without obvious error
- [ ] no immediate repeat restart or crash pattern is visible
- [ ] one basic end-to-end path is confirmed working

If any item fails, do not declare recovery.

---

## 3. Agent Connectivity Check

- [ ] primary agent path appears live
- [ ] no obvious agent connection failures are blocking active work
- [ ] any paired-node or device dependency needed for current alpha work is reachable
- [ ] critical operator path is usable right now

If connectivity is partial, note exactly what still works versus what is degraded.

---

## 4. Inbound Path Sanity Check

- [ ] new inbound requests still have one clear landing path
- [ ] no request queue appears silently stuck
- [ ] intake owner can still see and act on new work
- [ ] no customer handoff is blocked by restart fallout

If inbound is degraded, escalate before resuming normal traffic assumptions.

---

## 5. Quote Path Sanity Check

- [ ] operator can still review quote-related work
- [ ] no active quoting promise was lost during the outage
- [ ] payment/authorization assumptions for active quotes are still valid
- [ ] any in-flight quote needing customer response still has an owner

If quoting is uncertain, pause new quote commitments until clarified.

---

## 6. Support Path Check

- [ ] support owner can receive and send updates
- [ ] any active customer-impacting incident has a current status owner
- [ ] blocked customers have a next update time if needed
- [ ] no known customer issue is sitting without acknowledgement

If support cannot update customers, treat the incident as still open.

---

## 7. Customer-Impact Review

Review quickly:
- which customers were affected
- whether any deadline or checkpoint slipped
- whether any customer now needs an update
- whether any trust-sensitive or payment-sensitive work is at risk

### Immediate rule
If customer timing, quality, or trust changed, send or prepare an update the same business day.

---

## 8. Go / No-Go Restart Rule

### Go
Resume normal alpha work only if:
- service health is stable,
- inbound path is intact,
- quote path is sane,
- support path is usable,
- no critical customer-impact gap remains unowned.

### No-Go
Stay in incident mode if:
- restart pattern repeats,
- inbound or quote path is unclear,
- active customer impact is still unresolved,
- no owner exists for the remaining degraded path.

---

## 9. Quick Restart Summary Format

**Outage / restart time:**  
**Service health:** Good / Degraded / Unstable  
**Inbound path:** Clear / At risk / Blocked  
**Quote path:** Clear / At risk / Blocked  
**Support path:** Clear / At risk / Blocked  
**Affected customers:**  
**Customer updates needed:** Yes / No  
**Top remaining risk:**  
**Next owner:**  

---

## 10. Source Alignment

Built from:
- `docs/operations/ALPHA_INCIDENT_RESPONSE_RHYTHM.md`
- `docs/operations/ALPHA_LAUNCH_CONTROL_CHECKLIST.md`
- `docs/operations/CUSTOMER_SUPPORT_PLAYBOOK.md`
- existing paid alpha payment and support materials

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
