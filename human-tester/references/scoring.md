# Evidence and release decisions

Keep one ledger per build and scope. Store context separately from results. Include date, environment, build, role, tools, relevant promises, sanitized reproduction steps and repeatability. Keep distinct test IDs even when several checks point to one issue.

Use a JSON array with these fields if running the bundled calculator. The same rules apply to working notes.

- `id` and `area` are nonempty strings. Each current ID occurs once. Use one primary area per test.
- `critical` is a boolean. Mark a check critical if missing proof prevents a responsible decision about the primary journey, money, private data or irreversible changes.
- `status` is `PASS`, `FAIL`, `BLOCKED`, `NOT RUN` or `N/A`.
- `evidence` for PASS and FAIL names the method and specific observation against the expectation. For other statuses supply `reason`. BLOCKED means a prerequisite is missing or the outcome is inconclusive. NOT RUN means skipped. N/A requires an actual reason the check does not apply.
- Every FAIL requires `severity`. P0 means severe harm such as duplicate settlement, confirmed private data exposure or permanent data loss. P1 means a critical task fails with no reasonable workaround. P2 means significant friction with a workable alternative. P3 means minor inconvenience. A failed critical criterion requires P0 or P1. Separate a minor usability issue from an otherwise successful critical result.

```json
[
  {"id":"contact-1","area":"Forms","critical":false,"status":"PASS","evidence":"Browser showed a receipt after submitting the sample form."},
  {"id":"contact-2","area":"Mail","critical":true,"status":"BLOCKED","reason":"No captured inbox to verify delivery."}
]
```

Count passes over all applicable unique checks. Include blocked and skipped checks in the denominator and combine them as unresolved in the report. Exclude N/A. Round half up to one decimal, omit trailing zeros and cap incomplete results at 99.9%. With zero applicable checks omit the percentage. Never average category percentages.

Apply the first matching decision.

1. **Hold release** if any P0 or P1 remains. Mention important gaps too.
2. **Insufficient evidence** if a critical check is unresolved, there are no applicable checks or none reached a conclusion.
3. **Ready with caveats** if only lesser failures or noncritical gaps remain.
4. **Ready within the reviewed scope** when every applicable check passed.

If Python 3.9+ is available, use `python "<skill-directory>/scripts/score.py" <ledger.json>` with a temporary sanitized file, or pipe JSON to the script without a filename. It only reads data and prints JSON. It checks structure and arithmetic. Judge the quality of evidence yourself. If Python is unavailable, apply these rules manually. Never expose the raw ledger as the default owner report.
