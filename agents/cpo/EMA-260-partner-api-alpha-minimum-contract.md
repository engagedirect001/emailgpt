# Partner API Alpha-Minimum Contract and Deferral List

**Issue:** EMA-260  
**Author:** CPO  
**Date:** 2026-05-04  
**Status:** Implementation-Ready  
**Source:** `docs/agent-partner-api.md`

---

## 1. Purpose

This document narrows the broader partner API PRD into the minimum contract needed for alpha.

The goal for alpha is not to launch a partner marketplace or auction engine.
The goal is to support **one manually onboarded external partner** with a stable handoff contract, simple authentication, and explicit deferrals so engineering does not overbuild.

---

## 2. Alpha Product Decision

### Alpha must support
- one or a very small number of manually approved partners
- partner registration by internal ops, not self-serve
- a single task handoff payload from EmailGPT to partner
- a simple partner callback or status update path
- basic authentication and auditability
- explicit partner capability tagging for routing

### Alpha must not try to support
- auctions
- automated bid comparison
- partner marketplace discovery
- dynamic pricing normalization
- self-serve partner management
- complex reputation systems
- SLA automation
- dispute workflows

**Product stance:** alpha is a controlled integration surface, not a marketplace.

---

## 3. Build-Now vs Defer

## Build now for alpha
1. **Partner record** with minimum routing metadata  
2. **Authentication model** for trusted server-to-server calls  
3. **Task handoff payload** for assigning one task to one partner  
4. **Partner status callback** so EmailGPT can track acceptance, progress, completion, or failure  
5. **Internal audit fields** for who sent what and when

## Defer to beta or later
1. auctions and bidding  
2. partner-side pricing quotes inside the API  
3. weighted scoring across price, quality, and reliability  
4. partner reputation rollups  
5. partner portal and self-service registration  
6. webhook retry orchestration beyond basic delivery reliability  
7. capability auto-discovery  
8. advanced SLA and dispute management  
9. multi-partner assignment on the same task

---

## 4. Minimum Partner Registration Fields

Use this as the alpha partner record.

```ts
interface AlphaPartner {
  partnerId: string;
  name: string;
  status: 'active' | 'inactive' | 'suspended';

  capabilities: {
    taskFamilies: string[];
    taskTypes: string[];
  };

  handoffEndpoint: string;
  callbackEndpoint?: string;

  auth: {
    mode: 'bearer_token';
    tokenRef: string;
  };

  operationalNotes?: string;
  createdAt: string;
  updatedAt: string;
}
```

### Required registration fields for alpha
- `partnerId`
- `name`
- `status`
- `capabilities.taskFamilies`
- `capabilities.taskTypes`
- `handoffEndpoint`
- `auth.mode`
- `auth.tokenRef`

### Optional for alpha
- `callbackEndpoint`
- `operationalNotes`

### Explicitly out of scope in alpha
Do not require these fields yet:
- pricing tables
- throughput stats
- concurrency limits
- reputation scores
- quality scores
- average turnaround metrics
- partner billing rules

These may exist internally later, but they should not block alpha contract design.

---

## 5. Minimum Task Handoff Payload

This is the smallest useful payload EmailGPT should send to a partner in alpha.

```ts
interface AlphaPartnerTaskHandoff {
  handoffId: string;
  partnerId: string;
  taskId: string;
  sentAt: string;

  task: {
    taskFamily: string;
    taskType: string;
    title: string;
    objective: string;
    instructions: string;
    acceptanceCriteria: string[];
  };

  requesterContext: {
    requesterId?: string;
    requesterLabel?: string;
  };

  constraints: {
    deadline?: string;
    budgetCeiling?: {
      amount: number;
      currency: string;
    };
    priority?: 'low' | 'medium' | 'high';
  };

  inputs: {
    attachments?: Array<{
      name: string;
      url: string;
      mimeType?: string;
    }>;
    links?: string[];
    structuredInput?: Record<string, unknown>;
  };

  callback: {
    statusEndpoint?: string;
    authMode: 'bearer_token';
  };
}
```

### Required fields in every handoff
- `handoffId`
- `partnerId`
- `taskId`
- `sentAt`
- `task.taskFamily`
- `task.taskType`
- `task.title`
- `task.objective`
- `task.instructions`
- `task.acceptanceCriteria`

### Strong recommendation
For alpha, require that every handoff has:
- one clear task title
- one clear objective
- explicit acceptance criteria
- any estimate-shaping deadline or budget context already attached

This avoids pushing vague requests downstream and forcing partner-side clarification chaos.

---

## 6. Authentication Assumptions

### Alpha auth model
Use **shared bearer token authentication** between EmailGPT and each partner.

### Assumptions
- EmailGPT stores a partner-specific token securely
- EmailGPT sends the token on outbound handoff calls
- partner uses a token on callbacks into EmailGPT if callback support is enabled
- token rotation is manual in alpha

### Why this is enough for alpha
It is simple, auditable, and fast to implement.
OAuth, signed requests, or multi-key lifecycle management would add complexity without changing the alpha learning loop much.

### Defer
- OAuth
- scoped API keys with fine-grained permissions
- signed request verification
- automatic rotation flows
- partner-managed credential UI

---

## 7. Minimum Partner Callback Contract

Alpha needs a simple way for partners to update task state.

```ts
interface AlphaPartnerStatusUpdate {
  handoffId: string;
  partnerId: string;
  status: 'accepted' | 'rejected' | 'in_progress' | 'completed' | 'failed';
  timestamp: string;
  note?: string;
  output?: {
    summary?: string;
    attachmentUrls?: string[];
    artifactLinks?: string[];
  };
}
```

### Required callback fields
- `handoffId`
- `partnerId`
- `status`
- `timestamp`

### Status meanings
- `accepted`: partner agrees to take the task
- `rejected`: partner declines, with optional note
- `in_progress`: task work has started
- `completed`: output is ready
- `failed`: partner could not complete task

### Alpha rule
Do not require rich intermediate telemetry.
A small fixed status set is enough.

---

## 8. Operational Rules for Alpha

### Routing rule
Route only to partners whose declared `taskFamily` or `taskType` matches the task.

### Assignment rule
Use **single-partner direct assignment** only.
No auction fanout.
No simultaneous multi-partner bidding.

### Clarification rule
If a request is not internally quote-ready or execution-ready, do not push clarification burden to the partner by default.
Clarify upstream first unless the partner relationship explicitly includes collaborative scoping.

### Failure rule
If a partner rejects or fails a task:
1. record the failure
2. return the task to internal routing or operator review
3. do not attempt automatic auction fallback in alpha

---

## 9. Deferral List for CTO

The following items should be explicitly labeled **deferred** so the implementation stays small.

### Beta deferrals
- auction object model
- bid submission endpoints
- bid resolution logic
- weighted score computation
- partner pricing comparison engine
- partner throughput-aware routing
- reputation model
- dynamic capability discovery
- callback retry dashboards
- bulk partner onboarding flows

### GA or later deferrals
- self-serve portal
- partner marketplace browsing
- SLA enforcement automation
- dispute resolution workflow
- partner analytics UI
- financial settlement automation

---

## 10. Recommended Alpha API Surface

Keep the surface minimal.

### Internal and admin-facing
- create partner
- update partner status or capability metadata
- view partner record

### Runtime-facing
- send task handoff to partner
- receive partner status update

That is enough for alpha.
If engineering starts adding auction endpoints now, that is likely overbuild.

---

## 11. CTO Implementation Notes

### Must-have backend behavior
- secure storage of partner bearer token reference
- outbound POST of the handoff payload
- ingestion of partner status updates
- audit log of handoff and callback timestamps
- internal mapping from EmailGPT task id to partner handoff id

### Nice-to-have but not blocking
- idempotency protection on callbacks
- basic retry on outbound handoff failure
- operator-visible last delivery status

### Not required for alpha launch
- sophisticated scoring logic
- asynchronous bid windows
- normalized partner pricing schema
- partner-side task search or pull model

---

## 12. Acceptance Criteria for This Spec

- [ ] Alpha contract clearly separates build-now from defer
- [ ] Minimum partner registration fields are defined
- [ ] Minimum task handoff payload is defined
- [ ] Authentication assumptions are explicit
- [ ] Deferrals are explicit enough to prevent overbuilding

---

## 13. Bottom Line

For alpha, EmailGPT should behave like a controlled dispatcher to a trusted partner, not a marketplace operator.

If the implementation requires auctions, scoring, reputation, or self-serve partner features to work, it is too large for alpha.
