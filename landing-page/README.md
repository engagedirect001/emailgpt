# EmailGPT Landing Page

Landing page with Stripe checkout integration for EmailGPT.

## Files

- `index.html` - Main landing page (Hero, How it Works, Pricing, CTA)
- `api/create-checkout-session.js` - Stripe checkout session API
- `api/stripe-webhook.js` - Stripe webhook handler
- `vercel.json` - Vercel deployment configuration
- `package.json` - Dependencies

## Deployment Steps

### 1. Stripe Setup (Required First)

In Stripe Dashboard (https://dashboard.stripe.com):

1. **Create Products:**
   - Pro Plan: $49/month subscription
   - Scale Plan: $199/month subscription

2. **Get Price IDs:**
   - Copy the `price_xxx` IDs for each plan

3. **Get API Keys:**
   - Publishable key: `pk_live_xxx` (for frontend)
   - Secret key: `sk_live_xxx` (for backend)

4. **Set up Webhook:**
   - Add endpoint: `https://emailgpt.io/api/stripe-webhook`
   - Select events: `checkout.session.completed`, `customer.subscription.*`, `invoice.payment_failed`
   - Copy webhook signing secret: `whsec_xxx`

### 2. Update Frontend

In `index.html`, replace:
```javascript
const STRIPE_PUBLISHABLE_KEY = 'pk_live_YOUR_KEY';
const PRICES = {
    pro: 'price_YOUR_PRO_PRICE_ID',
    scale: 'price_YOUR_SCALE_PRICE_ID'
};
```

### 3. Deploy to Vercel

```bash
# Install Vercel CLI
npm i -g vercel

# Login
vercel login

# Add secrets
vercel secrets add stripe_secret_key sk_live_xxx
vercel secrets add stripe_webhook_secret whsec_xxx
vercel secrets add stripe_price_pro price_xxx
vercel secrets add stripe_price_scale price_xxx

# Deploy
cd landing-page
vercel --prod
```

### 4. Configure Domain

1. In Vercel Dashboard, add custom domain `emailgpt.io`
2. Update DNS records as instructed
3. SSL will be provisioned automatically

### 5. Test Checkout Flow

1. Use Stripe test mode first (`pk_test_xxx`, `sk_test_xxx`)
2. Test card: `4242 4242 4242 4242`
3. Verify webhook events in Stripe Dashboard
4. Switch to live keys when ready

## Environment Variables

| Variable | Description |
|----------|-------------|
| `STRIPE_SECRET_KEY` | Stripe secret key (sk_live_xxx) |
| `STRIPE_WEBHOOK_SECRET` | Webhook signing secret (whsec_xxx) |
| `STRIPE_PRICE_PRO` | Pro plan price ID |
| `STRIPE_PRICE_SCALE` | Scale plan price ID |
| `NEXT_PUBLIC_URL` | Site URL (https://emailgpt.io) |

## Post-Deployment TODO

- [ ] Implement user provisioning in webhook handler
- [ ] Set up email notifications (welcome, payment failed)
- [ ] Add analytics (Plausible, Fathom, or GA4)
- [ ] Connect to EmailGPT backend for account creation
