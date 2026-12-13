# History Inbox

Use this workflow when a user asks what needs a person today: a failed handoff, a missed Loop call, an email or chat nobody answered, a note that mentions a teammate or an entry someone flagged by hand. The Inbox is a work list over calls, email threads, messaging conversations and Loop calls. It is **opt-in per workspace** and off until an owner or admin switches it on. Do not use it for transcripts, recordings or the full conversation list. Use [History](api/history.md) and the [calls toolset](toolsets/calls.md) for those.

## Check that the Inbox is on

Read `get_history_inbox_settings` or `GET /history/inbox/settings` (`settings:read`). `inbox_enabled` says whether the workspace uses it. While it is off, listing returns `409` and `needs_human` cannot be set. Turn it on only when the user asks, with `update_history_triage_settings` and `{"inbox_enabled":true}` (`PATCH /history/triage-settings`, `settings:write`, workspace owner or admin). Switching it on does not scan old conversations. An entry enters the Inbox through a rule below, a mention, a manual flag, or when someone assigns it to a person or sets its priority to `urgent` (reason `manual`).

## List the Inbox

Use `list_history` with `inbox_view`, or `GET /history/inbox` (`calls:read`). Other History filters such as `status`, `search` and `tags` are ignored in this mode.

| Choice | Values |
| --- | --- |
| `inbox_view` (REST `view`) | `mine_or_unassigned` (default for a user), `mine` (assigned to you or mentioning you), `unassigned`, `my_groups`, `open` (everything that needs a person), `solved` (solved or closed in the last 30 days), `ai_done` (handled by the assistant; no Loop calls) |
| `sort` | `waiting` (longest first, default), `sla` (nearest unmet deadline), `priority`, `newest` |
| `kind` | any of `call`, `email`, `messaging`, `loop` |
| Narrow further | `type`, `assistant_id`, `priority`, `severity`, `group`, `category`, `date_range`, `from`, `to`, or a saved `view_id` |

```bash
famulor list-history-inbox --view open --sort priority --kind call,loop
```

A credential without a user, such as a service account, has no "mine". It must use `open`, `unassigned`, `solved` or `ai_done`; otherwise the call fails with `400`. A member limited to some Inbox categories sees only those entries, and Loop calls follow the Loop access rules. `sort` has no effect for `solved` and `ai_done`. For `ai_done` there is no total: REST returns `meta.has_more` without `meta.pagination.total`, and the MCP tool returns `total: null` with `has_more` at the top level. Keep paging with `limit` and `offset` while `has_more` is true.

Each entry has `kind` and `id`. Open it with `get_history_triage` (`kind`, `id`) for notes, activity, suggestions, `state.inbox_reason` and `mentionable_user_ids`. The Inbox status of an entry (`open`, `pending`, `on_hold`, `solved`, `closed`) is separate from the call, email or conversation `status`.

## Act on an entry

- **Assign, prioritize or solve:** `update_history_triage` with the fields to change. With the Inbox on, assigning an entry to a person or setting `urgent` also puts it in the Inbox (reason `manual`), so confirm that with the user before assigning. Solving an entry removes it from the Inbox; reopening it puts it back with a fresh waiting time.
- **Flag or unflag by hand:** `update_history_triage` with `needs_human: true` (reason `manual`) or `false`. It needs the Inbox switched on.
- **Mention a teammate:** `add_history_comment` with `mentioned_user_ids`, up to 10 team members who may see the entry. Use the IDs from the entry's mentionable list. Each mentioned person sees the entry in `mine` while it is open; a mention does not reopen a solved or closed entry. A note stays internal; it is never sent to the customer.

Read the entry again after saving, as in [Loop history and triage](loop-history.md#assign-a-follow-up). `update_history_inbox_statuses` sets the same Inbox status on up to 100 entries; it does not change assignee, priority or `needs_human`. Check each result before retrying.

## Why an entry is in the Inbox

On a list entry, `triage.inbox_reason` is one of `handoff_failed`, `loop_missed`, `outside_hours`, `no_ai_reply`, `not_successful`, `callback_requested`, `negative_sentiment`, `mention` or `manual`. The last two always apply. The first seven are rules a workspace can switch, and not every rule applies to every source: Loop calls know only `loop_missed` and `callback_requested`, and `no_ai_reply` applies to email and messaging. `callback_requested` follows the workspace's triage switch unless a layer sets it.

## Change the rules

`get_history_inbox_settings` returns the rule layers: one workspace default, optional layers per assistant and one for Loop. The most specific layer wins and a layer stores only the switches it sets. Change one with `update_history_inbox_settings` or `PUT /history/inbox/settings` (`settings:write`, workspace owner or admin). Read first and send the smallest change.

```json
{"scope":"workspace","rules":{"negative_sentiment":true}}
{"scope":"assistant","assistant_id":"ASSISTANT_ID","enabled":false}
{"scope":"assistant","assistant_id":"ASSISTANT_ID","reset":true}
```

The last example removes the assistant layer so the workspace default applies again. The fields a workspace uses in the Inbox (`priority`, `severity`, `categories`, `group`) are `used_fields` of `update_history_triage_settings`. Switching on `callback_requested` uses additional workspace credits and needs the Message labels and triage plan feature. Confirm the cost first.

## Limits

- The Inbox does not change a call, reply or recording. Report an assignment separately from any callback or reply. Placing a call or sending a message needs its own authorization.
- A reseller's workspace shows the reseller's brand in customer-visible text. Do not add another product name to a reply a customer can see.
