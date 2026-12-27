---
title: "Financial statements, ledgers and receivable or payable reports (part 1)"
description: "What the frappe/erpnext code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 10
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/erpnext` at commit `3eb2a9435466` (7,244 lines of logic in 34 files). **312 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **27 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


Rule ids are written as E-ACC-RPT-CORE-1-nnn. A range means every rule between the two.

## Purpose and scope

The package is read-only reporting over the ledgers. It writes no accounting entries.

| Report | Question it answers | Main source |
|---|---|---|
| Account Balance | What is the balance of each account on a date | General ledger |
| Accounts Receivable, Accounts Payable | Which documents are still open and how old are they | Payment Ledger Entry |
| Accounts Receivable Summary, Accounts Payable Summary | The same, one row per party | Detail report rows |
| Consolidated receivable and payable (four reports) | The same across companies | Detail or summary per company |
| Bank Clearance Summary | What moved through a bank account and when it cleared | Payment documents |
| Bank Reconciliation Statement | What should the bank statement balance be | Ledger and uncleared documents |
| Budget Variance Report | Budget against actual | Budget and general ledger |
| Balance Sheet, Cash Flow | Financial statements of one company | General ledger, closing balances |
| Consolidated Financial Statement | Statements for a company and its subsidiaries | General ledger |
| Consolidated Trial Balance | Trial balance for several companies | General ledger |
| Shared helpers | Periods, account trees, currency conversion, registers | various |

## Entities

The package defines no document type of its own. It reads these records.

| Entity | Use | Rules |
|---|---|---|
| Account | Trees, types, party and bank accounts | [E-ACC-RPT-CORE-1-294](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-294), [E-ACC-RPT-CORE-1-277](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-277), [E-ACC-RPT-CORE-1-278](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-278) |
| GL Entry | Balances and statements | [E-ACC-RPT-CORE-1-044](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-044), [E-ACC-RPT-CORE-1-271](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-271) |
| Payment Ledger Entry | Open items | [E-ACC-RPT-CORE-1-087](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-087) |
| Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry | Invoice details, payments, clearance | [E-ACC-RPT-CORE-1-066](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-066) to [E-ACC-RPT-CORE-1-081](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-081), [E-ACC-RPT-CORE-1-136](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-136) to [E-ACC-RPT-CORE-1-146](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-146) |
| Payment Schedule | Payment terms rows | [E-ACC-RPT-CORE-1-071](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-071) to [E-ACC-RPT-CORE-1-077](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-077) |
| Customer, Supplier, Sales Person, Sales Team | Party details and restrictions | [E-ACC-RPT-CORE-1-070](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-070), [E-ACC-RPT-CORE-1-089](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-089) to [E-ACC-RPT-CORE-1-097](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-097) |
| Budget, Budget Distribution | Budget figures | [E-ACC-RPT-CORE-1-157](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-157), [E-ACC-RPT-CORE-1-158](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-158) |
| Period Closing Voucher, Account Closing Balance | Starting point for history | [E-ACC-RPT-CORE-1-130](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-130), [E-ACC-RPT-CORE-1-225](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-225), [E-ACC-RPT-CORE-1-279](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-279) |
| Currency Exchange | Conversion rates | [E-ACC-RPT-CORE-1-293](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-293) to [E-ACC-RPT-CORE-1-295](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-295) |
| Finance Book | Entry selection on journals and ledger reads | [E-ACC-RPT-CORE-1-150](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-150), [E-ACC-RPT-CORE-1-284](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-284) |
| Fiscal Year, Cost Center, Accounting Dimension, Company | Filtering and periods | [E-ACC-RPT-CORE-1-099](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-099), [E-ACC-RPT-CORE-1-181](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-181), [E-ACC-RPT-CORE-1-263](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-263) |

## Lifecycle and states

No document of this package has a lifecycle. Report inputs depend on source states: submitted documents and uncancelled ledger rows in most places. Exceptions to note: draft and future payments are shown separately ([E-ACC-RPT-CORE-1-078](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-078) to [E-ACC-RPT-CORE-1-080](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-080)), and some lookups have no status filter at all (delivery notes [E-ACC-RPT-CORE-1-067](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-067), payment terms template matching [E-ACC-RPT-CORE-1-096](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-096), revaluation journals [E-ACC-RPT-CORE-1-108](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-108)).

## Main flows

### Receivable and payable detail ([E-ACC-RPT-CORE-1-046](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-046))
1. Apply defaults: dates, ageing ranges, fetch method, company, precision, party types ([E-ACC-RPT-CORE-1-047](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-047) to [E-ACC-RPT-CORE-1-049](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-049)).
2. Prepare restrictions and lookups: sales person, sales partner, invoice details, future payments, return links, revaluation journals ([E-ACC-RPT-CORE-1-051](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-051)).
3. Build ledger filters and read the Payment Ledger Entry rows ([E-ACC-RPT-CORE-1-087](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-087), [E-ACC-RPT-CORE-1-092](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-092) to [E-ACC-RPT-CORE-1-101](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-101)).
4. First pass creates one bucket per voucher, second pass adds amounts ([E-ACC-RPT-CORE-1-052](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-052), [E-ACC-RPT-CORE-1-053](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-053), [E-ACC-RPT-CORE-1-058](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-058) to [E-ACC-RPT-CORE-1-060](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-060)).
5. Round outstanding, drop settled vouchers, split by payment terms ([E-ACC-RPT-CORE-1-061](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-061) to [E-ACC-RPT-CORE-1-063](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-063)).
6. Complete each row: future payments, invoice details, party details, ageing ([E-ACC-RPT-CORE-1-065](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-065)).
7. Add subtotals and totals, columns and chart ([E-ACC-RPT-CORE-1-064](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-064), [E-ACC-RPT-CORE-1-103](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-103) to [E-ACC-RPT-CORE-1-107](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-107)).

### Summaries and consolidated versions
Summaries run the detail report and add rows up per party ([E-ACC-RPT-CORE-1-109](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-109) to [E-ACC-RPT-CORE-1-114](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-114)). Consolidated reports expand the chosen companies and run the engine once per company, then regroup ([E-ACC-RPT-CORE-1-181](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-181) to [E-ACC-RPT-CORE-1-189](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-189)).

### Balance Sheet ([E-ACC-RPT-CORE-1-118](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-118) to [E-ACC-RPT-CORE-1-126](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-126))
A report template, if chosen, takes over. Otherwise: periods, three account trees over all history, unclosed earlier years, provisional profit or loss, total credit, chart, cards and optional growth view. A snapshot path based on a DuckDB copy of the ledger exists and is skipped for template reports and restricted users ([E-ACC-RPT-CORE-1-127](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-127) to [E-ACC-RPT-CORE-1-133](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-133)). A user with any GL Entry restriction gets the live report and no stored closing balances ([E-ACC-RPT-CORE-1-315](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-315), [E-ACC-RPT-CORE-1-316](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-316)).

### Cash Flow ([E-ACC-RPT-CORE-1-165](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-165) to [E-ACC-RPT-CORE-1-180](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-180))
Income and expense give net profit ([E-ACC-RPT-CORE-1-198](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-198)); account types are grouped into operations, investing and financing ([E-ACC-RPT-CORE-1-166](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-166), [E-ACC-RPT-CORE-1-167](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-167)); net change and optional opening and closing balances are added. Opening and closing balances are refused, with a message, when grouping by dimension ([E-ACC-RPT-CORE-1-175](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-175)).

### Bank reconciliation ([E-ACC-RPT-CORE-1-140](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-140) to [E-ACC-RPT-CORE-1-152](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-152))
List uncleared entries, take the ledger balance, then adjust by their totals and by amounts posted later but already cleared.

### Consolidated statements ([E-ACC-RPT-CORE-1-190](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-190) to [E-ACC-RPT-CORE-1-240](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-240)) and trial balance ([E-ACC-RPT-CORE-1-241](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-241) to [E-ACC-RPT-CORE-1-254](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-254), [E-ACC-RPT-CORE-1-256](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-256))
Each company becomes a column (statements) or is merged by account name (trial balance), with currency translation and a translation reserve. The consolidated statement has no report template path ([E-ACC-RPT-CORE-1-190](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-190)).

Trial balance order: check companies and filters, compute each company, merge, apply net values, total, add the reserve row, then convert to the presentation currency ([E-ACC-RPT-CORE-1-241](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-241) to [E-ACC-RPT-CORE-1-244](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-244)).

## Calculations

### Receivables and payables

| Figure | Formula or method | Rules |
|---|---|---|
| Outstanding | invoiced - paid - credit note, rounded to currency precision; listed only if at least one precision unit | [E-ACC-RPT-CORE-1-060](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-060) to [E-ACC-RPT-CORE-1-062](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-062) |
| Returns | Folded onto the original unless the return keeps its own outstanding | [E-ACC-RPT-CORE-1-058](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-058), [E-ACC-RPT-CORE-1-083](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-083) |
| Payment terms | Invoicing advance removed, remaining payments and credits filled term by term; extra negative row for excess | [E-ACC-RPT-CORE-1-071](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-071) to [E-ACC-RPT-CORE-1-077](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-077) |
| Past report date | Stored schedule paid amounts ignored | [E-ACC-RPT-CORE-1-075](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-075) |
| Future and draft payments | Consumed in order up to the open balance | [E-ACC-RPT-CORE-1-078](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-078) to [E-ACC-RPT-CORE-1-082](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-082) |
| Ageing | Days from posting, due or supplier bill date; first bucket whose boundary is not below the age; not yet due goes to range0 | [E-ACC-RPT-CORE-1-084](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-084) to [E-ACC-RPT-CORE-1-086](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-086) |
| Summary advance | Sum over non-invoice rows of paid above invoiced | [E-ACC-RPT-CORE-1-111](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-111), [E-ACC-RPT-CORE-1-113](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-113) |
| GL balance difference | outstanding - ledger balance of the party | [E-ACC-RPT-CORE-1-114](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-114), [E-ACC-RPT-CORE-1-116](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-116), [E-ACC-RPT-CORE-1-117](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-117) |

### Financial statements

| Topic | Summary | Rules |
|---|---|---|
| Periods | Fiscal year span or date range cut into 12, 6, 3 or 1 month periods; keys and labels | [E-ACC-RPT-CORE-1-259](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-259) to [E-ACC-RPT-CORE-1-268](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-268) |
| Period values | debit - credit; accumulated or not; reset by fiscal year | [E-ACC-RPT-CORE-1-269](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-269), [E-ACC-RPT-CORE-1-271](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-271) to [E-ACC-RPT-CORE-1-273](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-273) |
| Signs, rounding | Credit side negated; 3 decimals; zero cutoff of the currency | [E-ACC-RPT-CORE-1-274](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-274) to [E-ACC-RPT-CORE-1-276](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-276) |
| Closing balance shortcut | Last period closing voucher plus later rows | [E-ACC-RPT-CORE-1-279](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-279) |
| Provisional profit or loss | assets - (liabilities + equity) | [E-ACC-RPT-CORE-1-121](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-121), [E-ACC-RPT-CORE-1-122](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-122), [E-ACC-RPT-CORE-1-124](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-124) |
| Unclosed earlier years | Difference of opening balances | [E-ACC-RPT-CORE-1-123](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-123) to [E-ACC-RPT-CORE-1-124](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-124) |
| Growth and margin | Percent change from previous period; percent of income total | [E-ACC-RPT-CORE-1-288](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-288), [E-ACC-RPT-CORE-1-289](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-289) |
| Dimension columns | Dimension values crossed with periods | [E-ACC-RPT-CORE-1-255](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-255), [E-ACC-RPT-CORE-1-258](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-258) to [E-ACC-RPT-CORE-1-261](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-261) |
| Opening balances | Entries before the span start, rolled into parents; none when grouped by dimension | [E-ACC-RPT-CORE-1-257](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-257) |
| Total column | Added for dimension grouping, or non-accumulated periods other than Yearly | [E-ACC-RPT-CORE-1-286](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-286), [E-ACC-RPT-CORE-1-178](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-178) |

### Cash flow

| Topic | Rules |
|---|---|
| Sections and accounts, including the other balance sheet marker | [E-ACC-RPT-CORE-1-166](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-166), [E-ACC-RPT-CORE-1-167](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-167) |
| Movement = credit - debit; depreciation negated; period start dates; totals | [E-ACC-RPT-CORE-1-168](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-168) to [E-ACC-RPT-CORE-1-174](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-174) |
| Opening = cash and bank balance before the report; closing = opening + net change | [E-ACC-RPT-CORE-1-176](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-176), [E-ACC-RPT-CORE-1-177](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-177) |

### Currency

| Topic | Rules |
|---|---|
| Conversion divides by the rate; equal currencies are 1; missing rate refuses | [E-ACC-RPT-CORE-1-293](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-293) to [E-ACC-RPT-CORE-1-295](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-295) |
| Process-wide rate cache | [E-ACC-RPT-CORE-1-294](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-294) |
| Presentation currency for ledger rows; account currency shortcut | [E-ACC-RPT-CORE-1-292](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-292), [E-ACC-RPT-CORE-1-296](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-296), [E-ACC-RPT-CORE-1-297](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-297) |
| Consolidated translation: transaction rate for profit and loss and equity, closing rate otherwise, reserve for the difference | [E-ACC-RPT-CORE-1-217](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-217) to [E-ACC-RPT-CORE-1-228](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-228), [E-ACC-RPT-CORE-1-236](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-236) |

### Other

| Topic | Rules |
|---|---|
| Account Balance: period start depends on report type; only rows without a finance book | [E-ACC-RPT-CORE-1-043](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-043) to [E-ACC-RPT-CORE-1-045](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-045) |
| Budget: distribution amount split evenly by month; actuals added per covering row; variance = budget - actual | [E-ACC-RPT-CORE-1-157](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-157) to [E-ACC-RPT-CORE-1-164](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-164) |
| Consolidated cash flow amounts and conversion | [E-ACC-RPT-CORE-1-203](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-203) to [E-ACC-RPT-CORE-1-210](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-210) |
| Trial balance rates: closing rate for balance sheet accounts other than equity, stored reporting amounts for profit and loss and equity, only when company currencies differ | [E-ACC-RPT-CORE-1-245](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-245), [E-ACC-RPT-CORE-1-246](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-246), [E-ACC-RPT-CORE-1-256](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-256) |
| Trial balance rounding to 3 decimals and merging by account name | [E-ACC-RPT-CORE-1-248](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-248), [E-ACC-RPT-CORE-1-249](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-249) |
| Net values: Asset, Equity and Expense net on the debit side, all others on the credit side; movement is not netted | [E-ACC-RPT-CORE-1-250](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-250) |
| Reserve row, added whenever there are account rows, even when it is zero | [E-ACC-RPT-CORE-1-251](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-251), [E-ACC-RPT-CORE-1-252](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-252) |
| Presentation currency applied last; amounts already converted by the loaders when all companies share a currency | [E-ACC-RPT-CORE-1-253](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-253) |
| Register helpers: tax columns, advance taxes, payments with deductions, party opening balance | [E-ACC-RPT-CORE-1-299](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-299) to [E-ACC-RPT-CORE-1-312](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-312) |
| Register ledger view: advance tax totals merged by assignment, then an opening row and a running balance in posting date order | [E-ACC-RPT-CORE-1-309](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-309), [E-ACC-RPT-CORE-1-310](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-310), [E-ACC-RPT-CORE-1-312](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-312), [E-ACC-RPT-CORE-1-313](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-313) |
| Item gross margin | [E-ACC-RPT-CORE-1-298](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-298) |

## Ledger postings

None. No rule in this package records a ledger effect.

## Validations by document

| Report or helper | Check | Rules |
|---|---|---|
| Date ranges | Both dates present and in order | [E-ACC-RPT-CORE-1-134](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-134), [E-ACC-RPT-CORE-1-262](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-262), [E-ACC-RPT-CORE-1-265](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-265), [E-ACC-RPT-CORE-1-290](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-290), [E-ACC-RPT-CORE-1-291](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-291) |
| Fiscal year span | Span exists and is not reversed | [E-ACC-RPT-CORE-1-264](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-264) |
| Financial statements | A ledger entry for an unknown account stops the report | [E-ACC-RPT-CORE-1-272](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-272) |
| Budget Variance | Dimension type must be valid | [E-ACC-RPT-CORE-1-153](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-153) |
| Tree filters | Named nodes must exist | [E-ACC-RPT-CORE-1-102](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-102) |
| Currency | Rate must exist | [E-ACC-RPT-CORE-1-208](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-208), [E-ACC-RPT-CORE-1-210](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-210), [E-ACC-RPT-CORE-1-221](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-221), [E-ACC-RPT-CORE-1-236](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-236), [E-ACC-RPT-CORE-1-246](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-246), [E-ACC-RPT-CORE-1-253](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-253), [E-ACC-RPT-CORE-1-295](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-295) |
| Register with payments | A customer (sales) or supplier (purchase) is required | [E-ACC-RPT-CORE-1-313](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-313) |
| Cost center filters | Every named cost center must exist | [E-ACC-RPT-CORE-1-285](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-285) |
| Consolidated Trial Balance | Fiscal year required; dates inside it; companies readable and in one tree | [E-ACC-RPT-CORE-1-241](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-241), [E-ACC-RPT-CORE-1-242](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-242) |
| Account Balance | Read permission; fiscal year of today for future dates | [E-ACC-RPT-CORE-1-045](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-045) |
| Party register | Read permission on party; accounts selectable or readable | [E-ACC-RPT-CORE-1-312](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-312), [E-ACC-RPT-CORE-1-314](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-314) |

User permissions applied: ledger conditions ([E-ACC-RPT-CORE-1-087](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-087), [E-ACC-RPT-CORE-1-170](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-170), [E-ACC-RPT-CORE-1-281](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-281)), sales person ([E-ACC-RPT-CORE-1-089](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-089), [E-ACC-RPT-CORE-1-090](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-090)), party ([E-ACC-RPT-CORE-1-097](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-097)), budget dimension values ([E-ACC-RPT-CORE-1-154](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-154)). Not applied: party master lookups ([E-ACC-RPT-CORE-1-070](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-070)), the summary GL balance ([E-ACC-RPT-CORE-1-116](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-116)), consolidated statement ledger reads ([E-ACC-RPT-CORE-1-235](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-235)). Account Balance lists only accounts the user may see ([E-ACC-RPT-CORE-1-294](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-294)), and grouping dimension values are narrowed to the user's permitted records ([E-ACC-RPT-CORE-1-255](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-255)). Who counts as restricted on GL Entry, and what that switches off, is in [E-ACC-RPT-CORE-1-315](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-315) and [E-ACC-RPT-CORE-1-316](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-316).

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Selling Settings `cust_master_name`, Buying Settings `supp_master_name` | Party name columns | [E-ACC-RPT-CORE-1-046](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-046), [E-ACC-RPT-CORE-1-103](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-103), [E-ACC-RPT-CORE-1-109](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-109), [E-ACC-RPT-CORE-1-113](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-113), [E-ACC-RPT-CORE-1-182](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-182) |
| Accounts Settings `receivable_payable_fetch_method` | Buffered or streamed ledger read | [E-ACC-RPT-CORE-1-048](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-048), [E-ACC-RPT-CORE-1-051](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-051) |
| Accounts Settings `receivable_payable_remarks_length` | Remarks truncation | [E-ACC-RPT-CORE-1-088](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-088) |
| Accounts Settings `ignore_account_closing_balance` | Read full history | [E-ACC-RPT-CORE-1-130](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-130), [E-ACC-RPT-CORE-1-279](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-279), [E-ACC-RPT-CORE-1-316](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-316) |
| Accounts Settings `ignore_is_opening_check_for_reporting` | Whether opening entries are excluded | [E-ACC-RPT-CORE-1-131](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-131), [E-ACC-RPT-CORE-1-169](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-169), [E-ACC-RPT-CORE-1-177](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-177) |
| System default `default_ageing_range` | Default ageing ranges in the browser | [E-ACC-RPT-CORE-1-008](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-008), [E-ACC-RPT-CORE-1-013](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-013), [E-ACC-RPT-CORE-1-035](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-035) |
| System currency and float precision | Rounding | [E-ACC-RPT-CORE-1-049](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-049), [E-ACC-RPT-CORE-1-107](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-107), [E-ACC-RPT-CORE-1-123](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-123) |
| Global Defaults `default_company` | Fallback company | [E-ACC-RPT-CORE-1-049](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-049) |

## Scheduled and background work

No rule describes a scheduled job. The Balance Sheet snapshot depends on a ledger copy that must already have been synced; the sync itself is outside this package ([E-ACC-RPT-CORE-1-128](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-128)).

## Callable methods

No server method in this package's Python files is exposed for direct calls. Reports are run by the framework. Extension hooks collect bank entries and amounts ([E-ACC-RPT-CORE-1-135](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-135), [E-ACC-RPT-CORE-1-142](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-142), [E-ACC-RPT-CORE-1-151](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-151)). Item gross margin reads missing arguments from a request but has no caller ([E-ACC-RPT-CORE-1-298](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-298)).

| Extension hook | Purpose | Rules |
|---|---|---|
| `get_entries_for_bank_clearance_summary` | Rows of the clearance summary | [E-ACC-RPT-CORE-1-135](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-135) |
| `get_entries_for_bank_reconciliation_statement` | Uncleared rows | [E-ACC-RPT-CORE-1-142](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-142) |
| `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement` | Extra reconciliation amounts | [E-ACC-RPT-CORE-1-151](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-151), [E-ACC-RPT-CORE-1-152](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-152) |
| Advance payment document type registrations | Order types treated as advances | [E-ACC-RPT-CORE-1-048](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-048) |

The framework calls the snapshot method of reports marked as snapshot reports ([E-ACC-RPT-CORE-1-127](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-127)).

## India-specific behaviour

None.

## Reports: filters, columns and screen behaviour

| Report | Filters | Columns and presentation | Rules |
|---|---|---|---|
| Account Balance | company, date, root type, account type | account, balance | [E-ACC-RPT-CORE-1-001](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-001), [E-ACC-RPT-CORE-1-294](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-294) |
| Accounts Receivable and Payable | company, date, party, account, groups, ageing options | see detail | [E-ACC-RPT-CORE-1-002](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-002) to [E-ACC-RPT-CORE-1-009](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-009), [E-ACC-RPT-CORE-1-103](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-103) to [E-ACC-RPT-CORE-1-107](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-107) |
| Summaries | as above with options | party level amounts and ageing | [E-ACC-RPT-CORE-1-010](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-010) to [E-ACC-RPT-CORE-1-014](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-014), [E-ACC-RPT-CORE-1-115](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-115) |
| Consolidated receivable and payable | companies and party filters | company columns added | [E-ACC-RPT-CORE-1-030](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-030) to [E-ACC-RPT-CORE-1-035](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-035), [E-ACC-RPT-CORE-1-183](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-183) to [E-ACC-RPT-CORE-1-189](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-189) |
| Bank Clearance Summary | account, dates | document, date, cheque, clearance date, against account, amount | [E-ACC-RPT-CORE-1-015](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-015), [E-ACC-RPT-CORE-1-134](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-134) to [E-ACC-RPT-CORE-1-139](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-139) |
| Bank Reconciliation Statement | company, account, date, POS switch | entries then summary rows; link to wrongly cleared entries | [E-ACC-RPT-CORE-1-016](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-016), [E-ACC-RPT-CORE-1-017](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-017), [E-ACC-RPT-CORE-1-141](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-141), [E-ACC-RPT-CORE-1-147](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-147) |
| Budget Variance | company, years, period, dimension | budget, actual, variance per period; bar chart | [E-ACC-RPT-CORE-1-018](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-018) to [E-ACC-RPT-CORE-1-020](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-020), [E-ACC-RPT-CORE-1-154](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-154) to [E-ACC-RPT-CORE-1-164](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-164) |
| Balance Sheet | shared statement filters, template, growth | periods, cards, chart | [E-ACC-RPT-CORE-1-021](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-021), [E-ACC-RPT-CORE-1-022](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-022), [E-ACC-RPT-CORE-1-025](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-025) to [E-ACC-RPT-CORE-1-029](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-029), [E-ACC-RPT-CORE-1-125](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-125), [E-ACC-RPT-CORE-1-126](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-126), [E-ACC-RPT-CORE-1-286](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-286) |
| Cash Flow | shared filters, template, balances | sections, cards, chart | [E-ACC-RPT-CORE-1-023](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-023), [E-ACC-RPT-CORE-1-024](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-024), [E-ACC-RPT-CORE-1-173](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-173), [E-ACC-RPT-CORE-1-178](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-178) to [E-ACC-RPT-CORE-1-180](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-180) |
| Consolidated Financial Statement | company, years or dates, report type | account, hidden currency, one column per company; its columns and currency in [E-ACC-RPT-CORE-1-211](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-211), [E-ACC-RPT-CORE-1-212](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-212), [E-ACC-RPT-CORE-1-215](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-215) | [E-ACC-RPT-CORE-1-036](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-036) to [E-ACC-RPT-CORE-1-038](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-038), [E-ACC-RPT-CORE-1-211](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-211) to [E-ACC-RPT-CORE-1-216](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-216), [E-ACC-RPT-CORE-1-229](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-229) to [E-ACC-RPT-CORE-1-240](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-240) |
| Consolidated Trial Balance | companies, fiscal year, options | opening, movement, closing debit and credit | [E-ACC-RPT-CORE-1-039](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-039), [E-ACC-RPT-CORE-1-040](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-040), [E-ACC-RPT-CORE-1-254](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-254) |

## Porting notes

- Both receivable ledger passes keep all rows in memory; a large ledger is a memory hot spot ([E-ACC-RPT-CORE-1-052](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-052)).
- Ties in the ledger ordering come back in database order, and grouping relies on party-first order ([E-ACC-RPT-CORE-1-064](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-064), [E-ACC-RPT-CORE-1-087](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-087)). The delivery note list order is not stable ([E-ACC-RPT-CORE-1-067](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-067)).
- Removing a due date edits the cached detail record ([E-ACC-RPT-CORE-1-066](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-066)).
- The exchange rate cache is process wide and its key holds no site or company; scope it to a request or tenant ([E-ACC-RPT-CORE-1-294](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-294)).
- Statements run one query per period and section, consolidated statements one per company and root account, and consolidated receivables scale with the company count ([E-ACC-RPT-CORE-1-133](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-133), [E-ACC-RPT-CORE-1-182](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-182), [E-ACC-RPT-CORE-1-235](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-235)).
- Month names come from a database function and are matched with names formatted in the application ([E-ACC-RPT-CORE-1-160](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-160)).
- Behaviour that looks faulty and needs a decision: Cash Flow repeats the net change row with balances and its chart drops the last two series whatever they are ([E-ACC-RPT-CORE-1-176](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-176), [E-ACC-RPT-CORE-1-180](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-180)); budget actuals are counted once per covering distribution row ([E-ACC-RPT-CORE-1-159](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-159)); without the group company option the consolidated balance sheet does not recompute the provisional row total after subtracting unclosed years, and does not adjust the total credit row ([E-ACC-RPT-CORE-1-192](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-192)); the growth view differs for a zero or negative previous value ([E-ACC-RPT-CORE-1-288](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-288)).
- The bank statement and clearance reports choose invoice currency differently ([E-ACC-RPT-CORE-1-149](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-149)).

- A consolidated account added from the ledger records its parent by account name without the number, so the roll-up can fail for numbered parents ([E-ACC-RPT-CORE-1-229](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-229), [E-ACC-RPT-CORE-1-236](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-236)).
- Consolidated cash flow cards and totals can add unlike currencies when no presentation currency is chosen ([E-ACC-RPT-CORE-1-205](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-205)).
- The register ledger view shows only one of the Add and deduct advance tax totals for an account head ([E-ACC-RPT-CORE-1-310](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-310)), and its opening balance has no company condition ([E-ACC-RPT-CORE-1-312](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-312)).
- Budget actuals are read without a company condition ([E-ACC-RPT-CORE-1-160](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-160)).

## Open questions

- The order of payment ledger rows that tie on party and posting date is left to the database ([E-ACC-RPT-CORE-1-087](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-087)).
- Whether a payment entry can store an empty party, leaving the against account blank in the reconciliation statement, is not established ([E-ACC-RPT-CORE-1-144](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-144)).
- The cash flow movement query has no condition that leaves out cancelled entries; whether cancelled rows always net to zero depends on ledger settings ([E-ACC-RPT-CORE-1-169](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-169)).
- Which advance tax value survives for one account head depends on database row order ([E-ACC-RPT-CORE-1-309](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-309), [E-ACC-RPT-CORE-1-310](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-310)).
- Behaviour of a non-tree dimension filter passed as a single string was not traced ([E-ACC-RPT-CORE-1-311](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-311)).
- Item gross margin has no caller in the repository ([E-ACC-RPT-CORE-1-298](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-298)).
- Balance Sheet and Cash Flow extend the shared filter list with a shallow copy, so their additions may reach the shared list depending on script load order.
- The variance colouring matches a column field name against a translated word; behaviour in other languages was not established ([E-ACC-RPT-CORE-1-020](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-020)).
- The ledger loaders used by the Balance Sheet outside this package, and the consolidated trial balance helpers for openings and values, belong to other areas.
- The locale behind month names in Budget Variance was not established ([E-ACC-RPT-CORE-1-160](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-160)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/e-acc-rpt-core-1-1/) | E-ACC-RPT-CORE-1-001 to E-ACC-RPT-CORE-1-121 |
| [Part 2](/kb/rules/e-acc-rpt-core-1-2/) | E-ACC-RPT-CORE-1-122 to E-ACC-RPT-CORE-1-244 |
| [Part 3](/kb/rules/e-acc-rpt-core-1-3/) | E-ACC-RPT-CORE-1-245 to E-ACC-RPT-CORE-1-316 |
