---
title: "Integrations"
description: "Connectors to government systems, banks, payment providers, other accounting software and operational systems, and the rules every connector follows."
sidebar:
  order: 4
---

[core] Shared infrastructure. Connected operations keep their [registered owner](/product/layer-map/#operation-contract).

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

[review S5-34] Store the frozen request digest, scoped business id, adapter version, destination and authority with the outbox. Claim dispatch under a single durable attempt id. Mark sending before I/O. Recheck current authority at handoff. After a crash or timeout keep the intent unknown across UI, file, API and provider failover. Query by reference. Resend only with proven remote deduplication or definitive evidence of non-execution. Otherwise assign manual reconciliation with an ageing clock. Record a corrected request as a linked version after final rejection.

Verify callback signature over raw bytes, timestamp and credential version before trusting tenant, registration or account mapping. Use authenticated status lookup where callback proof is insufficient. Persist inbox before acknowledgement. Deduplicate delivery ids separately from business effects. Reconcile out-of-order, conflicting, delayed and partial results per line against provider history. A later return, cancellation or chargeback is a linked event with its own id. Test two workers, lost response, duplicate callbacks with different ids and a later reversal.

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

[review S5-35] Publish supported file, provider API, direct API and manual routes by service, taxpayer authorisation, environment, schema and effective date. Default to a verified file path where API access is uncertain, otherwise offer a working paper and manual evidence capture. Warn before sending likely rejections. Keep the books intact. Distinguish exported, uploaded, validation errors, accepted lines, signed, filed and subsequently amended. Only a verified final filing response for the correct GSTIN or deductor, form, period and packet can mark filed. Keep rejected line reasons and compare portal totals after submission.

For IRN and e-way bill requests reconcile independently, including combined calls with one failed leg. Verify signed invoice data and QR against the submitted identity and totals. Look up a duplicate at the issuer before linking it. Preserve separate cancellation states. For GST returns retain portal snapshots by GSTIN, period and retrieval time. Diff supplier records, invoice actions, amendments and draft totals against books. Revalidate changed snapshots before human signing.

[review S5-45] Keep supplier and recipient issuance separate. Notification 04/2026 extends covered e-invoicing from 1 January 2027 to receipts from unregistered suppliers subject to recipient reverse charge and to service imports (`S-RSF-015`). Test RCMDOM and RCMIMP using recipient registration, with the INV-01 version 1.2 change on that date (`S-RSF-016`, `13-254`, `01-311`). Do not infer liability from schema availability. Warn on missing self-invoices and age foreign-card charges to evidence or resolution. Preserve pre-transition messages for status lookup.

Replay supply, invoice and payment dates either side of the 22 September 2025 GST change with a listed exception (`S-RSF-018`). Keep original tax lines on historical imports. Corrections for periods under the Income-tax Act 1961 retain their old forms and formats even after 1 April 2026 (`S-RSF-011`). Select by obligation and original period, record utility version, input hash and validation report. Regeneration invalidates prior validation. Warn on failed validation before export.

## Banks and payments

| Capability | Route | Notes |
|---|---|---|
| Statements | File import in common formats; bank APIs through direct or aggregator partnerships; account-aggregator consent where a regulated partner is the data user | Opening balance plus movements should equal closing balance. A difference is a check at level warn that shows the amount; the lines import and the override is recorded and shown on the exception list. The entity may raise it [decision SWEEP-PLT-1] |
| Collections | Dynamic UPI QR and payment links per invoice; virtual accounts per customer | A link or virtual account narrows the match. Verify merchant, transaction, amount, currency and final status. A screenshot is evidence to review [review S5-36] |
| Payouts | Bank or provider payout APIs with maker-checker | Requested, approved, executed and confirmed are separate records; the platform prepares, a person releases |
| Mandates | Recurring debit mandates for subscriptions and instalments | Mandate authority, funding source and each debit are separate records |
| Bill payments | Business bill-payment networks | Many-to-many allocation with an unallocated remainder |
| Receivable financing | Invoice discounting platforms through authorised partners | Financing proceeds, fees and settlement kept apart from the receivable; derecognition needs accountant review |
| Card and wallet settlements | Settlement reports from acquirers and gateways | Posted through [settlement feeds](/core/external-subledgers/) |

The platform does not take custody of customer money or operate as a payment aggregator; those roles need authorisation the platform does not seek. It connects each business to its own bank or authorised provider.

UPI specifics change by provider and date (collect requests being retired in favour of intent and QR; category-specific transaction limits). These are connector data with effective dates, not assumptions in code.

[review S5-36] Link overlapping bank files, API and consent feeds by account and bank transaction id. Keep value and booking dates. Without stable ids compare references, amount and running balance, show candidates and ask for a reason for distinct look-alikes. Keep unmatched money on account. Match a payout against beneficiary version, amount, batch line and bank reference. Reserve the open amount once, keep pending and unknown lines reserved, retry only failed lines after reconciliation and record returns separately. Check mandate scope, validity, revocation and unused authority before each debit.

Use one many-to-many settlement operation for gateways, principals and marketplaces. Link statement lines to orders, invoices, refunds, deductions, reserves and bank legs. Import remittance advice and certificates with evidence links. Reconcile signed totals per currency and provider account. Until the bank credit is confirmed use payout in transit. Clear it against the bank only on confirmation [review S5-95]. For a synthetic confirmed ₹1,000 gross already in clearing, debit bank ₹930, fee ₹40, income tax withheld receivable ₹20 and disputed shortfall ₹10, credit clearing ₹1,000. If the bank leg is already booked, match or reclassify it. Do not post bank twice. Age the ₹10 by owner until recovered or adjusted. Warn on difference and offer unassigned postings with a task. Separate fee tax, GST collection at source and income tax by evidence.

[review S5-37] For Account Aggregator access use a named regulated partner and verify the platform's permitted processing role before requesting data. Bind each fetch to the consent artefact, purpose, recipient, accounts, date range, frequency, expiry and retention. Verify current status before dispatch and ingestion. On withdrawal cancel queued fetches, restrict prior data by permitted purpose and record disposal or applicable hold. No implied model use, onward sharing or payment authority. Offer bank file import independently.

## Other accounting software

Migration and coexistence are first-order features because the customer's CA very often works in a different product; the need to convert or re-enter data is a top-ranked pain ([pain points](/evidence/pain-points/)).

| Product | Verified exchange | Use |
|---|---|---|
| TallyPrime | XML and JSON import and export of masters and vouchers; a local HTTP interface on the desktop; ODBC | Read-only during migration. For live two-way exchange pair the outbound-only local agent to one named company with a separate write grant or export for manual import. Masters precede vouchers. Store origin ids and versions on both sides, suppress echoes, compare totals and propose linked corrections on conflicts or deletion [review S5-38] |
| Zoho Books | REST API with OAuth; per-minute and per-day limits by plan | Import by API with checkpointing and rate control |
| BUSY, Marg | Spreadsheet and file exports | File import with header mapping; totals reconciled |
| Vyapar and other billing apps | Tally-format export files | Import through the Tally path |
| Anything else | The platform's import workbook | Sheets for companies, registrations, accounts, opening balances, vouchers, lines, tax break-up, withholding, bank rows and external references |

**For the CA:** a one-click "books for my auditor" export in Tally-compatible format and in the platform's open format, for any period, plus free practice access so the CA can work in the platform directly.

## Operational systems (the sub-ledger boundary)

Inventory, selling and buying, point of sale, manufacturing, payroll and asset work is done by the [first-party modules](/modules/module-contract/) or by an external system through a feed. Property management, restaurant, clinic, school, e-commerce and subscription billing systems remain outside, except for what a [sector pack](/sectors/) specifies. External systems connect through the four feed types in [external sub-ledgers](/core/external-subledgers/). Starter adapters target the systems the research found in use by each business type ([business types](/evidence/business-types/)).

A [recurring agreement](/core/documents/#recurring-agreements) covers only billing that the platform itself raises. What an outside subscription billing system bills arrives as a feed, and no agreement may bill it again. [gap GP-A-008]

[review S5-39] Offer reusable CSV, workbook and JSON mappings by source version for principal distributor bills, fertiliser terminal sales, school fees, occupancy and appointment logs. Accept authorised incremental pulls where available. Save source ids, revisions, controls and last complete position. Show source-only, book-only and changed records by branch and day. Independent occupancy, check-ins or terminal totals are control evidence by default. Link them to the posting stream without booking another sale.

[review S5-100] Store the producing instance, branch, stream, session, source timezone, half-open coverage interval, included line ids and current revision. Reserve coverage and component identities atomically against native postings and every import path. A summary and its detail share one accounting effect. Attach supplementary evidence and compare totals. With uncertain overlap retain the file for matching and offer posting of the identified uncovered portion. A control difference warns and offers a balanced adjustment. A replacement cites the expected predecessor and reverses that revision once before applying its replacement in the same commit. Test a changed file name, concurrent endpoints, an out-of-order correction and two shifts spanning midnight.

## Messaging

| Channel | Use | Control |
|---|---|---|
| E-mail | Invoices, statements, reminders, inbound bills | Tenant's own domain; inbound mailbox per entity |
| WhatsApp | Invoices, reminders, payment links; inbound bills and questions | Approved templates; consent and delivery history; listed as present in all five leading product families |
| SMS | One-time codes, fallbacks | |

[review S5-95] Bind verified channels to a scoped sender and destination. Unverified inbound files enter restricted intake. Detect file type, isolate parsers, limit decompression, disable active content and external references and quarantine unsafe attachments. Offer manual capture and preserve a digest. Never infer authority from a forwarded message. Recheck recipient, purpose, template version, consent and opt-out at dispatch. Deduplicate delivery receipts, show unknown and failed sends separately and log each disclosure without secrets. A delivery receipt cannot confirm payment.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| INT-01 | Connector contract with intent record, idempotency, unknown-state handling and evidence | P0 |
| INT-02 | Invoice registration and e-way bill through a provider, with verified file or manual fallback [review S5-35] | P0 |
| INT-03 | Return preparation with JSON file path; provider API path where available | P0 |
| INT-04 | Withholding statement files in the current validated format, with old-period schemas retained | P0 |
| INT-05 | Bank statement import in common formats with balance check | P0 |
| INT-06 | UPI QR and payment links with exact-match references | P0 |
| INT-07 | Payout preparation with human release through bank or provider APIs | P1 |
| INT-08 | Tally two-way exchange through a local agent; auditor export | P0 |
| INT-09 | Import workbook and API import from other products | P0 |
| INT-10 | WhatsApp and e-mail delivery with templates and consent | P0 |
| INT-11 | Account-aggregator statement access through a regulated partner | P2 |

## Open questions from review

[review S5-39] A self-invoice is reported by its own document date: voluntary from 15 to 31 December 2026 (`S-LGS-059`) and required from 1 January 2027 (`S-LGS-005`) [review L1-004]. Which live providers support safe reference lookup across IRPs, current filing and cancellation schemas, authorised bank evidence feeds and consented downstream processing? Which principal systems offer stable line ids and documented delta APIs? Confirm with contracts and sandbox traces.
