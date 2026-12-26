---
title: "E-ACC-RPT-CORE-2: rules 001 to 120"
description: "Rule catalogue for Financial statements, ledgers and receivable or payable reports (part 2), part 1 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 2 for [Financial statements, ledgers and receivable or payable reports (part 2)](/kb/accounting/e-acc-rpt-core-2/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-core-2-001"></a>

### E-ACC-RPT-CORE-2-001 · Accounting dimension filters added to reports

`report` · trigger `client` · applies to all reports that add accounting dimensions · confidence high

When a report script calls `add_dimensions` with a report name and a position, the browser asks the server method `get_dimensions_for_user` for the accounting dimensions. For each returned dimension it inserts a multi-select filter at that position, named by the dimension `fieldname`, labelled with its `label`, whose choices are records of its `document_type`. A dimension whose field name already exists among the report filters is not added again.

**Porting notes**

- The dimensions arrive asynchronously, so the extra filters may appear after the report screen is first built. Each insertion uses the same position, so a later dimension is placed before an earlier one.

**Evidence** [utils.js L332–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L332-L356) `<module>`; [general_ledger.js L274–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L274-L274) `<module>`

---

<a id="e-acc-rpt-core-2-002"></a>

### E-ACC-RPT-CORE-2-002 · Choices offered by multi-select report filters

`report` · trigger `client` · applies to report filters with multiple choice · confidence high

Multi-select report filters look up their choices through `get_link_options` with the typed text and any restriction such as the company. The number of choices returned is the system default `link_field_results_limit`, or 10 when that value is empty or zero.

**Evidence** [utils.js L541–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L541-L544) `<module>`; [general_ledger.js L41–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L41-L44) `<module>`

---

<a id="e-acc-rpt-core-2-003"></a>

### E-ACC-RPT-CORE-2-003 · Presentation currency choice list

`report` · trigger `client` · applies to General Ledger, Trial Balance · confidence high

The list behind a presentation currency filter is one blank entry followed by the names of every currency record loaded into the browser at start-up. A blank choice therefore means that no presentation currency was asked for.

**Evidence** [utils.js L15–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L15-L20) `<module>`; [general_ledger.js L149–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L149-L154) `<module>`

---

<a id="e-acc-rpt-core-2-004"></a>

### E-ACC-RPT-CORE-2-004 · Customer Ledger Summary: period and company filters

`report` · trigger `client` · applies to Customer Ledger Summary · confidence high

The Customer Ledger Summary report requires a company, a from date and a to date. The company defaults to the user default company, the from date to one month before today and the to date to today. The finance book filter is optional.

**Evidence** [customer_ledger_summary.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.js#L4-L35) `<module>`

---

<a id="e-acc-rpt-core-2-005"></a>

### E-ACC-RPT-CORE-2-005 · Customer Ledger Summary: party, classification and dimension filters

`report` · trigger `client` · applies to Customer Ledger Summary · confidence high

The report can be narrowed by customer (`party`), `customer_group`, `payment_terms_template`, `territory`, `sales_partner`, `sales_person`, several cost centres and several projects. Cost centre and project choices are limited to the chosen company. The check `ignore_cr_dr_notes` asks to leave out system generated credit and debit notes and starts unticked. Accounting dimension filters are added at position 14.

**Evidence** [customer_ledger_summary.js L36–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.js#L36-L83) `<module>`; [customer_ledger_summary.js L96–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.js#L96-L126) `<module>`

---

<a id="e-acc-rpt-core-2-006"></a>

### E-ACC-RPT-CORE-2-006 · Customer Ledger Summary: tax id and name follow the chosen customer

`defaulting` · trigger `client` · applies to Customer Ledger Summary · confidence high

When the customer filter changes, the screen reads `tax_id` and `customer_name` of that customer and stores them in two hidden filters of the same names. When the customer filter is cleared, both hidden filters are set to empty text.

**Evidence** [customer_ledger_summary.js L36–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.js#L36-L53) `<module>`; [customer_ledger_summary.js L84–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.js#L84-L95) `<module>`

---

<a id="e-acc-rpt-core-2-007"></a>

### E-ACC-RPT-CORE-2-007 · Supplier Ledger Summary: filters

`report` · trigger `client` · applies to Supplier Ledger Summary · confidence high

The Supplier Ledger Summary report offers company (defaulting to the user default, and not marked mandatory in this screen), a mandatory from date (default one month before today) and to date (default today), finance book, supplier (`party`), `supplier_group`, `payment_terms_template`, several cost centres and several projects limited to the company. Accounting dimension filters are added at position 11. It has no territory, sales partner, sales person or credit and debit note filter.

**Edge cases**

- The customer counterpart of this report marks the company as mandatory; this screen does not.

**Evidence** [supplier_ledger_summary.js L4–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/supplier_ledger_summary/supplier_ledger_summary.js#L4-L64) `<module>`; [supplier_ledger_summary.js L65–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/supplier_ledger_summary/supplier_ledger_summary.js#L65-L102) `<module>`

---

<a id="e-acc-rpt-core-2-008"></a>

### E-ACC-RPT-CORE-2-008 · Supplier Ledger Summary: tax id and name follow the chosen supplier

`defaulting` · trigger `client` · applies to Supplier Ledger Summary · confidence high

When the supplier filter changes, the screen reads `tax_id` and `supplier_name` of that supplier into two hidden filters. Clearing the supplier sets both to empty text.

**Evidence** [supplier_ledger_summary.js L35–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/supplier_ledger_summary/supplier_ledger_summary.js#L35-L52) `<module>`; [supplier_ledger_summary.js L65–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/supplier_ledger_summary/supplier_ledger_summary.js#L65-L76) `<module>`

---

<a id="e-acc-rpt-core-2-009"></a>

### E-ACC-RPT-CORE-2-009 · Party ledger summary: tree-shaped filters include descendants

`report` · trigger `called-by:PartyLedgerSummaryReport.update_hierarchical_filters` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

The party ledger summary treats Customer Group, Territory, Supplier Group, Sales Partner, Sales Person and Cost Center as tree-shaped record types. For each of them whose filter (named by the snake-case form of the type) has a value, the value is replaced by the result of the report helper `get_children` for that node before the data is read.

**Evidence** [customer_ledger_summary.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L19-L21) `<module>`; [customer_ledger_summary.py L59–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L59-L63) `PartyLedgerSummaryReport.update_hierarchical_filters`

---

<a id="e-acc-rpt-core-2-010"></a>

### E-ACC-RPT-CORE-2-010 · Deferred Revenue and Expense: period selection

`report` · trigger `client` · applies to Deferred Revenue and Expense · confidence high

The report requires a company and a choice `filter_based_on` of Fiscal Year (default) or Date Range. With Fiscal Year the screen shows the start and end fiscal year filters, both defaulting to the fiscal year of today, and hides the start and end dates. With Date Range it shows `period_start_date` and `period_end_date` and hides the fiscal year filters. All four are mandatory in the screen definition, and changing the choice refreshes the report.

**Evidence** [deferred_revenue_and_expense.js L4–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.js#L4-L69) `<module>`

---

<a id="e-acc-rpt-core-2-011"></a>

### E-ACC-RPT-CORE-2-011 · Deferred Revenue and Expense: opening values and display options

`defaulting` · trigger `client` · applies to Deferred Revenue and Expense · confidence high

On opening, the screen loads the fiscal year of today and writes its `year_start_date` and `year_end_date` into the hidden start and end date filters. The periodicity is Monthly (default), Quarterly, Half-Yearly or Yearly; the invoice type is Revenue (default) or Expense; and `with_upcoming_postings` (show upcoming revenue or expense) is ticked by default. Cells are shown with the standard formatting.

**Evidence** [deferred_revenue_and_expense.js L70–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.js#L70-L121) `<module>`

---

<a id="e-acc-rpt-core-2-012"></a>

### E-ACC-RPT-CORE-2-012 · Dimension-wise balance: filters and dates

`report` · trigger `client` · applies to Dimension-wise Accounts Balance Report · confidence high

The report requires company, fiscal year, from date and to date; finance book is optional. The fiscal year defaults to that of today and the two dates to its start and end. When the fiscal year is changed to a non-empty value, the dates are overwritten with its `year_start_date` and `year_end_date`.

**Evidence** [dimension_wise_accounts_balance_report.js L4–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.js#L4-L54) `<module>`

---

<a id="e-acc-rpt-core-2-013"></a>

### E-ACC-RPT-CORE-2-013 · Dimension-wise balance: choice of dimension

`report` · trigger `client` · applies to Dimension-wise Accounts Balance Report · confidence high

The mandatory `dimension` filter defaults to Cost Center and offers Cost Center, Project and the document type of every accounting dimension returned for the user by `get_dimensions_for_user`.

**Porting notes**

- The dimension list is filled by an asynchronous call after the option list has already been handed to the filter.

**Evidence** [dimension_wise_accounts_balance_report.js L55–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.js#L55-L62) `<module>`; [dimension_wise_accounts_balance_report.js L71–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.js#L71-L85) `<module>`

---

<a id="e-acc-rpt-core-2-014"></a>

### E-ACC-RPT-CORE-2-014 · Dimension-wise balance: tree presentation

`report` · trigger `client` · applies to Dimension-wise Accounts Balance Report · confidence high

Rows are shown as a tree of accounts, with `account` as the node key and `parent_account` as the parent key, expanded to a depth of 3 at first and formatted like the financial statements.

**Evidence** [dimension_wise_accounts_balance_report.js L64–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.js#L64-L69) `<module>`

---

<a id="e-acc-rpt-core-2-015"></a>

### E-ACC-RPT-CORE-2-015 · Financial Ratios: filters

`report` · trigger `client` · applies to Financial Ratios · confidence high

The report requires company, a start fiscal year and an end fiscal year, both years defaulting to the fiscal year of today. The periodicity is a hidden mandatory value fixed by default to Yearly. Two hidden dates, `period_start_date` and `period_end_date`, default to the start and end of the current fiscal year.

**Evidence** [financial_ratios.js L5–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.js#L5-L53) `<module>`

---

<a id="e-acc-rpt-core-2-016"></a>

### E-ACC-RPT-CORE-2-016 · Financial Ratios: heading rows

`report` · trigger `client` · applies to Financial Ratios · confidence medium

A cell whose value is one of the headings Liquidity Ratios, Solvency Ratios or Turnover Ratios is shown in bold. When the row is such a heading and the column type is Float, the screen changes the column type to Data before formatting, so that the empty heading is not displayed as a number.

**Porting notes**

- The change of column type is made on the shared column object and is not reverted for later rows.

**Open questions**

- The effect of the lasting column type change on numeric rows formatted afterwards was not run.

**Evidence** [financial_ratios.js L54–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.js#L54-L70) `<module>`

---

<a id="e-acc-rpt-core-2-017"></a>

### E-ACC-RPT-CORE-2-017 · Financial Ratios: fallback account categories and account types per ratio group

`data-model` · trigger `called-by:financial ratio group selection` · applies to Financial Ratios · confidence high

A fixed table `GROUP_LEDGERS` tells which ledgers form a ratio group. Current Asset: account categories Cash and Cash Equivalents, Trade Receivables, Other Receivables, Stock Assets, Short-term Investments and Other Current Assets, or account types Bank, Cash, Receivable, Stock, Stock Delivered But Not Billed and Tax. Fixed Asset: categories Tangible Assets and Intangible Assets, or types Fixed Asset, Accumulated Depreciation and Capital Work in Progress. Current Liability: categories Trade Payables, Other Payables, Short-term Borrowings, Current Tax Liabilities, Short-term Provisions and Other Current Liabilities, or types Payable, Tax, Stock Received But Not Billed, Asset Received But Not Billed and Service Received But Not Billed. Direct Expense: categories Cost of Goods Sold and Other Direct Costs, or types Cost of Goods Sold, Expenses Included In Valuation and Stock Adjustment. Direct Income: category Revenue from Operations, with a whole-root fallback.

**Evidence** [financial_ratios.py L50–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L50-L88) `<module>`

---

<a id="e-acc-rpt-core-2-018"></a>

### E-ACC-RPT-CORE-2-018 · Financial Ratios: how the fallback table is applied

`calculation` · trigger `called-by:financial ratio group selection` · applies to Financial Ratios · confidence high

The outermost account groups typed with the wanted account type are used when any exist, and the fallback table is used only when there are none and the type is in the table. The fallback takes every non-group account that matches: an account with an account category matches only by category, and an account without one matches by account type. For a group flagged `whole_root_if_none`, when no account of the company carries one of its categories, the result is instead the group accounts that have no parent account.

**Edge cases**

- An account whose category is outside the list is not selected even when its account type is listed.
- With no accounts at all, the category presence test answers no.

**Evidence** [financial_ratios.py L342–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L342-L350) `<module>`; [financial_ratios.py L23–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L23-L47) `GroupLedgers.get_accounts`

---

<a id="e-acc-rpt-core-2-019"></a>

### E-ACC-RPT-CORE-2-019 · General and Payment Ledger Comparison: filters

`report` · trigger `client` · applies to General and Payment Ledger Comparison · confidence high

The report requires company, start date (default one month before today) and end date (default today). Optional filters are several accounts, limited to accounts of the company whose `account_type` is Receivable or Payable, a party type, a party of that type and a voucher number.

**Evidence** [general_and_payment_ledger_comparison.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.js#L4-L66) `<module>`

---

<a id="e-acc-rpt-core-2-020"></a>

### E-ACC-RPT-CORE-2-020 · Ledger comparison: identity of a compared row

`data-model` · trigger `called-by:comparison of General Ledger and Payment Ledger balances` · applies to General and Payment Ledger Comparison · confidence high

The comparison treats the first 8 values of each balance row (`KEY_LENGTH`) as its identity and the values after them as the balance in company currency and in account currency. Differences are collected per identity: general ledger balances from rows missing or different on the payment side, payment ledger balances from rows missing or different on the general side, with general ledger balances defaulting to 0.0 when only the payment side has the identity.

**Evidence** [general_and_payment_ledger_comparison.py L12–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L12-L13) `<module>`; [general_and_payment_ledger_comparison.py L196–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L196-L210) `General_Payment_Ledger_Comparison`

---

<a id="e-acc-rpt-core-2-021"></a>

### E-ACC-RPT-CORE-2-021 · General Ledger: company, period, finance book and accounts

`report` · trigger `client` · applies to General Ledger · confidence high

The General Ledger requires company (user default), from date (default one month before today) and to date (default today). Finance book is optional. Several accounts of the company can be chosen.

**Evidence** [general_ledger.js L4–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L4-L45) `<module>`

---

<a id="e-acc-rpt-core-2-022"></a>

### E-ACC-RPT-CORE-2-022 · General Ledger: voucher filters and grouping choice

`report` · trigger `client` · applies to General Ledger · confidence high

The report can be filtered by voucher number and by against voucher number. The grouping `categorize_by` offers blank, by voucher, by voucher consolidated (default), by account and by party. Changing the voucher number filter resets the grouping to Categorize by Voucher (Consolidated).

**Evidence** [general_ledger.js L50–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L50-L62) `<module>`; [general_ledger.js L118–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L118-L142) `<module>`

---

<a id="e-acc-rpt-core-2-023"></a>

### E-ACC-RPT-CORE-2-023 · General Ledger: party type and party selection

`report` · trigger `client` · applies to General Ledger · confidence high

The party type choices are the keys of the party account types sent to the browser at start-up (`party_account_types`). Changing the party type empties the party list. Parties can be chosen only after a party type is chosen; the choices are records of that type, and several may be selected.

**Evidence** [general_ledger.js L66–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L66-L88) `<module>`

---

<a id="e-acc-rpt-core-2-024"></a>

### E-ACC-RPT-CORE-2-024 · General Ledger: party name and tax id follow a single party

`defaulting` · trigger `client` · applies to General Ledger · confidence high

When the party selection changes and there is no party type, no party or more than one party, the hidden `party_name` and `tax_id` filters are emptied. With exactly one party, `party_name` is read from the name field of the party type (`customer_name`, `supplier_name`, `employee_name` or `member_name`, else `name`), and `tax_id` is read only when the party type is Customer or Supplier.

**Edge cases**

- For a single party of a type other than Customer or Supplier, the tax id filter is left as it was.

**Evidence** [general_ledger.js L89–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L89-L117) `<module>`; [general_ledger.js L143–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L143-L148) `<module>`; [utils.js L288–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L288-L295) `<module>`

---

<a id="e-acc-rpt-core-2-025"></a>

### E-ACC-RPT-CORE-2-025 · General Ledger: currency, cost centre, project and dimension options

`report` · trigger `client` · applies to General Ledger · confidence high

Optional filters are a presentation currency, several cost centres and several projects of the company, and the check `include_dimensions`, which is ticked by default unless the system default `disable_include_dimensions` is set. Accounting dimension filters are added at position 15.

**Settings**

- Accounts Settings `disable_include_dimensions` (copied to the system defaults at login) unticks `include_dimensions` by default.

**Evidence** [general_ledger.js L149–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L149-L182) `<module>`; [general_ledger.js L274–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L274-L274) `<module>`; [boot.py L50–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L50-L52) `boot_session`

---

<a id="e-acc-rpt-core-2-026"></a>

### E-ACC-RPT-CORE-2-026 · General Ledger: opening balance and entry selection checks

`report` · trigger `client` · applies to General Ledger · confidence high

The checks `disable_opening_balance_calculation`, `show_opening_entries` and `show_cancelled_entries` start unticked, and `include_default_book_entries` starts ticked. The option to show opening entries is offered only while opening balance calculation is not disabled.

**Evidence** [general_ledger.js L183–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L183-L204) `<module>`

---

<a id="e-acc-rpt-core-2-027"></a>

### E-ACC-RPT-CORE-2-027 · General Ledger: amount display and exclusion checks

`report` · trigger `client` · applies to General Ledger · confidence high

The following checks all start unticked: `show_net_values_in_party_account`, `show_amount_in_company_currency`, `add_values_in_transaction_currency` (extra columns in transaction currency), `show_remarks`, `ignore_err` (leave out exchange rate revaluation and gain or loss journals) and `ignore_cr_dr_notes` (leave out system generated credit and debit notes).

**Evidence** [general_ledger.js L205–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L205-L214) `<module>`; [general_ledger.js L224–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L224-L246) `<module>`

---

<a id="e-acc-rpt-core-2-028"></a>

### E-ACC-RPT-CORE-2-028 · General Ledger: conversion at reporting date rate is offered only for one foreign account currency

`report` · trigger `client` · applies to General Ledger · confidence high

The check `convert_at_reporting_date_rate`, which converts company currency amounts to account currency at the exchange rate on the to date, is hidden unless at least one account is selected, the selected accounts have exactly one distinct `account_currency`, and it differs from the company currency. When it becomes hidden while ticked, it is reset to 0. This is evaluated when the report opens and whenever the account selection changes, after which the report is refreshed.

**Evidence** [general_ledger.js L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L46-L48) `<module>`; [general_ledger.js L215–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L215-L223) `<module>`; [general_ledger.js L247–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.js#L247-L272) `<module>`

---

<a id="e-acc-rpt-core-2-029"></a>

### E-ACC-RPT-CORE-2-029 · General Ledger: starting values of opening, total and closing rows

`calculation` · trigger `called-by:get_totals_dict` · applies to General Ledger · confidence high

The opening, total and closing accumulators of the General Ledger each start from their own copy of the same zero record: debit and credit, in company and in account currency, are 0.0, while debit and credit in transaction currency start empty (no value) rather than zero.

**Evidence** [general_ledger.py L24–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L24-L31) `<module>`; [general_ledger.py L490–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L490-L495) `get_totals_dict`

---

<a id="e-acc-rpt-core-2-030"></a>

### E-ACC-RPT-CORE-2-030 · Payment Ledger: filters

`report` · trigger `client` · applies to Payment Ledger · confidence high

The Payment Ledger report requires company, start date (default one month before today) and end date (default today). Optional filters are several accounts of the company, party type, several parties of that type, voucher number, against voucher number, the check `include_account_currency` and the check `group_party` (group by party); both checks start unticked.

**Evidence** [payment_ledger.js L4–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.js#L4-L38) `<module>`; [payment_ledger.js L39–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.js#L39-L93) `<module>`

---

<a id="e-acc-rpt-core-2-031"></a>

### E-ACC-RPT-CORE-2-031 · Payment Ledger: party depends on party type

`report` · trigger `client` · applies to Payment Ledger · confidence high

Changing the party type clears the party filter. Party choices are offered only when a party type is chosen and are records of that type.

**Evidence** [payment_ledger.js L39–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_ledger/payment_ledger.js#L39-L62) `<module>`

---

<a id="e-acc-rpt-core-2-032"></a>

### E-ACC-RPT-CORE-2-032 · Profit and Loss Statement: filters shared with the financial statements

`report` · trigger `client` · applies to Profit and Loss Statement · confidence high

The Profit and Loss Statement starts from the shared financial statement screen definition. That definition offers company (mandatory, user default), finance book, `filter_based_on` (Fiscal Year by default, or Date Range) with the matching start and end dates or fiscal years shown and made mandatory, periodicity (Monthly, Quarterly, Half-Yearly or Yearly, default Yearly), presentation currency (hidden when a report template is chosen), and several cost centres and projects of the company.

**Evidence** [profit_and_loss_statement.js L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.js#L4-L8) `<module>`; [financial_statements.js L419–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L419-L541) `<module>`

---

<a id="e-acc-rpt-core-2-033"></a>

### E-ACC-RPT-CORE-2-033 · Profit and Loss Statement: template, grouping and view filters

`report` · trigger `client` · applies to Profit and Loss Statement · confidence high

The report adds: `group_by_dimension` (hidden when a report template is chosen); `report_template`, limited to enabled templates (`disabled` is 0) whose report type is Profit and Loss Statement; `show_account_details`, Summary (default) or Account Breakdown, shown only with a template; `selected_view`, mandatory, Report (default), Growth or Margin; `accumulated_values`, unticked by default; `include_default_book_entries`, ticked by default; and `show_zero_values`, offered only without a template. Accounting dimension filters are added at position 10, and hidden columns are included on export.

**Evidence** [profit_and_loss_statement.js L4–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.js#L4-L66) `<module>`

---

<a id="e-acc-rpt-core-2-034"></a>

### E-ACC-RPT-CORE-2-034 · Profit and Loss Statement: choices for grouping by dimension

`report` · trigger `client` · applies to Profit and Loss Statement · confidence high

The grouping filter offers blank, Cost Center, Project and the document type of each accounting dimension returned for the user by `get_dimensions_for_user`. The dimensions are appended when the server answers.

**Evidence** [financial_statements.js L401–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L401-L415) `<module>`; [profit_and_loss_statement.js L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.js#L11-L17) `<module>`

---

<a id="e-acc-rpt-core-2-035"></a>

### E-ACC-RPT-CORE-2-035 · Profitability Analysis: filters

`report` · trigger `client` · applies to Profitability Analysis · confidence high

The report requires company, `based_on` (Cost Center by default, Project, or Accounting Dimension) and fiscal year (that of today). Optional are an accounting dimension, from date and to date (defaulting to the fiscal year start and end), finance book, `include_default_book_entries` (ticked by default) and `show_zero_values`. Choosing a basis other than Accounting Dimension clears the `accounting_dimension` filter. Changing the fiscal year to a non-empty value overwrites both dates with its start and end.

**Evidence** [profitability_analysis.js L4–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.js#L4-L56) `<module>`; [profitability_analysis.js L57–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.js#L57-L86) `<module>`

---

<a id="e-acc-rpt-core-2-036"></a>

### E-ACC-RPT-CORE-2-036 · Profitability Analysis: row presentation

`report` · trigger `client` · applies to Profitability Analysis · confidence high

Rows form a tree keyed by `account` with `parent_account` as parent, expanded to depth 3. The first column shows `account_name` and is clickable. A row without a parent, unless its `based_on` value equals project in lower case, is shown in bold; such a row is also shown in the danger colour when it has `warn_if_negative` and the value in that column is below 0.

**Evidence** [profitability_analysis.js L87–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.js#L87-L111) `<module>`; [profitability_analysis.js L133–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.js#L133-L137) `<module>`

---

<a id="e-acc-rpt-core-2-037"></a>

### E-ACC-RPT-CORE-2-037 · Profitability Analysis: drill down to Profit and Loss Statement

`report` · trigger `client` · applies to Profitability Analysis · confidence high

Clicking a row that has an `account` value opens the Profit and Loss Statement for the same company, with the start and end fiscal year both set to the fiscal year of the row, and the same finance book and default book choice. When the row basis is Cost Center the row value is passed as the cost centre filter; for every other basis it is passed as the project filter. A row without a value does nothing.

**Edge cases**

- A row of an accounting dimension basis is passed as a project filter.

**Evidence** [profitability_analysis.js L112–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.js#L112-L132) `<module>`

---

<a id="e-acc-rpt-core-2-038"></a>

### E-ACC-RPT-CORE-2-038 · Profitability Analysis: amounts carried per row

`data-model` · trigger `called-by:accumulate_values_into_parents` · applies to Profitability Analysis · confidence high

Each profitability row carries three amounts, `income`, `expense` and `gross_profit_loss` (`value_fields`). These are the amounts added into parent rows and prepared for output.

**Evidence** [profitability_analysis.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L20-L20) `<module>`; [profitability_analysis.py L150–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profitability_analysis/profitability_analysis.py#L150-L156) `accumulate_values_into_parents`

---

<a id="e-acc-rpt-core-2-039"></a>

### E-ACC-RPT-CORE-2-039 · Share Balance: filters

`report` · trigger `client` · applies to Share Balance · confidence high

The Share Balance report requires a date, defaulting to today, and can be limited to one shareholder.

**Evidence** [share_balance.js L5–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_balance/share_balance.js#L5-L21) `<module>`

---

<a id="e-acc-rpt-core-2-040"></a>

### E-ACC-RPT-CORE-2-040 · Share Ledger: filters

`report` · trigger `client` · applies to Share Ledger · confidence high

The Share Ledger report requires a date, defaulting to today, and can be limited to one shareholder.

**Evidence** [share_ledger.js L5–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/share_ledger/share_ledger.js#L5-L21) `<module>`

---

<a id="e-acc-rpt-core-2-041"></a>

### E-ACC-RPT-CORE-2-041 · Trial Balance: period, dimension and currency filters

`report` · trigger `client` · applies to Trial Balance · confidence high

The Trial Balance requires company and fiscal year (that of today). From date and to date default to the fiscal year start and end and are replaced by those of a newly chosen non-empty fiscal year. Optional filters are several cost centres and projects of the company, finance book and presentation currency. Accounting dimension filters are added at position 6.

**Evidence** [trial_balance.js L4–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.js#L4-L80) `<module>`; [trial_balance.js L130–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.js#L130-L130) `<module>`

---

<a id="e-acc-rpt-core-2-042"></a>

### E-ACC-RPT-CORE-2-042 · Trial Balance: closing entry, zero value and display checks

`report` · trigger `client` · applies to Trial Balance · confidence high

By default these checks are ticked: `with_period_closing_entry_for_opening`, `with_period_closing_entry_for_current_period`, `include_default_book_entries`, `show_net_values` (net opening and closing columns) and `show_group_accounts`. By default these are unticked: `show_zero_values` and `show_unclosed_fy_pl_balances`.

**Evidence** [trial_balance.js L81–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.js#L81-L120) `<module>`

---

<a id="e-acc-rpt-core-2-043"></a>

### E-ACC-RPT-CORE-2-043 · Trial Balance: tree presentation and export

`report` · trigger `client` · applies to Trial Balance · confidence high

Rows are shown as an account tree keyed by `account` and `parent_account`, expanded to depth 3, formatted like the financial statements, and exports include hidden columns.

**Evidence** [trial_balance.js L122–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.js#L122-L127) `<module>`

---

<a id="e-acc-rpt-core-2-044"></a>

### E-ACC-RPT-CORE-2-044 · Trial Balance: the six amounts rolled up per account

`data-model` · trigger `called-by:trial balance roll-up and row preparation` · applies to Trial Balance · confidence high

Each trial balance row carries six amounts, `opening_debit`, `opening_credit`, `debit`, `credit`, `closing_debit` and `closing_credit` (`value_fields`); totals and roll-ups iterate over exactly these.

**Evidence** [trial_balance.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L33-L40) `<module>`; [trial_balance.py L452–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L452-L475) `accumulate_values_into_parents`

---

<a id="e-acc-rpt-core-2-045"></a>

### E-ACC-RPT-CORE-2-045 · Trial Balance for Party: filters

`report` · trigger `client` · applies to Trial Balance for Party · confidence high

The report requires company, fiscal year (that of today) and party type (default Customer). From and to date default to the fiscal year start and end and follow a newly chosen fiscal year. Optional are one party, several accounts of the company and a finance book. `include_default_book_entries` and `exclude_zero_balance_parties` are ticked by default and `show_zero_values` is not.

**Evidence** [trial_balance_for_party.js L4–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.js#L4-L54) `<module>`; [trial_balance_for_party.js L68–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.js#L68-L103) `<module>`

---

<a id="e-acc-rpt-core-2-046"></a>

### E-ACC-RPT-CORE-2-046 · Trial Balance for Party: a party needs a party type

`validation` · trigger `client` · applies to Trial Balance for Party · confidence high

The party filter looks up records of the chosen party type. If a party value is present while the party type is empty, the screen refuses with a request to select the party type first.

**Refused when**

- A party is set but no party type is chosen; the user is asked to select the party type first.

**Evidence** [trial_balance_for_party.js L55–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance_for_party/trial_balance_for_party.js#L55-L67) `<module>`

---

<a id="e-acc-rpt-core-2-047"></a>

### E-ACC-RPT-CORE-2-047 · Voucher-wise Balance: filters

`report` · trigger `client` · applies to Voucher-wise Balance · confidence high

The Voucher-wise Balance report requires only the company (user default). The from date (default one month before today) and the to date (default today) are optional and may be cleared.

**Evidence** [voucher_wise_balance.js L4–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/voucher_wise_balance/voucher_wise_balance.js#L4-L29) `<module>`

---

<a id="e-acc-rpt-core-2-048"></a>

### E-ACC-RPT-CORE-2-048 · Party ledger summary: entry points and party type

`report` · trigger `report:Customer Ledger Summary, report:Supplier Ledger Summary` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

Both party ledger summaries run the same class. The Customer Ledger Summary passes party type Customer and takes the naming setting from Selling Settings `cust_master_name`; the Supplier Ledger Summary passes party type Supplier and Buying Settings `supp_master_name`. A missing from date or to date is replaced by today, and both are turned into dates.

**Settings**

- Selling Settings `cust_master_name` and Buying Settings `supp_master_name` decide whether a party name column is shown.

**Evidence** [customer_ledger_summary.py L25–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L25-L28) `PartyLedgerSummaryReport.__init__`; [customer_ledger_summary.py L521–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L521-L527) `execute`; [supplier_ledger_summary.py L10–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/supplier_ledger_summary/supplier_ledger_summary.py#L10-L15) `execute`

---

<a id="e-acc-rpt-core-2-049"></a>

### E-ACC-RPT-CORE-2-049 · Party ledger summary: order of processing and empty result

`report` · trigger `report:Customer Ledger Summary, report:Supplier Ledger Summary` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

The report first checks the filters, then selects the parties. When no party qualifies it returns no columns and no rows. Otherwise it reads the ledger entries, the set of return invoices and the adjustment amounts, reads the naming setting, builds the columns and finally the rows.

**Evidence** [customer_ledger_summary.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L30-L47) `PartyLedgerSummaryReport.run`

---

<a id="e-acc-rpt-core-2-050"></a>

### E-ACC-RPT-CORE-2-050 · Party ledger summary: filter validation

`validation` · trigger `report:Customer Ledger Summary, report:Supplier Ledger Summary` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

The report refuses to run when the to date is before the from date, or when no company is given. After these checks the tree-shaped filters are widened to include descendants.

**Refused when**

- The from date is later than the to date (date range check).
- The company filter is empty.
- The from date is later than the to date (second check inside the report).

**Evidence** [customer_ledger_summary.py L49–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L49-L57) `PartyLedgerSummaryReport.validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-2-051"></a>

### E-ACC-RPT-CORE-2-051 · Party ledger summary: tree filters expanded to all descendants

`calculation` · trigger `called-by:PartyLedgerSummaryReport.validate_filters` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

For each non-empty filter among Customer Group, Territory, Supplier Group, Sales Partner, Sales Person and Cost Center, the value is replaced by the chosen nodes plus all their descendants, with duplicates removed. A value given as one text is split at commas and each piece is trimmed. Descendants are the records strictly inside the node in the tree that the current user is allowed to list.

**Edge cases**

- A node without descendants contributes only itself.

**Porting notes**

- The result order is not defined because the values pass through a set.
- The descendant lookup is a framework function that applies the user permissions.

**Evidence** [customer_ledger_summary.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L19-L21) `<module>`; [customer_ledger_summary.py L59–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L59-L63) `PartyLedgerSummaryReport.update_hierarchical_filters`; [customer_ledger_summary.py L508–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L508-L518) `get_children`

**Tests cited** `TestCustomerLedgerSummary.test_several_group_cost_centers_include_all_their_children`

---

<a id="e-acc-rpt-core-2-052"></a>

### E-ACC-RPT-CORE-2-052 · Party ledger summary: which parties are reported

`permission` · trigger `called-by:PartyLedgerSummaryReport.run` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

The report reads from the party master the identifier, the party name, the party group and, for customers, the territory of every record that satisfies the party filters and the record-level access conditions of the current user for that party type. Only these parties appear in the report.

**Evidence** [customer_ledger_summary.py L65–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L65-L96) `PartyLedgerSummaryReport.get_party_details`

---

<a id="e-acc-rpt-core-2-053"></a>

### E-ACC-RPT-CORE-2-053 · Party ledger summary: party master filters

`report` · trigger `called-by:PartyLedgerSummaryReport.get_party_details` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

Each filter that has a value narrows the party list: `party` by identifier; `territory` by the party territory; the group filter (`customer_group` for customers, `supplier_group` for suppliers) by the party group; `payment_terms_template` against the party field `payment_terms`; `sales_partner` against `default_sales_partner`. All conditions must hold together.

**Evidence** [customer_ledger_summary.py L98–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L98-L115) `PartyLedgerSummaryReport.get_party_conditions`

---

<a id="e-acc-rpt-core-2-054"></a>

### E-ACC-RPT-CORE-2-054 · Party ledger summary: sales person filter

`report` · trigger `called-by:PartyLedgerSummaryReport.get_party_details` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

When sales persons are given, a party qualifies if it is named in a sales team row of one of those persons on the Customer master, or if it is the customer of a Sales Invoice that has such a sales team row. The invoice status is not checked in this selection.

**Edge cases**

- A draft or cancelled Sales Invoice with a matching sales team row still qualifies its customer.

**Evidence** [customer_ledger_summary.py L117–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L117-L137) `PartyLedgerSummaryReport.get_party_conditions`

---

<a id="e-acc-rpt-core-2-055"></a>

### E-ACC-RPT-CORE-2-055 · Party ledger summary: ledger entries read

`report` · trigger `called-by:PartyLedgerSummaryReport.run` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

The report reads General Ledger entries that are not cancelled (`is_cancelled` is 0, document status below 2), have the report party type and one of the selected parties, and are dated on or before the to date. No lower date limit applies, so earlier entries feed the opening balance. The entries carry posting date, party, voucher, against voucher, debit, credit (company currency) and the opening flag.

**Evidence** [customer_ledger_summary.py L331–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L331-L353) `PartyLedgerSummaryReport.get_gl_entries`

---

<a id="e-acc-rpt-core-2-056"></a>

### E-ACC-RPT-CORE-2-056 · Party ledger summary: leaving out system generated credit and debit notes

`report` · trigger `called-by:PartyLedgerSummaryReport.get_gl_entries` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

When `ignore_cr_dr_notes` is set, the report collects submitted system generated Journal Entries of the company whose type is Credit Note or Debit Note and whose posting date lies between the from date and the to date, and excludes their ledger entries. They are added to any vouchers already listed for exclusion in `voucher_no_not_in`.

**Edge cases**

- Such journals dated before the from date are not excluded and stay in the opening balance.

**Evidence** [customer_ledger_summary.py L355–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L355-L379) `PartyLedgerSummaryReport.get_gl_entries`

**Tests cited** `TestCustomerLedgerSummary.test_customer_ledger_ignore_cr_dr_filter`

---

<a id="e-acc-rpt-core-2-057"></a>

### E-ACC-RPT-CORE-2-057 · Party ledger summary: company, finance book and dimension conditions

`report` · trigger `called-by:PartyLedgerSummaryReport.get_gl_entries, PartyLedgerSummaryReport.get_party_adjustment_amounts` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

Both ledger queries of the report are limited to the company, to the given finance book (an empty finance book on the entry counts as empty text, so a chosen book shows only its own entries), to the chosen cost centres and projects, and to each filtered accounting dimension. For a tree-shaped dimension the chosen values are first widened to all nodes inside their tree range.

**Evidence** [customer_ledger_summary.py L381–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L381-L412) `PartyLedgerSummaryReport.prepare_conditions`; [accounting_dimension.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L335-L346) `get_dimension_with_children`

---

<a id="e-acc-rpt-core-2-058"></a>

### E-ACC-RPT-CORE-2-058 · Party ledger summary: return invoices

`data-model` · trigger `called-by:PartyLedgerSummaryReport.run` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

The report builds the set of submitted return invoices (`is_return` is 1) of the selected parties posted on or before the to date: Sales Invoices for customers and Purchase Invoices for suppliers. Returns posted before the from date are included, because a refund in the period can refer to them. The set is not restricted by company.

**Evidence** [customer_ledger_summary.py L414–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L414-L426) `PartyLedgerSummaryReport.get_return_invoices`

**Tests cited** `TestCustomerLedgerSummary.test_refund_of_credit_note_from_before_the_period_is_a_negative_payment`

---

<a id="e-acc-rpt-core-2-059"></a>

### E-ACC-RPT-CORE-2-059 · Party ledger summary: signed amount, opening and closing balance

`calculation` · trigger `called-by:PartyLedgerSummaryReport.get_data` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

For each ledger entry the signed amount is debit minus credit for customers and credit minus debit for suppliers, in company currency. Every entry adds to the closing balance. An entry dated before the from date, or flagged as opening (`is_opening` is Yes), also adds to the opening balance and to nothing else. Each party row starts with zero amounts, the company default currency and the party name from the master.

**Formula**

amount = debit - credit (customer) or credit - debit (supplier); closing = sum of all amounts

**Evidence** [customer_ledger_summary.py L251–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L251-L281) `PartyLedgerSummaryReport.get_data`

---

<a id="e-acc-rpt-core-2-060"></a>

### E-ACC-RPT-CORE-2-060 · Party ledger summary: invoiced, paid and return amounts in the period

`calculation` · trigger `called-by:PartyLedgerSummaryReport.get_data` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

For an entry inside the period: if its own voucher is a return invoice, the return amount increases by the negated signed amount. Else if its against voucher is a return invoice, a positive amount reduces the paid amount (a refund) and any other amount is added to the invoiced amount. Otherwise a positive amount is added to the invoiced amount and any other amount is subtracted from the paid amount, which increases it.

**Evidence** [customer_ledger_summary.py L282–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L282-L300) `PartyLedgerSummaryReport.get_data`

**Tests cited** `TestCustomerLedgerSummary.test_summary_with_return_and_payment`, `TestCustomerLedgerSummary.test_journal_voucher_against_return_invoice`

---

<a id="e-acc-rpt-core-2-061"></a>

### E-ACC-RPT-CORE-2-061 · Party ledger summary: rows shown, adjustment columns and balance side

`report` · trigger `called-by:PartyLedgerSummaryReport.get_data` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

A party is listed only when at least one of its opening, invoiced, paid, return or closing amounts is not zero. The total of its adjustment amounts is subtracted from the paid amount, and each adjustment account gets its own column value, 0 when the party has none. The balance side shows Dr for a positive and Cr for a negative closing balance for customers, the opposite for suppliers, and is blank at zero.

**Evidence** [customer_ledger_summary.py L302–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L302-L329) `PartyLedgerSummaryReport.get_data`

---

<a id="e-acc-rpt-core-2-062"></a>

### E-ACC-RPT-CORE-2-062 · Party ledger summary: vouchers examined for adjustments

`calculation` · trigger `called-by:PartyLedgerSummaryReport.run` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

Adjustments are searched only in vouchers that have a party entry dated inside the period and not flagged as opening. For those vouchers the report reads the entries of the same period that have no party, under the same company and dimension conditions. If there is no such voucher, nothing is calculated and no adjustment columns appear.

**Evidence** [customer_ledger_summary.py L428–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L428-L472) `PartyLedgerSummaryReport.get_party_adjustment_amounts`

---

<a id="e-acc-rpt-core-2-063"></a>

### E-ACC-RPT-CORE-2-063 · Party ledger summary: classifying and attributing adjustments

`calculation` · trigger `called-by:PartyLedgerSummaryReport.run` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

Within a voucher the company round off account is skipped. Party entries give an amount per party (credit minus debit for customers, debit minus credit for suppliers). Entries on accounts of type Expense Account (customers) or Income Account (suppliers) give an amount per account with the opposite sign convention. Any other entry marks the voucher as mixed. With one party, every account amount is attributed to it. With several parties, attribution happens only for exactly one adjustment account in an unmixed voucher, and then each party gets its own party amount under that account. Otherwise the voucher yields nothing.

**Edge cases**

- A voucher without both a party entry and an adjustment account yields no adjustment.

**Evidence** [customer_ledger_summary.py L428–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L428-L434) `PartyLedgerSummaryReport.get_party_adjustment_amounts`; [customer_ledger_summary.py L474–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L474-L505) `PartyLedgerSummaryReport.get_party_adjustment_amounts`

---

<a id="e-acc-rpt-core-2-064"></a>

### E-ACC-RPT-CORE-2-064 · Party ledger summary: columns

`report` · trigger `called-by:PartyLedgerSummaryReport.run` · applies to Customer Ledger Summary, Supplier Ledger Summary · confidence high

Columns are: the party (linked); the party name only when the naming setting is Naming Series; for customers the customer group and territory, for suppliers the supplier group; opening balance, invoiced amount, paid amount and Credit Note (customers) or Debit Note (suppliers); one column per adjustment account named with the prefix adj_; closing balance; a hidden currency; and the Dr/Cr side.

**Porting notes**

- The order of the adjustment columns is not defined because the accounts are held in a set.

**Evidence** [customer_ledger_summary.py L139–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L139-L186) `PartyLedgerSummaryReport.get_columns`; [customer_ledger_summary.py L187–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/customer_ledger_summary/customer_ledger_summary.py#L187-L249) `PartyLedgerSummaryReport.get_columns`

---

<a id="e-acc-rpt-core-2-065"></a>

### E-ACC-RPT-CORE-2-065 · Deferred report: run sequence and returned parts

`report` · trigger `report:Deferred Revenue and Expense` · applies to Deferred Revenue and Expense · confidence high

The report builds the period list, reads the invoice lines, adds simulated future postings only when `with_upcoming_postings` is set, and totals the periods. It returns columns, rows, an empty message and a chart.

**Evidence** [deferred_revenue_and_expense.py L486–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L486-L496) `Deferred_Revenue_and_Expense_Report.run`; [deferred_revenue_and_expense.py L499–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L499-L508) `execute`; [deferred_revenue_and_expense.py L381–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L381-L386) `Deferred_Revenue_and_Expense_Report.estimate_future`

---

<a id="e-acc-rpt-core-2-066"></a>

### E-ACC-RPT-CORE-2-066 · Deferred report: defaults when no filters are given and recognition method

`defaulting` · trigger `report:Deferred Revenue and Expense` · applies to Deferred Revenue and Expense · confidence medium

Without filters the report uses the user default company, the current fiscal year for both year filters and for the start and end dates, filtering by Fiscal Year, Monthly periodicity, type Revenue and upcoming postings on. In every case it reads `book_deferred_entries_based_on` from Accounts Settings.

**Settings**

- Accounts Settings `book_deferred_entries_based_on` chooses the estimation method for future postings.

**Open questions**

- The default branch passes the result of the fiscal year lookup as the record name; whether it works was not run.

**Evidence** [deferred_revenue_and_expense.py L257–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L257-L288) `Deferred_Revenue_and_Expense_Report.__init__`

---

<a id="e-acc-rpt-core-2-067"></a>

### E-ACC-RPT-CORE-2-067 · Deferred report: period buckets

`calculation` · trigger `called-by:Deferred_Revenue_and_Expense_Report.run` · applies to Deferred Revenue and Expense · confidence high

The report periods come from the shared period list function with the from and to fiscal years, the start and end dates, the filter basis, the periodicity and the company. Period length is 12, 6, 3 or 1 months; each period ends the day before the next begins and the last is cut at the range end. For a Date Range with Monthly periodicity the first period ends at the end of the start month. Each period key comes from the month and year of its end date.

**Evidence** [deferred_revenue_and_expense.py L290–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L290-L302) `Deferred_Revenue_and_Expense_Report.get_period_list`; [financial_statements.py L236–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L236-L258) `get_period_list`; [financial_statements.py L273–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L273-L277) `get_period_list`

---

<a id="e-acc-rpt-core-2-068"></a>

### E-ACC-RPT-CORE-2-068 · Deferred report: invoice lines selected

`report` · trigger `called-by:Deferred_Revenue_and_Expense_Report.run` · applies to Deferred Revenue and Expense · confidence high

With type Revenue the report reads Sales Invoice lines flagged `enable_deferred_revenue`; with type Expense, Purchase Invoice lines flagged `enable_deferred_expense`. The invoice must be submitted and belong to the company, and the current user record-level access conditions on the invoice type apply. A line qualifies when the first period start lies between its service start and end dates, or its service start date lies between the first period start and the last period end.

**Evidence** [deferred_revenue_and_expense.py L312–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L312-L330) `Deferred_Revenue_and_Expense_Report.get_invoices`; [deferred_revenue_and_expense.py L350–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L350-L371) `Deferred_Revenue_and_Expense_Report.get_invoices`

---

<a id="e-acc-rpt-core-2-069"></a>

### E-ACC-RPT-CORE-2-069 · Deferred report: ledger postings joined to a line

`report` · trigger `called-by:Deferred_Revenue_and_Expense_Report.run` · applies to Deferred Revenue and Expense · confidence high

Each line is left-joined to non-cancelled General Ledger entries whose voucher detail equals the line and whose account is the line deferred account, grouped by invoice, line and posting date with summed debit and credit, ordered by posting date. A line without postings is still listed. The rows are then grouped into one object per invoice.

**Porting notes**

- The invoices are iterated from a set, so their order in the output is not defined.

**Evidence** [deferred_revenue_and_expense.py L326–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L326-L349) `Deferred_Revenue_and_Expense_Report.get_invoices`; [deferred_revenue_and_expense.py L365–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L365-L379) `Deferred_Revenue_and_Expense_Report.get_invoices`

---

<a id="e-acc-rpt-core-2-070"></a>

### E-ACC-RPT-CORE-2-070 · Deferred report: line object and last posted date

`data-model` · trigger `called-by:Deferred_Invoice.__init__` · applies to Deferred Revenue and Expense · confidence high

A line takes its name, service dates and company-currency net amount (`base_net_amount`) from its first row. It is a sale line when that row has a deferred revenue account, else a purchase line when it has a deferred expense account. The last entry date is the posting date of the last row, in query order, whose amount is not zero.

**Evidence** [deferred_revenue_and_expense.py L20–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L20-L46) `Deferred_Item.__init__`

---

<a id="e-acc-rpt-core-2-071"></a>

### E-ACC-RPT-CORE-2-071 · Deferred report: invoice object

`data-model` · trigger `called-by:Deferred_Revenue_and_Expense_Report.get_invoices` · applies to Deferred Revenue and Expense · confidence high

An invoice takes its posting date from its first row, its type Sales or Purchase from the deferred account present, builds one line object per distinct item line and sums their `base_net_amount` as the invoice amount.

**Evidence** [deferred_revenue_and_expense.py L193–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L193-L218) `Deferred_Invoice.__init__`

---

<a id="e-acc-rpt-core-2-072"></a>

### E-ACC-RPT-CORE-2-072 · Deferred report: sign of a posting and booked total

`calculation` · trigger `called-by:Deferred_Item` · applies to Deferred Revenue and Expense · confidence high

The amount of a posting is debit minus credit for both sale and purchase lines, and 0 for a line of neither kind. Recognition of deferred revenue therefore shows as positive and recognition of deferred expense as negative. The booked total of a line is the sum of these amounts over all its postings, including simulated ones already added.

**Evidence** [deferred_revenue_and_expense.py L61–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L61-L69) `Deferred_Item.get_amount`; [deferred_revenue_and_expense.py L71–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L71-L79) `Deferred_Item.get_item_total`

**Tests cited** `TestDeferredRevenueAndExpense.test_deferred_expense`

---

<a id="e-acc-rpt-core-2-073"></a>

### E-ACC-RPT-CORE-2-073 · Deferred report: choice of estimation method

`calculation` · trigger `called-by:Deferred_Item.simulate_future_posting` · applies to Deferred Revenue and Expense · confidence high

When `book_deferred_entries_based_on` is Months the estimate for a forecast period is computed by months, otherwise by days.

**Settings**

- Accounts Settings `book_deferred_entries_based_on`.

**Evidence** [deferred_revenue_and_expense.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L81-L92) `Deferred_Item.calculate_amount`

---

<a id="e-acc-rpt-core-2-074"></a>

### E-ACC-RPT-CORE-2-074 · Deferred report: estimate by months

`calculation` · trigger `called-by:Deferred_Item.calculate_amount` · applies to Deferred Revenue and Expense · confidence high

The calendar month count of the service period is scaled by the share of the service days within the full calendar months it touches, and rounded to 1 decimal. If this is zero, the estimate is the line net amount less the booked total. Otherwise the estimate is the net amount divided by that month count, reduced to the unbooked remainder if adding it to the booked total would exceed the net amount. If the forecast period is not made of whole months, the estimate is multiplied by the period day share of its calendar months, rounded to 1 decimal.

**Edge cases**

- For purchase lines the booked total is negative, so the cap to the remainder does not limit the estimate and the zero-month remainder exceeds the net amount.

**Formula**

total_months = 12 x (end year - start year) + end month - start month + 1; actual_months = round(total_months x days(start, end) / days(first day of start month, last day of end month), 1); estimate = base_net_amount / actual_months

**Evidence** [deferred_revenue_and_expense.py L94–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L94-L122) `Deferred_Item.calculate_monthly_amount`

**Tests cited** `TestDeferredRevenueAndExpense.test_zero_months`

---

<a id="e-acc-rpt-core-2-075"></a>

### E-ACC-RPT-CORE-2-075 · Deferred report: estimate by days

`calculation` · trigger `called-by:Deferred_Item.calculate_amount` · applies to Deferred Revenue and Expense · confidence high

The estimate is the line net amount times the days in the forecast period divided by the days in the service period, both counted including both ends. If adding it to the booked total would exceed the net amount, it is reduced to the net amount less the booked total. No rounding to currency precision is applied.

**Edge cases**

- The cap does not limit purchase lines, whose booked total is negative.

**Formula**

estimate = base_net_amount x (period days) / (service days)

**Evidence** [deferred_revenue_and_expense.py L124–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L124-L135) `Deferred_Item.calculate_days_amount`

---

<a id="e-acc-rpt-core-2-076"></a>

### E-ACC-RPT-CORE-2-076 · Deferred report: simulated future postings

`calculation` · trigger `called-by:Deferred_Invoice.estimate_future` · applies to Deferred Revenue and Expense · confidence high

For every line of every invoice the forecast starts the day after the last entry date, or at the service start date when nothing was booked. If that day is not after the service end date, monthly periods are built from it to the service end date, ignoring fiscal year records, and one simulated posting per period is appended, dated at the period end. Later estimates in the same run count earlier simulated amounts as booked.

**Evidence** [deferred_revenue_and_expense.py L150–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L150-L172) `Deferred_Item.simulate_future_posting`; [deferred_revenue_and_expense.py L236–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L236-L240) `Deferred_Invoice.estimate_future`

**Tests cited** `TestDeferredRevenueAndExpense.test_forecast_includes_first_service_day`, `TestDeferredRevenueAndExpense.test_forecast_one_day_service`, `TestDeferredRevenueAndExpense.test_forecast_beyond_last_fiscal_year`

---

<a id="e-acc-rpt-core-2-077"></a>

### E-ACC-RPT-CORE-2-077 · Deferred report: form of a simulated posting

`data-model` · trigger `called-by:Deferred_Item.simulate_future_posting` · applies to Deferred Revenue and Expense · confidence high

A simulated posting is marked not posted. Its amount is placed in debit for a sale line and in credit for a purchase line, so that it reads with the same sign as a real recognition posting.

**Evidence** [deferred_revenue_and_expense.py L137–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L137-L148) `Deferred_Item.make_dummy_gle`

---

<a id="e-acc-rpt-core-2-078"></a>

### E-ACC-RPT-CORE-2-078 · Deferred report: period totals of a line

`calculation` · trigger `called-by:Deferred_Invoice.calculate_invoice_revenue_expense_for_period` · applies to Deferred Revenue and Expense · confidence high

For each report period the total of a line is the sum of the posting amounts dated from the period start to the period end inclusive, simulated ones included; the actual figure counts only postings marked posted. Postings outside all periods are ignored.

**Porting notes**

- A line without postings has no posting date; the date helper then yields today, which changes nothing because its amount is zero.

**Evidence** [deferred_revenue_and_expense.py L174–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L174-L189) `Deferred_Item.calculate_item_revenue_expense_for_period`

---

<a id="e-acc-rpt-core-2-079"></a>

### E-ACC-RPT-CORE-2-079 · Deferred report: invoice and report totals

`calculation` · trigger `called-by:Deferred_Revenue_and_Expense_Report.run` · applies to Deferred Revenue and Expense · confidence high

The period total and actual of an invoice are the sums over its lines, and the report total and actual are the sums over the invoices, period by period, starting from zero.

**Evidence** [deferred_revenue_and_expense.py L220–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L220-L234) `Deferred_Invoice.calculate_invoice_revenue_expense_for_period`; [deferred_revenue_and_expense.py L388–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L388-L401) `Deferred_Revenue_and_Expense_Report.calculate_revenue_and_expense`

---

<a id="e-acc-rpt-core-2-080"></a>

### E-ACC-RPT-CORE-2-080 · Deferred report: rows

`report` · trigger `report:Deferred Revenue and Expense` · applies to Deferred Revenue and Expense · confidence high

For each invoice an unindented row shows the invoice, its amount and its period totals, followed by one indented row per line with the item name, service dates, net amount and period totals. After an empty row comes a total row, named Total Deferred Income for Revenue and Total Deferred Expense for Expense, with the sum of invoice amounts and the report period totals.

**Evidence** [deferred_revenue_and_expense.py L48–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L48-L59) `Deferred_Item.report_data`; [deferred_revenue_and_expense.py L242–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L242-L253) `Deferred_Invoice.report_data`; [deferred_revenue_and_expense.py L435–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L435-L459) `Deferred_Revenue_and_Expense_Report.generate_report_data`

---

<a id="e-acc-rpt-core-2-081"></a>

### E-ACC-RPT-CORE-2-081 · Deferred report: columns and chart

`report` · trigger `report:Deferred Revenue and Expense` · applies to Deferred Revenue and Expense · confidence high

Columns are name, service start date, service end date, amount and one currency column per period, all read only. The chart shows the actual figure per period as bars named Actual Posting and, only when upcoming postings are included, the period total as a line named Expected.

**Evidence** [deferred_revenue_and_expense.py L403–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L403-L433) `Deferred_Revenue_and_Expense_Report.get_columns`; [deferred_revenue_and_expense.py L461–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L461-L484) `Deferred_Revenue_and_Expense_Report.prepare_chart`

---

<a id="e-acc-rpt-core-2-082"></a>

### E-ACC-RPT-CORE-2-082 · Dimension balance: validation of fiscal year and dates

`validation` · trigger `report:Dimension-wise Accounts Balance Report` · applies to Dimension-wise Accounts Balance Report · confidence high

The report applies the trial balance filter checks. A fiscal year is required and must exist. Empty from and to dates default to the fiscal year start and end. A from date later than the to date is refused. A from date outside the fiscal year is replaced by the year start with a message, and a to date outside it by the year end with a message.

**Refused when**

- No fiscal year is given.
- The fiscal year does not exist.
- The from date is later than the to date.

**Evidence** [dimension_wise_accounts_balance_report.py L18–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L18-L20) `execute`; [trial_balance.py L69–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L69-L110) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestDimensionWiseAccountsBalance.test_requires_fiscal_year`

---

<a id="e-acc-rpt-core-2-083"></a>

### E-ACC-RPT-CORE-2-083 · Dimension balance: dimension values become columns

`report` · trigger `report:Dimension-wise Accounts Balance Report` · applies to Dimension-wise Accounts Balance Report · confidence high

The columns are the records of the chosen dimension type that the current user may list, restricted to the company when the type has a company field. If there are none, the report returns nothing. Otherwise the columns are account, a hidden currency, one currency column per dimension record and a total.

**Evidence** [dimension_wise_accounts_balance_report.py L18–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L18-L28) `execute`; [dimension_wise_accounts_balance_report.py L191–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L191-L198) `get_dimensions`; [dimension_wise_accounts_balance_report.py L201–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L201-L240) `get_columns`

**Tests cited** `TestDimensionWiseAccountsBalance.test_user_sees_only_permitted_dimension_values`

---

<a id="e-acc-rpt-core-2-084"></a>

### E-ACC-RPT-CORE-2-084 · Dimension balance: account tree and assembly of rows

`report` · trigger `called-by:execute` · applies to Dimension-wise Accounts Balance Report · confidence high

All accounts of the company are read in tree order; if there are none no data is produced. They are arranged parent first to a depth of 20 and siblings are sorted. Ledger amounts are read for every account of the company, added per dimension, rolled into parents, turned into rows and finally stripped of zero rows.

**Evidence** [dimension_wise_accounts_balance_report.py L31–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L31-L74) `get_data`; [financial_statements.py L575–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L575-L596) `filter_accounts`

---

<a id="e-acc-rpt-core-2-085"></a>

### E-ACC-RPT-CORE-2-085 · Dimension balance: ledger entries counted

`report` · trigger `called-by:get_data` · applies to Dimension-wise Accounts Balance Report · confidence high

Entries counted are those of the company accounts whose dimension field holds one of the listed records, dated from the from date to the to date inclusive, not cancelled, whose finance book is empty or equals the chosen one, and whose voucher type is not Period Closing Voucher. Opening entries are not treated separately.

**Edge cases**

- The company default finance book is loaded when `include_default_book_entries` is set but the query does not use it.

**Evidence** [dimension_wise_accounts_balance_report.py L77–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L77-L94) `set_gl_entries_by_account`; [dimension_wise_accounts_balance_report.py L95–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L95-L118) `set_gl_entries_by_account`; [dimension_wise_accounts_balance_report.py L183–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L183-L188) `get_condition`

**Tests cited** `TestDimensionWiseAccountsBalance.test_finance_book_filter`, `TestDimensionWiseAccountsBalance.test_period_closing_entries_are_excluded`

---

<a id="e-acc-rpt-core-2-086"></a>

### E-ACC-RPT-CORE-2-086 · Dimension balance: amount per account and dimension

`calculation` · trigger `called-by:get_data` · applies to Dimension-wise Accounts Balance Report · confidence high

Each entry adds debit minus credit, in company currency, to the column of its dimension record on its account. An entry whose account cannot be found stops the report with a message naming the account.

**Refused when**

- A ledger entry refers to an account that is not among the loaded accounts.

**Formula**

column = sum(debit - credit)

**Evidence** [dimension_wise_accounts_balance_report.py L121–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L121-L136) `format_gl_entries`

---

<a id="e-acc-rpt-core-2-087"></a>

### E-ACC-RPT-CORE-2-087 · Dimension balance: roll-up into parent accounts

`calculation` · trigger `called-by:get_data` · applies to Dimension-wise Accounts Balance Report · confidence high

Accounts are processed from last to first, and each account adds its amount in every dimension column to its parent account.

**Evidence** [dimension_wise_accounts_balance_report.py L173–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L173-L180) `accumulate_values_into_parents`

**Tests cited** `TestDimensionWiseAccountsBalance.test_dimension_column_and_rollup`

---

<a id="e-acc-rpt-core-2-088"></a>

### E-ACC-RPT-CORE-2-088 · Dimension balance: row values, zero cutoff and total

`calculation` · trigger `called-by:get_data` · applies to Dimension-wise Accounts Balance Report · confidence high

Each dimension value is rounded to 3 decimals. A value whose absolute size reaches the zero cutoff of the company currency marks the row as having a value and is added to the row total; smaller values are not added. The cutoff is 0.5 divided by the currency fraction units, taken as 100 when not set. The account label is the account number and name joined by a hyphen when there is a number.

**Evidence** [dimension_wise_accounts_balance_report.py L139–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L139-L170) `prepare_data`; [utils.py L1355–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1355-L1357) `get_zero_cutoff`; [utils.py L1337–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1337-L1344) `get_fraction_units`

---

<a id="e-acc-rpt-core-2-089"></a>

### E-ACC-RPT-CORE-2-089 · Dimension balance: hiding accounts without values

`report` · trigger `called-by:get_data` · applies to Dimension-wise Accounts Balance Report · confidence high

Only accounts that have a value in some dimension, together with all their ancestor accounts, are kept in the output.

**Evidence** [dimension_wise_accounts_balance_report.py L72–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/dimension_wise_accounts_balance_report/dimension_wise_accounts_balance_report.py#L72-L74) `get_data`; [financial_statements.py L516–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L516-L538) `filter_out_zero_value_rows`

---

<a id="e-acc-rpt-core-2-090"></a>

### E-ACC-RPT-CORE-2-090 · Financial Ratios: period setup and columns

`report` · trigger `report:Financial Ratios` · applies to Financial Ratios · confidence high

The report always filters by fiscal year. Missing start and end dates are taken from the start of the from fiscal year and the end of the to fiscal year. The period list is built with the chosen periodicity, and the columns are a ratio name followed by one number column per period.

**Evidence** [financial_ratios.py L91–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L91-L110) `execute`; [financial_ratios.py L113–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L113-L120) `setup_filters`; [financial_ratios.py L123–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L123-L145) `get_columns`

---

<a id="e-acc-rpt-core-2-091"></a>

### E-ACC-RPT-CORE-2-091 · Financial Ratios: balance sheet and profit and loss source data

`report` · trigger `called-by:get_ratios_data` · applies to Financial Ratios · confidence high

Asset accounts (normal side Debit) and Liability accounts (normal side Credit) are loaded with balances accumulated from the beginning of the books up to each period end. Income (Credit) and Expense (Debit) accounts are loaded for each period alone, limited to the current range, with period closing entries ignored. Equity accounts are not loaded.

**Evidence** [financial_ratios.py L201–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L201-L233) `get_gl_data`; [financial_statements.py L353–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L353-L363) `get_data`; [financial_statements.py L374–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L374-L390) `get_data`

**Tests cited** `TestFinancialRatios.test_income_is_for_the_selected_year_only`, `TestFinancialRatios.test_income_survives_closing_the_selected_year`

---

<a id="e-acc-rpt-core-2-092"></a>

### E-ACC-RPT-CORE-2-092 · Financial Ratios: choosing the accounts of a ratio group

`calculation` · trigger `called-by:update_balances` · applies to Financial Ratios · confidence high

The accounts of a group are the outermost group accounts whose account type equals the group name, that is, typed groups with no typed group above them. If there are none and the group is in the fallback table, the matching ledgers are used instead. Otherwise the group is empty.

**Evidence** [financial_ratios.py L341–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L341-L350) `get_group_accounts`; [financial_ratios.py L353–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L353-L363) `is_outermost_group_of_type`

**Tests cited** `TestFinancialRatios.test_fixed_asset_turnover_combines_groups_of_same_type`, `TestFinancialRatios.test_direct_expense_combines_groups_of_same_type`

---

<a id="e-acc-rpt-core-2-093"></a>

### E-ACC-RPT-CORE-2-093 · Financial Ratios: fallback ledger selection

`calculation` · trigger `called-by:get_group_accounts` · applies to Financial Ratios · confidence high

The fallback takes every non-group account that matches the group: an account that has a category matches only if the category is in the group list, and one without a category matches by account type. When the group allows the whole root and no account of the company has any of its categories, the group accounts without a parent are taken instead.

**Evidence** [financial_ratios.py L22–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L22-L33) `GroupLedgers.get_accounts`; [financial_ratios.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L35-L42) `GroupLedgers.has_category_accounts`; [financial_ratios.py L44–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L44-L47) `GroupLedgers.matches`

**Tests cited** `TestFinancialRatios.test_ratios_on_standard_chart_without_group_account_types`, `TestFinancialRatios.test_category_takes_precedence_over_account_type`, `TestFinancialRatios.test_net_sales_are_total_income_without_revenue_category`

---

<a id="e-acc-rpt-core-2-094"></a>

### E-ACC-RPT-CORE-2-094 · Financial Ratios: account category inherited from parents

`calculation` · trigger `called-by:GroupLedgers.get_accounts` · applies to Financial Ratios · confidence high

An account without its own account category takes the category of its nearest ancestor that has one, searching only among the accounts loaded for that root type; without such an ancestor it has none.

**Evidence** [financial_ratios.py L366–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L366-L379) `get_account_categories`; [financial_ratios.py L382–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L382-L386) `get_inherited_category`

**Tests cited** `TestFinancialRatios.test_ledger_takes_category_of_its_parent_group`

---

<a id="e-acc-rpt-core-2-095"></a>

### E-ACC-RPT-CORE-2-095 · Financial Ratios: figures taken per period

`calculation` · trigger `called-by:get_ratios_data` · applies to Financial Ratios · confidence high

For each period the report derives: current assets and fixed assets from the Asset data; current liabilities from the Liability data; cost of goods sold and direct expense from the Expense data; and net sales (group name Direct Income) from the Income data. Each is the sum of the period value of the accounts of its group. The total of assets, liabilities, income or expense is the period value of the top group account of that root (a group without a parent); if there are several the last one wins.

**Evidence** [financial_ratios.py L148–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L148-L198) `get_ratios_data`; [financial_ratios.py L322–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L322-L333) `update_balances`

**Tests cited** `TestFinancialRatios.test_other_income_is_not_sales_in_a_year_without_sales`

---

<a id="e-acc-rpt-core-2-096"></a>

### E-ACC-RPT-CORE-2-096 · Financial Ratios: cost of goods sold and quick assets

`calculation` · trigger `called-by:get_ratios_data` · applies to Financial Ratios · confidence high

Cost of goods sold is the sum over every expense account whose account type is Cost of Goods Sold, group accounts included; it does not use the group selection. Quick assets are the sum over non-group asset accounts of type Bank, Cash or Receivable, taken during the current asset pass.

**Edge cases**

- If a group account and its children both carry the cost of goods sold type, the amounts are counted more than once.
- A figure with no matching account is absent and is read as zero by the ratios.

**Evidence** [financial_ratios.py L328–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L328-L338) `update_balances`; [financial_ratios.py L165–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L165-L176) `get_ratios_data`

---

<a id="e-acc-rpt-core-2-097"></a>

### E-ACC-RPT-CORE-2-097 · Financial Ratios: liquidity ratios

`calculation` · trigger `called-by:get_ratios_data` · applies to Financial Ratios · confidence high

Under a heading for liquidity ratios, the current ratio is current assets divided by current liabilities and the quick ratio is quick assets divided by current liabilities, rounded to the System Settings `float_precision`.

**Formula**

current = CA / CL; quick = QA / CL

**Evidence** [financial_ratios.py L236–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L236-L249) `add_liquidity_ratios`

---

<a id="e-acc-rpt-core-2-098"></a>

### E-ACC-RPT-CORE-2-098 · Financial Ratios: solvency and profitability ratios

`calculation` · trigger `called-by:get_ratios_data` · applies to Financial Ratios · confidence high

With profit after tax as total income minus total expense and shareholder funds as total assets minus total liabilities: debt equity is liabilities over funds; gross profit is net sales minus cost of goods sold, over net sales; net profit is profit over net sales; return on assets is profit over total assets; return on equity is profit over funds. They are listed in the order debt equity, gross profit, net profit, return on assets, return on equity, as plain quotients, not percentages.

**Evidence** [financial_ratios.py L252–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L252-L281) `add_solvency_ratios`

---

<a id="e-acc-rpt-core-2-099"></a>

### E-ACC-RPT-CORE-2-099 · Financial Ratios: average balances

`calculation` · trigger `called-by:add_turnover_ratios` · applies to Financial Ratios · confidence high

For the account types Receivable, Payable and Stock the average of a period is the mean of the balance on the day before the period start and the balance at the period end, in company currency, rounded to the float precision.

**Formula**

average = (opening balance + closing balance) / 2

**Evidence** [financial_ratios.py L284–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L284-L294) `add_turnover_ratios`; [financial_ratios.py L389–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L389-L409) `avg_ratio_balance`

**Tests cited** `TestFinancialRatios.test_average_debtors_in_company_currency`

---

<a id="e-acc-rpt-core-2-100"></a>

### E-ACC-RPT-CORE-2-100 · Financial Ratios: balance read for an account type

`calculation` · trigger `called-by:avg_ratio_balance` · applies to Financial Ratios · confidence medium

The balance of an account type is the sum of debit minus credit, each rounded to the currency precision, over non-cancelled ledger entries of the company non-group accounts of that type, dated on or before the date, with an empty finance book. A date before every fiscal year gives 0.0.

**Open questions**

- With no account of the type the account list is empty; the resulting query was not run.

**Evidence** [utils.py L226–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L226-L248) `get_balance_on`; [utils.py L288–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L288-L301) `get_balance_on`; [utils.py L309–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L309-L343) `get_balance_on`; [financial_ratios.py L395–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L395-L406) `avg_ratio_balance`

---

<a id="e-acc-rpt-core-2-101"></a>

### E-ACC-RPT-CORE-2-101 · Financial Ratios: turnover ratios

`calculation` · trigger `called-by:get_ratios_data` · applies to Financial Ratios · confidence high

Fixed asset turnover is net sales over fixed assets; debtor turnover is net sales over average receivables; creditor turnover is direct expense over average payables, the payable balance being negated to a positive credit figure; inventory turnover is cost of goods sold over average stock.

**Evidence** [financial_ratios.py L284–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L284-L309) `add_turnover_ratios`

**Tests cited** `TestFinancialRatios.test_fixed_asset_turnover_uses_net_fixed_assets`

---

<a id="e-acc-rpt-core-2-102"></a>

### E-ACC-RPT-CORE-2-102 · Financial Ratios: division rule

`calculation` · trigger `called-by:add_liquidity_ratios, add_solvency_ratios, add_turnover_ratios` · applies to Financial Ratios · confidence high

A ratio is 0 when its denominator is zero or empty; otherwise it is the value divided by the denominator, rounded to the given precision.

**Evidence** [financial_ratios.py L412–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L412-L415) `calculate_ratio`

---

<a id="e-acc-rpt-core-2-103"></a>

### E-ACC-RPT-CORE-2-103 · Ledger comparison: entry and run order

`report` · trigger `report:General and Payment Ledger Comparison` · applies to General and Payment Ledger Comparison · confidence high

The report refuses a start date later than the end date. It then collects the accounts, applies the account filter, reads both ledgers, compares them, removes parties the user may not see and returns columns and differences.

**Refused when**

- The start date is later than the end date.

**Evidence** [general_and_payment_ledger_comparison.py L419–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L419-L427) `execute`; [general_and_payment_ledger_comparison.py L406–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L406-L416) `General_Payment_Ledger_Comparison.run`; [general_and_payment_ledger_comparison.py L20–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L20-L23) `General_Payment_Ledger_Comparison.__init__`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-2-104"></a>

### E-ACC-RPT-CORE-2-104 · Ledger comparison: accounts examined

`report` · trigger `called-by:General_Payment_Ledger_Comparison.run` · applies to General and Payment Ledger Comparison · confidence high

By default all company accounts of type Receivable form one set and all of type Payable another. When accounts are filtered, the sets are rebuilt from the chosen accounts: Receivable ones go to the first set and every other account, whatever its type, goes to the payable set.

**Evidence** [general_and_payment_ledger_comparison.py L25–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L25-L46) `General_Payment_Ledger_Comparison.get_accounts`; [general_and_payment_ledger_comparison.py L48–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L48-L59) `General_Payment_Ledger_Comparison.generate_filters`

---

<a id="e-acc-rpt-core-2-105"></a>

### E-ACC-RPT-CORE-2-105 · Ledger comparison: General Ledger balances

`calculation` · trigger `called-by:General_Payment_Ledger_Comparison.run` · applies to General and Payment Ledger Comparison · confidence high

For each non-empty account set, General Ledger entries of the company that are not cancelled are filtered by voucher number, date range, party type and party when given, and summed per company, account, voucher type, voucher, party type, party and against voucher type and number. An empty against voucher is replaced by the entry own voucher. Receivables are debit minus credit and payables credit minus debit, in company and in account currency.

**Evidence** [general_and_payment_ledger_comparison.py L61–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L61-L95) `General_Payment_Ledger_Comparison.get_gle`; [general_and_payment_ledger_comparison.py L97–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L97-L128) `General_Payment_Ledger_Comparison.get_gle`

---

<a id="e-acc-rpt-core-2-106"></a>

### E-ACC-RPT-CORE-2-106 · Ledger comparison: Payment Ledger balances

`calculation` · trigger `called-by:General_Payment_Ledger_Comparison.run` · applies to General and Payment Ledger Comparison · confidence high

Payment Ledger entries of the company that are not delinked, on the same accounts and with the same voucher, date and party filters, are summed per the same eight attributes, taking `amount` and `amount_in_account_currency` as they are.

**Edge cases**

- An account set with no accounts is not queried in either ledger.

**Evidence** [general_and_payment_ledger_comparison.py L130–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L130-L182) `General_Payment_Ledger_Comparison.get_ple`

---

<a id="e-acc-rpt-core-2-107"></a>

### E-ACC-RPT-CORE-2-107 · Ledger comparison: reconciled payments moved to the unallocated row

`calculation` · trigger `called-by:General_Payment_Ledger_Comparison.compare` · applies to General and Payment Ledger Comparison · confidence high

Reconciliation re-points payment ledger rows to invoices while the general ledger entry stays unallocated. A payment ledger row whose identity does not exist in the general ledger, but whose version pointing at its own voucher does, is counted under that version. Amounts falling on the same identity are added and rounded to 9 decimals.

**Evidence** [general_and_payment_ledger_comparison.py L210–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L210-L227) `General_Payment_Ledger_Comparison.fold_reconciled_allocations`

**Tests cited** `TestGeneralAndPaymentLedger.test_payment_reconciled_to_invoice_is_not_reported`, `TestGeneralAndPaymentLedger.test_payment_applied_to_another_invoice_in_payment_ledger`

---

<a id="e-acc-rpt-core-2-108"></a>

### E-ACC-RPT-CORE-2-108 · Ledger comparison: which rows are reported

`calculation` · trigger `called-by:General_Payment_Ledger_Comparison.run` · applies to General and Payment Ledger Comparison · confidence high

Balances of both account sets are pooled per ledger. A row is a difference unless the other ledger has a row with the same identity and exactly the same two amounts; no tolerance is applied. Differences are keyed by identity and carry the general ledger amounts and the payment ledger amounts. A row found only in the payment ledger shows zero general ledger amounts, and one found only in the general ledger has no payment ledger amounts.

**Evidence** [general_and_payment_ledger_comparison.py L184–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L184-L208) `General_Payment_Ledger_Comparison.compare`

**Tests cited** `TestGeneralAndPaymentLedger.test_01_basic_report_functionality`

---

<a id="e-acc-rpt-core-2-109"></a>

### E-ACC-RPT-CORE-2-109 · Ledger comparison: party access restriction

`permission` · trigger `called-by:General_Payment_Ledger_Comparison.run` · applies to General and Payment Ledger Comparison · confidence high

A difference is shown only if it has a party type the user may read and its party is one the user may list. Rows with an empty party type are removed.

**Evidence** [general_and_payment_ledger_comparison.py L229–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L229-L233) `General_Payment_Ledger_Comparison.remove_restricted_parties`; [general_and_payment_ledger_comparison.py L235–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L235-L246) `General_Payment_Ledger_Comparison.get_permitted_parties`

**Tests cited** `TestGeneralAndPaymentLedger.test_rows_limited_to_permitted_parties`

---

<a id="e-acc-rpt-core-2-110"></a>

### E-ACC-RPT-CORE-2-110 · Ledger comparison: account currencies of the rows

`report` · trigger `called-by:General_Payment_Ledger_Comparison.generate_data` · applies to General and Payment Ledger Comparison · confidence high

The account currencies of all reported accounts are read in one query, and each difference row carries its identity attributes, both company-currency balances, the account currency and both account-currency balances.

**Evidence** [general_and_payment_ledger_comparison.py L248–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L248-L258) `General_Payment_Ledger_Comparison.get_account_currencies`; [general_and_payment_ledger_comparison.py L260–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L260-L282) `General_Payment_Ledger_Comparison.generate_data`

**Tests cited** `TestGeneralAndPaymentLedger.test_account_currencies_fetched_in_one_query`

---

<a id="e-acc-rpt-core-2-111"></a>

### E-ACC-RPT-CORE-2-111 · Ledger comparison: columns

`report` · trigger `report:General and Payment Ledger Comparison` · applies to General and Payment Ledger Comparison · confidence high

Columns are company, account, voucher type and number, party type and party, against voucher type and number, general ledger and payment ledger balance in company currency, and the same two balances in account currency.

**Evidence** [general_and_payment_ledger_comparison.py L284–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L284-L344) `General_Payment_Ledger_Comparison.get_columns`; [general_and_payment_ledger_comparison.py L346–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_and_payment_ledger_comparison/general_and_payment_ledger_comparison.py#L346-L404) `General_Payment_Ledger_Comparison.get_columns`

---

<a id="e-acc-rpt-core-2-112"></a>

### E-ACC-RPT-CORE-2-112 · General Ledger: entry and processing order

`report` · trigger `report:General Ledger, called-by:process_statement_of_accounts` · applies to General Ledger · confidence high

Without filters the report returns nothing. Otherwise it loads the name and group flag of all accounts, parses the party list, validates the filters and the parties, fixes the currencies, builds the columns and then the rows. The Process Statement Of Accounts document calls the same entry point.

**Evidence** [general_ledger.py L34–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L34-L59) `execute`; [process_statement_of_accounts.py L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L22-L22) `<module>`

---

<a id="e-acc-rpt-core-2-113"></a>

### E-ACC-RPT-CORE-2-113 · General Ledger: printing in account currency needs an account

`validation` · trigger `report:General Ledger` · applies to General Ledger · confidence high

When the caller sets `print_in_account_currency` and no account is chosen, the report is refused.

**Refused when**

- Printing in account currency is asked for without an account.

**Evidence** [general_ledger.py L40–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L40-L41) `execute`

---

<a id="e-acc-rpt-core-2-114"></a>

### E-ACC-RPT-CORE-2-114 · General Ledger: mandatory filters, accounts and date range

`validation` · trigger `report:General Ledger, called-by:process_statement_of_accounts` · applies to General Ledger · confidence high

Company, from date and to date are required. Each chosen account (a JSON list) must exist. The from date may not be later than the to date. Project and cost centre filters given as JSON text are parsed into lists.

**Refused when**

- No company is given.
- The from date or the to date is missing.
- A chosen account does not exist.
- The from date is later than the to date.

**Evidence** [general_ledger.py L62–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L62-L75) `validate_filters`; [general_ledger.py L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L90-L96) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-2-115"></a>

### E-ACC-RPT-CORE-2-115 · General Ledger: grouping compatibility and exclusions

`validation` · trigger `report:General Ledger, called-by:process_statement_of_accounts` · applies to General Ledger · confidence high

If no `categorize_by` is given but an older `group_by` value is, that value is taken over with the words Group by replaced by Categorize by. Grouping by account is refused when a chosen account is a non-group account. Grouping by voucher (the unconsolidated form) is refused together with a voucher number filter.

**Refused when**

- A ledger (non-group) account is chosen while grouping by account.
- A voucher number is given while grouping by voucher.

**Evidence** [general_ledger.py L77–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L77-L88) `validate_filters`

---

<a id="e-acc-rpt-core-2-116"></a>

### E-ACC-RPT-CORE-2-116 · General Ledger: parties must exist

`validation` · trigger `report:General Ledger, called-by:process_statement_of_accounts` · applies to General Ledger · confidence high

When a party type and parties are both given, each party must exist as a record of that type.

**Refused when**

- A chosen party does not exist; the user is told the party type and name.

**Evidence** [general_ledger.py L99–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L99-L105) `validate_party`

---

<a id="e-acc-rpt-core-2-117"></a>

### E-ACC-RPT-CORE-2-117 · General Ledger: currency of the chosen accounts

`defaulting` · trigger `called-by:execute` · applies to General Ledger · confidence high

When accounts are chosen or exactly one party is given, the company default currency is noted. With one account its account currency is used; with several, their common currency if all agree, else none. An account without a currency counts as the company currency. The result, falling back to the company currency, becomes the report account currency.

**Edge cases**

- When neither an account nor a single party is chosen, no account currency is set.

**Evidence** [general_ledger.py L108–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L108-L125) `set_account_currency`; [general_ledger.py L143–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L143-L143) `set_account_currency`; [account.py L600–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L600-L607) `get_account_currency`

---

<a id="e-acc-rpt-core-2-118"></a>

### E-ACC-RPT-CORE-2-118 · General Ledger: currency of a single party

`defaulting` · trigger `called-by:execute` · applies to General Ledger · confidence high

With no account but a single party, the currency is that of any General Ledger entry of the party in the company. Without one it is the party default currency, except for Employee, Shareholder and Member, which have none and fall back to the company currency.

**Porting notes**

- The ledger entry is picked without ordering or cancellation filter.

**Evidence** [general_ledger.py L127–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L127-L143) `set_account_currency`

---

<a id="e-acc-rpt-core-2-119"></a>

### E-ACC-RPT-CORE-2-119 · General Ledger: presentation currency follows a foreign account currency

`defaulting` · trigger `called-by:execute` · applies to General Ledger · confidence high

When the account currency found differs from the company currency, no presentation currency was chosen and `show_amount_in_company_currency` is not set, the presentation currency is set to the account currency.

**Evidence** [general_ledger.py L144–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L144-L151) `set_account_currency`

---

<a id="e-acc-rpt-core-2-120"></a>

### E-ACC-RPT-CORE-2-120 · General Ledger: assembling the result

`report` · trigger `called-by:execute` · applies to General Ledger · confidence high

Accounting dimension fields are included only when `include_dimensions` is set. The report then reads the ledger entries, adds opening, total and closing rows, and formats the list of rows.

**Evidence** [general_ledger.py L154–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L154-L165) `get_result`

---
