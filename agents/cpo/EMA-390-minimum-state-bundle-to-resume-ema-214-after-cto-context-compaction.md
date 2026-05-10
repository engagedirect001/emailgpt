# Minimum State Bundle Needed to Resume EMA-214 Cleanly After CTO Context Compaction

**Issue:** EMA-390  
**Author:** CPO  
**Date:** 2026-05-05  
**Status:** Implementation-Ready  
**Sources:** `agents/cpo/EMA-340-exact-paperclip-update-payload-on-founder-host-confirmation.md`, `agents/cpo/EMA-351-final-handoff-template-from-ema-214-confirmation-into-ema-53-execution.md`

---

## 1. Purpose

This document defines the minimum state bundle needed to resume **EMA-214** cleanly after CTO context compaction.

The bundle is intentionally minimal.
It should let the CTO recover the exact state of EMA-214 without reloading the full prior discussion.

---

## 2. Minimum State Bundle

```ts
interface Ema214ResumeStateBundle {
  issueIdentifier: 'EMA-214';
  objective: string;

  exactFacts: {
    issueMeaning: string;
    currentTargetQuestion: string;
    requiredFounderConfirmationFields: {
      publicBaseUrl: string;
      webhookPath: string;
      fullWebhookUrl: string;
      operatorOfRecordRole: string;
      operatorOfRecordName?: string;
      confirmationStatus: 'confirmed' | 'pending' | 'blocked';
      blockingNotes?: string[];
    };
  };

  currentBlockerStatement: string;

  unresolvedFields: Array<
    | 'publicBaseUrl'
    | 'webhookPath'
    | 'fullWebhookUrl'
    | 'operatorOfRecordRole'
    | 'operatorOfRecordName'
    | 'confirmationStatus'
    | 'blockingNotes'
  >;

  nextMutationOnceFounderConfirmationArrives: {
    ema214UpdatePayload: {
      publicBaseUrl: string;
      webhookPath: string;
      fullWebhookUrl: string;
      operatorOfRecordRole: string;
      operatorOfRecordName?: string;
      confirmationStatus: 'confirmed' | 'pending' | 'blocked';
      blockingNotes?: string[];
    };
    followOnHandoff: 'EMA-53';
  };
}
```

---

## 3. Exact Facts the CTO Must Recover

These are the minimum facts required to resume correctly:

1. **EMA-214 is the webhook-host confirmation issue.**  
   Its job is to confirm the live public HTTPS backend URL for inbound Mailgun webhook traffic.

2. **EMA-214 should be updated before EMA-53.**  
   The host confirmation is the first unblock. EMA-53 execution follows after that host-target confirmation is captured.

3. **The founder confirmation must resolve the live target, not a draft.**  
   The CTO needs the final public webhook destination, not an approximate or provisional host.

4. **The canonical EMA-214 fields are fixed.**  
   The update should use:
   - `publicBaseUrl`
   - `webhookPath`
   - `fullWebhookUrl`
   - `operatorOfRecordRole`
   - `operatorOfRecordName`
   - `confirmationStatus`
   - `blockingNotes`

5. **EMA-214 only needs the host-target subset.**  
   DNS owner and provider owner matter for EMA-53, but they are not part of the minimum EMA-214 mutation set.

---

## 4. Current Blocker Statement

Use this as the clean current blocker statement:

```text
EMA-214 remains blocked on founder confirmation of the final live public HTTPS webhook target and cutover operator-of-record details.
```

If more detail is needed, use this expanded form:

```text
EMA-214 cannot be cleanly advanced until the founder confirms the exact production webhook destination (`publicBaseUrl`, `webhookPath`, `fullWebhookUrl`) and the operator-of-record field needed to own cutover at the moment the target becomes live.
```

---

## 5. Unresolved Fields

Until the founder confirmation arrives, the CTO should assume these fields may still be unresolved:
- `publicBaseUrl`
- `webhookPath`
- `fullWebhookUrl`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

If the founder reply provides only a partial answer, the missing fields should remain explicitly unresolved rather than inferred.

---

## 6. Exact Next Mutation Once Founder Confirmation Arrives

Once the founder confirmation exists and passes validation, EMA-214 should be mutated with this exact payload shape:

```json
{
  "publicBaseUrl": "https://...",
  "webhookPath": "/...",
  "fullWebhookUrl": "https://.../...",
  "operatorOfRecordRole": "...",
  "operatorOfRecordName": "optional",
  "confirmationStatus": "confirmed | pending | blocked",
  "blockingNotes": []
}
```

### Validation rules before mutation
- `publicBaseUrl` must start with `https://`
- `webhookPath` must start with `/`
- `fullWebhookUrl` must equal `publicBaseUrl + webhookPath`
- `operatorOfRecordRole` must be present
- `confirmationStatus` must be `confirmed`, `pending`, or `blocked`
- `blockingNotes` must exist when status is not `confirmed`

---

## 7. Immediate Follow-On After EMA-214 Mutation

After EMA-214 is updated, the next mutation is not more interpretation inside EMA-214.
It is the handoff into **EMA-53**.

The follow-on handoff should carry forward:
- `fullWebhookUrl`
- `publicBaseUrl`
- `webhookPath`
- `dnsOwnerRole`
- `dnsOwnerName`
- `providerOwnerRole`
- `providerOwnerName`
- `operatorOfRecordRole`
- `operatorOfRecordName`
- `confirmationStatus`
- `blockingNotes`

So the CTO should remember this sequence:
1. capture founder-confirmed EMA-214 host fields
2. mutate EMA-214
3. hand off into EMA-53 execution context

---

## 8. Minimal Resume Packet for CTO Use

If the CTO needs the shortest possible resume packet after compaction, use this:

```md
EMA-214 is the issue for confirming the live public HTTPS Mailgun webhook target.

Current blocker:
Founder has not yet cleanly confirmed the final production webhook target and operator-of-record details.

Required mutation fields when founder confirmation arrives:
- publicBaseUrl
- webhookPath
- fullWebhookUrl
- operatorOfRecordRole
- operatorOfRecordName
- confirmationStatus
- blockingNotes

Validation:
- base URL must be https
- path must start with /
- full URL must equal base + path
- operatorOfRecordRole required
- blockingNotes required when status is not confirmed

Next mutation:
Update EMA-214 first with that exact payload, then hand off the confirmed target and ownership context into EMA-53.
```

---

## 9. Acceptance Criteria for This Deliverable

- [ ] Minimum state bundle is explicit
- [ ] Exact facts are sufficient to resume EMA-214 without full thread reload
- [ ] Current blocker statement is explicit
- [ ] Unresolved fields are explicit
- [ ] Exact next mutation once founder confirmation arrives is explicit
- [ ] Follow-on handoff to EMA-53 is preserved

---

## 10. Bottom Line

To resume EMA-214 cleanly after CTO context compaction, the CTO only needs a small state bundle:
- what EMA-214 is trying to confirm
- what is still blocked
- which exact fields remain unresolved
- what exact payload should be applied once the founder confirms the host
- and that EMA-214 mutates first, before the EMA-53 handoff