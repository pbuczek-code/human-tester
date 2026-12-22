# Network recovery, state and integrations

Use the project's isolated test harness. Identify the source of truth and the point at which the action becomes durable. Keep each variant independent and bounded. Start with a working control.

## Network and recovery

| Interruption | Required observation |
| --- | --- |
| Offline before send | No effect recorded. A corrected retry completes once. |
| Slow response | Pending state, cancel behavior and effect count agree even after a second click. |
| Server saved the action but the reply disappeared | The test service records the commit before withholding the reply. Refresh and reconcile state. The screen does not announce a definite failure while the result is unknown. |
| Definitive rejection | A clear explanation, safe input preserved and a way to recover. No false receipt. |
| An older response arrives last | Results and selections still match the latest user choice. |

A client-side abort alone cannot prove a server committed. If the harness can only drop a request before send, keep the post-commit case unresolved. [Playwright network controls](https://playwright.dev/docs/network) can help with client-side simulations when already available.

## State and data

- For a final seat, create one disposable slot and two test users. Let both read availability before either confirms. Submit both through a controlled fixture and inspect confirmations, stored reservations and remaining capacity after reload. Exactly one person should hold the seat. A sequential exercise only establishes stale-view behavior. Use a synchronized project test to substantiate concurrent guarantees.
- For automatic saving, edit in two tabs, delay the older save, reopen the record and compare the latest acknowledged content with the persisted version. Check any promised version history.
- For time-based limits use a test clock. Compare the user's local date with the stored instant, confirmation and expiry. Check what happens when the date changes mid-task.

## Integrations

- **Contact form** — use a unique synthetic reference. Check the receipt, durable queue and captured inbox separately. Try a definitive rejection in the fake mail service. If a durable queue accepted the work, "received" can be accurate while delivery remains pending. With no inbox evidence, never claim delivery.
- **Background jobs** — distinguish accepted, running, complete, canceled and failed. Poll only to the fixture's documented deadline. If no deadline exists, use a bounded observation and report uncertainty. Check that retrying the same job does not duplicate its result.
- **Files** — interrupt an isolated upload. Confirm partial data is not presented as complete, then reopen the finished file as the intended user.
- **Metered generation** — reconcile completed, canceled and repeated attempts with the stated credit policy, account balance and visible history. Use a fake worker to avoid real cost.
