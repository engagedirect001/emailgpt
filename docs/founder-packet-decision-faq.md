# Founder Packet Decision FAQ
*Created: 2026-05-03*
*Issue: EMA-168*

## 1. What decision do I need to make right now?
Choose **Path A** or **Path B** for paid alpha launch mode.
- **Path A:** real inbound cutover before paid activation
- **Path B:** tightly limited manual alpha while inbound cutover completes

## 2. What is the current recommendation?
Recommend **Path A** if DNS/provider access can be cleared now or immediately.
Use **Path B only as a temporary fallback** if access timing would otherwise stall momentum.

## 3. What is the single hard blocker?
The remaining hard blocker is **inbound DNS/provider access and cutover**.

## 4. Why is inbound still the blocker?
Because paid alpha is not truly cutover-ready until the provider is configured, DNS records are live, and a real inbound webhook test passes end-to-end.

## 5. Can we still launch without inbound being live?
Yes, but only in a **tightly limited manual mode** under Path B. That preserves momentum, but it is less clean operationally and should not become the default architecture.

## 6. What does Path A give us?
- best product integrity
- real end-to-end validation before charging customers
- cleaner customer promise
- lower manual support ambiguity

## 7. What does Path B cost us?
- more manual handling
- more operational inconsistency risk
- weaker proof than a real inbound cutover

## 8. What do you need from me for Path A?
- confirm managed inbound provider choice if still unresolved
- provide DNS access or apply provider-issued records
- provide provider account access or create the inbound route
- approve webhook cutover test

See: `/docs/founder-inbound-unblock-packet.md`

## 9. Are the other workstreams blocked too?
No. Product, ops, commercial, and messaging are still in progress, but inbound is the only red workstream. The rest are yellow because they need final validation, not because they are directionless.

## 10. What is the minimum reply needed from me?
Reply with one line:

**Path A, and I will provide DNS/provider access**

or

**Path B, and I approve a tightly limited manual alpha until inbound cutover is complete**

## 11. What should I read if I only have two minutes?
1. `/docs/founder-launch-recommendation-memo.md`
2. `/docs/founder-launch-mode-packet.md`
3. `/docs/founder-inbound-unblock-packet.md`

## 12. What happens if I do not answer yet?
Default is **no paid alpha cutover yet**. The team continues team-owned prep work, but should not make an external promise that depends on unverified inbound readiness.
