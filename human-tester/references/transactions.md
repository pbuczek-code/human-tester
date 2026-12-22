# Transactions

Use disposable services and synthetic records throughout. A local page may still call live providers. Verify isolation first. Start with the highest cost of being wrong, including an outcome the user cannot safely reverse.

## Payments and checkout

| ID | Try this | What settles the question |
| --- | --- | --- |
| PAY-01 | In a fake provider settle a purchase, lose its reply, then retry the same purchase. | Compare charges, orders and deliveries. One intent settles once. A deliberate second purchase still works. |
| PAY-02 | Apply a discount, then remove an item so the basket falls below its threshold. | Check eligibility and the amount shown before commitment against the amount recorded by the test provider. |
| PAY-03 | Return from a bank challenge that the customer canceled. | Verify the provider's final outcome, access and inventory release under the stated policy. A visit to the return page cannot prove payment. |
| PAY-04 | Split a discounted purchase into three taxable items with fractional rounding. | Add the displayed line amounts and compare with the invoice and settlement in the correct currency using the product's rounding policy. |

## Subscriptions, refunds and credits

| ID | Try this | What settles the question |
| --- | --- | --- |
| BILL-01 | Cancel a subscription advertised as active through the paid period. Advance the test clock across renewal. | Access lasts through the promised date and the next invoice is absent. Check the actual entitlement and billing schedule. |
| BILL-02 | Upgrade a plan halfway through its cycle in a sandbox. | Compare the quoted adjustment with the next invoice and effective plan limits. Check for two active plans. |
| BILL-03 | Refund one line of a two-item order in a local fixture. | Compare the refunded amount, remaining balance and access to each item. The unrelated purchase stays available. |
| BILL-04 | Cancel a metered generation job after work starts. | Compare consumption, released credit holds and the displayed balance with the published cancellation rule. If the rule is missing, record the ambiguity. |

## Reservations and capacity

| ID | Try this | What settles the question |
| --- | --- | --- |
| BOOK-01 | Let two test users see one remaining seat before either confirms. | Count confirmations and stored bookings. Exactly one seat can be held. Record whether the submissions actually overlapped. |
| BOOK-02 | Keep a seat selection open until its temporary hold expires. | Check that the stale timer and final confirmation agree with server availability. The customer needs a clear way to choose again. |
| BOOK-03 | Start rescheduling an appointment. Make the replacement slot unavailable before saving. | Under a keep-until-confirmed policy, the original appointment remains usable and no conflicting reminders are queued. |
| BOOK-04 | Select a local appointment during a repeated hour when daylight saving time ends. | Verify which instant was selected in the booking, confirmation and calendar export. Both occurrences need an unambiguous representation if offered. |

## Edits, drafts and version history

| ID | Try this | What settles the question |
| --- | --- | --- |
| EDIT-01 | Edit the same paragraph in two tabs and save the older draft last. | Reopen the record. Check for a warning, merge or recoverable version under the product's conflict policy. |
| EDIT-02 | Type a final sentence and leave immediately before the scheduled autosave. | Compare the last visible save status with the reopened text. Check that any promised warning appears before leaving. |
| EDIT-03 | Undo a deletion after sorting a list. | The correct item returns with its original data and relationships. Check neighboring items for unintended changes. |
| EDIT-04 | Duplicate a document, then change a nested section in the copy. | Verify the original and the copy separately. Independent copies must not silently share editable sections. |

## Files and external services

| ID | Try this | What settles the question |
| --- | --- | --- |
| INT-01 | Ask the fake mail service to reject a contact request permanently. | Compare the receipt, queue and inbox. If no copy was accepted, keep the draft and make a corrected retry possible. |
| INT-02 | Upload two different files with the same name to a disposable folder. | Open both results or confirm an explicit replacement choice. Match file contents to the promised behavior. |
| INT-03 | Import a spreadsheet containing one invalid row between valid ones. | Reconcile inserted records, rejected row numbers and the displayed count against the promised all-or-partial import policy. |
| INT-04 | In the provider simulator deliver an old “processing” update after a terminal success event. | The completed order stays complete. Check that earlier events cannot reverse the state or create another delivery. |

## Network failure and recovery

| ID | Try this | What settles the question |
| --- | --- | --- |
| NET-01 | Go offline before submitting an application, then reconnect. | Check whether it was queued or unsent. The user must know if another action is needed. Verify the final submission count. |
| NET-02 | Load an account page with a healthy profile service and an unavailable balance service. | An unknown balance is distinguishable from zero. The profile remains usable and recovery refreshes the balance. |
| NET-03 | Pause a large upload midway and resume after reconnecting. | Compare the completed file size and contents with the source. A partial upload must never be shown as complete. |
| NET-04 | Reconnect a live chat after two messages arrived during the gap. | Compare the visible timeline with the test transcript. Messages appear in order without gaps or repeated entries. |
