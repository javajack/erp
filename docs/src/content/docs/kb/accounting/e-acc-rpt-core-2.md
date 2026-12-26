---
title: "Financial statements, ledgers and receivable or payable reports (part 2)"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 11
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (5,688 lines of logic in 31 files). **216 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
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

Shared behaviour of the filter screens: dimension filters are added by a common browser helper [[E-ACC-RPT-CORE-2-001](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-001)], multi-select choices are looked up with a bounded result count [[E-ACC-RPT-CORE-2-002](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-002)], and presentation currency choices come from the loaded currency records [[E-ACC-RPT-CORE-2-003](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-003)].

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

- Cancelled ledger entries are left out. The General Ledger can include them on request [[E-ACC-RPT-CORE-2-131](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-131)] [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)].
- Delinked Payment Ledger entries are left out [[E-ACC-RPT-CORE-2-106](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-106)] [[E-ACC-RPT-CORE-2-150](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-150)].
- Reports that read invoices, journals and share transfers generally require submitted documents [[E-ACC-RPT-CORE-2-056](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-056)] [[E-ACC-RPT-CORE-2-058](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-058)] [[E-ACC-RPT-CORE-2-068](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-068)] [[E-ACC-RPT-CORE-2-175](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-175)] [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)]. The sales person filter of the party ledger summary does not check invoice status [[E-ACC-RPT-CORE-2-054](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-054)].
- Opening entries are treated differently from report to report; see Calculations.

## Main flows

### Party ledger summary (customer and supplier)

1. Both reports run one class with a party type and the matching naming setting [[E-ACC-RPT-CORE-2-048](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-048)].
2. Filters are validated [[E-ACC-RPT-CORE-2-050](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-050)] and tree filters are widened to descendants [[E-ACC-RPT-CORE-2-009](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-009)] [[E-ACC-RPT-CORE-2-051](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-051)].
3. Parties are selected from the party master, under the user's record access [[E-ACC-RPT-CORE-2-052](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-052)] [[E-ACC-RPT-CORE-2-053](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-053)] [[E-ACC-RPT-CORE-2-054](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-054)]. With no party the report is empty [[E-ACC-RPT-CORE-2-049](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-049)].
4. Ledger entries up to the to date are read [[E-ACC-RPT-CORE-2-055](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-055)] [[E-ACC-RPT-CORE-2-057](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-057)]; system note journals can be excluded [[E-ACC-RPT-CORE-2-056](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-056)].
5. Return invoices are collected [[E-ACC-RPT-CORE-2-058](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-058)] and adjustment amounts are worked out [[E-ACC-RPT-CORE-2-062](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-062)] [[E-ACC-RPT-CORE-2-063](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-063)].
6. Amounts are split into opening, invoiced, paid, return and closing [[E-ACC-RPT-CORE-2-059](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-059)] [[E-ACC-RPT-CORE-2-060](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-060)].
7. Rows and columns are built [[E-ACC-RPT-CORE-2-061](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-061)] [[E-ACC-RPT-CORE-2-064](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-064)].

### General Ledger

1. Nothing is returned without filters; accounts and parties are prepared [[E-ACC-RPT-CORE-2-112](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-112)].
2. Filters are validated [[E-ACC-RPT-CORE-2-113](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-113)] [[E-ACC-RPT-CORE-2-114](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-114)] [[E-ACC-RPT-CORE-2-115](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-115)] [[E-ACC-RPT-CORE-2-116](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-116)].
3. The account and presentation currencies are fixed [[E-ACC-RPT-CORE-2-117](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-117)] [[E-ACC-RPT-CORE-2-118](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-118)] [[E-ACC-RPT-CORE-2-119](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-119)] [[E-ACC-RPT-CORE-2-141](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-141)].
4. Entries are read with the report conditions [[E-ACC-RPT-CORE-2-120](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-120)] [[E-ACC-RPT-CORE-2-121](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-121)] [[E-ACC-RPT-CORE-2-125](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-125)] to [[E-ACC-RPT-CORE-2-131](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-131)], in the chosen order [[E-ACC-RPT-CORE-2-122](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-122)].
5. Party names are filled, amounts converted [[E-ACC-RPT-CORE-2-123](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-123)] [[E-ACC-RPT-CORE-2-124](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-124)] and supplier invoice numbers added [[E-ACC-RPT-CORE-2-132](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-132)].
6. Entries are grouped, classified and totalled [[E-ACC-RPT-CORE-2-134](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-134)] [[E-ACC-RPT-CORE-2-136](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-136)] [[E-ACC-RPT-CORE-2-137](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-137)] [[E-ACC-RPT-CORE-2-138](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-138)].
7. Rows are laid out with running balances [[E-ACC-RPT-CORE-2-133](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-133)] [[E-ACC-RPT-CORE-2-135](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-135)] [[E-ACC-RPT-CORE-2-139](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-139)] [[E-ACC-RPT-CORE-2-140](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-140)] and columns [[E-ACC-RPT-CORE-2-142](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-142)].

The snapshot variant reads a synchronised analytical copy of GL Entry and otherwise follows the same steps [[E-ACC-RPT-CORE-2-143](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-143)] [[E-ACC-RPT-CORE-2-144](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-144)] [[E-ACC-RPT-CORE-2-145](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-145)] [[E-ACC-RPT-CORE-2-146](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-146)] [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)].

### Payment Ledger

1. Check the dates [[E-ACC-RPT-CORE-2-147](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-147)].
2. Filter the entries and apply party restrictions [[E-ACC-RPT-CORE-2-148](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-148)] [[E-ACC-RPT-CORE-2-149](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-149)] [[E-ACC-RPT-CORE-2-150](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-150)].
3. Group into increases and decreases and add an outstanding row per group [[E-ACC-RPT-CORE-2-151](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-151)] [[E-ACC-RPT-CORE-2-152](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-152)].

### General and Payment Ledger Comparison

1. Check the dates and set the order of work [[E-ACC-RPT-CORE-2-103](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-103)].
2. Choose the receivable and payable account sets [[E-ACC-RPT-CORE-2-104](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-104)].
3. Sum both ledgers by the same identity [[E-ACC-RPT-CORE-2-020](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-020)] [[E-ACC-RPT-CORE-2-105](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-105)] [[E-ACC-RPT-CORE-2-106](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-106)].
4. Move reconciled payments to the unallocated identity [[E-ACC-RPT-CORE-2-107](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-107)].
5. Report identities that differ [[E-ACC-RPT-CORE-2-108](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-108)], hide parties the user may not see [[E-ACC-RPT-CORE-2-109](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-109)] and add currencies [[E-ACC-RPT-CORE-2-110](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-110)] [[E-ACC-RPT-CORE-2-111](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-111)].

### Deferred Revenue and Expense

1. Set defaults and periods [[E-ACC-RPT-CORE-2-065](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-065)] [[E-ACC-RPT-CORE-2-066](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-066)] [[E-ACC-RPT-CORE-2-067](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-067)].
2. Read deferred invoice lines and their postings [[E-ACC-RPT-CORE-2-068](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-068)] [[E-ACC-RPT-CORE-2-069](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-069)] [[E-ACC-RPT-CORE-2-070](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-070)] [[E-ACC-RPT-CORE-2-071](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-071)].
3. Optionally simulate future postings [[E-ACC-RPT-CORE-2-073](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-073)] to [[E-ACC-RPT-CORE-2-077](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-077)].
4. Total by line, invoice and report [[E-ACC-RPT-CORE-2-072](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-072)] [[E-ACC-RPT-CORE-2-078](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-078)] [[E-ACC-RPT-CORE-2-079](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-079)] and lay out rows, columns and chart [[E-ACC-RPT-CORE-2-080](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-080)] [[E-ACC-RPT-CORE-2-081](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-081)].

### Trial Balance

1. Check company permission, then dates [[E-ACC-RPT-CORE-2-179](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-179)] [[E-ACC-RPT-CORE-2-180](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-180)] [[E-ACC-RPT-CORE-2-182](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-182)].
2. Read accounts and period entries [[E-ACC-RPT-CORE-2-183](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-183)] [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)].
3. Compute opening balances [[E-ACC-RPT-CORE-2-185](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-185)] to [[E-ACC-RPT-CORE-2-191](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-191)].
4. Compute account amounts, net, roll up and lay out [[E-ACC-RPT-CORE-2-192](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-192)] to [[E-ACC-RPT-CORE-2-197](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-197)].

The snapshot variant is in [[E-ACC-RPT-CORE-2-198](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-198)] to [[E-ACC-RPT-CORE-2-203](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-203)].

### Other reports

- Profit and Loss: a template is handed to the report engine; otherwise periods, income, expense, net profit, summary, chart and views are built [[E-ACC-RPT-CORE-2-154](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-154)] to [[E-ACC-RPT-CORE-2-160](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-160)]. The snapshot variant is in [[E-ACC-RPT-CORE-2-161](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-161)] [[E-ACC-RPT-CORE-2-162](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-162)] [[E-ACC-RPT-CORE-2-163](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-163)].
- Profitability Analysis: validate [[E-ACC-RPT-CORE-2-164](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-164)], choose rows [[E-ACC-RPT-CORE-2-165](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-165)] [[E-ACC-RPT-CORE-2-166](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-166)], read entries [[E-ACC-RPT-CORE-2-167](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-167)] [[E-ACC-RPT-CORE-2-168](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-168)] [[E-ACC-RPT-CORE-2-169](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-169)], compute and roll up [[E-ACC-RPT-CORE-2-170](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-170)] [[E-ACC-RPT-CORE-2-171](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-171)] [[E-ACC-RPT-CORE-2-172](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-172)].
- Dimension-wise balance: validate [[E-ACC-RPT-CORE-2-082](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-082)], build columns [[E-ACC-RPT-CORE-2-083](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-083)], read and add up [[E-ACC-RPT-CORE-2-084](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-084)] to [[E-ACC-RPT-CORE-2-087](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-087)], drop empty rows [[E-ACC-RPT-CORE-2-088](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-088)] [[E-ACC-RPT-CORE-2-089](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-089)].
- Financial Ratios: set periods [[E-ACC-RPT-CORE-2-090](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-090)], read balances [[E-ACC-RPT-CORE-2-091](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-091)], choose accounts [[E-ACC-RPT-CORE-2-092](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-092)] to [[E-ACC-RPT-CORE-2-094](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-094)], derive figures [[E-ACC-RPT-CORE-2-095](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-095)] [[E-ACC-RPT-CORE-2-096](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-096)], compute ratios [[E-ACC-RPT-CORE-2-097](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-097)] to [[E-ACC-RPT-CORE-2-102](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-102)].
- Party Trial Balance: checks [[E-ACC-RPT-CORE-2-204](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-204)], parties [[E-ACC-RPT-CORE-2-205](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-205)], opening and movement [[E-ACC-RPT-CORE-2-208](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-208)] [[E-ACC-RPT-CORE-2-209](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-209)], rows [[E-ACC-RPT-CORE-2-206](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-206)] [[E-ACC-RPT-CORE-2-207](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-207)].
- Share Balance and Share Ledger: [[E-ACC-RPT-CORE-2-173](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-173)] to [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)].
- Voucher-wise Balance: [[E-ACC-RPT-CORE-2-214](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-214)] [[E-ACC-RPT-CORE-2-215](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-215)] [[E-ACC-RPT-CORE-2-216](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-216)].

## Calculations

### Opening balances and opening entries

| Report | What forms the opening | Rules |
| --- | --- | --- |
| Party ledger summary | entries before the from date or flagged opening, from ledger entries up to the to date | [[E-ACC-RPT-CORE-2-055](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-055)] [[E-ACC-RPT-CORE-2-059](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-059)] |
| General Ledger | entries before the from date; flagged opening entries too, unless opening entries are shown or opening calculation is disabled | [[E-ACC-RPT-CORE-2-129](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-129)] [[E-ACC-RPT-CORE-2-136](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-136)] |
| Trial Balance | latest earlier period closing balances plus any gap, or all earlier entries; flagged opening entries unless the ignore setting is on | [[E-ACC-RPT-CORE-2-186](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-186)] [[E-ACC-RPT-CORE-2-188](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-188)] [[E-ACC-RPT-CORE-2-189](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-189)] |
| Party Trial Balance | entries before the from date, or flagged opening up to the to date | [[E-ACC-RPT-CORE-2-208](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-208)] |
| Dimension-wise balance | no opening; only the date range, opening entries not treated separately | [[E-ACC-RPT-CORE-2-085](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-085)] |
| Profitability Analysis | opening entries are skipped | [[E-ACC-RPT-CORE-2-170](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-170)] |

### Netting

- Trial Balance places the difference of a debit and credit pair on the larger side for opening and closing, not for period movement [[E-ACC-RPT-CORE-2-192](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-192)] [[E-ACC-RPT-CORE-2-193](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-193)]; group accounts are netted again after roll-up [[E-ACC-RPT-CORE-2-194](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-194)].
- Party Trial Balance nets opening and closing but not movement [[E-ACC-RPT-CORE-2-206](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-206)] [[E-ACC-RPT-CORE-2-208](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-208)] [[E-ACC-RPT-CORE-2-209](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-209)] [[E-ACC-RPT-CORE-2-211](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-211)].
- General Ledger nets only in the cases of [[E-ACC-RPT-CORE-2-138](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-138)]; a consolidated row made of one entry is never netted.

### General Ledger figures

- Accumulators start at zero, with transaction currency amounts empty [[E-ACC-RPT-CORE-2-029](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-029)].
- Group and overall figures follow [[E-ACC-RPT-CORE-2-134](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-134)] [[E-ACC-RPT-CORE-2-136](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-136)]; consolidation merges rows as in [[E-ACC-RPT-CORE-2-137](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-137)].
- The running balance restarts at rows without a posting date [[E-ACC-RPT-CORE-2-140](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-140)].
- Conversion to a presentation currency either swaps in account currency amounts or divides by the rate at the to date [[E-ACC-RPT-CORE-2-124](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-124)].

### Party ledger summary figures

- Signed amount is debit less credit for customers and the reverse for suppliers [[E-ACC-RPT-CORE-2-059](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-059)].
- Invoiced, paid and return amounts depend on whether the voucher or its against voucher is a return [[E-ACC-RPT-CORE-2-060](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-060)].
- Adjustments are attributed to parties only in the cases of [[E-ACC-RPT-CORE-2-063](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-063)], and are taken off the paid amount [[E-ACC-RPT-CORE-2-061](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-061)].

### Deferred figures

- Booked amounts are debit less credit, so deferred expense shows as negative [[E-ACC-RPT-CORE-2-072](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-072)].
- Estimates are by months [[E-ACC-RPT-CORE-2-074](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-074)] or by days [[E-ACC-RPT-CORE-2-075](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-075)], per the setting [[E-ACC-RPT-CORE-2-073](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-073)]. The cap to the unbooked remainder does not limit purchase lines.
- Forecast postings start after the last booked date [[E-ACC-RPT-CORE-2-076](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-076)] and are marked as not posted [[E-ACC-RPT-CORE-2-077](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-077)].

### Profit and Loss and profitability

- Net profit is income less expense per period, each rounded to 3 decimals first [[E-ACC-RPT-CORE-2-156](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-156)]. Summary cards, chart, growth and margin views are in [[E-ACC-RPT-CORE-2-157](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-157)] to [[E-ACC-RPT-CORE-2-160](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-160)].
- Profitability gross result is income less expense [[E-ACC-RPT-CORE-2-170](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-170)], rolled into parents [[E-ACC-RPT-CORE-2-171](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-171)], with rounding and zero cutoff in [[E-ACC-RPT-CORE-2-172](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-172)].

### Trial balance and dimension figures

- Six amounts per account are rolled up [[E-ACC-RPT-CORE-2-044](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-044)] [[E-ACC-RPT-CORE-2-194](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-194)]; the total row is in [[E-ACC-RPT-CORE-2-197](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-197)] and zero detection in [[E-ACC-RPT-CORE-2-195](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-195)].
- Reporting currency translation of openings and entries applies only when a caller asks for it [[E-ACC-RPT-CORE-2-187](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-187)] [[E-ACC-RPT-CORE-2-192](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-192)].
- Dimension balance uses debit less credit per dimension, rounded to 3 decimals [[E-ACC-RPT-CORE-2-086](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-086)] [[E-ACC-RPT-CORE-2-087](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-087)] [[E-ACC-RPT-CORE-2-088](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-088)].

### Ratios

| Ratio | Basis | Rule |
| --- | --- | --- |
| Current, quick | current or quick assets over current liabilities | [[E-ACC-RPT-CORE-2-097](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-097)] |
| Debt equity, gross profit, net profit, return on assets, return on equity | plain quotients from profit, net sales, assets, liabilities | [[E-ACC-RPT-CORE-2-098](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-098)] |
| Fixed asset, debtor, creditor, inventory turnover | sales, expense or cost over fixed assets or average balances | [[E-ACC-RPT-CORE-2-101](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-101)] |

Account groups come from typed account groups with a category and type fallback [[E-ACC-RPT-CORE-2-017](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-017)] [[E-ACC-RPT-CORE-2-018](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-018)] [[E-ACC-RPT-CORE-2-092](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-092)] [[E-ACC-RPT-CORE-2-093](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-093)] [[E-ACC-RPT-CORE-2-094](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-094)]. Figures per period are in [[E-ACC-RPT-CORE-2-095](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-095)] [[E-ACC-RPT-CORE-2-096](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-096)], average balances in [[E-ACC-RPT-CORE-2-099](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-099)] [[E-ACC-RPT-CORE-2-100](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-100)] and the division rule in [[E-ACC-RPT-CORE-2-102](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-102)].

### Shares

Holdings are share number ranges received less ranges sent [[E-ACC-RPT-CORE-2-174](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-174)] [[E-ACC-RPT-CORE-2-175](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-175)] [[E-ACC-RPT-CORE-2-176](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-176)]. A block is valued at the rate of the latest receipt covering it [[E-ACC-RPT-CORE-2-177](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-177)], and rows per share type show an average rate [[E-ACC-RPT-CORE-2-173](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-173)].

### Ledger comparison

Balances are summed on an eight-part identity [[E-ACC-RPT-CORE-2-020](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-020)] [[E-ACC-RPT-CORE-2-105](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-105)] [[E-ACC-RPT-CORE-2-106](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-106)] [[E-ACC-RPT-CORE-2-107](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-107)]. Amounts must match exactly [[E-ACC-RPT-CORE-2-108](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-108)].

## Ledger postings

| Report group | Debit | Credit | Effect |
| --- | --- | --- | --- |
| All reports of this package | none | none | Read only; nothing is posted or reversed |

Simulated postings in the deferred report exist only in the report result [[E-ACC-RPT-CORE-2-076](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-076)] [[E-ACC-RPT-CORE-2-077](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-077)].

## Validations by document

The package has no documents, so validations are listed by report.

| Report | Refused or adjusted when | Rules |
| --- | --- | --- |
| Party ledger summary | company missing; to date before from date | [[E-ACC-RPT-CORE-2-050](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-050)] |
| Dimension-wise balance | fiscal year missing or unknown; from date after to date; dates outside the year are replaced with a message | [[E-ACC-RPT-CORE-2-082](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-082)] [[E-ACC-RPT-CORE-2-086](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-086)] |
| General and Payment Ledger Comparison | start date after end date | [[E-ACC-RPT-CORE-2-103](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-103)] |
| General Ledger | account currency printing without an account; company or dates missing; unknown account or party; bad date range; incompatible grouping | [[E-ACC-RPT-CORE-2-113](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-113)] [[E-ACC-RPT-CORE-2-114](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-114)] [[E-ACC-RPT-CORE-2-115](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-115)] [[E-ACC-RPT-CORE-2-116](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-116)] |
| General Ledger | finance book conflicting with the company default; company currency display with another presentation currency | [[E-ACC-RPT-CORE-2-130](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-130)] [[E-ACC-RPT-CORE-2-141](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-141)] [[E-ACC-RPT-CORE-2-181](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-181)] |
| General Ledger snapshot | no synchronised copy | [[E-ACC-RPT-CORE-2-143](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-143)] |
| Payment Ledger | start date after end date | [[E-ACC-RPT-CORE-2-147](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-147)] |
| Profit and Loss snapshot | no synchronised copy; finance book conflict | [[E-ACC-RPT-CORE-2-161](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-161)] [[E-ACC-RPT-CORE-2-163](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-163)] |
| Profitability Analysis | accounting dimension not chosen; no company read permission; finance book conflict | [[E-ACC-RPT-CORE-2-164](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-164)] [[E-ACC-RPT-CORE-2-166](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-166)] [[E-ACC-RPT-CORE-2-169](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-169)] |
| Share Balance, Share Ledger | date missing | [[E-ACC-RPT-CORE-2-173](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-173)] [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)] |
| Trial Balance | no company permission; fiscal year or date problems; finance book conflict; no synchronised copy for the snapshot | [[E-ACC-RPT-CORE-2-180](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-180)] [[E-ACC-RPT-CORE-2-182](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-182)] [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)] [[E-ACC-RPT-CORE-2-190](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-190)] [[E-ACC-RPT-CORE-2-198](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-198)] [[E-ACC-RPT-CORE-2-203](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-203)] |
| Trial Balance for Party | party without party type (browser); finance book conflict | [[E-ACC-RPT-CORE-2-046](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-046)] [[E-ACC-RPT-CORE-2-210](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-210)] |
| Voucher-wise Balance | company missing or not permitted; bad date range | [[E-ACC-RPT-CORE-2-214](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-214)] |

### Permissions

| Report | Restriction | Rules |
| --- | --- | --- |
| Party ledger summary | only parties the user may access | [[E-ACC-RPT-CORE-2-052](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-052)] |
| General Ledger | record conditions on GL Entry | [[E-ACC-RPT-CORE-2-131](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-131)] |
| Payment Ledger | user permissions on parties and record conditions | [[E-ACC-RPT-CORE-2-149](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-149)] [[E-ACC-RPT-CORE-2-150](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-150)] |
| Ledger comparison | only parties the user may read and list | [[E-ACC-RPT-CORE-2-109](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-109)] |
| Deferred report | record conditions on the invoice type | [[E-ACC-RPT-CORE-2-068](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-068)] |
| Trial Balance | company permission; record conditions on entries and openings | [[E-ACC-RPT-CORE-2-180](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-180)] [[E-ACC-RPT-CORE-2-184](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-184)] [[E-ACC-RPT-CORE-2-191](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-191)] |
| Party Trial Balance | only listable parties and company master restrictions | [[E-ACC-RPT-CORE-2-205](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-205)] |
| Profitability Analysis | listable rows; company read check for other dimensions only; record conditions on GL Entry | [[E-ACC-RPT-CORE-2-165](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-165)] [[E-ACC-RPT-CORE-2-166](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-166)] [[E-ACC-RPT-CORE-2-168](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-168)] |
| Trial Balance (Simple) | roles Accounts User, Accounts Manager, Auditor; its test expects rows of permitted accounts only | no rule |
| Voucher-wise Balance | company permission only; no record conditions | [[E-ACC-RPT-CORE-2-214](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-214)] [[E-ACC-RPT-CORE-2-215](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-215)] |

## Configuration switches

| Setting | Effect | Rules |
| --- | --- | --- |
| Accounts Settings `book_deferred_entries_based_on` | estimate by months or by days | [[E-ACC-RPT-CORE-2-066](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-066)] [[E-ACC-RPT-CORE-2-073](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-073)] |
| Accounts Settings `general_ledger_remarks_length` | cuts remarks text | [[E-ACC-RPT-CORE-2-121](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-121)] |
| Accounts Settings `ignore_is_opening_check_for_reporting` | changes how flagged opening entries are limited by date and counted | [[E-ACC-RPT-CORE-2-129](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-129)] [[E-ACC-RPT-CORE-2-146](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-146)] [[E-ACC-RPT-CORE-2-183](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-183)] [[E-ACC-RPT-CORE-2-188](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-188)] [[E-ACC-RPT-CORE-2-192](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-192)] [[E-ACC-RPT-CORE-2-200](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-200)] |
| Accounts Settings `ignore_account_closing_balance` | openings ignore period closing balances | [[E-ACC-RPT-CORE-2-186](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-186)] [[E-ACC-RPT-CORE-2-201](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-201)] |
| Accounts Settings `enable_immutable_ledger` | consolidated rows are also split by creation time | [[E-ACC-RPT-CORE-2-137](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-137)] |
| `disable_include_dimensions` | dimensions unticked by default in the General Ledger | [[E-ACC-RPT-CORE-2-025](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-025)] |
| Selling Settings `cust_master_name`, Buying Settings `supp_master_name` | party name column | [[E-ACC-RPT-CORE-2-048](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-048)] [[E-ACC-RPT-CORE-2-064](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-064)] [[E-ACC-RPT-CORE-2-142](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-142)] [[E-ACC-RPT-CORE-2-213](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-213)] |
| System default `link_field_results_limit` | number of choices in multi-select filters | [[E-ACC-RPT-CORE-2-002](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-002)] |
| System Settings `float_precision` | rounding of ratios and averages | [[E-ACC-RPT-CORE-2-097](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-097)] [[E-ACC-RPT-CORE-2-099](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-099)] |
| `apply_strict_user_permissions` | whether entries with no party pass the party restriction | [[E-ACC-RPT-CORE-2-149](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-149)] |
| Company default finance book | which entries are included with default book entries | [[E-ACC-RPT-CORE-2-130](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-130)] [[E-ACC-RPT-CORE-2-163](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-163)] [[E-ACC-RPT-CORE-2-169](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-169)] [[E-ACC-RPT-CORE-2-190](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-190)] [[E-ACC-RPT-CORE-2-210](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-210)] |

### Screen filters and their defaults

| Report | Rules |
| --- | --- |
| Customer Ledger Summary | [[E-ACC-RPT-CORE-2-004](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-004)] [[E-ACC-RPT-CORE-2-005](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-005)] [[E-ACC-RPT-CORE-2-006](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-006)] |
| Supplier Ledger Summary | [[E-ACC-RPT-CORE-2-007](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-007)] [[E-ACC-RPT-CORE-2-008](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-008)] |
| Deferred Revenue and Expense | [[E-ACC-RPT-CORE-2-010](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-010)] [[E-ACC-RPT-CORE-2-011](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-011)] |
| Dimension-wise balance | [[E-ACC-RPT-CORE-2-012](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-012)] [[E-ACC-RPT-CORE-2-013](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-013)] [[E-ACC-RPT-CORE-2-014](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-014)] |
| Financial Ratios | [[E-ACC-RPT-CORE-2-015](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-015)] [[E-ACC-RPT-CORE-2-016](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-016)] |
| Ledger comparison | [[E-ACC-RPT-CORE-2-019](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-019)] |
| General Ledger | [[E-ACC-RPT-CORE-2-021](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-021)] to [[E-ACC-RPT-CORE-2-028](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-028)] |
| Payment Ledger | [[E-ACC-RPT-CORE-2-030](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-030)] [[E-ACC-RPT-CORE-2-031](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-031)] |
| Profit and Loss | [[E-ACC-RPT-CORE-2-032](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-032)] [[E-ACC-RPT-CORE-2-033](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-033)] [[E-ACC-RPT-CORE-2-034](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-034)] |
| Profitability Analysis | [[E-ACC-RPT-CORE-2-035](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-035)] [[E-ACC-RPT-CORE-2-036](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-036)] [[E-ACC-RPT-CORE-2-037](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-037)] |
| Share Balance, Share Ledger | [[E-ACC-RPT-CORE-2-039](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-039)] [[E-ACC-RPT-CORE-2-040](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-040)] |
| Trial Balance | [[E-ACC-RPT-CORE-2-041](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-041)] [[E-ACC-RPT-CORE-2-042](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-042)] [[E-ACC-RPT-CORE-2-043](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-043)] |
| Trial Balance for Party | [[E-ACC-RPT-CORE-2-045](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-045)] [[E-ACC-RPT-CORE-2-046](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-046)] |
| Voucher-wise Balance | [[E-ACC-RPT-CORE-2-047](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-047)] |

## Scheduled and background work

No scheduled job or document event in the rules of this package runs any of these reports.

## Callable methods

| Method | Purpose | Rules |
| --- | --- | --- |
| `execute_snapshot_report` of General Ledger | run from the synchronised copy, falling back to live for restricted users | [[E-ACC-RPT-CORE-2-143](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-143)] |
| `execute_snapshot_report` of Profit and Loss | same, also live when a template is chosen | [[E-ACC-RPT-CORE-2-161](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-161)] |
| `execute_snapshot_report` of Trial Balance | same | [[E-ACC-RPT-CORE-2-198](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-198)] |
| `get_dimensions_for_user` (outside the package) | dimension list for filters | [[E-ACC-RPT-CORE-2-001](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-001)] [[E-ACC-RPT-CORE-2-013](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-013)] [[E-ACC-RPT-CORE-2-034](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-034)] |
| `get_link_options` (outside the package) | choices for multi-select filters | [[E-ACC-RPT-CORE-2-002](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-002)] |

The Process Statement Of Accounts document calls the General Ledger entry point [[E-ACC-RPT-CORE-2-112](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-112)].

## India-specific behaviour

None of the rules in this package is specific to India.

## Reports

| Report | Question answered | Filters | Columns | How figures are computed |
| --- | --- | --- | --- | --- |
| Customer Ledger Summary | what each customer owed, was billed, paid and returned | [[E-ACC-RPT-CORE-2-004](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-004)] [[E-ACC-RPT-CORE-2-005](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-005)] [[E-ACC-RPT-CORE-2-053](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-053)] [[E-ACC-RPT-CORE-2-054](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-054)] | [[E-ACC-RPT-CORE-2-064](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-064)] | [[E-ACC-RPT-CORE-2-055](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-055)] to [[E-ACC-RPT-CORE-2-063](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-063)] |
| Supplier Ledger Summary | the same for suppliers | [[E-ACC-RPT-CORE-2-007](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-007)] [[E-ACC-RPT-CORE-2-053](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-053)] | [[E-ACC-RPT-CORE-2-064](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-064)] | [[E-ACC-RPT-CORE-2-055](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-055)] to [[E-ACC-RPT-CORE-2-063](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-063)] |
| Deferred Revenue and Expense | how much deferred revenue or expense falls in each period | [[E-ACC-RPT-CORE-2-010](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-010)] [[E-ACC-RPT-CORE-2-011](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-011)] | [[E-ACC-RPT-CORE-2-081](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-081)] | [[E-ACC-RPT-CORE-2-068](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-068)] to [[E-ACC-RPT-CORE-2-080](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-080)] |
| Dimension-wise Accounts Balance Report | account movement split by a dimension | [[E-ACC-RPT-CORE-2-012](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-012)] [[E-ACC-RPT-CORE-2-013](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-013)] | [[E-ACC-RPT-CORE-2-083](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-083)] | [[E-ACC-RPT-CORE-2-084](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-084)] to [[E-ACC-RPT-CORE-2-089](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-089)] |
| Financial Ratios | liquidity, solvency and turnover by year | [[E-ACC-RPT-CORE-2-015](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-015)] | [[E-ACC-RPT-CORE-2-090](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-090)] | [[E-ACC-RPT-CORE-2-091](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-091)] to [[E-ACC-RPT-CORE-2-102](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-102)] |
| General and Payment Ledger Comparison | where the two ledgers disagree | [[E-ACC-RPT-CORE-2-019](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-019)] | [[E-ACC-RPT-CORE-2-111](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-111)] | [[E-ACC-RPT-CORE-2-103](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-103)] to [[E-ACC-RPT-CORE-2-110](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-110)] |
| General Ledger | entries with opening, total and closing | [[E-ACC-RPT-CORE-2-021](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-021)] to [[E-ACC-RPT-CORE-2-028](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-028)] | [[E-ACC-RPT-CORE-2-142](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-142)] | [[E-ACC-RPT-CORE-2-120](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-120)] to [[E-ACC-RPT-CORE-2-141](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-141)] |
| Payment Ledger | movements and outstanding per invoice or party | [[E-ACC-RPT-CORE-2-030](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-030)] [[E-ACC-RPT-CORE-2-148](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-148)] | [[E-ACC-RPT-CORE-2-153](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-153)] | [[E-ACC-RPT-CORE-2-151](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-151)] [[E-ACC-RPT-CORE-2-152](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-152)] |
| Profit and Loss Statement | income, expense and net profit per period | [[E-ACC-RPT-CORE-2-032](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-032)] [[E-ACC-RPT-CORE-2-033](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-033)] | built by shared statement code [[E-ACC-RPT-CORE-2-155](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-155)] | [[E-ACC-RPT-CORE-2-155](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-155)] to [[E-ACC-RPT-CORE-2-160](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-160)] |
| Profitability Analysis | income, expense and gross result by cost centre, project or dimension | [[E-ACC-RPT-CORE-2-035](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-035)] | [[E-ACC-RPT-CORE-2-172](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-172)] | [[E-ACC-RPT-CORE-2-168](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-168)] to [[E-ACC-RPT-CORE-2-171](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-171)] |
| Share Balance | holdings of a shareholder on a date | [[E-ACC-RPT-CORE-2-039](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-039)] | share blocks and per type totals [[E-ACC-RPT-CORE-2-173](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-173)] [[E-ACC-RPT-CORE-2-177](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-177)] | [[E-ACC-RPT-CORE-2-174](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-174)] to [[E-ACC-RPT-CORE-2-177](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-177)] |
| Share Ledger | transfers of a shareholder up to a date | [[E-ACC-RPT-CORE-2-040](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-040)] | transfer list [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)] | [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)] |
| Trial Balance | opening, movement and closing by account | [[E-ACC-RPT-CORE-2-041](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-041)] [[E-ACC-RPT-CORE-2-042](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-042)] | built after [[E-ACC-RPT-CORE-2-183](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-183)], rows in [[E-ACC-RPT-CORE-2-195](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-195)] | [[E-ACC-RPT-CORE-2-185](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-185)] to [[E-ACC-RPT-CORE-2-197](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-197)] |
| Trial Balance for Party | the same by party | [[E-ACC-RPT-CORE-2-045](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-045)] | [[E-ACC-RPT-CORE-2-212](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-212)] | [[E-ACC-RPT-CORE-2-206](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-206)] to [[E-ACC-RPT-CORE-2-211](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-211)] |
| Trial Balance (Simple) | daily debit and credit per account | company (mandatory) | fiscal year, company, date, account, debit, credit, finance book, total row | non-cancelled entries summed per fiscal year, company, date and account; no opening or closing |
| Voucher-wise Balance | vouchers whose debit and credit differ | [[E-ACC-RPT-CORE-2-047](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-047)] [[E-ACC-RPT-CORE-2-216](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-216)] | [[E-ACC-RPT-CORE-2-216](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-216)] | [[E-ACC-RPT-CORE-2-215](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-215)] |

Drill-down from Profitability Analysis opens Profit and Loss [[E-ACC-RPT-CORE-2-037](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-037)]. Heading rows of the ratio report are formatted in the browser [[E-ACC-RPT-CORE-2-016](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-016)].

## Porting notes

### Framework assumptions

- Record-level access conditions and user permissions are supplied by the framework and applied unevenly; see the permissions table. Decide a single policy deliberately.
- Tree records carry range numbers used to expand a node to its descendants [[E-ACC-RPT-CORE-2-051](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-051)] [[E-ACC-RPT-CORE-2-126](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-126)] [[E-ACC-RPT-CORE-2-163](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-163)].
- Snapshot reports assume a synchronised analytical copy of GL Entry and fall back to the live report for restricted users [[E-ACC-RPT-CORE-2-143](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-143)] [[E-ACC-RPT-CORE-2-161](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-161)] [[E-ACC-RPT-CORE-2-198](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-198)].
- Dimension filters arrive asynchronously in the browser, so their position and order can vary [[E-ACC-RPT-CORE-2-001](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-001)] [[E-ACC-RPT-CORE-2-013](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-013)].

### Ordering and determinism

- Sets drive the order of descendant values [[E-ACC-RPT-CORE-2-051](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-051)], adjustment columns [[E-ACC-RPT-CORE-2-064](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-064)] and deferred invoices [[E-ACC-RPT-CORE-2-069](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-069)].
- Payment Ledger rows have no query ordering [[E-ACC-RPT-CORE-2-150](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-150)].
- The General Ledger picks an unordered entry, cancelled ones included, to find a party currency [[E-ACC-RPT-CORE-2-118](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-118)].

### Fragile areas and likely defects

- Deferred expense lines: booked totals are negative, so the remainder cap never applies [[E-ACC-RPT-CORE-2-074](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-074)] [[E-ACC-RPT-CORE-2-075](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-075)].
- The dimension balance report loads a default finance book and does not use it [[E-ACC-RPT-CORE-2-085](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-085)].
- Financial Ratios counts group and child accounts of cost of goods sold type together [[E-ACC-RPT-CORE-2-096](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-096)].
- A General Ledger consolidated row made of one entry is not netted [[E-ACC-RPT-CORE-2-138](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-138)].
- The snapshot Profit and Loss rows have no dimension field for grouping [[E-ACC-RPT-CORE-2-162](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-162)].
- Growth after a negative previous value shows 0 [[E-ACC-RPT-CORE-2-159](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-159)].
- Voucher-wise Balance compares with no tolerance [[E-ACC-RPT-CORE-2-215](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-215)], as does the ledger comparison [[E-ACC-RPT-CORE-2-108](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-108)].
- Party Trial Balance ignores the opening check setting and GL Entry record conditions [[E-ACC-RPT-CORE-2-208](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-208)].
- Trial Balance openings without a period closing include opening entries of any date [[E-ACC-RPT-CORE-2-188](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-188)].
- Trial Balance clamps dates to the fiscal year after checking their order, and does not check again [[E-ACC-RPT-CORE-2-182](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-182)].
- The General Ledger converts whenever a presentation currency is filled in, which the column step always does [[E-ACC-RPT-CORE-2-123](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-123)].
- Returns and note journals dated before the from date are treated differently in the party summary [[E-ACC-RPT-CORE-2-056](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-056)] [[E-ACC-RPT-CORE-2-058](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-058)].
- Share Balance and Share Ledger select transfers differently for company shareholders [[E-ACC-RPT-CORE-2-175](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-175)] [[E-ACC-RPT-CORE-2-178](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-178)].

### Performance

- The General Ledger reads all earlier history when an opening balance is needed [[E-ACC-RPT-CORE-2-129](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-129)].
- The party ledger summary has no lower date limit [[E-ACC-RPT-CORE-2-055](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-055)].
- Financial Ratios accumulates balance sheet data from the start of the books [[E-ACC-RPT-CORE-2-091](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-091)].

## Open questions

- The effect of the lasting column type change in Financial Ratios on later cells was not run [[E-ACC-RPT-CORE-2-016](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-016)].
- The no-filter default of the deferred report passes a fiscal year lookup result as a record name; not run [[E-ACC-RPT-CORE-2-066](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-066)].
- The query for a ratio account type with no accounts was not run [[E-ACC-RPT-CORE-2-100](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-100)].
- The effect of grouping by dimension on the snapshot Profit and Loss was not run [[E-ACC-RPT-CORE-2-162](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-162)].
- Behaviour was established by reading; none of the reports or their tests were run.
- The shared financial statement screen and data code belongs mainly to another package and is only summarised here [[E-ACC-RPT-CORE-2-032](/kb/rules/e-acc-rpt-core-2-1/#e-acc-rpt-core-2-032)] [[E-ACC-RPT-CORE-2-155](/kb/rules/e-acc-rpt-core-2-2/#e-acc-rpt-core-2-155)].
- Trial Balance (Simple) has no rule. It selects a finance book without grouping by it, so entries of different books are added together. How account restrictions reach its rows was not read.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-acc-rpt-core-2-1/) | E-ACC-RPT-CORE-2-001 to E-ACC-RPT-CORE-2-120 |
| [Part 2](/kb/rules/e-acc-rpt-core-2-2/) | E-ACC-RPT-CORE-2-121 to E-ACC-RPT-CORE-2-216 |
