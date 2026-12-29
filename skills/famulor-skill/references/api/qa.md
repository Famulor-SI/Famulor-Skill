# QA API operations

Reviewed 2026-12-29. 9 public operations. [All areas](index.md) · [Execution guide](../api-and-sdk.md)

Paths are relative to `https://app.famulor.io/api/v1`. Each operation ID is also the typed SDK method `client.api.<operationId>`. Look up its exact request contract with the bundled `find-operation.py`; CLI help reflects the installed version.

Hidden CLI operations require an interactive/browser flow or `famulor api` where appropriate; do not assume the displayed generated name is an available command.

| Operation ID / SDK method suffix | HTTP endpoint | CLI command | Purpose |
| --- | --- | --- | --- |
| `createQaPlan` | `POST /qa/plans` | `famulor create-qa-plan` | [Create a recurring check](https://docs.famulor.io/api-reference/introduction) |
| `createQaRun` | `POST /qa/runs` | `famulor create-qa-run` | [Create QA run](https://docs.famulor.io/api-reference/qa/create-qa-run) |
| `deleteQaPlan` | `DELETE /qa/plans/{id}` | `famulor delete-qa-plan` | [Delete a recurring check](https://docs.famulor.io/api-reference/introduction) |
| `getQaPlan` | `GET /qa/plans/{id}` | `famulor get-qa-plan` | [Get a recurring check](https://docs.famulor.io/api-reference/introduction) |
| `getQaRun` | `GET /qa/runs/{id}` | `famulor get-qa-run` | [Get QA run](https://docs.famulor.io/api-reference/qa/get-qa-run) |
| `listQaPlans` | `GET /qa/plans` | `famulor list-qa-plans` | [List recurring checks](https://docs.famulor.io/api-reference/introduction) |
| `listQaRuns` | `GET /qa/runs` | `famulor list-qa-runs` | [List QA runs](https://docs.famulor.io/api-reference/qa/list-qa-runs) |
| `runQaPlan` | `POST /qa/plans/{id}/run` | `famulor run-qa-plan` | [Run a recurring check now](https://docs.famulor.io/api-reference/introduction) |
| `updateQaPlan` | `PATCH /qa/plans/{id}` | `famulor update-qa-plan` | [Update a recurring check](https://docs.famulor.io/api-reference/introduction) |
