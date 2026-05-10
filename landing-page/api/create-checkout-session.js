// Stripe Checkout Session API
// Deploy as: Vercel Serverless Function or Next.js API Route

const stripe = require('stripe')(process.env.STRIPE_SECRET_KEY);

// Price IDs - Create these in Stripe Dashboard first
const PRICE_IDS = {
  pro: process.env.STRIPE_PRICE_PRO,      // $49/mo
  scale: process.env.STRIPE_PRICE_SCALE   // $199/mo
};

export default async function handler(req, res) {
  if (req.method !== 'POST') {
    return res.status(405).json({ error: 'Method not allowed' });
  }

  try {
    const { priceId } = req.body;
    
    // Validate price ID
    const validPrices = Object.values(PRICE_IDS);
    if (!validPrices.includes(priceId)) {
      return res.status(400).json({ error: 'Invalid price ID' });
    }

    // Create Stripe Checkout Session
    const session = await stripe.checkout.sessions.create({
      mode: 'subscription',
      payment_method_types: ['card'],
      line_items: [
        {
          price: priceId,
          quantity: 1,
        },
      ],
      success_url: `${process.env.NEXT_PUBLIC_URL}/success?session_id={CHECKOUT_SESSION_ID}`,
      cancel_url: `${process.env.NEXT_PUBLIC_URL}/#pricing`,
      // Collect customer email
      customer_email: req.body.email || undefined,
      // Allow promotion codes
      allow_promotion_codes: true,
      // Billing address collection
      billing_address_collection: 'required',
      // Metadata for webhook processing
      metadata: {
        source: 'landing_page',
        plan: priceId === PRICE_IDS.pro ? 'pro' : 'scale'
      }
    });

    res.status(200).json({ sessionId: session.id });
  } catch (error) {
    console.error('Stripe checkout error:', error);
    res.status(500).json({ error: 'Failed to create checkout session' });
  }
}
