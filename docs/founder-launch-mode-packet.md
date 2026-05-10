# Founder Ask: Choose Paid Alpha Launch Mode
*Created: 2026-05-03*
*Issue: EMA-111*

## Decision needed
Choose **Path A** or **Path B** for paid alpha launch mode.

---

## Recommendation
**Recommend Path A** if you can provide DNS/provider access now or immediately.

Reason: it keeps the first paid alpha aligned with the intended product shape, gives a real inbound test, and avoids launching on a manual workaround.

---

## Path A: Real inbound cutover before paid alpha
**What it means**
- Approve the managed inbound webhook path
- Provide DNS access or apply provider-issued DNS records
- Provide provider account access or create the inbound route
- Let the team run the live cutover test before first paid activation

**Pros**
- Highest product integrity
- Real end-to-end validation before charging customers
- Cleaner customer promise and lower operational ambiguity

**Risks**
- Launch timing depends on founder access and provider cutover
- If access stalls, paid alpha slips

**Use when**
- You want the first paid alpha cohort to run on the intended inbound architecture

---

## Path B: Controlled manual alpha while inbound cutover completes
**What it means**
- Launch a tightly limited paid alpha using a founder-controlled forwarding inbox or manual intake bridge
- Keep inbound provider cutover running in parallel
- Treat this as temporary, not steady-state architecture

**Pros**
- Faster commercial start if access/setup timing slips
- Lets the team learn from real paid demand sooner
- Preserves momentum while infrastructure finishes

**Risks**
- Lower operational elegance
- More manual handling and support risk
- Higher chance of inconsistent customer experience if volume expands

**Use when**
- You want to preserve launch timing even if inbound setup is not ready yet

---

## Current reality
- Inbound readiness is still the only red workstream
- Product, ops, commercial, and messaging are progressing, but still need validation
- The founder-dependent portion has already been reduced to a compact unblock packet

---

## Exact reply needed
Reply with one line:

**Path A, and I will provide DNS/provider access**

or

**Path B, and I approve a tightly limited manual alpha until inbound cutover is complete**

Optional additions if relevant:
- preferred provider choice
- who will apply DNS records
- any deadline constraint for launch timing

---

## Default if no reply
Default to **no paid alpha cutover yet**. Continue team-owned prep work, and do not make an external promise that depends on unverified inbound readiness.