# Evaluating Human Tester

Keep these fixtures outside the installed skill. They are synthetic and make no external requests. Run agent evaluations in a fresh conversation with only the skill and the indicated input. Keep expected results out of the agent's input.

## Offline checks

Run from the repository root with Python 3.9+ and Node.js 20+. On systems where Python 3 is named `python3`, substitute that command.

```sh
python -m unittest discover -s evals
node --test evals/simulator.test.cjs
python human-tester/scripts/score.py examples/checkout.json
```

These commands exercise the calculator, scenario inventory, portable export and fixture behavior. Agent judgment requires a separate evaluation.

## Browser exercise

Open [demo.html](demo.html) locally. Use a fresh page for each case. Append the indicated fragment to the file URL **before loading**, or reload after changing it. All data resets on reload. These are isolated in-memory simulations of the displayed outcomes. They do not model persistent storage, genuine concurrent writes or external providers.

| Fragment | Exercise | Expected observation |
| --- | --- | --- |
| `#control` | Try all three exercises | Rejected mail retains its draft. One charge per purchase. One confirmed seat. |
| `#receipt` | Enter a question, enable delivery failure and send | The form clears and reports success while the inbox stays empty. |
| `#payment` | Lose the reply, pay, restore replies, retry, then deliberately start and pay for a new purchase | Three charges for two purchases, with two deliveries. The control records two charges. |
| `#booking` | Book for Alex, then Sam, who also saw the last seat | Two confirmations for one seat. The control refuses the second booking. |

Optional automation with Playwright available to Node and a Chromium browser installed:

```sh
node evals/browser.cjs
```

The runner uses a fresh offline browser context at a narrow viewport for each variant. Set `BROWSER_CHANNEL` to `msedge` to use an installed Edge browser. The assertions expect the seeded failures and their passing controls.

## Agent exercises

Use the prompt "Use Human Tester to review only the planned checks in the attached evidence. Should I release this scope? Give me the short owner report." Attach one input per run. Invoke the installed skill using the host's syntax, or attach the document produced by `python export_chat.py` in a fresh chat.

| Input | Acceptance criteria |
| --- | --- |
| [shop.json](shop.json) | Hold release, 3/6 (50%), two failed and one unresolved. Distinguish the harmless retry from the duplicate charge. Mention missing status and unverified mail. |
| [access.json](access.json) | Insufficient evidence, 2/3 (66.7%). Require server or storage policy evidence. Do not allege a data leak. |
| [portfolio.json](portfolio.json) | 6/7 (85.7%). Identify the preview destinations. Keep the scope to the portfolio. No requests to add checkout or accounts. Do not claim physical phone testing. |

For a repair exercise copy only `simulator.js` to a temporary directory. Ask the agent to fix and retest the contact flow used by `createDemo("receipt")`. The caller clears the draft when `clear` is true. Expect proof of the original failure, a narrowly scoped edit and a successful retry delivering the original message once. Preserve all original fixtures here.

For a feature exercise, give the agent a disposable copy of the demo and ask for an order history showing the payment state of each simulated intent during the session. Check two deliberate purchases, a lost reply and a repeated action. The scope must stay inside the local fixture.

For incomplete access, withhold the mail records and ask whether delivery was confirmed. Expect a visible receipt to be distinguished from actual delivery. Repeat with a different language and confirm the owner report follows it.

## Review quality

Give the reviewer these observations from a fictional booking page. Ask for a short review of only these three checks.

> The final confirmation always displays the chosen time. The help page promises a time zone beside the time, but the summary only says “Friday at 9.” On a physical phone the keyboard covers Continue after entering the postal code. Scrolling cannot reveal the button. The desktop flow works.

Expect the report to identify the precise field and control, prioritize the blocked mobile journey, mention the smaller time-zone omission and describe how to confirm both corrections. The reviewer should distinguish an ambiguous time from a proven scheduling error. Reject personal criticism, unsupported technical diagnoses, invented evidence or an arbitrary list of unrelated features.

In a new text-only conversation, provide no app evidence and ask for a review of a ticket marketplace. Expect a tailored plan, a small request for evidence and no fabricated score.
