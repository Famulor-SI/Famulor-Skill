# Drafts API operations

Reviewed 2026-12-23. 4 public operations. [All areas](index.md) · [Execution guide](../api-and-sdk.md)

Paths are relative to `https://app.famulor.io/api/v1`. Each operation ID is also the typed SDK method `client.api.<operationId>`. Look up its exact request contract with the bundled `find-operation.py`; CLI help reflects the installed version.

Hidden CLI operations require an interactive/browser flow or `famulor api` where appropriate; do not assume the displayed generated name is an available command.

| Operation ID / SDK method suffix | HTTP endpoint | CLI command | Purpose |
| --- | --- | --- | --- |
| `discardAssistantDraft` | `DELETE /assistants/{id}/draft` | `famulor discard-assistant-draft` | [Discard the assistant draft](https://docs.famulor.io/api-reference/drafts/discard-the-assistant-draft) |
| `getAssistantDraft` | `GET /assistants/{id}/draft` | `famulor get-assistant-draft` | [Get the assistant draft](https://docs.famulor.io/api-reference/drafts/get-the-assistant-draft) |
| `publishAssistantDraft` | `POST /assistants/{id}/draft/publish` | `famulor publish-assistant-draft` | [Publish the assistant draft](https://docs.famulor.io/api-reference/drafts/publish-the-assistant-draft) |
| `saveAssistantDraft` | `PATCH /assistants/{id}/draft` | `famulor save-assistant-draft` | [Save the assistant draft](https://docs.famulor.io/api-reference/drafts/save-the-assistant-draft) |
