# EMA-36, Alpha Commercial KPI Pack and Calibration Review Cadence

## Purpose
Give the CRO a minimal operating pack to judge whether the alpha quote and delivery system is commercially healthy before full BI tooling exists.

## Review cadence
- **Weekly:** core alpha commercial review
- **Daily spot check:** if task volume is high enough to justify it
- **Escalation immediately:** if any red-threshold metric is hit for 2 consecutive review periods, or any severe dispute/safety incident occurs

## KPI groups

### 1. Quote funnel
| KPI | Definition | Why it matters | Healthy | Warning | Red |
|---|---|---|---|---|---|
| Quote volume | Number of quotes sent in period | Activity baseline | trend stable/up | small dip | sharp drop |
| Quote acceptance rate | accepted quotes / sent quotes | Measures offer-market fit | >= 35% | 20-34% | < 20% |
| Quote revision rate | revised quotes / sent quotes | Signals unclear scoping or pricing | <= 20% | 21-35% | > 35% |
| Quote abandonment rate | no response / sent quotes | Indicates friction or weak value | <= 25% | 26-40% | > 40% |

### 2. Pricing and confidence calibration
| KPI | Definition | Why it matters | Healthy | Warning | Red |
|---|---|---|---|---|---|
| Estimate accuracy | % tasks completed inside quoted price/ETA band | Core trust signal | >= 75% | 60-74% | < 60% |
| Confidence calibration gap | difference between predicted and observed success by tier | Tells if confidence is believable | <= 10 pts | 11-20 pts | > 20 pts |
| C-tier share | % quotes issued at C-tier confidence | Shows ambiguity load | <= 25% | 26-40% | > 40% |
| Manual override rate | % quotes materially changed by reviewer | Measures pricing model weakness | <= 30% | 31-50% | > 50% |

### 3. Delivery quality
| KPI | Definition | Why it matters | Healthy | Warning | Red |
|---|---|---|---|---|---|
| Task completion rate | completed tasks / accepted quotes | Core execution health | >= 85% | 70-84% | < 70% |
| Acceptance rate | accepted deliveries / completed tasks | Measures user satisfaction | >= 85% | 70-84% | < 70% |
| Rework rate | tasks requiring redo / completed tasks | Shows execution quality issues | <= 15% | 16-25% | > 25% |
| Dispute rate | disputed tasks / completed tasks | Strong trust and commercial signal | <= 5% | 6-10% | > 10% |

### 4. Unit economics
| KPI | Definition | Why it matters | Healthy | Warning | Red |
|---|---|---|---|---|---|
| Gross margin per completed task | revenue minus executor and direct ops cost | Shows alpha viability | positive and stable | thin positive | negative |
| Refund rate | refunded tasks / completed tasks | Commercial leakage | <= 5% | 6-10% | > 10% |
| Human intervention minutes per task | operator time spent / completed task | Indicates scalability | <= target band | above target | operationally heavy |

## Minimum source fields to capture
1. task family
2. quote sent timestamp
3. quoted price
4. quoted ETA window
5. confidence tier
6. executor class
7. quote accepted or rejected
8. completion timestamp
9. accepted / disputed / refunded / failed result
10. operator override flag
11. direct cost estimate
12. root-cause tag when quote or delivery failed

## Weekly review structure
### Part 1, scoreboard
Review each KPI as green, yellow, or red.

### Part 2, diagnosis
Ask:
1. Which task families have strongest quote acceptance?
2. Where are we overpromising on ETA or outcome confidence?
3. Which executor class is producing most disputes or rework?
4. Are margins being preserved after manual effort and refunds?

### Part 3, actions
For each red metric, assign one concrete action, owner, and deadline.

## Leading indicators vs lagging indicators
### Leading
- quote revision rate
- C-tier share
- manual override rate
- abandonment rate

### Lagging
- completion rate
- dispute rate
- refund rate
- gross margin per completed task

## Trigger rules
### Trigger a pricing review when
- estimate accuracy falls below 60%
- manual override rate exceeds 50%
- quote acceptance drops below 20%

### Trigger a scope cut when
- C-tier share exceeds 40%
- dispute rate exceeds 10%
- human intervention time becomes unsustainably high

### Escalate to founder when
- negative gross margin persists for 2 review periods
- dispute severity creates reputational or legal risk
- commercial metrics imply the alpha promise is misleading

## Alpha note
The goal is not big dashboards yet. The goal is enough operational truth to see whether quote quality, task quality, and margin quality are improving week over week.