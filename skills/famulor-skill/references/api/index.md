# Public API operation index

Reviewed 2026-12-29: **693 operations across 44 areas**. Every operation is cross-checked against the generated CLI catalog and TypeScript SDK descriptors.

Use this index to find the right endpoint. Open only the relevant area; use [API, CLI and SDK guidance](../api-and-sdk.md) for authentication, execution and verification. Public reseller operations remain subject to the authenticated workspace's entitlement and permissions.

Inspect a request's parameters, body constraints, actual CLI flags and response media types without network access:

```bash
python3 skills/famulor-skill/scripts/find-operation.py createAssistant
python3 skills/famulor-skill/scripts/find-operation.py --search whatsapp
```

When installed separately, run the script from your installed skill folder as `python3 scripts/find-operation.py ...`. The lookup includes only reachable request-schema definitions. It omits examples, default values and response properties; the live public OpenAPI and installed client's help remain authoritative.

The full API uses `https://app.famulor.io/api/v1` plus the relative paths shown here. The SDK method is always `client.api.<operationId>`. MCP tool names and schemas are separate; use the [MCP toolset references](../toolsets/assistants.md) to discover them instead of translating API names.

| Area | Operations | Reference |
| --- | ---: | --- |
| API Keys | 4 | [API Keys](api-keys.md) |
| Account | 4 | [Account](account.md) |
| Assistants | 27 | [Assistants](assistants.md) |
| Automations | 46 | [Automations](automations.md) |
| Avatars | 7 | [Avatars](avatars.md) |
| Billing | 23 | [Billing](billing.md) |
| Bookings | 17 | [Bookings](bookings.md) |
| Callbacks | 2 | [Callbacks](callbacks.md) |
| Caller IDs | 4 | [Caller IDs](caller-ids.md) |
| Calls | 13 | [Calls](calls.md) |
| Campaigns | 19 | [Campaigns](campaigns.md) |
| Carrier Connections | 12 | [Carrier Connections](carrier-connections.md) |
| Catalog | 3 | [Catalog](catalog.md) |
| Dashboards | 13 | [Dashboards](dashboards.md) |
| Drafts | 4 | [Drafts](drafts.md) |
| Famulor Loop | 49 | [Famulor Loop](famulor-loop.md) |
| History | 53 | [History](history.md) |
| Integrations | 20 | [Integrations](integrations.md) |
| Knowledge Bases | 32 | [Knowledge Bases](knowledge-bases.md) |
| Leads | 19 | [Leads](leads.md) |
| Messaging | 38 | [Messaging](messaging.md) |
| Migrations | 2 | [Migrations](migrations.md) |
| Milian | 5 | [Milian](milian.md) |
| Milian Missions | 26 | [Milian Missions](milian-missions.md) |
| Partner Program | 14 | [Partner Program](partner-program.md) |
| Phone Numbers | 17 | [Phone Numbers](phone-numbers.md) |
| Phonebooks | 6 | [Phonebooks](phonebooks.md) |
| Playbooks | 7 | [Playbooks](playbooks.md) |
| QA | 9 | [QA](qa.md) |
| SIP Trunks | 5 | [SIP Trunks](sip-trunks.md) |
| SMS | 10 | [SMS](sms.md) |
| Segments | 6 | [Segments](segments.md) |
| Settings | 37 | [Settings](settings.md) |
| Shopify | 16 | [Shopify](shopify.md) |
| Simulations | 13 | [Simulations](simulations.md) |
| Suppression | 4 | [Suppression](suppression.md) |
| Tools | 31 | [Tools](tools.md) |
| Translation | 7 | [Translation](translation.md) |
| Versions | 5 | [Versions](versions.md) |
| Voices | 9 | [Voices](voices.md) |
| Webhook Subscriptions | 4 | [Webhook Subscriptions](webhook-subscriptions.md) |
| White Label | 29 | [White Label](white-label.md) |
| Widgets | 7 | [Widgets](widgets.md) |
| Workspaces | 15 | [Workspaces](workspaces.md) |
