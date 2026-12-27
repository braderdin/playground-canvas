# lemonsqueezy — checkout api webhook license key subscription

- Category: IDE_Cloud_Serverless_Billing
- Library ID: /websites/lemonsqueezy
- Source: Context7 MCP

### LS webhooks

Source: https://docs.lemonsqueezy.com/migration/digital-fulfillment

## LS webhooks
- Verify `X-Signature`, the hex HMAC-SHA256 of the raw body, in constant time.
- Handle `order_created`, `order_refunded`, `subscription_created`, `subscription_updated`, `subscription_cancelled`, `subscription_resumed`, `subscription_expired`, `subscription_paused`, `subscription_unpaused`, `subscription_plan_changed`, `dispute_created`, `dispute_resolved`, `license_key_created`, `license_key_updated` and `subscription_migrated`.
- `license_key_updated` also fires on activation and deactivation, but doesn’t include the activations. Re-fetch them with `license-key-instances?filter[license_key_id]=<id>` and merge by `identifier`: remove LS activations that LS no longer returns, and keep the ones this app created.
- Disputes, and plan changes to a variant without license keys, change keys without sending `license_key_updated`. On `dispute_created`, `dispute_resolved` and `subscription_plan_changed`, re-fetch the order’s keys with `license-keys?filter[order_id]=<id>`. The order ID is `data.id` for a disputed order, the subscription’s `order_id` for a disputed subscription invoice, and `data.attributes.order_id` for a plan change.
- `subscription_migrated` is the cutover, and LS sends no other webhooks for the move. `data` is the LS subscription, and `meta.migration` has `stripe_subscription_id`, `stripe_customer_id`, `stripe_account_id` and `migrated_at`. If `stripe_account_id` equals STRIPE_ACCOUNT_ID, save the Stripe IDs and switch the subscription and its keys to source `stripe`, without changing keys or activations. Ignore `data.attributes.status`: it usually reads `expired` because LS ended its side, not because the customer cancelled. Events with null Stripe IDs come from test-mode simulations, so skip them.
- LS retries a failed delivery only briefly, and I can resend it from LS’s webhook logs. Also add a way to apply the cutover from the subscription mapping report in the Migration Hub (`ls_subscription_id`, `stripe_subscription_id`, `stripe_customer_id`, `migration_status`) for rows whose `migration_status` is `migrated`.

--------------------------------

### Example subscription_created webhook JSON payload

Source: https://docs.lemonsqueezy.com/guides/developer-guide/webhooks

Shows the structure of a webhook event sent as JSON via POST. The data object is a Subscription object. Custom data added to checkout appears in meta.custom_data.

```json
{
  "meta": {
    "event_name": "subscription_created"
  },
  "type": "subscriptions",
  "id": "1",
  "attributes": {
    "store_id": 1,
    "customer_id": 1,
    "order_id": 1,
    "order_item_id": 1,
    "product_id": 1,
    "variant_id": 1,
    "product_name": "Lemonade",
    "variant_name": "Citrus Blast",
    "user_name": "John Doe",
    "user_email": "johndoe@example.com",
    "status": "active",
    "status_formatted": "Active",
    "card_brand": "visa",
    "card_last_four": "42424",
    "payment_processor": "stripe",
    "pause": null,
    "cancelled": false,
    "trial_ends_at": null,
    "billing_anchor": 12,
    "first_subscription_item": {
      "id": 1,
      "subscription_id": 1,
      "price_id": 1,
      "quantity": 5,
      "created_at": "2021-08-11T13:47:28.000000Z",
      "updated_at": "2021-08-11T13:47:28.000000Z"
    },
    "urls": {
      "update_payment_method": "https://my-store.lemonsqueezy.com/subscription/1/payment-details?expires=1666869343&signature=9985e3bf9007840aeb3951412be475abc17439c449c1af3e56e08e45e1345413",
      "customer_portal": "https://my-store.lemonsqueezy.com/billing?expires=1666869343&signature=82ae290ceac8edd4190c82825dd73a8743346d894a8ddbc4898b97eb96d105a5",
      "customer_portal_update_subscription": "https://my-store.lemonsqueezy.com/billing/1/update?expires=1666869343&signature=e4fabc7ee703664d644bba9e79a9cd3dd00622308b335f3c166787f0b18999f2"
    },
    "renews_at": "2022-11-12T00:00:00.000000Z",
    "ends_at": null,
    "created_at": "2021-08-11T13:47:27.000000Z",
    "updated_at": "2021-08-11T13:54:19.000000Z",
    "test_mode": false
  }
}
```

--------------------------------

### license_key_updated

Source: https://docs.lemonsqueezy.com/help/webhooks/event-types

Occurs when a license key is updated, including when it’s activated or deactivated. Instances aren’t included in the payload. Use List all license key instances to fetch them. The data sent is a License key object.

```APIDOC
## license_key_updated

### Description
Occurs when a license key is updated, including when it’s activated or deactivated. Instances aren’t included in the payload. Use List all license key instances to fetch them.

### Data Sent
License key object
```

--------------------------------

### Webhook custom_data in meta field

Source: https://docs.lemonsqueezy.com/help/checkout/passing-custom-data

Webhooks for Order, Subscription, or License Key objects include a custom_data object inside the meta field when custom data was passed to the checkout.

```json
{
  "meta": {
    "event_name": "order_created",
    "custom_data": {
      "user_id": "123",
      "campaign_id": "abc"
    }
  },
  ...
}
```

--------------------------------

### Webhook Event with Custom Data

Source: https://docs.lemonsqueezy.com/guides/developer-guide/taking-payments

Example of a webhook event payload showing custom_data returned in meta for Order, Subscription, and License key events.

```json
{
  "meta": {
    "event_name": "subscription_created",
    "custom_data": {
      "user_id": 123
    }
  },
  "data": {
    "type": "subscriptions",
    ...
  }
}
```
