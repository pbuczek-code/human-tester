# Trust and operations

Use project policies, pre-sanitized control results and isolated fixtures. Do not probe a live target. Mark unavailable evidence explicitly. A simulated result applies only to the fixture and the behavior it represents.

## Identity and sessions

| ID | Try this | What settles the question |
| --- | --- | --- |
| ID-01 | Let a test session expire while a long application is open. Sign back in as the same person. | Inspect the resumed step and safe draft fields. The user can reach a clear outcome without unknowingly losing or submitting the draft. |
| ID-02 | Open an expired password reset message in a captured test inbox. | Check for a clear expiry explanation and a working path to request a fresh test link. Never copy reset tokens into evidence. |
| ID-03 | Start changing a test email address but leave the new address unconfirmed. | Use the account policy and captured mail to establish which verified address receives recovery messages during the transition. |
| ID-04 | Cancel an external sign-in in the identity simulator midway through joining a workspace. | Check for a stranded account, unintended membership or lost invitation. A later successful sign-in should complete the intended setup. |

## Roles and permissions

| ID | Try this | What settles the question |
| --- | --- | --- |
| ROLE-01 | Use a membership-removal fixture with an already open shared draft. | Compare the visible controls with server or storage policy tests for subsequent access. A hidden link establishes only the screen state. |
| ROLE-02 | Start a workspace export, then switch to another workspace before it completes. | Match the export to the original workspace and authorized recipient. Check delivery records for the two synthetic teams. |
| ROLE-03 | In the test owner-management flow try to leave a team without another owner. | Verify the stated ownership rule. A required transfer must complete before the team becomes unmanageable. |
| ROLE-04 | Share a private folder with a viewer, then create a new child document. | Check the documented inheritance rule against read and edit policy tests for the new child. Do not assume child and parent roles are identical. |

## Privacy

| ID | Try this | What settles the question |
| --- | --- | --- |
| PRIV-01 | Sign out on a shared test device and use Back before signing in as someone else. | Inspect what remains visible in previews, cached pages and form suggestions. Record only the type of data that remained. |
| PRIV-02 | Decline optional analytics in a fixture and revisit the site. | Compare captured test events before and after the choice with the product's stated tracking policy. A saved toggle alone proves little. |
| PRIV-03 | Enter a synthetic private note in a form that produces a validation error. | Review sanitized logging and error-reporting fixtures. Confirm the note stays out of diagnostic messages and page addresses. |
| PRIV-04 | Select a private calendar event and inspect the generated public availability preview. | Compare busy times, title and attendee visibility against the selected sharing settings. A busy slot must not disclose a private subject. |

## Application safeguards

| ID | Try this | What settles the question |
| --- | --- | --- |
| SEC-01 | Review how a customer search term and sort choice reach the database. | Identify bound values and constrained sort choices in the data layer. A successful name search alone cannot demonstrate safe SQL construction. |
| SEC-02 | Review the return destination used after a sign-in or checkout handoff. | Find the approved destination policy and project tests for a valid return and a safe fallback. Verify that the promised deep link still works. |
| SEC-03 | Compare the product's plain-text comments with the formatting promised for rich descriptions. | Review the rendering code and existing tests for context-appropriate escaping or sanitization. Preserve intended formatting without treating plain text as markup. |
| SEC-04 | Use a pre-sanitized build test result that checks the public settings boundary. | A pass confirms the test found no server-only settings in the client. A failure needs containment and a clean rebuild. Without a safe test result, record a gap. Never open the underlying settings. |

## Performance and perceived responsiveness

| ID | Try this | What settles the question |
| --- | --- | --- |
| PERF-01 | On a cold page load, position a pointer over Continue before a banner finishes loading. | Record whether layout movement replaces the target under the pointer. Use a harmless test page and compare with a warm load. |
| PERF-02 | Type a word while a large local list filters on every keystroke. | Compare input events, displayed text and time to the next visible update. Distinguish blocked typing from a slow server search. |
| PERF-03 | Open and close a live panel a few times in a fixture, then emit one test update. | Compare active subscriptions and rendered notifications before and after. One event should not multiply with each visit. |
| PERF-04 | Load a dashboard on a slow test connection with a nonessential chart delayed. | Measure when the primary action becomes usable separately from chart completion. Check whether the task actually depends on that chart. |

## Release and operations

| ID | Try this | What settles the question |
| --- | --- | --- |
| OPS-01 | Inspect a captured launch-build invitation or receipt and its destination. | Check that the host and route lead to the intended public environment. Do not follow private one-time links or send real mail. |
| OPS-02 | Keep an old app tab open while the test environment switches to a new frontend build. Open a lazy-loaded page. | Check for a blank screen or reload loop. Recovery should reach the requested page without silently dropping unsaved work. |
| OPS-03 | Review a simulated background-worker outage where the website still returns healthy responses. | Match the timestamp of a stalled job with a test alert and named recovery owner. Page uptime alone cannot establish job health. |
| OPS-04 | Review the latest restore rehearsal for an app that stores records and attachments separately. | Compare a restored sample record with its corresponding file and permissions. A successful backup job alone cannot establish recoverability. |
