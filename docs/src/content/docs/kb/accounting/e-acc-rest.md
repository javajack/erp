---
title: "Remaining accounting documents and helpers"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 13
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (1,259 lines of logic in 92 files). **120 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **29 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package collects the accounting pieces that do not belong to a larger area: the company flag and behaviour added to addresses, the account balance timeline chart, the cashier closing sheet, party linking between a customer and a supplier, currency pegs, the request documents that run subscription billing and deferred revenue or expense recognition, one standard notification, a set of small child tables used by other documents, and test fixtures.

The deferred recognition calculations and posting are described here from the side of the run document ([E-ACC-REST-083](/kb/rules/e-acc-rest-1/#e-acc-rest-083) to [E-ACC-REST-098](/kb/rules/e-acc-rest-1/#e-acc-rest-098) and [E-ACC-REST-119](/kb/rules/e-acc-rest-1/#e-acc-rest-119) to [E-ACC-REST-122](/kb/rules/e-acc-rest-1/#e-acc-rest-122)). Package E-ACC-GL also describes the recognition engine, chiefly [E-ACC-GL-091](/kb/rules/e-acc-gl-1/#e-acc-gl-091) to [E-ACC-GL-114](/kb/rules/e-acc-gl-1/#e-acc-gl-114), [E-ACC-GL-327](/kb/rules/e-acc-gl-3/#e-acc-gl-327) to [E-ACC-GL-339](/kb/rules/e-acc-gl-3/#e-acc-gl-339) and [E-ACC-GL-395](/kb/rules/e-acc-gl-4/#e-acc-gl-395) to [E-ACC-GL-412](/kb/rules/e-acc-gl-4/#e-acc-gl-412). The two sets overlap; compare both before implementing.

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle |
|---|---|---|---|---|
| Address (extended, defined by the framework) | A postal address, optionally owned by a company | `is_your_company_address`, `links`, `is_primary_address`, `is_shipping_address` | linked to Company, Customer, Supplier and others ([E-ACC-REST-001](/kb/rules/e-acc-rest-1/#e-acc-rest-001) to [E-ACC-REST-010](/kb/rules/e-acc-rest-1/#e-acc-rest-010), [E-ACC-REST-104](/kb/rules/e-acc-rest-1/#e-acc-rest-104), [E-ACC-REST-107](/kb/rules/e-acc-rest-1/#e-acc-rest-107) to [E-ACC-REST-109](/kb/rules/e-acc-rest-1/#e-acc-rest-109)) | saved record |
| Cashier Closing | A cashier's end-of-shift summary | `user`, `date`, `from_time`, `time`, `payments`, `expense`, `custody`, `returns`, `outstanding_amount`, `net_amount`, `amended_from` | reads Sales Invoice ([E-ACC-REST-023](/kb/rules/e-acc-rest-1/#e-acc-rest-023) to [E-ACC-REST-030](/kb/rules/e-acc-rest-1/#e-acc-rest-030)) | submittable; series `POS-CLO-` |
| Cashier Closing Payments | One amount per payment mode on a closing | `mode_of_payment`, `amount` | child of Cashier Closing ([E-ACC-REST-026](/kb/rules/e-acc-rest-1/#e-acc-rest-026)) | child table |
| Party Link | States that a customer and a supplier are the same party | `primary_role`, `primary_party`, `secondary_role`, `secondary_party` | Customer, Supplier ([E-ACC-REST-031](/kb/rules/e-acc-rest-1/#e-acc-rest-031) to [E-ACC-REST-039](/kb/rules/e-acc-rest-1/#e-acc-rest-039), [E-ACC-REST-106](/kb/rules/e-acc-rest-1/#e-acc-rest-106)) | saved record, no submission |
| Allowed To Transact With | A company an internal party may trade with | `company` | `companies` table on Customer and Supplier ([E-ACC-REST-040](/kb/rules/e-acc-rest-1/#e-acc-rest-040)) | child table |
| Party Account | Per-company default and advance account | `company`, `account`, `advance_account` | `accounts` table on Customer, Supplier, Customer Group, Supplier Group ([E-ACC-REST-041](/kb/rules/e-acc-rest-1/#e-acc-rest-041)) | child table |
| Item Wise Tax Detail | Tax of one item row under one tax row | `item_row`, `tax_row`, `rate`, `amount`, `taxable_amount` | Sales Invoice, POS Invoice, Purchase Invoice ([E-ACC-REST-042](/kb/rules/e-acc-rest-1/#e-acc-rest-042)) | child table |
| Customer Item | Customer selector of a promotional scheme | `customer` | Promotional Scheme ([E-ACC-REST-043](/kb/rules/e-acc-rest-1/#e-acc-rest-043)) | child table |
| Customer Group Item | Customer group selector | `customer_group` | Promotional Scheme ([E-ACC-REST-044](/kb/rules/e-acc-rest-1/#e-acc-rest-044)) | child table |
| Territory Item | Territory selector | `territory` | Promotional Scheme ([E-ACC-REST-045](/kb/rules/e-acc-rest-1/#e-acc-rest-045)) | child table |
| Sales Partner Item | Sales partner selector | `sales_partner` | Promotional Scheme ([E-ACC-REST-046](/kb/rules/e-acc-rest-1/#e-acc-rest-046)) | child table |
| Supplier Item | Supplier selector | `supplier` | Promotional Scheme ([E-ACC-REST-047](/kb/rules/e-acc-rest-1/#e-acc-rest-047)) | child table |
| Supplier Group Item | Supplier group selector | `supplier_group` | Promotional Scheme ([E-ACC-REST-048](/kb/rules/e-acc-rest-1/#e-acc-rest-048)) | child table |
| PSOA Cost Center | Cost centre filter of a statement run | `cost_center_name` | Process Statement Of Accounts ([E-ACC-REST-049](/kb/rules/e-acc-rest-1/#e-acc-rest-049)) | child table |
| PSOA Project | Project filter of a statement run | `project_name` | Process Statement Of Accounts ([E-ACC-REST-050](/kb/rules/e-acc-rest-1/#e-acc-rest-050)) | child table |
| Transaction Deletion Record Details | Per-document-type summary of a company data deletion | `doctype_name`, `docfield_name`, `no_of_docs`, `done` | Transaction Deletion Record ([E-ACC-REST-051](/kb/rules/e-acc-rest-1/#e-acc-rest-051)) | child table |
| Pegged Currencies | Single settings record holding the peg table | `pegged_currency_item` | exchange rate lookup ([E-ACC-REST-052](/kb/rules/e-acc-rest-1/#e-acc-rest-052) to [E-ACC-REST-057](/kb/rules/e-acc-rest-1/#e-acc-rest-057)) | single record |
| Pegged Currency Details | One peg | `source_currency`, `pegged_against`, `pegged_exchange_rate` | child of Pegged Currencies ([E-ACC-REST-052](/kb/rules/e-acc-rest-1/#e-acc-rest-052)) | child table |
| Process Subscription | A request to process subscriptions on a date | `posting_date`, `subscription`, `amended_from` | Subscription ([E-ACC-REST-058](/kb/rules/e-acc-rest-1/#e-acc-rest-058) to [E-ACC-REST-073](/kb/rules/e-acc-rest-1/#e-acc-rest-073), [E-ACC-REST-100](/kb/rules/e-acc-rest-1/#e-acc-rest-100)) | submittable |
| Process Deferred Accounting | A request to recognise deferred income or expense | `company`, `type`, `account`, `posting_date`, `start_date`, `end_date`, `amended_from` | Sales Invoice, Purchase Invoice, GL Entry, Journal Entry ([E-ACC-REST-074](/kb/rules/e-acc-rest-1/#e-acc-rest-074) to [E-ACC-REST-098](/kb/rules/e-acc-rest-1/#e-acc-rest-098), [E-ACC-REST-101](/kb/rules/e-acc-rest-1/#e-acc-rest-101), [E-ACC-REST-102](/kb/rules/e-acc-rest-1/#e-acc-rest-102), [E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110), [E-ACC-REST-111](/kb/rules/e-acc-rest-1/#e-acc-rest-111), [E-ACC-REST-119](/kb/rules/e-acc-rest-1/#e-acc-rest-119) to [E-ACC-REST-122](/kb/rules/e-acc-rest-1/#e-acc-rest-122)) | submittable; series `ACC-PDA-` |

## Lifecycle and states

| Document | States and transitions |
|---|---|
| Cashier Closing | Draft, then submitted. Only System Manager has a role row and it grants neither cancel nor amend ([E-ACC-REST-025](/kb/rules/e-acc-rest-1/#e-acc-rest-025)). |
| Process Deferred Accounting | Draft; on submit it books ([E-ACC-REST-084](/kb/rules/e-acc-rest-1/#e-acc-rest-084) to [E-ACC-REST-098](/kb/rules/e-acc-rest-1/#e-acc-rest-098), [E-ACC-REST-119](/kb/rules/e-acc-rest-1/#e-acc-rest-119) to [E-ACC-REST-122](/kb/rules/e-acc-rest-1/#e-acc-rest-122)), and a failed posting does not fail the submission ([E-ACC-REST-122](/kb/rules/e-acc-rest-1/#e-acc-rest-122)); on cancel it reverses the ledger rows ([E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110)) unless a submitted linked journal blocks the cancellation ([E-ACC-REST-111](/kb/rules/e-acc-rest-1/#e-acc-rest-111)). Cancel is granted to the two manager roles only, amend to none ([E-ACC-REST-075](/kb/rules/e-acc-rest-1/#e-acc-rest-075)). |
| Process Subscription | Draft; on submit it queues the billing jobs ([E-ACC-REST-061](/kb/rules/e-acc-rest-1/#e-acc-rest-061), [E-ACC-REST-062](/kb/rules/e-acc-rest-1/#e-acc-rest-062)). No cancel or amend grant ([E-ACC-REST-059](/kb/rules/e-acc-rest-1/#e-acc-rest-059)). |
| Subscription (driven from here) | The billing period advances or stays ([E-ACC-REST-066](/kb/rules/e-acc-rest-1/#e-acc-rest-066), [E-ACC-REST-067](/kb/rules/e-acc-rest-1/#e-acc-rest-067)); status is one of Cancelled, Trialing, Completed, the overdue or grace result, Active, or the previous status ([E-ACC-REST-069](/kb/rules/e-acc-rest-1/#e-acc-rest-069)); end-of-period cancellation writes Cancelled ([E-ACC-REST-068](/kb/rules/e-acc-rest-1/#e-acc-rest-068)). |

## Main flows

### Saving an address

1. The framework restores an unauthorised change to the company flag ([E-ACC-REST-001](/kb/rules/e-acc-rest-1/#e-acc-rest-001)).
2. A flagged address must carry a Company link ([E-ACC-REST-002](/kb/rules/e-acc-rest-1/#e-acc-rest-002)).
3. Company membership is compared and ownership inferred; any accepted Company link sets the flag ([E-ACC-REST-003](/kb/rules/e-acc-rest-1/#e-acc-rest-003)).
4. An unflagged address with no links gets links copied from the owner's contact ([E-ACC-REST-004](/kb/rules/e-acc-rest-1/#e-acc-rest-004)).
5. Earlier preferred addresses are cleared ([E-ACC-REST-005](/kb/rules/e-acc-rest-1/#e-acc-rest-005)) and link titles refreshed, duplicates removed ([E-ACC-REST-006](/kb/rules/e-acc-rest-1/#e-acc-rest-006)).
6. After an update, the printed address on every customer using it is rewritten ([E-ACC-REST-007](/kb/rules/e-acc-rest-1/#e-acc-rest-007)).

### Company shipping address on buying documents

1. A Purchase Order, Purchase Receipt or Purchase Invoice form with an empty `shipping_address` and no drop-shipped row asks the server when the form's `company` handler runs ([E-ACC-REST-104](/kb/rules/e-acc-rest-1/#e-acc-rest-104)).
2. The server checks select permission on the company, picks a company address and renders it ([E-ACC-REST-010](/kb/rules/e-acc-rest-1/#e-acc-rest-010)). Without a company the form only asks for one ([E-ACC-REST-104](/kb/rules/e-acc-rest-1/#e-acc-rest-104)).

Driver and Shipment forms narrow their address pickers ([E-ACC-REST-108](/kb/rules/e-acc-rest-1/#e-acc-rest-108)). Ticking the company flag on the Address form replaces all links with the default company ([E-ACC-REST-109](/kb/rules/e-acc-rest-1/#e-acc-rest-109)).

### Linking a customer and a supplier

1. The form of an already saved Customer or Supplier offers the button and dialog ([E-ACC-REST-106](/kb/rules/e-acc-rest-1/#e-acc-rest-106), [E-ACC-REST-033](/kb/rules/e-acc-rest-1/#e-acc-rest-033)).
2. The server method builds the record with the complementary role ([E-ACC-REST-039](/kb/rules/e-acc-rest-1/#e-acc-rest-039)).
3. Validation checks the primary role ([E-ACC-REST-035](/kb/rules/e-acc-rest-1/#e-acc-rest-035)), the identical pair ([E-ACC-REST-036](/kb/rules/e-acc-rest-1/#e-acc-rest-036)), and reuse of either party on the opposite side ([E-ACC-REST-037](/kb/rules/e-acc-rest-1/#e-acc-rest-037), [E-ACC-REST-038](/kb/rules/e-acc-rest-1/#e-acc-rest-038)).

### Cashier closing

1. The form fills the cashier ([E-ACC-REST-027](/kb/rules/e-acc-rest-1/#e-acc-rest-027)).
2. The start time must be earlier than the end time ([E-ACC-REST-028](/kb/rules/e-acc-rest-1/#e-acc-rest-028)).
3. Before saving, the outstanding total is summed from invoices ([E-ACC-REST-029](/kb/rules/e-acc-rest-1/#e-acc-rest-029)) and the net amount computed ([E-ACC-REST-030](/kb/rules/e-acc-rest-1/#e-acc-rest-030)).

### Subscription billing run

1. Daily maintenance creates and submits a request ([E-ACC-REST-060](/kb/rules/e-acc-rest-1/#e-acc-rest-060)), or a user does so by hand.
2. Non-cancelled subscriptions visible to the submitter are selected ([E-ACC-REST-061](/kb/rules/e-acc-rest-1/#e-acc-rest-061)) and queued in groups of 500 after commit ([E-ACC-REST-062](/kb/rules/e-acc-rest-1/#e-acc-rest-062)).
3. The worker processes each one, committing successes and rolling back validation failures ([E-ACC-REST-063](/kb/rules/e-acc-rest-1/#e-acc-rest-063)).
4. For each: check whether the period is already invoiced ([E-ACC-REST-064](/kb/rules/e-acc-rest-1/#e-acc-rest-064)) and whether the billing window is open ([E-ACC-REST-065](/kb/rules/e-acc-rest-1/#e-acc-rest-065)).
5. Build the invoice header ([E-ACC-REST-070](/kb/rules/e-acc-rest-1/#e-acc-rest-070)), item rows and prices ([E-ACC-REST-071](/kb/rules/e-acc-rest-1/#e-acc-rest-071), [E-ACC-REST-072](/kb/rules/e-acc-rest-1/#e-acc-rest-072)), taxes, due date and discounts ([E-ACC-REST-073](/kb/rules/e-acc-rest-1/#e-acc-rest-073)).
6. Advance the period ([E-ACC-REST-066](/kb/rules/e-acc-rest-1/#e-acc-rest-066), [E-ACC-REST-067](/kb/rules/e-acc-rest-1/#e-acc-rest-067)), apply end-of-period cancellation ([E-ACC-REST-068](/kb/rules/e-acc-rest-1/#e-acc-rest-068)) and resolve status ([E-ACC-REST-069](/kb/rules/e-acc-rest-1/#e-acc-rest-069)).

### Deferred recognition run

1. The monthly job creates two runs per company, isolating each attempt so that one failure is logged and the rest continue ([E-ACC-REST-083](/kb/rules/e-acc-rest-1/#e-acc-rest-083)), or a user creates one ([E-ACC-REST-074](/kb/rules/e-acc-rest-1/#e-acc-rest-074) to [E-ACC-REST-079](/kb/rules/e-acc-rest-1/#e-acc-rest-079)).
2. Validation checks date order ([E-ACC-REST-080](/kb/rules/e-acc-rest-1/#e-acc-rest-080)), fiscal year coverage ([E-ACC-REST-081](/kb/rules/e-acc-rest-1/#e-acc-rest-081)), account ownership ([E-ACC-REST-082](/kb/rules/e-acc-rest-1/#e-acc-rest-082)) and closed periods ([E-ACC-REST-101](/kb/rules/e-acc-rest-1/#e-acc-rest-101)).
3. On submit the run routes by type ([E-ACC-REST-084](/kb/rules/e-acc-rest-1/#e-acc-rest-084)) and selects invoices ([E-ACC-REST-085](/kb/rules/e-acc-rest-1/#e-acc-rest-085), [E-ACC-REST-086](/kb/rules/e-acc-rest-1/#e-acc-rest-086)).
4. For each deferred row ([E-ACC-REST-087](/kb/rules/e-acc-rest-1/#e-acc-rest-087)): reduce for credit notes ([E-ACC-REST-088](/kb/rules/e-acc-rest-1/#e-acc-rest-088)), find the first unbooked date ([E-ACC-REST-089](/kb/rules/e-acc-rest-1/#e-acc-rest-089)), cut the slice ([E-ACC-REST-090](/kb/rules/e-acc-rest-1/#e-acc-rest-090)), choose the currency ([E-ACC-REST-091](/kb/rules/e-acc-rest-1/#e-acc-rest-091)) and precision ([E-ACC-REST-092](/kb/rules/e-acc-rest-1/#e-acc-rest-092), [E-ACC-REST-093](/kb/rules/e-acc-rest-1/#e-acc-rest-093)).
5. Read amounts already consumed ([E-ACC-REST-094](/kb/rules/e-acc-rest-1/#e-acc-rest-094)) and compute the slice ([E-ACC-REST-095](/kb/rules/e-acc-rest-1/#e-acc-rest-095) to [E-ACC-REST-098](/kb/rules/e-acc-rest-1/#e-acc-rest-098)).
6. Skip a slice whose account amount is zero or whose company-currency amount rounds to zero. If the slice ends on or before the company frozen date, date the posting at the end of the month containing the following day ([E-ACC-REST-119](/kb/rules/e-acc-rest-1/#e-acc-rest-119)).
7. Post the slice directly to the general ledger ([E-ACC-REST-120](/kb/rules/e-acc-rest-1/#e-acc-rest-120)) or through a Journal Entry ([E-ACC-REST-121](/kb/rules/e-acc-rest-1/#e-acc-rest-121)). Each posting has its own savepoint and is committed at once; a failure rolls back, is logged and stops only that invoice row ([E-ACC-REST-122](/kb/rules/e-acc-rest-1/#e-acc-rest-122)).
8. Repeat from the next start date until the slice reaches the cutoff or is final ([E-ACC-REST-119](/kb/rules/e-acc-rest-1/#e-acc-rest-119)).
9. After all invoices, e-mail the system managers if the failure flag is set ([E-ACC-REST-084](/kb/rules/e-acc-rest-1/#e-acc-rest-084)).

### Currency pegs

1. Installation seeds dollar pegs ([E-ACC-REST-054](/kb/rules/e-acc-rest-1/#e-acc-rest-054)).
2. The exchange rate lookup tries stored rates, then the peg table ([E-ACC-REST-055](/kb/rules/e-acc-rest-1/#e-acc-rest-055), [E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056)), then a provider rate adjusted for pegs ([E-ACC-REST-057](/kb/rules/e-acc-rest-1/#e-acc-rest-057)).

## Calculations

| Calculation | Summary | Rules |
|---|---|---|
| Timeline buckets | Period end dates from the first date to the last | [E-ACC-REST-017](/kb/rules/e-acc-rest-1/#e-acc-rest-017), [E-ACC-REST-018](/kb/rules/e-acc-rest-1/#e-acc-rest-018) |
| Timeline balances | Debit less credit per bucket; sign by root type; running total for Asset, Liability and Equity only | [E-ACC-REST-019](/kb/rules/e-acc-rest-1/#e-acc-rest-019) to [E-ACC-REST-021](/kb/rules/e-acc-rest-1/#e-acc-rest-021) |
| Cashier outstanding | Sum of matching invoice balances | [E-ACC-REST-029](/kb/rules/e-acc-rest-1/#e-acc-rest-029) |
| Cashier net | Payments plus outstanding plus expense minus custody plus returns; no rounding | [E-ACC-REST-030](/kb/rules/e-acc-rest-1/#e-acc-rest-030) |
| Peg rate, both pegged | (1 / source ratio) x base rate x target ratio | [E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056) |
| Peg rate, one side pegged | The ratio or its reciprocal | [E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056) |
| Provider rate with pegs | raw rate x target ratio / source ratio | [E-ACC-REST-057](/kb/rules/e-acc-rest-1/#e-acc-rest-057) |
| Subscription proration | Elapsed inclusive days over inclusive days of the current period | [E-ACC-REST-071](/kb/rules/e-acc-rest-1/#e-acc-rest-071) |
| Monthly rate plan | cost x (whole months + 1, less omitted edge fractions) | [E-ACC-REST-072](/kb/rules/e-acc-rest-1/#e-acc-rest-072) |
| Deferred, day basis | net x slice days / service days, rounded at field precision | [E-ACC-REST-095](/kb/rules/e-acc-rest-1/#e-acc-rest-095) |
| Deferred, month basis | net divided by an adjusted month count (rounded to one decimal), then capped by the unbooked amount; partial months scaled by a one-decimal factor | [E-ACC-REST-096](/kb/rules/e-acc-rest-1/#e-acc-rest-096), [E-ACC-REST-097](/kb/rules/e-acc-rest-1/#e-acc-rest-097), with [E-ACC-GL-106](/kb/rules/e-acc-gl-1/#e-acc-gl-106) and [E-ACC-GL-337](/kb/rules/e-acc-gl-3/#e-acc-gl-337) for the cap |
| Deferred, final slice | net minus already booked, rounded; may be negative | [E-ACC-REST-098](/kb/rules/e-acc-rest-1/#e-acc-rest-098) |
| Rounding | Method comes from System Settings; precision from the field, the system setting or the number format | [E-ACC-REST-092](/kb/rules/e-acc-rest-1/#e-acc-rest-092), [E-ACC-REST-093](/kb/rules/e-acc-rest-1/#e-acc-rest-093) |
| Credit notes on deferred sales | Returned base and net amounts posted to the deferral account are deducted from the row, floored at zero | [E-ACC-REST-088](/kb/rules/e-acc-rest-1/#e-acc-rest-088) |
| Amount already booked | Ledger rows plus journal rows that are not cancelled, drafts included | [E-ACC-REST-094](/kb/rules/e-acc-rest-1/#e-acc-rest-094) |

## Ledger postings

| When | Debit | Credit | Amount | Reversal | Rules |
|---|---|---|---|---|---|
| Recognition slice, Sales Invoice, direct | deferred revenue account | income account | slice, company and account currency | cancelling the run mirrors it ([E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110)) | [E-ACC-REST-120](/kb/rules/e-acc-rest-1/#e-acc-rest-120) |
| Recognition slice, Purchase Invoice, direct | expense account | deferred expense account | same | same | [E-ACC-REST-120](/kb/rules/e-acc-rest-1/#e-acc-rest-120) |
| Recognition slice through Journal Entry (Deferred Revenue or Deferred Expense) | as above | as above | same; reaches the ledger when the journal is submitted | cancel the Journal Entry ([E-ACC-REST-111](/kb/rules/e-acc-rest-1/#e-acc-rest-111)) | [E-ACC-REST-121](/kb/rules/e-acc-rest-1/#e-acc-rest-121) |
| Cancel of Process Deferred Accounting | the account credited by the recognition entry | the account debited by it | original company and account currency amounts | this is the reversal | [E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110) |

No other document in this package posts to a ledger; Cashier Closing is a summary only.

## Validations by document

| Document | Check | Rules |
|---|---|---|
| Address | Flagged address needs a Company link; restricted users may not change company links | [E-ACC-REST-002](/kb/rules/e-acc-rest-1/#e-acc-rest-002), [E-ACC-REST-003](/kb/rules/e-acc-rest-1/#e-acc-rest-003) |
| Address display | An Address Template for the country or a default must exist and be valid | [E-ACC-REST-007](/kb/rules/e-acc-rest-1/#e-acc-rest-007), [E-ACC-REST-010](/kb/rules/e-acc-rest-1/#e-acc-rest-010) |
| Company shipping address | Select permission on the company; the buying form needs a company | [E-ACC-REST-010](/kb/rules/e-acc-rest-1/#e-acc-rest-010), [E-ACC-REST-104](/kb/rules/e-acc-rest-1/#e-acc-rest-104) |
| Address search | Search field characters, company selector, non-negative paging | [E-ACC-REST-008](/kb/rules/e-acc-rest-1/#e-acc-rest-008), [E-ACC-REST-009](/kb/rules/e-acc-rest-1/#e-acc-rest-009), [E-ACC-REST-107](/kb/rules/e-acc-rest-1/#e-acc-rest-107) |
| Cashier Closing | Start time before end time, no overnight adjustment | [E-ACC-REST-028](/kb/rules/e-acc-rest-1/#e-acc-rest-028) |
| Cashier Closing naming | A series must be available | [E-ACC-REST-024](/kb/rules/e-acc-rest-1/#e-acc-rest-024) |
| Party Link | Role, duplicate pair, cross-side reuse | [E-ACC-REST-035](/kb/rules/e-acc-rest-1/#e-acc-rest-035) to [E-ACC-REST-038](/kb/rules/e-acc-rest-1/#e-acc-rest-038) |
| Process Deferred Accounting | Manual run blocked in the browser only while automation is on; end not before start (browser and server); fiscal coverage; account company; closed period | [E-ACC-REST-078](/kb/rules/e-acc-rest-1/#e-acc-rest-078) to [E-ACC-REST-082](/kb/rules/e-acc-rest-1/#e-acc-rest-082), [E-ACC-REST-101](/kb/rules/e-acc-rest-1/#e-acc-rest-101) |
| Process Deferred Accounting cancel | Frozen date, period closing, submitted linked journals | [E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110), [E-ACC-REST-111](/kb/rules/e-acc-rest-1/#e-acc-rest-111) |
| Process Subscription | Company user permissions through the linked subscription; invalid date | [E-ACC-REST-100](/kb/rules/e-acc-rest-1/#e-acc-rest-100), [E-ACC-REST-060](/kb/rules/e-acc-rest-1/#e-acc-rest-060) |
| Subscription run | Repeated cancellation, missing company, plan read access | [E-ACC-REST-068](/kb/rules/e-acc-rest-1/#e-acc-rest-068), [E-ACC-REST-070](/kb/rules/e-acc-rest-1/#e-acc-rest-070), [E-ACC-REST-071](/kb/rules/e-acc-rest-1/#e-acc-rest-071) |
| Account balance chart | Readable chart, account required and readable, usable filter values | [E-ACC-REST-012](/kb/rules/e-acc-rest-1/#e-acc-rest-012), [E-ACC-REST-014](/kb/rules/e-acc-rest-1/#e-acc-rest-014) to [E-ACC-REST-016](/kb/rules/e-acc-rest-1/#e-acc-rest-016) |
| Peg and provider exchange rates | Zero peg ratio fails; provider lookup needs a System User when not cached; bad provider values lead to manual entry and zero | [E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056), [E-ACC-REST-057](/kb/rules/e-acc-rest-1/#e-acc-rest-057) |

Permissions by role are in [E-ACC-REST-025](/kb/rules/e-acc-rest-1/#e-acc-rest-025), [E-ACC-REST-032](/kb/rules/e-acc-rest-1/#e-acc-rest-032), [E-ACC-REST-053](/kb/rules/e-acc-rest-1/#e-acc-rest-053), [E-ACC-REST-059](/kb/rules/e-acc-rest-1/#e-acc-rest-059) and [E-ACC-REST-075](/kb/rules/e-acc-rest-1/#e-acc-rest-075).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Accounts Settings `automatically_process_deferred_accounting_entry` (default on) | Runs the monthly job; blocks manual entry in the browser | [E-ACC-REST-078](/kb/rules/e-acc-rest-1/#e-acc-rest-078), [E-ACC-REST-083](/kb/rules/e-acc-rest-1/#e-acc-rest-083) |
| Accounts Settings `book_deferred_entries_based_on` (default Days) | Day or month allocation | [E-ACC-REST-095](/kb/rules/e-acc-rest-1/#e-acc-rest-095), [E-ACC-REST-096](/kb/rules/e-acc-rest-1/#e-acc-rest-096) |
| Accounts Settings `allow_stale` (default on) and `stale_days` | Age limit of stored exchange rates | [E-ACC-REST-055](/kb/rules/e-acc-rest-1/#e-acc-rest-055) |
| Accounts Settings `allow_pegged_currencies_exchange_rates` (default off) | Enables peg conversion | [E-ACC-REST-055](/kb/rules/e-acc-rest-1/#e-acc-rest-055), [E-ACC-REST-057](/kb/rules/e-acc-rest-1/#e-acc-rest-057) |
| Currency Exchange Settings `disabled` | Returns zero instead of peg or provider lookup | [E-ACC-REST-055](/kb/rules/e-acc-rest-1/#e-acc-rest-055), [E-ACC-REST-057](/kb/rules/e-acc-rest-1/#e-acc-rest-057) |
| Company `accounts_frozen_till_date`, `role_allowed_for_frozen_entries` | Frozen date moves recognition postings later (no role exemption); both can block reversal | [E-ACC-REST-119](/kb/rules/e-acc-rest-1/#e-acc-rest-119), [E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110) |
| Accounts Settings `book_deferred_entries_via_journal_entry` | Journal Entry instead of direct ledger rows | [E-ACC-REST-120](/kb/rules/e-acc-rest-1/#e-acc-rest-120), [E-ACC-REST-121](/kb/rules/e-acc-rest-1/#e-acc-rest-121) |
| Accounts Settings `submit_journal_entries` | Submitted or draft recognition journals | [E-ACC-REST-121](/kb/rules/e-acc-rest-1/#e-acc-rest-121) |
| Global Defaults `default_company` | Last fallback for the company of a subscription invoice | [E-ACC-REST-070](/kb/rules/e-acc-rest-1/#e-acc-rest-070) |
| Immutable ledger | Changes dating and flags of reversals | [E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110) |
| Subscription Settings `grace_period`, `cancel_after_grace` | Overdue and grace status | [E-ACC-REST-069](/kb/rules/e-acc-rest-1/#e-acc-rest-069) |
| Subscription Settings `prorate` (default on) | Proration of fixed and monthly prices | [E-ACC-REST-071](/kb/rules/e-acc-rest-1/#e-acc-rest-071), [E-ACC-REST-072](/kb/rules/e-acc-rest-1/#e-acc-rest-072) |
| Subscription `generate_new_invoices_past_due_date` | Bill despite unpaid invoices | [E-ACC-REST-065](/kb/rules/e-acc-rest-1/#e-acc-rest-065) |
| Subscription `submit_invoice`, `generate_invoice_at`, `days_until_due`, `cancel_at_period_end` | Invoice submission, posting date, due date, cancellation | [E-ACC-REST-066](/kb/rules/e-acc-rest-1/#e-acc-rest-066), [E-ACC-REST-068](/kb/rules/e-acc-rest-1/#e-acc-rest-068), [E-ACC-REST-070](/kb/rules/e-acc-rest-1/#e-acc-rest-070), [E-ACC-REST-073](/kb/rules/e-acc-rest-1/#e-acc-rest-073) |
| System Settings `currency_precision`, `rounding_method`, `use_number_format_from_currency` | Precision and rounding | [E-ACC-REST-092](/kb/rules/e-acc-rest-1/#e-acc-rest-092), [E-ACC-REST-093](/kb/rules/e-acc-rest-1/#e-acc-rest-093) |
| Default `enable_common_party_accounting` | Shows the party linking button on saved Customer and Supplier forms | [E-ACC-REST-106](/kb/rules/e-acc-rest-1/#e-acc-rest-106) |
| Language or system `first_day_of_the_week`, `date_format` | Weekly buckets and labels | [E-ACC-REST-018](/kb/rules/e-acc-rest-1/#e-acc-rest-018), [E-ACC-REST-022](/kb/rules/e-acc-rest-1/#e-acc-rest-022) |

## Scheduled and background work

| Job | Frequency or trigger | Rules |
|---|---|---|
| Create and submit a subscription run | daily maintenance | [E-ACC-REST-060](/kb/rules/e-acc-rest-1/#e-acc-rest-060) |
| Process subscriptions in batches | long queue, after commit of the run | [E-ACC-REST-062](/kb/rules/e-acc-rest-1/#e-acc-rest-062), [E-ACC-REST-063](/kb/rules/e-acc-rest-1/#e-acc-rest-063) |
| Create deferred runs per company | monthly, long queue | [E-ACC-REST-083](/kb/rules/e-acc-rest-1/#e-acc-rest-083) |
| Record the chart's last sync time | short queue after chart generation | [E-ACC-REST-013](/kb/rules/e-acc-rest-1/#e-acc-rest-013) |
| Deferred posting failure e-mail to system managers | end of a run | [E-ACC-REST-084](/kb/rules/e-acc-rest-1/#e-acc-rest-084) |
| Seed dollar currency pegs | installation and a one-time data patch | [E-ACC-REST-054](/kb/rules/e-acc-rest-1/#e-acc-rest-054) |
| Fiscal year notification | on creation of an automatically created Fiscal Year | [E-ACC-REST-099](/kb/rules/e-acc-rest-1/#e-acc-rest-099) |

A deleted company with no GL Entry also loses its deferred runs ([E-ACC-REST-102](/kb/rules/e-acc-rest-1/#e-acc-rest-102)).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| `erpnext.accounts.custom.address.address_query` | Address search for link fields | [E-ACC-REST-008](/kb/rules/e-acc-rest-1/#e-acc-rest-008), [E-ACC-REST-009](/kb/rules/e-acc-rest-1/#e-acc-rest-009), [E-ACC-REST-107](/kb/rules/e-acc-rest-1/#e-acc-rest-107) |
| `erpnext.accounts.custom.address.get_shipping_address` | Company shipping address and its rendered text | [E-ACC-REST-010](/kb/rules/e-acc-rest-1/#e-acc-rest-010) |
| `erpnext.accounts.dashboard_chart_source.account_balance_timeline.account_balance_timeline.get` | Balance timeline chart data | [E-ACC-REST-012](/kb/rules/e-acc-rest-1/#e-acc-rest-012) to [E-ACC-REST-022](/kb/rules/e-acc-rest-1/#e-acc-rest-022) |
| `erpnext.accounts.doctype.party_link.party_link.create_party_link` | Create a party link | [E-ACC-REST-039](/kb/rules/e-acc-rest-1/#e-acc-rest-039) |

## India-specific behaviour

No rule in this package is marked as India-specific. The only related items are the test fixture that creates an Indian company in INR ([E-ACC-REST-114](/kb/rules/e-acc-rest-1/#e-acc-rest-114)) and, in another package, the carrying of the Indian registration into recognition entries ([E-ACC-GL-397](/kb/rules/e-acc-gl-4/#e-acc-gl-397)).

## Reports

The package has no report definitions. It provides one dashboard chart, Account Balance Timeline.

- Question answered: how the balance or movement of one account developed over time.
- Filters: `company` (defaulted from the user), `account` (required), timespan and interval from the chart, optional date range ([E-ACC-REST-011](/kb/rules/e-acc-rest-1/#e-acc-rest-011), [E-ACC-REST-014](/kb/rules/e-acc-rest-1/#e-acc-rest-014), [E-ACC-REST-015](/kb/rules/e-acc-rest-1/#e-acc-rest-015), [E-ACC-REST-017](/kb/rules/e-acc-rest-1/#e-acc-rest-017)).
- Columns: one label per period end and one series named after the account ([E-ACC-REST-022](/kb/rules/e-acc-rest-1/#e-acc-rest-022)).
- Figures: all earlier non-closing ledger rows of the account and its descendants, assigned to period buckets, signed by root type and accumulated for balance sheet roots ([E-ACC-REST-019](/kb/rules/e-acc-rest-1/#e-acc-rest-019) to [E-ACC-REST-021](/kb/rules/e-acc-rest-1/#e-acc-rest-021)). Results are cached ([E-ACC-REST-012](/kb/rules/e-acc-rest-1/#e-acc-rest-012)).

## Test fixtures

Rules [E-ACC-REST-112](/kb/rules/e-acc-rest-1/#e-acc-rest-112) to [E-ACC-REST-118](/kb/rules/e-acc-rest-1/#e-acc-rest-118) describe test-only helpers that create customers, suppliers, a company, accounts, advance settings and delete test records directly in the database. They are not product behaviour; [E-ACC-REST-118](/kb/rules/e-acc-rest-1/#e-acc-rest-118) in particular bypasses every document hook.

## Porting notes

- The framework supplies field-level permissions, naming series, document status, link checks on cancel, user permissions and permission-aware list queries. Each must be rebuilt ([E-ACC-REST-001](/kb/rules/e-acc-rest-1/#e-acc-rest-001), [E-ACC-REST-024](/kb/rules/e-acc-rest-1/#e-acc-rest-024), [E-ACC-REST-100](/kb/rules/e-acc-rest-1/#e-acc-rest-100), [E-ACC-REST-111](/kb/rules/e-acc-rest-1/#e-acc-rest-111), [E-ACC-REST-061](/kb/rules/e-acc-rest-1/#e-acc-rest-061)).
- Saving an address writes into other records without updating their modification time ([E-ACC-REST-007](/kb/rules/e-acc-rest-1/#e-acc-rest-007)), and clears only the first earlier preferred address found ([E-ACC-REST-005](/kb/rules/e-acc-rest-1/#e-acc-rest-005)).
- Party Link uniqueness is enforced only by read-then-write checks; concurrent saves can both pass. The pair check also does not exclude the record being saved, so any later save of a stored link with unchanged parties is refused ([E-ACC-REST-036](/kb/rules/e-acc-rest-1/#e-acc-rest-036) to [E-ACC-REST-038](/kb/rules/e-acc-rest-1/#e-acc-rest-038)).
- Cashier closing matches invoices by owner, date and time window with no company or document status filter, so draft and cancelled invoices count ([E-ACC-REST-029](/kb/rules/e-acc-rest-1/#e-acc-rest-029)), and does no precision rounding ([E-ACC-REST-030](/kb/rules/e-acc-rest-1/#e-acc-rest-030)).
- The subscription worker commits per subscription; only validation failures are isolated, so another error stops the rest of its batch ([E-ACC-REST-063](/kb/rules/e-acc-rest-1/#e-acc-rest-063)).
- The invoice-selection filters are applied per invoice, but the item loop then processes every deferred row of the invoice ([E-ACC-REST-085](/kb/rules/e-acc-rest-1/#e-acc-rest-085) to [E-ACC-REST-087](/kb/rules/e-acc-rest-1/#e-acc-rest-087)). Only the sales invoice is locked ([E-ACC-REST-087](/kb/rules/e-acc-rest-1/#e-acc-rest-087)).
- The failure flag that triggers the deferred run e-mail may have been set by an earlier posting in the same job or request ([E-ACC-REST-084](/kb/rules/e-acc-rest-1/#e-acc-rest-084)).
- The monthly job always uses a window ending yesterday, whatever posting date it is given ([E-ACC-REST-083](/kb/rules/e-acc-rest-1/#e-acc-rest-083)); the browser overwrites draft dates on load ([E-ACC-REST-077](/kb/rules/e-acc-rest-1/#e-acc-rest-077)).
- Cancellation of a run reverses all matching ledger rows without filtering on the cancelled flag ([E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110)).
- A zero peg ratio raises an arithmetic error ([E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056)). Peg ratios are stored as text ([E-ACC-REST-052](/kb/rules/e-acc-rest-1/#e-acc-rest-052)).
- Recognition commits inside the run's submission, so the run and its ledger rows are not one transaction, and a commit can release the sales invoice lock early ([E-ACC-REST-087](/kb/rules/e-acc-rest-1/#e-acc-rest-087), [E-ACC-REST-122](/kb/rules/e-acc-rest-1/#e-acc-rest-122)).
- A frozen-period posting is dated later than its slice, so a later run can pass over unbooked slices until the final one ([E-ACC-REST-119](/kb/rules/e-acc-rest-1/#e-acc-rest-119)).
- A very short service span crossing a month boundary can make the month-based divisor zero and stop the run ([E-ACC-REST-096](/kb/rules/e-acc-rest-1/#e-acc-rest-096)).
- The manual-run block for automatic processing exists only in the browser ([E-ACC-REST-078](/kb/rules/e-acc-rest-1/#e-acc-rest-078)).
- After a trial, the period start stays at the day after the trial, so billing does not advance past the first paid period ([E-ACC-REST-067](/kb/rules/e-acc-rest-1/#e-acc-rest-067)). Proration is measured to today without a cap ([E-ACC-REST-071](/kb/rules/e-acc-rest-1/#e-acc-rest-071)). A period roll followed by end-of-period cancellation can produce a second invoice ([E-ACC-REST-068](/kb/rules/e-acc-rest-1/#e-acc-rest-068)).
- Subscription batches have no job deduplication ([E-ACC-REST-062](/kb/rules/e-acc-rest-1/#e-acc-rest-062)), and the chart cache key omits user, dates and filters ([E-ACC-REST-012](/kb/rules/e-acc-rest-1/#e-acc-rest-012)).
- The single-peg rate has the opposite orientation from the other peg paths ([E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056)).
- [E-ACC-REST-008](/kb/rules/e-acc-rest-1/#e-acc-rest-008) and [E-ACC-REST-107](/kb/rules/e-acc-rest-1/#e-acc-rest-107) cover the same selector check; implement it once.

## Open questions

- Is the reversed orientation of the single-peg rate intended? ([E-ACC-REST-056](/kb/rules/e-acc-rest-1/#e-acc-rest-056))
- Is the fixed period start after a trial intended for later cycles? ([E-ACC-REST-067](/kb/rules/e-acc-rest-1/#e-acc-rest-067))
- Which extra invoice defaults and postings apply to subscription invoices under the sales and purchase controllers and installed extensions? ([E-ACC-REST-070](/kb/rules/e-acc-rest-1/#e-acc-rest-070))
- Which pricing rule wins when several match a price-list plan? ([E-ACC-REST-072](/kb/rules/e-acc-rest-1/#e-acc-rest-072))
- Does a site customisation provide the `document_type` field that the deferred run form filters? ([E-ACC-REST-076](/kb/rules/e-acc-rest-1/#e-acc-rest-076))
- Cancelling a run collects already cancelled ledger rows too; whether mirroring them again is intended cannot be told from the code ([E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110)).
- Whether the ledger reversal is undone when the later link check refuses cancellation depends on the request transaction, which was not traced ([E-ACC-REST-110](/kb/rules/e-acc-rest-1/#e-acc-rest-110), [E-ACC-REST-111](/kb/rules/e-acc-rest-1/#e-acc-rest-111)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-acc-rest-1/) | E-ACC-REST-001 to E-ACC-REST-122 |
