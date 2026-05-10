// Stripe Webhook Handler
// Deploy as: Vercel Serverless Function or Next.js API Route

const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY);

// Disable body parsing for webhook signature verification
export const config = {
  api: {
    bodyParser: false,
  },
};

async function buffer(readable) {
  const chunks = [];
  for await (const chunk of readable) {
    chunks.push(typeof chunk === 'string' ? Buffer.from(chunk) : chunk);
  }
  return Buffer.concat(chunks);
}

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  const buf = await buffer(req);
  const sig = req.headers['stripe-signature'];
  const webhookSecret = process.env.STRIPE_WEBHOOK_SECRET;

  let event;

  try {
    event = stripe.webhooks.constructEvent(buf, sig, webhookSecret);
  } catch (err) {
    console.error('Webhook signature verification failed:', err.message);
    return res.status(400).json({ error: `Webhook Error: ${err.message}` });
  }

  // Handle the event
  switch (event.type) {
    case 'checkout.session.completed': {
      const session = event.data.object;
      console.log('Checkout completed:', session.id);
      
      // TODO: Provision the user's EmailGPT account
      // - Create user in database
      // - Generate API key
      // - Set up agent email domain
      // - Send welcome email
      
      await handleCheckoutComplete(session);
      break;
    }
    
    case 'customer.subscription.created': {
      const subscription = event.data.object;
      console.log('Subscription created:', subscription.id);
      
      // TODO: Update user subscription status
      await handleSubscriptionCreated(subscription);
      break;
    }
    
    case 'customer.subscription.updated': {
      const subscription = event.data.object;
      console.log('Subscription updated:', subscription.id);
      
      // TODO: Handle plan changes, upgrades/downgrades
      await handleSubscriptionUpdated(subscription);
      break;
    }
    
    case 'customer.subscription.deleted': {
      const subscription = event.data.object;
      console.log('Subscription cancelled:', subscription.id);
      
      // TODO: Handle cancellation
      // - Downgrade to free tier
      // - Send retention email
      await handleSubscriptionCancelled(subscription);
      break;
    }
    
    case 'invoice.payment_failed': {
      const invoice = event.data.object;
      console.log('Payment failed:', invoice.id);
      
      // TODO: Handle failed payment
      // - Notify user
      // - Grace period logic
      await handlePaymentFailed(invoice);
      break;
    }
    
    default:
      console.log(`Unhandled event type: ${event.type}`);
  }

  res.status(200).json({ received: true });
}

// Handler functions - implement based on your backend
async function handleCheckoutComplete(session) {
  const customerEmail = session.customer_details?.email;
  const plan = session.metadata?.plan;
  
  console.log(`New ${plan} customer: ${customerEmail}`);
  
  // Implementation:
  // 1. Create user account
  // 2. Generate API key
  // 3. Send welcome email with credentials
}

async function handleSubscriptionCreated(subscription) {
  console.log('Subscription active:', subscription.status);
}

async function handleSubscriptionUpdated(subscription) {
  console.log('Subscription status:', subscription.status);
}

async function handleSubscriptionCancelled(subscription) {
  console.log('Subscription ended');
}

async function handlePaymentFailed(invoice) {
  console.log('Payment failed for:', invoice.customer_email);
}
