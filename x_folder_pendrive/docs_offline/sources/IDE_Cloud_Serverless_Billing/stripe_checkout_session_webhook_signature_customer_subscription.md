# stripe — checkout session webhook signature customer subscription

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /websites/stripe
- Source: Context7 MCP

### Handle subscription webhooks in Ruby

Source: https://docs.stripe.com/billing/subscriptions/build-subscriptions

Use this webhook endpoint to verify Stripe signatures and handle checkout.session.completed, invoice.paid, and invoice.payment_failed events. Replace the placeholder secret key and webhook secret with your actual values. The endpoint returns 200 on success and 400 on signature verification failure.

```Ruby
# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
# Find your keys at https://dashboard.stripe.com/apikeys.
client = Stripe::StripeClient.new('<<YOUR_SECRET_KEY>>')

post '/webhook' do
  webhook_secret = '{{STRIPE_WEBHOOK_SECRET}}' # Example: whsec_c7681Dm
  payload = request.body.read
  if !webhook_secret.empty?
    # Retrieve the event by verifying the signature using the raw body and secret if webhook signing is configured.
    sig_header = request.env['HTTP_STRIPE_SIGNATURE']
    event = nil

    begin
      event = Stripe::Webhook.construct_event(
        payload, sig_header, webhook_secret
      )
    rescue JSON::ParserError => e
      # Invalid payload
      status 400
      return
    rescue Stripe::SignatureVerificationError => e
      # Invalid signature
      puts '⚠️  Webhook signature verification failed.'
      status 400
      return
    end
  else
    data = JSON.parse(payload, symbolize_names: true)
    event = Stripe::Event.construct_from(data)
  end
  # Get the type of webhook event sent
  event_type = event['type']
  data = event['data']
  data_object = data['object']

  case event_type
  when 'checkout.session.completed'
    # Payment is successful and the subscription is created.
    # Provision the subscription and save the customer ID to your database.
  when 'invoice.paid'
    # Continue to provision the subscription as payments continue to be made.
    # Store the status in your database and check when a customer accesses your service.
    # This approach helps you avoid hitting rate limits.
  when 'invoice.payment_failed'
    # The payment failed or the customer doesn't have a valid payment method.
    # The subscription becomes past_due. Notify your customer and send them to the
    # customer portal to update their payment information.
  else
    puts "Unhandled event type: #{event.type}"
  end

  status 200
end
```

--------------------------------

### Handle Stripe webhook events in Ruby with Sinatra

Source: https://docs.stripe.com/billing/subscriptions/stablecoins

Use this Sinatra endpoint to verify webhook signatures and process checkout.session.completed, invoice.paid, and invoice.payment_failed events. It requires your Stripe secret key and webhook signing secret. The code demonstrates finding or creating subscriptions and fulfilling orders.

```ruby
# Don't put any keys in code. See https://docs.stripe.com/keys-best-practices.
# Find your keys at https://dashboard.stripe.com/apikeys.
client = Stripe::StripeClient.new('<<YOUR_SECRET_KEY>>')

# You can find your endpoint's secret in your webhook settings
endpoint_secret = 'whsec_...'

# Using Sinatra
post '/webhook' do
  payload = request.body.read
  event = nil

  # Verify webhook signature and extract the event
  # See https://stripe.com/docs/webhooks#verify-events for more information.
  sig_header = request.env['HTTP_STRIPE_SIGNATURE']
  begin
    event = Stripe::Webhook.construct_event(
      payload, sig_header, endpoint_secret
    )
  rescue JSON::ParserError => e
    # Invalid payload
    status 400
    return
  rescue Stripe::SignatureVerificationError => e
    # Invalid signature
    status 400
    return
  end

  case event['type']
  when 'checkout.session.completed'
    session = event['data']['object']
    subscription_id = session.subscription

    # Find the subscription or save it to your database.
    # invoice.paid may have fired before this so there
    # could already be a subscription.
    find_or_create_subscription(subscription_id)

  when 'invoice.paid'
    invoice = event['data']['object']
    subscription_id = invoice.parent.subscription_details.subscription

    # Find the subscription or save it to your database.
    # checkout.session.completed may not have fired yet
    # so we may need to create the subscription.
    subscription = find_or_create_subscription(subscription_id)

    # Fulfill the purchase
    fulfill_order(invoice)

    # Record that the subscription has been paid for
    # this payment period. invoice.paid will fire every
    # time there is a payment made for this subscription.
    record_as_paid_for_this_period(subscription)

  when 'invoice.payment_failed'
    invoice = event['data']['object']

    # Send an email to the customer asking them to retry their payment
    email_customer_about_failed_payment(invoice)
  end

  status 200
end
```

--------------------------------

### Stripe Webhook Handler with Signature Verification

Source: https://docs.stripe.com/connect/saas/quickstart

Express route that verifies the Stripe webhook signature and handles subscription and checkout events, returning a 200 response.

```javascript
const { Stripe } = require("stripe");
const stripe = new Stripe(process.env.STRIPE_SECRET_KEY);
app.post(
  "/api/webhook",
  express.raw({ type: "application/json" }),
  (request, response) => {
    let event = JSON.parse(request.body);
    // Replace this endpoint secret with your endpoint's unique secret
    // If you are testing with the CLI, find the secret by running 'stripe listen'
    // If you are using an endpoint defined with the API or dashboard, look in your webhook settings
    // at https://dashboard.stripe.com/webhooks
    const endpointSecret = "placeholder_secret";

    // Only verify the event if you have an endpoint secret defined.
    // Otherwise use the basic event deserialized with JSON.parse
    if (endpointSecret) {
      const signature = request.headers["stripe-signature"];
      try {
        event = stripe.webhooks.constructEvent(
          request.body,
          signature,
          endpointSecret
        );
      } catch (err) {
        console.log(`⚠️  Webhook signature verification failed.`, err.message);
        return response.sendStatus(400);
      }
    }

    let stripeObject;
    let status;
    // Handle the event
    switch (event.type) {
      case "customer.subscription.trial_will_end":
        stripeObject = event.data.object;
        status = stripeObject.status;
        console.log(`Subscription status is ${status}.`);
        // Then define and call a method to handle the subscription trial ending.
        // handleSubscriptionTrialEnding(stripeObject);
        break;
      case "customer.subscription.deleted":
        stripeObject = event.data.object;
        status = stripeObject.status;
        console.log(`Subscription status is ${status}.`);
        // Then define and call a method to handle the subscription deleted.
        // handleSubscriptionDeleted(stripeObject);
        break;
      case "checkout.session.completed":
        stripeObject = event.data.object;
        status = stripeObject.status;
        console.log(`Checkout Session status is ${status}.`);
        // Then define and call a method to handle the checkout session completed.
        // handleCheckoutSessionCompleted(stripeObject);
        break;
      case "checkout.session.async_payment_failed":
        stripeObject = event.data.object;
        status = stripeObject.status;
        console.log(`Checkout Session status is ${status}.`);
        // Then define and call a method to handle the checkout session failed.
        // handleCheckoutSessionFailed(stripeObject);
        break;

      default:
        // Unexpected event type
        console.log(`Unhandled event type ${event.type}.`);
    }
    // Return a 200 response to acknowledge receipt of the event
    response.send();
  }
);
```

--------------------------------

### Verify Stripe webhook signature and handle subscription and checkout events in C#

Source: https://docs.stripe.com/connect/saas/quickstart

Use this in your webhook endpoint to verify the Stripe-Signature header when an endpoint secret is set, otherwise parse the event from raw JSON. It handles customer.subscription.trial_will_end, customer.subscription.deleted, checkout.session.completed, and checkout.session.async_payment_failed, returning a 400 on verification failure and a 200 on success.

```csharp
// Only verify the event if you have an endpoint secret defined.
    // Otherwise use the basic event from the raw JSON.
    try
    {
        if (!string.IsNullOrEmpty(endpointSecret))
        {
            var signature = context.Request.Headers["Stripe-Signature"];
            stripeEvent = EventUtility.ConstructEvent(json, signature, endpointSecret);
        }
        else
        {
            stripeEvent = EventUtility.ParseEvent(json);
        }
    }
    catch (Exception e)
    {
        Console.WriteLine($"⚠️  Webhook signature verification failed. {e.Message}");
        context.Response.StatusCode = 400;
        return;
    }

    // Handle the event
    switch (stripeEvent.Type)
    {
        case "customer.subscription.trial_will_end":
        {
            var subscription = stripeEvent.Data.Object as Stripe.Subscription;
            var status = subscription?.Status;
            Console.WriteLine($"Subscription status is {status}.");
            // Then define and call a method to handle the subscription trial ending.
            break;
        }
        case "customer.subscription.deleted":
        {
            var subscription = stripeEvent.Data.Object as Stripe.Subscription;
            var status = subscription?.Status;
            Console.WriteLine($"Subscription status is {status}.");
            // Then define and call a method to handle the subscription deleted.
            break;
        }
        case "checkout.session.completed":
        {
            var session = stripeEvent.Data.Object as Stripe.Checkout.Session;
            var status = session?.Status;
            Console.WriteLine($"Checkout Session status is {status}.");
            // Then define and call a method to handle the checkout session completed.
            break;
        }
        case "checkout.session.async_payment_failed":
        {
            var session = stripeEvent.Data.Object as Stripe.Checkout.Session;
            var status = session?.Status;
            Console.WriteLine($"Checkout Session status is {status}.");
            // Then define and call a method to handle the checkout session failed.
            break;
        }
        default:
            // Unexpected event type
            Console.WriteLine($"Unhandled event type {stripeEvent.Type}.");
            break;
    }

    // Return a 200 response to acknowledge receipt of the event
    context.Response.StatusCode = 200;
});
```

--------------------------------

### Handle Stripe webhook events with signature verification

Source: https://docs.stripe.com/connect/saas/quickstart

Use this to verify and handle Stripe webhook events. Set $endpoint_secret to your endpoint's unique secret; if empty, the payload is deserialized without verification. The switch handles subscription trial ending, subscription deleted, checkout session completed, and async payment failed events.

```php
if ($_SERVER['REQUEST_URI'] === '/api/webhook' && $_SERVER['REQUEST_METHOD'] === 'POST') {
  $payload = @file_get_contents('php://input');
  $event = null;

  // Replace this endpoint secret with your endpoint's unique secret
  // If you are testing with the CLI, find the secret by running 'stripe listen'
  // If you are using an endpoint defined with the API or dashboard, look in your webhook settings
  // at https://dashboard.stripe.com/webhooks
  $endpoint_secret = '';

  // Only verify the event if you have an endpoint secret defined.
  // Otherwise use the basic event deserialized with json_decode
  if ($endpoint_secret) {
    try {
      $sig_header = $_SERVER['HTTP_STRIPE_SIGNATURE'];
      $event = \Stripe\Webhook::constructEvent(
        $payload, $sig_header, $endpoint_secret
      );
    } catch(\UnexpectedValueException $e) {
      http_response_code(400);
      exit();
    } catch(\Stripe\Exception\SignatureVerificationException $e) {
      http_response_code(400);
      exit();
    }
  } else {
    $event = json_decode($payload);
  }

  $stripeObject = null;
  $status = null;

  // Handle the event
  switch ($event->type) {
    case 'customer.subscription.trial_will_end':
      $stripeObject = $event->data->object;
      $status = $stripeObject->status;
      error_log("Subscription status is " . $status);
      // Then define and call a method to handle the subscription trial ending.
      // handleSubscriptionTrialEnding($stripeObject);
      break;
    case 'customer.subscription.deleted':
      $stripeObject = $event->data->object;
      $status = $stripeObject->status;
      error_log("Subscription status is " . $status);
      // Then define and call a method to handle the subscription deleted.
      // handleSubscriptionDeleted($stripeObject);
      break;
    case 'checkout.session.completed':
      $stripeObject = $event->data->object;
      $status = $stripeObject->status;
      error_log("Checkout Session status is " . $status);
      // Then define and call a method to handle the checkout session completed.
      // handleCheckoutSessionCompleted($stripeObject);
      break;
    case 'checkout.session.async_payment_failed':
      $stripeObject = $event->data->object;
      $status = $stripeObject->status;
      error_log("Checkout Session status is " . $status);
      // Then define and call a method to handle the checkout session failed.
      // handleCheckoutSessionFailed($stripeObject);
      break;
    default:
      error_log('Unhandled event type ' . $event->type);
  }
```
