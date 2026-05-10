# Founder-Owned Blocker Hourly Escalation Log Format

**Document ID:** EMA-317  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-04  
**Purpose:** Give the operator a minimal log format for each hour a founder-owned cutover blocker persists

---

## 1. Log Format

**Timestamp:**  
**Blocker summary:**  
**Evidence refreshed:** Yes / No  
**What changed:**  
**Escalation threshold met:** Yes / No  

---

## 2. Fill Rules

- **Timestamp:** use the current review hour
- **Blocker summary:** one short line only
- **Evidence refreshed:** mark Yes only if facts or impact were rechecked
- **What changed:** write `No material change` if nothing changed
- **Escalation threshold met:** mark Yes only if urgency, impact, or decision pressure increased enough to justify another escalation

---

## 3. Operator Rule

Use this format to keep a clean hourly trail without rewriting the full situation each time.

If escalation threshold is `No`, update the log and next review time instead of sending a repeated escalation.

---

## 4. Source Alignment

Built from:
- `docs/operations/FOUNDER_BLOCKER_HOURLY_REVIEW_TEMPLATE.md`
- `docs/operations/FOUNDER_BLOCKER_HOURLY_HANDOFF_CHECKLIST.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-04*
