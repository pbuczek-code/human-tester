# Contributing to Human Tester

For a new scenario, describe what the person saw, why they acted, the expected result and the observation that distinguishes a failure from normal behavior. Include a passing comparison. Check the existing scenario packs for duplicates.

Use English for project files and synthetic data for examples. Keep owner reports understandable to someone who does not write code. Follow the [security policy](SECURITY.md) for private reports.

Submit only work you have the right to share under the [MIT License](LICENSE). Identify any external material and its license. Keep required attribution intact. Avoid copying proprietary screenshots, customer records or vendor documentation into examples.

Before submitting a pull request, run the [offline checks](evals/README.md). If a change affects the number of cases, update the inventory tests and README. Regenerate the chat guide with `python export_chat.py` and check that it still works without access to the repository.
