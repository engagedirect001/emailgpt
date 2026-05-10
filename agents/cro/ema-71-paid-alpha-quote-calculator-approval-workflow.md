# EMA-71, Paid Alpha Quote Calculator Inputs and Approval Workflow

## Objective
Give sales and ops a repeatable way to produce, revise, approve, and send paid alpha quotes without improvising pricing logic live.

## 1. Minimum inputs required to generate a quote

A quote should not be generated until all required inputs are present.

### Required inputs
| Input | Description | Allowed values / format |
|---|---|---|
| Account name | Customer or prospect account | Free text |
| Named champion | Person driving the request | Free text |
| Primary workflow | Main use case being quoted | Outbound follow-up, support triage, inbox routing, scheduling, procurement, custom |
| Scope size | What is included in the pilot | Single workflow / multi-workflow |
| Agent mailbox count | Number of mailboxes / identities needed | Integer |
| Estimated monthly message volume | Expected traffic | Band: <5k, 5k-20k, 20k-100k, 100k+ |
| Integration complexity | Technical and operational complexity | Low / medium / high |
| Support model | Manual support expected during alpha | Low / medium / high |
| Urgency | How quickly customer wants to launch | Standard / priority / urgent |
| Confidence | Internal confidence in successful delivery | High / medium / low |
| Revision risk | Likelihood quote will need rework after scoping | Low / medium / high |
| Commercial shape | Pilot structure | Fixed pilot / custom pilot |
| Requested launch date | Target go-live | Date |

### Optional inputs
| Input | Use |
|---|---|
| Strategic logo value | Helps approval decision, not base pricing |
| Security / compliance review expected | Triggers founder review more often |
| Contracting complexity | Legal burden adjustment |
| Expansion potential | Used in discount decisions, not base quote |
| Special asks | Any non-standard term or support request |

## 2. Quote output fields

Every quote should produce the following output.

| Output | Purpose |
|---|---|
| Quote band | Price or range to share |
| Setup fee | One-time onboarding or waived |
| Monthly pilot fee | Recurring alpha fee |
| Included scope | Exactly what the pilot covers |
| Turnaround promise | Expected onboarding start / launch timing |
| Support level | Manual support included |
| Confidence statement | Internal-to-external delivery language |
| Approval state | Auto-draft / founder review required |
| Risks / assumptions | What would change the quote |

## 3. Base pricing logic

### A. Base monthly fee by scope and support burden
| Scope | Low support | Medium support | High support |
|---|---:|---:|---:|
| Single workflow | $1,500 | $2,500 | $4,000 |
| Multi-workflow | $3,000 | $5,000 | $8,000 |

### B. Setup fee guidance
| Situation | Setup fee |
|---|---:|
| Standard pilot, low complexity | $0 to $500 |
| Medium complexity, moderate onboarding | $500 to $1,500 |
| High complexity, custom onboarding | $1,500 to $3,000 |

Default posture:
- waive setup for strong design-partner logos if support load is manageable
- keep setup fees when onboarding is clearly custom or founder-heavy

## 4. Adjustment rules

### A. Urgency adjustment
| Urgency | Adjustment |
|---|---|
| Standard | No change |
| Priority | +15% |
| Urgent | +30% or founder approval |

### B. Complexity adjustment
| Complexity | Adjustment |
|---|---|
| Low | No change |
| Medium | +10% |
| High | +25% and likely founder review |

### C. Revision risk adjustment
| Revision risk | Adjustment |
|---|---|
| Low | No change |
| Medium | +10% buffer or narrower scope |
| High | Quote only after scoping call, founder review required |

### D. Confidence adjustment
Confidence should not automatically lower price. It changes how tightly we can quote.

| Confidence | Commercial effect |
|---|---|
| High | Firm quote allowed |
| Medium | Use range, add explicit assumptions |
| Low | Do not send firm quote before scoping / approval |

## 5. Auto-draft vs founder approval rules

### Auto-draft allowed when all are true
- single workflow
- low or medium support load
- low or medium complexity
- standard or priority urgency, not urgent
- confidence is high or medium
- revision risk is low
- monthly fee is $4,000 or below
- no unusual legal, compliance, or bespoke product ask

### Founder approval required when any are true
- monthly fee above $4,000
- multi-workflow scope with high support load
- urgent launch request
- high complexity or high revision risk
- low confidence in delivery
- customer requests discount beyond standard alpha bands
- strategic logo with custom asks
- customer requests revenue share, pilot credits, unusual SLAs, or roadmap commitments

## 6. Standard quote calculator workflow

### Step 1, intake validation
Operator checks all required inputs are present.
- if incomplete, do not quote
- request missing fields from sales or customer lead

### Step 2, choose base band
Select the base monthly fee from scope + support matrix.

### Step 3, apply adjustments
Apply urgency and complexity adjustments.
If revision risk is medium or high, either:
- widen the range, or
- force a scoping call before firm quote

### Step 4, set setup fee
Determine whether setup is waived, minimal, or charged.

### Step 5, decide approval state
Use auto-draft vs founder approval rules.

### Step 6, produce quote packet
Every quote packet should include:
- commercial price
- included scope
- turnaround expectation
- assumptions
- approval state
- next step

## 7. Operator checklist for revising a quote request

When a quote needs revision, operator should answer:
1. Did scope change or was it just clarified?
2. Did mailbox count or message volume materially increase?
3. Did urgency or requested launch date tighten?
4. Did support burden or integration complexity rise?
5. Did confidence drop due to new unknowns?
6. Is this still within auto-draft bounds?

### Revision actions
| Situation | Action |
|---|---|
| Minor clarification only | Revise and resend |
| Scope expanded | Recalculate quote band |
| Support load increased | Increase fee or narrow scope |
| Confidence dropped | Convert to range and request review |
| Timeline compressed | Apply urgency premium |
| Multiple changes at once | Founder review |

## 8. Operator checklist for rejecting or pausing a quote request

Reject, defer, or pause a quote when:
- no named workflow exists
- customer asks for broad undefined pilot scope
- support burden is clearly disproportionate to likely value
- internal confidence is low and no scoping call has happened
- security / compliance demands are out of alpha scope
- customer expects custom roadmap promises before pilot

### Rejection / pause language
- "We need a narrower first workflow before we can quote this accurately."
- "We can revisit once launch timing and support expectations are clarified."
- "This request is outside our current paid alpha scope, but we can re-evaluate after a scoping call."

## 9. Quote packet template

### Internal quote summary
- Account:
- Champion:
- Workflow:
- Scope size:
- Mailbox count:
- Message band:
- Complexity:
- Support load:
- Urgency:
- Confidence:
- Revision risk:
- Base fee:
- Adjustments:
- Setup fee:
- Monthly fee / range:
- Approval state:
- Risks / assumptions:
- Next step:

### External quote structure
1. Pilot scope
2. Expected launch timing
3. Monthly alpha fee
4. Setup fee if any
5. Support included
6. Assumptions / exclusions
7. Expiration / next review date

## 10. Approval workflow

### Operator-owned
- gather inputs
- build first draft
- classify approval state
- send standard quotes when auto-draft eligible

### Founder-owned
- approve non-standard pricing
- approve discounts outside normal pilot bands
- approve strategic logo exceptions
- approve urgent or high-risk pilots
- approve any quote with meaningful roadmap or compliance risk

### SLA for quote ops
- auto-draft quotes: same business day
- founder review quotes: within 24 hours of complete intake
- revised quotes after scoping: within 24 hours

## 11. Guardrails to avoid underpricing and overpromising

- Never lower price solely because customer is early if support burden is high.
- Use discount flexibility only when reference value is real and implementation is manageable.
- Do not promise self-serve features that do not exist.
- If customer scope is ambiguous, narrow scope before lowering price.
- If ops or founder time becomes the product, price must rise.

## 12. Recommended immediate next action

Use this calculator for all current paid alpha opportunities and create a single quote intake form using the required inputs above. Any quote above $4k monthly or with urgent / high-risk characteristics should be routed to founder review before sending.

## 13. Definition of done

Sales and ops can now:
- gather the right inputs
- calculate an initial quote consistently
- know when approval is required
- revise or reject requests without improvising commercial logic live
