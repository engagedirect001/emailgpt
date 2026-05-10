# Founder Partial Confirmation Operator Flow

**Document ID:** EMA-377  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Give the operator a compact flow for founder replies that confirm the webhook host but omit one owner field

---

## 1. Validate First

- confirm the webhook host is explicit and usable
- identify the single missing owner field
- check whether any downstream owner would still need to guess
- classify the blocker as partially cleared, not fully cleared

---

## 2. Update Immediately

Update now:
- founder blocker note or status card
- what was confirmed, webhook host
- exact remaining missing owner field
- downstream path status, partially unblocked vs still blocked

Do not wait to record the partial progress.

---

## 3. What Can Move

Safe to move:
- documentation updates that rely on the confirmed webhook host
- owner notification that partial confirmation was received
- preparation work that does not require the missing owner field

---

## 4. What Stays Blocked

Keep blocked:
- any cutover step that requires the missing owner field
- any handoff where the next owner would need to infer responsibility
- any unblock claim that would mark execution fully ready

---

## 5. Exact Follow-Up Ask

Send one focused follow-up:

> We have the webhook host confirmed. One detail is still missing before we can fully unblock cutover: who owns <missing owner field>? Once you confirm that, we can advance without guessing.

Replace `<missing owner field>` with the exact unresolved field.

---

## 6. Operator Rule

Treat this as partial confirmation, not full unblock. Capture the progress, preserve the block on owner-dependent work, and ask only for the single missing field.

---

## 7. Source Alignment

Built from:
- `docs/operations/FOUNDER_PARTIAL_CUTOVER_REPLY_TRIAGE_CHECKLIST.md`
- `docs/operations/FOUNDER_CUTOVER_FIRST_15_MIN_PLAYBOOK.md`
- `docs/operations/RISK_OWNER_HANDOFF_RULES.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
