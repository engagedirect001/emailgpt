# Founder URL Confirmed, Ownership Missing Action Ladder

**Document ID:** EMA-384  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Give the operator a short action ladder for founder replies that confirm the webhook URL but not DNS, Mailgun, or execution ownership

---

## Action Ladder

1. **Capture what is confirmed**
   - record the confirmed webhook URL exactly
2. **Record what is still missing**
   - name the unresolved owner field, DNS, Mailgun, or execution owner
3. **Update the blocker state now**
   - mark the blocker as partially cleared, not resolved
4. **Preserve blocked work**
   - keep any owner-dependent cutover steps blocked
5. **Send the next focused follow-up**
   - ask only for the missing ownership confirmation
6. **Set the next review point**
   - keep a near-term review time until ownership is explicit

---

## What To Update Now

Update immediately:
- founder blocker note or snapshot
- confirmed URL field
- exact missing ownership field
- downstream path status

---

## What Remains Blocked

Still blocked:
- DNS-owner dependent actions
- Mailgun-owner dependent actions
- execution handoff that requires explicit responsibility

Do not mark cutover ready while ownership is still inferred.

---

## Next Follow-Up Sequence

1. acknowledge the confirmed URL
2. state the one missing owner field
3. state why that field still blocks execution
4. ask for that field only

Suggested follow-up:

> Thanks, we have the webhook URL confirmed. One thing is still missing before we can unblock execution: who owns <missing ownership field>? Once that is confirmed, we can move without guessing.

---

## Source Alignment

Built from:
- `docs/operations/FOUNDER_PARTIAL_CONFIRMATION_OPERATOR_FLOW.md`
- `docs/operations/RISK_OWNER_HANDOFF_RULES.md`
- `docs/operations/FOUNDER_CUTOVER_FIRST_15_MIN_PLAYBOOK.md`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
