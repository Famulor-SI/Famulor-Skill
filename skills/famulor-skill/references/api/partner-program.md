# Partner Program API operations

Reviewed 2026-12-15. 14 public operations. [All areas](index.md) · [Execution guide](../api-and-sdk.md)

Paths are relative to `https://app.famulor.io/api/v1`. Each operation ID is also the typed SDK method `client.api.<operationId>`. Look up its exact request contract with the bundled `find-operation.py`; CLI help reflects the installed version.

Hidden CLI operations require an interactive/browser flow or `famulor api` where appropriate; do not assume the displayed generated name is an available command.

| Operation ID / SDK method suffix | HTTP endpoint | CLI command | Purpose |
| --- | --- | --- | --- |
| `acceptPartnerLead` | `POST /partner/leads/{id}/accept` | `famulor accept-partner-lead` | [Accept partner customer request](https://docs.famulor.io/api-reference/introduction) |
| `createPartnerSubmission` | `POST /partner/submissions` | `famulor create-partner-submission` | [Save a private contribution draft](https://docs.famulor.io/api-reference/partner-program/save-a-private-contribution-draft) |
| `declinePartnerLead` | `POST /partner/leads/{id}/decline` | `famulor decline-partner-lead` | [Decline partner customer request](https://docs.famulor.io/api-reference/introduction) |
| `getPartnerSubmission` | `GET /partner/submissions/{id}` | `famulor get-partner-submission` | [Get a partner contribution and feedback](https://docs.famulor.io/api-reference/partner-program/get-a-partner-contribution-and-feedback) |
| `getPartnerSummary` | `GET /partner` | `famulor get-partner-summary` | [Get partner summary](https://docs.famulor.io/api-reference/partner-program/get-partner-summary) |
| `listPartnerCustomers` | `GET /partner/customers` | `famulor list-partner-customers` | [List partner customers](https://docs.famulor.io/api-reference/partner-program/list-partner-customers) |
| `listPartnerLeads` | `GET /partner/leads` | `famulor list-partner-leads` | [List partner customer requests](https://docs.famulor.io/api-reference/introduction) |
| `listPartnerLedger` | `GET /partner/ledger` | `famulor list-partner-ledger` | [List partner commission ledger](https://docs.famulor.io/api-reference/partner-program/list-partner-commission-ledger) |
| `listPartnerPayouts` | `GET /partner/payouts` | `famulor list-partner-payouts` | [List partner payouts](https://docs.famulor.io/api-reference/partner-program/list-partner-payouts) |
| `listPartnerSubmissions` | `GET /partner/submissions` | `famulor list-partner-submissions` | [List partner contributions](https://docs.famulor.io/api-reference/partner-program/list-partner-contributions) |
| `requestPartnerPayout` | `POST /partner/payouts` | `famulor request-partner-payout` | [Request partner payout](https://docs.famulor.io/api-reference/partner-program/request-partner-payout) |
| `submitPartnerSubmission` | `POST /partner/submissions/{id}/submit` | `famulor submit-partner-submission` | [Send a saved revision for review](https://docs.famulor.io/api-reference/partner-program/send-a-saved-revision-for-review) |
| `updatePartnerSubmission` | `POST /partner/submissions/{id}` | `famulor update-partner-submission` | [Edit a partner contribution or ask a question](https://docs.famulor.io/api-reference/partner-program/edit-a-partner-contribution-or-ask-a-question) |
| `validatePartnerSubmission` | `POST /partner/submissions/validate` | `famulor validate-partner-submission` | [Check a partner contribution](https://docs.famulor.io/api-reference/partner-program/check-a-partner-contribution) |
