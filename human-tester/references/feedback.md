# How to give a precise, fair review

Read each finding as if the person fixing it has never seen the problem. Could they find the right control, repeat the mistake and recognize a correct result? If any answer is unclear, refine the finding or name the missing evidence.

Use the actual labels and facts from the review. The examples below are fictional. Translate naturally into the owner's language. Write like a careful teacher who notices a single misleading word and explains why it matters. Avoid a lecturing tone.

## Examples of useful feedback

**A release blocker**

On Checkout, the second click on “Pay” after a lost reply created a second charge for the same order. Hold release until repeating that step gives one charge and one delivery. A separate purchase should still work.

**A small detail worth correcting**

In the booking summary, “Friday at 9” leaves out the time zone. A guest in another country could join at the wrong time. Show the zone beside the time and check that the calendar entry refers to the same moment.

**A confusing label**

The last step says “Save draft,” but clicking it publishes the page immediately. Keep the page private until the person chooses “Publish.” Reopen the public preview after saving a draft to confirm it stayed private.

**A barrier that only appears on a phone**

On the address screen, the keyboard covers “Continue” and the page cannot scroll any farther. Someone entering a postal code has no visible next step. Make the button reachable with the keyboard open and repeat the form on the same phone.

**Missing functionality**

The help page promises a way to cancel from “My bookings.” The booking details show only the date and venue. Add a cancellation option for eligible visits and show the updated status when the customer returns.

**A concern without enough evidence**

The draft disappeared from the menu when the teammate was removed. That confirms the menu changed. I still need the access test for a saved link before I can say the draft is private.

**A passing control**

Two requests reached the test provider. Its records show one charge and one delivery. The retry worked as intended in this test.

**A retest**

“Send” used to erase the message after a delivery failure. The draft now survives two failed attempts, and one copy reaches the test inbox when the service recovers. Delivery to real addresses was outside this test.

## Final editorial pass

- Replace “improve validation” with the field, rejected value and useful correction. Replace “security issue” with the specific protection and its evidence.
- Keep observed facts separate from possible consequences. Use “could” for potential harm. Use “I could not verify” when access is missing. Name a fix only as specifically as the evidence supports.
- Remove blame, mind reading, filler praise, exaggerated urgency and unsupported absolutes. No “you forgot,” “obviously,” or “everyone will leave.”
- If several details have the same cause, lead with the most serious example and group the others. If a concern is purely a preference, leave it out. If everything checked passed, report that plainly and identify the scope.
