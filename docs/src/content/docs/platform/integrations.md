---
title: "Integrations"
description: "Connectors to government systems, banks, payment providers, other accounting software and operational systems, and the rules every connector follows."
sidebar:
  order: 4
---

## Connector contract

Every connector, whatever it talks to, follows the same contract.

| Rule | Detail |
|---|---|
| Record intent first | Before any outbound call, the request is stored with a unique reference |
| Idempotent | The same reference is reused on retry; the remote reference is stored beside it |
| Unknown is a state | After a timeout the connector asks the remote system for status by reference before any retry. It never assumes failure |
| Evidence | Request digest, response, acknowledgement and timestamps are archived |
| Versioned | Each adapter targets a named version of the remote interface, with contract tests against its sandbox |
| No silent downgrade | Falling back to a deprecated protocol or another route requires configuration and is logged |
| Budgets | Remote rate limits are tracked per tenant and per registration; work is queued, not dropped |
| Credentials | Held in the vault; scoped per registration or account; rotated; never visible to people or models |
| Separation | Preparing, approving, submitting and confirming are separate steps with separate permissions |

~~~mermaid
stateDiagram-v2
  [*] --> Prepared
  Prepared --> Approved: where approval is required
  Approved --> Submitted: call sent, reference stored
  Prepared --> Submitted: where no approval is required
  Submitted --> Acknowledged: remote accepted
  Submitted --> Rejected: remote refused, reason stored
  Submitted --> Unknown: timeout
  Unknown --> Acknowledged: status query
  Unknown --> Rejected: status query
  Acknowledged --> Confirmed: final outcome known
  Confirmed --> Reconciled: matched in the books
  Rejected --> Prepared: corrected and resent as a new attempt
~~~

## Government systems

| System | Used for | Route | Status in research |
|---|---|---|---|
| Invoice registration portals | Registering invoices, credit and debit notes; cancellation | Through a licensed GST Suvidha Provider first; direct access has eligibility conditions | Six portals identified; current direct-access threshold and rate limits unverified |
| E-way bill system | Movement documents, part-B updates, cancellation, extension | Through a provider, or direct with allow-listed addresses | Number-length change to 14 digits announced; generation and extension time limits verified |
| GST common portal | Returns, supplier-filing statements, invoice management actions, ledgers, payment challans | Through a provider's return services; offline JSON as fallback | Direct taxpayer API entitlement unverified; filing needs the authorised signatory |
| Taxpayer verification | Validating registration numbers and status | Provider APIs | Verified |
| Income-tax e-filing and TDS systems | Withholding statements, challans, certificates, annual information statement | File-based (validated return files) first; registered-intermediary APIs where the platform qualifies | Programmatic access to the TDS reconciliation system unverified |
| PAN verification | Party onboarding | Authorised verification services | Bulk route verified with limits |
| Company registry | Annual filings, events | Form data and validated files; route to authorised signers per form | Detailed validation rules unverified |
| Provident fund and state insurance | Monthly contribution files and challans | File-based | Current file versions unverified |
| MSME registry | Supplier status | Evidence capture; public verification API unverified | |

**Design consequence:** every government integration has a **file path** (generate the validated file, a person uploads it, the acknowledgement is recorded) as well as an API path. The file path ships first where API access is uncertain, and remains as the fallback. A file export never marks anything as filed; only a recorded acknowledgement does.

## Banks and payments

| Capability | Route | Notes |
|---|---|---|
| Statements | File import in common formats; bank APIs through direct or aggregator partnerships; account-aggregator consent where a regulated partner is the data user | Opening balance plus movements should equal closing balance. A difference is a check at level warn that shows the amount; the lines import and the override is recorded and shown on the exception list. The entity may raise it [decision SWEEP-PLT-1] |
| Collections | Dynamic UPI QR and payment links per invoice; virtual accounts per customer | A stable identifier per receipt scope makes matching exact |
| Payouts | Bank or provider payout APIs with maker-checker | Requested, approved, executed and confirmed are separate records; the platform prepares, a person releases |
| Mandates | Recurring debit mandates for subscriptions and instalments | Mandate authority, funding source and each debit are separate records |
| Bill payments | Business bill-payment networks | Many-to-many allocation with an unallocated remainder |
| Receivable financing | Invoice discounting platforms through authorised partners | Financing proceeds, fees and settlement kept apart from the receivable; derecognition needs accountant review |
| Card and wallet settlements | Settlement reports from acquirers and gateways | Posted through [settlement feeds](/core/external-subledgers/) |

The platform does not take custody of customer money or operate as a payment aggregator; those roles need authorisation the platform does not seek. It connects each business to its own bank or authorised provider.

UPI specifics change by provider and date (collect requests being retired in favour of intent and QR; category-specific transaction limits). These are connector data with effective dates, not assumptions in code.

## Other accounting software

Migration and coexistence are first-order features because the customer's CA very often works in a different product; the need to convert or re-enter data is a top-ranked pain ([pain points](/evidence/pain-points/)).

| Product | Verified exchange | Use |
|---|---|---|
| TallyPrime | XML and JSON import and export of masters and vouchers; a local HTTP interface on the desktop; ODBC | Two-way sync through a small local agent that makes outbound calls only; masters first, then vouchers; control totals compared |
| Zoho Books | REST API with OAuth; per-minute and per-day limits by plan | Import by API with checkpointing and rate control |
| BUSY, Marg | Spreadsheet and file exports | File import with header mapping; totals reconciled |
| Vyapar and other billing apps | Tally-format export files | Import through the Tally path |
| Anything else | The platform's import workbook | Sheets for companies, registrations, accounts, opening balances, vouchers, lines, tax break-up, withholding, bank rows and external references |

**For the CA:** a one-click "books for my auditor" export in Tally-compatible format and in the platform's open format, for any period, plus free practice access so the CA can work in the platform directly.

## Operational systems (the sub-ledger boundary)

Inventory, selling and buying, point of sale, manufacturing, payroll and asset work is done by the [first-party modules](/modules/module-contract/) or by an external system through a feed. Property management, restaurant, clinic, school, e-commerce and subscription billing systems remain outside, except for what a [sector pack](/sectors/) specifies. External systems connect through the four feed types in [external sub-ledgers](/core/external-subledgers/). Starter adapters target the systems the research found in use by each business type ([business types](/evidence/business-types/)).

A [recurring agreement](/core/documents/#recurring-agreements) covers only billing that the platform itself raises. What an outside subscription billing system bills arrives as a feed, and no agreement may bill it again. [gap GP-A-008]

## Messaging

| Channel | Use | Control |
|---|---|---|
| E-mail | Invoices, statements, reminders, inbound bills | Tenant's own domain; inbound mailbox per entity |
| WhatsApp | Invoices, reminders, payment links; inbound bills and questions | Approved templates; consent and delivery history; listed as present in all five leading product families |
| SMS | One-time codes, fallbacks | |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| INT-01 | Connector contract with intent record, idempotency, unknown-state handling and evidence | P0 |
| INT-02 | Invoice registration and e-way bill through a provider, with file fallback | P0 |
| INT-03 | Return preparation with JSON file path; provider API path where available | P0 |
| INT-04 | Withholding statement files in the current validated format, with old-period schemas retained | P0 |
| INT-05 | Bank statement import in common formats with balance check | P0 |
| INT-06 | UPI QR and payment links with exact-match references | P0 |
| INT-07 | Payout preparation with human release through bank or provider APIs | P1 |
| INT-08 | Tally two-way exchange through a local agent; auditor export | P0 |
| INT-09 | Import workbook and API import from other products | P0 |
| INT-10 | WhatsApp and e-mail delivery with templates and consent | P0 |
| INT-11 | Account-aggregator statement access through a regulated partner | P2 |
