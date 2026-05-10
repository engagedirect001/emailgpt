# Founder Launch Decision Worksheet
*Created: 2026-05-05*
*Issue: EMA-131*

## Decision to make
Choose the paid alpha launch mode.
- **Path A:** real inbound cutover before paid activation
- **Path B:** tightly limited manual alpha while inbound cutover completes

## Recommended default
**Choose Path A** if DNS/provider access can be cleared now or immediately.

Reason: it preserves product integrity, validates the real inbound architecture before charging, and keeps the customer promise cleaner.

## Current blocker state
**Single hard blocker:** inbound DNS/provider access and cutover.

What is still needed:
- DNS access for `emailgpt.io`
- access to the chosen inbound provider account
- provider configuration plus webhook destination
- one real inbound end-to-end test

## Decision inputs
| Input | Current state | Notes |
|---|---|---|
| Inbound readiness | Red | Only hard blocker |
| Product reliability | Yellow | Needs live inbound validation |
| Commercial readiness | Yellow | Offer needs final boundary-setting |
| Operational readiness | Yellow | Activation and escalation need final lock |
| Messaging readiness | Yellow | Must stay aligned to real proof |
| Coordination | Green | Owners and next steps are explicit |

## Path A, launch on intended architecture
**Choose if:** you can provide DNS/provider access now.

What you approve:
1. Managed inbound webhook path
2. DNS/provider access or direct record application
3. Live cutover test before first paid activation

Why it wins:
- best product integrity
- real end-to-end validation before charging
- cleaner customer promise
- lower support ambiguity

Tradeoff:
- launch timing depends on access and cutover completion

## Path B, launch in tightly limited manual mode
**Choose if:** access timing would otherwise stall momentum.

What you approve:
1. Temporary founder-controlled forwarding inbox or manual intake bridge
2. Narrow paid alpha scope
3. Parallel completion of the real inbound cutover

Why it can still work:
- preserves commercial motion
- starts learning sooner
- avoids a full stall

Tradeoff:
- more manual handling
- higher inconsistency risk
- weaker product integrity than Path A

## Open questions
1. Which inbound provider is confirmed for alpha?
2. Who will apply DNS records for `emailgpt.io`?
3. Who has the provider account access needed to create the inbound route?
4. Is there any launch deadline that forces Path B?

## Final choice
**Selected path:** ____________________

**Reason for choice:**

____________________________________________________________

____________________________________________________________

## Founder confirmation line
Reply with one line:

**Path A, and I will provide DNS/provider access**

or

**Path B, and I approve a tightly limited manual alpha until inbound cutover is complete**

Optional additions:
- preferred provider
- DNS owner
- launch timing constraint

## Decision record
- **Decision owner:** Founder
- **Decision date:** ____________________
- **Target first paid activation window:** ____________________

## Source docs
- `/docs/founder-launch-recommendation-memo.md`
- `/docs/founder-launch-mode-packet.md`
- `/docs/founder-inbound-unblock-packet.md`
- `/docs/founder-packet-decision-faq.md`
