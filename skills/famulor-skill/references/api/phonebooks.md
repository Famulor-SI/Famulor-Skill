# Phonebooks API operations

Reviewed 2026-12-29. 6 public operations. [All areas](index.md) · [Execution guide](../api-and-sdk.md)

Paths are relative to `https://app.famulor.io/api/v1`. Each operation ID is also the typed SDK method `client.api.<operationId>`. Look up its exact request contract with the bundled `find-operation.py`; CLI help reflects the installed version.

Hidden CLI operations require an interactive/browser flow or `famulor api` where appropriate; do not assume the displayed generated name is an available command.

| Operation ID / SDK method suffix | HTTP endpoint | CLI command | Purpose |
| --- | --- | --- | --- |
| `createPhonebook` | `POST /phonebooks` | `famulor create-phonebook` | [Create a phonebook](https://docs.famulor.io/api-reference/phonebooks/create-a-phonebook) |
| `deletePhonebook` | `DELETE /phonebooks/{id}` | `famulor delete-phonebook` | [Delete a phonebook](https://docs.famulor.io/api-reference/phonebooks/delete-a-phonebook) |
| `getPhonebook` | `GET /phonebooks/{id}` | `famulor get-phonebook` | [Get a phonebook](https://docs.famulor.io/api-reference/phonebooks/get-a-phonebook) |
| `listPhonebooks` | `GET /phonebooks` | `famulor list-phonebooks` | [List phonebooks](https://docs.famulor.io/api-reference/phonebooks/list-phonebooks) |
| `renewPhonebookPassword` | `POST /phonebooks/{id}/password` | `famulor renew-phonebook-password` | [Renew a phonebook password](https://docs.famulor.io/api-reference/phonebooks/renew-a-phonebook-password) |
| `updatePhonebook` | `PATCH /phonebooks/{id}` | `famulor update-phonebook` | [Update a phonebook](https://docs.famulor.io/api-reference/phonebooks/update-a-phonebook) |
