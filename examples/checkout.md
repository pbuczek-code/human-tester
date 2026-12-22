# Field Notes — checkout, build 17, isolated simulation

**Hold release.** When a customer lost the payment confirmation and clicked Pay again, the same order was charged twice.

**3 of 6 checks passed (50%).** Two failed. One could not be verified.

## What to fix

**Checkout, “Pay”** — Check the original payment result before taking money again. Repeat the lost-connection test. The customer should see one charge and one delivery for that order. A separate purchase of the same item should still work.

## What's missing

Order history shows only order numbers and dates. Add the payment status beside each order so customers who close the bank page can check whether they paid. Verify that the status is still correct after refreshing.

## What remains unverified

The test mailbox was disconnected. Reconnect it and confirm the receipt arrives.
