---
title: "E-ACC-RPT-CORE-1: rules 001 to 121"
description: "Rule catalogue for Financial statements, ledgers and receivable or payable reports (part 1), part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Financial statements, ledgers and receivable or payable reports (part 1)](/kb/accounting/e-acc-rpt-core-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-core-1-001"></a>

### E-ACC-RPT-CORE-1-001 · Account Balance report filters

`report` · trigger `client` · applies to Account Balance · confidence high

The Account Balance report has a `company` filter prefilled with the user default company, a mandatory `report_date` prefilled with today, an optional `root_type` and an optional `account_type`. The root type choices are Asset, Liability, Income, Expense and Equity. The account type choices are exactly: Accumulated Depreciation, Asset Received But Not Billed, Bank, Cash, Chargeable, Capital Work in Progress, Cost of Goods Sold, Depreciation, Equity, Expense Account, Expenses Included In Asset Valuation, Expenses Included In Valuation, Fixed Asset, Income Account, Payable, Receivable, Round Off, Stock, Stock Adjustment, Stock Received But Not Billed, Tax and Temporary.

**Evidence** [account_balance.js L4–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.js#L4-L31) `<module>`; [account_balance.js L32–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.js#L32-L64) `<module>`

---

<a id="e-acc-rpt-core-1-002"></a>

### E-ACC-RPT-CORE-1-002 · Receivable report base filters

`report` · trigger `client` · applies to Accounts Receivable · confidence high

`company` is mandatory (user default) and `report_date` defaults to today. Optional filters are finance book, cost centers and projects (lists limited to the company), a `party_account` restricted to non-group accounts of type `Receivable` of the company, customer group and territory lists, payment terms template, sales partner and sales person. The party type and party pickers are further filters, stated in [E-ACC-RPT-CORE-1-006](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-006).

**Evidence** [accounts_receivable.js L7–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L7-L49) `<module>`; [accounts_receivable.js L77–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L77-L92) `<module>`; [accounts_receivable.js L113–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L113-L148) `<module>`

---

<a id="e-acc-rpt-core-1-003"></a>

### E-ACC-RPT-CORE-1-003 · Payable report base filters

`report` · trigger `client` · applies to Accounts Payable · confidence high

`company` is mandatory (user default) and `report_date` defaults to today. Optional filters are finance book, cost centers and projects of the company, a `party_account` restricted to non-group accounts of type `Payable` of the company, payment terms template and a supplier group list. The party type and party pickers are further filters, stated in [E-ACC-RPT-CORE-1-007](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-007).

**Evidence** [accounts_payable.js L5–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.js#L5-L63) `<module>`; [accounts_payable.js L84–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.js#L84-L131) `<module>`

---

<a id="e-acc-rpt-core-1-004"></a>

### E-ACC-RPT-CORE-1-004 · Receivable report ageing and option filters

`defaulting` · trigger `client` · applies to Accounts Receivable · confidence high

Ageing is based on `Due Date` by default (or `Posting Date`), aged as on `Report Date` by default (or `Today`), with ranges `30, 60, 90, 120`. Check boxes: group by customer, based on payment terms, show future and draft payments, linked delivery notes, sales person, remarks, party currency, revaluation journals and group by voucher (`ignore_accounts`).

**Evidence** [accounts_receivable.js L93–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L93-L112) `<module>`; [accounts_receivable.js L149–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L149-L193) `<module>`

---

<a id="e-acc-rpt-core-1-005"></a>

### E-ACC-RPT-CORE-1-005 · Payable report ageing and option filters

`defaulting` · trigger `client` · applies to Accounts Payable · confidence high

Ageing can be based on `Posting Date`, `Due Date` (default) or `Supplier Invoice Date`, aged as on `Report Date` or `Today`, with ranges `30, 60, 90, 120`. Check boxes: group by supplier, based on payment terms, remarks, future and draft payments, party currency, revaluation journals, group by voucher and `handle_employee_advances`.

**Evidence** [accounts_payable.js L64–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.js#L64-L83) `<module>`; [accounts_payable.js L132–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.js#L132-L171) `<module>`

---

<a id="e-acc-rpt-core-1-006"></a>

### E-ACC-RPT-CORE-1-006 · Receivable report party type and party pickers

`defaulting` · trigger `client` · applies to Accounts Receivable · confidence high

The party type choices are the `Party Type` records whose `account_type` is `Receivable`, loaded asynchronously. Changing it clears `party` and shows the customer group filter only for `Customer`. The party list is offered only once a party type is chosen. The customer group filter is not hidden when the report first opens; it is only toggled when the party type changes.

**Evidence** [accounts_receivable.js L50–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L50-L76) `<module>`; [accounts_receivable.js L218–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L218-L228) `<module>`

---

<a id="e-acc-rpt-core-1-007"></a>

### E-ACC-RPT-CORE-1-007 · Payable report party type and party pickers

`defaulting` · trigger `client` · applies to Accounts Payable · confidence high

The party type choices are the `Party Type` records with `account_type` `Payable`. Changing it clears `party`. The supplier group filter is hidden initially and shown only for `Supplier`; choosing another type also empties it. The party list needs a party type.

**Evidence** [accounts_payable.js L90–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.js#L90-L131) `<module>`; [accounts_payable.js L196–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.js#L196-L206) `<module>`

---

<a id="e-acc-rpt-core-1-008"></a>

### E-ACC-RPT-CORE-1-008 · Receivable and payable report row emphasis and navigation

`report` · trigger `client` · applies to Accounts Receivable, Accounts Payable · confidence high

Rows marked `bold` are shown in bold. Each report has a button to its summary report carrying only the company. When the system default `default_ageing_range` is set, it replaces the ageing ranges on load.

**Settings**

- default_ageing_range

**Evidence** [accounts_receivable.js L196–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L196-L213) `<module>`; [accounts_payable.js L174–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.js#L174-L191) `<module>`

---

<a id="e-acc-rpt-core-1-009"></a>

### E-ACC-RPT-CORE-1-009 · Accounting dimension filters are added to reports

`integration` · trigger `client` · applies to Accounts Receivable, Accounts Payable, Accounts Receivable Summary, Accounts Payable Summary, Balance Sheet, Cash Flow · confidence high

Each of these reports adds, at a fixed position, one multi-select filter per accounting dimension the user may see, skipping a dimension already present. The position is 10 for Accounts Payable, Balance Sheet and Cash Flow and 9 for the other three reports. They are loaded asynchronously.

**Evidence** [utils.js L332–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L332-L356) `<module>`; [accounts_payable.js L194–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.js#L194-L194) `<module>`; [accounts_payable_summary.js L138–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.js#L138-L138) `<module>`; [accounts_receivable.js L216–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.js#L216-L216) `<module>`; [accounts_receivable_summary.js L161–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.js#L161-L161) `<module>`; [balance_sheet.js L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L8-L8) `<module>`; [cash_flow.js L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L11-L11) `<module>`

---

<a id="e-acc-rpt-core-1-010"></a>

### E-ACC-RPT-CORE-1-010 · Receivable summary filters

`report` · trigger `client` · applies to Accounts Receivable Summary · confidence high

Filters are company (user default, not marked mandatory), report date (today), ageing basis `Due Date` or `Posting Date`, age as on report date or today, range `30, 60, 90, 120`, finance book, cost centers, projects, party type and party, a single customer group, payment terms template, territories, sales partner and sales person. This list is not complete: the summary check boxes and what a change of party type does are stated in [E-ACC-RPT-CORE-1-012](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-012).

**Evidence** [accounts_receivable_summary.js L5–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.js#L5-L66) `<module>`; [accounts_receivable_summary.js L67–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.js#L67-L126) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-rpt-core-1-011"></a>

### E-ACC-RPT-CORE-1-011 · Payable summary filters

`report` · trigger `client` · applies to Accounts Payable Summary · confidence high

Filters are company (not marked mandatory), report date, ageing basis `Due Date` or `Posting Date`, age as on, range `30, 60, 90, 120`, finance book, cost centers, projects, party type and party, payment terms template and a supplier group list. Unlike the detail report, the supplier group filter is visible when the summary opens and is only hidden after a party type other than `Supplier` is chosen; its value is not emptied.

**Evidence** [accounts_payable_summary.js L5–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.js#L5-L66) `<module>`; [accounts_payable_summary.js L67–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.js#L67-L108) `<module>`; [accounts_payable_summary.js L72–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.js#L72-L78) `<module>`

---

<a id="e-acc-rpt-core-1-012"></a>

### E-ACC-RPT-CORE-1-012 · Summary report options

`report` · trigger `client` · applies to Accounts Receivable Summary, Accounts Payable Summary · confidence high

Both summaries offer based on payment terms, show GL balance and revaluation journals; the receivable summary also offers future and draft payments. Party type is limited to types of the matching account type, changing it clears `party` and shows the customer or supplier group filter only for `Customer` or `Supplier`.

**Evidence** [accounts_receivable_summary.js L67–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.js#L67-L93) `<module>`; [accounts_receivable_summary.js L127–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.js#L127-L147) `<module>`; [accounts_payable_summary.js L67–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.js#L67-L79) `<module>`; [accounts_payable_summary.js L109–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.js#L109-L124) `<module>`

---

<a id="e-acc-rpt-core-1-013"></a>

### E-ACC-RPT-CORE-1-013 · Summary report navigation and default ranges

`report` · trigger `client` · applies to Accounts Receivable Summary, Accounts Payable Summary · confidence high

Each summary has a button back to its detail report with only the company, and applies the system default `default_ageing_range` to the range on load.

**Settings**

- default_ageing_range

**Evidence** [accounts_receivable_summary.js L149–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.js#L149-L158) `<module>`; [accounts_payable_summary.js L126–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.js#L126-L135) `<module>`

---

<a id="e-acc-rpt-core-1-014"></a>

### E-ACC-RPT-CORE-1-014 · Summary report party type choices

`defaulting` · trigger `client` · applies to Accounts Receivable Summary, Accounts Payable Summary · confidence high

Party types come from `Party Type` records filtered by `account_type` `Receivable` for the receivable summary and `Payable` for the payable one.

**Evidence** [accounts_receivable_summary.js L163–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.js#L163-L173) `<module>`; [accounts_payable_summary.js L140–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.js#L140-L150) `<module>`

---

<a id="e-acc-rpt-core-1-015"></a>

### E-ACC-RPT-CORE-1-015 · Bank Clearance Summary filters

`report` · trigger `client` · applies to Bank Clearance Summary · confidence high

`from_date` defaults to the start of the current fiscal year and `to_date` to today. `account` is mandatory, defaults to the default bank account of the user default company, and is limited to non-group accounts of type `Bank` or `Cash` through the account list query. The picker does not filter by company.

**Evidence** [bank_clearance_summary.js L5–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.js#L5-L39) `<module>`

---

<a id="e-acc-rpt-core-1-016"></a>

### E-ACC-RPT-CORE-1-016 · Bank Reconciliation Statement filters

`report` · trigger `client` · applies to Bank Reconciliation Statement · confidence high

`company` is mandatory, `finance_book` optional, `report_date` mandatory with today as default, and `include_pos_transactions` a check box. `account` is mandatory, defaults to the company default bank account and lists only enabled non-group `Bank` or `Cash` accounts of the company.

**Evidence** [bank_reconciliation_statement.js L5–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.js#L5-L54) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-017"></a>

### E-ACC-RPT-CORE-1-017 · Link from the reconciliation statement to wrongly cleared entries

`integration` · trigger `client` · applies to Bank Reconciliation Statement · confidence high

The row of the `payment_entry` column reading cheques and deposits incorrectly cleared is clickable; it opens the report `Cheques and Deposits Incorrectly cleared` in a new tab with the same company, finance book, account and report date.

**Evidence** [bank_reconciliation_statement.js L55–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.js#L55-L71) `<module>`

---

<a id="e-acc-rpt-core-1-018"></a>

### E-ACC-RPT-CORE-1-018 · Budget Variance Report filters

`report` · trigger `client` · applies to Budget Variance Report · confidence high

Mandatory filters are `company`, `from_fiscal_year` and `to_fiscal_year` (both default to the current fiscal year), `period` (Monthly, Quarterly, Half-Yearly or Yearly, default Yearly) and `budget_against` (default `Cost Center`). `show_cumulative` is off by default. The optional dimension value filter is stated in [E-ACC-RPT-CORE-1-019](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-019).

**Evidence** [budget_variance_report.js L41–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.js#L41-L78) `<module>`; [budget_variance_report.js L79–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.js#L79-L113) `<module>`

---

<a id="e-acc-rpt-core-1-019"></a>

### E-ACC-RPT-CORE-1-019 · Budget dimension choices and dimension filter

`defaulting` · trigger `client` · applies to Budget Variance Report · confidence high

The `budget_against` choices are the dimensions returned for the user including cost center and project, fetched synchronously when the report script loads. Changing it clears `budget_against_filter` and refreshes. The dimension values are limited to the company, except for `Branch` or without a company.

**Evidence** [budget_variance_report.js L20–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.js#L20-L39) `<module>`; [budget_variance_report.js L86–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.js#L86-L107) `<module>`

---

<a id="e-acc-rpt-core-1-020"></a>

### E-ACC-RPT-CORE-1-020 · Variance colouring

`report` · trigger `client` · applies to Budget Variance Report · confidence high

In columns whose field name contains the variance marker, negative values are red and positive ones green; zero is unstyled.

**Evidence** [budget_variance_report.js L6–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.js#L6-L18) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-021"></a>

### E-ACC-RPT-CORE-1-021 · Balance Sheet additional filters

`report` · trigger `client` · applies to Balance Sheet · confidence high

The report uses the shared financial statement filters and adds: group by dimension (only without a report template), a `report_template` limited to enabled templates of report type Balance Sheet, account detail level `Summary` (default) or `Account Breakdown` (only with a template), a view selector `Report` (default) or `Growth`, accumulated values (on), include default finance book entries (on) and show zero values (only without a template). Exports include hidden columns.

**Evidence** [balance_sheet.js L4–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L4-L33) `<module>`; [balance_sheet.js L33–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L33-L64) `<module>`

---

<a id="e-acc-rpt-core-1-022"></a>

### E-ACC-RPT-CORE-1-022 · Shared financial statement filters

`report` · trigger `client` · applies to Balance Sheet, Cash Flow · confidence high

The shared filters are mandatory `company`, finance book, mandatory `filter_based_on` (Fiscal Year default, or Date Range), period dates required only for Date Range, fiscal years required only for Fiscal Year and defaulting to the current one, mandatory `periodicity` (default Yearly), presentation currency (only without a template), cost centers and projects of the company. Changing `filter_based_on` shows either the two fiscal year filters or the two period date filters, then refreshes the report unless the report is flagged not to refresh.

**Evidence** [financial_statements.js L419–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L419-L491) `<module>`; [financial_statements.js L492–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L492-L551) `<module>`; [balance_sheet.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L6-L6) `<module>`; [cash_flow.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L6-L9) `<module>`

---

<a id="e-acc-rpt-core-1-023"></a>

### E-ACC-RPT-CORE-1-023 · Cash Flow filters

`report` · trigger `client` · applies to Cash Flow · confidence high

Cash Flow uses the shared filters without presentation currency and adds: group by dimension (without template), a report template of type Cash Flow, account detail level, include default finance book entries (on), accumulated values (off, without template) and show opening and closing balance (only without grouping by dimension). Rows form a tree by `section` under `parent_section`, and exports include hidden columns.

**Evidence** [cash_flow.js L4–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L4-L17) `<module>`; [cash_flow.js L19–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L19-L63) `<module>`

---

<a id="e-acc-rpt-core-1-024"></a>

### E-ACC-RPT-CORE-1-024 · Dimension choices for grouping

`defaulting` · trigger `client` · applies to Balance Sheet, Cash Flow · confidence high

The group by dimension choices are blank, `Cost Center`, `Project` and the accounting dimensions of the user, added asynchronously.

**Evidence** [financial_statements.js L401–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L401-L415) `<module>`; [balance_sheet.js L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L10-L17) `<module>`; [cash_flow.js L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L19-L26) `<module>`

---

<a id="e-acc-rpt-core-1-025"></a>

### E-ACC-RPT-CORE-1-025 · Financial statement default period and cross links

`defaulting` · trigger `client` · applies to Balance Sheet, Cash Flow · confidence high

On load, when the period start or end date is empty, both are set from the current fiscal year. A menu links to Balance Sheet, Profit and Loss and Cash Flow carrying company, period filters, periodicity, cost center and project; the first two also carry presentation currency.

**Edge cases**

- On load the shared filter list is rebuilt anew, so report scripts evaluated afterwards extend the rebuilt list.

**Evidence** [financial_statements.js L332–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L332-L398) `<module>`; [balance_sheet.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L6-L6) `<module>`; [cash_flow.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L6-L9) `<module>`; [financial_statements.js L332–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L332-L334) `<module>`

---

<a id="e-acc-rpt-core-1-026"></a>

### E-ACC-RPT-CORE-1-026 · Drill-down from a financial statement row

`integration` · trigger `client` · applies to Balance Sheet, Cash Flow, Consolidated Financial Statement · confidence high

Clicking a financial statement row that has an `account` or `accounts` value opens `General Ledger` with that value, the company, the dates (the row `from_date` and `to_date`, else its `year_start_date` and `year_end_date`), the `project` and `cost_center` filter values and every other multi-select filter that has a value. When the row `account_type` is `Payable` or `Receivable`, the target is Accounts Payable or Accounts Receivable instead, with `party_account` set to the row account and `report_date` set to the row `year_end_date`. A row with neither value does nothing.

**Edge cases**

- A row that carries only `to_date` and no `year_end_date` passes no report date to the receivable or payable report.

**Evidence** [financial_statements.js L287–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L287-L327) `<module>`; [balance_sheet.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L6-L6) `<module>`; [cash_flow.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L6-L9) `<module>`

---

<a id="e-acc-rpt-core-1-027"></a>

### E-ACC-RPT-CORE-1-027 · Standard financial statement cell formatting

`report` · trigger `client` · applies to Balance Sheet, Cash Flow, Consolidated Trial Balance · confidence high

On a statement without a report template, a row that has no account, account list, child accounts, account name, section name or segment values renders as empty cells. In the name column the section name or account name is shown as a tree cell, and it links to the ledger only when the row has `account` or `accounts`. A row is shown in bold when it has neither a parent account nor a parent section, or is flagged as a group (`is_group_account` or `is_group`). The red colour for a negative value in a row flagged `warn_if_negative` applies only to such bold rows.

**Edge cases**

- While a text filter of type contains is active and the name does not contain the text, the name column returns the plain name with no link or bold styling.

**Evidence** [financial_statements.js L17–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L17-L39) `<module>`; [financial_statements.js L252–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L252-L286) `<module>`; [balance_sheet.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L6-L6) `<module>`; [cash_flow.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L6-L9) `<module>`; [financial_statements.js L3–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L3-L6) `<module>`

---

<a id="e-acc-rpt-core-1-028"></a>

### E-ACC-RPT-CORE-1-028 · Growth view formatting

`calculation` · trigger `client` · applies to Balance Sheet · confidence high

In the Growth view, period cells show percentages, with a plus sign for non-negative values, red when negative and green otherwise; a missing value shows NA and an empty string shows nothing. The `total` column instead shows its number as it is, without sign, percent mark or colour. A column flagged as first in its dimension (`is_first_in_dimension`) keeps the normal amount format. Without a report template the treatment starts at column index 3; with one it applies only to the period columns of a segment other than the first, never to the account column.

**Evidence** [financial_statements.js L41–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L41-L70) `<module>`; [financial_statements.js L222–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L222-L249) `<module>`; [balance_sheet.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L6-L6) `<module>`; [cash_flow.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L6-L9) `<module>`; [financial_statements.js L226–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L226-L240) `<module>`

---

<a id="e-acc-rpt-core-1-029"></a>

### E-ACC-RPT-CORE-1-029 · Report template cell formatting

`report` · trigger `client` · applies to Balance Sheet, Cash Flow · confidence high

With a report template, the account column shows the section name, else the account name, else the segment account name, else the raw value, and is empty when none exists. It links to the ledger for detail rows, or for rows that have account filters and at least one child account; the link carries the child accounts (else the account or label), the row from and to dates or period dates, the account type and the company. Detail rows and rows with a `prefix` get that prefix or a bullet. A report with one segment uses a tree column; otherwise the label is indented by four non-breaking spaces per `indent` level. Value columns are empty on blank lines and may override the field type (a `Float` override drops the currency option). Bold and italic apply as configured, and a negative number in a `warn_if_negative` row is red in place of any configured colour.

**Edge cases**

- Segment columns named with a `seg_` prefix take their formatting from the row `segment_values` entry of that segment.
- The template drill-down passes no `year_end_date`, so a drill to the receivable or payable report gets no report date (see [E-ACC-RPT-CORE-1-026](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-026)).

**Evidence** [financial_statements.js L122–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L122-L171) `<module>`; [financial_statements.js L173–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L173-L219) `<module>`; [balance_sheet.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L6-L6) `<module>`; [cash_flow.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L6-L9) `<module>`; [financial_statements.js L97–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L97-L120) `<module>`; [financial_statements.js L299–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L299-L326) `<module>`

---

<a id="e-acc-rpt-core-1-030"></a>

### E-ACC-RPT-CORE-1-030 · Consolidated receivable and payable common filters

`report` · trigger `client` · applies to Consolidated Accounts Receivable, Consolidated Accounts Payable, Consolidated Accounts Receivable Summary, Consolidated Accounts Payable Summary · confidence high

These four reports take a list of `companies` (with a note that totals are dropped when currencies differ), report date (today), ageing basis, age as on, range `30, 60, 90, 120`, party type and party. They have collapsible filters with check boxes shown separately. None of the four offers finance book, cost center, project or payment terms template filters, and `companies` is not marked mandatory.

**Evidence** [consolidated_accounts_receivable.js L5–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.js#L5-L68) `<module>`; [consolidated_accounts_receivable.js L147–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.js#L147-L149) `<module>`; [consolidated_accounts_payable.js L5–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable/consolidated_accounts_payable.js#L5-L68) `<module>`; [consolidated_accounts_payable_summary.js L5–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable_summary/consolidated_accounts_payable_summary.js#L5-L41) `<module>`; [consolidated_accounts_receivable_summary.js L5–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.js#L5-L41) `<module>`

---

<a id="e-acc-rpt-core-1-031"></a>

### E-ACC-RPT-CORE-1-031 · Consolidated ageing basis choices

`defaulting` · trigger `client` · applies to Consolidated Accounts Receivable, Consolidated Accounts Payable, Consolidated Accounts Receivable Summary, Consolidated Accounts Payable Summary · confidence high

Ageing basis defaults to `Due Date`. The payable variants also allow `Supplier Invoice Date`; the receivable variants allow only `Posting Date` and `Due Date`.

**Evidence** [consolidated_accounts_payable.js L49–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable/consolidated_accounts_payable.js#L49-L55) `<module>`; [consolidated_accounts_payable_summary.js L22–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable_summary/consolidated_accounts_payable_summary.js#L22-L28) `<module>`; [consolidated_accounts_receivable.js L49–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.js#L49-L55) `<module>`; [consolidated_accounts_receivable_summary.js L22–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.js#L22-L28) `<module>`

---

<a id="e-acc-rpt-core-1-032"></a>

### E-ACC-RPT-CORE-1-032 · Consolidated receivable filters

`report` · trigger `client` · applies to Consolidated Accounts Receivable, Consolidated Accounts Receivable Summary · confidence high

Receivable variants add a single customer group, territories, sales partner and sales person. The detail report also offers grouping by customer and company, voucher grouping, payment terms, future payments, remarks, sales person, delivery notes, revaluation journals and party currency; the summary offers future payments, GL balance, sales person, payment terms and revaluation journals.

**Evidence** [consolidated_accounts_receivable.js L69–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.js#L69-L145) `<module>`; [consolidated_accounts_receivable_summary.js L69–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.js#L69-L120) `<module>`

---

<a id="e-acc-rpt-core-1-033"></a>

### E-ACC-RPT-CORE-1-033 · Consolidated payable filters

`report` · trigger `client` · applies to Consolidated Accounts Payable, Consolidated Accounts Payable Summary · confidence high

Payable variants add a single supplier group. The detail report also offers grouping by supplier and company, voucher grouping, payment terms, future payments, remarks, revaluation journals and party currency; the summary offers future payments, GL balance, payment terms and revaluation journals.

**Evidence** [consolidated_accounts_payable.js L69–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable/consolidated_accounts_payable.js#L69-L114) `<module>`; [consolidated_accounts_payable_summary.js L69–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable_summary/consolidated_accounts_payable_summary.js#L69-L94) `<module>`

---

<a id="e-acc-rpt-core-1-034"></a>

### E-ACC-RPT-CORE-1-034 · Consolidated party type handling

`defaulting` · trigger `client` · applies to Consolidated Accounts Receivable, Consolidated Accounts Payable, Consolidated Accounts Receivable Summary, Consolidated Accounts Payable Summary · confidence high

Party types are those with `account_type` `Receivable` or `Payable` according to the report. Changing the type clears `party` and shows the customer or supplier group filter only for `Customer` or `Supplier`. The party list needs a type.

**Evidence** [consolidated_accounts_receivable.js L22–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.js#L22-L48) `<module>`; [consolidated_accounts_receivable.js L174–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.js#L174-L184) `<module>`; [consolidated_accounts_payable.js L22–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable/consolidated_accounts_payable.js#L22-L48) `<module>`; [consolidated_accounts_payable.js L143–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable/consolidated_accounts_payable.js#L143-L153) `<module>`; [consolidated_accounts_receivable_summary.js L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.js#L42-L54) `<module>`; [consolidated_accounts_payable_summary.js L42–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable_summary/consolidated_accounts_payable_summary.js#L42-L54) `<module>`; [consolidated_accounts_receivable_summary.js L149–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.js#L149-L159) `<module>`; [consolidated_accounts_payable_summary.js L123–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable_summary/consolidated_accounts_payable_summary.js#L123-L133) `<module>`

---

<a id="e-acc-rpt-core-1-035"></a>

### E-ACC-RPT-CORE-1-035 · Consolidated default company, ranges and navigation

`defaulting` · trigger `client` · applies to Consolidated Accounts Receivable, Consolidated Accounts Payable, Consolidated Accounts Receivable Summary, Consolidated Accounts Payable Summary · confidence high

On load the user default company is put into `companies` when none is chosen, and a `default_ageing_range` system default replaces the range. Each report has a button to its detail or summary counterpart that passes all current filter values. Rows marked `bold` are bold.

**Settings**

- default_ageing_range

**Evidence** [consolidated_accounts_receivable.js L150–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.js#L150-L171) `<module>`; [consolidated_accounts_payable.js L119–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable/consolidated_accounts_payable.js#L119-L140) `<module>`; [consolidated_accounts_payable_summary.js L99–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable_summary/consolidated_accounts_payable_summary.js#L99-L120) `<module>`; [consolidated_accounts_receivable_summary.js L125–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.js#L125-L146) `<module>`

---

<a id="e-acc-rpt-core-1-036"></a>

### E-ACC-RPT-CORE-1-036 · Consolidated Financial Statement filters

`report` · trigger `client` · applies to Consolidated Financial Statement · confidence high

Mandatory: `company` (user default), `filter_based_on` (Fiscal Year default or Date Range), start and end date, start and end fiscal year (current by default), and `report` among Profit and Loss Statement, Balance Sheet (default) and Cash Flow. Optional: finance book, presentation currency (user default), accumulated values in group company (off), include default finance book entries (on) and show zero values.

**Evidence** [consolidated_financial_statement.js L6–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.js#L6-L60) `<module>`; [consolidated_financial_statement.js L78–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.js#L78-L139) `<module>`

---

<a id="e-acc-rpt-core-1-037"></a>

### E-ACC-RPT-CORE-1-037 · Switching between fiscal year and date range

`defaulting` · trigger `client` · applies to Consolidated Financial Statement · confidence high

Changing `filter_based_on` shows the fiscal year filters and hides the dates, or the reverse, and refreshes. The date filters start hidden. Choosing a start or end fiscal year copies its start or end date into the period date, and on load both dates come from the current fiscal year.

**Evidence** [consolidated_financial_statement.js L14–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.js#L14-L53) `<module>`; [consolidated_financial_statement.js L54–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.js#L54-L101) `<module>`; [consolidated_financial_statement.js L164–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.js#L164-L174) `<module>`

---

<a id="e-acc-rpt-core-1-038"></a>

### E-ACC-RPT-CORE-1-038 · Consolidated Financial Statement formatting

`report` · trigger `client` · applies to Consolidated Financial Statement · confidence high

The Consolidated Financial Statement account column shows the account name as a tree cell that opens the ledger drill-down of [E-ACC-RPT-CORE-1-026](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-026) when clicked. On a row that has an `account`, a column that asks for currency formatting takes the default currency of its `company_name`. Rows without a `parent_account` are bold.

**Evidence** [consolidated_financial_statement.js L141–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.js#L141-L163) `<module>`

---

<a id="e-acc-rpt-core-1-039"></a>

### E-ACC-RPT-CORE-1-039 · Consolidated Trial Balance filters

`report` · trigger `client` · applies to Consolidated Trial Balance · confidence high

Mandatory: a list of companies and a `fiscal_year` (current). `from_date` and `to_date` default to the current fiscal year bounds and are reset when the fiscal year changes. Optional finance book and presentation currency.

**Evidence** [consolidated_trial_balance.js L5–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.js#L5-L60) `<module>`

---

<a id="e-acc-rpt-core-1-040"></a>

### E-ACC-RPT-CORE-1-040 · Consolidated Trial Balance options and layout

`report` · trigger `client` · applies to Consolidated Trial Balance · confidence high

Check boxes on by default: period closing entry for opening, closing entry for the current period, include default finance book entries, net values in opening and closing columns and show group accounts. Show zero values and unclosed fiscal year profit and loss balances are off. The report is a tree by `account` and `parent_account`, expanded to depth 3, using the shared financial statement formatter.

**Evidence** [consolidated_trial_balance.js L61–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.js#L61-L107) `<module>`

---

<a id="e-acc-rpt-core-1-041"></a>

### E-ACC-RPT-CORE-1-041 · Shared statement tree layout and PDF format choice

`report` · trigger `client` · applies to Balance Sheet, Cash Flow · confidence high

Financial statements built on the shared client settings are shown as a tree keyed by `account` under `parent_account`, expanded to depth 3; Cash Flow replaces the two keys (see [E-ACC-RPT-CORE-1-023](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-023)). When a report template is selected, no custom PDF format is used and the default PDF layout applies; otherwise the custom format passed in is used.

**Evidence** [financial_statements.js L12–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L12-L15) `<module>`; [financial_statements.js L328–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/financial_statements.js#L328-L331) `<module>`; [balance_sheet.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.js#L6-L6) `<module>`; [cash_flow.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.js#L6-L9) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-042"></a>

### E-ACC-RPT-CORE-1-042 · Account Balance report: execution and account selection

`report` · trigger `report:Account Balance` · applies to Account Balance report · confidence high

The report returns the columns account, a hidden currency and balance, followed by one row per account. The accounts are read through a permission-checked list, ordered by account name. Only the filters that are filled in narrow the list: account type (`account_type`), company and root type (`root_type`), each as an exact match; with none filled in every account the user may see is listed. Group accounts and ledger accounts are both included, and rows with a zero balance are kept. The balance column is formatted in the currency held in the hidden column of the same row.

**Evidence** [account_balance.py L11–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L11-L15) `execute`; [account_balance.py L47–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L47-L59) `get_conditions`; [account_balance.py L62–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L62-L86) `get_data`; [account_balance.py L18–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L18-L44) `get_columns`

**Tests cited** `TestAccountBalance.test_account_balance`, `TestAccountBalance.test_account_restrictions_are_applied`

---

<a id="e-acc-rpt-core-1-043"></a>

### E-ACC-RPT-CORE-1-043 · Account Balance report: period start of each balance

`calculation` · trigger `report:Account Balance` · applies to Account Balance report · confidence high

For each account the balance is taken as of the report date (`report_date`). When the account belongs to the profit and loss statement (`report_type` equal to Profit and Loss), the balance starts at the first day of the fiscal year that contains the report date for that account's own company; if no fiscal year is found no start date is applied. Accounts of any other report type are accumulated from the beginning of the ledger. The row shows the account, this balance and the account currency (`account_currency`).

**Evidence** [account_balance.py L72–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L72-L84) `get_data`; [account_balance.py L89–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L89-L91) `get_year_start_date`

**Tests cited** `TestAccountBalance.test_income_balance_starts_at_fiscal_year`, `TestAccountBalance.test_year_start_resolved_per_company_without_company_filter`

---

<a id="e-acc-rpt-core-1-044"></a>

### E-ACC-RPT-CORE-1-044 · Ledger balance used by Account Balance

`calculation` · trigger `called-by:account_balance.get_data` · applies to Account Balance report, GL Entry · confidence high

The balance is the sum of debits minus the sum of credits of general ledger entries that are not cancelled, posted up to the given date and, when a start date is given, on or after it. Each entry amount is rounded to the currency precision before summing. Only entries without a finance book are counted, because the caller passes neither a finance book nor a company. A group account covers every account under it in the account tree. The amounts in account currency are used, except that a group account whose currency equals its company's default currency is summed in company currency. No result counts as 0.

**Edge cases**

- Period closing entries and opening entries are not treated specially by these lines.
- A positive figure is a debit balance and a negative figure a credit balance.

**Formula**

balance = sum(round(debit, p)) - sum(round(credit, p)), in account currency or company currency

**Evidence** [utils.py L226–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L226-L233) `get_balance_on`; [utils.py L272–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L272-L286) `get_balance_on`; [utils.py L309–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L309-L332) `get_balance_on`; [utils.py L335–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L335-L343) `get_balance_on`; [account_balance.py L78–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L78-L80) `get_data`

---

<a id="e-acc-rpt-core-1-045"></a>

### E-ACC-RPT-CORE-1-045 · Account Balance: permissions and dates outside any fiscal year

`permission` · trigger `called-by:account_balance.get_data` · applies to Account Balance report, Account, GL Entry · confidence high

The balance lookup requires read permission on the account and, because the report asks for it, also restricts the ledger entries by the user's permission conditions on GL Entry. When no fiscal year covers the report date and the date is today or earlier, the balance is reported as 0 without reading the ledger. When the missing fiscal year is for a future date, the fiscal year of today must exist, otherwise the lookup raises an error.

**Refused when**

- The user lacks read permission on an account that the list returned.
- The report date is in the future and neither it nor today falls in a fiscal year.

**Edge cases**

- The fiscal year check in this lookup is made without a company, because the report passes none.

**Evidence** [utils.py L238–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L238-L248) `get_balance_on`; [utils.py L268–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L270) `get_balance_on`; [utils.py L322–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L322-L323) `get_balance_on`; [account_balance.py L78–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L78-L80) `get_data`

---

<a id="e-acc-rpt-core-1-046"></a>

### E-ACC-RPT-CORE-1-046 · Accounts Receivable and Payable: two wrappers of one engine

`report` · trigger `report:Accounts Receivable; report:Accounts Payable` · applies to Accounts Receivable report, Accounts Payable report · confidence high

Both reports run the same engine. Accounts Receivable passes the account type Receivable and takes the party naming rule from Selling Settings `cust_master_name`; Accounts Payable passes Payable and takes it from Buying Settings `supp_master_name`. The engine merges these values into the filters, applies defaults, builds the columns, builds the rows and then the chart. It returns the columns, the rows, no message, the chart, no summary and a flag that tells the framework whether to leave out the automatic total row.

**Settings**

- Selling Settings `cust_master_name`
- Buying Settings `supp_master_name`

**Evidence** [accounts_receivable.py L43–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L43-L48) `execute`; [accounts_payable.py L8–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable/accounts_payable.py#L8-L13) `execute`; [accounts_receivable.py L76–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L76-L83) `ReceivablePayableReport.run`

---

<a id="e-acc-rpt-core-1-047"></a>

### E-ACC-RPT-CORE-1-047 · Report date, ageing date and ageing ranges

`defaulting` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

A missing report date (`report_date`) is today. Ageing is measured to today when the `age_as_on` filter is absent or equals Today, and to the report date otherwise. A missing or empty `range` filter becomes "30, 60, 90, 120". The range text is split at commas and only pieces made purely of digits are kept, so negative, decimal or non-numeric pieces are silently ignored. With n kept boundaries there are n plus 1 numbered ageing buckets.

**Conditions**

- The boundaries are used in the order typed; they are not sorted.

**Evidence** [accounts_receivable.py L52–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L52-L67) `ReceivablePayableReport.__init__`

---

<a id="e-acc-rpt-core-1-048"></a>

### E-ACC-RPT-CORE-1-048 · Ledger fetch method and advance document types

`defaulting` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

The setting `receivable_payable_fetch_method` in Accounts Settings chooses how payment ledger rows are read and defaults to Buffered Cursor. The advance payment document types are the receivable and payable lists that installed applications register; when the report applies its defaults the list is read again through a shared helper that joins the same two registrations. In this application they are Sales Order for receivables and Purchase Order for payables.

**Settings**

- Accounts Settings `receivable_payable_fetch_method`

**Evidence** [accounts_receivable.py L68–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L68-L74) `ReceivablePayableReport.__init__`; [accounts_receivable.py L99–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L99-L99) `ReceivablePayableReport.set_defaults`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

---

<a id="e-acc-rpt-core-1-049"></a>

### E-ACC-RPT-CORE-1-049 · Company, currency precision, debit side and party types

`defaulting` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

A missing company is taken from Global Defaults `default_company`. The company currency is that company's default currency. The precision used for outstanding amounts is the system currency precision, and 2 when that value is empty or 0. The party types covered are all Party Type records whose account type matches the report (Receivable or Payable).

**Settings**

- System default `currency_precision`; when unset it is derived from the number format

**Edge cases**

- A configured precision of 0 is replaced by 2 because 0 counts as empty here.

**Evidence** [accounts_receivable.py L85–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L85-L95) `ReceivablePayableReport.set_defaults`; [utils.py L2804–2805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2804-L2805) `get_party_types_from_account_type`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`

---

<a id="e-acc-rpt-core-1-050"></a>

### E-ACC-RPT-CORE-1-050 · When the automatic total row is suppressed

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

By default the framework adds a total row. It is suppressed when rows are grouped by party (`group_by_party`), and grouping also starts an empty set of subtotals. When amounts are shown in party currency (`in_party_currency`), the total row is kept only if exactly one party is selected and is suppressed otherwise; this second test overrides the grouping choice.

**Edge cases**

- Grouping by party combined with party currency and a single party leaves the automatic total row on next to the subtotals.

**Evidence** [accounts_receivable.py L96–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L96-L110) `ReceivablePayableReport.set_defaults`

**Tests cited** `TestAccountsReceivable.test_group_by_party`

---

<a id="e-acc-rpt-core-1-051"></a>

### E-ACC-RPT-CORE-1-051 · Order of data preparation

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

The engine works in this order: resolve sales person restrictions, resolve sales partner invoices, load invoice details, load future payments, load return invoice links, load exchange revaluation journals, build the ledger query, read the ledger in two passes, build the delivery note map and build the rows. Return links are loaded only when no party type filter is given or it is Customer or Supplier. The ledger is read with the buffered method or the unbuffered method according to the setting; any other setting value reads nothing and the report has no rows.

**Edge cases**

- With a party type filter of another kind, such as Employee, the return map is never created although later steps consult it for invoice references.

**Evidence** [accounts_receivable.py L112–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L112-L141) `ReceivablePayableReport.get_data`

---

<a id="e-acc-rpt-core-1-052"></a>

### E-ACC-RPT-CORE-1-052 · Two passes over the payment ledger

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Ledger Entry · confidence high

The payment ledger rows are processed twice. The first pass creates one empty balance bucket for every voucher that appears, and the second pass adds each row's amount to a bucket. Two passes are needed because a payment can be read before the invoice it settles. The buffered method loads all rows at once; the unbuffered method streams them during the first pass and keeps them for the second.

**Porting notes**

- Both methods keep every ledger row in memory until the second pass ends, so large ledgers are a memory hot spot.

**Evidence** [accounts_receivable.py L143–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L143-L153) `ReceivablePayableReport.fetch_ple_in_buffered_cursor`; [accounts_receivable.py L155–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L155-L165) `ReceivablePayableReport.fetch_ple_in_unbuffered_cursor`

---

<a id="e-acc-rpt-core-1-053"></a>

### E-ACC-RPT-CORE-1-053 · Voucher balance buckets

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Ledger Entry · confidence high

A balance bucket is identified by party account, voucher type, voucher number and party; with the `ignore_accounts` filter the account is left out, so one voucher across several accounts is merged. A new bucket starts with zero invoiced, paid, credit note and outstanding figures, in both company and account currency, and copies the party, account, posting date, account currency, cost center and remarks of the first ledger row seen.

**Evidence** [accounts_receivable.py L187–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L187-L194) `ReceivablePayableReport.init_voucher_balance`; [accounts_receivable.py L167–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L167-L185) `ReceivablePayableReport.build_voucher_dict`

---

<a id="e-acc-rpt-core-1-054"></a>

### E-ACC-RPT-CORE-1-054 · Cost center and project of a bucket, and subtotal setup

`defaulting` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Ledger Entry, Payment Entry, Journal Entry · confidence high

The bucket takes its cost center and project from a ledger row that refers to its own voucher, or from a Payment Entry or Journal Entry row that is booked against an advance document type (the order document types). When grouping by party, a zeroed subtotal for the party is created if missing; a grand subtotal named Total is also created, but only when amounts are not shown in party currency.

**Evidence** [accounts_receivable.py L196–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L196-L209) `ReceivablePayableReport.init_voucher_balance`; [accounts_receivable.py L221–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L221-L226) `ReceivablePayableReport.init_subtotal_row`; [accounts_receivable.py L228–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L228-L238) `ReceivablePayableReport.get_currency_fields`

**Tests cited** `TestAccountsReceivable.test_cost_center_on_report_output`, `TestAccountsReceivable.test_cost_center_on_payment_before_invoice`, `TestAccountsReceivable.test_project_on_report_output`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-055"></a>

### E-ACC-RPT-CORE-1-055 · Invoices remembered for delivery note lookup

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice · confidence high

Every Sales Invoice or Purchase Invoice voucher seen in the ledger is remembered. When a sales person restriction is active, it is remembered only if the voucher is one of the restricted invoices or its party is one of the restricted customers.

**Evidence** [accounts_receivable.py L211–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L211-L219) `ReceivablePayableReport.get_invoices`

---

<a id="e-acc-rpt-core-1-056"></a>

### E-ACC-RPT-CORE-1-056 · Amounts summed per subtotal

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

A subtotal adds up invoiced, paid, credit note, outstanding, the future, draft payment and remaining balance amounts, and every ageing bucket including `range0`. Each row added to a subtotal also sets the subtotal's currency to the row's currency. Nothing happens when no subtotal exists for the key. The age in days and the total due amount are not summed.

**Evidence** [accounts_receivable.py L228–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L228-L238) `ReceivablePayableReport.get_currency_fields`; [accounts_receivable.py L335–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L335-L341) `ReceivablePayableReport.update_sub_total_row`

**Tests cited** `TestAccountsReceivable.test_group_by_party_totals_all_ageing_buckets`

---

<a id="e-acc-rpt-core-1-057"></a>

### E-ACC-RPT-CORE-1-057 · Ledger rows excluded by sales person or sales partner

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

While amounts are accumulated, a ledger row is skipped under a sales person restriction unless its party is a restricted customer or the voucher it settles (`against_voucher_no`) is a restricted sales invoice. With the `sales_partner` filter, a row is skipped unless the voucher it settles is a submitted sales invoice of that partner, so that a return folded onto an invoice follows the partner of the invoice and not its own.

**Evidence** [accounts_receivable.py L240–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L240-L252) `ReceivablePayableReport.get_voucher_balance`

**Tests cited** `TestAccountsReceivable.test_sales_person`, `TestAccountsReceivable.test_receivable_filtered_by_sales_partner`

---

<a id="e-acc-rpt-core-1-058"></a>

### E-ACC-RPT-CORE-1-058 · Which bucket a ledger row settles, including returns

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

A ledger row is applied to the bucket of the voucher it settles, identified by account (unless accounts are ignored), type, number and party. If it settles a Sales Invoice or Purchase Invoice that is itself a return with a recorded original (`return_against`), the row is applied to the original invoice instead, so a payment against a credit note reduces the original invoice. If no bucket is found, the row is applied to the bucket of its own voucher, as a stand-alone invoice, payment or credit note. The chosen bucket takes the row's party type. When the referenced voucher has no bucket, some reference types first get a new bucket of their own, which takes precedence over this fallback (see [E-ACC-RPT-CORE-1-059](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-059)).

**Evidence** [accounts_receivable.py L254–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L254-L273) `ReceivablePayableReport.get_voucher_balance`; [accounts_receivable.py L288–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L288-L296) `ReceivablePayableReport.get_voucher_balance`

**Tests cited** `TestAccountsReceivable.test_payment_against_credit_note`, `TestAccountsReceivable.test_cr_note_flag_to_update_self`

---

<a id="e-acc-rpt-core-1-059"></a>

### E-ACC-RPT-CORE-1-059 · Separate rows for payroll, employee advance and revaluation references

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payroll Entry, Employee Advance, Exchange Rate Revaluation · confidence high

When no bucket exists for the referenced voucher, a new one is created under the referenced voucher's type and number in three cases: the reference is a Payroll Entry; it is an Employee Advance and the `handle_employee_advances` filter is set; or it is an Exchange Rate Revaluation and `for_revaluation_journals` is set. This lets payments and journals booked against such documents be netted on their own row. In other cases no new bucket is created.

**Evidence** [accounts_receivable.py L271–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L271-L286) `ReceivablePayableReport.get_voucher_balance`

---

<a id="e-acc-rpt-core-1-060"></a>

### E-ACC-RPT-CORE-1-060 · Classifying a ledger amount as invoiced, paid or credit note

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Ledger Entry · confidence high

The amount used is the account currency amount when amounts are shown in party currency or a party account is selected, and the company currency amount otherwise; an account currency copy is always kept. The sign of the company currency amount decides the side. A positive amount from a Journal Entry or Payment Entry that refers to another voucher, other than a Payroll Entry, reduces paid; any other positive amount adds to invoiced. A zero or negative amount from an invoice adds to paid only when the invoice settles itself and is not a return, and otherwise adds to the credit note column. A zero or negative amount from any other voucher adds to paid.

**Edge cases**

- For a Payable report the same sign logic is used; the credit note column is labelled Debit Note.
- Whether a row is a return is read from the invoice details loaded for the report (`is_return`). An invoice that is missing from those details, for example because the user cannot list it, is treated as not being a return.

**Formula**

outstanding = invoiced - paid - credit_note

**Evidence** [accounts_receivable.py L298–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L298-L333) `ReceivablePayableReport.update_voucher_balance`; [accounts_receivable.py L1178–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1178-L1180) `ReceivablePayableReport.is_invoice`; [accounts_receivable.py L1175–1176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1175-L1176) `ReceivablePayableReport.is_return`; [accounts_receivable.py L473–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L473-L485) `ReceivablePayableReport.get_invoice_details`

**Tests cited** `TestAccountsReceivable.test_pos_receivable`, `TestAccountsReceivable.test_accounts_receivable_with_partial_payment`, `TestAccountsReceivable.test_partial_refunds_keep_the_rest_of_the_credit`

---

<a id="e-acc-rpt-core-1-061"></a>

### E-ACC-RPT-CORE-1-061 · Outstanding per voucher and its rounding

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

After all ledger rows are applied, each bucket's outstanding is invoiced minus paid minus credit note, rounded to the currency precision, and the same is done separately in account currency. The invoiced total is also kept as the invoice grand total of the row.

**Formula**

outstanding = round(invoiced - paid - credit_note, p)

**Evidence** [accounts_receivable.py L351–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L351-L363) `ReceivablePayableReport.build_data`

---

<a id="e-acc-rpt-core-1-062"></a>

### E-ACC-RPT-CORE-1-062 · Which vouchers are listed

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

A voucher is listed only when its outstanding is at least one unit of the currency precision in absolute value (10 to the power of minus precision). Normally the company currency figure must reach that threshold and either the account currency figure must also reach it or the voucher number is an exchange revaluation or exchange gain or loss journal. With `for_revaluation_journals`, it is enough that either figure reaches it. All other vouchers are dropped.

**Evidence** [accounts_receivable.py L365–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L365-L379) `ReceivablePayableReport.build_data`

**Tests cited** `TestAccountsReceivable.test_accounts_receivable_output_for_minor_outstanding`, `TestAccountsReceivable.test_exchange_revaluation_for_party`

---

<a id="e-acc-rpt-core-1-063"></a>

### E-ACC-RPT-CORE-1-063 · Splitting an invoice row by payment terms

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice · confidence high

With the `based_on_payment_terms` filter, a listed Sales Invoice or Purchase Invoice is broken into one row per payment term; only terms whose outstanding is greater than 0 are shown, followed by a row for any payment or credit left over. An invoice without payment terms, and every other voucher type, is shown as a single row.

**Evidence** [accounts_receivable.py L381–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L381-L397) `ReceivablePayableReport.build_data`; [accounts_receivable.py L1178–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1178-L1180) `ReceivablePayableReport.is_invoice`

---

<a id="e-acc-rpt-core-1-064"></a>

### E-ACC-RPT-CORE-1-064 · Party subtotals and grand total rows

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

When grouping by party, each row is added to its party subtotal, and when the party changes the previous party's subtotal is appended with a blank row after it and is added into the Total subtotal. After the last row the last party's subtotal is appended, and if there is any data the Total row follows. The Total subtotal is not set up when amounts are in party currency, and then an empty row is appended in its place.

**Porting notes**

- Grouping relies on the ledger query being ordered by party first.

**Evidence** [accounts_receivable.py L404–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L404-L416) `ReceivablePayableReport.append_row`; [accounts_receivable.py L343–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L343-L349) `ReceivablePayableReport.append_subtotal_row`; [accounts_receivable.py L399–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L399-L402) `ReceivablePayableReport.build_data`

**Tests cited** `TestAccountsReceivable.test_group_by_party`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-065"></a>

### E-ACC-RPT-CORE-1-065 · Row completion order

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

Every row that is output, including a payment term row or an extra payment row, is completed in the same order: future and draft payments are allocated, invoice details are added, party details and the currency are set, and ageing is computed.

**Evidence** [accounts_receivable.py L404–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L404-L408) `ReceivablePayableReport.append_row`

---

<a id="e-acc-rpt-core-1-066"></a>

### E-ACC-RPT-CORE-1-066 · Invoice details copied onto a row

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice, Journal Entry · confidence high

The details held for the voucher number are copied onto the row. A row that already has a due date, such as a payment term row, keeps it instead of the invoice's due date. For a Sales Invoice row the delivery notes are added when `show_delivery_notes` is set, and when `show_sales_person` is set and the invoice has a sales team, the sales persons are joined into one comma separated text.

**Edge cases**

- The stored details are shared by all rows of a voucher, and a row that already has a due date removes `due_date` from them. An extra payment or credit row made after a shown payment term row therefore gets no due date, and under Due Date ageing it ages from its posting date.

**Porting notes**

- Removing the due date changes the cached detail record itself, so later uses of the same record no longer see it.

**Evidence** [accounts_receivable.py L418–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L418-L430) `ReceivablePayableReport.set_invoice_details`; [accounts_receivable.py L666–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L666-L680) `ReceivablePayableReport.allocate_extra_payments_or_credits`; [accounts_receivable.py L837–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L837-L841) `ReceivablePayableReport.set_ageing`

---

<a id="e-acc-rpt-core-1-067"></a>

### E-ACC-RPT-CORE-1-067 · Delivery notes shown per sales invoice

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Delivery Note · confidence high

When delivery notes are requested and at least one invoice was remembered, the map combines two links: delivery notes named on submitted Sales Invoice Item rows of those invoices, and Delivery Note Item rows that point to those invoices through `against_sales_invoice`. The second lookup does not filter by document status, so draft and cancelled delivery notes are included. Each invoice's delivery notes are de-duplicated and shown comma separated; an invoice without any gets no value.

**Porting notes**

- The comma separated order comes from a set and is not stable.

**Evidence** [accounts_receivable.py L437–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L437-L471) `ReceivablePayableReport.build_delivery_note_map`; [accounts_receivable.py L432–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L432-L435) `ReceivablePayableReport.set_delivery_notes`

---

<a id="e-acc-rpt-core-1-068"></a>

### E-ACC-RPT-CORE-1-068 · Receivable invoice details and sales team

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Sales Team · confidence high

For a receivable report, the details are the due date, customer purchase order number (`po_no`), sales partner and return flag of submitted sales invoices of the company posted up to the report date, read through a permission-checked list. When sales persons are requested, the sales persons of every Sales Team row whose parent type is Sales Invoice are collected per invoice, without filtering by company, date or status.

**Evidence** [accounts_receivable.py L473–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L473-L503) `ReceivablePayableReport.get_invoice_details`

---

<a id="e-acc-rpt-core-1-069"></a>

### E-ACC-RPT-CORE-1-069 · Payable invoice details and journal entry bill details

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Purchase Invoice, Journal Entry · confidence high

For a payable report, the details are the due date, supplier bill number (`bill_no`), bill date and return flag of submitted purchase invoices of the company posted up to the report date. In both report kinds, submitted journal entries of the company up to the report date add their due date, bill number and bill date, but only when the journal has a bill number. All these lists are permission-checked, so details of documents the user cannot list stay blank.

**Evidence** [accounts_receivable.py L505–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L505-L534) `ReceivablePayableReport.get_invoice_details`

---

<a id="e-acc-rpt-core-1-070"></a>

### E-ACC-RPT-CORE-1-070 · Party details and row currency

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

When the row has a party, a receivable report adds the customer name, territory, customer group and primary contact, and a payable report adds the supplier name and supplier group; a party that is not found adds nothing. Details are cached per party. The row currency is the account currency when amounts are in party currency or a party account is selected, and the company currency otherwise.

**Porting notes**

- These master lookups are made without a permission check.

**Evidence** [accounts_receivable.py L536–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L536-L544) `ReceivablePayableReport.set_party_details`; [accounts_receivable.py L1182–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1182-L1198) `ReceivablePayableReport.get_party_details`

**Tests cited** `TestAccountsReceivable.test_report_output_if_party_is_missing`

---

<a id="e-acc-rpt-core-1-071"></a>

### E-ACC-RPT-CORE-1-071 · Payment term source rows and their order

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice, Payment Schedule · confidence high

The terms are the payment schedule rows of the invoice, only if the invoice is not a return. For a report date before today they are taken in due date order; otherwise rows are taken by stored paid amount from highest to lowest and then by due date. An invoice with no such rows, which includes credit and debit notes, gets an empty term list and is left as one row.

**Evidence** [accounts_receivable.py L559–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L559-L585) `ReceivablePayableReport.get_payment_terms`; [accounts_receivable.py L653–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L653-L654) `ReceivablePayableReport.is_historical_report`

---

<a id="e-acc-rpt-core-1-072"></a>

### E-ACC-RPT-CORE-1-072 · Removing the invoicing advance before term allocation

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice · confidence high

The advance allocated on the invoice (`total_advance`) is not recorded in the payment schedule, so it is subtracted from the row's paid amount before terms are filled. The advance is in the party account currency; it is used as is when amounts are shown in party currency, a party account is selected or the party account currency equals the company currency, and is otherwise multiplied by the invoice conversion rate, without rounding.

**Evidence** [accounts_receivable.py L587–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L587-L591) `ReceivablePayableReport.get_payment_terms`; [accounts_receivable.py L602–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L602-L612) `ReceivablePayableReport.get_advance_in_report_currency`

**Tests cited** `TestAccountsReceivable.test_payment_terms_with_advance_on_foreign_currency`

---

<a id="e-acc-rpt-core-1-073"></a>

### E-ACC-RPT-CORE-1-073 · One or several payment terms

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Schedule · confidence high

Payment term rows are built from copies of the invoice row taken before the advance was removed from its paid figure. An invoice with exactly one schedule row that names a payment term is handled by a separate shortcut that uses that saved copy directly and stops; otherwise a fresh copy is made for each schedule row. Both paths produce one term row per schedule row with the same amounts.

**Evidence** [accounts_receivable.py L580–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L580-L600) `ReceivablePayableReport.get_payment_terms`

---

<a id="e-acc-rpt-core-1-074"></a>

### E-ACC-RPT-CORE-1-074 · Amounts of a payment term row

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Schedule · confidence high

A term row's invoiced amount comes from the company currency field of the schedule (`base_payment_amount`). The paid amount comes from `base_paid_amount` and the discount from `discounted_amount`, but only when the report date is today or later; when the report date is before today, both are replaced by 0, so the term starts with nothing paid and its outstanding equals its invoiced amount (see [E-ACC-RPT-CORE-1-075](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-075)). The transaction currency fields (`payment_amount`, `paid_amount`) are used instead of the company currency fields only when party currency is requested and the invoice currency equals the party account currency, unless company, invoice and party account currencies are all the same. The row carries the due date, the description or else the payment term name, a zero credit note, paid equal to the schedule paid plus the discount, and outstanding equal to invoiced minus both. The invoice's own invoiced total is kept as the invoice grand total.

**Conditions**

- The stored paid and discounted amounts count only when the report date is not before today.

**Edge cases**

- A party account filter alone does not switch the term amounts to account currency, although the invoice balances are then in account currency.
- The discounted amount is never converted between currencies.

**Formula**

term outstanding = term invoiced - schedule paid - discount, where schedule paid = discount = 0 when report date &lt; today

**Evidence** [accounts_receivable.py L614–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L614-L648) `ReceivablePayableReport.append_payment_term`; [accounts_receivable.py L653–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L653-L654) `ReceivablePayableReport.is_historical_report`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-rpt-core-1-075"></a>

### E-ACC-RPT-CORE-1-075 · Past-date reports ignore schedule paid amounts

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Schedule · confidence high

When the report date is before today, the schedule's stored paid and discounted amounts are ignored because they reflect today, and only ledger amounts up to the report date are spread over the terms. When the report date is today or later, the stored amounts are used; if the stored paid amount is not zero, paid plus discount is subtracted from the invoice row's remaining paid figure so that it is not allocated again.

**Edge cases**

- A term with a discount but no paid amount shows the discount as paid on the term without reducing the invoice's remaining paid figure.

**Evidence** [accounts_receivable.py L631–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L631-L651) `ReceivablePayableReport.append_payment_term`; [accounts_receivable.py L653–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L653-L654) `ReceivablePayableReport.is_historical_report`

**Tests cited** `TestAccountsReceivable.test_payment_terms_as_of_a_date_before_a_term_payment`, `TestAccountsReceivable.test_payment_terms_as_of_a_date_allocate_earlier_payments_by_due_date`, `TestAccountsReceivable.test_payment_terms_as_of_a_date_ignore_later_discounts`

---

<a id="e-acc-rpt-core-1-076"></a>

### E-ACC-RPT-CORE-1-076 · Spreading remaining payments and credits over terms

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Schedule · confidence high

The terms are filled in the order they were read. A term with no paid amount yet receives from the invoice's remaining paid figure the smaller of that figure and the term outstanding. A term that still has an outstanding then receives from the remaining credit note figure in the same way. Each amount taken lowers both the term outstanding and the remaining figure. The finished term rows are sorted by due date.

**Edge cases**

- A negative remaining figure is moved onto the first eligible term as it is, raising its outstanding.

**Formula**

allocated = remaining if remaining &lt;= term outstanding else term outstanding

**Evidence** [accounts_receivable.py L546–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L546-L557) `ReceivablePayableReport.allocate_outstanding_based_on_payment_terms`; [accounts_receivable.py L656–664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L656-L664) `ReceivablePayableReport.allocate_closing_to_term`

**Tests cited** `TestAccountsReceivable.test_draft_payments_are_split_across_payment_terms`

---

<a id="e-acc-rpt-core-1-077"></a>

### E-ACC-RPT-CORE-1-077 · Extra row for payments or credits beyond the terms

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Schedule · confidence high

If paid or credit note figures remain above 0 after the terms are filled, one additional row is made from the invoice row with invoiced set to 0 and the remaining positive figures kept. Its outstanding is 0 minus paid minus credit note, a negative amount, and the row goes through the normal row completion.

**Edge cases**

- A figure that is not positive is not reset on the copied row and still enters the outstanding.

**Formula**

outstanding = -(paid) - credit_note

**Evidence** [accounts_receivable.py L666–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L666-L680) `ReceivablePayableReport.allocate_extra_payments_or_credits`

---

<a id="e-acc-rpt-core-1-078"></a>

### E-ACC-RPT-CORE-1-078 · Collecting future and draft payments

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Entry, Journal Entry · confidence high

Only with `show_future_payments`: rows from payment entries and journal entries are collected. Those with a non-zero amount and a referenced document are grouped by referenced document and party; submitted ones go to the future payments and all others to the draft payments.

**Evidence** [accounts_receivable.py L682–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L682-L691) `ReceivablePayableReport.get_future_payments`

**Tests cited** `TestAccountsReceivable.test_draft_payments_need_the_future_payments_filter`, `TestAccountsReceivable.test_submitted_draft_payment_moves_to_paid_amount`

---

<a id="e-acc-rpt-core-1-079"></a>

### E-ACC-RPT-CORE-1-079 · Future and draft payment entries

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Entry · confidence high

A payment entry qualifies when it is submitted and posted after the report date, or is a draft of any date, and its party type is one of the report's party types. Each reference line gives its allocated amount, and in company currency the allocated amount times the source exchange rate for a Receive payment and times the target exchange rate otherwise. The reference shown is the payment's reference number and date. No company or party filter is applied here.

**Evidence** [accounts_receivable.py L698–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L698-L722) `ReceivablePayableReport.get_future_payments_from_payment_entry`; [accounts_receivable.py L693–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L693-L696) `ReceivablePayableReport.get_future_or_draft_condition`

**Tests cited** `TestAccountsReceivable.test_future_payments`, `TestAccountsReceivable.test_future_payments_on_foreign_currency`

---

<a id="e-acc-rpt-core-1-080"></a>

### E-ACC-RPT-CORE-1-080 · Future and draft journal entries

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Journal Entry · confidence high

Journal account lines qualify under the same submitted-later or draft condition when they have one of the report's party types and a referenced document. Lines are summed per journal, referenced document, party and date. When a party filter is set, the amount is net: debit minus credit for payables and credit minus debit for receivables. Without a party filter only the debit side for payables, or the credit side for receivables, is summed. Only groups with an account currency amount above 0 are kept.

**Edge cases**

- The party filter only changes how amounts are netted; it does not narrow the rows.

**Evidence** [accounts_receivable.py L724–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L724-L783) `ReceivablePayableReport.get_future_payments_from_journal_entry`; [accounts_receivable.py L693–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L693-L696) `ReceivablePayableReport.get_future_or_draft_condition`

**Tests cited** `TestAccountsReceivable.test_future_payments_from_journal_entry`, `TestAccountsReceivable.test_draft_journal_entry_is_shown_in_separate_column`

---

<a id="e-acc-rpt-core-1-081"></a>

### E-ACC-RPT-CORE-1-081 · Allocating future and draft payments to a row

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice, Journal Entry · confidence high

With `show_future_payments`, future payments of the row's voucher and party are allocated up to the row outstanding. Draft payments are then allocated up to the outstanding left after the future amount. The remaining balance is outstanding minus both.

**Formula**

remaining_balance = outstanding - future_amount - draft_payment_amount

**Evidence** [accounts_receivable.py L785–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L785-L798) `ReceivablePayableReport.allocate_future_payments`

**Tests cited** `TestAccountsReceivable.test_future_payments_do_not_change_outstanding`, `TestAccountsReceivable.test_draft_payments_are_shown_in_separate_column`, `TestAccountsReceivable.test_draft_payments_are_limited_to_remaining_balance`

---

<a id="e-acc-rpt-core-1-082"></a>

### E-ACC-RPT-CORE-1-082 · Consuming payment amounts across rows

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Entry, Journal Entry · confidence high

Payments are used one after another: each gives the smaller of its unused amount and the balance still open (the larger of the two when the open balance is negative), and the amount used is removed from the payment so that a later row, such as the next payment term, only gets the rest. The account currency amount is used when `in_party_currency` is set and the company currency amount otherwise. The references of the payments used are listed as reference/date separated by commas, or nothing when none was used.

**Edge cases**

- The choice of payment amount depends only on `in_party_currency`. With a `party_account` filter and party currency not requested, outstanding amounts are in account currency while the future and draft payment amounts are in company currency.

**Evidence** [accounts_receivable.py L800–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L800-L813) `ReceivablePayableReport.allocate_payments`; [accounts_receivable.py L305–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L305-L308) `ReceivablePayableReport.update_voucher_balance`

---

<a id="e-acc-rpt-core-1-083"></a>

### E-ACC-RPT-CORE-1-083 · Return invoices folded onto their originals

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice · confidence high

The return links are read from submitted return invoices of the company posted up to the report date whose `update_outstanding_for_self` is 0: sales invoices for a receivable report and purchase invoices for a payable report. When both a party type and parties are filtered, only those parties' returns are read. A return that keeps its own outstanding is therefore not folded.

**Evidence** [accounts_receivable.py L815–835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L815-L835) `ReceivablePayableReport.get_return_entries`

**Tests cited** `TestAccountsReceivable.test_cr_note_flag_to_update_self`

---

<a id="e-acc-rpt-core-1-084"></a>

### E-ACC-RPT-CORE-1-084 · Ageing basis date

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

With `ageing_based_on` equal to Due Date the row ages from its due date, or from the posting date when it has none. With Supplier Invoice Date it ages from the bill date, or the posting date when there is none. In any other case it ages from the posting date.

**Evidence** [accounts_receivable.py L837–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L837-L846) `ReceivablePayableReport.set_ageing`

**Tests cited** `TestAccountsPayable.test_supplier_invoice_date_ageing_without_bill_date`

---

<a id="e-acc-rpt-core-1-085"></a>

### E-ACC-RPT-CORE-1-085 · Age in days and ageing bucket

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports; called-by:payment_period_based_on_invoice_date.execute` · applies to Accounts Receivable report, Accounts Payable report, Payment Period Based On Invoice Date report · confidence high

All numbered buckets are first set to 0. When both the ageing date and the basis date exist, the age is the whole number of days from the basis date to the ageing date. The whole outstanding goes into the first bucket whose upper boundary is greater than or equal to the age, and into the extra last bucket when the age exceeds every boundary. The payment period report uses the same function with the boundaries 30, 60 and 90 and measures from invoice date to payment date.

**Formula**

age = ageing date - basis date in days; bucket = first i with age &lt;= boundary i

**Evidence** [accounts_receivable.py L860–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L860-L872) `ReceivablePayableReport.get_ageing_data`; [payment_period_based_on_invoice_date.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/payment_period_based_on_invoice_date/payment_period_based_on_invoice_date.py#L30-L47) `execute`

---

<a id="e-acc-rpt-core-1-086"></a>

### E-ACC-RPT-CORE-1-086 · Not yet due amounts and total due

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

When the basis date is after the ageing date, the whole outstanding goes to the not yet aged bucket `range0`, all numbered buckets are 0 and the total due is 0. Otherwise `range0` is 0 and the total due is the sum of the numbered buckets.

**Evidence** [accounts_receivable.py L848–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L848-L858) `ReceivablePayableReport.set_ageing`

**Tests cited** `TestAccountsPayableSummary.test_03_not_yet_due_in_range0`

---

<a id="e-acc-rpt-core-1-087"></a>

### E-ACC-RPT-CORE-1-087 · Payment ledger query

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Ledger Entry · confidence high

The ledger rows read are those that are not delinked (`delinked` equal to 0), posted on or before the report date and matching all prepared filters. The user's permission conditions on Payment Ledger Entry are added when there are any. Rows are ordered by party and posting date when grouping by party, and by posting date and party otherwise.

**Porting notes**

- Rows that tie on the ordering keys come back in database order.

**Evidence** [accounts_receivable.py L874–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L874-L921) `ReceivablePayableReport.prepare_ple_query`

---

<a id="e-acc-rpt-core-1-088"></a>

### E-ACC-RPT-CORE-1-088 · Remarks in the ledger query

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Payment Ledger Entry · confidence high

Remarks are read only with `show_remarks`. When Accounts Settings `receivable_payable_remarks_length` is set, only that many leading characters are read; otherwise the full text is read.

**Settings**

- Accounts Settings `receivable_payable_remarks_length`

**Evidence** [accounts_receivable.py L905–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L905-L911) `ReceivablePayableReport.prepare_ple_query`

---

<a id="e-acc-rpt-core-1-089"></a>

### E-ACC-RPT-CORE-1-089 · Restriction by sales person user permission

`permission` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Person, Accounts Receivable report · confidence high

Only a receivable report applies sales person permissions. If the current user has user permissions on Sales Person, the sales persons allowed for a given parent type are those whose permission is not limited to another document type. Without such permissions, or for a payable report, there is no restriction.

**Evidence** [accounts_receivable.py L923–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L923-L931) `ReceivablePayableReport.get_permitted_sales_persons`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

---

<a id="e-acc-rpt-core-1-090"></a>

### E-ACC-RPT-CORE-1-090 · Customers and invoices selected by sales person

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Person, Sales Team, Customer, Sales Invoice · confidence high

This runs when the `sales_person` filter is set or a permission restriction exists. The Sales Team rows of customers and of sales invoices are searched, limited for each parent type to the permitted sales persons (none permitted matches nothing). A chosen sales person also includes every sales person below it in the tree, and both restrictions must hold together. The matching customers and invoices become the only ones the report may show; if nothing matches, the report is empty rather than unrestricted.

**Evidence** [accounts_receivable.py L933–970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L933-L970) `ReceivablePayableReport.get_sales_invoices_or_customers_based_on_sales_person`

**Tests cited** `TestAccountsReceivable.test_sales_person`

---

<a id="e-acc-rpt-core-1-091"></a>

### E-ACC-RPT-CORE-1-091 · Sales invoices selected by sales partner

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice · confidence high

With the `sales_partner` filter, the submitted sales invoices of the company that carry that partner are collected, without a date limit. Without the filter nothing is collected.

**Evidence** [accounts_receivable.py L972–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L972-L986) `ReceivablePayableReport.get_invoices_based_on_sales_partner`

---

<a id="e-acc-rpt-core-1-092"></a>

### E-ACC-RPT-CORE-1-092 · Assembly of the ledger filters

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

For each party type of the report the common filters are added, then customer filters and the exclusion of employee rows for a receivable report, or supplier filters for a payable report. After that come the cost center filter, the project filter (exact match on any selected project), party user permissions and accounting dimension filters. If there is no party type at all, none of the common filters are added.

**Evidence** [accounts_receivable.py L988–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L988-L1010) `ReceivablePayableReport.prepare_conditions`; [accounts_receivable.py L1096–1097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1096-L1097) `ReceivablePayableReport.exclude_employee_transaction`

**Tests cited** `TestAccountsReceivable.test_project_filter`, `TestAccountsPayable.test_project_filter`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-093"></a>

### E-ACC-RPT-CORE-1-093 · Company, finance book, party and account filters

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

The query is limited to the company and, when given, to the exact finance book, party type and selected parties. With a party account only that account is read. Without one, all accounts of the company whose account type is Receivable or Payable, as the report requires, are read; if the company has no such account, no account restriction is applied.

**Edge cases**

- Without a finance book filter, rows of all finance books are included.

**Evidence** [accounts_receivable.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1034-L1059) `ReceivablePayableReport.add_common_filters`

**Tests cited** `TestAccountsReceivable.test_party_account_filter`, `TestAccountsReceivable.test_multi_select_party_filter`, `TestAccountsReceivable.test_usd_customer_filter`

---

<a id="e-acc-rpt-core-1-094"></a>

### E-ACC-RPT-CORE-1-094 · Customer group, territory and terms template filters

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Customer, Sales Invoice · confidence high

A customer group or territory filter limits parties to customers in the chosen groups or territories or anything below them. A payment terms template filter keeps a ledger row when its party is a customer whose default terms (`payment_terms`) equal the template, or when the voucher it settles is a sales invoice with that template.

**Edge cases**

- A customer group or territory that is empty or does not exist stops the report (see [E-ACC-RPT-CORE-1-102](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-102)).

**Evidence** [accounts_receivable.py L1061–1094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1061-L1094) `ReceivablePayableReport.add_customer_filters`

**Tests cited** `TestAccountsReceivable.test_customer_group_filter`, `TestAccountsReceivable.test_multi_customer_group_filter`, `TestAccountsReceivable.test_territory_filter`, `TestAccountsReceivable.test_payment_terms_template_filters`

---

<a id="e-acc-rpt-core-1-095"></a>

### E-ACC-RPT-CORE-1-095 · Supplier group and terms template filters

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Supplier, Purchase Invoice · confidence high

A supplier group filter limits parties to suppliers in the chosen groups or below. A payment terms template filter keeps a ledger row when its party is a supplier whose default terms equal the template, or when the voucher it settles is a purchase invoice with that template.

**Edge cases**

- A supplier group that is empty or does not exist stops the report (see [E-ACC-RPT-CORE-1-102](/kb/rules/e-acc-rpt-core-1-1/#e-acc-rpt-core-1-102)).

**Evidence** [accounts_receivable.py L1099–1120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1099-L1120) `ReceivablePayableReport.add_supplier_filters`

**Tests cited** `TestAccountsPayable.test_supplier_group_filter`, `TestAccountsPayable.test_payment_terms_template_filters`

---

<a id="e-acc-rpt-core-1-096"></a>

### E-ACC-RPT-CORE-1-096 · Invoices matched by payment terms template

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Sales Invoice, Purchase Invoice · confidence high

The invoices with the template are limited to the company and further by the party group (with sub-groups), the selected parties, the cost centers (with children) and the party account, matched on `debit_to` for sales invoices and `credit_to` for purchase invoices. No document status is filtered.

**Evidence** [accounts_receivable.py L1122–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1122-L1155) `ReceivablePayableReport.add_payment_term_template_filters`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-097"></a>

### E-ACC-RPT-CORE-1-097 · Party user permissions

`permission` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Customer, Supplier, Payment Ledger Entry · confidence high

Because the party of a ledger row is a dynamic link, the engine applies party permissions itself. For each party type of the report on which the user has user permissions, rows of that party type are limited to the permitted parties that are not restricted to another document type; if none are permitted, all rows of that type are hidden. Rows of other party types are unaffected.

**Evidence** [accounts_receivable.py L1012–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1012-L1028) `ReceivablePayableReport.add_user_permission_filters`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

**Tests cited** `TestAccountsReceivable.test_accounts_receivable_respects_user_permissions`

---

<a id="e-acc-rpt-core-1-098"></a>

### E-ACC-RPT-CORE-1-098 · Cost center filter

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Cost Center · confidence high

A cost center filter includes each chosen cost center and all cost centers below it. The value may be a list or comma separated text.

**Refused when**

- A chosen cost center does not exist.

**Evidence** [accounts_receivable.py L1030–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1030-L1032) `ReceivablePayableReport.get_cost_center_conditions`; [financial_statements.py L841–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L841-L854) `get_cost_centers_with_children`

**Tests cited** `TestAccountsReceivable.test_cost_center_filter`

---

<a id="e-acc-rpt-core-1-099"></a>

### E-ACC-RPT-CORE-1-099 · Accounting dimension filters

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounting Dimension · confidence high

For every enabled accounting dimension that has a filter value, ledger rows must match one of the chosen values. For a dimension whose document type is a tree, the values are first expanded to include all their descendants, and the expanded list replaces the filter value.

**Evidence** [accounts_receivable.py L1157–1173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1157-L1173) `ReceivablePayableReport.add_accounting_dimensions_filters`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [accounting_dimension.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L335-L346) `get_dimension_with_children`

---

<a id="e-acc-rpt-core-1-101"></a>

### E-ACC-RPT-CORE-1-101 · Party group filters include sub-groups

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Customer Group, Supplier Group · confidence high

Group filters apply only to the party types Customer and Supplier; for any other party type the group list is empty. The chosen values of the matching group tree are expanded to the groups and all groups below them.

**Evidence** [accounts_receivable.py L1406–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1406-L1410) `get_party_group_with_children`

---

<a id="e-acc-rpt-core-1-102"></a>

### E-ACC-RPT-CORE-1-102 · Expansion of tree filter values and its refusals

`validation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Customer Group, Supplier Group, Territory · confidence high

The values may be a list or comma separated text, which is split, trimmed and cleared of empty pieces. Every named node must exist; the result is the set of all nodes within the bounds of any of them, without duplicates.

**Refused when**

- The filter contains no usable value; the user is asked to select a valid record of that type.
- A named group or territory does not exist; the message names it.

**Evidence** [accounts_receivable.py L1413–1429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1413-L1429) `get_nested_set_children`

---

<a id="e-acc-rpt-core-1-103"></a>

### E-ACC-RPT-CORE-1-103 · Receivable and payable report: identifying columns

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

The columns start with posting date, party type, party and the party account, labelled according to the report kind. A party name column is added when the naming rule is Naming Series, and a receivable report adds the customer contact. Then follow cost center, project, voucher type, voucher number and due date; a payable report adds bill number and bill date. The party account column is always pinned, as is the party name column when present; the party column is pinned unless the naming rule is Naming Series or Auto Name.

**Evidence** [accounts_receivable.py L1200–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1200-L1273) `ReceivablePayableReport.get_columns`

---

<a id="e-acc-rpt-core-1-104"></a>

### E-ACC-RPT-CORE-1-104 · Receivable and payable report: amount and optional columns

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

With payment terms a term column and the invoice grand total are added. Amount columns are invoiced, paid, credit or debit note, outstanding, age, the ageing buckets and currency. Future payments add the future reference and amount, draft reference and amount, and remaining balance. A receivable report adds the purchase order number, territory, customer group and, when asked, delivery notes (with `show_delivery_notes`), sales person (with `show_sales_person`) and sales partner (with the `sales_partner` filter); a payable report adds the supplier group. Remarks are added when requested.

**Evidence** [accounts_receivable.py L1275–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1275-L1334) `ReceivablePayableReport.get_columns`

---

<a id="e-acc-rpt-core-1-105"></a>

### E-ACC-RPT-CORE-1-105 · Column defaults

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

A column without a field name derives it from its label. Columns are currency columns by default, formatted with the row's `currency`; date columns are 90 wide and others 120 wide unless given.

**Evidence** [accounts_receivable.py L1336–1353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1336-L1353) `ReceivablePayableReport.add_column`

---

<a id="e-acc-rpt-core-1-106"></a>

### E-ACC-RPT-CORE-1-106 · Ageing column labels

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

The ageing columns are first one labelled "&lt;0" for amounts not yet aged, then one per boundary and a last one ending in Above. A label runs from the previous boundary plus 1 (0 for the first) to the current boundary.

**Evidence** [accounts_receivable.py L1355–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1355-L1370) `ReceivablePayableReport.setup_ageing_columns`

---

<a id="e-acc-rpt-core-1-107"></a>

### E-ACC-RPT-CORE-1-107 · Ageing chart

`report` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Accounts Receivable report, Accounts Payable report · confidence high

The chart is a percentage chart with one dataset per row that is not bold, holding `range0` and every numbered bucket rounded to the system float precision (2 when unset). Subtotal rows are bold and left out; blank separator rows contribute zeros.

**Conditions**

- For the consolidated receivable and payable reports the chart is returned only when the rows carry at most one currency; with mixed currencies no chart is returned.

**Evidence** [accounts_receivable.py L1372–1386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1372-L1386) `ReceivablePayableReport.get_chart_data`; [consolidated_accounts_receivable.py L38–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L38-L42) `ConsolidatedReceivablePayable.run`

---

<a id="e-acc-rpt-core-1-108"></a>

### E-ACC-RPT-CORE-1-108 · Exchange revaluation journals

`calculation` · trigger `report:Accounts Receivable; report:Accounts Payable; called-by:AccountsReceivableSummary.get_data; called-by:ProcessStatementOfAccounts statement builder; called-by:customer_overview.receivables; called-by:supplier_overview.payables; called-by:consolidated receivable and payable reports` · applies to Journal Entry · confidence high

The report collects the journal entries of the company posted up to the report date whose entry type is Exchange Rate Revaluation or Exchange Gain Or Loss. Their balances are listed even when only the company currency amount is outstanding. The query does not filter by document status.

**Evidence** [accounts_receivable.py L1388–1403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1388-L1403) `ReceivablePayableReport.get_exchange_rate_revaluations`

**Tests cited** `TestAccountsReceivable.test_exchange_revaluation_for_party`

---

<a id="e-acc-rpt-core-1-109"></a>

### E-ACC-RPT-CORE-1-109 · Receivable and payable summaries: execution

`report` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to Accounts Receivable Summary report, Accounts Payable Summary report, Supplier · confidence high

The summary reports set the account type (Receivable or Payable), its party types and the naming rule (Selling Settings `cust_master_name` or Buying Settings `supp_master_name`), build the columns and then the data, and return only those two. The data is built by first running the full detail report with the same filters and using its rows.

**Settings**

- Selling Settings `cust_master_name` is the party naming rule of the receivable summary.
- Buying Settings `supp_master_name` is the party naming rule used by the report.

**Evidence** [accounts_receivable_summary.py L15–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L15-L21) `execute`; [accounts_payable_summary.py L10–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_payable_summary/accounts_payable_summary.py#L10-L15) `execute`; [accounts_receivable_summary.py L25–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L25-L31) `AccountsReceivableSummary.run`; [accounts_receivable_summary.py L33–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L33-L36) `AccountsReceivableSummary.get_data`

**Tests cited** `TestAccountsReceivable.test_01_receivable_summary_output`, `TestAccountsPayableSummary.test_01_payable_summary_output`

---

<a id="e-acc-rpt-core-1-110"></a>

### E-ACC-RPT-CORE-1-110 · Summing detail rows per party

`calculation` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to Accounts Receivable Summary report, Accounts Payable Summary report · confidence high

Detail rows are grouped by party only. For each party the invoiced, paid, credit note, outstanding, total due, future, draft payment and ageing bucket amounts are added up; a missing value counts as 0. The party type is that of the first row seen.

**Edge cases**

- The remaining balance and age are not summed here; the remaining balance is recomputed for the output row.
- With `based_on_payment_terms`, the detail rows of an invoice with a schedule are only the terms with outstanding above 0 plus any extra payment row, so the invoiced and paid sums leave out fully settled terms.

**Evidence** [accounts_receivable_summary.py L79–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L79-L90) `AccountsReceivableSummary.get_party_total`; [accounts_receivable_summary.py L106–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L106-L125) `AccountsReceivableSummary.init_party_total`; [accounts_receivable.py L381–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L381-L393) `ReceivablePayableReport.build_data`

---

<a id="e-acc-rpt-core-1-111"></a>

### E-ACC-RPT-CORE-1-111 · Advance amount per party

`calculation` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to Accounts Receivable Summary report, Accounts Payable Summary report · confidence high

Only detail rows whose voucher type is not one of the registered invoice document types (Sales Invoice and Purchase Invoice in this application) add to the advance. Each adds the part of its paid amount that exceeds its own invoiced amount, so payments that only settle a debt booked by a journal entry are not counted as advance.

**Formula**

advance = sum over non-invoice rows of max(paid - invoiced, 0)

**Evidence** [accounts_receivable_summary.py L82–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L82-L95) `AccountsReceivableSummary.get_party_total`; [accounts_receivable_summary.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L99-L104) `AccountsReceivableSummary.get_unallocated_credit`; [hooks.py L636–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L636-L636) `<module>`

**Tests cited** `TestAccountsPayableSummary.test_05_advance_follows_cost_center_filter`, `TestAccountsPayableSummary.test_06_payment_against_journal_entry_is_not_advance`

---

<a id="e-acc-rpt-core-1-112"></a>

### E-ACC-RPT-CORE-1-112 · Descriptive fields of a summary row

`report` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to Accounts Receivable Summary report, Accounts Payable Summary report · confidence high

The currency of a party summary row is overwritten by every detail row, so the last row decides it. Territory, customer group and supplier group are also taken from the detail rows, but only a non-empty value replaces an earlier one. Each non-empty sales person text is appended to a list, and with the `sales_partner` filter the last non-empty sales partner is kept.

**Edge cases**

- The same sales person can appear several times in the collected list.

**Evidence** [accounts_receivable_summary.py L127–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L127-L137) `AccountsReceivableSummary.set_party_details`

**Tests cited** `TestAccountsReceivable.test_03_summary_sales_partner_column`

---

<a id="e-acc-rpt-core-1-113"></a>

### E-ACC-RPT-CORE-1-113 · Summary rows: exclusion, name and paid amount

`report` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to Accounts Receivable Summary report, Accounts Payable Summary report · confidence high

A party whose outstanding rounds to 0 at the currency precision is left out. With naming by Naming Series the row shows the supplier or customer name. The advance is shown in its own column and subtracted from the paid amount.

**Formula**

paid shown = total paid - advance

**Evidence** [accounts_receivable_summary.py L43–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L43-L66) `AccountsReceivableSummary.get_data`

---

<a id="e-acc-rpt-core-1-114"></a>

### E-ACC-RPT-CORE-1-114 · GL balance, difference and remaining balance in summaries

`calculation` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to Accounts Receivable Summary report, Accounts Payable Summary report · confidence high

With `show_gl_balance` the row shows the general ledger balance of the party and the difference, outstanding minus that balance, a missing balance counting as 0. With future payments the remaining balance is outstanding minus the future amount minus the draft amount.

**Edge cases**

- The detail report is run on a copy of the filters, so a company it fills in by default does not reach this report: with no `company` filter the ledger balance query matches no entries.

**Formula**

diff = outstanding - gl_balance

**Evidence** [accounts_receivable_summary.py L40–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L40-L41) `AccountsReceivableSummary.get_data`; [accounts_receivable_summary.py L68–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L68-L75) `AccountsReceivableSummary.get_data`; [accounts_receivable_summary.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L33-L35) `AccountsReceivableSummary.get_data`; [accounts_receivable_summary.py L218–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L218-L222) `AccountsReceivableSummary.get_gl_balance`; [accounts_receivable.py L52–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L52-L53) `ReceivablePayableReport.__init__`; [accounts_receivable.py L85–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L85-L87) `ReceivablePayableReport.set_defaults`

**Tests cited** `TestAccountsPayableSummary.test_02_gl_balance_and_future_payment_columns`

---

<a id="e-acc-rpt-core-1-115"></a>

### E-ACC-RPT-CORE-1-115 · Summary report columns

`report` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to Accounts Receivable Summary report, Accounts Payable Summary report · confidence high

The columns are party type, party, the party name when naming is by series, advance, invoiced, paid, credit or debit note and outstanding, then the general ledger balance and difference with `show_gl_balance`, the ageing buckets and total due, and the future amount, draft amount and remaining balance with `show_future_payments`. Receivables then add territory and customer group, sales person with `show_sales_person` and sales partner with the `sales_partner` filter; payables add supplier group. Currency is last.

**Evidence** [accounts_receivable_summary.py L139–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L139-L209) `AccountsReceivableSummary.get_columns`

---

<a id="e-acc-rpt-core-1-116"></a>

### E-ACC-RPT-CORE-1-116 · General ledger balance per party

`calculation` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to GL Entry · confidence high

The balance sums general ledger entries of the company that are not cancelled, posted up to the report date, of the report's party types and on the party accounts, grouped by party. It is debit minus credit for receivables and credit minus debit for payables. A cost center filter includes child cost centers. No finance book, project, accounting dimension, party or user permission filter is applied.

**Evidence** [accounts_receivable_summary.py L211–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L211-L231) `AccountsReceivableSummary.get_gl_balance`

**Tests cited** `TestAccountsPayableSummary.test_04_gl_balance_ignores_customer_of_same_name`

---

<a id="e-acc-rpt-core-1-117"></a>

### E-ACC-RPT-CORE-1-117 · Party accounts of the summary GL balance

`report` · trigger `report:Accounts Receivable Summary; report:Accounts Payable Summary; called-by:ProcessStatementOfAccounts.set_ageing; called-by:customer_overview.reported_advances; called-by:consolidated summary reports` · applies to Account · confidence high

The selected party account alone is used when given; otherwise all accounts of the company whose account type is Receivable or Payable, according to the report.

**Edge cases**

- If the company has no account of that type, the account list is empty and no ledger balance is found, unlike the detail report, which then applies no account restriction.

**Evidence** [accounts_receivable_summary.py L233–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L233-L241) `AccountsReceivableSummary.get_party_accounts`; [accounts_receivable.py L1057–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L1057-L1059) `ReceivablePayableReport.add_common_filters`

---

<a id="e-acc-rpt-core-1-118"></a>

### E-ACC-RPT-CORE-1-118 · Balance Sheet: template routing and periods

`report` · trigger `report:Balance Sheet; called-by:execute_snapshot_report` · applies to Balance Sheet report · confidence high

When a report template is chosen (`report_template`), the financial report template engine produces the whole report. Otherwise the period list is built from the filters, the report returns nothing if it is empty, and the start of the first period's fiscal year is recorded as the period start date (`period_start_date`).

**Evidence** [balance_sheet.py L33–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L33-L42) `execute`; [financial_statements.py L151–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L151-L164) `build_period_list`

---

<a id="e-acc-rpt-core-1-119"></a>

### E-ACC-RPT-CORE-1-119 · Balance Sheet: the three sections and their order

`calculation` · trigger `report:Balance Sheet` · applies to Balance Sheet report, Account, GL Entry · confidence high

Amounts are in the presentation currency when chosen and the company default currency otherwise. Three account trees are computed over all history rather than only the current fiscal year: Asset with a debit balance side, then Liability and Equity with a credit balance side, using the accumulated values choice. The rows are output in that order, followed by any unclosed years row, the provisional profit or loss row and the total credit row.

**Evidence** [balance_sheet.py L44–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L44-L100) `execute`

**Tests cited** `TestBalanceSheet.test_balance_sheet`

---

<a id="e-acc-rpt-core-1-120"></a>

### E-ACC-RPT-CORE-1-120 · Balance Sheet: columns, chart, summary and growth view

`report` · trigger `report:Balance Sheet` · applies to Balance Sheet report · confidence high

After the data, the period columns, the chart and the summary cards are produced. With the Growth view (`selected_view`) the data rows are turned into growth figures. The report returns columns, data, the opening balance message, chart, summary cards and a single headline figure.

**Evidence** [balance_sheet.py L102–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L102-L119) `execute`

---

<a id="e-acc-rpt-core-1-121"></a>

### E-ACC-RPT-CORE-1-121 · Provisional profit or loss

`calculation` · trigger `report:Balance Sheet; called-by:consolidated financial statement; called-by:get_provisional_profit_loss` · applies to Balance Sheet report · confidence high

It is computed only when there are asset rows. For each period it is the asset total minus the liability total plus equity total, a section without a total row counting as 0. The total credit row holds, per period, the provisional figure plus liabilities and equity, which equals the asset total. These are the figures before any profit or loss of unclosed earlier years is taken out of the provisional figure (see [E-ACC-RPT-CORE-1-124](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-124)).

**Edge cases**

- In consolidated use the period itself is the column key.

**Formula**

provisional = total assets - (total liabilities + total equity)

**Evidence** [balance_sheet.py L132–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L132-L155) `get_provisional_profit_loss`

**Audit** round 3 (after the re-read): faithful, then corrected

---
