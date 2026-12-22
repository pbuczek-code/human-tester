# Interactions

Choose the rows whose triggers exist. Start from a completed baseline and use synthetic input. Each row gives a different reason a person might get stuck. Record the observed result before deciding whether a change is needed.

## Forms and input

| ID | Try this | What settles the question |
| --- | --- | --- |
| FORM-01 | Let the browser fill a shipping address. Go straight to Review without typing. | Compare every visible value with the submitted address. A field that looks filled can still be absent from the saved order. |
| FORM-02 | Press Enter in a city suggestion list while a choice is highlighted. | The intended suggestion is selected. Verify the form has not placed an order before the explicit confirmation step. |
| FORM-03 | Complete a long form, make one error near the top and submit from the bottom. | The first problem is easy to find, its correction is clear and unrelated safe values survive the correction. |
| FORM-04 | Change the billing choice from company to individual after entering tax details. | Hidden company fields no longer block submission or appear on the personal invoice. Confirm the saved billing type. |

## Navigation and decisions

| ID | Try this | What settles the question |
| --- | --- | --- |
| NAV-01 | Bookmark a detail page and reopen it in a fresh session. | After any required sign-in, the intended public or authorized item opens directly. A home page alone loses the destination. |
| NAV-02 | Open an item near the bottom of a filtered list, then use Back. | The list retains the relevant filters, page and place. Check whether the next item can be found without repeating the search. |
| NAV-03 | Select Delete on a disposable draft, reconsider and dismiss the dialog with Escape. | Reopen the list. The draft still exists, and the next keystroke cannot accidentally confirm the dismissed action. |
| NAV-04 | Follow an old bookmark to a product removed from sale. | The page explains what happened and provides a useful route back. No stale purchase button or endless redirect remains. |

## Accessibility

| ID | Try this | What settles the question |
| --- | --- | --- |
| A11Y-01 | Open a date picker without a mouse. Select a date and close it. | Focus stays usable, reaches every needed control and returns to the date field with the chosen date. |
| A11Y-02 | In a screen reader, review several identical “Remove” buttons in a cart. | Each accessible name or associated context identifies the correct item. Verify the remaining cart after removal. |
| A11Y-03 | Keep focus in the editor while an automatic save fails. | A person using assistive technology learns the save failed without hunting for a message. Mark announcements unverified if only markup was inspected. |
| A11Y-04 | Increase text size to 200% on the final review screen. | Amount, units and confirmation controls remain readable and usable. Check for clipped digits or overlapping actions. |

## Mobile and physical context

| ID | Try this | What settles the question |
| --- | --- | --- |
| MOB-01 | Focus the last field on a phone with the keyboard open. | Scroll to its error and the next button. Neither is trapped behind a fixed footer. Record whether a real soft keyboard was available. |
| MOB-02 | Switch from portrait to landscape midway through cropping a photo. | The selected file and crop survive. Compare the saved preview with the chosen region. |
| MOB-03 | Use a touch device to open a submenu that appears on desktop hover. | Both the submenu and the parent destination can be reached without a mouse. |
| MOB-04 | Try moving a task from one column to another without dragging. | Find a usable alternative for people who cannot make the gesture. Reopen the board to confirm the new position. |

## Language, time and units

| ID | Try this | What settles the question |
| --- | --- | --- |
| LOC-01 | Enter 1,50 in a locale that promises decimal commas. | Compare entry, review and stored quantity. Reject ambiguity clearly before commitment if the format is unsupported. |
| LOC-02 | Use a postal code beginning with zero in a supported region. | The code remains complete on the saved address and printable label. |
| LOC-03 | Open a birthday saved as a calendar date from a different time zone. | The date of birth stays on the same calendar day. Compare with a timed appointment that should convert to local time. |
| LOC-04 | Paste an accented surname such as O’Connor-López from a phone, then search for the saved contact. | The spelling survives entry, display and export. Verify the intended name can be found using the supported search rules. |

## Search, filters and list selection

| ID | Try this | What settles the question |
| --- | --- | --- |
| FIND-01 | Type a broad term and immediately refine it. In a fixture let the older result arrive last. | The list and count correspond to the current query, including when that query has no matches. |
| FIND-02 | Go to the last page and choose a filter that leaves just one matching item. | The matching item appears on a valid page. An old page number cannot manufacture an empty result. |
| FIND-03 | Choose “Select this page”, change pages and inspect the proposed bulk action without committing it. | The affected count and preview match the selection the control promised. Check that unseen records are excluded. |
| FIND-04 | In a test list with tied sort values, move through all pages without modifying records. | Compare IDs against the fixture. Every matching item appears once, including items straddling a page boundary. |
