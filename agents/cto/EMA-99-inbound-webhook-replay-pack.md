# EMA-99: Inbound Webhook Replay Pack and Validation Instructions

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Source Docs:** `backend/src/routes/inbound.ts`, `backend/docs/INBOUND_EMAIL_SETUP.md`, EMA-79, EMA-90, EMA-97

## 1. Objective

Provide an implementation-ready replay pack for Mailgun and SendGrid inbound webhook validation so the team can test inbound parsing, persistence, recipient handling, and routing readiness immediately after access is granted.

## 2. Deliverables

Replay assets created:
- `backend/testdata/inbound-replay/sendgrid-happy-path.json`
- `backend/testdata/inbound-replay/sendgrid-unknown-recipient.json`
- `backend/testdata/inbound-replay/mailgun-happy-path.form`
- `backend/testdata/inbound-replay/mailgun-unknown-recipient.form`

This doc defines how to run them and what to verify.

## 3. Important Handler Reality Check

The replay pack is based on the actual backend handlers in `backend/src/routes/inbound.ts`.

### 3.1 SendGrid handler expects
- JSON body
- fields: `from`, `to`, `subject`, `text`, `html`, `headers`, `envelope`
- `envelope` may be a JSON string and is parsed for actual recipients

### 3.2 Mailgun handler expects
- form-style body fields
- `timestamp`, `token`, `signature`
- `sender`, `recipient`, `subject`, `body-plain`, `body-html`, `message-headers`

### 3.3 Mailgun signature note
If `MAILGUN_API_KEY` is configured, the backend verifies the Mailgun HMAC signature.

That means:
- if verification is enabled, replace the placeholder signature with a real one before replaying
- if verification is disabled in the target environment, the placeholder payload is sufficient for parser/path validation

## 4. Replay Pack Scenarios

### 4.1 Happy path scenarios
- SendGrid happy path to known recipient
- Mailgun happy path to known recipient

Expected result:
- request accepted
- `@emailgpt.io` recipient passes validation
- recipient agent is found
- email is stored
- webhook fanout logic is eligible to run

### 4.2 Negative path scenarios
- SendGrid unknown recipient
- Mailgun unknown recipient

Expected result:
- request accepted but explicitly handled as recipient-not-found
- no silent drop from the operator perspective
- no false success claiming full delivery to an agent

## 5. Pre-Run Requirements

Before replaying:
- confirm backend is running and reachable
- confirm target endpoint is correct:
  - `/inbound/sendgrid`
  - `/inbound/mailgun`
- confirm a known active agent email exists for `test-agent@emailgpt.io` or replace the replay recipient with a real active agent address
- confirm logs and DB are visible during the replay

## 6. How to Run Replays

## 6.1 SendGrid happy path replay

```bash
curl -i -X POST "http://localhost:3000/inbound/sendgrid" \
  -H "Content-Type: application/json" \
  --data @backend/testdata/inbound-replay/sendgrid-happy-path.json
```

## 6.2 SendGrid unknown-recipient replay

```bash
curl -i -X POST "http://localhost:3000/inbound/sendgrid" \
  -H "Content-Type: application/json" \
  --data @backend/testdata/inbound-replay/sendgrid-unknown-recipient.json
```

## 6.3 Mailgun happy path replay

If Mailgun verification is off:

```bash
curl -i -X POST "http://localhost:3000/inbound/mailgun" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  --data-urlencode "timestamp=1714720000" \
  --data-urlencode "token=test-token-123" \
  --data-urlencode "signature=REPLACE_WITH_VALID_SIGNATURE_IF_MAILGUN_VERIFICATION_ENABLED" \
  --data-urlencode "sender=External Sender <sender@example.com>" \
  --data-urlencode "recipient=test-agent@emailgpt.io" \
  --data-urlencode "subject=Test Subject" \
  --data-urlencode "body-plain=Hello from Mailgun replay pack. Please summarize this message." \
  --data-urlencode "body-html=<p>Hello from <strong>Mailgun</strong> replay pack. Please summarize this message.</p>" \
  --data-urlencode 'message-headers=[["Message-Id","<mg-test-1@example.com>"],["In-Reply-To","<thread-root@example.com>"]]'
```

## 6.4 Mailgun unknown-recipient replay

```bash
curl -i -X POST "http://localhost:3000/inbound/mailgun" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  --data-urlencode "timestamp=1714720001" \
  --data-urlencode "token=test-token-456" \
  --data-urlencode "signature=REPLACE_WITH_VALID_SIGNATURE_IF_MAILGUN_VERIFICATION_ENABLED" \
  --data-urlencode "sender=External Sender <sender@example.com>" \
  --data-urlencode "recipient=missing-agent@emailgpt.io" \
  --data-urlencode "subject=Unknown Recipient Test" \
  --data-urlencode "body-plain=This should exercise the recipient-not-found path." \
  --data-urlencode "body-html=<p>This should exercise the recipient-not-found path.</p>" \
  --data-urlencode 'message-headers=[["Message-Id","<mg-test-unknown@example.com>"]]'
```

## 7. Optional: Generate Real Mailgun Signature

If signature verification is enabled, compute:

```bash
python3 - <<'PY'
import hmac, hashlib
api_key = "YOUR_MAILGUN_API_KEY"
timestamp = "1714720000"
token = "test-token-123"
print(hmac.new(api_key.encode(), (timestamp + token).encode(), hashlib.sha256).hexdigest())
PY
```

Replace the `signature` field with the computed value.

## 8. Validation Checks

For each replay, verify these in order.

### 8.1 Transport and status
- request reaches the correct endpoint
- happy-path requests return HTTP 200
- invalid domain cases should return HTTP 400 only if recipient domain is not `@emailgpt.io`
- Mailgun returns HTTP 401 if signature verification is enabled and signature is wrong

### 8.2 Parse success
For happy path:
- `from` is normalized correctly
- recipient is normalized correctly
- subject defaults only if omitted
- text/html bodies are captured as expected

### 8.3 Persistence
For known-recipient happy path:
- one email row is inserted
- inserted row contains correct `subject`, body, and metadata
- metadata includes external sender and raw headers

### 8.4 Recipient handling
For unknown recipient:
- response is explicit
- logs clearly show recipient not found
- no false route/execution path occurs

### 8.5 Routing readiness
If EMA-79 telemetry or follow-on integration is present, verify:
- `inboundEmailId` can be tied forward
- `correlationId` and `providerMessageId` exist if implemented
- routing payload build or fallback/reject signal is visible

## 9. Success Criteria

Replay validation is successful when:
- SendGrid happy path produces one stored inbound email for a valid active recipient
- Mailgun happy path does the same under the correct signature mode
- unknown-recipient cases are explicit and non-silent
- logs and DB let the operator explain what happened without guesswork
- no duplicate persistence occurs from a single manual replay

## 10. Failure Interpretation Guide

| Symptom | Likely cause | Next action |
|---|---|---|
| 401 on Mailgun replay | invalid signature with verification enabled | recompute signature or disable verification in dev |
| 400 invalid recipient domain | replay recipient not in `@emailgpt.io` | fix recipient address |
| 200 with recipient not found | test address not registered | use a real active agent address for happy path |
| 500 from endpoint | parser/db/runtime issue | inspect app logs and DB immediately |
| request accepted but no DB row | persistence bug | escalate as critical intake defect |

## 11. Recommended First Replay Order

1. SendGrid happy path
2. SendGrid unknown recipient
3. Mailgun happy path with correct verification mode
4. Mailgun unknown recipient

This order isolates JSON-path parsing first, then form-path parsing.

## 12. Next Step After Access Lands

Once provider and DNS access are available:
- run EMA-90 cutover checklist
- immediately run this replay pack against the live/staging webhook endpoints
- use EMA-97 incident checklist if any replay diverges from expected behavior

This replay pack gives the team a concrete, implementation-ready way to validate inbound webhook handling immediately after access is granted.