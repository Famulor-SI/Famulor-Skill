# Tasks toolset

Durable exports, simulations, crawls, and campaign preparation. Connect only this group with `https://app.famulor.io/mcp?toolsets=tasks`.

This 2026-12-23 snapshot covers all 3 tools assigned to `tasks` in the canonical 670-tool registry. The live MCP `tools/list` response is authoritative for arguments, current availability, annotations, and plan or role gating. Never invent fields from this catalog.

Toolsets limit discovery context; they do not grant access. OAuth/API scopes and workspace roles are enforced separately. The Effect column reflects MCP risk annotations: `Delete/destructive` also covers overwrites or changes that can remove data or safeguards.

**Caution:** History exports can contain sensitive conversation data. Confirm export authority and handle download links privately; check asynchronous task status before claiming completion.

| Tool | Effect | Accepted scope | Execution | Purpose snapshot |
| --- | --- | --- | --- | --- |
| `prepare_campaign_task` | Write/action | `campaigns:write or calls:write` | Task required | Validate and import a large audience into a paused campaign as a durable, cancellable preparation task. |
| `run_assistant_simulation_task` | Write/action | `assistants:write` | Task optional | Run a durable assistant conversation simulation and return its provider-neutral test result when complete. Clients without MCP Tasks get the result in the same call. |
| `run_knowledge_crawl_task` | Write/action | `knowledge:write or assistants:write` | Task required | Start a durable website knowledge crawl. The task can be polled, listed, or cancelled with the native MCP Tasks protocol. |
