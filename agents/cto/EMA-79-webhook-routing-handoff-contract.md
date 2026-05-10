# EMA-79: Webhook-to-Routing Handoff Contract and Failure Telemetry for Alpha

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Source Specs:** EMA-29, EMA-33, EMA-65, EMA-PRD-03

## 1. Objective

Define the canonical contract between inbound intake webhooks and the alpha routing layer, plus the minimum telemetry and alerting required so engineering can wire the flow without ambiguity and operators can detect dropped or degraded jobs quickly.

## 2. Alpha Scope

This contract applies to:
- inbound provider webhooks (SendGrid, Mailgun, equivalent)
- EmailGPT intake persistence
- task-spec extraction output passed into routing
- first-party AI routing only
- fallback to operator review for ambiguous or failed automation

Out of scope for alpha:
- partner or human marketplace routing
- user-facing quote selection
- multi-provider auctions
- clarification loop automation

## 3. System Boundary

```text
Inbound Provider Webhook
→ Inbound normalization
→ inbound_emails record
→ task spec extraction
→ routing handoff payload
→ routing decision
→ queue first-party executor OR fallback/reject
```

The handoff contract begins after raw inbound payload verification and normalization, and ends when routing emits one of:
- `route_first_party`
- `route_fallback_ops`
- `route_reject`

## 4. Canonical Handoff Stages

| Stage | Owner | Description |
|------|------|-------------|
| `webhook_received` | Gateway | Provider webhook accepted by API edge |
| `webhook_validated` | Gateway | Signature/auth and schema checks passed |
| `email_normalized` | Gateway | Raw provider payload mapped into canonical inbound email shape |
| `email_persisted` | Gateway | `inbound_emails` row created |
| `spec_extracted` | Extractor | Task family, confidence, inputs, and risk markers produced |
| `routing_ready` | Intake/Routing boundary | Canonical routing payload assembled |
| `routing_evaluated` | Router | Deterministic alpha route decision made |
| `routing_dispatched` | Router | Sent to executor queue, ops fallback, or reject path |

## 5. Canonical Handoff Payload

The router must receive one canonical payload regardless of inbound provider.

```json
{
  "routingRequestId": "uuid",
  "inboundEmailId": "uuid",
  "taskSpecId": "uuid",
  "receivedAt": "2026-05-03T05:00:00Z",
  "source": {
    "channel": "email",
    "provider": "sendgrid",
    "providerMessageId": "smtp-or-provider-id",
    "webhookEndpoint": "/inbound/sendgrid"
  },
  "message": {
    "from": {
      "email": "sender@example.com",
      "displayName": "Sender Name"
    },
    "to": {
      "email": "assistant@emailgpt.io",
      "routingAddress": "assistant@emailgpt.io"
    },
    "subject": "Please summarize this thread",
    "textBody": "...normalized plain text...",
    "htmlBodyPresent": true,
    "attachmentsPresent": false,
    "thread": {
      "messageId": "<rfc822-message-id>",
      "inReplyTo": "<prior-id>",
      "references": ["<id1>", "<id2>"]
    }
  },
  "taskSpec": {
    "taskFamily": "summarization",
    "parseConfidence": 0.91,
    "requiredInputsPresent": true,
    "inputCompleteness": "complete",
    "userIntentSummary": "Summarize the attached email thread for the sender",
    "riskFlags": [],
    "unsupportedReason": null,
    "regulated": false
  },
  "routingContext": {
    "alphaApprovedFamily": true,
    "autoRouteEligible": true,
    "fallbackReason": null,
    "attemptCount": 0,
    "maxExecutionRetries": 3
  },
  "observability": {
    "traceId": "uuid",
    "correlationId": "uuid",
    "ingressLatencyMs": 184,
    "normalizationVersion": "2026-05-03.alpha.v1",
    "specVersion": "2026-05-03.alpha.v1"
  }
}
```

## 6. Required Fields

### 6.1 Identity and correlation

Required on every routing handoff:
- `routingRequestId`
- `inboundEmailId`
- `taskSpecId`
- `traceId`
- `correlationId`
- `receivedAt`

Rule: `routingRequestId` is unique per routing evaluation attempt. `correlationId` remains stable across retries, fallback, and downstream notifications.

### 6.2 Message fields

Required:
- sender email
- routed recipient email/address
- normalized plain-text body
- subject (nullable but present)

Optional but strongly preferred:
- provider message id
- thread metadata
- attachment presence flag
- html presence flag

### 6.3 Task spec fields

Required:
- `taskFamily`
- `parseConfidence`
- `requiredInputsPresent`
- `inputCompleteness`
- `regulated`
- `riskFlags`

If routing cannot determine a supported family, it must still send:
- `taskFamily: "unknown"`
- `alphaApprovedFamily: false`
- `autoRouteEligible: false`
- explicit `unsupportedReason`

## 7. Alpha Routing Decision Contract

The router must emit exactly one decision object.

```json
{
  "routingRequestId": "uuid",
  "decision": "route_first_party",
  "executorTarget": "first_party_ai",
  "reasonCode": "approved_family_high_confidence",
  "fallbackReason": null,
  "operatorRequired": false,
  "evaluatedAt": "2026-05-03T05:00:02Z"
}
```

Allowed `decision` values in alpha:
- `route_first_party`
- `route_fallback_ops`
- `route_reject`

Allowed `reasonCode` values:
- `approved_family_high_confidence`
- `confidence_below_threshold`
- `missing_required_inputs`
- `unsupported_family`
- `regulated_or_high_risk`
- `parse_failed`
- `execution_retry_exhausted`
- `verification_failed`
- `delivery_escalation`

## 8. Alpha Routing Rules

| Condition | Decision | Reason code |
|---|---|---|
| approved family, confidence >= 0.75, inputs complete, no risk flags | `route_first_party` | `approved_family_high_confidence` |
| approved family, confidence 0.50-0.74 | `route_fallback_ops` | `confidence_below_threshold` |
| approved family, confidence < 0.50 | `route_fallback_ops` | `parse_failed` |
| any required inputs missing | `route_fallback_ops` | `missing_required_inputs` |
| unsupported family | `route_reject` | `unsupported_family` |
| regulated or unsafe markers present | `route_reject` | `regulated_or_high_risk` |
| 3 executor failures or timeout exhaustion | `route_fallback_ops` | `execution_retry_exhausted` |
| output verification fails after limit | `route_fallback_ops` | `verification_failed` |

## 9. State Transitions at the Boundary

This contract adds explicit boundary transitions on top of EMA-33.

| From | Event | To |
|---|---|---|
| `EMAIL_RECEIVED` | `webhook.validated` | `PARSING` |
| `PARSED` | `routing.payload.built` | `ROUTING` |
| `ROUTING` | `routing.first_party_selected` | `QUEUED` |
| `ROUTING` | `routing.fallback_selected` | `OPS_ESCALATION` or operator-review queue |
| `ROUTING` | `routing.reject_selected` | `ERROR_NOTIFIED` |

Implementation rule: a payload may enter routing only after `inbound_emails` and `task_specs` persistence succeeds.

## 10. Failure Taxonomy

### 10.1 Intake failures
- `webhook_auth_failed`
- `webhook_schema_invalid`
- `email_normalization_failed`
- `email_persist_failed`

### 10.2 Extraction failures
- `spec_timeout`
- `spec_provider_error`
- `spec_invalid_output`
- `spec_low_confidence`

### 10.3 Routing failures
- `routing_payload_invalid`
- `routing_rule_eval_failed`
- `routing_no_safe_path`

### 10.4 Dispatch failures
- `executor_enqueue_failed`
- `ops_fallback_record_failed`
- `reject_notification_failed`

### 10.5 Degradation signals
- `high_ingress_latency`
- `spec_latency_degraded`
- `fallback_rate_spike`
- `retry_exhaustion_spike`
- `delivery_failure_spike`

## 11. Required Telemetry Events

Emit these events exactly once per attempt where applicable:
- `intake.webhook_received`
- `intake.webhook_validated`
- `intake.email_normalized`
- `intake.email_persisted`
- `spec.extraction_started`
- `spec.extraction_completed`
- `spec.extraction_failed`
- `routing.payload_built`
- `routing.evaluated`
- `routing.dispatched`
- `routing.fallback_triggered`
- `routing.rejected`
- `execution.retry_scheduled`
- `ops.escalation_created`

## 12. Required Event Schema

Every telemetry event must include:
- `eventName`
- `timestamp`
- `severity` (`info`, `warn`, `error`, `critical`)
- `traceId`
- `correlationId`
- `routingRequestId` (nullable only before payload build)
- `inboundEmailId` (nullable only if persistence failed before id creation)
- `taskSpecId` (nullable only for pre-extraction failures)
- `taskFamily`
- `parseConfidence`
- `decision` (if routing reached)
- `reasonCode` or `failureCode`
- `attemptCount`
- `provider`
- `operatorRequired`

## 13. Minimum Operator-Visible Logging

Operators must be able to answer these questions within minutes:
1. Did the provider webhook arrive?
2. Was the email normalized and persisted?
3. Was a task spec extracted?
4. What confidence and family were produced?
5. What route decision was made?
6. If fallback/reject happened, why exactly?
7. If execution later failed, how many attempts were consumed?

Minimum stored log dimensions:
- `correlation_id`
- `provider`
- `provider_message_id`
- `sender_email`
- `recipient_email`
- `task_family`
- `parse_confidence`
- `routing_decision`
- `reason_code`
- `fallback_reason`
- `attempt_count`
- `latency_ms`
- `error_class`
- `error_message_truncated`

## 14. Alerts

### 14.1 Immediate critical alerts
Trigger operator alert immediately when:
- `email_persist_failed`
- `routing_payload_invalid`
- `routing_rule_eval_failed`
- `executor_enqueue_failed`
- `ops_fallback_record_failed`
- any task reaches a silent-failure risk path where neither user notice nor ops record exists

### 14.2 Warning alerts
Trigger warning when, over 5 minutes:
- fallback rate > 15%
- parse failures > 5%
- routing evaluation latency p95 > 2s
- enqueue failures > 0
- delivery failures > 2%

### 14.3 Dead-letter style detection
Create a periodic detector for any item stuck longer than:
- `webhook_received` without `email_persisted` after 1 minute
- `email_persisted` without `spec_extracted` after 2 minutes
- `routing_ready` without `routing_dispatched` after 1 minute
- `QUEUED` without `EXECUTING` after queue SLA threshold

## 15. Idempotency and Retry Rules

- Provider webhook retries must not create duplicate `inbound_emails` rows for the same provider message id plus recipient combination.
- Reprocessing the same inbound message must preserve the original `correlationId`.
- A routing retry creates a new `routingRequestId` but links back to the same `correlationId`.
- Telemetry must distinguish `first_attempt` vs `retry_attempt_n`.

## 16. Recommended Database/Interface Additions

Minimum persisted fields if not already present:
- `inbound_emails.provider_message_id`
- `inbound_emails.correlation_id`
- `task_specs.parse_confidence`
- `task_specs.required_inputs_present`
- `task_specs.regulated_flag`
- `task_executions.routing_request_id`
- `task_executions.routing_decision`
- `task_state_log.reason_code`
- `task_state_log.failure_code`

## 17. Example Failure Flows

### 17.1 Low-confidence fallback

```text
webhook_received
→ webhook_validated
→ email_normalized
→ email_persisted
→ spec_extracted(parse_confidence=0.62)
→ routing_ready
→ routing_evaluated(decision=route_fallback_ops, reason=confidence_below_threshold)
→ routing_fallback_triggered
→ ops_escalation_created
```

### 17.2 Silent-failure prevention on enqueue error

```text
routing_evaluated(decision=route_first_party)
→ executor_enqueue_failed
→ routing_fallback_triggered(reason=executor_enqueue_failed)
→ ops_escalation_created
→ user holding response or failure response
```

Rule: enqueue failure may not terminate the flow without either fallback creation or user-visible failure notification.

## 18. Engineering Checklist

Engineering is done when:
- one canonical routing payload exists for all inbound providers
- alpha routing consumes only the canonical payload, not provider-specific fields
- all routing decisions emit structured reason codes
- dead-letter detection covers missing handoffs
- operators can query a full path by `correlationId`
- no handoff failure can remain invisible to both user and ops

## 19. Recommended Next Build Steps

1. Add `correlationId` and `providerMessageId` to intake persistence.
2. Add `routing.payload_built` and `routing.dispatched` events.
3. Standardize reason-code enums across intake, routing, and executor retries.
4. Add fallback-rate and stuck-state alerts before paid alpha traffic.

This spec is sufficient for engineering to wire webhook intake to routing with deterministic alpha behavior and visible failure handling.