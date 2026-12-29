# Changelog

## 2.8.40 · 2026-12-29

- Add your own yes/no questions as guardrails. Choose what happens on a yes in calls, website chat, messages and email: say a fixed text, give the assistant a hint or hand over to the team.
- Explain when a guardrail question puts a message or email conversation into the Inbox, and how to resume the assistant.
- Refresh the catalog to 689 tools and 693 operations. New are the Test Suite, recurring quality checks, phonebooks, Loop analytics and WhatsApp starter templates.

## 2.8.39 · 2026-12-23

- Explain how website calls, avatar calls and chats continue when a visitor changes the page (`continue_on_navigation`, on by default), and how to switch it off.
- Answer website visitors in the team chat, connect an external helpdesk and read visitor ratings.
- Save assistant changes as a draft, test them and publish them later. Resolve conflicts with live changes.
- Write playbooks, free-form or structured, and assign them to assistants and Missions.
- Upload hold music for Loop and warm transfers, transfer to an extension on the customer's own phone system, and stop or resume add-on renewals.
- Promote the History Inbox guide from preview. Add website team requests and the workspace's own status names.
- Note that a contact import updates known contacts and that network announcements count as unanswered calls.
- Name the separate retention field for each category, including every messaging channel.
- Connect an application via a direct custom channel or a signed reply webhook. Use stable user and conversation IDs for follow-ups.
- Block anonymous inbound calls for a workspace and verify the setting.
- Review knowledge base excerpts, confirm FAQ drafts and ask for missing details within the selected knowledge base.
- Set up Gemini Live Duplex 1 and the Fish Audio models where the workspace offers them.
- Refresh the catalog to 670 tools and 674 operations.

## 2.8.37 · 2026-12-14

- Add the History Inbox preview for views, rules, follow-up tasks, due dates, mentions and Milian notes. Check availability before using these steps and use the existing History triage tools where needed.
- Explain the Tasks tool, contact identification, permissions, metered requests, one-time confirmation and retention where supported.
- Test the preview contract separately from the released catalog of 644 tools and 645 operations.

## 2.8.36 · 2026-12-14

- Test a connected assistant on its assigned channel and check the exchange in History.
- Preview a WhatsApp callback with the published command. Check sender assignment, recipient permission and normal voice charges before calling. Only use the optional test flag when supported.

## 2.8.35 · 2026-12-14

- Link the hotel front desk example and the offline booking checks from the first steps and the voice booking recipe.

## 2.8.34 · 2026-12-14

- Set a default meeting location per native event type and choose whether the assistant asks. Check the booked location across calls, chat, messages and email.
- Map the ordered locations and assistant preference to the event type contract and the selected location to a booking.

## 2.8.33 · 2026-12-13

- Look up a recent dashboard suggestion, verify its evidence and manage Milian Autopilot for a workspace.
- Preserve the supplied script and distinguish a saved configuration from a successful call test.

## 2.8.32 · 2026-12-13

- Connect or disconnect individual inbound numbers without moving the assistant’s other lines. Show how to verify the current destination and safely change a Loop route.
- Refresh the phone number and Loop route contracts across API, CLI, SDK and MCP.

## 2.8.31 · 2026-12-13

- Share a workspace signature with selected Gmail and Outlook mailboxes. Verify paragraph breaks, drafts and local quote times.
- Include partner submissions and automation app connections in the catalog of 641 tools and 642 operations.

## 2.8.30 · 2026-12-13

- Check the reward type before describing a referral link, and use the recorded currency for partner commissions and refunds.

## 2.8.29 · 2026-12-13

- Configure separate Loop triage, Inbox categories and routing rules, then test the matching fields.

## 2.8.28 · 2026-12-13

- Verify the selected Outlook mailbox, watched folder and draft or send result with an incoming message.

## 2.8.27 · 2026-12-13

- Find Loop recording and transcription preferences, review automatic triage eligibility and resend a signed webhook for a single call.

## 2.8.26 · 2026-12-13

- Check when the completed reply and its interactive cards appear in web chat, Test Chat and WhatsApp.

## 2.8.25 · 2026-12-13

- Update the Inbox status for selected History entries and check each result before retrying.

## 2.8.24 · 2026-12-12

- Review workspace results, hourly counts and matched credit charges. Preview a proposed improvement and request approval before a billed chat comparison.
- Update the reference for 633 tools and 634 API operations with command and TypeScript mappings.

## 2.8.23 · 2026-12-12

- Preview and select Blur, Classic or Shimmer text for widget replies. Keep the existing theme and set the reply delay separately.

## 2.8.22 · 2026-12-12

- Check postal towns and area codes for German, Austrian and Swiss local numbers. Explain the optional Swiss address lookup and ask permission before sending a street.
- Sync the current 631 tools and 632 public operations with CLI and TypeScript mappings.

## 2.8.21 · 2026-12-11

- Check the estimated credits and request a one-off transcript or a new transcription of an existing Loop recording. Explain confirmation, safe retries and how to verify the result.
- Refresh all 620 MCP tools and 622 REST operations with their CLI and SDK mappings.

## 2.8.20 · 2026-12-11

- Document Loop transcription preferences, workspace analysis fields, timestamped call review and team triage. Include consent, access checks and dry-run examples.
- Document Loop history filters, member settings and the admin key lock, team group shortcuts and conference calling.
- Refresh the public references to 618 MCP tools and 620 REST operations, including the Loop completion event.

## 2.8.19 · 2026-12-09

- New guide **Privacy and data processing**: roles, where to request the DPA (**Settings → Legal**), Trust Center, AI region, no training, zero data retention on Famulor's managed voice AI infrastructure (directly connected providers keep their own terms), retention, breach and sub-processor notices. It is not legal advice.
- Per-assistant privacy controls under **Assistant Settings → Advanced → Privacy**: call recording, consent prompt at call start and PII redaction in transcripts.
- Start a recording, including with `set_loop_recording`, only after the other party has been informed and has consented. The customer is responsible for that consent.
- Data read through MCP or the API flows into your own AI client and is your responsibility there.
- AI region wording: with EU or US, AI processing runs in the chosen region wherever the model has an endpoint there; Global has no regional binding.
- Greeting and first-message templates now include a short AI disclosure. With the EU region, an assistant without one is deactivated.

## 2.8.18 · 2026-12-04

- Set separate desktop and mobile spacing for floating web widgets and find voice presence under General.

## 2.8.17 · 2026-12-04

- Use all or any conditions when listing Audience contacts or creating stored segments. The examples cover REST, MCP, CLI and TypeScript SDK.

## 2.8.16 · 2026-12-04

- Set up code tools and Run Code modules. The guide covers sample inputs, saved credentials and review before a live test.
- Refresh the skill references for Audience contact and segment filters. The current snapshot covers 609 MCP tools and 611 REST operations.

## 2.8.15 · 2026-11-29

- Document Skills over MCP in Claude for the first-party Famulor connector.
- Refresh the reference catalogs to 604 MCP tools and 606 REST operations.

## 2.8.14 — 2026-11-27

- Guide agents through two built-in assistant tools that use a connected channel during a conversation:
  - **Send WhatsApp template** (`send_whatsapp_template`): sends one approved template from a chosen sender to the caller's or chat's number or a fixed number. The assistant only fills the template variables, short and in written form (`28.11.2026, 10:00`, codes exactly as given). WhatsApp rejects a value spelled out the way it was spoken, and the assistant then retries once with written values.
  - **Notify team** (`notify_team`): posts a short note into a Slack, Discord or Microsoft Teams channel or a Google Chat space. For Teams, paste the channel link; for Google Chat, pick a space the Chat app belongs to. Mentions such as `@channel`, `@here`, `@everyone`, `@all` and Teams mentions are never sent. A note informs the team; it does not hand the conversation over.
- Both tools have their own cards under **Tools → Agent Connectors**: WhatsApp, Slack, Discord, Microsoft Teams and Google Chat. A card is locked when the plan does not include that channel.
- The bundled catalogs are refreshed from the app on 27 November 2026 (601 MCP tools, 603 API operations), including the busy-line forwarding fields (`busy_forward`).

## 2.8.13 — 2026-11-26

- See which campaign or ad brought a web widget conversation. The skill covers:
  - the switches **Capture visitor source** (`attribution_enabled`) and **Require consent** (`attribution_consent_required`), both on by default;
  - which UTM and click-ID parameters are kept, and that pages are stored without a query string;
  - `AiWidget.setConsent`, `AiWidget.setContext` and the `aiWidgetQueue`;
  - where the values appear: History, `metadata.attribution`/`metadata.context` in REST and MCP, `data.attribution`/`data.context` in automations, and `attribution`/`context` in call-completed webhooks.
- Guide agents through the other new web widget settings:
  - **Cards** (`interactive_responses.cards`) in the widget, Test Chat and messaging apps, with the limits for each channel;
  - allowed domains with **Allow all domains**, **Include www variants** and **Allow http**;
  - **Light/Dark/Auto** style, own colours and radius;
  - texts per language (`text_overrides`);
  - terms of use before a call or chat;
  - hiding the **“Powered by”** line.
- The bundled catalogs now include 601 MCP tools and 603 API operations, including the new Playbooks area.

## 2.8.12 — 2026-11-21

- Create a Milian Mission from the template gallery: list templates through MCP `list_mission_templates`, `GET /mission-templates`, CLI or SDK, ask for each input, fill in the placeholders and create the mission with `create_routine`. Templates that run on events (Beta) are set up in the app. The bundled catalogs now include 551 MCP tools and 547 API operations.
- Point app vendors and developers to the public [Famulor Marketplace](https://github.com/Famulor-SI/famulor-marketplace): submit a connector (MCP server or API tool) or an automation template by pull request, or request a missing app. The Famulor team reviews each entry and adds merged entries to the app with the next release.

## 2.8.11 — 2026-11-21

- Explain call failures before dialing: **Destination not enabled** (`carrier_rate_missing`) means calls to that destination need support to enable them; check the balance for `insufficient_credits`.
- Explain how to change or turn off the knowledge search announcement per assistant, including the 500-character limit, the language default and how Realtime, Full Duplex and text chat behave.
- Explain how to recover when a custom WhatsApp draft already exists for the same sender, name and language (HTTP 409).
- Match WhatsApp template sends to signed `whatsapp.message_status` webhook events and test the receiver. Guide agents through two or three native quick-reply buttons in WhatsApp conversations.
- Explain Flow Builder conditions: routing question, Conversation, Fixed rules and Rules + conversation, rule priority, required rules, the default path and where conversation-based routing is available. Test a condition with Test path or the saved-condition preview in REST, MCP, CLI and SDK.
- Guide multi-country RCS setup: recipient countries, the Germany default for a new draft, the revision check before booking and RCS company senders in the automation **Send SMS** step.
- Document Messenger Business Login Page selection through MCP, CLI and SDK for root workspaces.

## 2.8.10 — 2026-11-21

- Move the repository to the Famulor-SI GitHub organization. Install commands, plugin manifests and links now use `Famulor-SI/Famulor-Skill`; old `bekservice/Famulor-Skill` links redirect.
- Tell agents to check the effective Calls retention period first. With 0 days, the transcript and recording of a completed call may no longer be in History when a later task runs.

## 2.8.9 — 2026-11-20

- Guide agents through checking WhatsApp delivery receipts in conversation History and automation run details.

## 2.8.8 — 2026-11-20

- Guide agents through previewing a regional move for an existing Twilio number, confirming both call directions and restoring its previous route. Include the managed trunk option in the public API, CLI, SDK and MCP catalogs.

## 2.8.7 — 2026-11-19

- Document preview, switch and restore for existing Twilio numbers, including outbound-only changes and verifying the target for incoming calls.

## 2.8.6 — 2026-11-19

- Document how to set recurring public holidays for a native booking event type and verify the resulting slots before offering an appointment.
- Refresh the bundled REST, CLI, SDK and MCP catalogs for holiday discovery and event-type settings.
- Document the title and description for a white-label custom domain link preview. Verify the saved result with the settings API or MCP before sharing a link.

## 2.8.5 — 2026-11-18

- Document how to create a connection for each Twilio voice region with one Auth Token in the dashboard, and when API clients can use US1 credentials for SMS.

## 2.8.4 — 2026-11-18

- Document Twilio voice regions for one-click number import and reuse of a connected Twilio account.
- Refresh the carrier connection request fields and command options in the bundled public contract.

## 2.8.3 — 2026-11-17

- Explain how to select a voice for Pipeline or Half-Cascade spoken output, including checking the assistant's spoken languages and listening to a sample.

## 2.8.2 — 2026-11-16

- Document the workspace setting for automatic call blocking, including its admin write permissions and how it differs from an existing block.
- Refresh the public REST, CLI, SDK and MCP catalogs from the same reviewed contract.

## 2.8.1 — 2026-11-15

- Add a GPT-Live Full Duplex guide and a worked reception example with language choice, pronunciation, interruption and confirmed tool outcomes.
- Explain how to compare compatible conversation voices and where to put native pronunciation hints.
- Add audio and tool-receipt regression scenarios for dictation, corrections and slow booking workflows.

## 2.8.0 — 2026-11-12

- Add a campaign guide: choose a ready-made sequence from the template gallery in the user's language, fill the SMS & RCS and WhatsApp senders when `needs_sender` is set, and save it with `create_campaign` or `update_campaign`. Template and sender ids come only from the workspace.
- Explain call sequences: call and message steps, attempts, AI-described and rule-based outcomes, built-in No response, Other and Do not call, reply routes, contact-local calling hours, public holidays, double dial and local-presence number pools.
- Explain the launch: `launch_campaign` needs `compliance_attestation: true`, which only the human (or the API key holder) may confirm for that campaign; `sequence_hash` guards against a changed sequence; scheduling, cancelling, pausing, editing a paused campaign, re-confirming on resume and duplicating a completed one.
- Explain contact stages, outcomes and the analytics funnel (dialed, connected, converted, conversion rate, messages sent, outcome Sankey).
- Refresh the public REST, CLI, SDK and MCP catalogs: 541 MCP tools and 535 operations, including the campaign template gallery, launch, pause, resume, schedule cancellation, duplication and analytics, plus app action tools, Cal.com connections, US DNC registry checks and suppression direction.

## 2.7.3 — 2026-11-08

- Document RCS test numbers: up to five personal mobile numbers can exchange RCS-only messages with a booked company sender while it awaits approval; assistant replies follow the connection's automatic-replies setting.
- Describe the automatic 15-minute re-check of senders in network review, automatic activation of company-only RCS connections at the first approval only, and the approval email.
- Use the web app's **Settings → Channels → SMS & RCS** path.
- Refresh the public REST, CLI, SDK and MCP catalogs, including the new test-number operation and Audience contact deletion.

## 2.7.2 — 2026-11-05

- Add the booking deletion workflow and refresh the public REST, CLI, SDK and MCP catalogs.

## 2.7.1 — 2026-11-05

- Describe how to clear the default RCS fallback while retaining the existing SMS connection and other assigned numbers.

## 2.7.0 — 2026-11-04

- Document RCS as an optional part of the SMS channel: company sender drafts, branding, consent, review, explicit setup-credit acceptance, activation and delivery policy.
- Document explicit incoming RCS default routing, optional send transport metadata and identical plain-text SMS fallback.
- Explain separate company setup, sending, delivery and receipt usage rates, including one-time creation units and variable null credit amounts.
- Explain basic UTF-8 byte classes, Unicode SMS fallback segments, rich content and incoming RCS replies without inventing a separate channel.
- Refresh 518 MCP tools and 512 public API operations with matching CLI and SDK mappings. Distribution assets are prepared locally; publication remains separate.

## 2.6.4 — 2026-11-04

- Refresh the 510-tool MCP catalog, public request contracts and client mappings for 504 operations, including the optional published no-failures condition for manual/scheduled Milian Missions.
- Explain the explicit approval boundary, one-to-six owned automation references, shared call/runtime limits and zero-model empty checks. Incomplete reads never prove that no failures occurred.

## 2.6.3 — 2026-11-04

- Explain safe runtime variable substitution in messaging, email and SMS tools, external CRM identifiers, target-assistant attribute permissions and post-call follow-up regression checks.

## 2.6.2 — 2026-11-02

- Explain how to replace or deactivate an unused payment link in the operator’s billing scope and schedule a running subscription to end at period end.

## 2.6.1 — 2026-11-02

- Number buyers can review the quoted monthly rent and setup fee in the checkout currency. The skill explains how to refresh an offer for the same number and how to handle an address or voice-capability conflict.
- Refreshed the public catalog of 509 MCP tools and 503 API operations and aligned the README with the bundled references.

## 2.6.0 — 2026-11-01

- Refresh the bundled catalogs to the 2026-11-01 public contracts: 509 MCP tools and 503 public API operations, including cancelling a running CRM sync.
- Number verification: every verification needs an address, even where the country's rules list no address document. An older verification in review or approved without one (`has_address: false`) gets it with `add_number_verification_address` / `POST /phone-numbers/verifications/{id}/address` (`famulor add-phone-number-verification-address`); it is not resubmitted and stays approved.
- Buying a number: `verification_address_required` names the verification that still needs its address; `bundle_address_missing` is a support case.

## 2.5.0 — 2026-10-29

- Refresh the bundled catalogs to the 2026-10-29 public contracts. Still 507 MCP tools and 501 public API operations.
- Live chat: optional quick replies. Clickable answers in website chat and Test Chat, off until enabled. A click is the visitor's next message. Phone, WhatsApp, Messenger, Slack and email do not show them.
- Voice: a human-transfer tool can have its own hours. Outside those hours the transfer is refused and the call continues.
- History: transcripts are read in spoken order, including older calls. A greeting can appear after the caller's first words.
- Quality Assurance: a call with no caller speech is not scored and not charged. A scored call's judge can see the assistant's tool actions.

## 2.4.0 — 2026-10-28

- Refresh the bundled catalogs to 507 MCP tools and 501 public API operations.
- Automations: folders (list, create, rename, delete; `folder_id` on list, create and update), keyless export and import, share links (share, read, revoke, import from a link) and built-in templates (list, read, use). Imports, share links and templates always create drafts; connections, keys, workspace ids and captured test data are removed and listed as setup steps.
- Going live is refused while a draft still has required fields or placeholders (`YOUR_API_KEY`, `YOUR_ID`, `https://YOUR_WEBHOOK_URL`) open.

## 2.3.0 — 2026-10-27

- Refresh the bundled catalogs to 494 MCP tools and 488 public API operations, including duplicating an automation as an inactive draft and ten new messaging channels in the request contracts.
- Voice: announce a human transfer only in the turn that performs it. Offers and questions start nothing, an announced transfer, SMS, email or hang-up is carried out, and the assistant stays silent after a completed transfer.
- Booking: Cal.com meeting locations, the optional “Ask callers which location they prefer” setting, the caller's number for a phone-call location and confirmation emails in the conversation language.
- Messaging: LINE, Sendblue, Linq, Zernio, Mattermost, Webex, Lark/Feishu, Linear, Notion and Twitch, with reply formats, group-thread follow-ups without a new mention and Meta's 24-hour window for Messenger and Instagram.
- Testing: regression scenarios for an announced transfer, a declined transfer offer and a booking with a location choice; check remote MCP tools in a real conversation.
- Installation: Cursor signs in with OAuth natively.

## 2.2.2 — 2026-10-21

- Document customer assistant handoffs across messaging and native email, persistent target selection, channel restrictions and acceptance checks.
- Refresh the public API catalog with the optional target greeting setting; retain existing operation IDs and client mappings.
- Keep Milian identified as the platform copilot, separate from customer assistants.

## 2.2.1 — 2026-10-21

- Add four complete worked examples inspired by the public demo gallery: hotel front desk, drive-thru, order support across channels, and lead qualification.
- Show full prompts, setting placement, required runtime capabilities, illustrative conversations, failure paths and acceptance criteria.
- Add a model assistant deliverable and progressive example routing inside the installable skill.
- Clearly separate fictional demo role-play, illustrative test fixtures and verified actions in a customer integration.

## 2.2.0 — 2026-10-21

- Add practical channel-specific guidance for voice assistants, WhatsApp, website chat and email, with adaptable prompts and evaluation scenarios.
- Explain which instructions belong in shared prompts, channel prompts, tools, knowledge and settings.
- Refresh all 14 MCP toolset references to 493 tools and add a complete 487-operation REST/CLI/TypeScript API index with offline lookup.
- Add use-case navigation and verified installation guidance for Claude, ChatGPT, Codex, Cursor and Gemini CLI.
- Add a Claude Code marketplace manifest, portable skill metadata, contribution and security guides, and issue templates.
- Add deterministic ZIP/skill packaging, SHA-256 release checksums and automated validation.
- Preserve the separate 11-tool read-only Assistant & History profile; the public skill does not expand connection permissions.

## 2.1.6

Official Famulor mark and the 439-tool MCP catalog. Earlier release details are available in [GitHub Releases](https://github.com/Famulor-SI/Famulor-Skill/releases).
