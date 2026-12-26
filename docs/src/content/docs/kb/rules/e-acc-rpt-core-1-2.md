---
title: "E-ACC-RPT-CORE-1: rules 121 to 240"
description: "Rule catalogue for Financial statements, ledgers and receivable or payable reports (part 1), part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Financial statements, ledgers and receivable or payable reports (part 1)](/kb/accounting/e-acc-rpt-core-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-core-1-121"></a>

### E-ACC-RPT-CORE-1-121 · Provisional profit or loss

`calculation` · trigger `report:Balance Sheet; called-by:consolidated financial statement; called-by:get_provisional_profit_loss` · applies to Balance Sheet report · confidence high

It is computed only when there are asset rows. For each period it is the asset total minus the liability total plus equity total, a section without a total row counting as 0. The total credit row holds, per period, the provisional figure plus liabilities and equity, which equals the asset total.

**Edge cases**

- In consolidated use the period itself is the column key.

**Formula**

provisional = total assets - (total liabilities + total equity)

**Evidence** [balance_sheet.py L132–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L132-L155) `get_provisional_profit_loss`

---

<a id="e-acc-rpt-core-1-122"></a>

### E-ACC-RPT-CORE-1-122 · Provisional profit or loss: totals and labels

`report` · trigger `report:Balance Sheet` · applies to Balance Sheet report · confidence high

The total column of the provisional and total credit rows sums the period keys chosen for totals: only the last period for accumulated values, every period otherwise, and the given list for consolidated reports. The provisional row gets its caption, warning flag and currency only when at least one period is non-zero.

**Edge cases**

- When every period is zero the provisional row still holds period figures and is appended without a caption.
- With grouping by dimension and accumulated values, the total takes the last period of each dimension value.

**Evidence** [balance_sheet.py L160–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L160-L167) `get_provisional_profit_loss`; [balance_sheet.py L170–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L170-L178) `set_provisional_profit_loss_labels`; [financial_statements.py L192–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L192-L206) `get_period_keys_for_total`

---

<a id="e-acc-rpt-core-1-123"></a>

### E-ACC-RPT-CORE-1-123 · Detecting unclosed earlier fiscal years

`calculation` · trigger `report:Balance Sheet` · applies to Balance Sheet report · confidence high

The opening difference is the asset opening balance minus the liability and equity opening balances, taken from each section's total row and rounded to the float precision (2 when unset). When it is not zero the report shows a message that the previous financial year is not closed.

**Formula**

difference = asset opening - liability opening - equity opening

**Evidence** [balance_sheet.py L201–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L201-L215) `check_opening_balance`; [balance_sheet.py L218–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L218-L220) `get_total_row`

---

<a id="e-acc-rpt-core-1-124"></a>

### E-ACC-RPT-CORE-1-124 · Opening balances of accounts

`calculation` · trigger `called-by:balance sheet data building` · applies to Balance Sheet report · confidence high

An account's opening balance is debit minus credit of its entries posted before the start of the first period's fiscal year, and it is added up into parent accounts. It is not collected when the report is grouped by dimension. For credit-side sections the sign is reversed.

**Evidence** [financial_statements.py L451–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L451-L453) `calculate_values`; [financial_statements.py L465–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L465-L467) `accumulate_values_into_parents`; [financial_statements.py L490–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L490-L490) `prepare_data`

---

<a id="e-acc-rpt-core-1-125"></a>

### E-ACC-RPT-CORE-1-125 · Unclosed years profit or loss row

`calculation` · trigger `report:Balance Sheet` · applies to Balance Sheet report · confidence high

When there is an opening difference and values are accumulated, a row for the profit or loss of unclosed earlier years shows that difference in every period and in the total. The same amount is subtracted from the provisional profit or loss in each period and in its total, so the provisional figure covers only the current years, and its caption is set again.

**Edge cases**

- Without accumulated values no such row appears and the provisional figure is left unchanged.

**Evidence** [balance_sheet.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L94-L95) `execute`; [balance_sheet.py L181–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L181-L198) `get_unclosed_profit_loss`

**Tests cited** `TestBalanceSheet.test_unclosed_profit_of_earlier_years_is_not_provisional`

---

<a id="e-acc-rpt-core-1-126"></a>

### E-ACC-RPT-CORE-1-126 · Balance Sheet summary cards

`report` · trigger `report:Balance Sheet; called-by:consolidated financial statement` · applies to Balance Sheet report · confidence high

The cards are total asset, total liability, total equity and provisional profit or loss, each summed over the period keys used for totals. For consolidated reports with `accumulated_in_group_company`, only the period equal to the chosen company is used. The last card is green when above 0 and red otherwise. The function also returns assets minus liabilities plus equity as the headline figure.

**Formula**

headline = net_asset - net_liability + net_equity

**Evidence** [balance_sheet.py L233–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L233-L270) `get_report_summary`; [financial_statements.py L943–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L943-L949) `get_filtered_list_for_consolidated_report`

---

<a id="e-acc-rpt-core-1-127"></a>

### E-ACC-RPT-CORE-1-127 · Balance Sheet chart

`report` · trigger `report:Balance Sheet; called-by:consolidated financial statement` · applies to Balance Sheet report · confidence high

The chart has one label per period and up to three series, Assets, Liabilities and Equity, taken from each section's total row; a section without data has no series. It is a bar chart without accumulated values and a line chart with them, formatted as currency.

**Evidence** [balance_sheet.py L273–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L273-L306) `get_chart_data`

---

<a id="e-acc-rpt-core-1-128"></a>

### E-ACC-RPT-CORE-1-128 · Balance Sheet snapshot: when the live report is used instead

`report` · trigger `report:Balance Sheet (snapshot report execution)` · applies to Balance Sheet report · confidence high

The framework calls the snapshot method for reports marked as snapshot reports. The snapshot path is not used, and the live report runs, when a report template is chosen or the user has any permission condition on GL Entry, because the snapshot copy cannot apply it.

**Evidence** [balance_sheet.py L309–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L309-L311) `execute_snapshot_report`; [utils.py L520–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L520-L524) `has_gl_entry_restrictions`; [report.py L215–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L215-L219) `Report.execute_script_report`

**Tests cited** `TestBalanceSheet.test_snapshot_with_report_template`

---

<a id="e-acc-rpt-core-1-129"></a>

### E-ACC-RPT-CORE-1-129 · Balance Sheet snapshot: requirement and assembly

`report` · trigger `report:Balance Sheet (snapshot report execution)` · applies to Balance Sheet report · confidence high

The snapshot requires the general ledger to have been synced to DuckDB. It then builds the three sections from that copy and assembles rows, message, columns, chart, summary and growth view in the same way as the live report. Unlike the live report it does not stop early on an empty period list.

**Refused when**

- No synced copy of GL Entry exists in DuckDB; the user is told the report needs that sync.

**Evidence** [balance_sheet.py L313–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L313-L367) `execute_snapshot_report`

**Tests cited** `TestBalanceSheet.test_snapshot_totals_with_accumulated_monthly_values`

---

<a id="e-acc-rpt-core-1-130"></a>

### E-ACC-RPT-CORE-1-130 · Balance Sheet snapshot: one section

`calculation` · trigger `called-by:execute_snapshot_report` · applies to Balance Sheet report · confidence high

A section is nothing when the company has no accounts of that root type. Otherwise the accounts are arranged as a tree, ledger entries are loaded from the DuckDB copy, values are computed per period with the accumulated values choice, rolled up into parents, sign-adjusted, stripped of zero rows unless `show_zero_values` is set, and given a total row when any row remains.

**Evidence** [balance_sheet.py L370–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L370-L402) `_get_data_duckdb`

---

<a id="e-acc-rpt-core-1-131"></a>

### E-ACC-RPT-CORE-1-131 · Balance Sheet snapshot: opening point from the last period closing

`calculation` · trigger `called-by:balance_sheet._get_data_duckdb` · applies to Balance Sheet report, GL Entry, Period Closing Voucher, Account Closing Balance · confidence high

Nothing is loaded when the section has no ledger (non-group) account. Unless Accounts Settings `ignore_account_closing_balance` is set, the latest submitted Period Closing Voucher of the company whose end date is before the period start date (or the first fiscal year start) is looked up. When found, its Account Closing Balance entries are added to the ledger data, converted to the presentation currency when one is chosen, and general ledger rows before the day after that end date are no longer read.

**Settings**

- Accounts Settings `ignore_account_closing_balance`

**Evidence** [balance_sheet.py L417–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L417-L453) `_load_gl_entries_duckdb`

---

<a id="e-acc-rpt-core-1-132"></a>

### E-ACC-RPT-CORE-1-132 · Balance Sheet snapshot: conditions on ledger rows

`calculation` · trigger `called-by:balance_sheet._get_data_duckdb` · applies to Balance Sheet report, GL Entry · confidence high

Ledger rows from the DuckDB copy are limited to the company, not cancelled and on the section's ledger accounts, plus the shared optional filters. Opening entries (`is_opening` other than No) are excluded only when a closing balance was used and Accounts Settings `ignore_is_opening_check_for_reporting` is off.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`

**Evidence** [balance_sheet.py L455–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L455-L466) `_load_gl_entries_duckdb`; [balance_sheet.py L415–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L415-L415) `_load_gl_entries_duckdb`

---

<a id="e-acc-rpt-core-1-133"></a>

### E-ACC-RPT-CORE-1-133 · Balance Sheet snapshot: shared optional ledger filters

`report` · trigger `called-by:balance_sheet._load_gl_entries_duckdb; called-by:trial balance snapshot` · applies to Balance Sheet report, GL Entry · confidence high

Cost centers include their children and projects match the selected ones. A finance book condition is applied only when at least one Finance Book exists: it admits the selected book, blank and missing values, and also the company default book when default book entries are included. Each filled accounting dimension filter must match, tree dimensions including descendants.

**Refused when**

- Default finance book entries are included and a finance book different from the company default is selected; the user is told to untick that option.

**Evidence** [balance_sheet.py L455–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L455-L455) `_load_gl_entries_duckdb`; [trial_balance.py L673–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L673-L710) `_extra_gl_conditions`

---

<a id="e-acc-rpt-core-1-134"></a>

### E-ACC-RPT-CORE-1-134 · Balance Sheet snapshot: opening and period totals

`calculation` · trigger `called-by:balance_sheet._get_data_duckdb` · applies to Balance Sheet report, GL Entry · confidence high

Entries before the first fiscal year start (and on or after the day following the last closing, if used) are summed per account and account currency and dated the day before that start. Then each period is summed separately between its from and to dates and dated at its to date. Each set is converted to the presentation currency when one is chosen, before being handed to the normal value calculation.

**Porting notes**

- One aggregated query is run per period and section.

**Evidence** [balance_sheet.py L468–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L468-L493) `_load_gl_entries_duckdb`; [trial_balance.py L713–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L713-L726) `_fetch_gl_rows_duckdb`

**Tests cited** `TestBalanceSheet.test_snapshot_totals_with_accumulated_monthly_values`

---

<a id="e-acc-rpt-core-1-135"></a>

### E-ACC-RPT-CORE-1-135 · Bank Clearance Summary: execution and date check

`validation` · trigger `report:Bank Clearance Summary` · applies to Bank Clearance Summary report · confidence high

The report first checks the date range and then returns its columns (document type, document, posting date, cheque or reference number, clearance date, against account, amount) and the entries.

**Refused when**

- Both dates are given and the from date is later than the to date.

**Evidence** [bank_clearance_summary.py L15–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L15-L24) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-1-136"></a>

### E-ACC-RPT-CORE-1-136 · Bank Clearance Summary: entry sources and ordering

`report` · trigger `report:Bank Clearance Summary` · applies to Bank Clearance Summary report · confidence high

Every function registered under the hook `get_entries_for_bank_clearance_summary` by any installed application contributes entries; an empty result counts as no entries. The combined list is sorted by posting date, oldest first; entries of the same date keep the order in which their sources returned them.

**Porting notes**

- This is an extension point for other applications.

**Evidence** [bank_clearance_summary.py L59–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L59-L74) `get_entries`; [hooks.py L714–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L714-L714) `<module>`

---

<a id="e-acc-rpt-core-1-137"></a>

### E-ACC-RPT-CORE-1-137 · Bank Clearance Summary: journal entry lines

`report` · trigger `called-by:bank_clearance_summary.get_entries` · applies to Journal Entry · confidence high

One row is listed per journal line on the selected account for submitted journals posted within the from and to dates that are not opening entries (`is_opening` No or empty). The amount is debit minus credit in account currency. Cleared and uncleared journals are both listed, the newest first within this source.

**Evidence** [bank_clearance_summary.py L80–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L80-L105) `get_entries_for_bank_clearance_summary`; [bank_clearance_summary.py L156–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L156-L158) `get_entries_for_bank_clearance_summary`

---

<a id="e-acc-rpt-core-1-138"></a>

### E-ACC-RPT-CORE-1-138 · Bank Clearance Summary: payment entries

`report` · trigger `called-by:bank_clearance_summary.get_entries` · applies to Payment Entry · confidence high

Submitted payment entries posted in the range that pay from or into the account are listed. Money paid from the account is the negative of `paid_amount_after_tax`; otherwise the amount is `received_amount_after_tax`. The against column shows the party.

**Evidence** [bank_clearance_summary.py L107–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L107-L129) `get_entries_for_bank_clearance_summary`

**Tests cited** `TestBankClearanceSummary.test_payment_entry_amount_after_taxes`

---

<a id="e-acc-rpt-core-1-139"></a>

### E-ACC-RPT-CORE-1-139 · Bank Clearance Summary: paid purchase invoices

`report` · trigger `called-by:bank_clearance_summary.get_entries` · applies to Purchase Invoice · confidence high

Submitted purchase invoices marked paid (`is_paid`) whose cash or bank account is the selected account and posted in the range are listed with the supplier and bill number. The amount is negative: the paid amount when the invoice currency equals the bank account currency, and the company currency paid amount otherwise.

**Evidence** [bank_clearance_summary.py L131–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L131-L154) `get_entries_for_bank_clearance_summary`; [bank_clearance_summary.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L188-L191) `get_amount_in_bank_currency`

**Tests cited** `TestBankClearanceSummary.test_foreign_currency_paid_invoice_in_bank_currency`

---

<a id="e-acc-rpt-core-1-140"></a>

### E-ACC-RPT-CORE-1-140 · Bank Clearance Summary: POS sales invoice payments

`report` · trigger `called-by:bank_clearance_summary.get_entries` · applies to Sales Invoice · confidence high

Payment rows of submitted sales invoices posted in the range that use the selected account are listed with the customer, payment reference and clearance date. The amount is the payment amount when the invoice currency equals the bank account currency and the company currency amount otherwise. They are always included.

**Edge cases**

- None of the four sources filters by company; the account identifies the company.

**Evidence** [bank_clearance_summary.py L161–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L161-L185) `get_pos_entries`; [bank_clearance_summary.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L188-L191) `get_amount_in_bank_currency`

**Tests cited** `TestBankClearanceSummary.test_pos_invoice_payment_into_bank`

---

<a id="e-acc-rpt-core-1-141"></a>

### E-ACC-RPT-CORE-1-141 · Bank Reconciliation Statement: statement balance calculation

`calculation` · trigger `report:Bank Reconciliation Statement` · applies to Bank Reconciliation Statement report · confidence high

Without an account only the columns are returned. Otherwise the report lists the uncleared entries, takes the ledger balance of the account on the report date for the company and finance book, totals the listed debits and credits, and adds the amounts not reflected in the system. The calculated bank statement balance is the ledger balance minus total debit plus total credit plus that amount.

**Conditions**

- An account is selected.

**Formula**

bank balance = ledger balance - total debit + total credit + amounts not reflected

**Evidence** [bank_reconciliation_statement.py L16–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L16-L45) `execute`

**Tests cited** `TestBankReconciliationStatement.test_finance_books_match_the_ledger_balance`

---

<a id="e-acc-rpt-core-1-142"></a>

### E-ACC-RPT-CORE-1-142 · Bank Reconciliation Statement: summary rows

`report` · trigger `report:Bank Reconciliation Statement` · applies to Bank Reconciliation Statement report · confidence high

After the entries come the ledger balance, a blank row, the outstanding cheques and deposits with their debit and credit totals, the incorrectly cleared amount, a blank row and the calculated bank statement balance. A balance row shows a positive amount as debit and zero or a negative amount as credit with its sign removed. All are in the account currency.

**Evidence** [bank_reconciliation_statement.py L47–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L47-L65) `execute`; [bank_reconciliation_statement.py L370–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L370-L384) `get_balance_row`

---

<a id="e-acc-rpt-core-1-143"></a>

### E-ACC-RPT-CORE-1-143 · Bank Reconciliation Statement: entry sources

`report` · trigger `report:Bank Reconciliation Statement` · applies to Bank Reconciliation Statement report · confidence high

Entries come from every function registered under the hook `get_entries_for_bank_reconciliation_statement` and are sorted by posting date. The application's own source returns journal entries, payment entries, POS invoice payments and paid purchase invoices, the POS payments only with the `include_pos_transactions` filter.

**Evidence** [bank_reconciliation_statement.py L119–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L119-L128) `get_entries`; [bank_reconciliation_statement.py L131–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L131-L142) `get_entries_for_bank_reconciliation_statement`; [hooks.py L716–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L716-L716) `<module>`

---

<a id="e-acc-rpt-core-1-144"></a>

### E-ACC-RPT-CORE-1-144 · Bank Reconciliation Statement: uncleared journal lines

`report` · trigger `called-by:bank_reconciliation_statement.get_entries` · applies to Journal Entry · confidence high

A journal line on the account is listed when the journal is submitted, of the company, posted on or before the report date, has no clearance date or one after the report date, passes the finance book condition and is not an opening entry. Debit and credit are in account currency; cheque number and date are shown as reference.

**Evidence** [bank_reconciliation_statement.py L145–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L145-L175) `get_journal_entries`

---

<a id="e-acc-rpt-core-1-145"></a>

### E-ACC-RPT-CORE-1-145 · Bank Reconciliation Statement: uncleared payment entries

`report` · trigger `called-by:bank_reconciliation_statement.get_entries` · applies to Payment Entry · confidence high

Submitted payment entries of the company on either side of the account, posted up to the report date and not cleared by then, are listed. Debit is `received_amount_after_tax` when the account is the receiving one and credit is `paid_amount_after_tax` when it is the paying one. The against account is the party, or the other account when there is no party. No finance book condition applies.

**Evidence** [bank_reconciliation_statement.py L178–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L178-L209) `get_payment_entries`

---

<a id="e-acc-rpt-core-1-146"></a>

### E-ACC-RPT-CORE-1-146 · Bank Reconciliation Statement: uncleared paid purchase invoices

`report` · trigger `called-by:bank_reconciliation_statement.get_entries` · applies to Purchase Invoice · confidence high

Paid purchase invoices of the company on this cash or bank account, submitted, posted up to the report date and uncleared, are listed. A positive paid amount is shown as credit and a negative one as debit with a positive sign. The posting date is also the reference date.

**Evidence** [bank_reconciliation_statement.py L212–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L212-L242) `get_purchase_invoices`

**Tests cited** `TestBankReconciliationStatement.test_foreign_currency_invoices_listed_in_bank_currency`

---

<a id="e-acc-rpt-core-1-147"></a>

### E-ACC-RPT-CORE-1-147 · Bank Reconciliation Statement: uncleared POS payments

`report` · trigger `called-by:bank_reconciliation_statement.get_entries` · applies to Sales Invoice · confidence high

With POS transactions included, payment rows on the account of submitted sales invoices of the company, posted up to the report date and uncleared, are listed with the amount as debit, zero credit and the receivable account as against account. A negative amount stays negative in the debit column.

**Evidence** [bank_reconciliation_statement.py L245–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L245-L274) `get_pos_entries`

---

<a id="e-acc-rpt-core-1-148"></a>

### E-ACC-RPT-CORE-1-148 · Bank Reconciliation Statement: currency of invoice amounts

`calculation` · trigger `called-by:bank_reconciliation_statement entry queries` · applies to Purchase Invoice, Sales Invoice · confidence high

The company currency amount of an invoice payment is used when the bank account currency equals the company currency; otherwise the transaction currency amount is used, whatever the invoice currency is. The Bank Clearance Summary decides differently, by comparing the invoice currency with the bank currency.

**Edge cases**

- An invoice in a third currency on a foreign currency bank account is listed at its invoice currency figure.

**Evidence** [bank_reconciliation_statement.py L363–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L363-L367) `get_amount_in_bank_currency`; [bank_clearance_summary.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L188-L191) `get_amount_in_bank_currency`

**Tests cited** `TestBankReconciliationStatement.test_invoice_paid_from_bank_in_third_currency`

---

<a id="e-acc-rpt-core-1-149"></a>

### E-ACC-RPT-CORE-1-149 · Bank Reconciliation Statement: finance book condition

`report` · trigger `called-by:bank_reconciliation_statement journal queries` · applies to Journal Entry · confidence high

Journal entries without a finance book are always included, together with those of the selected finance book when one is given.

**Evidence** [bank_reconciliation_statement.py L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L355-L360) `get_finance_book_condition`

**Tests cited** `TestBankReconciliationStatement.test_finance_book_filter_includes_selected_book`

---

<a id="e-acc-rpt-core-1-150"></a>

### E-ACC-RPT-CORE-1-150 · Bank Reconciliation Statement: amounts not reflected in the system

`calculation` · trigger `report:Bank Reconciliation Statement` · applies to Bank Reconciliation Statement report · confidence high

The amounts returned by every function registered under the matching hook are added together, a missing result counting as 0.

**Evidence** [bank_reconciliation_statement.py L277–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L277-L286) `get_amounts_not_reflected_in_system`; [hooks.py L708–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L708-L708) `<module>`

---

<a id="e-acc-rpt-core-1-151"></a>

### E-ACC-RPT-CORE-1-151 · Vouchers cleared by the report date but posted after it

`calculation` · trigger `called-by:bank_reconciliation_statement.get_amounts_not_reflected_in_system` · applies to Journal Entry, Payment Entry, Purchase Invoice · confidence high

This covers vouchers posted after the report date whose clearance date is on or before it. It sums journal debit minus credit in account currency (with the finance book condition, opening entries excluded), payment entries as received amount into the account or minus paid amount out of it, and minus the bank currency paid amount of paid purchase invoices, all for the company. POS invoice payments are not included.

**Formula**

amount = journal net + payment net - purchase invoice payments

**Evidence** [bank_reconciliation_statement.py L289–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L289-L332) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`; [bank_reconciliation_statement.py L334–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L334-L352) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`

**Tests cited** `TestBankReconciliationStatement.test_vouchers_cleared_before_posting_date_are_signed`

---

<a id="e-acc-rpt-core-1-152"></a>

### E-ACC-RPT-CORE-1-152 · Budget Variance: dimension must be valid

`validation` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

The chosen `budget_against` must be Cost Center, Project or the document type of an enabled accounting dimension. An empty value is not checked here.

**Refused when**

- The chosen budget basis is not a valid accounting dimension.

**Evidence** [budget_variance_report.py L421–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L421-L429) `validate_budget_dimensions`; [accounting_dimension.py L353–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L353-L375) `get_dimensions`

---

<a id="e-acc-rpt-core-1-153"></a>

### E-ACC-RPT-CORE-1-153 · Budget Variance: which dimension values are reported

`report` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

When specific values are chosen (`budget_against_filter`) they are used, cost centers being expanded to their descendants; otherwise all values of the dimension are taken. They are then cut down to those the user may list, keeping their order. If none remain, only the columns are returned, with no rows and no chart.

**Evidence** [budget_variance_report.py L14–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L14-L38) `execute`; [budget_variance_report.py L413–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L413-L418) `get_permitted_dimensions`

**Tests cited** `TestBudgetVarianceReport.test_budget_against_filter_limits_dimensions`

---

<a id="e-acc-rpt-core-1-154"></a>

### E-ACC-RPT-CORE-1-154 · Budget Variance: all values of a dimension

`report` · trigger `called-by:budget_variance_report.execute` · applies to Budget Variance report · confidence high

For Cost Center and Project only those of the company are listed, cost centers in tree order. For any other dimension every record of it is listed.

**Evidence** [budget_variance_report.py L396–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L396-L410) `get_budget_dimensions`

---

<a id="e-acc-rpt-core-1-155"></a>

### E-ACC-RPT-CORE-1-155 · Budget Variance: cost center expansion

`report` · trigger `called-by:budget_variance_report` · applies to Cost Center · confidence high

Each cost center is replaced by itself and all its descendants, without duplicates; a name that does not exist is skipped silently.

**Evidence** [budget_variance_report.py L380–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L380-L393) `get_cost_center_with_children`

---

<a id="e-acc-rpt-core-1-156"></a>

### E-ACC-RPT-CORE-1-156 · Budget Variance: budgets selected

`report` · trigger `called-by:budget_variance_report.execute` · applies to Budget · confidence high

Submitted budgets of the company for the chosen basis and dimension values are read when their fiscal year span overlaps the filtered span, that is they start no later than the to year and end no earlier than the from year.

**Evidence** [budget_variance_report.py L45–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L45-L69) `get_budget_records`

**Tests cited** `TestBudgetVarianceReport.test_no_budget_returns_no_rows`

---

<a id="e-acc-rpt-core-1-157"></a>

### E-ACC-RPT-CORE-1-157 · Budget Variance: monthly budget from distribution rows

`calculation` · trigger `called-by:budget_variance_report.execute` · applies to Budget, Budget Distribution · confidence high

The distribution rows of each budget are read in start date order. A row without a start or end date, or covering no month, is skipped. The months are the start date and each following monthly step up to the end date, and the row amount is divided equally among them. Each share is added to the budget of its dimension, account, fiscal year of that date and month name, without rounding.

**Formula**

monthly budget = row amount / number of months in the row

**Evidence** [budget_variance_report.py L78–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L78-L110) `build_budget_map`; [budget_variance_report.py L170–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L170-L180) `get_budget_distributions`; [budget_variance_report.py L183–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L183-L191) `get_months_in_range`

**Tests cited** `TestBudgetVarianceReport.test_budget_amount_shown_with_zero_actual`

---

<a id="e-acc-rpt-core-1-158"></a>

### E-ACC-RPT-CORE-1-158 · Budget Variance: attaching actuals to budget months

`calculation` · trigger `called-by:budget_variance_report.execute` · applies to Budget, GL Entry · confidence high

Each time a month share of a budget is added, the debit minus credit of the actual entries of that account, fiscal year and month is added to the month's actual. Actuals therefore appear only for months covered by a distribution row, and if two budgets or rows cover the same dimension, account and month the actuals are counted once for each.

**Formula**

month actual = sum(debit - credit), added once per covering distribution row

**Evidence** [budget_variance_report.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L80-L83) `build_budget_map`; [budget_variance_report.py L110–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L110-L118) `build_budget_map`

---

<a id="e-acc-rpt-core-1-159"></a>

### E-ACC-RPT-CORE-1-159 · Budget Variance: ledger entries counted as actual

`calculation` · trigger `called-by:budget_variance_report.build_budget_map` · applies to GL Entry · confidence high

Actuals are non-cancelled ledger entries in the fiscal year span, excluding Period Closing Voucher entries, on accounts that have a submitted budget for the dimension value; each ledger row is counted once. Only rows with a blank finance book or the company's default finance book count. For a cost center the entry may be on that cost center or any descendant; for other dimensions it must carry exactly that value.

**Porting notes**

- The month name comes from a database function and is matched against names formatted in the application.

**Evidence** [budget_variance_report.py L121–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L121-L167) `get_actual_transactions`

**Tests cited** `TestBudgetVarianceReport.test_period_closing_entries_are_not_actuals`, `TestBudgetVarianceReport.test_entries_of_other_finance_books_are_not_actuals`, `TestBudgetVarianceReport.test_actual_expense_updates_actual_and_variance`

---

<a id="e-acc-rpt-core-1-160"></a>

### E-ACC-RPT-CORE-1-160 · Budget Variance: periods of the report

`report` · trigger `called-by:budget_variance_report.build_report_data` · applies to Budget Variance report · confidence high

The fiscal years are those whose names fall between the from and to names. Each is cut into periods of 1, 3, 6 or 12 months for Monthly, Quarterly, Half-Yearly or Yearly, from the year start, the last one clipped to the year end. The label suffix is the month, the first and last month, or the year name.

**Evidence** [budget_variance_report.py L262–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L262-L286) `get_periods`; [budget_variance_report.py L364–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L364-L377) `get_fiscal_years`; [trends.py L343–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L343-L360) `get_period_date_ranges`

---

<a id="e-acc-rpt-core-1-161"></a>

### E-ACC-RPT-CORE-1-161 · Budget Variance: rows, variance and cumulative mode

`calculation` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

One row is made per dimension value and account. Each period sums budget and actual over the month names between its dates in its fiscal year; variance is budget minus actual. With `show_cumulative` and a period other than Yearly, each period shows running totals, which continue across fiscal years. Periods other than Yearly add total budget, actual and variance from the non-cumulative figures.

**Formula**

variance = budget - actual

**Evidence** [budget_variance_report.py L197–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L197-L259) `build_report_data`; [budget_variance_report.py L289–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L289-L297) `get_months_between`

**Tests cited** `TestBudgetVarianceReport.test_monthly_period_totals`

---

<a id="e-acc-rpt-core-1-162"></a>

### E-ACC-RPT-CORE-1-162 · Budget Variance: columns

`report` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

The columns are the dimension and account, then for every fiscal year and period a budget, actual and variance number column, and total columns when the period is not Yearly.

**Evidence** [budget_variance_report.py L300–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L300-L361) `get_columns`; [budget_variance_report.py L364–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L364-L377) `get_fiscal_years`

---

<a id="e-acc-rpt-core-1-163"></a>

### E-ACC-RPT-CORE-1-163 · Budget Variance: chart

`report` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

No chart is made without data or without both budget and actual period columns. The period budget and actual columns are summed over all rows into two bar series, Budget and Actual Expense; the total columns are left out. Labels are the budget column labels with the word Budget removed.

**Edge cases**

- Columns are recognised by the prefixes of their field names, which are derived from translated labels, so under a translated language no chart may appear.

**Evidence** [budget_variance_report.py L432–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L432-L490) `build_comparison_chart_data`

**Tests cited** `TestBudgetVarianceReport.test_chart_covers_only_permitted_cost_centers`

---

<a id="e-acc-rpt-core-1-164"></a>

### E-ACC-RPT-CORE-1-164 · Cash Flow: execution and net profit

`calculation` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

With a report template the template engine is used. Otherwise periods are built, split at fiscal years when values are accumulated; with none nothing is returned. Income and expense are read per period without period closing entries, accumulated values restarting with each fiscal year, and their net profit or loss is computed, its total summing the total keys.

**Evidence** [cash_flow.py L36–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L36-L79) `execute`

**Tests cited** `TestCashFlow.test_report_executes`

---

<a id="e-acc-rpt-core-1-165"></a>

### E-ACC-RPT-CORE-1-165 · Cash Flow: sections and their account types

`report` · trigger `report:Cash Flow; called-by:consolidated cash flow` · applies to Cash Flow report · confidence high

Operations covers Depreciation, Receivable, Payable, Stock and the other balance sheet accounts; Investing covers Fixed Asset; Financing covers Equity. The sections are reported in that order.

**Evidence** [cash_flow.py L175–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L175-L207) `get_cash_flow_accounts`

---

<a id="e-acc-rpt-core-1-166"></a>

### E-ACC-RPT-CORE-1-166 · Cash Flow: accounts behind each row

`calculation` · trigger `called-by:cash_flow.get_account_type_based_gl_data` · applies to Account, Cash Flow report · confidence high

A row uses the ledger accounts of the company with that account type. The other balance sheet row uses Asset, Liability and Equity ledger accounts whose type, empty counting as none, is not one of the types of the other rows nor Cash or Bank, and in addition the accounts of type Depreciation, which offset the accumulated depreciation movement.

**Evidence** [cash_flow.py L225–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L225-L236) `get_row_account_condition`; [cash_flow.py L239–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L239-L245) `get_mapped_account_types`; [cash_flow.py L215–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L215-L222) `get_row_accounts_query`

**Tests cited** `TestCashFlow.test_net_change_in_cash_equals_cash_ledger_movement`

---

<a id="e-acc-rpt-core-1-167"></a>

### E-ACC-RPT-CORE-1-167 · Cash Flow: period amount per row

`calculation` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

Per period the row amount is taken from the ledger between the period start and end date; Depreciation is multiplied by -1. The row total sums the total keys.

**Evidence** [cash_flow.py L248–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L248-L266) `get_account_type_based_data`

---

<a id="e-acc-rpt-core-1-168"></a>

### E-ACC-RPT-CORE-1-168 · Cash Flow: ledger movement query

`calculation` · trigger `called-by:cash_flow.get_account_type_based_data; called-by:consolidated cash flow` · applies to GL Entry · confidence high

The movement is total credit minus total debit on the row's accounts for the company between the two dates, excluding Period Closing Voucher entries. Unless Accounts Settings `ignore_is_opening_check_for_reporting` is set, entries marked as opening are excluded. No result counts as 0.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`

**Edge cases**

- These lines apply no condition on cancelled entries.

**Formula**

movement = sum(credit) - sum(debit)

**Evidence** [cash_flow.py L286–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L286-L308) `get_account_type_based_gl_data`

**Tests cited** `TestCashFlow.test_opening_entries_are_not_cash_flows`, `TestCashFlow.test_cash_sale_increases_net_change_in_cash`, `TestCashFlow.test_cash_purchase_of_asset_is_investing_outflow`

---

<a id="e-acc-rpt-core-1-169"></a>

### E-ACC-RPT-CORE-1-169 · Cash Flow: ledger filters

`report` · trigger `called-by:cash_flow.get_account_type_based_gl_data; called-by:cash_flow.get_opening_balance` · applies to GL Entry · confidence high

Entries without a finance book or with the selected book are admitted, plus the company default book when default book entries are included. Cost centers include children, projects may arrive as a JSON list, a dimension-grouped column adds its exact value, dimension filters include tree descendants, and the user's GL Entry permission conditions are applied.

**Evidence** [cash_flow.py L311–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L311-L355) `apply_gl_filters`

**Tests cited** `TestCashFlow.test_group_by_dimension`

---

<a id="e-acc-rpt-core-1-170"></a>

### E-ACC-RPT-CORE-1-170 · Cash Flow: start date of a period

`calculation` · trigger `called-by:cash_flow` · applies to Cash Flow report · confidence high

Without accumulated values the period's own from date is used when it has one. Otherwise the period's year start date is used and, for accumulated values, the later of it and the start of the fiscal year containing the period end.

**Evidence** [cash_flow.py L358–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L358-L367) `get_start_date`

**Tests cited** `TestCashFlow.test_accumulated_date_range_counts_only_movements_in_range`

---

<a id="e-acc-rpt-core-1-171"></a>

### E-ACC-RPT-CORE-1-171 · Cash Flow: which periods make a total

`calculation` · trigger `called-by:cash_flow; called-by:consolidated cash flow` · applies to Cash Flow report · confidence high

For consolidated or non-accumulated reports the normal total keys apply. For accumulated values the last period of every fiscal year (per dimension value when grouped) is taken and those are summed.

**Evidence** [cash_flow.py L269–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L269-L283) `get_total_keys`

**Tests cited** `TestCashFlow.test_accumulated_totals_across_fiscal_years_keep_earlier_years`, `TestCashFlow.test_date_range_across_fiscal_years_keeps_earlier_profit`

---

<a id="e-acc-rpt-core-1-172"></a>

### E-ACC-RPT-CORE-1-172 · Cash Flow: row layout and section totals

`report` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

Each section starts with a header row. The net profit row is placed first in the first section. Then comes one row per account type, carrying the list of its accounts, and a section total followed by a blank row. After all sections a Net Change in Cash total sums every row that belongs to a section.

**Evidence** [cash_flow.py L81–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L81-L147) `execute`

---

<a id="e-acc-rpt-core-1-173"></a>

### E-ACC-RPT-CORE-1-173 · Cash Flow: computing a total row

`calculation` · trigger `called-by:cash_flow.execute; called-by:consolidated cash flow` · applies to Cash Flow report · confidence high

A total row sums, per period and for the total column, the rows that have a parent section. The summary value of that label is the sum over the total keys. The row is appended, with a blank row unless suppressed. In consolidated use with group accumulation only the company's column is summed.

**Evidence** [cash_flow.py L370–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L370-L415) `add_total_row_account`

**Tests cited** `TestCashFlow.test_summary_with_accumulated_values_counts_movement_once`

---

<a id="e-acc-rpt-core-1-174"></a>

### E-ACC-RPT-CORE-1-174 · Cash Flow: opening and closing balance switch

`report` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

With `show_opening_and_closing_balance` the balances are added, except when the report is grouped by dimension: then the filter is switched off and an orange message says this is not supported.

**Evidence** [cash_flow.py L149–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L149-L158) `execute`

---

<a id="e-acc-rpt-core-1-175"></a>

### E-ACC-RPT-CORE-1-175 · Cash Flow: opening and closing rows

`calculation` · trigger `called-by:cash_flow.execute` · applies to Cash Flow report · confidence high

The first opening is the cash balance before the report. For each period, when its start date differs from the previous one the opening becomes the previous closing; periods sharing a start date (accumulated values) keep the same opening. Closing is opening plus net change. The total column takes the first opening and the last closing. An opening row, the net change row again, a closing row and a blank row are appended.

**Edge cases**

- The net change row was already appended once by the total step, so it occurs twice in the data.

**Formula**

closing = opening + net change

**Evidence** [cash_flow.py L430–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L430-L449) `show_opening_and_closing_balance`

**Tests cited** `TestCashFlow.test_opening_balance_is_cash_balance_before_period`

---

<a id="e-acc-rpt-core-1-176"></a>

### E-ACC-RPT-CORE-1-176 · Cash Flow: opening cash balance

`calculation` · trigger `called-by:cash_flow.show_opening_and_closing_balance` · applies to GL Entry, Account · confidence high

The opening is debit minus credit of non-cancelled entries on the company's Cash and Bank ledger accounts posted before the first period's from date. Unless opening checks are ignored, opening entries of any date are included as well, since they are left out of the movements. The same ledger filters as for movements apply.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`

**Evidence** [cash_flow.py L452–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L452-L480) `get_opening_balance`

**Tests cited** `TestCashFlow.test_opening_cash_entry_on_the_first_day_is_in_the_opening_balance`

---

<a id="e-acc-rpt-core-1-177"></a>

### E-ACC-RPT-CORE-1-177 · Cash Flow: columns, summary and result

`report` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

The columns are the section column and one per period, built with the cash flow layout. The report returns columns, data, no message, a chart and summary cards.

**Evidence** [cash_flow.py L160–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L160-L172) `execute`

---

<a id="e-acc-rpt-core-1-178"></a>

### E-ACC-RPT-CORE-1-178 · Cash Flow: summary cards

`report` · trigger `report:Cash Flow; called-by:consolidated cash flow` · applies to Cash Flow report · confidence high

One card is shown per total row label, in the order the totals were computed, as a currency value.

**Evidence** [cash_flow.py L483–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L483-L488) `get_report_summary`

---

<a id="e-acc-rpt-core-1-179"></a>

### E-ACC-RPT-CORE-1-179 · Cash Flow: chart

`report` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

Bar series are built from the rows without a parent section that carry a currency, that is section headers and totals, and the last two of that list are then dropped. Without opening balances this drops the Financing total and Net Change in Cash; with them it drops the second net change and the closing row. Quote marks are removed from series names.

**Edge cases**

- Section header rows have no period values and so produce empty series.

**Evidence** [cash_flow.py L491–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L491-L509) `get_chart_data`

---

<a id="e-acc-rpt-core-1-180"></a>

### E-ACC-RPT-CORE-1-180 · Consolidated receivables: companies covered

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable; also the consolidated summaries` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report, Company · confidence high

Each company selected in `companies` is replaced by itself and all companies under it in the company tree, without duplicates and in the order found. With no selection there are no companies and therefore no rows.

**Evidence** [consolidated_accounts_receivable.py L110–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L110-L118) `get_consolidated_companies`; [consolidated_financial_statement.py L769–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L769-L775) `get_subsidiary_companies`

**Tests cited** `TestConsolidatedAccountsReceivable.test_group_company_expands_to_its_subsidiaries`, `TestConsolidatedAccountsReceivableSummary.test_no_companies_selected_returns_nothing`

---

<a id="e-acc-rpt-core-1-181"></a>

### E-ACC-RPT-CORE-1-181 · Consolidated receivables: one engine run per company

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

The normal receivable or payable engine is run once per company with the same filters, the company replaced, party grouping switched off and the company list removed. Every row is tagged with the company and its parent company.

**Porting notes**

- The cost grows linearly with the number of companies.

**Evidence** [consolidated_accounts_receivable.py L88–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L88-L107) `rows_per_company`

**Tests cited** `TestConsolidatedAccountsReceivable.test_rows_carry_the_company_they_came_from`

---

<a id="e-acc-rpt-core-1-182"></a>

### E-ACC-RPT-CORE-1-182 · Consolidated receivables: total row and chart

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

When rows are in more than one currency the automatic total row and the ageing chart are both suppressed. The total row is also suppressed when grouping by party or company, to avoid counting subtotals twice.

**Evidence** [consolidated_accounts_receivable.py L28–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L28-L42) `ConsolidatedReceivablePayable.run`; [consolidated_accounts_receivable.py L121–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L121-L122) `row_currencies`

**Tests cited** `TestConsolidatedAccountsReceivable.test_no_total_or_chart_when_companies_use_different_currencies`, `TestConsolidatedAccountsReceivable.test_no_grand_total_when_subtotals_are_shown_in_party_currency`

---

<a id="e-acc-rpt-core-1-183"></a>

### E-ACC-RPT-CORE-1-183 · Consolidated receivables: grouping and subtotals

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

Rows of all companies are regrouped by party, or by company when only `group_by_company` is set; party grouping wins when both are set. With either option each group is followed by a subtotal, only if the group has a single currency, and a blank row. Without them rows are still gathered by party, with no subtotal.

**Evidence** [consolidated_accounts_receivable.py L48–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L48-L64) `ConsolidatedReceivablePayable.get_data`; [consolidated_accounts_receivable.py L66–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L66-L72) `ConsolidatedReceivablePayable.get_grouped_rows`

**Tests cited** `TestConsolidatedAccountsReceivable.test_group_by_party_adds_one_subtotal_for_all_companies`, `TestConsolidatedAccountsReceivable.test_group_by_company_subtotals_each_company`, `TestConsolidatedAccountsReceivable.test_party_grouping_wins_when_both_are_selected`

---

<a id="e-acc-rpt-core-1-184"></a>

### E-ACC-RPT-CORE-1-184 · Consolidated receivables: subtotal content

`calculation` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

A subtotal is a bold row labelled with the party or the company, in the currency of its first row, summing each of the engine's amount fields with missing values as 0.

**Evidence** [consolidated_accounts_receivable.py L80–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L80-L85) `ConsolidatedReceivablePayable.subtotal`; [consolidated_accounts_receivable.py L74–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L74-L75) `ConsolidatedReceivablePayable.party_subtotal`; [consolidated_accounts_receivable.py L77–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L77-L78) `ConsolidatedReceivablePayable.company_subtotal`

---

<a id="e-acc-rpt-core-1-185"></a>

### E-ACC-RPT-CORE-1-185 · Consolidated receivables: company columns

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable; also the consolidated summaries` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

A Company column and a Parent Company text column are inserted right after the party name column, or after the party column when there is no name column, or first if neither exists. Numeric columns are aligned right and others left.

**Evidence** [consolidated_accounts_receivable.py L125–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L125-L152) `add_company_columns`; [consolidated_accounts_receivable.py L155–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L155-L161) `company_column_index`

---

<a id="e-acc-rpt-core-1-186"></a>

### E-ACC-RPT-CORE-1-186 · Consolidated receivable summary: execution and company column

`report` · trigger `report:Consolidated Accounts Receivable Summary; report:Consolidated Accounts Payable Summary` · applies to Consolidated Accounts Receivable Summary report, Consolidated Accounts Payable Summary report · confidence high

The report resolves the companies and then runs like the normal summary, adding the company columns. The receivable variant uses the account type Receivable and the Selling Settings naming rule.

**Evidence** [consolidated_accounts_receivable_summary.py L23–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L23-L28) `execute`; [consolidated_accounts_receivable_summary.py L32–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L32-L34) `ConsolidatedReceivablePayableSummary.run`; [consolidated_accounts_receivable_summary.py L36–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L36-L38) `ConsolidatedReceivablePayableSummary.get_columns`

---

<a id="e-acc-rpt-core-1-187"></a>

### E-ACC-RPT-CORE-1-187 · Consolidated receivable summary: rows per party

`report` · trigger `report:Consolidated Accounts Receivable Summary; report:Consolidated Accounts Payable Summary` · applies to Consolidated Accounts Receivable Summary report · confidence high

The normal summary is run for each company and the rows are regrouped so that one party's companies sit together, in order of first appearance. After each party a total row is added, only when its rows share one currency.

**Evidence** [consolidated_accounts_receivable_summary.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L40-L46) `ConsolidatedReceivablePayableSummary.get_data`; [consolidated_accounts_receivable_summary.py L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L48-L54) `ConsolidatedReceivablePayableSummary.get_rows_by_party`

**Tests cited** `TestConsolidatedAccountsReceivableSummary.test_party_gets_a_row_per_company_plus_a_total`, `TestConsolidatedAccountsReceivableSummary.test_no_total_when_companies_use_different_currencies`, `TestConsolidatedAccountsReceivableSummary.test_company_without_transactions_is_omitted`

---

<a id="e-acc-rpt-core-1-188"></a>

### E-ACC-RPT-CORE-1-188 · Consolidated receivable summary: party total row

`calculation` · trigger `called-by:ConsolidatedReceivablePayableSummary.get_data` · applies to Consolidated Accounts Receivable Summary report · confidence high

The total row is bold, with party type Total, empty party and company and the currency of the first row. It adds every numeric field (integers and decimals, not booleans) of the party's rows.

**Evidence** [consolidated_accounts_receivable_summary.py L56–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L56-L71) `ConsolidatedReceivablePayableSummary.total_row`

**Tests cited** `TestConsolidatedAccountsReceivableSummary.test_total_matches_individual_company_summaries`

---

<a id="e-acc-rpt-core-1-189"></a>

### E-ACC-RPT-CORE-1-189 · Consolidated statement: execution and routing

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

With a report template the template engine is used. Without a company four empty results are returned. For a date range both dates are validated. The companies are the selected one and all under it, and one column is made per company. The `report` filter chooses Balance Sheet, Profit and Loss Statement, or otherwise cash flow, the latter having no message or chart.

**Refused when**

- For a date range, the from or to date is missing.

**Evidence** [consolidated_financial_statement.py L46–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L46-L71) `execute`; [consolidated_financial_statement.py L756–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L756-L766) `get_companies`; [financial_statements.py L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L329-L333) `validate_dates`

**Tests cited** `TestConsolidatedFinancialStatement.test_balance_sheet_executes_and_returns_rows`

---

<a id="e-acc-rpt-core-1-190"></a>

### E-ACC-RPT-CORE-1-190 · Consolidated balance sheet: sections and provisional result

`calculation` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

A translator first records the profit and loss translation difference. Asset, Liability and Equity rows are computed with one column per company, and the provisional profit or loss and total credit are computed per company. The summary cards and chart are then built.

**Evidence** [consolidated_financial_statement.py L74–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L74-L90) `get_balance_sheet_data`; [consolidated_financial_statement.py L113–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L113-L134) `get_balance_sheet_data`

**Tests cited** `TestConsolidatedFinancialStatement.test_balance_sheet_shows_translation_reserve`

---

<a id="e-acc-rpt-core-1-191"></a>

### E-ACC-RPT-CORE-1-191 · Consolidated balance sheet: unclosed years row

`calculation` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

When the previous year is not closed, a row shows each company's opening difference, and it is subtracted from that company's provisional result when that result is non-zero. Its total is the sum over all companies, replaced by the group company's value when accumulating into group companies. The provisional row's own total is not recomputed after the subtraction.

**Edge cases**

- A company whose provisional result is exactly zero does not have its opening difference subtracted.

**Evidence** [consolidated_financial_statement.py L92–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L92-L114) `get_balance_sheet_data`

**Tests cited** `TestConsolidatedFinancialStatement.test_unclosed_fiscal_years_total_covers_every_company`, `TestConsolidatedFinancialStatement.test_closed_year_leaves_no_provisional_profit`

---

<a id="e-acc-rpt-core-1-192"></a>

### E-ACC-RPT-CORE-1-192 · Consolidated opening difference per company

`calculation` · trigger `called-by:consolidated_financial_statement.get_balance_sheet_data` · applies to Consolidated Financial Statement report · confidence high

For each company the opening balances found on the root account rows of the Asset, Liability and Equity sections are added without changing sign. If any company's value differs from zero at 3 decimals, the message that the previous year is not closed is returned with the values; otherwise neither.

**Edge cases**

- A section without rows is skipped.

**Evidence** [consolidated_financial_statement.py L137–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L137-L154) `prepare_companywise_opening_balance`

**Tests cited** `TestConsolidatedFinancialStatement.test_unclosed_year_message_only_with_opening_balance`

---

<a id="e-acc-rpt-core-1-193"></a>

### E-ACC-RPT-CORE-1-193 · Consolidated opening balance of a root row

`calculation` · trigger `called-by:prepare_companywise_opening_balance` · applies to Consolidated Financial Statement report · confidence high

The first section row whose account name equals the root account name supplies the company's opening balance, 0 when the company has none; if no row matches nothing is added.

**Edge cases**

- Section rows prefix the account number to the name when there is one, while the looked-up root name has no prefix, so a numbered root account is not matched by these lines.

**Evidence** [consolidated_financial_statement.py L157–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L157-L160) `get_opening_balance`; [consolidated_financial_statement.py L813–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L813-L815) `prepare_data`

---

<a id="e-acc-rpt-core-1-194"></a>

### E-ACC-RPT-CORE-1-194 · Consolidated root account name

`report` · trigger `called-by:prepare_companywise_opening_balance` · applies to Account · confidence high

The root account is the first group account of the company with the root type and no parent; its account name is returned, or nothing when there is none.

**Evidence** [consolidated_financial_statement.py L163–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L163-L177) `get_root_account_name`

---

<a id="e-acc-rpt-core-1-195"></a>

### E-ACC-RPT-CORE-1-195 · Consolidated profit and loss statement

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

Income and expense rows and the net profit or loss are computed per company, followed by the chart and summary cards. There is no message.

**Evidence** [consolidated_financial_statement.py L180–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L180-L203) `get_profit_loss_data`

**Tests cited** `TestConsolidatedFinancialStatement.test_profit_and_loss_reflects_child_company_income`, `TestConsolidatedFinancialStatement.test_profit_and_loss_reflects_child_company_expense`

---

<a id="e-acc-rpt-core-1-196"></a>

### E-ACC-RPT-CORE-1-196 · Consolidated income, expense and net result

`calculation` · trigger `called-by:get_profit_loss_data; called-by:get_cash_flow_data` · applies to Consolidated Financial Statement report · confidence high

Income (credit side) and Expense (debit side) are computed without period closing entries, using one currency translator. The net result is computed per company, and when accumulating into group companies its total is the selected company's column.

**Evidence** [consolidated_financial_statement.py L215–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L215-L232) `get_income_expense_data`; [consolidated_financial_statement.py L849–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L849-L852) `set_group_company_total`

**Tests cited** `TestConsolidatedFinancialStatement.test_accumulated_profit_total_is_the_group_company_value`

---

<a id="e-acc-rpt-core-1-197"></a>

### E-ACC-RPT-CORE-1-197 · Consolidated summary cards: which companies are added

`calculation` · trigger `called-by:consolidated statement summaries` · applies to Consolidated Financial Statement report · confidence high

With a presentation currency, or when all companies share one currency, the cards add all company columns; otherwise only the selected company's column.

**Evidence** [consolidated_financial_statement.py L206–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L206-L212) `get_summary_companies`

**Tests cited** `TestConsolidatedFinancialStatement.test_summary_does_not_add_columns_in_different_currencies`

---

<a id="e-acc-rpt-core-1-198"></a>

### E-ACC-RPT-CORE-1-198 · Consolidated cash flow: layout and totals

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

The same sections as the single company cash flow are used. The first section starts with net profit and, if present, the translation reserve row. Each account type adds a row, each section a total, then Net Change in Cash sums all section rows, and the summary cards follow.

**Evidence** [consolidated_financial_statement.py L235–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L235-L305) `get_cash_flow_data`

---

<a id="e-acc-rpt-core-1-199"></a>

### E-ACC-RPT-CORE-1-199 · Consolidated cash flow: translation reserve row

`calculation` · trigger `called-by:consolidated_financial_statement.get_cash_flow_data` · applies to Consolidated Financial Statement report · confidence high

Profit is translated at transaction rates and cash flows at closing rates. When any company has a translation reserve non-zero at 3 decimals, a row shows for each company the negated reserve rounded to 3 decimals, with a total over companies or the group company's value.

**Evidence** [consolidated_financial_statement.py L308–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L308-L317) `get_translation_difference_row`

---

<a id="e-acc-rpt-core-1-200"></a>

### E-ACC-RPT-CORE-1-200 · Consolidated cash flow: total rows

`calculation` · trigger `called-by:consolidated_financial_statement.get_cash_flow_data` · applies to Consolidated Financial Statement report · confidence high

Total rows add up every company column, also when accumulating into group companies; in that case the summary card shows only the selected company's column.

**Evidence** [consolidated_financial_statement.py L320–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L320-L330) `add_cash_flow_total_row`

**Tests cited** `TestConsolidatedFinancialStatement.test_cash_flow_totals_fill_every_company_column`, `TestConsolidatedFinancialStatement.test_accumulated_cash_flow_section_total_is_under_the_group_company`

---

<a id="e-acc-rpt-core-1-201"></a>

### E-ACC-RPT-CORE-1-201 · Consolidated cash flow: amounts per account type

`calculation` · trigger `called-by:consolidated_financial_statement.get_cash_flow_data` · applies to Consolidated Financial Statement report · confidence high

Each company's own movement is computed for the whole report span and placed in its column. The row total is the selected company's column when accumulating into group companies and the sum of the companies' own amounts otherwise.

**Evidence** [consolidated_financial_statement.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L333-L345) `get_account_type_based_data`

**Tests cited** `TestConsolidatedFinancialStatement.test_accumulated_cash_flow_row_total_is_the_group_company_value`

---

<a id="e-acc-rpt-core-1-202"></a>

### E-ACC-RPT-CORE-1-202 · Consolidated cash flow: report span

`defaulting` · trigger `called-by:get_account_type_based_data` · applies to Consolidated Financial Statement report · confidence high

For a date range the period start and end dates are used; otherwise the fiscal year data's start and end dates.

**Evidence** [consolidated_financial_statement.py L348–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L348-L352) `get_period_dates`

**Tests cited** `TestConsolidatedFinancialStatement.test_cash_flow_working_capital_follows_date_range`

---

<a id="e-acc-rpt-core-1-203"></a>

### E-ACC-RPT-CORE-1-203 · Consolidated cash flow: company amount and currency

`calculation` · trigger `called-by:get_account_type_based_data` · applies to Consolidated Financial Statement report · confidence high

The company's ledger movement is negated for Depreciation. When a presentation currency differs from the company currency, the amount is divided by the exchange rate from the presentation currency to the company currency at the end date and rounded to 3 decimals.

**Formula**

presented = company amount / rate(presentation to company)

**Evidence** [consolidated_financial_statement.py L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L355-L360) `get_company_account_type_amount`; [consolidated_financial_statement.py L363–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L363-L370) `convert_to_presentation_currency_amount`; [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`

**Tests cited** `TestConsolidatedFinancialStatement.test_cash_flow_converts_working_capital_to_presentation_currency`

---

<a id="e-acc-rpt-core-1-204"></a>

### E-ACC-RPT-CORE-1-204 · Consolidated cash flow: accumulating into group columns

`calculation` · trigger `called-by:get_account_type_based_data` · applies to Consolidated Financial Statement report · confidence high

Without group accumulation a column shows the company's own amount. With it, the column adds the amounts of the company and all its subsidiaries, each converted into the column company's currency, rounded to 3 decimals.

**Evidence** [consolidated_financial_statement.py L373–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L373-L382) `get_column_amount`

**Tests cited** `TestConsolidatedFinancialStatement.test_accumulated_cash_flow_rows_include_subsidiaries`, `TestConsolidatedFinancialStatement.test_cash_flow_accumulates_working_capital_into_group`

---

<a id="e-acc-rpt-core-1-205"></a>

### E-ACC-RPT-CORE-1-205 · Consolidated cash flow: converting a subsidiary amount

`calculation` · trigger `called-by:get_column_amount` · applies to Consolidated Financial Statement report · confidence high

No conversion is done when a presentation currency is chosen or the column and subsidiary currencies are equal. Otherwise the amount is divided by the rate from the column currency to the subsidiary currency at the end date; a missing rate stops the report.

**Refused when**

- No exchange rate between the two currencies exists for the date.

**Evidence** [consolidated_financial_statement.py L385–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L385-L392) `convert_to_column_currency`; [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`; [utils.py L107–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L115) `get_rate_as_at`

**Tests cited** `TestConsolidatedFinancialStatement.test_accumulated_column_uses_its_own_company_currency`

---

<a id="e-acc-rpt-core-1-206"></a>

### E-ACC-RPT-CORE-1-206 · Consolidated statement: company columns

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

One currency column is made per company. Its currency is the presentation currency when chosen and otherwise the company's default currency, shown in the label after the company name. The automatic currency formatter is applied only when no presentation currency is chosen.

**Evidence** [consolidated_financial_statement.py L395–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L395-L415) `get_company_columns`

---

<a id="e-acc-rpt-core-1-207"></a>

### E-ACC-RPT-CORE-1-207 · Consolidated statement: column order

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

The columns are the account, a hidden currency and then the company columns.

**Evidence** [consolidated_financial_statement.py L418–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L418-L438) `get_columns`

---

<a id="e-acc-rpt-core-1-208"></a>

### E-ACC-RPT-CORE-1-208 · Consolidated section: date range used

`calculation` · trigger `called-by:get_balance_sheet_data; called-by:get_income_expense_data` · applies to Consolidated Financial Statement report · confidence high

A section with no accounts is empty. With a fiscal year filter the end date is the fiscal year data's end; otherwise it is the chosen period end date. The Balance Sheet has no start date, so all history is read; the other reports start at the fiscal year start or the period start date. The end date is also written into the filters.

**Evidence** [consolidated_financial_statement.py L450–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L450-L464) `get_data`

---

<a id="e-acc-rpt-core-1-209"></a>

### E-ACC-RPT-CORE-1-209 · Consolidated section: assembly

`calculation` · trigger `called-by:get_balance_sheet_data; called-by:get_income_expense_data` · applies to Consolidated Financial Statement report · confidence high

Ledger entries are loaded for every root account of the root type, translated into the company columns, and for Equity a translation reserve row is added. Values are then rolled up into parents, sign adjusted, stripped of zero rows unless `show_zero_values` is set, and given a total row when any row remains.

**Evidence** [consolidated_financial_statement.py L466–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L466-L502) `get_data`

---

<a id="e-acc-rpt-core-1-210"></a>

### E-ACC-RPT-CORE-1-210 · Consolidated statement: report currency

`defaulting` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

The statement currency is the presentation currency if given, else the default currency of the selected company.

**Evidence** [consolidated_financial_statement.py L505–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L505-L508) `get_company_currency`

---

<a id="e-acc-rpt-core-1-211"></a>

### E-ACC-RPT-CORE-1-211 · Consolidated entries: matching accounts across companies

`calculation` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report, Account · confidence high

Accounts of different companies are matched by account number and name joined as number - name, or by the name alone when there is no number. An entry whose key has no account row is ignored.

**Evidence** [consolidated_financial_statement.py L511–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L511-L520) `calculate_values`

---

<a id="e-acc-rpt-core-1-212"></a>

### E-ACC-RPT-CORE-1-212 · Consolidated entries: adding to company columns

`calculation` · trigger `called-by:consolidated_financial_statement.calculate_values` · applies to Consolidated Financial Statement report · confidence high

An entry is added to every company column whose scope contains the entry's company, translated into that column's currency. An entry dated before the report start is an opening entry: each column's opening balance collects it, and the row's single opening balance adds the amount of the last column processed.

**Evidence** [consolidated_financial_statement.py L523–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L523-L534) `add_entry_to_columns`

---

<a id="e-acc-rpt-core-1-213"></a>

### E-ACC-RPT-CORE-1-213 · Currency translator: initial state

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report · confidence high

The translator takes the report start and end dates from the filters or fiscal year data and keeps per column a translation reserve and an opening reserve, both starting at 0.

**Evidence** [consolidated_financial_statement.py L544–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L544-L550) `CurrencyTranslator.__init__`

---

<a id="e-acc-rpt-core-1-214"></a>

### E-ACC-RPT-CORE-1-214 · Column scope of a company

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report, Company · confidence high

A column's scope is the company itself, or, when accumulating into group companies (`accumulated_in_group_company`), the company with all its subsidiaries. An entry goes to every column whose scope includes its company.

**Evidence** [consolidated_financial_statement.py L552–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L552-L553) `CurrencyTranslator.get_column_companies`; [consolidated_financial_statement.py L555–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L555-L558) `CurrencyTranslator.get_column_scope`

---

<a id="e-acc-rpt-core-1-215"></a>

### E-ACC-RPT-CORE-1-215 · Column currency and opening test

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report · confidence high

A column's currency is the presentation currency or the column company's default currency. An entry counts as opening when its posting date is before the report start date.

**Evidence** [consolidated_financial_statement.py L560–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L560-L561) `CurrencyTranslator.get_target_currency`; [consolidated_financial_statement.py L563–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L563-L564) `CurrencyTranslator.is_opening`

---

<a id="e-acc-rpt-core-1-216"></a>

### E-ACC-RPT-CORE-1-216 · Translating an entry into a column

`calculation` · trigger `called-by:add_entry_to_columns; called-by:add_profit_and_loss_difference` · applies to Consolidated Financial Statement report · confidence high

The amount is debit minus credit. In the column currency already, it is used as is. Otherwise it is converted at the closing rate of the end date; entries that keep their transaction rate are instead translated at that rate, and closing amount minus translated amount is added to the column's reserve, and also to its opening reserve for opening entries.

**Formula**

reserve += closing rate amount - transaction rate amount

**Evidence** [consolidated_financial_statement.py L566–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L566-L582) `CurrencyTranslator.translate`; [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`

**Tests cited** `TestConsolidatedFinancialStatement.test_income_is_translated_at_the_transaction_rate`

---

<a id="e-acc-rpt-core-1-217"></a>

### E-ACC-RPT-CORE-1-217 · Transaction rate amount of an entry

`calculation` · trigger `called-by:CurrencyTranslator.translate` · applies to Consolidated Financial Statement report · confidence high

When the column currency is the company's `reporting_currency` and the entry holds a reporting currency debit or credit, their difference is used. Otherwise the amount is multiplied by the exchange rate from the entry currency to the column currency on the posting date.

**Refused when**

- No exchange rate exists for the posting date.

**Evidence** [consolidated_financial_statement.py L584–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L584-L592) `CurrencyTranslator.get_transaction_rate_amount`; [utils.py L107–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L115) `get_rate_as_at`

**Tests cited** `TestConsolidatedFinancialStatement.test_balance_sheet_reserve_with_entries_without_reporting_amounts`

---

<a id="e-acc-rpt-core-1-218"></a>

### E-ACC-RPT-CORE-1-218 · Which entries keep the transaction rate

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report · confidence high

Profit and loss entries and entries whose root type or account type is Equity keep the rate of the transaction; all other balances take the closing rate.

**Evidence** [consolidated_financial_statement.py L630–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L630-L631) `uses_transaction_rate`

---

<a id="e-acc-rpt-core-1-219"></a>

### E-ACC-RPT-CORE-1-219 · Balance sheet: translation difference of unclosed profit and loss

`calculation` · trigger `called-by:get_balance_sheet_data` · applies to Consolidated Financial Statement report · confidence high

Because the Balance Sheet does not load income and expense, their translation difference is computed separately: for every company whose currency differs from its column currency, the unclosed profit and loss totals are translated for each matching column, only to build up the reserve.

**Evidence** [consolidated_financial_statement.py L594–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L594-L600) `CurrencyTranslator.add_profit_and_loss_difference`

---

<a id="e-acc-rpt-core-1-220"></a>

### E-ACC-RPT-CORE-1-220 · Balance sheet: from which date profit is unclosed

`calculation` · trigger `called-by:CurrencyTranslator.add_profit_and_loss_difference` · applies to Consolidated Financial Statement report, Period Closing Voucher · confidence high

The latest end date of a submitted Period Closing Voucher of the company whose ledger processing is Completed and that ends on or before the report end is looked up. If it is on or after the report start, the day after it is used; otherwise, including when there is none, the report start date is used.

**Evidence** [consolidated_financial_statement.py L602–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L602-L619) `CurrencyTranslator.get_unclosed_from_date`

---

<a id="e-acc-rpt-core-1-221"></a>

### E-ACC-RPT-CORE-1-221 · Balance sheet: foreign companies

`calculation` · trigger `called-by:CurrencyTranslator.add_profit_and_loss_difference` · applies to Consolidated Financial Statement report · confidence high

A company is foreign when its default currency differs from the currency of any column whose scope includes it.

**Evidence** [consolidated_financial_statement.py L621–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L621-L627) `CurrencyTranslator.get_foreign_companies`

---

<a id="e-acc-rpt-core-1-222"></a>

### E-ACC-RPT-CORE-1-222 · Profit and loss totals for translation

`calculation` · trigger `called-by:CurrencyTranslator.add_profit_and_loss_difference` · applies to GL Entry, Account · confidence high

Non-cancelled ledger entries of profit and loss accounts of the company up to the end date are summed per posting date, keeping entries with and without reporting currency amounts apart. The start date, finance book conditions apply and closing vouchers are not excluded. Each total is tagged with the company currency.

**Evidence** [consolidated_financial_statement.py L634–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L634-L672) `get_profit_and_loss_totals`

---

<a id="e-acc-rpt-core-1-223"></a>

### E-ACC-RPT-CORE-1-223 · Translation reserve row in equity

`report` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report · confidence high

If any column has a reserve that is non-zero at 3 decimals, a row named Foreign Currency Translation Reserve is inserted as the second equity row, a child of the first equity account, holding each column's reserve and opening reserve.

**Evidence** [consolidated_financial_statement.py L675–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L675-L694) `add_translation_reserve_account`

**Tests cited** `TestConsolidatedFinancialStatement.test_balance_sheet_shows_translation_reserve`

---

<a id="e-acc-rpt-core-1-224"></a>

### E-ACC-RPT-CORE-1-224 · Consolidated roll-up into parents

`calculation` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report · confidence high

Processing accounts from last to first, every account with a parent adds its column values, column opening balances and opening balance into the parent found by number and name key.

**Evidence** [consolidated_financial_statement.py L697–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L697-L714) `accumulate_values_into_parents`

---

<a id="e-acc-rpt-core-1-225"></a>

### E-ACC-RPT-CORE-1-225 · Consolidated account tree: loading

`report` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Account · confidence high

All accounts of the root type of every covered company are read; if there are none the section is empty. Otherwise parent keys are added and the tree is arranged.

**Evidence** [consolidated_financial_statement.py L717–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L717-L727) `get_account_heads`; [consolidated_financial_statement.py L778–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L778-L801) `get_accounts`

---

<a id="e-acc-rpt-core-1-226"></a>

### E-ACC-RPT-CORE-1-226 · Consolidated account keys

`calculation` · trigger `called-by:get_account_heads` · applies to Account · confidence high

Each account gets a key made of number - name, or the name alone, which leaves out the company suffix. Each account with a parent also records the parent's key.

**Evidence** [consolidated_financial_statement.py L730–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L730-L753) `update_parent_account_names`

---

<a id="e-acc-rpt-core-1-227"></a>

### E-ACC-RPT-CORE-1-227 · Consolidated statement: companies and their subtrees

`report` · trigger `called-by:consolidated_financial_statement.execute` · applies to Company · confidence high

The columns are the selected company and every company under it, in tree order. For each of them the list of itself and its descendants is kept for accumulation.

**Evidence** [consolidated_financial_statement.py L756–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L756-L766) `get_companies`; [consolidated_financial_statement.py L769–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L769-L775) `get_subsidiary_companies`

---

<a id="e-acc-rpt-core-1-228"></a>

### E-ACC-RPT-CORE-1-228 · Consolidated row values and signs

`calculation` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report · confidence high

For a credit side section each non-zero column value and the opening balance are negated. Values are rounded to 3 decimals. A row has a value when some column is at least the zero cutoff of the presentation currency, and its total adds only those columns. The row name is number - name.

**Evidence** [consolidated_financial_statement.py L804–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L804-L846) `prepare_data`; [utils.py L1355–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1355-L1357) `get_zero_cutoff`

---

<a id="e-acc-rpt-core-1-229"></a>

### E-ACC-RPT-CORE-1-229 · Consolidated row total when accumulating

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report · confidence high

When accumulating into group companies, the total of a row is the selected company's column rounded to 3 decimals, because that column already contains the subsidiaries.

**Evidence** [consolidated_financial_statement.py L849–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L849-L852) `set_group_company_total`

---

<a id="e-acc-rpt-core-1-230"></a>

### E-ACC-RPT-CORE-1-230 · Consolidated ledger reading

`calculation` · trigger `called-by:consolidated_financial_statement.get_data` · applies to GL Entry, Company, Account · confidence high

For the selected company and each company under it, non-cancelled ledger entries up to the end date on accounts within the root account's tree are read, ordered by account and date, with the extra conditions. Each entry is tagged with its company's default currency and filed under its number and name key, after missing keys are added to the account list.

**Porting notes**

- One query per company and root account; no user permission condition is added to these queries.

**Evidence** [consolidated_financial_statement.py L869–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L869-L928) `set_gl_entries_by_account`; [consolidated_financial_statement.py L939–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L939-L948) `set_gl_entries_by_account`

---

<a id="e-acc-rpt-core-1-231"></a>

### E-ACC-RPT-CORE-1-231 · Consolidated closing-rate conversion on load

`calculation` · trigger `called-by:consolidated_financial_statement.set_gl_entries_by_account` · applies to Consolidated Financial Statement report · confidence high

When a presentation currency differs from the company currency, the entries that do not keep their transaction rate are converted with the normal presentation currency conversion as of the end date and relabelled with that currency; the others are left for the translator.

**Evidence** [consolidated_financial_statement.py L930–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L930-L937) `set_gl_entries_by_account`; [consolidated_financial_statement.py L951–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L951-L956) `convert_closing_rate_entries`

---

<a id="e-acc-rpt-core-1-232"></a>

### E-ACC-RPT-CORE-1-232 · Consolidated accounts missing from the chart

`calculation` · trigger `called-by:consolidated_financial_statement.set_gl_entries_by_account` · applies to Account · confidence high

An entry whose key is not yet listed adds its account. If it has a parent, the account takes tree bounds, root type and report type from the parent, the parent's account name as parent key and indent 3. It is inserted after the first listed account with the same parent key, or at the end.

**Edge cases**

- The parent key recorded here is the account name without number, unlike the keys of listed accounts.
- An account without a parent is added without the opening balance map.

**Evidence** [consolidated_financial_statement.py L979–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L979-L1008) `validate_entries`; [consolidated_financial_statement.py L959–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L959-L976) `get_account_details`

**Tests cited** `TestConsolidatedFinancialStatement.test_child_only_account_of_foreign_child_is_converted`

---

<a id="e-acc-rpt-core-1-233"></a>

### E-ACC-RPT-CORE-1-233 · Consolidated ledger conditions

`report` · trigger `called-by:consolidated ledger queries` · applies to GL Entry · confidence high

Period Closing Voucher entries are excluded when closing entries are ignored, and a from date limits posting dates when present. Entries must have a blank or missing finance book, the selected one, or, when default book entries are included, the company default book.

**Evidence** [consolidated_financial_statement.py L1011–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L1011-L1034) `get_additional_conditions`

---

<a id="e-acc-rpt-core-1-234"></a>

### E-ACC-RPT-CORE-1-234 · Consolidated section total row

`report` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report · confidence high

A total row named Total with root type and balance side adds the column values and totals of the rows without a parent, and those rows' own total cells are blanked. The total and a blank row are appended only if a root row existed.

**Evidence** [consolidated_financial_statement.py L1037–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L1037-L1058) `add_total_row`

---

<a id="e-acc-rpt-core-1-235"></a>

### E-ACC-RPT-CORE-1-235 · Consolidated tree ordering and depth

`report` · trigger `called-by:get_account_heads` · applies to Account · confidence high

Accounts with the same key are listed once, the first one read winning. The tree is walked depth first with children sorted, the indent being the level, and levels of 10 or deeper are left out.

**Evidence** [consolidated_financial_statement.py L1061–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L1061-L1090) `filter_accounts`; [consolidated_financial_statement.py L1078–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L1078-L1086) `filter_accounts.add_to_list`

---

<a id="e-acc-rpt-core-1-236"></a>

### E-ACC-RPT-CORE-1-236 · Consolidated trial balance: execution and filter checks

`report` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report · confidence high

The report checks the companies and then applies the normal Trial Balance filter checks before building columns and data.

**Evidence** [consolidated_trial_balance.py L35–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L35-L46) `execute`; [consolidated_trial_balance.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L49-L51) `validate_filters`

**Tests cited** `TestConsolidatedTrialBalance.test_single_company_report`

---

<a id="e-acc-rpt-core-1-237"></a>

### E-ACC-RPT-CORE-1-237 · Consolidated trial balance: fiscal year and date checks

`validation` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report · confidence high

A fiscal year is required and must exist. Missing from and to dates default to its start and end. A from date later than the to date is refused. A from or to date outside the fiscal year is replaced by the year's start or end with a message.

**Refused when**

- No fiscal year is chosen.
- The chosen fiscal year does not exist.

**Evidence** [trial_balance.py L69–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L69-L108) `validate_filters`; [utils.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L42-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-1-238"></a>

### E-ACC-RPT-CORE-1-238 · Consolidated trial balance: company checks

`validation` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report, Company · confidence high

With companies selected, group companies are expanded, and the topmost ancestor of the first company (or that company) defines the allowed tree. Each company must be readable by the user and lie in that tree. The list is then sorted in tree order. With no company nothing is checked.

**Refused when**

- The user may not read one of the companies.
- A company belongs to a different root company tree.

**Evidence** [consolidated_trial_balance.py L54–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L54-L79) `validate_companies`; [account.py L788–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L788-L791) `get_root_company`

**Tests cited** `TestConsolidatedTrialBalance.test_company_needs_read_permission`

---

<a id="e-acc-rpt-core-1-239"></a>

### E-ACC-RPT-CORE-1-239 · Consolidated trial balance: group expansion and order

`report` · trigger `called-by:consolidated_trial_balance.validate_companies` · applies to Company · confidence high

Each selected company stands for itself and its descendants, without duplicates; the final list is ordered by position in the company tree.

**Evidence** [consolidated_trial_balance.py L82–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L82-L90) `expand_group_companies`; [consolidated_trial_balance.py L93–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L93-L97) `sort_companies`

**Tests cited** `TestConsolidatedTrialBalance.test_group_company_includes_its_subsidiaries`

---

<a id="e-acc-rpt-core-1-240"></a>

### E-ACC-RPT-CORE-1-240 · Consolidated trial balance: assembly order

`calculation` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report · confidence high

Without companies the report is empty. Each company's trial balance is computed and merged. Then net values are applied if `show_net_values`, group accounts are removed unless `show_group_accounts`, the total row is computed, the translation reserve is added, the total appended and finally the presentation currency applied.

**Evidence** [consolidated_trial_balance.py L100–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L100-L141) `get_data`

---
