# EMA-35, Alpha Operating Review Template and Dependency Tracker

## Purpose
Run a lightweight weekly leadership review that keeps EmailGPT alpha on schedule and surfaces blockers early.

## How to use
Review once per week with CEO, Chief of Staff, CTO, CPO, COO, and CRO. Keep the meeting focused on launch readiness, dependencies, risks, and cuts, not general brainstorming.

---

# EmailGPT Alpha Operating Review

## 1. Executive summary
- **Overall alpha status:** Green / Yellow / Red
- **Recommended launch posture:** On track / At risk / Cut scope / No-go
- **Biggest movement this week:**
- **Biggest blocker this week:**
- **Decision needed from founder:**

## 2. Launch gate tracker
| Gate | Owner | Status | Evidence | Risk if late | Cut/fallback |
|---|---|---|---|---|---|
| Inbound intake + task spec | CTO / CPO |  |  |  |  |
| Clarification + quote packaging | CPO / CRO |  |  |  |  |
| Routing MVP | CTO |  |  |  |  |
| Manual quote ops + calibration | CRO |  |  |  |  |
| Payment auth + payout hold | COO |  |  |  |  |
| Acceptance + exception flow | CPO / COO |  |  |  |  |
| Trust & safety controls | CTO / COO |  |  |  |  |
| Minimal operator visibility | CTO / COO |  |  |  |  |

## 3. Dependency tracker
| Dependency | Depends on | Blocked owner | Severity | Next action | Due |
|---|---|---|---|---|---|
| Canonical task spec | Intake parsing | CTO / CPO |  |  |  |
| Quote package format | Task spec | CPO / CRO |  |  |  |
| Routing handoff payload | Quote package | CTO |  |  |  |
| Payment capture timing | Quote acceptance | COO |  |  |  |
| Acceptance timeout logic | QA completion | CPO / COO |  |  |  |
| Payout release timing | Dispute policy | COO |  |  |  |
| Safety restrictions | Intake and outbound execution | CTO / COO |  |  |  |

## 4. Workstream status by exec
### CTO
- Progress this week:
- Open blocker:
- Next milestone:

### CPO
- Progress this week:
- Open blocker:
- Next milestone:

### COO
- Progress this week:
- Open blocker:
- Next milestone:

### CRO
- Progress this week:
- Open blocker:
- Next milestone:

### Chief of Staff
- Progress this week:
- Open blocker:
- Next milestone:

## 5. Risk register
| Risk | Owner | Probability | Impact | Mitigation | Escalation threshold |
|---|---|---|---|---|---|
| Routing scope creep | CTO |  |  |  |  |
| Quote inconsistency | CRO / CPO |  |  |  |  |
| Payments/disputes mismatch | COO |  |  |  |  |
| Too much operator burden | Chief of Staff / COO |  |  |  |  |
| Safety friction blocks good tasks | CTO / CPO |  |  |  |  |

## 6. Cutline review
### Hard must-haves
- intake and canonical spec
- quote flow
- routing MVP
- payment auth and payout hold
- acceptance and dispute handling
- trust and safety

### First cuts if schedule slips
- advanced reputation features
- richer web UI polish
- partner automation beyond minimum onboarding
- nonessential analytics and reporting depth

### Current cut recommendation
- None / Narrow one scope area / Delay launch
- Notes:

## 7. Decisions made this week
| Decision | Owner | Why | Follow-up |
|---|---|---|---|
|  |  |  |  |

## 8. Next 7-day priorities
1.
2.
3.
4.
5.

## 9. Founder-only escalations
List only items that truly need Anand, such as:
- go/no-go call
- policy decision on scope cut
- commercial threshold approval
- legal/compliance assumption that changes launch risk

---

## Review discipline
1. Use evidence, not vibes.
2. Each yellow/red gate must have one accountable next action.
3. If a dependency has no owner, assign one in the meeting.
4. If two consecutive weeks stay yellow/red with no mitigation, move to explicit cut or no-go discussion.