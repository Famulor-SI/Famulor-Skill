# Partner Program API operations

Reviewed 2026-12-11. 8 public operations. [All areas](index.md) · [Execution guide](../api-and-sdk.md)

Paths are relative to `https://app.famulor.io/api/v1`. Each operation ID is also the typed SDK method `client.api.<operationId>`. Look up its exact request contract with the bundled `find-operation.py`; CLI help reflects the installed version.

Hidden CLI operations require an interactive/browser flow or `famulor api` where appropriate; do not assume the displayed generated name is an available command.

| Operation ID / SDK method suffix | HTTP endpoint | CLI command | Purpose |
| --- | --- | --- | --- |
| `acceptPartnerLead` | `POST /partner/leads/{id}/accept` | `famulor accept-partner-lead` | [Accept partner customer request](https://docs.famulor.io/api-reference/introduction) |
| `declinePartnerLead` | `POST /partner/leads/{id}/decline` | `famulor decline-partner-lead` | [Decline partner customer request](https://docs.famulor.io/api-reference/introduction) |
| `getPartnerSummary` | `GET /partner` | `famulor get-partner-summary` | [Get partner summary](https://docs.famulor.io/api-reference/partner-program/get-partner-summary) |
| `listPartnerCustomers` | `GET /partner/customers` | `famulor list-partner-customers` | [List partner customers](https://docs.famulor.io/api-reference/partner-program/list-partner-customers) |
| `listPartnerLeads` | `GET /partner/leads` | `famulor list-partner-leads` | [List partner customer requests](https://docs.famulor.io/api-reference/introduction) |
| `listPartnerLedger` | `GET /partner/ledger` | `famulor list-partner-ledger` | [List partner commission ledger](https://docs.famulor.io/api-reference/partner-program/list-partner-commission-ledger) |
| `listPartnerPayouts` | `GET /partner/payouts` | `famulor list-partner-payouts` | [List partner payouts](https://docs.famulor.io/api-reference/partner-program/list-partner-payouts) |
| `requestPartnerPayout` | `POST /partner/payouts` | `famulor request-partner-payout` | [Request partner payout](https://docs.famulor.io/api-reference/partner-program/request-partner-payout) |
