# EMA-424, Quote-Scope Decision Tree for Under-Specified Inbound Work

## Objective
Create the decision tree CRO should use when an inbound request is too vague for a confident quote. Include scope-tightening questions, pricing fallback patterns, and when to refuse instant quoting.

## Default rule
Do not ask, "Can I somehow price this?" Ask, "What is the narrowest credible lane I can price honestly right now?" The decision tree should move ambiguous requests toward one of four outcomes: quote now, clarify first, narrow first, or refuse instant quoting.

---

# 1. Decision Tree

## Step 1, Can the request be explained back in one sentence?
**Question:** Can I state the requested workflow, expected output, and first-lane boundary in one sentence?

- **Yes** -> go to Step 2
- **No** -> go to Step 5

**Why it matters:**
If the request cannot be explained simply, the quote will probably hide assumptions.

## Step 2, Is the first lane narrow enough to price?
**Question:** Is there a bounded first phase that excludes broad expansion, undefined exceptions, and open-ended support?

- **Yes** -> go to Step 3
- **No** -> go to Step 6

**Examples of narrow enough:**
- one workflow
- one mailbox or team
- one controlled task shape
- defined volume or review boundary

## Step 3, Does the lane include trust-sensitive or high-risk actions?
**Question:** Does the lane include billing, approvals, irreversible actions, customer-facing commitments, or reputation-sensitive outbound communication?

- **Yes** -> go to Step 4
- **No** -> go to Step 7

## Step 4, Are the sensitive steps explicitly controlled?
**Question:** Are the sensitive parts either manual, review-gated, or clearly excluded from the first phase?

- **Yes** -> outcome A or B depending on confidence
- **No** -> outcome C

**Rule:**
Do not quote broad trust-sensitive scope without explicit control points.

## Step 5, Clarify the workflow before pricing
Use this when the request is too vague to restate cleanly.

**Outcome:** **Clarify first**

**Ask:**
1. What is the first workflow you want live before anything else?
2. What exact output should this first lane produce?
3. What should be out of scope for the first phase?

Then return to Step 1.

## Step 6, Narrow the lane before pricing
Use this when the request is understandable, but still too broad to quote honestly.

**Outcome:** **Narrow first**

**Rule:**
Do not price the full intent. Price the smallest lane that creates value and can expand later.

**Ask:**
1. Which single workflow matters most first?
2. What review boundary or volume cap should apply?
3. What part of the broader request can wait until phase two?

Then return to Step 2.

## Step 7, Are there missing facts that materially change price?
**Question:** Are volume, exception rate, review load, timing, or activation dependencies still unclear enough to change the quote materially?

- **Yes** -> outcome B or C depending on severity
- **No** -> outcome A

## Step 8, Is any unresolved dependency central to activation?
**Question:** Does the quote rely on unresolved infrastructure, readiness, or operational conditions?

- **Yes** -> outcome C
- **No** -> outcome A or B

---

# 2. Outcomes

## Outcome A, Quote now
**Use when:**
- workflow is explainable in one sentence
- first lane is narrow and bounded
- key price variables are known enough
- trust-sensitive steps are absent or explicitly controlled
- no central unresolved dependency blocks activation

**Commercial motion:**
Send the quote now.

**Suggested line:**
"This is narrow enough to quote cleanly. I can move now with a bounded alpha lane and keep the operating boundary explicit in the quote."

## Outcome B, Clarify then quote
**Use when:**
- the first lane is real, but 1 to 3 missing facts materially change price
- the request is not too broad, but not yet specific enough
- the quote would otherwise lean on hidden assumptions

**Commercial motion:**
Ask the minimum scoping questions, then quote fast.

**Suggested line:**
"I can get this into a usable quote quickly, but I want to tighten a few details first so the price reflects a real lane rather than a guess."

## Outcome C, Narrow then quote
**Use when:**
- the request bundles multiple workflows
- the customer is describing an end-state, not a first lane
- the lane includes trust-sensitive work without a clear control boundary
- broad scope would force an unreliable quote

**Commercial motion:**
Recommend a smaller starting lane, then quote that lane.

**Suggested line:**
"The best move is to quote the first narrow lane we can support cleanly, rather than price the whole broader request before the shape is real."

## Outcome D, Refuse instant quoting
**Use when:**
- ambiguity is too high
- trust or reputation risk is too high
- activation depends on a still-unresolved core condition
- any instant quote would look precise but be commercially dishonest

**Commercial motion:**
Do not send instant pricing. Explain the narrowing or clarification step needed first.

**Suggested line:**
"I do not think instant pricing would be responsible here, because too much of the workflow is still assumption. I would rather narrow the lane first and then send a quote we can actually stand behind."

---

# 3. Fast Routing Questions

Use these in order, and stop once the path is clear.

1. What is the first workflow that actually matters?
2. What exact output should that first workflow produce?
3. What is explicitly out of scope for phase one?
4. How often will this happen?
5. Which part requires human review or approval?
6. Is there any unresolved condition that blocks safe activation?

---

# 4. Pricing Fallback Patterns

## Pattern 1, Clarification pattern
Use when the workflow is real, but information is missing.

"I can quote this quickly once we tighten a few variables that materially affect the operating lane."

## Pattern 2, Narrow-lane pattern
Use when the request is too broad.

"Rather than quote the broad end-state, I recommend we quote the first narrow lane that creates value and expand from proof."

## Pattern 3, Controlled-scope pattern
Use when risk exists, but the lane can still move under review.

"We can quote this as a controlled alpha lane, with the sensitive step kept under explicit review and the broader path left out of the initial promise."

## Pattern 4, No-instant-quote pattern
Use when the ambiguity or trust risk is too high.

"I do not want to send a price that looks firm but is really assumption-heavy. The right next step is to narrow or clarify the lane first."

---

# 5. Practical Examples

## Example A, Under-specified but salvageable
**Inbound request:** "We want EmailGPT to handle inbound customer requests for our team."

**Decision:** Too vague for instant quote -> Clarify first

**Why:**
- workflow is not specific enough
- output is unclear
- volume and review load unknown

## Example B, Broad ask with a quoteable core
**Inbound request:** "We want the system to manage quoting, approvals, and follow-up for everything coming into sales@."

**Decision:** Narrow first

**Why:**
- multiple workflows bundled
- approvals are trust-sensitive
- better first lane likely exists, such as quoting only or follow-up only

## Example C, Narrow but sensitive
**Inbound request:** "We want help drafting outbound quote replies, but final send should stay human-approved."

**Decision:** Quote now or clarify then quote, depending on volume clarity

**Why:**
- first lane is narrow
- trust-sensitive step is controlled by human approval
- scope may still need volume clarification

## Example D, Too risky for instant pricing
**Inbound request:** "We want full customer response automation across billing questions, refunds, exceptions, and approvals."

**Decision:** Refuse instant quoting

**Why:**
- high trust risk
- broad undefined exception handling
- broad production-style promise would be dishonest at current maturity

---

# 6. CRO Rule of Thumb

- If it is **unclear**, clarify.
- If it is **broad**, narrow.
- If it is **sensitive**, control it.
- If it is **assumption-heavy**, do not instantly price it.
- If it is **narrow, bounded, and honest**, quote it.

## Definition of done
CRO should now be able to:
- route vague inbound work into a clear next step in under a minute
- know whether to quote, clarify, narrow, or refuse instant pricing
- use short decision-tree language instead of improvising from scratch
- protect trust while still keeping commercial momentum alive
