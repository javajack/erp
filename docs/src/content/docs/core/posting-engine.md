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

## Properties the engine guarantees

| Property | Meaning | Why it matters |
|---|---|---|
| Deterministic | Same event, same rule versions, same configuration on the business date give the same journal | Reproducible audits and tests |
| Explainable | Each line records the rule, the role, the table row that chose the account, and the tax determination trace | "Why was this posted here?" has an exact answer |
| Simulable | `simulate(event)` returns the journal, tax and validations without posting | User previews, agent dry-runs, what-if analysis |
| Atomic | The document state change and the journal commit together | No posted document without a journal, and no journal without a document |
| Idempotent | A retried event returns the first result | Safe integrations |
| Replaceable | `reverse_and_repost` re-runs an event under the current rules in an open period | Fixing a wrong mapping without manual journals |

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
