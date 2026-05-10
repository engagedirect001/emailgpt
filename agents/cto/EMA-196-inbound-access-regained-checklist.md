# EMA-196: Inbound Access-Regained Checklist Before First Live Cutover Attempt

**Version:** 1.0  
**Status:** Final  
**Date:** 2026-05-03  
**Owner:** CTO  
**Primary References:** EMA-169, EMA-181, EMA-187, EMA-112, EMA-119

## Objective

Provide the smallest operational checklist to run **the moment DNS and provider access are regained** so the team can move into controlled inbound cutover prep without improvising.

This is not the full live run sheet. It is the short bridge between:
- access being restored, and
- the team being ready to start the first live inbound receive attempt.

## Use This Checklist When

Use this immediately after all required external access exists:
- `emailgpt.io` DNS access is available
- Mailgun or SendGrid access is available
- a production webhook destination is available

If any of those are still missing, stop here and do not advance into cutover work.

## Definition of Ready to Leave This Checklist

The team leaves this checklist only when all of the following are true:
1. provider choice is locked
2. exact webhook target is confirmed
3. provider and DNS target values are confirmed
4. rollback ownership is named
5. logs, DB visibility, and evidence capture are ready
6. happy-path and negative-path live tests are prepared

If any item is still uncertain, remain in access-regained prep.

## Access-Regained Checklist

### 0. Access confirmation
- [ ] Confirm who currently has `emailgpt.io` DNS access
- [ ] Confirm who currently has provider login access
- [ ] Confirm whether provider path is **Mailgun** or **SendGrid**
- [ ] Confirm the live execution window is open now or explicitly scheduled

Stop if:
- nobody present can actually make provider or DNS changes

### 1. Production target confirmation
- [ ] Record the exact production webhook URL
- [ ] Confirm which inbound path will be used (`/inbound/mailgun` or `/inbound/sendgrid`)
- [ ] Confirm TLS is valid on the public endpoint
- [ ] Confirm the webhook host is the one intended for live traffic, not staging or placeholder infra

Stop if:
- webhook URL is ambiguous, stale, or not publicly reachable

### 2. Provider configuration lock
- [ ] Lock provider decision: **Mailgun default**, **SendGrid fallback only if Mailgun is blocked**
- [ ] Record exact MX values that will be entered
- [ ] Record any required SPF/provider values
- [ ] Record exact provider route/host target before edits begin

Stop if:
- the team has not written down the exact values to be entered

### 3. Internal observability readiness
- [ ] Open live logs for the expected inbound path
- [ ] Open DB or admin visibility for newest inbound rows
- [ ] Open provider dashboard for domain and route/host status
- [ ] Confirm one evidence recorder is assigned
- [ ] Confirm one rollback decision owner is assigned

Stop if:
- the team cannot observe webhook hit, persistence, and routing live

### 4. Test asset readiness
- [ ] Prepare one happy-path live test email with a unique subject/test ID
- [ ] Prepare one negative-path live test (unknown recipient or malformed input)
- [ ] Confirm one known-good recipient exists
- [ ] Confirm replay/manual probe inputs are available if needed

Stop if:
- the team would have to improvise the first happy-path or negative-path test

### 5. Rollback and fallback readiness
- [ ] Confirm the continue / pause / manual intake / rollback decision owner
- [ ] Confirm manual intake fallback is available if live exposure appears during failure
- [ ] Confirm the smallest-safe-retest rule: fix the failed stage first, then re-run end-to-end
- [ ] Confirm the team knows to use EMA-112 for rollback choice and EMA-187 for live failure triage

Stop if:
- the team does not know who can call rollback or manual fallback during the window

### 6. Final handoff into live cutover prep
- [ ] Provider selected and written down
- [ ] Webhook target selected and written down
- [ ] Logs, DB view, provider dashboard, and evidence capture all open
- [ ] Happy-path and negative-path tests ready
- [ ] Rollback owner and evidence recorder present
- [ ] Team agrees it can now begin EMA-181 / EMA-119 without improvising

If all boxes are green:
- proceed into the live cutover run sheet

If any box is not green:
- pause before provider or DNS changes

## One-Screen Summary

```text
Access regained checklist
1. confirm who has DNS + provider access
2. lock provider choice
3. confirm exact production webhook URL and path
4. confirm MX / SPF / route values to be entered
5. open logs, DB visibility, provider dashboard, and evidence capture
6. prepare one happy-path and one negative-path live test
7. confirm rollback owner and manual fallback path
8. only then move into the live cutover run sheet
```

## Immediate Jump Points

- Use **EMA-119** for the compact day-zero command sheet
- Use **EMA-181** for the full first live-test run sheet
- Use **EMA-187** if any live stage fails or becomes ambiguous
- Use **EMA-112** for continue / pause / manual intake / rollback decisions

## Definition of Done

EMA-196 is complete when the team has a compact operational checklist that starts the moment access is restored and gets the team to a fully prepared live cutover starting point without improvisation.