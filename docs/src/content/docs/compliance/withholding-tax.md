---
title: "Withholding and collection pack"
description: "Tax deducted and collected at source under the Income-tax Act 2025 and its predecessor: the decision model, the ledgers, the statements and the cut-over between the two Acts."
sidebar:
  order: 3
---

Withholding is the area users most often get wrong: which category a payment falls in, whether a threshold has been crossed, which rate applies, and how to fix a statement afterwards. Classification confusion and correction of defaults both rank high in the [pain-point research](/evidence/pain-points/).

For the dated tables of categories, rates and thresholds see [direct tax and company law rules](/evidence/direct-tax-and-company-law/).

## Two Acts at once

From 1 April 2026 the Income-tax Act 2025 applies, with payments to residents, payments to non-residents and payments to any person organised as numbered rows of tables in one section, collection at source in another, and a new set of form numbers. Events before that date stay under the 1961 Act.

| Rule | Model |
|---|---|
| Which Act | Chosen by the **withholding event**, not the payment date alone: an amount credited in March and paid in April stays under the old Act; salary follows payment |
| Concept codes | `wht.contract_payment`, `wht.professional_fee`, `wht.rent.land_building` and so on are stable; the [legal reference map](/adaptability/rule-packs/#stable-concepts-changing-labels) gives the section and row for a date |
| Old periods | Statements, corrections and certificates for periods before the cut-over use the old forms and schemas |
| Interest and fees on old defaults | Old provisions with the substitutions the transition rules specify |

## Decision model

~~~mermaid
flowchart TD
  A[Credit or payment to a party] --> B[Payer status<br/>is this payer liable for this category?]
  B --> C[Payee: resident or non-resident,<br/>entity type, tax-identity status]
  C --> D[Nature of payment<br/>concept code from category of expense or line]
  D --> E[Exemptions and declarations<br/>lower-rate certificate, exempt payee, declaration on file]
  E --> F[Threshold test<br/>single amount, yearly aggregate, or excess-over rule]
  F --> G[Base<br/>with or without indirect tax, whole or excess]
  G --> H[Rate<br/>dated row, higher rate without valid tax identity]
  H --> I[Timing<br/>resident and non-resident tables use earlier of credit and payment<br/>any-person table uses payment, subject to row exceptions]
  I --> J[Withholding line + trace;<br/>year-to-date fact updated]
~~~

| Complexity | Handling |
|---|---|
| Thresholds differ in kind | Per-transaction, per-year aggregate, "exceeds" versus "at least", and rules that tax only the excess over a limit. Each row declares its own test; there is no universal comparison |
| Crossing mid-year | When an aggregate threshold is crossed, the rule states whether tax applies to the whole year-to-date amount or only going forward; the engine computes catch-up deduction on the crossing transaction |
| Overlapping categories | Apply each overlap rule. For covered tours, collection is excluded if the buyer is liable to deduct and has deducted (`02-083`) |
| Lower or nil deduction certificates | Stored with validity dates, rate and amount limit (`02-109`, `02-112`, `02-289`); the limit is consumed per payment under concurrency control |
| Invalid or missing tax identity | Check PAN at the deduction event, including earlier credit. Apply higher rates subject to exceptions (`02-020`, `02-113`, `02-114`) |
| Non-residents | Treaty rate needs residency evidence on file; otherwise domestic rate; gross-up when the contract is net of tax |
| Goods purchases and specified sales | Qualifying buyers withhold on excess purchases. General seller collection ended from April 2025. Test specified §394 sales separately (`02-043`, `02-147`, `02-263`) |
| Partners | Remuneration, interest and similar credits to partners have their own row and threshold |
| Property and rent | Tests on consideration or stamp value; payer-type variations |
| Advances | Deducted on payment; adjusted against the bill through lineage, never deducted twice |

Where inputs conflict or a rule cannot be decided, the result is **unresolved** and routed to a person. The engine never guesses a category.

## Ledgers and lifecycle

~~~mermaid
flowchart LR
  A[Deducted<br/>payable per registration,<br/>category, month] --> B[Deposited<br/>challan with reference]
  B --> C[Reported<br/>quarterly statement line<br/>linked to challan]
  C --> D[Certified<br/>certificate issued to payee]
  D --> E[Reconciled<br/>appears in payee's tax-credit statement]
~~~

| Object | Content |
|---|---|
| Withholding ledger | One line per deduction: party, concept code, legal reference in force, base, rate, amount, event date, source document |
| Challan | Payment with its reference; allocated to deductions; unallocated balance visible |
| Statement | Built from ledger lines and challan allocation for a deductor registration and quarter, in the form version of that period; validated with the official utility's rules before export |
| Certificates | Form 131 generation on TRACES requires the quarterly statement to be filed (`12-014`, `02-102`); issue tracked per party |
| Corrections | A correction is a new statement version on the original period's schema, linked to the original |
| Defaults | Short deduction, late deposit and late filing computed with interest and fee by rule, so the cost of fixing later is visible now |

## The receivable side

Tax deducted **by customers** is an asset to be claimed.

| Step | Model |
|---|---|
| At receipt | The short receipt is recognised as tax deducted by the customer, per invoice |
| Evidence | Certificate from the customer attached when received |
| Reconciliation | Matched to the annual tax-credit statement by deductor, period and amount |
| Chasing | The collections agent asks customers for missing certificates and flags amounts deducted but not appearing in the statement |
| Year-end | Unmatched balance aged and reviewed before the return |

Collection at source by sellers and platforms is tracked the same way.

## Collection at source by the business

Where the entity is the collector (specified goods, certain services and remittances), the sales document carries a collection line by rule; the ledger, challan, statement and certificate lifecycle mirrors withholding.

## Other direct-tax support

| Area | Model | Priority |
|---|---|---|
| Advance tax | Instalment schedule from an estimate; reminders; challan booking | P1 |
| Tax depreciation | Parallel depreciation area by block with the tax rules, beside the book area ([fixed assets](/workflows/fixed-assets/)) | P1 |
| Presumptive schemes | Eligibility facts and history | P2 |
| Tax audit data | Reports the auditor's form needs: cash payments above limits, payments to related parties, cash loan acceptances and repayments flagged for separate limit and mode checks (`02-138`, `02-324`), withholding compliance, small-supplier payments beyond time | P1 |
| Cash transaction limits | Receipt and payment limits as validations with a reason required to override | P1 |
| Deduction disallowed for late payment to small suppliers | Report of amounts unpaid beyond the statutory period at year-end | P0 |
| Statement of specified financial transactions | Data extract where the entity is a reporting person | P2 |

## Worked scenarios

| Rule family | Scenarios |
|---|---|
| Resident services, goods purchases and rent | [P02](/workflows/purchase-scenarios/#p02-service-bills-and-resident-withholding), [P19](/workflows/purchase-scenarios/#p19-goods-withholding-and-seller-collection), [P21](/workflows/purchase-scenarios/#p21-business-and-individual-rent) |
| Advances, thresholds, certificates, deposit and corrections | [P15](/workflows/purchase-scenarios/#p15-supplier-advances), [P20](/workflows/purchase-scenarios/#p20-withholding-mechanics-and-corrections), [P37](/workflows/purchase-scenarios/#p37-payment-runs-netting-and-failure) |
| Non-resident remittances and foreign currency | [P07](/workflows/purchase-scenarios/#p07-imported-services-and-non-resident-remittances), [P33](/workflows/purchase-scenarios/#p33-foreign-currency-supplier-bills) |
| Customer and marketplace deductions | [S22](/workflows/sales-scenarios/#s22-customer-deducts-income-tax), [S25](/workflows/sales-scenarios/#s25-marketplace-sales-and-settlements) |
| Seller collection and buyer credit | [S24](/workflows/sales-scenarios/#s24-seller-collects-income-tax), [P19](/workflows/purchase-scenarios/#p19-goods-withholding-and-seller-collection) |
| Returns and changes to earlier deductions | [P14](/workflows/purchase-scenarios/#p14-purchase-returns-and-supplier-notes), [P20](/workflows/purchase-scenarios/#p20-withholding-mechanics-and-corrections) |
| Cash limits and small-supplier payment deadlines | [S33](/workflows/sales-scenarios/#s33-cash-cheque-digital-and-unallocated-receipts), [P23](/workflows/purchase-scenarios/#p23-petty-cash-purchases), [P18](/workflows/purchase-scenarios/#p18-micro-and-small-enterprise-bills) |

## Evidence

- Act chosen at the withholding event; March credit paid in April; salary by payment: 02-003 to 02-008, 02-357 to 02-362.
- Resolve residency, payer status, nature, exceptions and overlaps before a rate; unequal threshold tests: 02-020 to 02-028, 02-043, 02-048, 02-265.
- Timing defaults and exceptions in 02-020, 02-051 and 02-311.
- New quarterly deadlines and forms; legacy timetable retained for old periods: 02-095, 02-297.
- Unresolved points recorded by the research (cash-withdrawal and partner-entry timing, exhaustive treaty rates, correction windows for old periods) are listed under [verify before build](/roadmap/verify-before-build/).

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| WHT-01 | Stable concept codes with dated legal reference map across both Acts | P0 |
| WHT-02 | Regime selection by withholding event | P0 |
| WHT-03 | Decision model with payer status, payee status, nature, exemptions, threshold kind, base, rate and timing | P0 |
| WHT-04 | Year-to-date facts per party and category with catch-up on crossing | P0 |
| WHT-05 | Lower-deduction certificates with consumed limits | P1 |
| WHT-06 | Higher rate for invalid tax identity as of payment date | P0 |
| WHT-07 | Withholding ledger, challan allocation, statements in period-correct form versions, certificates | P0 |
| WHT-08 | Corrections as linked versions on the original schema | P1 |
| WHT-09 | Receivable-side tracking and reconciliation with the tax-credit statement | P0 |
| WHT-10 | Collection at source on sales where the entity is a collector | P1 |
| WHT-11 | Non-resident payments with treaty evidence and gross-up | P2 |
| WHT-12 | Interest and fee estimates on defaults | P1 |
| WHT-13 | "Unresolved" outcome routed to review | P0 |
