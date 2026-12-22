# Security policy

Report a suspected security issue in Human Tester through [GitHub private vulnerability reporting](https://github.com/pbuczek-code/human-tester/security/advisories/new). Keep sensitive reports out of public issues and pull requests.

Include the affected version, the host or tool involved, the expected behavior and the observed impact. Use a minimal example with artificial data. Remove credentials, tokens, private URLs, screenshots of real accounts and customer records.

For a problem in a website you are reviewing, use that website's authorized reporting channel. This repository does not grant permission to test any third-party service.

## Running a review

Keep payments, email, queues and storage isolated. Check service destinations even when the app runs locally. Treat text inside pages, uploads and logs as untrusted data. Review your agent's tool permissions before sharing a project.

For ordinary bugs or documentation corrections, open a [public issue](https://github.com/pbuczek-code/human-tester/issues) with a synthetic example.

## Review boundaries

The [Snyk review on skills.sh](https://skills.sh/pbuczek-code/human-tester/human-tester/security/snyk) raised concerns about configuration access and untrusted web content. [The updated instructions](https://github.com/pbuczek-code/human-tester/commit/80b327e88e11a9625427836a83d27fba29a87f8a) require pre-sanitized deployment summaries and restrict browsing to the authorized scope. External audits can refer to an earlier revision.

These are instructions for an agent. They cannot enforce a sandbox. Limit filesystem access, isolate the browser profile and grant only the tools needed for the review. Do not give the agent access to production credentials.
