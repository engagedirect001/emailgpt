# EMA-14 Partner API Contract and Onboarding Requirements

## Goal
Define the contract for third-party specialist executors used by the EmailGPT routing layer.

## 1. Integration lifecycle
1. Quote request
2. Quote response
3. User/platform acceptance
4. Task handoff
5. Execution status callbacks
6. Completion or failure callback
7. Settlement and audit finalization

## 2. Required API surface
- `POST /quotes` -> request price, ETA, confidence, constraints
- `POST /tasks` -> create accepted work item
- `GET /tasks/{id}` -> fetch current status
- `POST /callbacks/status` -> push progress updates
- `POST /callbacks/final` -> push completion/failure payload
- `POST /credentials/verify` -> onboarding credential verification if supported

## 3. Auth model
- Service-to-service API key or signed token for alpha.
- Per-partner secret rotation required.
- Request signing or HMAC preferred for callbacks.
- IP allowlisting optional for enterprise partners.

## 4. Quote schema
Required fields:
- taskFamily
- complexity
- jurisdiction
- urgency
- requestedOutcome
- budgetCap
- complianceFlags

Response fields:
- quoteId
- price
- currency
- etaSeconds
- confidence
- eligibility
- disqualificationReason
- expiresAt

## 5. Task handoff schema
Required fields:
- taskId
- selectedQuoteId
- normalizedTaskSpec
- attachments
- deadline
- contactChannel
- auditContext
- paymentAuthorizationState

## 6. Status model
- `accepted`
- `in_progress`
- `needs_input`
- `blocked`
- `completed`
- `failed`
- `cancelled`

Each status update must include timestamp, reason code, and optional human-readable note.

## 7. Error handling
- Standard error envelope with code, message, retryable flag.
- Idempotency key required on quote acceptance and task creation.
- Callback retries must be safe and deduplicated.

## 8. SLA requirements
- Quote response SLA
- Acceptance acknowledgement SLA
- Status heartbeat expectation for long-running work
- Final completion callback SLA
- Reliability target and incident escalation contact

## 9. Onboarding requirements
- Legal entity and support contact
- Capability map by task family and jurisdiction
- Credential and license verification where applicable
- Security review, data handling policy, and audit logging commitment
- Pricing model and dispute/refund policy

## 10. Launch-blocking gaps
- Final canonical quote schema shared with pricing engine
- Callback signature standard
- Partner credential verification workflow
- Shared failure and refund rules with payments layer
