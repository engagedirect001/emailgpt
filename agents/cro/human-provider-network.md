# EmailGPT Human Provider Network & Assignment Flow

Issue: EMA-PRD-05

## Goal
Define how EmailGPT uses a vetted human provider network for tasks that need human judgment, manual execution, or quality review.

## 1. Provider onboarding
- Invite-only during alpha.
- Require identity verification, email verification, and payout setup.
- Collect timezone, working hours, supported task types, languages, and compliance eligibility.
- Gate sensitive work behind NDA and optional background check.
- Start new providers in probation with capped concurrency.

## 2. Skill tagging
Each provider profile should track:
- task categories: research, inbox triage, drafting, scheduling, sourcing, verification, customer support
- proficiency level per skill
- language coverage
- compliance clearance
- quality score, on-time rate, and dispute rate

Suggested provider fields:
- providerId
- status
- skills[]
- languages[]
- timezone
- weeklyCapacityHours
- maxConcurrentTasks
- qualityScore
- slaScore
- trustFlags
- payoutMethod

## 3. Assignment flow
1. Task enters human-eligible queue.
2. Filter providers by required skills, availability, trust/compliance requirements, and current load.
3. Rank by skill match, quality score, SLA history, and response time.
4. Offer to top candidates, or auto-assign when confidence is high.
5. Lock assignment for an acceptance window.
6. Reassign automatically on timeout or decline.
7. Route completed work through QA when task risk is medium/high.

## 4. SLA handling
- Define response SLA and completion SLA per task type.
- Track acceptance latency, completion latency, and missed-SLA counts.
- Escalate misses to reassignment, reduced priority, or probation.
- Reserve a fast-response pool for urgent work.

## 5. Payout readiness
- Record quoted task price, expected payout, platform fee, bonuses, and penalties.
- Hold payouts until QA/review clears when needed.
- Support weekly payout runs with a minimum threshold.
- Track disputes and chargeback-related holds.

## 6. Anti-spam and quality controls
- Rate limit task claims.
- Detect repeated low-quality submissions, copy-paste patterns, and suspicious account sharing.
- Require review for providers with elevated dispute or failure rates.
- Maintain strike and suspension rules.

## 7. Alpha launch recommendation
For alpha, keep the network small, invite-only, and manually curated. Prioritize quality and reliability over marketplace liquidity, then automate matching after enough provider performance data exists.
