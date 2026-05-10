# EMA-46, Alpha Quote Approval Rubric and Escalation Thresholds

## Purpose
Provide a simple, auditable rubric for deciding whether a quote can be approved in alpha or must be escalated.

## Default rule
Approve only when scope, confidence, commercial logic, and execution path are all clear enough to defend. If any dimension is materially uncertain, escalate or clarify before sending.

## Approval dimensions

| Dimension | Approve by default when | Escalate when |
|---|---|---|
| Scope clarity | deliverable, deadline, and inputs are clear | deliverable unclear, missing inputs, or conflicting asks |
| Confidence | A or B tier with rationale | C tier with weak rationale, any D-tier case |
| Executor fit | lane is obvious and proven | executor lane uncertain or no trusted provider exists |
| Price size | within normal alpha range | unusually large quote or high downside if wrong |
| ETA reliability | ETA band matches known capacity | deadline is tight, external dependency exists, or ETA guess is weak |
| Margin quality | expected margin is acceptable | low or negative margin, or hidden manual effort likely |
| Safety/trust | task fits allowed taxonomy | policy edge case, reputational risk, or trust concern |

## Default approval conditions
A quote is approvable without escalation when all of the following are true:
1. Task spec is complete enough to judge success.
2. Confidence is A or B tier.
3. Price is within known alpha norms.
4. ETA is stated as a realistic window.
5. Executor class is clear.
6. No major safety or taxonomy concerns exist.
7. Expected margin is acceptable after likely human intervention.

## Escalation triggers
### Always escalate when
- confidence is D-tier
- request falls near a restricted or sensitive category
- task requires guarantees the system cannot honestly provide
- likely margin is negative or highly uncertain
- quote value exceeds the preapproved alpha threshold
- deadline is unusually urgent and failure would damage trust

### Usually escalate when
- confidence is C-tier and task family lacks precedent
- substantial manual intervention is likely
- customer asks for custom terms, credits, or refund promises
- executor availability is uncertain
- acceptance criteria are subjective or hard to verify

## Clarify before quoting when
- required inputs are missing
- output format is unclear
- user combines multiple tasks into one request
- timing materially changes scope or cost
- hidden constraints are likely

## Decline or narrow scope when
- the work is outside allowed alpha categories
- confidence cannot be responsibly raised above D-tier
- quality cannot be checked with available acceptance criteria
- only a bespoke human workflow could satisfy the ask
- the quote would require misleading certainty to win

## Suggested alpha thresholds
### Confidence thresholds
- **A-tier:** approve by default
- **B-tier:** approve by default if price and ETA are normal
- **C-tier:** require review, often clarification first
- **D-tier:** escalate or decline

### Price thresholds
Use internal bands rather than public promises.
- **Standard band:** reviewer may approve
- **Large band:** CRO review required
- **Very large or strategic band:** founder visibility if downside is meaningful

### Margin thresholds
- approve when expected margin is safely positive
- escalate when margin is thin and depends on optimistic assumptions
- decline or re-scope when margin is negative without strategic reason

## Example triggers
### Approve
- standard research task, clear output, known lane, B-tier confidence, normal ETA

### Clarify then approve
- recruiting task with missing target profile details but otherwise familiar lane

### Escalate
- complex contract review with ambiguous jurisdiction and tight deadline

### Decline or narrow
- regulated or high-liability task requiring strong guarantees and no proven executor

## Audit requirements
Each quote decision should record:
1. confidence tier
2. executor lane
3. approval decision, approve / clarify / escalate / decline
4. reason code
5. reviewer name or role
6. key risk note when escalated

## Alignment with KPI review
This rubric should be revised when:
- manual override rate stays too high
- estimate accuracy drops below target
- dispute rate rises materially
- certain task families repeatedly require escalation

## Alpha principle
The goal is not maximizing every conversion. The goal is protecting trust while gathering enough consistent quote and delivery data to tighten the model over time.