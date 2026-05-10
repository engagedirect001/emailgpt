# CTO Compaction Webhook Follow-Up Fallback Flow

**Document ID:** EMA-389  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Give the operator a compact fallback flow if CTO session compaction interrupts webhook-host follow-up

---

## 1. Preserve Current Unblock State

Before ending the run or handoff:
- record what is already confirmed
- record exactly what is still missing
- record whether the blocker is unchanged, partially cleared, or fully cleared
- record which downstream work remains blocked

Do not leave the next run to reconstruct state from memory.

---

## 2. What To Restate Next Run

Restate in one compact block:
- confirmed webhook host or URL
- exact unresolved field or owner
- current blocker status
- next required follow-up ask
- downstream issue still blocked, if any

---

## 3. What Should Never Be Lost

Never lose:
- exact confirmed webhook-host detail
- exact missing owner or ownership field
- whether execution can safely advance anything now
- the current next ask
- the identifier of any blocked downstream issue

---

## 4. Fallback Operator Flow

1. update the blocker artifact before context is lost
2. preserve the exact next ask in durable text
3. keep owner-dependent execution blocked if ownership is unresolved
4. next run starts from the durable summary, not from recollection

---

## 5. Operator Rule

If CTO context compaction interrupts the thread, optimize for continuity, not completeness. A short durable state snapshot is more important than another exploratory follow-up.

---

## 6. Source Alignment

Built from:
- `docs/operations/FOUNDER_URL_CONFIRMED_OWNERSHIP_MISSING_ACTION_LADDER.md`
- `docs/operations/FOUNDER_PARTIAL_CONFIRMATION_OPERATOR_FLOW.md`
- `docs/operations/MANUAL_INBOUND_FALLBACK_SOP.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
