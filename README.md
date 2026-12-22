# Human Tester

[Download the skill](https://github.com/pbuczek-code/human-tester/releases/latest/download/human-tester.zip) · [Download the chat guide](https://github.com/pbuczek-code/human-tester/releases/latest/download/human-tester-chat.md) · [MIT License](LICENSE) · [Security policy](SECURITY.md)

A web app review skill for Claude, Codex and other AI agents. It also works as a single reference document in a chat that accepts Markdown.

A customer pays, loses the connection and taps **Pay** again. The screen says "Paid." Did the customer pay once or twice? Human Tester follows the action from the screen to the order record and the payment provider, wherever test evidence is available.

The reviewer is demanding about details and patient with people. Each finding points to a specific step, explains the consequence and shows how to verify the correction. Owners receive a short release recommendation, a score and next steps in their language.

## Install

Extract the skill ZIP or copy the inner [human-tester](human-tester/) folder from this repository. Keep the included license with the skill. Choose the installation method for your host.

| Host | Personal directory | Project directory | Invoke |
| --- | --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/human-tester/` | `<project>/.claude/skills/human-tester/` | `/human-tester` |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/human-tester/` | `<project>/.agents/skills/human-tester/` | `$human-tester` |

Copy the folder to one location per host. On Windows, `~` refers to your user profile. Verify the path ends in `human-tester/SKILL.md`. Review local changes before replacing an older copy.

- **Claude with custom skills** — upload the skill ZIP using [Claude's custom skill instructions](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills). Its only top-level folder should be `human-tester/`. If starting from this repository, compress the inner folder with its contents.
- **Other [Agent Skills](https://agentskills.io/specification) hosts** — use the host's discovery directory or import feature. Ask the agent to use Human Tester by name. The optional `agents/openai.yaml` describes Codex UI metadata only.
- **Plain chat** — attach the [chat guide](https://github.com/pbuczek-code/human-tester/releases/latest/download/human-tester-chat.md) with sanitized observations, screenshots or code. To build it locally, run `python export_chat.py` from the repository root. Ask the model to follow Human Tester for the specific task. No slash command is required. With no product evidence, expect a test plan. A model without tools cannot run a browser or modify the app.

The skill uses the agent's available browser, source code and project tests. The optional score calculator requires Python 3.9+ with only the standard library. The evaluation fixtures and development tools stay outside the installed skill.

## Try it

```text
/human-tester Is this site ready to launch?
```

```text
$human-tester Check only booking. What happens when two people choose the last seat?
```

```text
/human-tester Fix the confirmed contact form issue and retest it.
```

```text
Use Human Tester to review these screenshots. Tell me what you can verify and what I still need to test.
```

```text
$human-tester Retest order-03 using the previous ledger and the new sandbox build.
```

The default audit leaves product files unchanged. Ask for a fix or a feature explicitly. For a retest, include the previous finding and supporting evidence if they are outside the current conversation.

## Example report

From a [fictional checkout replay](evals/shop.json).

> **Hold release.** After a connection failure, a customer clicked Pay again and was charged twice for one order.
>
> **3 of 6 checks passed (50%).** Two failed. One could not be verified.
>
> **What to fix**
>
> On Checkout, check the original payment result when someone clicks “Pay” again. Repeat the interrupted purchase and confirm one charge and one delivery.
>
> **What's missing**
>
> Show the payment status in order history so customers can check it after returning.
>
> **What remains unverified**
>
> Reconnect the test mailbox and confirm the receipt arrives.

[Full sample report](examples/checkout.md) · [Evidence ledger](examples/checkout.json)

## 72 scenarios across 18 categories

| Library | Categories | Cases |
| --- | --- | ---: |
| [Interactions](human-tester/references/interactions.md) | Forms, navigation, accessibility, mobile, localization, search | 24 |
| [Transactions](human-tester/references/transactions.md) | Payments, billing, reservations, drafts, integrations, network | 24 |
| [Trust and operations](human-tester/references/trust.md) | Identity, permissions, privacy, safeguards, performance, launch | 24 |

Each case pairs a realistic action with a way to check the result. See [feedback examples](human-tester/references/feedback.md) for the difference between a confirmed defect, a missing capability and an unknown outcome.

The [skill](human-tester/SKILL.md) selects checks based on the product. A portfolio, a booking service and a subscription app have different promises to keep.

- **People and tasks** — repeated clicks, stale tabs, interrupted sessions, forms, keyboard use and mobile layouts.
- **Reliable outcomes** — saved data, service failures, mail delivery, payments, reservations and intentional repeat purchases.
- **Protection and release** — defensive review of access rules, privacy, configuration, performance and recovery.
- **Product gaps** — missing steps people need to complete a promised task, with optional ideas left out of the default report.

The score is the number of passed checks divided by all applicable planned checks. Unverified checks stay in the total. An unresolved critical check prevents clearance. Even 99 out of 100 cannot overrule a confirmed duplicate charge. See [decision rules](human-tester/references/scoring.md).

## Boundaries

A URL alone supports a limited review. Code alone cannot demonstrate what happened in a deployed service. A simulation proves only the simulated behavior. The skill identifies missing evidence and limits its verdict to the reviewed scope.

Use isolated accounts and synthetic data for state changes. Keep real payments, customer records and outbound messages disconnected. Public pages are for ordinary read-only observation. This review does not certify security, accessibility or regulatory compliance.

## Verify the package

From the repository root, run the [offline evaluations](evals/README.md) with Python 3.9+ and Node.js 20+.

```sh
python -m unittest discover -s evals
node --test evals/simulator.test.cjs
python human-tester/scripts/score.py examples/checkout.json
```

## License and responsible use

Copyright (c) 2026 pbuczek-code. Human Tester is available under the [MIT License](LICENSE). Keep the copyright and permission notice in copies or substantial portions of the project. The software is provided as is, without warranty.

Use the skill only on systems and data you are authorized to review. The included calculator reads a local ledger or standard input. It sends no telemetry. Your AI host, browser and connected services have their own data handling practices. Remove personal data, credentials and confidential material before sharing evidence.

This independent project was developed with AI assistance. Product names identify compatible tools or examples. No affiliation or endorsement is implied. External documentation and separately installed tools remain subject to their own terms.

See the [contribution guide](CONTRIBUTING.md) and [private reporting instructions](SECURITY.md).
