# Mailgun Webhook Public Host Verification

**Document ID:** EMA-471  
**Owner:** COO  
**Status:** Draft  
**Created:** 2026-05-05  
**Purpose:** Record the current verification result for the live public HTTPS Mailgun inbound webhook target

---

## Verification Result

**Candidate target tested:** `https://api.emailgpt.io/inbound/mailgun`

**Result:** Not publicly reachable from this run environment because the hostname does not resolve.

Observed evidence:
- `curl -I https://api.emailgpt.io/inbound/mailgun` → `Could not resolve host: api.emailgpt.io`
- `curl GET https://api.emailgpt.io/inbound/mailgun` → `Could not resolve host: api.emailgpt.io`
- `getent hosts api.emailgpt.io` → no result
- TLS certificate fetch could not proceed because DNS resolution failed

---

## Repo Evidence

Current repo evidence points to:
- public base URL used elsewhere: `https://api.emailgpt.io`
- implemented Mailgun inbound route: `/inbound/mailgun`

Supporting references:
- `agents/ceo/EMA-426-mailgun-webhook-url-confirmation.md`
- `backend/src/routes/inbound.ts`
- `backend/docs/INBOUND_EMAIL_SETUP.md`
- `docs/ema-213-inbound-cutover-inputs-handoff.md`

---

## Current Best Conclusion

- The implemented backend path for Mailgun inbound is **`/inbound/mailgun`**.
- The documented candidate public base URL is **`https://api.emailgpt.io`**.
- However, **`api.emailgpt.io` is not currently publicly resolving from this environment**, so the full target cannot be treated as live and externally reachable yet.

---

## Operational Implication

Do **not** treat `https://api.emailgpt.io/inbound/mailgun` as verified-live.

EMA-214 and EMA-53 remain blocked on either:
1. fixing public DNS / public host exposure for `api.emailgpt.io`, or
2. providing a different final public HTTPS base URL that actually resolves publicly.

---

## Next Required Action

Confirm the final public HTTPS base URL that resolves from the public internet, then pair it with:
- `/inbound/mailgun`

Expected final format:
- `https://<public-host>/inbound/mailgun`

---

*Document Version: 1.0*  
*Last Updated: 2026-05-05*
