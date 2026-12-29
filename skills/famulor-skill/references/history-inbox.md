# History Inbox

**Check availability.** Before using these steps, verify that the connected workspace exposes the relevant operations, parameters and tools. If Inbox settings or tasks are unavailable, use [History](api/history.md) and `get_history_triage` for existing entries. Do not promise a new task, a due date or a reply from Milian. A bulk status tool alone does not establish support for standalone tasks.

Check the live schemas before using each example. Ask before changing workspace rules, assigning a person, adding a note, creating or deleting a task, or spending credits. A test of this guide must not send a message or start a call without approval.

Use this workflow when a user asks what needs a person today: a failed handoff, a missed Loop call, an email or chat nobody answered, a note that mentions a teammate, a follow-up task or an entry someone flagged by hand. The Inbox is a work list over calls, email threads, messaging conversations, Loop calls and standalone tasks. It is **opt-in per workspace** and off until an owner or admin switches it on. Do not use it for transcripts, recordings or the full conversation list. Use [History](api/history.md) and the [calls toolset](toolsets/calls.md) for those.

## Check that the Inbox is on

Read `get_history_inbox_settings` or `GET /history/inbox/settings` (`settings:read`). `inbox_enabled` says whether the workspace uses it. While it is off, listing returns `409` and `needs_human` cannot be set. Turn it on only when the user asks, with `update_history_triage_settings` and `{"inbox_enabled":true}` (`PATCH /history/triage-settings`, `settings:write`, workspace owner or admin). Switching it on does not scan old conversations. An entry enters the Inbox through a rule below, a mention, a manual flag, or when someone assigns it to a person or sets its priority to `urgent` (reason `manual`).

## List the Inbox

Use `list_history` with `inbox_view`, or `GET /history/inbox` (`calls:read`). Other History filters such as `status`, `search` and `tags` are ignored in this mode.

| Choice | Values |
| --- | --- |
| `inbox_view` (REST `view`) | `mine_or_unassigned` (default for a user), `mine` (assigned to you or mentioning you), `unassigned`, `my_groups`, `open` (everything that needs a person), `solved` (solved or closed in the last 30 days), `ai_done` (handled by the assistant; no Loop calls) |
| `sort` | `waiting` (longest first, default), `sla` (earliest due date or unmet reply target; "Due soonest" in the app), `priority`, `newest` |
| `kind` | any of `call`, `email`, `messaging`, `loop`, `task` |
| Narrow further | `type`, `assistant_id`, `assignee` (user IDs, `me` or `unassigned`), `priority`, `severity`, `group`, `category`, `date_range`, `from`, `to`, or a saved `view_id` |

```bash
famulor list-history-inbox --view open --sort priority --kind call,loop
```

A credential without a user, such as a service account, has no "mine". It must use `open`, `unassigned`, `solved` or `ai_done`; otherwise the call fails with `400`. A member limited to some Inbox categories sees only those entries, and Loop calls follow the Loop access rules. `sort` has no effect for `solved` and `ai_done`. For `ai_done` there is no total: REST returns `meta.has_more` without `meta.pagination.total`, and the MCP tool returns `total: null` with `has_more` at the top level. Keep paging with `limit` and `offset` while `has_more` is true.

Each entry has `kind` and `id`. Open it with `get_history_triage` (`kind`, `id`) for notes, activity, suggestions, `state.inbox_reason` and `mentionable_user_ids`. The Inbox status of an entry (`open`, `pending`, `on_hold`, `solved`, `closed`) is separate from the call, email or conversation `status`.

## Act on an entry

- **Assign, prioritize or solve:** `update_history_triage` with the fields to change. With the Inbox on, assigning an entry to a person or setting `urgent` also puts it in the Inbox (reason `manual`), so confirm that with the user before assigning. Solving an entry removes it from the Inbox; reopening it puts it back with a fresh waiting time.
- **Flag or unflag by hand:** `update_history_triage` with `needs_human: true` (reason `manual`) or `false`. It needs the Inbox switched on.
- **Mention a teammate:** `add_history_comment` with `mentioned_user_ids`, up to 10 team members who may see the entry. Use the IDs from the entry's mentionable list. Each mentioned person sees the entry in `mine` while it is open; a mention does not reopen a solved or closed entry. A note stays internal; it is never sent to the customer.
- **Set a due date:** `update_history_triage` with `due_at` (ISO date-time, or `null` to clear). It works on conversations and tasks. See [Due dates](#due-dates).

Read the entry again after saving, as in [Loop history and triage](loop-history.md#assign-a-follow-up). `update_history_inbox_statuses` sets the same Inbox status on up to 100 entries, tasks included; it does not change assignee, priority or `needs_human`. Check each result before retrying.

## Why an entry is in the Inbox

On a list entry, `triage.inbox_reason` is one of `team_requested`, `handoff_failed`, `loop_missed`, `outside_hours`, `no_ai_reply`, `not_successful`, `callback_requested`, `negative_sentiment`, `mention` or `manual`. `mention` and `manual` always apply. `team_requested` means a customer is waiting for a person: a website visitor through the widget's [helpdesk handoff](messaging-and-channels.md#team-chat-and-ratings), or a messaging or email customer after a [guardrail question](assistant-design.md#guardrails-and-your-own-questions) with the action `transfer`. The other seven are rules a workspace can switch, and not every rule applies to every source: Loop calls know only `loop_missed` and `callback_requested`, and `no_ai_reply` applies to email and messaging. `callback_requested` follows the workspace's triage switch unless a layer sets it.

## Change the rules

`get_history_inbox_settings` returns the rule layers: one workspace default, optional layers per assistant and one for Loop. The most specific layer wins and a layer stores only the switches it sets. Change one with `update_history_inbox_settings` or `PUT /history/inbox/settings` (`settings:write`, workspace owner or admin). Read first and send the smallest change.

Enable the negative sentiment rule for the workspace.

```json
{"scope":"workspace","rules":{"negative_sentiment":true}}
```

Disable the assistant layer.

```json
{"scope":"assistant","assistant_id":"ASSISTANT_ID","enabled":false}
```

Reset an assistant to the workspace defaults.

```json
{"scope":"assistant","assistant_id":"ASSISTANT_ID","reset":true}
```

The fields a workspace uses in the Inbox (`priority`, `severity`, `categories`, `group`) are `used_fields` of `update_history_triage_settings`. Switching on `callback_requested` uses additional workspace credits and needs the Message labels and triage plan feature. Confirm the cost first.

## Use the workspace's own names

A workspace can rename and recolor statuses, priorities and severities, for example **Pending** as "Waiting for patient", and hide **Pending**, **On hold** and **Closed** from the menus. Read `display_labels` with `get_history_triage_settings` and use those names when you talk to the user. Only the display changes: filters, automations and API calls keep `pending`, `sev1` and the other stored values. Do not set a hidden status.

To change names, an owner or admin sends `display_labels` with `update_history_triage_settings` (labels up to 32 characters). The object replaces all saved names, so read and merge it first. `{}` resets everything.

## Tasks

A task is an Inbox entry of its own, with no call, email or chat behind it, for example "Prepare offer for Mueller GmbH by tomorrow". It stays in the Inbox until someone solves it. Creating one needs the Inbox switched on (otherwise `409`). Owners, admins and members create and edit tasks; viewers and billing members read them.

| Action | MCP tool | REST (scope) |
| --- | --- | --- |
| List | `list_history_tasks` | `GET /history/tasks` (`calls:read`) |
| Read | `get_history_task` | `GET /history/tasks/{id}` (`calls:read`) |
| Create | `create_history_task` | `POST /history/tasks` (`calls:write`) |
| Change | `update_history_task` | `PATCH /history/tasks/{id}` (`calls:write`) |
| Delete | `delete_history_task` | `DELETE /history/tasks/{id}` (`calls:write`) |

- **List filters:** `status` (`open`, `pending`, `on_hold`, `solved`, `closed`, `unresolved` = open, pending and on hold), `assignee_id`, `lead_id`, `contact_phone`, `contact_email`, `source_kind`, `source_id`, `assistant_id`, `q`, `due_before`, `limit` and `cursor`. Newest first.
- **Create:** `title` is required. Optional `description`, `assignee_id`, `due_at`, `priority`, `category_ids`, a first `note`, contact fields (`lead_id`, `contact_name`, `contact_phone`, `contact_email`) and the source entry (`source_kind` of `call`, `email`, `messaging` or `loop`, plus `source_id`). A user-owned credential assigns the task to that user unless `assignee_id` says otherwise (`null` leaves it unassigned); a service-account credential leaves it unassigned. Setting `assignee_id` notifies that person, so confirm the assignee first.
- **Change:** send only the fields to change. Besides title, description, contact and source it takes the Inbox fields `inbox_status`, `priority`, `severity`, `assignee_id`, `group_id`, `add_category_ids`, `remove_category_ids` and `due_at`. `assignee_id`, `group_id`, `severity`, `due_at` and `description` accept `null` to clear. Send `expected_updated_at` from your last read to get `409` instead of overwriting a colleague's edit.
- **Delete:** only the creator, owners and admins. The task's notes and activity go with it. Ask before deleting; to finish a task, set `inbox_status` to `solved` instead.
- **Notes and activity:** read them with `get_history_triage` and `kind` `task`. `update_history_triage` and `add_history_comment` accept `task` as `kind` like any other entry.

```bash
famulor create-history-task --title "Prepare a sample offer" --due-at 2027-01-14T09:00:00+01:00 --dry-run
```

## Due dates

`due_at` is available on every Inbox entry, conversation or task. Set it with `update_history_triage` (any entry) or `create_history_task` and `update_history_task` (tasks). Read it back afterwards. The **Due soonest** sort of the app is `sort=sla` in the API: it orders by the due date or the reply target, whichever comes first. To find tasks that are due, use `list_history_tasks` with `due_before`.

## Hand a note to Milian

`add_history_comment` with `ask_milian: true` hands the note's text to Milian as a task. Milian answers as a note on the same entry. It works on calls, messaging, email, Loop calls and tasks.

- **Authorization:** the key needs `milian:write` in addition to `calls:write`, and it must belong to a team member. A service-account key gets `400`; viewers and billing members get `403`. Check the scopes with the user before sending.
- **Billing:** a note with `ask_milian` is billed like a Milian chat message. Say so before using it in a loop or for many entries. A workspace where Milian is off or out of credits gets a short note instead of an answer.
- **What Milian may do:** it changes the entry itself directly (priority, assignee, status, due date, notes, a task for that entry) and reports what it changed. Before anything outward (sending a message), deleting, or changing another entry it writes one line about what it would do and waits.
- **Confirm:** the same person confirms with a new note, `@Milian yes`, within 24 hours. Someone else's "yes", a changed request or a "yes" after 24 hours does nothing.
- **One run at a time:** while Milian works on your last request for this entry, a second note gets "Milian is still working on your last request." instead of a new run. Wait for the answer note before sending another.
- **Branding:** a white-label workspace names the copilot differently. Use that name when you talk to its users.

```json
{"body":"Is this the customer from last week's invoice dispute? Set the priority if so.","ask_milian":true}
```

Read the entry with `get_history_triage` for Milian's answer note. Use [Milian](toolsets/milian.md) for general workspace questions that are not tied to an entry.

## Let an assistant write tasks

The built-in tool **Tasks** lets an assistant check, create and update Inbox tasks for the person it is talking to. You configure it in the app under **Tools** and assign it to the assistant; it is not an MCP tool of its own. It works on phone and web calls and in every chat and email channel, and task actions cost no credits.

- **Switches:** check existing tasks and create tasks are on by default; update tasks (set `pending` or `solved`, add a note, move the due date) is off. At least one of the first three must stay on. Optional: a default assignee and up to five categories for new tasks.
- **`include_team_tasks`:** off by default. Off, the assistant finds and changes only tasks assistants created. On, it also sees and may change tasks the team created for that contact and may read their titles aloud. Turn it on only after the user agrees to that.
- **Identified contact required:** a Famulor contact, an E.164 phone number (for example `+4915112345678`) or an email the channel verified. A withheld number, an extension, a national-format number or a number the caller dictates identifies nobody; the assistant then says it cannot work with tasks.
- **Limits:** at most 3 new tasks per call or conversation, no duplicate of an open task with the same title from the last 7 days, no changes to closed tasks. A due time without an offset counts as workspace local time; a time in the past is refused. Voice simulations write no tasks.

Tasks written this way show the assistant's name in the activity and carry a link to the source call or conversation. Inbox must be on, or the assistant reports it cannot write the task.

## Data retention

Inspect `get_retention_settings` before quoting any retention period. Where separate categories are available, confirm the settings for Loop calls including recordings and voicemail, and for solved or closed Inbox tasks. Open tasks are kept under this policy. Where available, every category on the page, each messaging channel included, has its own field `<category>_months` in `update_retention_settings`. Internal notes, activity, Inbox state and Milian replies follow the underlying entry. Check the [retention guide](privacy-and-legal.md) before advising on deletion.

## Limits

- The Inbox does not change a call, reply or recording. Report an assignment separately from any callback or reply. Placing a call or sending a message needs its own authorization.
- A reseller's workspace shows the reseller's brand in customer-visible text. Do not add another product name to a reply a customer can see.
