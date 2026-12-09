# Privacy and data processing

Use this guide when a user asks about data protection, the data processing agreement (DPA), the AI region, retention, recording or AI disclosure. It summarizes Famulor's DPA of 7 December 2026. This is not legal advice: the customer checks its own obligations, and the signed DPA governs.

## Roles and the DPA

- The customer is the controller. Famulor (BEK Service GmbH) is the processor.
- The workspace owner concludes the DPA under **Settings → Legal → Request DPA** (<https://app.famulor.io/settings?panel=legal>). Customers of a reseller ask their reseller.
- Sub-processors and security information are in the [Trust Center](https://docs.famulor.io/support/trust-center).
- Famulor announces a new or replaced sub-processor at least 30 days in advance, by email to the owner address or in the platform. The customer can object in text form, with reasons, until that period ends.
- Famulor reports a personal data breach without undue delay, and no later than 48 hours after becoming aware of it.
- Services the customer connects itself (its own AI provider keys, CRM, calendar, Zapier or n8n, its own carrier or SIP trunk) are not Famulor sub-processors. The customer is responsible for them.

## MCP, API and your own AI client

Data you read through MCP, the REST API, the CLI or the SDK leaves Famulor and flows into your own AI client or agent. That processing is your own responsibility and is outside Famulor's DPA; the terms of your AI client's provider apply. Retrieve only the data the task needs.

## AI region

The workspace AI region (`get_ai_inference_settings`) decides where AI processing runs:

- **EU** or **US:** AI processing runs in the chosen region wherever the model or function has an endpoint there. Fallback providers during outages stay inside that region.
- **Global:** no regional binding. The platform uses the nearest location and can fall back to other regions.

Do not claim that every processing step stays in one region. Which models are available where: [AI regions](https://docs.famulor.io/settings/ai-regions) and the [model overview](https://www.famulor.io/ai-models). The models and regions a workspace actually used are in the data overview under **Settings → Legal**, which can be saved as a PDF as a basis for the customer's own transfer assessment.

## No training and provider retention

Famulor does not use conversation or message content to train or improve AI models or for its own purposes, apart from anonymized usage statistics that cannot identify a person. It uses only speech-recognition, language-model and speech providers that have committed not to train on the data.

- **Famulor's managed voice AI infrastructure:** model requests are processed with zero data retention on every plan. The provider processes the data only to run the request and does not keep it afterwards.
- **Directly connected providers** (for example OpenAI and Google realtime models, ElevenLabs voices, Soniox and Gladia speech recognition, the Anam avatar): their own retention terms apply, unless the Enterprise workspace is limited to models with zero data retention. The no-training commitment still applies to them.
- **Enterprise:** on request, Famulor limits a workspace on an Enterprise plan to models with zero data retention; zero data retention then applies to all model requests of that workspace. Ask the [Enterprise team](https://www.famulor.io/enterprise).

Do not claim zero data retention for every model, except for an Enterprise workspace that Famulor has limited to models with zero data retention. Zero data retention at the model provider is separate from how long Famulor stores workspace data (see Retention).

## Retention

Set deletion periods under **Settings → Data Retention** (`get_retention_settings`): 1 to 24 months per category (calls with recordings and transcripts, campaign leads, chats and messages, emails, SMS). The plan default is 24 months. Enterprise plans can also set 0 days for stored workspace data. Support deletes a single record on request when the customer cannot delete it in the platform.

## Privacy controls per assistant

Under **Assistant Settings → Advanced → Privacy** ([consent and privacy](https://docs.famulor.io/assistants/conversation-quality#consent)):

- **Call recording:** on or off for this assistant.
- **Consent prompt:** asks for consent at the start of the call, by voice or keypad. Choose what happens on refusal, for example continuing without recording.
- **PII redaction:** selected categories are replaced with `[REDACTED:type]` in the transcript before it is stored. Categories: identity (name, date of birth), contact details, government IDs and tax numbers, financial (bank and card data), credentials, and health (condition, medication, insurance ID). Custom regex patterns are possible. Redaction applies to calls that end after it is switched on; earlier transcripts stay unchanged.

## AI disclosure

Tell people at the start that they are talking to an AI, for example “Hi, I'm the AI assistant of [business]. How can I help?” or „Hallo, hier ist der KI-Assistent von [Firma]. Wie kann ich helfen?“. The customer decides how each assistant discloses this and is responsible for its information duties.

With the **EU** region, the platform checks the consent announcement, the greeting and the opening instruction for a clear AI disclosure after every save. If it is missing, the assistant is deactivated until the opening is fixed or approved in a compliance review (`request_assistant_compliance_review`). The check does not run for Global or US and does not replace the customer's own review. Famulor is not an emergency service: point callers to 112 or a suitable contact in an emergency.

## Recording

Before you start a recording, including with `set_loop_recording`, make sure the other party has been informed and has consented. Recording a conversation without consent can be a criminal offence (in Germany § 201 StGB) and breaches the GDPR. The customer is responsible for obtaining that consent; the assistant's consent prompt can collect it at call start. If you cannot confirm it, do not start the recording.
