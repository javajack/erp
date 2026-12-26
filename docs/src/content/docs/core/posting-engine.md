---
title: "Posting engine"
description: "How business events become journals through versioned, testable posting rules."
sidebar:
  order: 4
---

No user and no module writes ledger lines directly. They submit a **business event**; the posting engine turns it into a journal using **posting rules**. This is what lets a storekeeper, an external billing system and an AI agent all produce correct accounting without knowing an account code.

## Flow

~~~mermaid
flowchart LR
  D[Document or external feed] -->|business event| V[Validate against event schema]
  V --> X[Enrich: resolve branch, registration, party, settings on the business date]
  X --> T[Tax engine: determine and compute tax lines]
  T --> R[Posting rules: choose journal template]
  R --> A[Account determination: role to account]
  A --> B[Balance: inter-branch, round-off]
  B --> K{{Ledger kernel invariants}}
  K -->|ok| J[(Journal)]
  K -->|refused| E[Structured error with fix hints]
~~~

Validation must run in the order below and stop at the first step that fails. The journal, open items, balances and audit record are written in one transaction, so none can exist without the others [gap GL-C-001]

1. Event schema: required fields, posting date and numeric amounts.
2. Idempotency key: a repeat returns the original result.
3. Enrichment, tax, posting rules and account determination.
4. Inter-branch lines, then period locks and disabled accounts.
5. [Normalisation](#canonical-journal), round-off, balance and the two-line minimum.
6. Account checks on each line, in this order: account details (entity, postable, currency), mandatory and restricted dimensions, required balance side, then account freeze. A line that fails several of these reports the first one in this order [gap GL-C-002]
7. Commit.

## Business events

An event is a typed, versioned fact with amounts labelled by **role**, never by account.

~~~json
{
  "event_type": "sales.invoice.posted",
  "schema_version": 3,
  "entity": "ent_acme",
  "branch": "br_mysuru",
  "business_date": "2026-12-26",
  "party": "cus_1042",
  "currency": "INR",
  "lines": [
    {"income_category": "room_revenue", "taxable_value": 8000.00, "tax_class": "accommodation", "dimensions": {"department": "rooms"}}
  ],
  "totals": {"round_off": 0.00},
  "idempotency_key": "inv-MYS-2612-0042"
}
~~~

Event types are grouped by source:

| Family | Examples |
|---|---|
| Sales | invoice posted, credit note posted, advance received, receipt allocated, write-off |
| Purchases | bill posted, debit note posted, advance paid, payment made |
| Expenses | expense claim approved, reimbursement paid, petty cash spent |
| Banking | transfer between accounts, bank charge, interest, cheque deposited, cheque bounced |
| Payroll | payroll run finalised, statutory dues paid, provision booked |
| Assets | acquired, capitalised, depreciation run, disposed, impaired |
| Loans | disbursed, instalment paid, interest accrued |
| Period | accrual, prepayment release, revaluation, closing transfer |
| Group | inter-branch transfer, inter-company charge, allocation run, elimination |
| External sub-ledgers | daily sales summary, stock valuation movement, settlement report from a marketplace or payment gateway |
| Manual | journal voucher (the only event whose lines name accounts directly) |

The full list with entries is in the [posting-rule catalogue](/core/posting-rule-catalogue/).

## Posting rules

A rule says: for this event type, under these conditions, produce these lines.

~~~yaml
rule: sales_invoice_standard
event: sales.invoice.posted
valid_from: 2017-07-01
when: { supply_type: [taxable, exempt, nil_rated] }
lines:
  - role: receivable          # one line for the invoice total
    side: debit
    amount: grand_total
    party: event.party
    open_item: { create: true, due: payment_terms }
  - role: revenue             # one line per invoice line
    side: credit
    amount: line.taxable_value
    for_each: lines
    dimensions: line.dimensions
  - role: output_tax          # one line per tax component the tax engine produced
    side: credit
    amount: tax.amount
    for_each: tax_lines
    registration: resolved.gstin
  - role: round_off
    side: auto
    amount: totals.round_off
    skip_if_zero: true
~~~

Rules are data. They are effective-dated, versioned and shipped in packs:

| Pack | Contains | Who can change it |
|---|---|---|
| Base | Country-neutral rules: receivable, payable, bank, asset, accrual patterns | Platform |
| Country pack (India) | GST, TDS, TCS, statutory payroll lines, round-off conventions | Platform |
| Industry pack | Sector patterns: hotel department revenue, marketplace settlements, franchise royalty | Platform |
| Tenant overrides | Additions at declared extension points: extra lines, different roles, custom events | Tenant |

## Account determination

A rule line names a **role**; a decision table maps the role to an account for the facts at hand. The most specific matching row wins.

| Role | Keyed by (most specific first) | Example result |
|---|---|---|
| `receivable` | party, party group, entity | Trade receivables |
| `revenue` | income category and branch, income category, entity default | Room revenue |
| `output_tax.cgst` | registration | Output CGST, Karnataka |
| `expense` | expense category and department, expense category | Repairs and maintenance |
| `payable` | party, party group, entity | Trade payables |
| `tds_payable` | withholding category, TAN | TDS payable, contractors |
| `round_off` | entity | Rounding difference |
| `interbranch` | counter-branch | Due to or from Pune warehouse |

Templates fill these tables at setup, so a new entity posts correctly on day one. Later changes are ordinary configuration with [impact preview](/core/configuration-model/#change-safely).

For `receivable` and `payable` the chain is party, then the party's group, then the entity default. If the party already has posted lines in a currency and the chosen account is missing or has another account currency, the engine must use the account on the party's most recent posted line, and failing that the entity default of the same account class. If no account results, the event is refused; the line explanation records any such replacement [gap GL-A-038]

An account for a tax role, whether from the tax configuration or a manual override, must be a postable account of the same entity that is not a receivable or payable control account, and a cost centre on the line must belong to the same entity. Both the configuration save and the posting must refuse a breach, naming the account [gap GL-A-060]

## Properties the engine guarantees

| Property | Meaning | Why it matters |
|---|---|---|
| Deterministic | Same event, same rule versions, same configuration on the business date give the same journal | Reproducible audits and tests |
| Explainable | Each line records the rule, the role, the table row that chose the account, and the tax determination trace | "Why was this posted here?" has an exact answer |
| Simulable | `simulate(event)` returns the journal, tax and validations without posting | User previews, agent dry-runs, what-if analysis |
| Atomic | The document state change and the journal commit together. Every other effect of submission, including usage counters, loyalty points and order updates, commits in that same transaction or not at all [gap GD-C-008] | No posted document without a journal, and no journal without a document |
| Idempotent | A retried event returns the first result. A limited-use counter, such as coupon use, must be enforced by a database constraint, never by reading and then writing: use is refused when a set maximum is reached, a retry does not count twice, and cancellation gives back one use, never below zero [gap GD-C-031] | Safe integrations |
| Replaceable | `reverse_and_repost` re-runs an event under the current rules in an open period (see [Reverse-and-repost](#reverse-and-repost)) | Fixing a wrong mapping without manual journals |

## Testing rules

Each pack ships **golden cases**: an event and the journal it must produce. They run:

- before a pack release,
- when a tenant changes an override (their overrides against the pack's cases, plus their own),
- as dated regression tests: an invoice on the day before a statutory change and on the day of it must post differently.

A tenant can add its own cases from real documents with one action: "this journal is correct, keep it so".

## External sub-ledgers

Inventory, point-of-sale, hotel property management, pharmacy, payroll and marketplace systems stay outside this platform. They send events:

| Feed | Typical event content | Resulting journal |
|---|---|---|
| Daily sales summary from POS or PMS | Sales by income category and tax rate, discounts, tender-wise collections, tips, settlement in transit | Dr cash, card and UPI clearing accounts; Cr revenue by category; Cr output tax |
| Stock valuation movement | Value of receipts, issues and adjustments by stock category and branch | Dr or Cr inventory; Cr or Dr goods received not billed, cost of goods sold, adjustment accounts |
| Marketplace or gateway settlement | Gross sales, commission, fees, tax on fees, TCS, TDS, net paid | Clears the receivable from the marketplace into bank, commission expense, input tax, tax credits receivable |
| Payroll register | Earnings, deductions, employer contributions by cost centre | Salary expense, statutory payables, net pay payable |

Details and contracts are in [External sub-ledgers](/core/external-subledgers/).

## Detailed rules

Every setting named below is changed by the entity's finance administrator, and each change is dated and audited.

### Canonical journal

Before the balance test the engine must normalise the lines in this order, so that the same input gives the same journal [gap GL-A-011]

1. Round each line to the minor units of its currency.
2. Move a negative amount to the opposite side.
3. Merge lines with an equal merge key, adding their functional, transaction and account amounts. The merged line keeps the position of the first and the explanation of each.
4. Net debit against credit only where the posting rule asks for it: lines that differ only in side leave the difference on the larger side, and equal amounts cancel.
5. Drop lines whose functional amount is zero.

The merge key is side, account, party, branch, registration, every enabled dimension (including cost centre and project), open item or settlement reference, due date, tax reference, line role, transaction currency, account currency, rate and source document line. A missing value matches only a missing value. A rule line may opt out of merging [gap GL-C-023]

Merging is a setting, on by default. With it off, step 3 is skipped. A reversal copies the stored lines and is not normalised again. [gap GL-A-011]

### Round-off and conversion residue

- The ledger has no tolerance (K1), so before commit the engine must turn a functional residue of at least one minor unit into an explicit `round_off` line, only up to a named bound for the document type (a setting; default five minor units for journals and payments and half of one currency unit for other documents), and refuse a larger difference, naming the document and the signed amount [gap GL-B-001]
- On a payment in a foreign currency, the engine must compute the difference left by converting the allocations, deductions and taxes one by one, round it to the functional currency's minor units and post any non-zero result, of either sign, as a `round_off` line with the reason "currency conversion". Because it is computed and not a balancing figure, the document type bound does not limit it, and it is separate from the realised exchange difference [gap GL-A-014]

### Exchange rates

When a rate is needed and the document does not fix one, the engine must take it from the rate table for the required rate type, using the document date, or the posting date if there is none [gap GL-A-012]

1. Same currency: the rate is 1.
2. The latest rate for the pair dated on or before that date.
3. Otherwise the reciprocal of the latest rate for the reverse pair, on the same terms.
4. Otherwise refuse, naming both currencies and the date and asking for a rate.

A zero or negative rate is refused. A setting may limit the age of a rate to a number of days: the rate date must then be later than the document date minus that number. By default there is no limit. External rate feeds only load the table and are never called during posting. Group reporting amounts are not converted at posting. [gap GL-A-012]

### Reverse-and-repost

- Reverse-and-repost must obey every current control (period locks, disabled accounts, dimension rules and budget checks), testing each document separately when requested and again when run. The reversal and the new journal both carry the original posting date [gap GL-A-022]
- It must be refused for a document with a deferred revenue or expense schedule, or any other recognition schedule, unless the schedule's recognition journals are reversed with it [gap GD-A-006]
- Document lines must keep a stable identifier across versions, and changes are detected by that identifier, never by row position, so added, removed and moved lines are all seen [gap GD-C-026]
- A bulk run must take from 1 to a configured maximum of documents (default 50), each posted, listed once and of a type allowed by a setting (default: sales invoices, purchase bills, payments and journals). Only a user holding the repost permission may start it [gap GL-A-021]

| Item outcome | Meaning |
|---|---|
| Reposted | Reversal and new journal committed together |
| Skipped | Document was cancelled before its turn; nothing posted |
| Failed | Refused; the reason is kept and the existing journal stands |

The run is Completed when every item is Reposted or Skipped, Failed when none is, and Partially completed otherwise. [gap GL-A-021]

### Runs that post many journals

In a run over many items, such as recognition, depreciation or bulk reposting, each item commits or rolls back on its own, and a failure does not undo earlier items. The run must record every outcome and, when resumed, process only the items not yet done [gap GL-C-055]

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| POS-01 | Versioned event schemas with amounts labelled by role | P0 |
| POS-02 | Posting rules as effective-dated data in base, country, industry and tenant layers | P0 |
| POS-03 | Account determination by decision tables with most-specific-wins | P0 |
| POS-04 | Simulation endpoint returning journal, tax trace and validations | P0 |
| POS-05 | Per-line explanation stored with the journal | P0 |
| POS-06 | Reverse-and-repost for open periods | P1 |
| POS-07 | Golden-case test harness for packs and tenant overrides | P0 |
| POS-08 | External sub-ledger events through the same engine | P0 |
| POS-09 | Structured errors with fix hints when the kernel refuses a journal | P0 |
