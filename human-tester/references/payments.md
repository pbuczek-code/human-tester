# Payments and orders

Use only a verified sandbox or local fake, including downstream fulfillment and notifications. Use the provider's test instruments. If any real charge, refund or shipment is possible, skip the action. Record which layers are simulated.

## Set the baseline

Create a disposable order with a known currency, price, shipping cost, tax and discount as applicable. Identify the buying intent separately from the request, payment attempt, settlement and fulfillment. Record initial counts. Inspect only synthetic records.

| Case | Expected outcome |
| --- | --- |
| Ordinary success | The final total matches the agreed amount. One successful settlement corresponds to one order and the promised fulfillment. |
| Slow response and two clicks | For the same intent, repeated requests cannot produce duplicate settlement or delivery. Count each separately. |
| Disconnected before sending | No charge. A later successful attempt is possible. |
| Reply lost after settlement | Confirm settlement in the fake provider first. The app can recover status after reopening without requiring another payment. |
| Bank tab closed and test notification delivered twice | The order completes once even if the customer never visits the success page. |
| Definitive decline | No fulfillment. The reason and safe next step are clear. A fresh valid attempt can succeed. |
| Deliberate second purchase of the same item | A distinct intent can create another order. Duplicate prevention must preserve legitimate purchases. |

Reconcile provider records, application orders and fulfillment after the documented processing window. Distinguish an authorization hold from settlement and a retry from a new purchase. Two requests alone cannot establish duplicate charges. If only the client is visible, report what it shows and leave settlement unresolved.

For subscriptions, use a simulated renewal clock and compare the cancellation date, access end date and next invoice against the stated policy. For refunds, reconcile partial and full amounts with the original order and entitlement rules. For credits, reconcile the balance and usage history. Avoid imposing a policy the product never promised.

Use the actual provider's contract. For Stripe see [Idempotent requests](https://docs.stripe.com/api/idempotent_requests) and [Order fulfillment](https://docs.stripe.com/checkout/fulfillment).
