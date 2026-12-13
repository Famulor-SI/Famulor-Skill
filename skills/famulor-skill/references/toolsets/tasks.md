# Tasks toolset

Durable exports, simulations, crawls, and campaign preparation. Connect only this group with `https://app.famulor.io/mcp?toolsets=tasks`.

This 2026-12-13 snapshot covers all 8 tools assigned to `tasks` in the canonical 648-tool registry. The live MCP `tools/list` response is authoritative for arguments, current availability, annotations, and plan or role gating. Never invent fields from this catalog.

Toolsets limit discovery context; they do not grant access. OAuth/API scopes and workspace roles are enforced separately. The Effect column reflects MCP risk annotations: `Delete/destructive` also covers overwrites or changes that can remove data or safeguards.

**Caution:** History exports can contain sensitive conversation data. Confirm export authority and handle download links privately; check asynchronous task status before claiming completion.

| Tool | Effect | Accepted scope | Execution | Purpose snapshot |
| --- | --- | --- | --- | --- |
| `create_history_task` | Write/action | `calls:write` | Immediate | Write a task into the workspace Inbox, for example a callback or a follow-up. It stays in the Inbox until it is solved or closed. With a user-owned credential the task is assigned to that user unless assignee_id says otherwise (null leaves it unassigned); a service-account credential leaves it unassigned. assignee_id notifies that person. The Inbox must be switched on (409 otherwise). Same as POST /api/v1/history/tasks. |
| `delete_history_task` | Delete/destructive | `calls:write` | Immediate | Delete a task with its notes and activity. Only the creator, workspace owners and admins can delete a task. Same as DELETE /api/v1/history/tasks/{id}. |
| `export_history_task` | Read-only | `calls:read` | Task required | Build a durable, private CSV export of workspace conversation history and return a short-lived download link. |
| `get_history_task` | Read-only | `calls:read` | Immediate | Read one task with its status, priority, assignee, due date, contact and source. Activity and notes: get_history_triage with kind task. Same as GET /api/v1/history/tasks/{id}. |
| `prepare_campaign_task` | Write/action | `campaigns:write or calls:write` | Task required | Validate and import a large audience into a paused campaign as a durable, cancellable preparation task. |
| `run_assistant_simulation_task` | Write/action | `assistants:write` | Task required | Run a durable assistant conversation simulation and return its provider-neutral test result when complete. |
| `run_knowledge_crawl_task` | Write/action | `knowledge:write or assistants:write` | Task required | Start a durable website knowledge crawl. The task can be polled, listed, or cancelled with the native MCP Tasks protocol. |
| `update_history_task` | Write/action | `calls:write` | Immediate | Change the title, description, contact or source of a task and its Inbox fields (inbox_status, priority, severity, assignee_id, group_id, add_category_ids, remove_category_ids, due_at). Omitted fields stay unchanged; assignee_id, group_id, severity, due_at and description accept null to clear. Send expected_updated_at (updated_at of the last read) to get 409 instead of overwriting someone else's edit. Same as PATCH /api/v1/history/tasks/{id}. |
