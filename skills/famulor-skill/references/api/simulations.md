# Simulations API operations

Reviewed 2026-12-29. 13 public operations. [All areas](index.md) · [Execution guide](../api-and-sdk.md)

Paths are relative to `https://app.famulor.io/api/v1`. Each operation ID is also the typed SDK method `client.api.<operationId>`. Look up its exact request contract with the bundled `find-operation.py`; CLI help reflects the installed version.

Hidden CLI operations require an interactive/browser flow or `famulor api` where appropriate; do not assume the displayed generated name is an available command.

| Operation ID / SDK method suffix | HTTP endpoint | CLI command | Purpose |
| --- | --- | --- | --- |
| `cancelTestSuiteRun` | `POST /test-suite/runs/{runId}/cancel` | `famulor cancel-test-suite-run` | [Stop a test run](https://docs.famulor.io/api-reference/simulations/stop-a-test-run) |
| `compareAssistantTest` | `POST /assistants/{id}/tests/{testId}/compare` | `famulor compare-assistant-test` | [Compare assistant instructions](https://docs.famulor.io/api-reference/introduction) |
| `createAssistantTest` | `POST /assistants/{id}/tests` | `famulor create-assistant-test` | [Create simulation test](https://docs.famulor.io/api-reference/simulations/create-simulation-test) |
| `createAssistantTestFromCall` | `POST /assistants/{id}/tests/from-call` | `famulor create-assistant-test-from-call` | [Create simulation test from call](https://docs.famulor.io/api-reference/simulations/create-simulation-test-from-call) |
| `deleteAssistantTest` | `DELETE /assistants/{id}/tests/{testId}` | `famulor delete-assistant-test` | [Delete simulation test](https://docs.famulor.io/api-reference/simulations/delete-simulation-test) |
| `getTestSuiteAnalytics` | `GET /test-suite/analytics` | `famulor get-test-suite-analytics` | [Get test analytics](https://docs.famulor.io/api-reference/simulations/get-test-analytics) |
| `getTestSuiteRun` | `GET /test-suite/runs/{runId}` | `famulor get-test-suite-run` | [Get a test run](https://docs.famulor.io/api-reference/simulations/get-a-test-run) |
| `listAssistantTests` | `GET /assistants/{id}/tests` | `famulor list-assistant-tests` | [List simulation tests](https://docs.famulor.io/api-reference/simulations/list-simulation-tests) |
| `listTestSuiteRuns` | `GET /test-suite/runs` | `famulor list-test-suite-runs` | [List test runs](https://docs.famulor.io/api-reference/simulations/list-test-runs) |
| `listTestSuiteTests` | `GET /test-suite/tests` | `famulor list-test-suite-tests` | [List tests of all assistants](https://docs.famulor.io/api-reference/simulations/list-tests-of-all-assistants) |
| `runAssistantTest` | `POST /assistants/{id}/tests/{testId}/run` | `famulor run-assistant-test` | [Run simulation test](https://docs.famulor.io/api-reference/simulations/run-simulation-test) |
| `startTestSuiteRun` | `POST /test-suite/runs` | `famulor start-test-suite-run` | [Run several tests](https://docs.famulor.io/api-reference/simulations/run-several-tests) |
| `updateAssistantTest` | `PATCH /assistants/{id}/tests/{testId}` | `famulor update-assistant-test` | [Update simulation test](https://docs.famulor.io/api-reference/simulations/update-simulation-test) |
