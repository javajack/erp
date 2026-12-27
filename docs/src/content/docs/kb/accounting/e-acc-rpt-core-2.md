---
title: "Financial statements, ledgers and receivable or payable reports (part 2)"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 11
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (5,688 lines of logic in 31 files). **213 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **29 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rule references in this chapter are full rule ids from the rules file of this package.

## Purpose and scope

This package is a set of read-only accounting reports over the ledgers of ERPNext. It covers:

- Customer Ledger Summary and Supplier Ledger Summary
- Deferred Revenue and Expense
- Dimension-wise Accounts Balance Report
- Financial Ratios
- General and Payment Ledger Comparison
- General Ledger
- Payment Ledger
- Profit and Loss Statement
- Profitability Analysis
- Share Balance and Share Ledger
- Trial Balance, Trial Balance for Party and Trial Balance (Simple)
- Voucher-wise Balance

No report in the package writes to a ledger or changes a document. The work is selecting entries, filtering them, adding them up and laying out rows.

Trial Balance (Simple) is a stored query report defined in a JSON file that is outside the files assigned to this package, so no rule describes it. What that definition says is summarised in this chapter.

Shared behaviour of the filter screens: dimension filters are added by a common browser helper [[E-ACC-RPT-CORE-2-001](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-001)], multi-select choices are looked up with a bounded result count [[E-ACC-RPT-CORE-2-002](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-002)], and presentation currency choices come from the loaded currency records [[E-ACC-RPT-CORE-2-003](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-003)]. Filters that default to the current fiscal year use a browser helper that returns no default when today is outside the fiscal year loaded at start-up [[E-ACC-RPT-CORE-2-042](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-042)].

## Entities

The package defines no document types. The reports read the following records, which are defined elsewhere.

| Entity | What it represents here | Key data used | Relations | Lifecycle flags that matter |
| --- | --- | --- | --- | --- |
| GL Entry | One general ledger posting | posting date, account, party, voucher, against voucher, debit, credit, account and transaction currency amounts, cost centre, project, finance book, dimensions | Account, the voucher, the party | `is_cancelled`, `is_opening` |
| Payment Ledger Entry | One receivable or payable movement | account, party, voucher, against voucher, `amount`, `amount_in_account_currency` | Account, voucher, party | `delinked` |
| Account | Node of the chart of accounts | root type, account type, account category, parent, tree range, currency, group flag | Company | group or ledger |
| Account Closing Balance | Balances stored by a period closing | account and amounts | Period Closing Voucher | taken from the latest submitted closing |
| Period Closing Voucher | Closes a period | company, end date | Account Closing Balance | submitted |
| Journal Entry | Source of note and revaluation journals | voucher type, system generated flag, posting date | GL Entry | submitted |
| Sales Invoice, Purchase Invoice | Returns, deferred lines, supplier invoice number | `is_return`, deferral flags and service dates, `base_net_amount`, `bill_no` | GL Entry, party | submitted |
| Customer, Supplier and other parties | Who a balance belongs to | name, group, territory, sales team, payment terms | ledger entries | user access rules |
| Cost Center, Project, accounting dimensions | Analysis axes | tree range or flat list | Company | user access rules |
| Finance Book, Fiscal Year | Book selection and period limits | default book, year start and end | Company | |
| Share Transfer | Movement of share numbers | share type, from and to numbers, rate, giver, receiver | Shareholder, Company | submitted |

## Lifecycle and states

No document moves between states in this package. The states that decide what is read are these.

- Cancelled ledger entries are left out. The General Ledger can include them on request [[E-ACC-RPT-CORE-2-130](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-130)] [[E-ACC-RPT-CORE-2-174](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-174)].
- Delinked Payment Ledger entries are left out [[E-ACC-RPT-CORE-2-105](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-105)] [[E-ACC-RPT-CORE-2-152](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-152)].
- Reports that read invoices, journals and share transfers generally require submitted documents [[E-ACC-RPT-CORE-2-051](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-051)] [[E-ACC-RPT-CORE-2-053](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-053)] [[E-ACC-RPT-CORE-2-063](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-063)] [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)] [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)]. The sales person filter of the party ledger summary does not check invoice status [[E-ACC-RPT-CORE-2-049](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-049)].
- Opening entries are treated differently from report to report; see Calculations.

## Main flows

### Party ledger summary (customer and supplier)

1. Both reports run one class with a party type and the matching naming setting [[E-ACC-RPT-CORE-2-043](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-043)].
2. Filters are validated (date order first, then company; equal dates are accepted) [[E-ACC-RPT-CORE-2-045](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-045)] and tree filters are widened to descendants [[E-ACC-RPT-CORE-2-219](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-219)].
3. Parties are selected from the party master, under the user's record access [[E-ACC-RPT-CORE-2-047](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-047)] [[E-ACC-RPT-CORE-2-048](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-048)] [[E-ACC-RPT-CORE-2-049](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-049)]. The selection has no ordering and does not exclude disabled parties. With no party the report is empty [[E-ACC-RPT-CORE-2-044](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-044)].
4. Ledger entries up to the to date are read [[E-ACC-RPT-CORE-2-050](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-050)] [[E-ACC-RPT-CORE-2-052](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-052)]; system note journals can be excluded, as can a voucher list supplied by a caller [[E-ACC-RPT-CORE-2-051](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-051)]. The GL Entry record conditions of the user are not applied here.
5. Return invoices are collected [[E-ACC-RPT-CORE-2-053](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-053)] and adjustment amounts are worked out from the entries without a party in the same vouchers, skipping the company round off account [[E-ACC-RPT-CORE-2-057](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-057)] [[E-ACC-RPT-CORE-2-058](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-058)].
6. Amounts are split into opening, invoiced, paid, return and closing [[E-ACC-RPT-CORE-2-054](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-054)] [[E-ACC-RPT-CORE-2-055](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-055)].
7. Rows and columns are built [[E-ACC-RPT-CORE-2-056](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-056)] [[E-ACC-RPT-CORE-2-059](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-059)].

### General Ledger

1. Nothing is returned without filters (the Process Statement Of Accounts document uses the same entry point); accounts and parties are prepared [[E-ACC-RPT-CORE-2-111](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-111)].
2. Filters are validated [[E-ACC-RPT-CORE-2-112](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-112)] [[E-ACC-RPT-CORE-2-113](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-113)] [[E-ACC-RPT-CORE-2-114](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-114)] [[E-ACC-RPT-CORE-2-115](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-115)]. An older `group_by` value is taken over as the grouping [[E-ACC-RPT-CORE-2-114](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-114)].
3. The account and presentation currencies are fixed [[E-ACC-RPT-CORE-2-116](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-116)] [[E-ACC-RPT-CORE-2-117](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-117)] [[E-ACC-RPT-CORE-2-118](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-118)] [[E-ACC-RPT-CORE-2-143](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-143)].
4. Entries are read with the report conditions [[E-ACC-RPT-CORE-2-119](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-119)] [[E-ACC-RPT-CORE-2-120](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-120)] [[E-ACC-RPT-CORE-2-124](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-124)] to [[E-ACC-RPT-CORE-2-130](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-130)], in the chosen order [[E-ACC-RPT-CORE-2-121](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-121)].
5. Party names are filled, amounts converted [[E-ACC-RPT-CORE-2-122](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-122)] [[E-ACC-RPT-CORE-2-123](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-123)] and supplier invoice numbers added [[E-ACC-RPT-CORE-2-131](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-131)].
6. Entries are grouped, classified and totalled [[E-ACC-RPT-CORE-2-133](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-133)] [[E-ACC-RPT-CORE-2-135](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-135)] [[E-ACC-RPT-CORE-2-136](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-136)] [[E-ACC-RPT-CORE-2-137](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-137)].
7. Rows are laid out with running balances [[E-ACC-RPT-CORE-2-132](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-132)] [[E-ACC-RPT-CORE-2-134](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-134)] [[E-ACC-RPT-CORE-2-138](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-138)] [[E-ACC-RPT-CORE-2-139](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-139)] and columns [[E-ACC-RPT-CORE-2-144](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-144)].

The snapshot variant reads a synchronised analytical copy of GL Entry and otherwise follows the same steps [[E-ACC-RPT-CORE-2-145](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-145)] [[E-ACC-RPT-CORE-2-146](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-146)] [[E-ACC-RPT-CORE-2-147](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-147)] [[E-ACC-RPT-CORE-2-148](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-148)] [[E-ACC-RPT-CORE-2-174](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-174)].

### Payment Ledger

1. Check the dates [[E-ACC-RPT-CORE-2-149](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-149)].
2. Filter the entries and apply party restrictions [[E-ACC-RPT-CORE-2-150](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-150)] [[E-ACC-RPT-CORE-2-151](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-151)] [[E-ACC-RPT-CORE-2-152](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-152)].
3. Group into increases and decreases and add an outstanding row per group [[E-ACC-RPT-CORE-2-153](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-153)] [[E-ACC-RPT-CORE-2-154](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-154)].

### General and Payment Ledger Comparison

1. Check the dates and set the order of work [[E-ACC-RPT-CORE-2-102](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-102)].
2. Choose the receivable and payable account sets [[E-ACC-RPT-CORE-2-103](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-103)].
3. Sum both ledgers by the same identity [[E-ACC-RPT-CORE-2-090](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-090)] [[E-ACC-RPT-CORE-2-104](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-104)] [[E-ACC-RPT-CORE-2-105](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-105)].
4. Move reconciled payments to the unallocated identity [[E-ACC-RPT-CORE-2-106](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-106)].
5. Report identities that differ [[E-ACC-RPT-CORE-2-107](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-107)], hide parties the user may not see [[E-ACC-RPT-CORE-2-108](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-108)] and add currencies [[E-ACC-RPT-CORE-2-109](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-109)] [[E-ACC-RPT-CORE-2-110](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-110)].

### Deferred Revenue and Expense

1. Set defaults and periods [[E-ACC-RPT-CORE-2-060](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-060)] [[E-ACC-RPT-CORE-2-061](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-061)] [[E-ACC-RPT-CORE-2-062](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-062)].
2. Read deferred invoice lines and their postings [[E-ACC-RPT-CORE-2-063](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-063)] [[E-ACC-RPT-CORE-2-064](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-064)] [[E-ACC-RPT-CORE-2-065](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-065)] [[E-ACC-RPT-CORE-2-066](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-066)].
3. Optionally simulate future postings [[E-ACC-RPT-CORE-2-068](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-068)] to [[E-ACC-RPT-CORE-2-072](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-072)].
4. Total by line, invoice and report [[E-ACC-RPT-CORE-2-067](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-067)] [[E-ACC-RPT-CORE-2-073](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-073)] [[E-ACC-RPT-CORE-2-074](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-074)] and lay out rows, columns and chart [[E-ACC-RPT-CORE-2-075](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-075)] [[E-ACC-RPT-CORE-2-076](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-076)].

### Trial Balance

1. Check company permission, then dates [[E-ACC-RPT-CORE-2-182](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-182)] [[E-ACC-RPT-CORE-2-183](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-183)] [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)].
2. Read accounts and period entries [[E-ACC-RPT-CORE-2-185](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-185)] [[E-ACC-RPT-CORE-2-186](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-186)].
3. Compute opening balances [[E-ACC-RPT-CORE-2-187](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-187)] to [[E-ACC-RPT-CORE-2-193](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-193)].
4. Compute account amounts, net, roll up and lay out [[E-ACC-RPT-CORE-2-194](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-194)] to [[E-ACC-RPT-CORE-2-199](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-199)].

The snapshot variant is in [[E-ACC-RPT-CORE-2-200](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-200)] to [[E-ACC-RPT-CORE-2-204](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-204)] and [[E-ACC-RPT-CORE-2-220](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-220)].

### Other reports

- Profit and Loss: a template is handed to the report engine; otherwise periods, income, expense, net profit, summary, chart and views are built [[E-ACC-RPT-CORE-2-156](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-156)] to [[E-ACC-RPT-CORE-2-162](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-162)]. The snapshot variant is in [[E-ACC-RPT-CORE-2-205](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-205)] [[E-ACC-RPT-CORE-2-164](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-164)] [[E-ACC-RPT-CORE-2-220](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-220)].
- Profitability Analysis: validate [[E-ACC-RPT-CORE-2-165](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-165)], choose rows [[E-ACC-RPT-CORE-2-166](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-166)] [[E-ACC-RPT-CORE-2-167](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-167)], read entries [[E-ACC-RPT-CORE-2-168](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-168)] [[E-ACC-RPT-CORE-2-169](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-169)] [[E-ACC-RPT-CORE-2-170](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-170)], compute and roll up [[E-ACC-RPT-CORE-2-171](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-171)] [[E-ACC-RPT-CORE-2-172](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-172)] [[E-ACC-RPT-CORE-2-173](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-173)].
- Dimension-wise balance: validate [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)], build columns [[E-ACC-RPT-CORE-2-078](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-078)], read and add up [[E-ACC-RPT-CORE-2-079](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-079)] to [[E-ACC-RPT-CORE-2-082](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-082)], drop empty rows [[E-ACC-RPT-CORE-2-083](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-083)] [[E-ACC-RPT-CORE-2-084](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-084)].
- Financial Ratios: set periods [[E-ACC-RPT-CORE-2-085](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-085)], read balances [[E-ACC-RPT-CORE-2-092](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-092)] (see also the closing balance shortcut [[E-ACC-RPT-CORE-2-088](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-088)]), shape the account rows [[E-ACC-RPT-CORE-2-140](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-140)], choose accounts [[E-ACC-RPT-CORE-2-086](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-086)] [[E-ACC-RPT-CORE-2-089](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-089)] [[E-ACC-RPT-CORE-2-093](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-093)], derive figures [[E-ACC-RPT-CORE-2-087](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-087)] [[E-ACC-RPT-CORE-2-095](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-095)], compute ratios [[E-ACC-RPT-CORE-2-096](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-096)] to [[E-ACC-RPT-CORE-2-101](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-101)].
- Party Trial Balance: checks [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)], parties [[E-ACC-RPT-CORE-2-207](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-207)], opening and movement [[E-ACC-RPT-CORE-2-210](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-210)] [[E-ACC-RPT-CORE-2-211](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-211)], rows [[E-ACC-RPT-CORE-2-208](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-208)] [[E-ACC-RPT-CORE-2-209](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-209)].
- Share Balance and Share Ledger: [[E-ACC-RPT-CORE-2-176](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-176)] to [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)].
- Voucher-wise Balance: [[E-ACC-RPT-CORE-2-216](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-216)] [[E-ACC-RPT-CORE-2-217](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-217)] [[E-ACC-RPT-CORE-2-218](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-218)].

## Calculations

### Opening balances and opening entries

| Report | What forms the opening | Rules |
| --- | --- | --- |
| Party ledger summary | entries before the from date or flagged opening, from ledger entries up to the to date | [[E-ACC-RPT-CORE-2-050](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-050)] [[E-ACC-RPT-CORE-2-054](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-054)] |
| General Ledger | entries before the from date; flagged opening entries too, unless opening entries are shown or opening calculation is disabled | [[E-ACC-RPT-CORE-2-128](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-128)] [[E-ACC-RPT-CORE-2-135](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-135)] |
| Trial Balance | latest earlier period closing balances plus any gap, or all earlier entries; flagged opening entries unless the ignore setting is on | [[E-ACC-RPT-CORE-2-188](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-188)] [[E-ACC-RPT-CORE-2-190](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-190)] [[E-ACC-RPT-CORE-2-191](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-191)] |
| Party Trial Balance | entries before the from date, or flagged opening up to the to date | [[E-ACC-RPT-CORE-2-210](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-210)] |
| Dimension-wise balance | no opening; only the date range, opening entries not treated separately; only entries without a finance book when none is chosen; no GL Entry record conditions | [[E-ACC-RPT-CORE-2-080](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-080)] |
| Profitability Analysis | opening entries are skipped | [[E-ACC-RPT-CORE-2-171](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-171)] |

### Netting

- Trial Balance places the difference of a debit and credit pair on the larger side for opening and closing, not for period movement [[E-ACC-RPT-CORE-2-194](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-194)] [[E-ACC-RPT-CORE-2-195](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-195)]; group accounts are netted again after roll-up [[E-ACC-RPT-CORE-2-196](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-196)].
- Party Trial Balance nets opening and closing but not movement [[E-ACC-RPT-CORE-2-208](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-208)] [[E-ACC-RPT-CORE-2-210](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-210)] [[E-ACC-RPT-CORE-2-211](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-211)] [[E-ACC-RPT-CORE-2-213](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-213)].
- General Ledger nets only in the cases of [[E-ACC-RPT-CORE-2-137](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-137)]; a consolidated row made of one entry is never netted.

### General Ledger figures

- Accumulators start at zero, with transaction currency amounts empty [[E-ACC-RPT-CORE-2-091](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-091)].
- Group and overall figures follow [[E-ACC-RPT-CORE-2-133](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-133)] [[E-ACC-RPT-CORE-2-135](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-135)]; consolidation merges rows as in [[E-ACC-RPT-CORE-2-136](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-136)].
- Account rows feeding the ratios are debit less credit, sign reversed for credit-side root types, rounded to 3 decimals [[E-ACC-RPT-CORE-2-140](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-140)].
- The running balance restarts at rows without a posting date [[E-ACC-RPT-CORE-2-139](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-139)].
- Conversion to a presentation currency either swaps in account currency amounts or divides by the rate at the to date [[E-ACC-RPT-CORE-2-123](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-123)].

### Party ledger summary figures

- Signed amount is debit less credit for customers and the reverse for suppliers [[E-ACC-RPT-CORE-2-054](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-054)].
- Invoiced, paid and return amounts depend on whether the voucher or its against voucher is a return [[E-ACC-RPT-CORE-2-055](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-055)].
- Adjustments are attributed to parties only in the cases of [[E-ACC-RPT-CORE-2-058](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-058)], and are taken off the paid amount [[E-ACC-RPT-CORE-2-056](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-056)].

### Deferred figures

- Booked amounts are debit less credit, so deferred expense shows as negative [[E-ACC-RPT-CORE-2-067](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-067)].
- Estimates are by months [[E-ACC-RPT-CORE-2-069](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-069)] or by days [[E-ACC-RPT-CORE-2-070](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-070)], per the setting [[E-ACC-RPT-CORE-2-068](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-068)]. The month method rounds the month counts to 1 decimal using the system `rounding_method`; neither estimate is rounded to currency precision. The cap to the unbooked remainder does not limit purchase lines.
- Forecast postings start after the last booked date [[E-ACC-RPT-CORE-2-071](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-071)] and are marked as not posted [[E-ACC-RPT-CORE-2-072](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-072)]. They run to the service end date even beyond the report range, where they are not shown [[E-ACC-RPT-CORE-2-071](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-071)].

### Profit and Loss and profitability

- Net profit is income less expense per period, each rounded to 3 decimals first; the row appears only when some period is non-zero [[E-ACC-RPT-CORE-2-158](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-158)]. Summary cards, chart, growth and margin views are in [[E-ACC-RPT-CORE-2-159](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-159)] to [[E-ACC-RPT-CORE-2-162](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-162)].
- Profitability gross result is income less expense [[E-ACC-RPT-CORE-2-171](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-171)], rolled into parents [[E-ACC-RPT-CORE-2-172](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-172)], with rounding and zero cutoff in [[E-ACC-RPT-CORE-2-173](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-173)].

### Trial balance and dimension figures

- Six amounts per account are rolled up [[E-ACC-RPT-CORE-2-175](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-175)] [[E-ACC-RPT-CORE-2-196](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-196)]; the total row, which is not netted, is in [[E-ACC-RPT-CORE-2-199](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-199)] and zero detection in [[E-ACC-RPT-CORE-2-197](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-197)].
- Reporting currency translation of openings and entries applies only when a caller asks for it [[E-ACC-RPT-CORE-2-189](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-189)] [[E-ACC-RPT-CORE-2-194](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-194)].
- Dimension balance uses debit less credit per dimension, rounded to 3 decimals; a value counts towards the row total only when it reaches the zero cutoff of the currency [[E-ACC-RPT-CORE-2-081](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-081)] [[E-ACC-RPT-CORE-2-082](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-082)] [[E-ACC-RPT-CORE-2-083](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-083)].

### Ratios

| Ratio | Basis | Rule |
| --- | --- | --- |
| Current, quick | current or quick assets over current liabilities | [[E-ACC-RPT-CORE-2-096](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-096)] |
| Debt equity, gross profit, net profit, return on assets, return on equity | plain quotients from profit, net sales, assets, liabilities | [[E-ACC-RPT-CORE-2-097](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-097)] |
| Fixed asset, debtor, creditor, inventory turnover | sales, expense or cost over fixed assets or average balances | [[E-ACC-RPT-CORE-2-100](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-100)] |

Account groups come from typed account groups with a category and type fallback [[E-ACC-RPT-CORE-2-016](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-016)] [[E-ACC-RPT-CORE-2-089](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-089)] [[E-ACC-RPT-CORE-2-093](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-093)] [[E-ACC-RPT-CORE-2-086](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-086)]. Figures per period are in [[E-ACC-RPT-CORE-2-087](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-087)] [[E-ACC-RPT-CORE-2-095](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-095)], average balances in [[E-ACC-RPT-CORE-2-098](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-098)] [[E-ACC-RPT-CORE-2-099](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-099)] and the division rule in [[E-ACC-RPT-CORE-2-101](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-101)].

### Shares

Holdings are share number ranges received less ranges sent [[E-ACC-RPT-CORE-2-177](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-177)] [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)] [[E-ACC-RPT-CORE-2-179](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-179)]. A block is valued at the rate of the latest receipt covering it [[E-ACC-RPT-CORE-2-180](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-180)], and rows per share type show an average rate [[E-ACC-RPT-CORE-2-176](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-176)].

### Ledger comparison

Balances are summed on an eight-part identity [[E-ACC-RPT-CORE-2-090](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-090)] [[E-ACC-RPT-CORE-2-104](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-104)] [[E-ACC-RPT-CORE-2-105](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-105)] [[E-ACC-RPT-CORE-2-106](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-106)]. Amounts must match exactly [[E-ACC-RPT-CORE-2-107](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-107)].

## Ledger postings

| Report group | Debit | Credit | Effect |
| --- | --- | --- | --- |
| All reports of this package | none | none | Read only; nothing is posted or reversed |

Simulated postings in the deferred report exist only in the report result [[E-ACC-RPT-CORE-2-071](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-071)] [[E-ACC-RPT-CORE-2-072](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-072)].

## Validations by document

The package has no documents, so validations are listed by report.

| Report | Refused or adjusted when | Rules |
| --- | --- | --- |
| Party ledger summary | company missing; to date before from date | [[E-ACC-RPT-CORE-2-045](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-045)] |
| Dimension-wise balance | fiscal year missing or unknown; from date after to date; dates outside the year are replaced with a message | [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)] |
| Deferred report | fiscal years or dates of the period basis missing or in the wrong order | [[E-ACC-RPT-CORE-2-062](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-062)] |
| Financial Ratios | no start or end date from the fiscal years; end year before start year | [[E-ACC-RPT-CORE-2-085](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-085)] |
| General Ledger | no exchange rate for the presentation currency at the report date | [[E-ACC-RPT-CORE-2-123](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-123)] |
| General and Payment Ledger Comparison | start date after end date | [[E-ACC-RPT-CORE-2-102](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-102)] |
| General Ledger | account currency printing without an account; company or dates missing; unknown account or party; bad date range; incompatible grouping | [[E-ACC-RPT-CORE-2-112](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-112)] [[E-ACC-RPT-CORE-2-113](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-113)] [[E-ACC-RPT-CORE-2-114](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-114)] [[E-ACC-RPT-CORE-2-115](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-115)] |
| General Ledger | finance book conflicting with the company default; company currency display with another presentation currency | [[E-ACC-RPT-CORE-2-129](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-129)] [[E-ACC-RPT-CORE-2-143](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-143)] [[E-ACC-RPT-CORE-2-174](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-174)] |
| General Ledger snapshot | no synchronised copy | [[E-ACC-RPT-CORE-2-145](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-145)] |
| Payment Ledger | start date after end date | [[E-ACC-RPT-CORE-2-149](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-149)] |
| Profit and Loss snapshot | no synchronised copy; finance book conflict | [[E-ACC-RPT-CORE-2-205](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-205)] [[E-ACC-RPT-CORE-2-220](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-220)] |
| Profitability Analysis | accounting dimension not chosen; no company read permission; finance book conflict | [[E-ACC-RPT-CORE-2-165](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-165)] [[E-ACC-RPT-CORE-2-167](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-167)] [[E-ACC-RPT-CORE-2-170](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-170)] |
| Share Balance, Share Ledger | date missing | [[E-ACC-RPT-CORE-2-176](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-176)] [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)] |
| Trial Balance | no company permission; fiscal year or date problems; finance book conflict; no synchronised copy for the snapshot | [[E-ACC-RPT-CORE-2-183](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-183)] [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)] [[E-ACC-RPT-CORE-2-186](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-186)] [[E-ACC-RPT-CORE-2-192](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-192)] [[E-ACC-RPT-CORE-2-200](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-200)] [[E-ACC-RPT-CORE-2-220](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-220)] |
| Trial Balance for Party | fiscal year or date problems; party without party type (browser); finance book conflict | [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)] [[E-ACC-RPT-CORE-2-040](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-040)] [[E-ACC-RPT-CORE-2-212](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-212)] |
| Voucher-wise Balance | bad date range (checked first); company missing, no select permission on Company, or company outside the user permissions | [[E-ACC-RPT-CORE-2-216](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-216)] |

### Permissions

| Report | Restriction | Rules |
| --- | --- | --- |
| Party ledger summary | only parties the user may access | [[E-ACC-RPT-CORE-2-047](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-047)] |
| General Ledger | record conditions on GL Entry | [[E-ACC-RPT-CORE-2-130](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-130)] |
| Payment Ledger | user permissions on parties and record conditions | [[E-ACC-RPT-CORE-2-151](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-151)] [[E-ACC-RPT-CORE-2-152](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-152)] |
| Ledger comparison | only parties the user may read and list | [[E-ACC-RPT-CORE-2-108](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-108)] |
| Deferred report | record conditions on the invoice type | [[E-ACC-RPT-CORE-2-063](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-063)] |
| Trial Balance | company permission; record conditions on entries and openings | [[E-ACC-RPT-CORE-2-183](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-183)] [[E-ACC-RPT-CORE-2-186](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-186)] [[E-ACC-RPT-CORE-2-193](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-193)] |
| Party Trial Balance | only listable parties and company master restrictions | [[E-ACC-RPT-CORE-2-207](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-207)] |
| Profitability Analysis | listable rows; company read check for other dimensions only; record conditions on GL Entry | [[E-ACC-RPT-CORE-2-166](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-166)] [[E-ACC-RPT-CORE-2-167](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-167)] [[E-ACC-RPT-CORE-2-169](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-169)] |
| Trial Balance (Simple) | roles Accounts User, Accounts Manager, Auditor; its test expects rows of permitted accounts only | no rule |
| Voucher-wise Balance | company permission only; no record conditions | [[E-ACC-RPT-CORE-2-216](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-216)] [[E-ACC-RPT-CORE-2-217](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-217)] |

## Configuration switches

| Setting | Effect | Rules |
| --- | --- | --- |
| Accounts Settings `book_deferred_entries_based_on` | estimate by months or by days | [[E-ACC-RPT-CORE-2-061](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-061)] [[E-ACC-RPT-CORE-2-068](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-068)] |
| Accounts Settings `general_ledger_remarks_length` | cuts remarks text | [[E-ACC-RPT-CORE-2-120](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-120)] |
| Accounts Settings `ignore_is_opening_check_for_reporting` | changes how flagged opening entries are limited by date and counted | [[E-ACC-RPT-CORE-2-128](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-128)] [[E-ACC-RPT-CORE-2-148](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-148)] [[E-ACC-RPT-CORE-2-185](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-185)] [[E-ACC-RPT-CORE-2-190](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-190)] [[E-ACC-RPT-CORE-2-194](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-194)] [[E-ACC-RPT-CORE-2-202](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-202)] |
| Accounts Settings `ignore_account_closing_balance` | openings ignore period closing balances | [[E-ACC-RPT-CORE-2-188](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-188)] [[E-ACC-RPT-CORE-2-203](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-203)] |
| Accounts Settings `enable_immutable_ledger` | consolidated rows are also split by creation time | [[E-ACC-RPT-CORE-2-136](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-136)] |
| `disable_include_dimensions` | dimensions unticked by default in the General Ledger | [[E-ACC-RPT-CORE-2-022](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-022)] |
| Selling Settings `cust_master_name`, Buying Settings `supp_master_name` | party name column | [[E-ACC-RPT-CORE-2-043](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-043)] [[E-ACC-RPT-CORE-2-059](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-059)] [[E-ACC-RPT-CORE-2-144](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-144)] [[E-ACC-RPT-CORE-2-215](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-215)] |
| System default `link_field_results_limit` | number of choices in multi-select filters | [[E-ACC-RPT-CORE-2-002](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-002)] |
| System Settings `float_precision` | rounding of ratios and averages | [[E-ACC-RPT-CORE-2-096](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-096)] [[E-ACC-RPT-CORE-2-098](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-098)] |
| `apply_strict_user_permissions` | whether entries with no party pass the party restriction | [[E-ACC-RPT-CORE-2-151](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-151)] |
| Report record `snapshot_report` | whether the snapshot variants run at all; not enabled in the shipped definitions | [[E-ACC-RPT-CORE-2-145](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-145)] [[E-ACC-RPT-CORE-2-205](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-205)] [[E-ACC-RPT-CORE-2-200](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-200)] |
| Accounting Dimension `disabled` | disabled dimensions get no column and are not searched | [[E-ACC-RPT-CORE-2-144](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-144)] [[E-ACC-RPT-CORE-2-168](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-168)] |
| System setting `rounding_method` | rounding of the month factors in deferred estimates | [[E-ACC-RPT-CORE-2-069](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-069)] |
| Company `round_off_account` | left out of party adjustments | [[E-ACC-RPT-CORE-2-058](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-058)] |
| Company `exchange_gain_loss_account` | filtering on it alone turns off the account currency shortcut | [[E-ACC-RPT-CORE-2-123](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-123)] |
| Company default finance book | which entries are included with default book entries | [[E-ACC-RPT-CORE-2-129](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-129)] [[E-ACC-RPT-CORE-2-220](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-220)] [[E-ACC-RPT-CORE-2-170](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-170)] [[E-ACC-RPT-CORE-2-192](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-192)] [[E-ACC-RPT-CORE-2-212](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-212)] |

### Screen filters and their defaults

| Report | Rules |
| --- | --- |
| Customer Ledger Summary | [[E-ACC-RPT-CORE-2-004](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-004)] [[E-ACC-RPT-CORE-2-005](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-005)] [[E-ACC-RPT-CORE-2-006](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-006)] |
| Supplier Ledger Summary | [[E-ACC-RPT-CORE-2-007](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-007)] [[E-ACC-RPT-CORE-2-008](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-008)] |
| Deferred Revenue and Expense | [[E-ACC-RPT-CORE-2-046](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-046)] [[E-ACC-RPT-CORE-2-010](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-010)] |
| Dimension-wise balance | [[E-ACC-RPT-CORE-2-011](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-011)] [[E-ACC-RPT-CORE-2-012](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-012)] [[E-ACC-RPT-CORE-2-013](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-013)] |
| Financial Ratios | [[E-ACC-RPT-CORE-2-014](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-014)] [[E-ACC-RPT-CORE-2-015](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-015)] |
| Ledger comparison | [[E-ACC-RPT-CORE-2-017](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-017)]; changing the party type does not clear the chosen party |
| General Ledger | [[E-ACC-RPT-CORE-2-018](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-018)] to [[E-ACC-RPT-CORE-2-025](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-025)] |
| Payment Ledger | [[E-ACC-RPT-CORE-2-026](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-026)] [[E-ACC-RPT-CORE-2-027](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-027)] |
| Profit and Loss | [[E-ACC-RPT-CORE-2-028](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-028)] [[E-ACC-RPT-CORE-2-029](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-029)] [[E-ACC-RPT-CORE-2-030](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-030)] |
| Profitability Analysis | [[E-ACC-RPT-CORE-2-031](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-031)] [[E-ACC-RPT-CORE-2-032](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-032)] [[E-ACC-RPT-CORE-2-033](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-033)] |
| Share Balance, Share Ledger | [[E-ACC-RPT-CORE-2-034](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-034)] [[E-ACC-RPT-CORE-2-035](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-035)] |
| Trial Balance | [[E-ACC-RPT-CORE-2-036](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-036)] [[E-ACC-RPT-CORE-2-037](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-037)] [[E-ACC-RPT-CORE-2-038](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-038)] |
| Trial Balance for Party | [[E-ACC-RPT-CORE-2-039](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-039)] [[E-ACC-RPT-CORE-2-040](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-040)] |
| Voucher-wise Balance | [[E-ACC-RPT-CORE-2-041](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-041)] |

## Scheduled and background work

No scheduled job or document event in the rules of this package runs any of these reports.

## Callable methods

| Method | Purpose | Rules |
| --- | --- | --- |
| `execute_snapshot_report` of General Ledger | run from the synchronised copy, falling back to live for restricted users | [[E-ACC-RPT-CORE-2-145](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-145)] |
| `execute_snapshot_report` of Profit and Loss | same, also live when a template is chosen | [[E-ACC-RPT-CORE-2-205](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-205)] |
| `execute_snapshot_report` of Trial Balance | same | [[E-ACC-RPT-CORE-2-200](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-200)] |
| `get_dimensions_for_user` (outside the package) | dimension list for filters | [[E-ACC-RPT-CORE-2-001](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-001)] [[E-ACC-RPT-CORE-2-012](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-012)] [[E-ACC-RPT-CORE-2-030](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-030)] |
| `get_link_options` (outside the package) | choices for multi-select filters | [[E-ACC-RPT-CORE-2-002](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-002)] |

The Process Statement Of Accounts document calls the General Ledger entry point [[E-ACC-RPT-CORE-2-111](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-111)].

## India-specific behaviour

None of the rules in this package is specific to India.

## Reports

| Report | Question answered | Filters | Columns | How figures are computed |
| --- | --- | --- | --- | --- |
| Customer Ledger Summary | what each customer owed, was billed, paid and returned | [[E-ACC-RPT-CORE-2-004](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-004)] [[E-ACC-RPT-CORE-2-005](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-005)] [[E-ACC-RPT-CORE-2-048](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-048)] [[E-ACC-RPT-CORE-2-049](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-049)] | [[E-ACC-RPT-CORE-2-059](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-059)] | [[E-ACC-RPT-CORE-2-050](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-050)] to [[E-ACC-RPT-CORE-2-058](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-058)] |
| Supplier Ledger Summary | the same for suppliers | [[E-ACC-RPT-CORE-2-007](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-007)] [[E-ACC-RPT-CORE-2-048](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-048)] | [[E-ACC-RPT-CORE-2-059](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-059)] | [[E-ACC-RPT-CORE-2-050](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-050)] to [[E-ACC-RPT-CORE-2-058](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-058)] |
| Deferred Revenue and Expense | how much deferred revenue or expense falls in each period | [[E-ACC-RPT-CORE-2-046](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-046)] [[E-ACC-RPT-CORE-2-010](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-010)] | [[E-ACC-RPT-CORE-2-076](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-076)] | [[E-ACC-RPT-CORE-2-063](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-063)] to [[E-ACC-RPT-CORE-2-075](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-075)] |
| Dimension-wise Accounts Balance Report | account movement split by a dimension | [[E-ACC-RPT-CORE-2-011](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-011)] [[E-ACC-RPT-CORE-2-012](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-012)] | [[E-ACC-RPT-CORE-2-078](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-078)] | [[E-ACC-RPT-CORE-2-079](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-079)] to [[E-ACC-RPT-CORE-2-084](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-084)] |
| Financial Ratios | liquidity, solvency and turnover by year | [[E-ACC-RPT-CORE-2-014](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-014)] | [[E-ACC-RPT-CORE-2-085](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-085)] | [[E-ACC-RPT-CORE-2-086](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-086)] [[E-ACC-RPT-CORE-2-087](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-087)] [[E-ACC-RPT-CORE-2-092](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-092)] [[E-ACC-RPT-CORE-2-093](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-093)] [[E-ACC-RPT-CORE-2-095](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-095)] to [[E-ACC-RPT-CORE-2-101](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-101)] |
| General and Payment Ledger Comparison | where the two ledgers disagree | [[E-ACC-RPT-CORE-2-017](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-017)] | [[E-ACC-RPT-CORE-2-110](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-110)] | [[E-ACC-RPT-CORE-2-102](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-102)] to [[E-ACC-RPT-CORE-2-109](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-109)] |
| General Ledger | entries with opening, total and closing | [[E-ACC-RPT-CORE-2-018](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-018)] to [[E-ACC-RPT-CORE-2-025](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-025)] | [[E-ACC-RPT-CORE-2-144](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-144)] | [[E-ACC-RPT-CORE-2-119](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-119)] to [[E-ACC-RPT-CORE-2-139](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-139)] [[E-ACC-RPT-CORE-2-143](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-143)] |
| Payment Ledger | movements and outstanding per invoice or party | [[E-ACC-RPT-CORE-2-026](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-026)] [[E-ACC-RPT-CORE-2-150](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-150)] | [[E-ACC-RPT-CORE-2-155](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-155)] | [[E-ACC-RPT-CORE-2-153](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-153)] [[E-ACC-RPT-CORE-2-154](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-154)] |
| Profit and Loss Statement | income, expense and net profit per period | [[E-ACC-RPT-CORE-2-028](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-028)] [[E-ACC-RPT-CORE-2-029](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-029)] | built by shared statement code [[E-ACC-RPT-CORE-2-157](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-157)] | [[E-ACC-RPT-CORE-2-157](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-157)] to [[E-ACC-RPT-CORE-2-162](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-162)] |
| Profitability Analysis | income, expense and gross result by cost centre, project or dimension | [[E-ACC-RPT-CORE-2-031](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-031)] | [[E-ACC-RPT-CORE-2-173](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-173)] | [[E-ACC-RPT-CORE-2-169](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-169)] to [[E-ACC-RPT-CORE-2-172](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-172)] |
| Share Balance | holdings of a shareholder on a date | [[E-ACC-RPT-CORE-2-034](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-034)] | share blocks and per type totals [[E-ACC-RPT-CORE-2-176](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-176)] [[E-ACC-RPT-CORE-2-180](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-180)] | [[E-ACC-RPT-CORE-2-177](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-177)] to [[E-ACC-RPT-CORE-2-180](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-180)] |
| Share Ledger | transfers of a shareholder up to a date | [[E-ACC-RPT-CORE-2-035](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-035)] | transfer list [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)] | [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)] |
| Trial Balance | opening, movement and closing by account | [[E-ACC-RPT-CORE-2-036](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-036)] [[E-ACC-RPT-CORE-2-037](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-037)] | built after [[E-ACC-RPT-CORE-2-185](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-185)], rows in [[E-ACC-RPT-CORE-2-197](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-197)] | [[E-ACC-RPT-CORE-2-187](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-187)] to [[E-ACC-RPT-CORE-2-199](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-199)] |
| Trial Balance for Party | the same by party | [[E-ACC-RPT-CORE-2-039](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-039)] | [[E-ACC-RPT-CORE-2-214](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-214)] | [[E-ACC-RPT-CORE-2-208](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-208)] to [[E-ACC-RPT-CORE-2-213](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-213)] |
| Trial Balance (Simple) | daily debit and credit per account | company (mandatory) | fiscal year, company, date, account, debit, credit, finance book, total row | non-cancelled entries summed per fiscal year, company, date and account; no opening or closing |
| Voucher-wise Balance | vouchers whose debit and credit differ | [[E-ACC-RPT-CORE-2-041](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-041)] [[E-ACC-RPT-CORE-2-218](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-218)] | [[E-ACC-RPT-CORE-2-218](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-218)] | [[E-ACC-RPT-CORE-2-217](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-217)] |

Drill-down from Profitability Analysis opens Profit and Loss [[E-ACC-RPT-CORE-2-033](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-033)]. Heading rows of the ratio report are formatted in the browser [[E-ACC-RPT-CORE-2-015](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-015)].

## Porting notes

### Framework assumptions

- Record-level access conditions and user permissions are supplied by the framework and applied unevenly; see the permissions table. Decide a single policy deliberately.
- Tree records carry range numbers used to expand a node to its descendants [[E-ACC-RPT-CORE-2-219](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-219)] [[E-ACC-RPT-CORE-2-125](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-125)] [[E-ACC-RPT-CORE-2-207](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-207)].
- Snapshot variants are used only when the Report record enables them, which the shipped definitions do not [[E-ACC-RPT-CORE-2-145](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-145)] [[E-ACC-RPT-CORE-2-205](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-205)] [[E-ACC-RPT-CORE-2-200](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-200)].
- Snapshot reports assume a synchronised analytical copy of GL Entry and fall back to the live report for restricted users [[E-ACC-RPT-CORE-2-145](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-145)] [[E-ACC-RPT-CORE-2-205](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-205)] [[E-ACC-RPT-CORE-2-200](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-200)].
- Dimension filters arrive asynchronously in the browser, so their position and order can vary [[E-ACC-RPT-CORE-2-001](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-001)] [[E-ACC-RPT-CORE-2-012](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-012)].

### Ordering and determinism

- Sets drive the order of descendant values [[E-ACC-RPT-CORE-2-219](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-219)], adjustment columns [[E-ACC-RPT-CORE-2-059](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-059)] and deferred invoices [[E-ACC-RPT-CORE-2-064](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-064)].
- Payment Ledger rows have no query ordering [[E-ACC-RPT-CORE-2-152](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-152)].
- The General Ledger picks an unordered entry, cancelled ones included, to find a party currency [[E-ACC-RPT-CORE-2-117](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-117)].

### Fragile areas and likely defects

- The ratio report keeps a passed start date; with a Period Closing Voucher ending before it, earlier periods can miss balances [[E-ACC-RPT-CORE-2-088](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-088)].
- Ratio calculation does not guard against a root type that has no accounts [[E-ACC-RPT-CORE-2-092](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-092)].
- The trial balance netting test is true for every row; only group rows visibly change [[E-ACC-RPT-CORE-2-196](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-196)].
- The general and payment ledger comparison puts every chosen non-receivable account into the payable set [[E-ACC-RPT-CORE-2-103](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-103)].
- A revaluation exclusion replaces a voucher exclusion list supplied by a caller [[E-ACC-RPT-CORE-2-126](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-126)].
- Deferred expense lines: booked totals are negative, so the remainder cap never applies [[E-ACC-RPT-CORE-2-069](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-069)] [[E-ACC-RPT-CORE-2-070](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-070)].
- The dimension balance report loads a default finance book and does not use it [[E-ACC-RPT-CORE-2-080](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-080)].
- Financial Ratios counts group and child accounts of cost of goods sold type together [[E-ACC-RPT-CORE-2-095](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-095)].
- A General Ledger consolidated row made of one entry is not netted [[E-ACC-RPT-CORE-2-137](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-137)].
- The snapshot Profit and Loss rows have no dimension field for grouping [[E-ACC-RPT-CORE-2-164](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-164)].
- Growth after a negative previous value shows 0 [[E-ACC-RPT-CORE-2-161](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-161)].
- Voucher-wise Balance compares with no tolerance [[E-ACC-RPT-CORE-2-217](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-217)], as does the ledger comparison [[E-ACC-RPT-CORE-2-107](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-107)].
- Party Trial Balance ignores the opening check setting and GL Entry record conditions [[E-ACC-RPT-CORE-2-210](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-210)].
- Trial Balance openings without a period closing include opening entries of any date [[E-ACC-RPT-CORE-2-190](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-190)].
- Trial Balance clamps dates to the fiscal year after checking their order, and does not check again [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)].
- The General Ledger converts whenever a presentation currency is filled in, which the column step always does [[E-ACC-RPT-CORE-2-122](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-122)].
- Returns and note journals dated before the from date are treated differently in the party summary [[E-ACC-RPT-CORE-2-051](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-051)] [[E-ACC-RPT-CORE-2-053](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-053)].
- Share Balance and Share Ledger select transfers differently for company shareholders [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)] [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)].

### Performance

- The General Ledger reads all earlier history when an opening balance is needed [[E-ACC-RPT-CORE-2-128](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-128)].
- The party ledger summary has no lower date limit [[E-ACC-RPT-CORE-2-050](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-050)].
- Financial Ratios accumulates balance sheet data from the start of the books [[E-ACC-RPT-CORE-2-092](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-092)].

## Open questions

- Whether the deferred report query really yields the posted marker on database rows was inferred from tests [[E-ACC-RPT-CORE-2-073](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-073)].
- The closing balance effect of a passed start date on the ratios was not run [[E-ACC-RPT-CORE-2-088](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-088)].
- The effect of the lasting column type change in Financial Ratios on later cells was not run [[E-ACC-RPT-CORE-2-015](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-015)].
- The no-filter default of the deferred report passes a fiscal year lookup result as a record name; not run [[E-ACC-RPT-CORE-2-061](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-061)].
- The query for a ratio account type with no accounts was not run [[E-ACC-RPT-CORE-2-099](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-099)].
- The effect of grouping by dimension on the snapshot Profit and Loss was not run [[E-ACC-RPT-CORE-2-164](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-164)].
- Behaviour was established by reading; none of the reports or their tests were run.
- The shared financial statement screen and data code belongs mainly to another package and is only summarised here [[E-ACC-RPT-CORE-2-028](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-028)] [[E-ACC-RPT-CORE-2-157](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-157)].
- Trial Balance (Simple) has no rule. It selects a finance book without grouping by it, so entries of different books are added together. How account restrictions reach its rows was not read.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-acc-rpt-core-2-1/) | E-ACC-RPT-CORE-2-001 to E-ACC-RPT-CORE-2-123 |
| [Part 2](/kb/rules/e-acc-rpt-core-2-2/) | E-ACC-RPT-CORE-2-124 to E-ACC-RPT-CORE-2-220 |
