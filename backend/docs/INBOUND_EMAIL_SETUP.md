# EmailGPT Inbound Email Setup

## Overview

Primary public domain: `hireagentops.com`
Legacy internal domain: `emailgpt.io`

Important: the inbound webhook target must point to the actual EmailGPT API host. At the moment, `hireagentops.com` is not the working API hostname for this deployment, so do not use it as the Resend webhook target unless DNS and nginx are explicitly configured for it.

To receive emails at `*@hireagentops.com` or `*@emailgpt.io`, we need to:
1. Configure MX records for the public domain
2. Set up an email service to receive and forward
3. Point the service webhook to our API

## Option 1: Mailgun (Recommended)

### Step 1: Add Domain to Mailgun

1. Log into Mailgun → Sending → Domains → Add New Domain
2. Add `emailgpt.io`
3. Mailgun will provide DNS records

### Step 2: Configure DNS Records

Add these records at your DNS provider (Cloudflare, Route53, etc.):

```
# MX Records (for receiving)
emailgpt.io    MX    10    mxa.mailgun.org
emailgpt.io    MX    10    mxb.mailgun.org

# TXT Records (for sending/verification)
emailgpt.io    TXT   "v=spf1 include:mailgun.org ~all"

# CNAME for tracking (optional)
email.emailgpt.io    CNAME    mailgun.org
```

### Step 3: Set Up Routes (Inbound)

In Mailgun → Receiving → Routes → Create Route:

- **Expression Type**: Match Recipient
- **Recipient**: `.*@emailgpt.io`
- **Actions**: 
  - Forward: `https://YOUR_API_URL/inbound/mailgun`
  - Stop: Yes

### Step 4: Configure Backend

Set environment variable:
```
MAILGUN_API_KEY=your-mailgun-api-key
```

---

## Option 2: SendGrid

### Step 1: Set Up Inbound Parse

1. Log into SendGrid → Settings → Inbound Parse
2. Add Host/URL: 
   - Host: `emailgpt.io`
   - URL: `https://YOUR_API_URL/inbound/sendgrid`

### Step 2: Configure DNS

```
emailgpt.io    MX    10    mx.sendgrid.net
```

### Step 3: Verify Domain

Follow SendGrid's domain authentication process.

---

## Option 3: AWS SES

### Step 1: Verify Domain

1. AWS Console → SES → Verified Identities → Create Identity
2. Select Domain, enter `emailgpt.io`
3. Add the provided DNS records

### Step 2: Set Up Receipt Rules

1. SES → Email Receiving → Create Rule Set
2. Add Rule:
   - Recipient: `emailgpt.io`
   - Action: Invoke Lambda (to forward to our API) or S3 + SNS

### Step 3: DNS Records

```
emailgpt.io    MX    10    inbound-smtp.us-east-1.amazonaws.com
```

---

## Testing

Once configured, test with:

```bash
# Send a test email
echo "Test email body" | mail -s "Test Subject" test-agent@emailgpt.io

# Or use any email client to send to a registered agent address
```

Check the backend logs for incoming webhook calls.

## Webhook Endpoints

- **Mailgun**: `POST /inbound/mailgun`
- **SendGrid**: `POST /inbound/sendgrid`
- **Resend**: `POST /inbound/resend`

For this deployment, the currently working public API host is the nginx-backed host on this server, for example:
- `https://api.76.13.102.74.nip.io/inbound/resend`
- or `http://api.76.13.102.74.sslip.io/inbound/resend`

Do not point Resend at `https://hireagentops.com/inbound/resend` unless that domain is moved to this server and given a matching nginx vhost.

All endpoints:
- Parse the incoming email
- Find the recipient agent by email
- Store the email in the database
- Trigger any registered webhooks for that agent

## Troubleshooting

1. **No emails arriving**: Check MX record propagation with `dig emailgpt.io MX`
2. **Webhook not called**: Check email service logs for delivery attempts
3. **401 errors**: Verify webhook signature configuration
4. **Recipient not found**: Ensure agent is registered with that exact email address
