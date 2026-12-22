# Mobile, accessibility, performance and release

## Mobile and accessibility

Complete the primary journey on a narrow screen and by keyboard where available. Check navigation order, visible focus, labels, error descriptions, zoom, reachable buttons and return from dialogs. Look for an on-screen keyboard or sticky banner covering the next step. Try rotating or returning from another app during input if supported.

Distinguish a resized window, emulated device, physical phone and assistive technology. A DOM label check alone cannot establish what a screen reader announces. For relevant acceptance criteria consult [WCAG 2.2](https://www.w3.org/TR/WCAG22/). Report the concrete barrier and affected task.

## Performance

Measure the time from the user's action to visible acknowledgement and to a usable result separately. Record build, device or emulation, cache and network conditions. Compare a cold visit with a return. Watch for moving controls that cause a wrong tap while images load. Use existing product budgets and repeatable observations. Avoid invented thresholds or claims about all users from a single local run.

## Launch and operations

For release reviews select applicable checks.

- Follow the main links, a shared deep link, reload and a missing page. Check recovery to the main task. Verify public contact destinations without sending anything.
- Review public titles, previews, indexing intent and environment URLs against launch plans. Keep private data behind access controls regardless of indexing settings.
- Use a pre-sanitized deployment checklist with pass/fail flags for debug mode, expected destinations, required settings and integration modes. Never open raw deployment settings. Without a safe checklist, leave these checks unresolved.
- For important writes, find evidence of error detection, an owner for recovery, compatible migrations, rollback steps and a successful restore rehearsal where relevant. Never execute a production restore or deployment as a review step.
- If evidence lives with a hosting provider, name the specific missing observation and its impact. Do not infer a production failure from missing local files.
