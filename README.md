# Human Tester

**Find out what breaks when someone clicks twice, loses their connection or comes back later.**

## One-command install

Run this in your project folder to install Human Tester for **Claude Code and Codex**. Requires [Node.js](https://nodejs.org/) 22.20.0 or newer, npm and Git.

```sh
npx --yes skills@1.12.2 add pbuczek-code/human-tester --skill human-tester -a claude-code codex --copy -y
```

Open a new session in that project and try **Claude Code** `/human-tester Is this app ready to launch?` or **Codex** `$human-tester Is this app ready to launch?`

<details>
<summary>Install for one tool or check what the command changes</summary>

For just one tool, replace `-a claude-code codex` with `-a claude-code` or `-a codex`.

The [Vercel skills CLI](https://github.com/vercel-labs/skills) copies the skill into `.claude/skills/human-tester/` and `.agents/skills/human-tester/` and updates `skills-lock.json`. The command skips confirmation prompts. Back up any local edits to existing copies first. The CLI sends [anonymous usage telemetry](https://www.skills.sh/docs/cli) by default. Set `DISABLE_TELEMETRY=1` to opt out.

</details>

## What it does

Human Tester helps Claude, Codex and other AI agents review web apps before launch. It checks whether the result matches what the screen promised. A checkout can say “Paid” even when the customer was charged twice.

You get a release recommendation in your language, a score and a short list of what to fix, what's missing and what still needs testing. **The default review leaves your code unchanged.**

[Download the skill ZIP](https://github.com/pbuczek-code/human-tester/releases/latest/download/human-tester.zip) · [Download the chat guide](https://github.com/pbuczek-code/human-tester/releases/latest/download/human-tester-chat.md) · [See a sample report](examples/checkout.md) · [MIT License](LICENSE)

## Other ways to install

Already ran the command? Skip to [your first review](#review-your-own-app). The options below work without Node.js.

### Claude Code or Codex without a terminal

1. Download [human-tester.zip](https://github.com/pbuczek-code/human-tester/releases/latest/download/human-tester.zip) and extract it.
2. Copy the **whole `human-tester` folder** into the directory for your tool. Create the directory if needed.
3. Open your web project in a new session and send the prompt in the last column.

| Tool | Copy the folder into | First prompt |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `/human-tester Is this app ready to launch?` |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `$human-tester Is this app ready to launch?` |

<details>
<summary>Windows paths, project-only installation and troubleshooting</summary>

On Windows, paste `%USERPROFILE%\.claude\skills` or `%USERPROFILE%\.agents\skills` into File Explorer. On macOS and Linux, `~` means your home folder.

For one project only, use `.claude/skills/` or `.agents/skills/` inside the project root instead of your home folder. Install once per tool.

If the skill is missing, check that the path ends in `skills/human-tester/SKILL.md`. Some archive tools create an extra folder. Keep `references/`, `assets/`, `scripts/`, `agents/` and `LICENSE` beside `SKILL.md`.

</details>

### Claude in the browser

Keep [human-tester.zip](https://github.com/pbuczek-code/human-tester/releases/latest/download/human-tester.zip) **zipped**. Open [Plugins](https://claude.ai/plugins), select **Add → Upload plugin** and upload the file. If your sidebar shows **Customize**, use **Customize → Skills → + → Create skill → Upload a skill**. [Claude setup help](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

Start a chat, attach your test notes or screenshots and ask Claude to use Human Tester.

### Other AI assistants

If your assistant supports [Agent Skills](https://agentskills.io/specification), import the [skill folder](human-tester/) using its installer. For a regular chat, attach [human-tester-chat.md](https://github.com/pbuczek-code/human-tester/releases/latest/download/human-tester-chat.md) together with your evidence. No installation or special command is needed.

## Try it without your own app

Save the [sample checkout data](https://raw.githubusercontent.com/pbuczek-code/human-tester/main/evals/shop.json) and attach it to the conversation. If you have this repository open in your coding agent, point it to `evals/shop.json` instead.

```text
Use Human Tester to review the six planned checks in shop.json.
Should I launch this checkout? Give me the short owner report.
```

The sample contains two similar retries. One created two requests but only one charge. The other took money twice. A good review tells them apart.

> **Hold release.** After a connection failure, a customer clicked “Pay” again and was charged twice for one order.
>
> **3 of 6 checks passed (50%).** Two failed. One could not be verified.
>
> **What to fix** — Check the original payment before charging again. Repeat the interrupted purchase and confirm one charge and one delivery.
>
> **What's missing** — Show the payment status in order history so customers can check it after returning.
>
> **What remains unverified** — The test mailbox was disconnected. Reconnect it and confirm the receipt arrives.

[Full sample report](examples/checkout.md) · [Evidence for each check](examples/checkout.json)

## Review your own app

Tell the agent what people are trying to do, where it can test and which actions are safe. Here are three prompts you can adapt.

**Review a specific flow**

```text
Use Human Tester on the booking page in my local test app.
Two people see the last seat. Check whether both can book it.
Use the test accounts and tell me what each person sees.
```

**Review a live site without changing anything**

```text
Use Human Tester to review the public pages at [your URL].
Follow the path from the home page to the contact form.
Do not submit anything. Tell me what you could and could not verify.
```

**Fix and retest a confirmed problem**

```text
Fix the confirmed issue where a failed submission clears the draft.
Use Human Tester to repeat the failure, then retry successfully.
Verify that the test inbox receives exactly one copy.
```

The agent can only use the tools and evidence you give it. With screenshots it can review visible behavior. With code it can inspect implementation. With a browser and an isolated test environment it can exercise the flow and compare records. Without evidence you get a test plan.

## What gets tested

Human Tester selects relevant cases from **72 scenarios across 18 categories** and adds checks specific to your product.

| Scenario library | Example question |
| --- | --- |
| [Interactions](human-tester/references/interactions.md) | Can someone reach “Continue” while the phone keyboard is open? |
| [Transactions](human-tester/references/transactions.md) | If rescheduling fails, does the customer keep the original appointment? |
| [Trust and operations](human-tester/references/trust.md) | After a teammate is removed, can they still open a private draft from a saved link? |

The score counts passed checks out of all applicable checks in the review. Unverified checks stay in the total. **A serious failure can block release even at 99%.** Missing evidence for a critical check also prevents clearance. [How decisions are made](human-tester/references/scoring.md)

## Safe testing

Use public pages for read-only observation. Test writes, failed payments and retries only with isolated accounts, synthetic data and disconnected or simulated services. Check where local apps send email and payments. The review does not certify security, accessibility or legal compliance.

<details>
<summary>For contributors · Run the offline tests and build the chat guide</summary>

From the repository root, use Python 3.9+ and Node.js 20+. The score calculator itself needs only the Python standard library.

```sh
python -m unittest discover -s evals
node --test evals/simulator.test.cjs
python human-tester/scripts/score.py examples/checkout.json
python export_chat.py
```

The guide is written to `dist/human-tester-chat.md`. See the [evaluation guide](evals/README.md) for the offline browser demo and review exercises.

</details>

## License and responsible use

Copyright (c) 2026 pbuczek-code. Human Tester is available under the [MIT License](LICENSE). Keep the copyright and permission notice in copies or substantial portions of the project. The software is provided as is, without warranty.

Use the skill only on systems and data you are authorized to review. The included calculator reads a local ledger or standard input. It sends no telemetry. Your AI host, browser and connected services have their own data handling practices. Remove personal data, credentials and confidential material before sharing evidence.

This independent project was developed with AI assistance. Product names identify compatible tools or examples. No affiliation or endorsement is implied. External documentation and separately installed tools remain subject to their own terms.

See the [contribution guide](CONTRIBUTING.md) and [private reporting instructions](SECURITY.md).
