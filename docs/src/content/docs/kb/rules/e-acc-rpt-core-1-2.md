---
title: "E-ACC-RPT-CORE-1: rules 122 to 244"
description: "Rule catalogue for Financial statements, ledgers and receivable or payable reports (part 1), part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Financial statements, ledgers and receivable or payable reports (part 1)](/kb/accounting/e-acc-rpt-core-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

### E-ACC-RPT-CORE-1-124 · Unclosed years profit or loss row

`calculation` · trigger `report:Balance Sheet` · applies to Balance Sheet report · confidence high

When there is an opening difference and values are accumulated, a row for the profit or loss of unclosed earlier years shows that difference in every period and in the total. The same amount is subtracted from the provisional profit or loss in each period and in its total, so the provisional figure covers only the current years, and its caption is set again.

**Edge cases**

- Without accumulated values no such row appears and the provisional figure is left unchanged.
- The unclosed row is added even when there is no provisional row (no asset rows). The summary cards read the reduced provisional figure and do not include the unclosed amount anywhere, so total asset then differs from liability plus equity plus provisional by that amount.

**Evidence** [balance_sheet.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L94-L95) `execute`; [balance_sheet.py L181–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L181-L198) `get_unclosed_profit_loss`; [balance_sheet.py L244–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L244-L253) `get_report_summary`

**Tests cited** `TestBalanceSheet.test_unclosed_profit_of_earlier_years_is_not_provisional`

---

<a id="e-acc-rpt-core-1-125"></a>

### E-ACC-RPT-CORE-1-125 · Balance Sheet summary cards

`report` · trigger `report:Balance Sheet; called-by:consolidated financial statement` · applies to Balance Sheet report · confidence high

The cards are total asset, total liability, total equity and provisional profit or loss, each summed over the period keys used for totals. For consolidated reports with `accumulated_in_group_company`, only the period equal to the chosen company is used. The last card is green when above 0 and red otherwise. The function also returns assets minus liabilities plus equity as the headline figure.

**Formula**

headline = net_asset - net_liability + net_equity

**Evidence** [balance_sheet.py L233–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L233-L270) `get_report_summary`; [financial_statements.py L943–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L943-L949) `get_filtered_list_for_consolidated_report`

---

<a id="e-acc-rpt-core-1-126"></a>

### E-ACC-RPT-CORE-1-126 · Balance Sheet chart

`report` · trigger `report:Balance Sheet; called-by:consolidated financial statement` · applies to Balance Sheet report · confidence high

The chart has one label per period and up to three series, Assets, Liabilities and Equity, taken from each section's total row; a section without data has no series. It is a bar chart without accumulated values and a line chart with them, formatted as currency.

**Evidence** [balance_sheet.py L273–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L273-L306) `get_chart_data`

---

<a id="e-acc-rpt-core-1-127"></a>

### E-ACC-RPT-CORE-1-127 · Balance Sheet snapshot: when the live report is used instead

`report` · trigger `report:Balance Sheet (snapshot report execution)` · applies to Balance Sheet report · confidence high

The framework calls the snapshot method for reports marked as snapshot reports. The snapshot path is not used, and the live report runs, when a report template is chosen or the user has any permission condition on GL Entry, because the snapshot copy cannot apply it.

**Evidence** [balance_sheet.py L309–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L309-L311) `execute_snapshot_report`; [utils.py L520–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L520-L524) `has_gl_entry_restrictions`; [report.py L215–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/report/report.py#L215-L219) `Report.execute_script_report`

**Tests cited** `TestBalanceSheet.test_snapshot_with_report_template`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-128"></a>

### E-ACC-RPT-CORE-1-128 · Balance Sheet snapshot: requirement and assembly

`report` · trigger `report:Balance Sheet (snapshot report execution)` · applies to Balance Sheet report · confidence high

The snapshot requires the general ledger to have been synced to DuckDB. It then builds the three sections from that copy and assembles rows, message, columns, chart, summary and growth view in the same way as the live report. Unlike the live report it does not stop early on an empty period list and reads the first period directly, so an empty list makes it fail.

**Refused when**

- No synced copy of GL Entry exists in DuckDB; the user is told the report needs that sync.

**Evidence** [balance_sheet.py L313–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L313-L367) `execute_snapshot_report`

**Tests cited** `TestBalanceSheet.test_snapshot_totals_with_accumulated_monthly_values`

---

<a id="e-acc-rpt-core-1-129"></a>

### E-ACC-RPT-CORE-1-129 · Balance Sheet snapshot: one section

`calculation` · trigger `called-by:execute_snapshot_report` · applies to Balance Sheet report · confidence high

A section is nothing when the company has no accounts of that root type. Otherwise the accounts are arranged as a tree, ledger entries are loaded from the DuckDB copy, values are computed per period with the accumulated values choice, rolled up into parents, sign-adjusted, stripped of zero rows unless `show_zero_values` is set, and given a total row when any row remains.

**Evidence** [balance_sheet.py L370–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L370-L402) `_get_data_duckdb`

---

<a id="e-acc-rpt-core-1-130"></a>

### E-ACC-RPT-CORE-1-130 · Balance Sheet snapshot: opening point from the last period closing

`calculation` · trigger `called-by:balance_sheet._get_data_duckdb` · applies to Balance Sheet report, GL Entry, Period Closing Voucher, Account Closing Balance · confidence high

Nothing is loaded when the section has no ledger (non-group) account. Unless Accounts Settings `ignore_account_closing_balance` is set, the latest submitted Period Closing Voucher of the company whose end date is before the period start date (or the first fiscal year start) is looked up. When found, its Account Closing Balance entries are added to the ledger data, converted to the presentation currency when one is chosen, and general ledger rows before the day after that end date are no longer read.

**Settings**

- Accounts Settings `ignore_account_closing_balance`

**Evidence** [balance_sheet.py L417–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L417-L453) `_load_gl_entries_duckdb`

---

<a id="e-acc-rpt-core-1-131"></a>

### E-ACC-RPT-CORE-1-131 · Balance Sheet snapshot: conditions on ledger rows

`calculation` · trigger `called-by:balance_sheet._get_data_duckdb` · applies to Balance Sheet report, GL Entry · confidence high

Ledger rows from the DuckDB copy are limited to the company, not cancelled and on the section's ledger accounts, plus the shared optional filters. Opening entries (`is_opening` other than No) are excluded only when a closing balance was used and Accounts Settings `ignore_is_opening_check_for_reporting` is off.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`

**Evidence** [balance_sheet.py L455–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L455-L466) `_load_gl_entries_duckdb`; [balance_sheet.py L415–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L415-L415) `_load_gl_entries_duckdb`

---

<a id="e-acc-rpt-core-1-132"></a>

### E-ACC-RPT-CORE-1-132 · Balance Sheet snapshot: shared optional ledger filters

`report` · trigger `called-by:balance_sheet._load_gl_entries_duckdb; called-by:trial balance snapshot` · applies to Balance Sheet report, GL Entry · confidence high

Cost centers include their children and projects match the selected ones. A finance book condition is applied only when at least one Finance Book exists: it admits the selected book, blank and missing values, and also the company default book when default book entries are included. Each filled accounting dimension filter must match, tree dimensions including descendants.

**Refused when**

- Default finance book entries are included and a finance book different from the company default is selected; the user is told to untick that option.

**Evidence** [balance_sheet.py L455–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L455-L455) `_load_gl_entries_duckdb`; [trial_balance.py L673–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L673-L710) `_extra_gl_conditions`

---

<a id="e-acc-rpt-core-1-133"></a>

### E-ACC-RPT-CORE-1-133 · Balance Sheet snapshot: opening and period totals

`calculation` · trigger `called-by:balance_sheet._get_data_duckdb` · applies to Balance Sheet report, GL Entry · confidence high

Entries before the first fiscal year start (and on or after the day following the last closing, if used) are summed per account and account currency and dated the day before that start. Then each period is summed separately between its from and to dates and dated at its to date. Each set is converted to the presentation currency when one is chosen, before being handed to the normal value calculation.

**Porting notes**

- One aggregated query is run per period and section.

**Evidence** [balance_sheet.py L468–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L468-L493) `_load_gl_entries_duckdb`; [trial_balance.py L713–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L713-L726) `_fetch_gl_rows_duckdb`

**Tests cited** `TestBalanceSheet.test_snapshot_totals_with_accumulated_monthly_values`

---

<a id="e-acc-rpt-core-1-134"></a>

### E-ACC-RPT-CORE-1-134 · Bank Clearance Summary: execution and date check

`validation` · trigger `report:Bank Clearance Summary` · applies to Bank Clearance Summary report · confidence high

The report first checks the date range and then returns its columns (document type, document, posting date, cheque or reference number, clearance date, against account, amount) and the entries.

**Refused when**

- Both dates are given and the from date is later than the to date.

**Evidence** [bank_clearance_summary.py L15–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L15-L24) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-1-135"></a>

### E-ACC-RPT-CORE-1-135 · Bank Clearance Summary: entry sources and ordering

`report` · trigger `report:Bank Clearance Summary` · applies to Bank Clearance Summary report · confidence high

Every function registered under the hook `get_entries_for_bank_clearance_summary` by any installed application contributes entries; an empty result counts as no entries. The combined list is sorted by posting date, oldest first; entries of the same date keep the order in which their sources returned them.

**Porting notes**

- This is an extension point for other applications.

**Evidence** [bank_clearance_summary.py L59–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L59-L74) `get_entries`; [hooks.py L714–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L714-L714) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-136"></a>

### E-ACC-RPT-CORE-1-136 · Bank Clearance Summary: journal entry lines

`report` · trigger `called-by:bank_clearance_summary.get_entries` · applies to Journal Entry · confidence high

One row is listed per journal line on the selected account for submitted journals posted within the from and to dates that are not opening entries (`is_opening` No or empty). The amount is debit minus credit in account currency. Cleared and uncleared journals are both listed, the newest first within this source.

**Evidence** [bank_clearance_summary.py L80–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L80-L105) `get_entries_for_bank_clearance_summary`; [bank_clearance_summary.py L156–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L156-L158) `get_entries_for_bank_clearance_summary`

---

<a id="e-acc-rpt-core-1-137"></a>

### E-ACC-RPT-CORE-1-137 · Bank Clearance Summary: payment entries

`report` · trigger `called-by:bank_clearance_summary.get_entries` · applies to Payment Entry · confidence high

Submitted payment entries posted in the range that pay from or into the account are listed. Money paid from the account is the negative of `paid_amount_after_tax`; otherwise the amount is `received_amount_after_tax`. The against column shows the party.

**Evidence** [bank_clearance_summary.py L107–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L107-L129) `get_entries_for_bank_clearance_summary`

**Tests cited** `TestBankClearanceSummary.test_payment_entry_amount_after_taxes`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-138"></a>

### E-ACC-RPT-CORE-1-138 · Bank Clearance Summary: paid purchase invoices

`report` · trigger `called-by:bank_clearance_summary.get_entries` · applies to Purchase Invoice · confidence high

Submitted purchase invoices marked paid (`is_paid`) whose cash or bank account is the selected account and posted in the range are listed with the supplier and bill number. The amount is negative: the paid amount when the invoice currency equals the bank account currency, and the company currency paid amount otherwise.

**Evidence** [bank_clearance_summary.py L131–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L131-L154) `get_entries_for_bank_clearance_summary`; [bank_clearance_summary.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L188-L191) `get_amount_in_bank_currency`

**Tests cited** `TestBankClearanceSummary.test_foreign_currency_paid_invoice_in_bank_currency`

---

<a id="e-acc-rpt-core-1-139"></a>

### E-ACC-RPT-CORE-1-139 · Bank Clearance Summary: POS sales invoice payments

`report` · trigger `called-by:bank_clearance_summary.get_entries` · applies to Sales Invoice · confidence high

Payment rows of submitted sales invoices posted in the range that use the selected account are listed with the customer, payment reference and clearance date. The amount is the payment amount when the invoice currency equals the bank account currency and the company currency amount otherwise. They are always included.

**Edge cases**

- None of the four sources filters by company; the account identifies the company.

**Evidence** [bank_clearance_summary.py L161–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L161-L185) `get_pos_entries`; [bank_clearance_summary.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L188-L191) `get_amount_in_bank_currency`

**Tests cited** `TestBankClearanceSummary.test_pos_invoice_payment_into_bank`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-140"></a>

### E-ACC-RPT-CORE-1-140 · Bank Reconciliation Statement: statement balance calculation

`calculation` · trigger `report:Bank Reconciliation Statement` · applies to Bank Reconciliation Statement report · confidence high

Without an account only the columns are returned. Otherwise the report lists the uncleared entries, takes the ledger balance of the account on the report date for the company and finance book, totals the listed debits and credits, and adds the amounts not reflected in the system. The calculated bank statement balance is the ledger balance minus total debit plus total credit plus that amount.

**Conditions**

- An account is selected.

**Edge cases**

- The ledger balance lookup checks that the user may read the account, and it counts entries without a finance book plus those of the selected finance book; no start date is passed, so the balance is cumulative up to the report date.

**Formula**

bank balance = ledger balance - total debit + total credit + amounts not reflected

**Evidence** [bank_reconciliation_statement.py L16–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L16-L45) `execute`; [utils.py L268–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L270) `get_balance_on`; [utils.py L314–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L314-L320) `get_balance_on`

**Tests cited** `TestBankReconciliationStatement.test_finance_books_match_the_ledger_balance`

---

<a id="e-acc-rpt-core-1-141"></a>

### E-ACC-RPT-CORE-1-141 · Bank Reconciliation Statement: summary rows

`report` · trigger `report:Bank Reconciliation Statement` · applies to Bank Reconciliation Statement report · confidence high

After the entries come the ledger balance, a blank row, the outstanding cheques and deposits with their debit and credit totals, the incorrectly cleared amount, a blank row and the calculated bank statement balance. A balance row shows a positive amount as debit and zero or a negative amount as credit with its sign removed. All are in the account currency. The same balance row layout is used for the ledger balance, the incorrectly cleared amount and the calculated bank statement balance: an amount greater than 0 goes to debit with credit 0, and any other amount, including 0, goes to credit as its absolute value with debit 0.

**Formula**

debit = amount if amount &gt; 0 else 0; credit = abs(amount) if amount &lt;= 0 else 0

**Evidence** [bank_reconciliation_statement.py L47–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L47-L65) `execute`; [bank_reconciliation_statement.py L370–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L370-L384) `get_balance_row`

---

<a id="e-acc-rpt-core-1-142"></a>

### E-ACC-RPT-CORE-1-142 · Bank Reconciliation Statement: entry sources

`report` · trigger `report:Bank Reconciliation Statement` · applies to Bank Reconciliation Statement report · confidence high

Entries come from every function registered under the hook `get_entries_for_bank_reconciliation_statement` and are sorted by posting date. The application's own source returns journal entries, payment entries, POS invoice payments and paid purchase invoices, the POS payments only with the `include_pos_transactions` filter. Before the sort the order is journal entries, payment entries, POS payments, purchase invoices, and rows with the same posting date keep that order.

**Evidence** [bank_reconciliation_statement.py L119–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L119-L128) `get_entries`; [bank_reconciliation_statement.py L131–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L131-L142) `get_entries_for_bank_reconciliation_statement`; [hooks.py L716–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L716-L716) `<module>`

---

<a id="e-acc-rpt-core-1-143"></a>

### E-ACC-RPT-CORE-1-143 · Bank Reconciliation Statement: uncleared journal lines

`report` · trigger `called-by:bank_reconciliation_statement.get_entries` · applies to Journal Entry · confidence high

A journal line on the account is listed when the journal is submitted, of the company, posted on or before the report date, has no clearance date or one after the report date, passes the finance book condition and is not an opening entry. Debit and credit are in account currency; cheque number and date are shown as reference.

**Evidence** [bank_reconciliation_statement.py L145–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L145-L175) `get_journal_entries`

---

<a id="e-acc-rpt-core-1-144"></a>

### E-ACC-RPT-CORE-1-144 · Bank Reconciliation Statement: uncleared payment entries

`report` · trigger `called-by:bank_reconciliation_statement.get_entries` · applies to Payment Entry · confidence high

Submitted payment entries of the company on either side of the account, posted up to the report date and not cleared by then, are listed. Debit is `received_amount_after_tax` when the account is the receiving one and credit is `paid_amount_after_tax` when it is the paying one. The against account is the party, or the other account when there is no party. No finance book condition applies.

**Evidence** [bank_reconciliation_statement.py L178–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L178-L209) `get_payment_entries`

---

<a id="e-acc-rpt-core-1-145"></a>

### E-ACC-RPT-CORE-1-145 · Bank Reconciliation Statement: uncleared paid purchase invoices

`report` · trigger `called-by:bank_reconciliation_statement.get_entries` · applies to Purchase Invoice · confidence high

Paid purchase invoices of the company on this cash or bank account, submitted, posted up to the report date and uncleared, are listed. A positive paid amount is shown as credit and a negative one as debit with a positive sign. The posting date is also the reference date. The paid amount is the company currency amount (`base_paid_amount`) when the bank account currency equals the company currency, and the invoice amount (`paid_amount`) otherwise.

**Evidence** [bank_reconciliation_statement.py L212–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L212-L242) `get_purchase_invoices`; [bank_reconciliation_statement.py L361–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L361-L367) `get_amount_in_bank_currency`; [bank_reconciliation_statement.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L215-L215) `get_purchase_invoices`

**Tests cited** `TestBankReconciliationStatement.test_foreign_currency_invoices_listed_in_bank_currency`

---

<a id="e-acc-rpt-core-1-146"></a>

### E-ACC-RPT-CORE-1-146 · Bank Reconciliation Statement: uncleared POS payments

`report` · trigger `called-by:bank_reconciliation_statement.get_entries` · applies to Sales Invoice · confidence high

With POS transactions included, payment rows on the account of submitted sales invoices of the company, posted up to the report date and uncleared, are listed with the amount as debit, zero credit and the receivable account as against account. A negative amount stays negative in the debit column. The amount is the company currency amount (`base_amount`) when the bank account currency equals the company currency, and the payment row `amount` otherwise. A payment row counts as uncleared when its clearance date is empty or is later than the report date. Within this source the rows are ordered by posting date, and rows of the same date by payment row name in descending order.

**Evidence** [bank_reconciliation_statement.py L245–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L245-L274) `get_pos_entries`; [bank_reconciliation_statement.py L361–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L361-L367) `get_amount_in_bank_currency`; [bank_reconciliation_statement.py L258–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L258-L258) `get_pos_entries`

---

<a id="e-acc-rpt-core-1-147"></a>

### E-ACC-RPT-CORE-1-147 · Bank Reconciliation Statement columns

`report` · trigger `report:Bank Reconciliation Statement` · applies to Journal Entry, Payment Entry, Sales Invoice, Purchase Invoice · confidence high

The statement shows posting date, payment document type, payment document, debit, credit, against account, reference, reference date, clearance date and currency. The debit and credit columns are formatted in the row account currency (`account_currency`).

**Evidence** [bank_reconciliation_statement.py L68–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L68-L116) `get_columns`

---

<a id="e-acc-rpt-core-1-149"></a>

### E-ACC-RPT-CORE-1-149 · Bank Reconciliation Statement: currency of invoice amounts

`calculation` · trigger `called-by:get_purchase_invoices, get_pos_entries and get_amounts_not_reflected_in_system_for_bank_reconciliation_statement (report:Bank Reconciliation Statement and the Bank Reconciliation Tool balance)` · applies to Purchase Invoice, Sales Invoice · confidence high

For a paid Purchase Invoice and for a point of sale payment on a Sales Invoice, the figure shown for the bank account is the company currency amount when the bank account currency (`account_currency`) equals the company currency (`default_currency`). Otherwise the transaction currency amount is used, even when the invoice currency differs from the bank account currency. The Bank Clearance Summary decides differently, by comparing the invoice currency with the bank currency.

**Conditions**

- The same selection applies to the paid amount of a paid Purchase Invoice, to the point of sale payment amount, and to the Purchase Invoice total of vouchers cleared by the report date but posted after it.

**Edge cases**

- An invoice in a third currency on a foreign currency bank account is listed at its invoice currency figure.

**Evidence** [bank_reconciliation_statement.py L363–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L363-L367) `get_amount_in_bank_currency`; [bank_reconciliation_statement.py L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L215-L215) `get_purchase_invoices`; [bank_reconciliation_statement.py L258–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L258-L258) `get_pos_entries`; [bank_reconciliation_statement.py L338–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L338-L338) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`; [bank_clearance_summary.py L188–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_clearance_summary/bank_clearance_summary.py#L188-L191) `get_amount_in_bank_currency`

**Tests cited** `TestBankReconciliationStatement.test_invoice_paid_from_bank_in_third_currency`

---

<a id="e-acc-rpt-core-1-150"></a>

### E-ACC-RPT-CORE-1-150 · Bank Reconciliation Statement: finance book condition

`report` · trigger `called-by:bank_reconciliation_statement journal queries` · applies to Journal Entry · confidence high

The finance book condition of the journal queries always admits Journal Entries whose `finance_book` is empty or missing. When a finance book is selected, Journal Entries of that book are admitted as well. When none is selected, Journal Entries that carry any finance book are left out. The company default finance book is not added.

**Conditions**

- The condition is applied to Journal Entries only, both in the list of uncleared entries and in the total of vouchers cleared by the report date but posted after it.

**Evidence** [bank_reconciliation_statement.py L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L355-L360) `get_finance_book_condition`; [bank_reconciliation_statement.py L170–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L170-L170) `get_journal_entries`; [bank_reconciliation_statement.py L306–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L306-L306) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`

**Tests cited** `TestBankReconciliationStatement.test_finance_book_filter_includes_selected_book`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-151"></a>

### E-ACC-RPT-CORE-1-151 · Bank Reconciliation Statement: amounts not reflected in the system

`calculation` · trigger `report:Bank Reconciliation Statement; called-by:the Bank Reconciliation Tool bank balance calculation` · applies to Bank Reconciliation Statement report · confidence high

The amount not reflected in the system is the sum of the amounts returned by every function registered under the hook `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`, starting from 0 and counting a missing result as 0. The base application registers its own function, and the lending application, when installed, registers a further one. The report adds this amount to the calculated bank statement balance, and so does the Bank Reconciliation Tool.

**Steps**

1. Start from zero.
2. Call each registered function with the report filters and add its result.

**Edge cases**

- When no function is registered the amount is zero.

**Evidence** [bank_reconciliation_statement.py L277–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L277-L286) `get_amounts_not_reflected_in_system`; [hooks.py L708–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L708-L708) `<module>`; [hooks.py L273–273](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L273-L273) `<module>`; [bank_reconciliation_statement.py L41–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L41-L45) `execute`; [bank_reconciliation_tool.py L129–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L129-L131) `get_account_balance`

---

<a id="e-acc-rpt-core-1-152"></a>

### E-ACC-RPT-CORE-1-152 · Vouchers cleared by the report date but posted after it

`calculation` · trigger `called-by:bank_reconciliation_statement.get_amounts_not_reflected_in_system` · applies to Journal Entry, Payment Entry, Purchase Invoice · confidence high

The base application counts, for the chosen account and company, vouchers posted after the report date whose clearance date is on or before the report date. It totals three sources: submitted non-opening Journal Entry rows as debit minus credit in account currency, under the finance book condition; submitted Payment Entries as received amount after tax when the account is `paid_to`, otherwise minus the paid amount after tax; and submitted paid Purchase Invoices whose `cash_bank_account` is the account, as minus the paid amount in bank currency. A source with no matching rows counts as 0. Point of sale payments on Sales Invoices are not counted.

**Conditions**

- Each voucher is submitted, belongs to the company, has a posting date later than the report date and a clearance date on or before it.
- A voucher without a clearance date is not counted.
- A Journal Entry is counted only when `is_opening` is empty or No.

**Steps**

1. Sum the Journal Entry rows on the account.
2. Sum the Payment Entries that pay from or into the account.
3. Sum the paid Purchase Invoices settled from the account and negate the total.
4. Add the three figures.

**Edge cases**

- A Payment Entry whose source and destination are both the chosen account contributes only its received amount.
- A Purchase Invoice with a negative paid amount, such as a return, increases the total.

**Porting notes**

- The Cheques and Deposits Incorrectly Cleared report defines its own function with the same name to list such vouchers; it is a separate implementation.

**Formula**

amount = journal (debit - credit) + payment (received into account, else - paid out) - purchase invoice paid amount

**Evidence** [bank_reconciliation_statement.py L289–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L289-L332) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`; [bank_reconciliation_statement.py L334–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L334-L352) `get_amounts_not_reflected_in_system_for_bank_reconciliation_statement`

**Tests cited** `TestBankReconciliationStatement.test_vouchers_cleared_before_posting_date_are_signed`

---

<a id="e-acc-rpt-core-1-153"></a>

### E-ACC-RPT-CORE-1-153 · Budget Variance: dimension must be valid

`validation` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

Before anything else the report refuses a chosen `budget_against` value that is not among the dimension document types: Cost Center, Project, and the document type of every accounting dimension that is not disabled. An empty value passes this check.

**Conditions**

- `budget_against` has a value.

**Refused when**

- The chosen budget basis is not one of the valid accounting dimensions; the user is told, under an invalid dimension title, that the value is not a valid accounting dimension.

**Evidence** [budget_variance_report.py L421–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L421-L429) `validate_budget_dimensions`; [accounting_dimension.py L353–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L353-L375) `get_dimensions`; [budget_variance_report.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L18-L18) `execute`; [budget_variance_report.py L41–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L41-L42) `validate_filters`

---

<a id="e-acc-rpt-core-1-154"></a>

### E-ACC-RPT-CORE-1-154 · Budget Variance: which dimension values are reported

`report` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

The report validates the basis, builds the columns, and then decides which dimension values to report. When `budget_against_filter` holds values they are used, cost centers being expanded to include their descendants; otherwise all values of the dimension are taken. The list is then cut down to the records the current user is allowed to list, keeping the existing order, and an empty list is returned as empty without a query. If nothing remains, the report returns the columns with no rows, no message and no chart. Otherwise it reads the budgets, builds the monthly budget and actual map, builds the rows and then the chart.

**Steps**

1. Treat missing filters as an empty set.
2. Validate the dimension basis.
3. Build the columns.
4. Determine and permission filter the dimension values.
5. Read budgets, build the map, build rows and chart.

**Evidence** [budget_variance_report.py L14–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L14-L38) `execute`; [budget_variance_report.py L413–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L413-L418) `get_permitted_dimensions`

**Tests cited** `TestBudgetVarianceReport.test_budget_against_filter_limits_dimensions`

---

<a id="e-acc-rpt-core-1-155"></a>

### E-ACC-RPT-CORE-1-155 · Budget Variance: all values of a dimension

`report` · trigger `called-by:budget_variance_report.execute` · applies to Budget Variance report · confidence high

When no specific values are chosen, the report lists the values of the chosen dimension as follows. For Cost Center and Project only records whose `company` is the chosen company are listed, and cost centers are ordered by their tree position (`lft`). For any other dimension every record is listed, without a company filter. Group records and disabled records are not excluded.

**Evidence** [budget_variance_report.py L396–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L396-L410) `get_budget_dimensions`; [budget_variance_report.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L25-L26) `execute`

---

<a id="e-acc-rpt-core-1-156"></a>

### E-ACC-RPT-CORE-1-156 · Budget Variance: cost center expansion

`report` · trigger `called-by:budget_variance_report.execute (chosen cost centers) and get_actual_transactions (actuals of a cost center)` · applies to Cost Center · confidence high

Each cost center in the given list is replaced by itself and every cost center lying within its tree bounds (`lft` and `rgt`), and duplicates are removed. A name for which no record exists is skipped silently. The result is an unordered set, so the order of the chosen values is not preserved.

**Conditions**

- In the report entry point the expansion applies only to chosen values when `budget_against` is Cost Center.

**Evidence** [budget_variance_report.py L380–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L380-L393) `get_cost_center_with_children`; [budget_variance_report.py L23–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L23-L24) `execute`; [budget_variance_report.py L155–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L155-L157) `get_actual_transactions`

---

<a id="e-acc-rpt-core-1-157"></a>

### E-ACC-RPT-CORE-1-157 · Budget Variance: budgets selected

`report` · trigger `called-by:budget_variance_report.execute` · applies to Budget · confidence high

The report reads the submitted Budgets of the company whose `budget_against` equals the chosen basis and whose dimension value is one of the reported values, keeping those whose fiscal year span overlaps the filtered span: `from_fiscal_year` is not later than the chosen to year and `to_fiscal_year` is not earlier than the chosen from year. Fiscal years are compared by their names. No account filter and no sort order are applied, so the order of report rows follows the order in which the database returns the budgets.

**Porting notes**

- Define an explicit row order when re-implementing; the code leaves it to the database.

**Evidence** [budget_variance_report.py L45–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L45-L69) `get_budget_records`

**Tests cited** `TestBudgetVarianceReport.test_no_budget_returns_no_rows`

---

<a id="e-acc-rpt-core-1-158"></a>

### E-ACC-RPT-CORE-1-158 · Budget Variance: monthly budget from distribution rows

`calculation` · trigger `called-by:budget_variance_report.execute` · applies to Budget, Budget Distribution · confidence high

For each selected Budget the report first creates an entry for its dimension value and account, then reads its Budget Distribution rows ordered by start date. A row without a start date or end date, or whose start date is after its end date, is skipped. The months of a row are the start date and each further one month step while the date is not after the end date. The row amount, a missing value counting as 0, is divided equally by the number of months, without rounding, and each share is added to the budget of the fiscal year containing that month date and of its month name.

**Conditions**

- The fiscal year of each month date is looked up without naming a company.

**Steps**

1. Read the distribution rows of the budget.
2. List the month dates of each row.
3. Divide the amount by the month count.
4. Add each share under dimension, account, fiscal year and month.

**Refused when**

- A month date of a distribution row that falls in no active fiscal year makes the fiscal year lookup refuse the report, with a message that the date is not in any active fiscal year.

**Edge cases**

- A budget with no usable distribution row still produces a report row for its dimension value and account, with zero budget and zero actual.
- Distribution rows of budgets for the same dimension value and account add up.
- Because each step adds one month to the previous step's date, a start date late in a month can drift to an earlier day after a short month.

**Formula**

monthly budget = row amount / number of months in the row

**Evidence** [budget_variance_report.py L78–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L78-L110) `build_budget_map`; [budget_variance_report.py L170–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L170-L180) `get_budget_distributions`; [budget_variance_report.py L183–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L183-L191) `get_months_in_range`; [utils.py L121–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L121-L143) `get_fiscal_years`

**Tests cited** `TestBudgetVarianceReport.test_budget_amount_shown_with_zero_actual`

---

<a id="e-acc-rpt-core-1-159"></a>

### E-ACC-RPT-CORE-1-159 · Budget Variance: attaching actuals to budget months

`calculation` · trigger `called-by:budget_variance_report.execute` · applies to Budget, GL Entry · confidence high

The actual ledger entries of a budget's dimension value are read once per Budget. Each time a month share of the budget is added, the debit minus credit of the entries of the budget's account with the same month name and fiscal year is added to that month's actual, missing amounts counting as 0. Actuals therefore appear only in months covered by a distribution row. When two rows or two budgets cover the same dimension value, account and month, the same actuals are added once for each.

**Porting notes**

- Spending in a month without a budget distribution is silently absent from the report.
- One ledger query runs per budget record.

**Formula**

month actual = sum(debit - credit), added once per covering distribution row

**Evidence** [budget_variance_report.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L80-L83) `build_budget_map`; [budget_variance_report.py L97–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L97-L118) `build_budget_map`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-160"></a>

### E-ACC-RPT-CORE-1-160 · Budget Variance: ledger entries counted as actual

`calculation` · trigger `called-by:budget_variance_report.build_budget_map` · applies to GL Entry · confidence high

Actual entries of a dimension value are ledger entries (GL Entry) that are not cancelled, are not Period Closing Voucher entries, have a fiscal year between the chosen from and to years, and are on an account for which some submitted Budget exists with that dimension value; results are grouped by ledger entry so each counts once. Only entries whose finance book is empty, missing or equal to the company default finance book are counted. For Cost Center the entry may be on that cost center or any cost center below it; for any other dimension the entry's dimension value must equal the Budget's. The query has no company condition of its own.

**Conditions**

- The Budget used to select accounts is submitted, but is not restricted by company or fiscal year in this query.

**Porting notes**

- The month name comes from the database function MONTHNAME and is matched against month names formatted in the application.

**Evidence** [budget_variance_report.py L121–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L121-L167) `get_actual_transactions`

**Tests cited** `TestBudgetVarianceReport.test_period_closing_entries_are_not_actuals`, `TestBudgetVarianceReport.test_entries_of_other_finance_books_are_not_actuals`, `TestBudgetVarianceReport.test_actual_expense_updates_actual_and_variance`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-161"></a>

### E-ACC-RPT-CORE-1-161 · Budget Variance: periods of the report

`report` · trigger `called-by:budget_variance_report.build_report_data` · applies to Budget Variance report · confidence high

The reported fiscal years are those whose names fall between the from and to year names; no sort order is requested. Each year is cut from its start date into consecutive periods of 1, 3, 6 or 12 months for Monthly, Quarterly, Half-Yearly or Yearly, the last period being clipped to the year end date and no further periods being made once the year end is reached. The period label suffix is the short month name for Monthly, the first and last short month names joined by a hyphen for Quarterly and Half-Yearly, and the fiscal year name for Yearly.

**Evidence** [budget_variance_report.py L262–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L262-L286) `get_periods`; [budget_variance_report.py L364–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L364-L377) `get_fiscal_years`; [trends.py L343–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L343-L360) `get_period_date_ranges`

---

<a id="e-acc-rpt-core-1-162"></a>

### E-ACC-RPT-CORE-1-162 · Budget Variance: rows and period variance

`calculation` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

One row is produced for each dimension value and account found in the budget map. For each period the report takes the month names from the period's from date in one month steps up to its to date, and sums the budget and actual of those months within the period's fiscal year, a month or year without figures counting as 0. The variance of a period is its displayed budget minus its displayed actual. The row values are stored under the field names derived from the Budget, Actual and Variance labels of that period.

**Edge cases**

- A positive variance means spending below budget and a negative one means overspending.

**Porting notes**

- The month names here are produced by date formatting while the map keys use another formatting call; both must yield identical names, or figures are lost.

**Formula**

variance = budget - actual

**Evidence** [budget_variance_report.py L197–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L197-L259) `build_report_data`; [budget_variance_report.py L289–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L289-L297) `get_months_between`

**Tests cited** `TestBudgetVarianceReport.test_monthly_period_totals`

---

<a id="e-acc-rpt-core-1-163"></a>

### E-ACC-RPT-CORE-1-163 · Budget Variance: columns

`report` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

The first column is the dimension, labelled with and linking to the chosen `budget_against` type, and the second is the account; both are 150 wide. Then, for every reported fiscal year and every period of it, come a Budget, an Actual and a Variance column of type Float, labelled with the period months and the year, or with the year alone for Yearly. For periods other than Yearly three further Float columns give total budget, total actual and total variance. Each value column takes its field name from its label.

**Evidence** [budget_variance_report.py L300–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L300-L361) `get_columns`; [budget_variance_report.py L364–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L364-L377) `get_fiscal_years`

---

<a id="e-acc-rpt-core-1-164"></a>

### E-ACC-RPT-CORE-1-164 · Budget Variance: chart

`report` · trigger `report:Budget Variance Report` · applies to Budget Variance report · confidence high

No chart is made when there are no rows, or when no column field name starts with `budget_` or none starts with `actual_`, the dimension column `budget_against` being skipped. Otherwise each such period column is summed over all rows, missing values as 0, into two bar series named Budget and Actual Expense. The category labels are the budget column labels with the English word Budget removed and surrounding spaces trimmed. The total columns do not match either prefix and are left out.

**Edge cases**

- With cumulative display the chart sums the running figures shown in the columns.

**Evidence** [budget_variance_report.py L432–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L432-L490) `build_comparison_chart_data`

**Tests cited** `TestBudgetVarianceReport.test_chart_covers_only_permitted_cost_centers`

---

<a id="e-acc-rpt-core-1-165"></a>

### E-ACC-RPT-CORE-1-165 · Cash Flow: execution inputs

`calculation` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

When a report template (`report_template`) is selected the template engine produces the whole report. Otherwise periods are built from the fiscal years or date range and periodicity, split at fiscal year boundaries when `accumulated_values` is set, and as a dimension by period grid when grouping by dimension; if there are no periods the report returns nothing. Income with a credit balance and expense with a debit balance are then read for those periods, ignoring period closing entries, with accumulated values restarting at each fiscal year.

**Conditions**

- The template path applies when filters exist and `report_template` has a value.

**Evidence** [cash_flow.py L36–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L36-L68) `execute`; [financial_statements.py L151–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L151-L164) `build_period_list`

**Tests cited** `TestCashFlow.test_report_executes`

---

<a id="e-acc-rpt-core-1-166"></a>

### E-ACC-RPT-CORE-1-166 · Cash Flow: sections and their account types

`report` · trigger `report:Cash Flow; called-by:consolidated cash flow` · applies to Cash Flow report · confidence high

The cash flow has three sections reported in this order. Operations covers the account types Depreciation, Receivable, Payable and Stock and the other balance sheet accounts, in that row order. Investing covers Fixed Asset. Financing covers Equity. Each section has its own header label and its own net cash footer label.

**Evidence** [cash_flow.py L175–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L175-L207) `get_cash_flow_accounts`

---

<a id="e-acc-rpt-core-1-167"></a>

### E-ACC-RPT-CORE-1-167 · Cash Flow: accounts behind each row

`calculation` · trigger `called-by:cash_flow.get_account_type_based_gl_data` · applies to Account, Cash Flow report · confidence high

A row is backed by the non-group accounts of the company that carry its account type. The other balance sheet row takes accounts of root type Asset, Liability or Equity whose account type, empty counting as blank, is none of the types of the other rows and neither Cash nor Bank, and additionally every account of type Depreciation, so that the accumulated depreciation movement offsets the Depreciation row. The names of the backing accounts are attached to each row. Disabled accounts are not excluded. The other balance sheet row is marked by the pseudo account type `Other Balance Sheet Accounts`.

**Evidence** [cash_flow.py L225–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L225-L236) `get_row_account_condition`; [cash_flow.py L239–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L239-L245) `get_mapped_account_types`; [cash_flow.py L215–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L215-L222) `get_row_accounts_query`; [cash_flow.py L210–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L210-L212) `get_row_accounts`; [cash_flow.py L114–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L114-L124) `execute`; [cash_flow.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L33-L33) `<module>`; [cash_flow.py L225–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L225-L245) `<module>`

**Tests cited** `TestCashFlow.test_net_change_in_cash_equals_cash_ledger_movement`

---

<a id="e-acc-rpt-core-1-168"></a>

### E-ACC-RPT-CORE-1-168 · Cash Flow: period amount per row

`calculation` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

For every period the row amount is the ledger movement from the period's start date (see the start date rule [E-ACC-RPT-CORE-1-171](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-171)) to its to date, restricted to the period's dimension value when grouped. A non zero Depreciation amount is multiplied by -1. The row total is the sum of the amounts of the total keys (see [E-ACC-RPT-CORE-1-172](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-172)).

**Steps**

1. Determine the start date of the period.
2. Query the movement for the row's account type.
3. Negate it for Depreciation.
4. Store it under the period key.
5. Sum the total keys.

**Porting notes**

- The function writes start date, end date, account type and dimension fields into the shared filters object, which later steps of the report see.

**Evidence** [cash_flow.py L248–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L248-L266) `get_account_type_based_data`

---

<a id="e-acc-rpt-core-1-169"></a>

### E-ACC-RPT-CORE-1-169 · Cash Flow: ledger movement query

`calculation` · trigger `called-by:cash_flow.get_account_type_based_data; called-by:consolidated cash flow` · applies to GL Entry · confidence high

The movement of a row is the sum of credit minus the sum of debit of ledger entries of the company on the row's accounts, posted from the start date to the end date inclusive, excluding Period Closing Voucher entries. Unless the Accounts Settings switch `ignore_is_opening_check_for_reporting` is set, only entries whose `is_opening` differs from Yes are counted. The report filters of [E-ACC-RPT-CORE-1-170](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-170) are then applied. An empty or zero result is returned as 0.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`: when set, opening entries are counted in the movements; by default they are excluded.

**Edge cases**

- The query itself puts no condition on the cancelled flag of ledger entries.
- The movement query states no condition that leaves out cancelled entries, unlike the opening cash balance query of [E-ACC-RPT-CORE-1-177](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-177).

**Formula**

movement = sum(credit) - sum(debit)

**Evidence** [cash_flow.py L286–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L286-L308) `get_account_type_based_gl_data`

**Tests cited** `TestCashFlow.test_opening_entries_are_not_cash_flows`, `TestCashFlow.test_cash_sale_increases_net_change_in_cash`, `TestCashFlow.test_cash_purchase_of_asset_is_investing_outflow`

---

<a id="e-acc-rpt-core-1-170"></a>

### E-ACC-RPT-CORE-1-170 · Cash Flow: ledger filters

`report` · trigger `called-by:cash_flow.get_account_type_based_gl_data; called-by:cash_flow.get_opening_balance` · applies to GL Entry · confidence high

Ledger entries for movements and for the opening balance are filtered as follows. When `include_default_book_entries` is set, entries with no finance book, the selected book or the company default book are admitted; otherwise only those with no book or the selected book. A cost center filter includes all descendant cost centers. A project filter, given as a list or as its JSON text, restricts to those projects. A dimension grouped period adds an exact match on its dimension value. Each accounting dimension filter restricts to the chosen values, extended with their descendants for tree dimensions. Finally the current user's permission conditions on GL Entry are applied.

**Refused when**

- A cost center filter naming a cost center that does not exist is refused, naming the cost center.

**Edge cases**

- A cost center filter given as a comma separated string is split into names.

**Evidence** [cash_flow.py L311–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L311-L355) `apply_gl_filters`; [financial_statements.py L841–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L841-L854) `get_cost_centers_with_children`; [accounting_dimension.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L335-L346) `get_dimension_with_children`

**Tests cited** `TestCashFlow.test_group_by_dimension`

---

<a id="e-acc-rpt-core-1-171"></a>

### E-ACC-RPT-CORE-1-171 · Cash Flow: start date of a period

`calculation` · trigger `called-by:cash_flow.get_account_type_based_data and show_opening_and_closing_balance` · applies to Cash Flow report · confidence high

When values are not accumulated and the period has a from date, movements start at that from date. Otherwise they start at the period's year start date; with accumulated values the later of that date and the start date of the fiscal year containing the period's to date is used, so that a date range beginning after its fiscal year start or spanning several years is counted correctly.

**Evidence** [cash_flow.py L358–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L358-L367) `get_start_date`

**Tests cited** `TestCashFlow.test_accumulated_date_range_counts_only_movements_in_range`

---

<a id="e-acc-rpt-core-1-172"></a>

### E-ACC-RPT-CORE-1-172 · Cash Flow: which periods make a total

`calculation` · trigger `called-by:cash_flow (row totals, net profit total, summary values) and the consolidated cash flow` · applies to Cash Flow report · confidence high

The keys whose values make up a row total depend on the mode. In the consolidated statement every entry of the period list, which there is a list of companies, is summed. When values are not accumulated every period is summed. When values are accumulated only the last period of each fiscal year is summed, separately for each dimension value when grouped.

**Evidence** [cash_flow.py L269–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L269-L283) `get_total_keys`; [financial_statements.py L192–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L192-L196) `get_period_keys_for_total`

**Tests cited** `TestCashFlow.test_accumulated_totals_across_fiscal_years_keep_earlier_years`, `TestCashFlow.test_date_range_across_fiscal_years_keeps_earlier_profit`

---

<a id="e-acc-rpt-core-1-173"></a>

### E-ACC-RPT-CORE-1-173 · Cash Flow: row layout and section totals

`report` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

Each section starts with a header row carrying the section header label in quote marks as its name, no parent, indent 0 and the company currency. The net profit row, when there is one, follows the header of the first section. Then comes one row per account type, indented under the section header and carrying its label, account list and company currency, followed by the section total and a blank row. After the three sections a Net Change in Cash total is computed over every row that has a parent section, without a trailing blank row. Header and total rows have no parent, so nothing is counted twice.

**Evidence** [cash_flow.py L81–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L81-L147) `execute`

---

<a id="e-acc-rpt-core-1-174"></a>

### E-ACC-RPT-CORE-1-174 · Cash Flow: computing a total row

`calculation` · trigger `called-by:cash_flow.execute; called-by:consolidated cash flow` · applies to Cash Flow report · confidence high

A total row sums, for every period and for the total column, the values of those input rows that have a parent, a missing value counting as 0. The row's names are the label in quote marks and it carries the given currency. The summary value stored for the label is the sum of the total row's values over the total keys. The row is appended to the output, followed by a blank row unless suppressed, and returned. In the consolidated statement with `accumulated_in_group_company` set, only the column of the selected company is summed.

**Conditions**

- If no input row has a parent, the total row carries no period values and its summary value is 0.

**Evidence** [cash_flow.py L370–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L370-L415) `add_total_row_account`; [financial_statements.py L943–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L943-L949) `get_filtered_list_for_consolidated_report`

**Tests cited** `TestCashFlow.test_summary_with_accumulated_values_counts_movement_once`

---

<a id="e-acc-rpt-core-1-175"></a>

### E-ACC-RPT-CORE-1-175 · Cash Flow: opening and closing balance switch

`report` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

When `show_opening_and_closing_balance` is set and the report is not grouped by dimension, opening and closing rows are added. When it is set on a report grouped by dimension, the report switches the filter off and shows an orange Not Supported message saying opening and closing balances are not supported for that view; no rows are added.

**Evidence** [cash_flow.py L149–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L149-L158) `execute`; [financial_statements.py L171–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L171-L174) `is_dimension_grouped`

---

<a id="e-acc-rpt-core-1-176"></a>

### E-ACC-RPT-CORE-1-176 · Cash Flow: opening and closing rows

`calculation` · trigger `called-by:cash_flow.execute` · applies to Cash Flow report · confidence high

The opening value of the first period is the opening cash balance, 0 if none. Periods are walked in order, and whenever a period's movement start date differs from the previous one the opening becomes the previous closing; periods sharing a start date, as with accumulated values, keep the same opening. Each closing is the opening plus the period's net change in cash, a missing net change counting as 0. The total column takes the opening of the first period and the closing of the last. The report appends an Opening row, the net change row again, a row labelled Closing (Opening + Total) and a blank row.

**Edge cases**

- Because the net change row was already appended by the total step, it occurs twice in the data.

**Formula**

closing = opening + net change

**Evidence** [cash_flow.py L418–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L418-L449) `show_opening_and_closing_balance`

**Tests cited** `TestCashFlow.test_opening_balance_is_cash_balance_before_period`

---

<a id="e-acc-rpt-core-1-177"></a>

### E-ACC-RPT-CORE-1-177 · Cash Flow: opening cash balance

`calculation` · trigger `called-by:cash_flow.show_opening_and_closing_balance` · applies to GL Entry, Account · confidence high

The opening cash balance is the sum of debit minus credit of non-cancelled ledger entries of the company on its non-group accounts of type Cash or Bank, posted before the first period's from date. Unless the Accounts Settings switch `ignore_is_opening_check_for_reporting` is set, entries marked as opening are included as well, whatever their posting date, because the movements leave them out. The ledger filters of [E-ACC-RPT-CORE-1-170](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-170) are applied, and an empty result counts as 0. Period closing entries are not excluded by this query.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`: when set, only entries before the first period are counted.

**Evidence** [cash_flow.py L452–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L452-L480) `get_opening_balance`

**Tests cited** `TestCashFlow.test_opening_cash_entry_on_the_first_day_is_in_the_opening_balance`

---

<a id="e-acc-rpt-core-1-178"></a>

### E-ACC-RPT-CORE-1-178 · Cash Flow: columns, summary and result

`report` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

The columns are a Section column, a hidden currency column and one currency column per period. A Total column is added when the report is grouped by dimension, or when the periodicity is not Yearly and values are not accumulated. The report returns the columns, the rows, no message, a chart and the summary cards.

**Evidence** [cash_flow.py L160–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L160-L172) `execute`; [financial_statements.py L865–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L865-L940) `get_columns`

---

<a id="e-acc-rpt-core-1-179"></a>

### E-ACC-RPT-CORE-1-179 · Cash Flow: summary cards

`report` · trigger `report:Cash Flow; called-by:consolidated cash flow` · applies to Cash Flow report · confidence high

One summary card is shown for each total label, that is each section total and Net Change in Cash, in the order they were computed, carrying the stored summary value as a currency amount in the company currency.

**Evidence** [cash_flow.py L483–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L483-L488) `get_report_summary`; [cash_flow.py L128–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L128-L147) `execute`; [cash_flow.py L170–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L170-L170) `execute`

---

<a id="e-acc-rpt-core-1-180"></a>

### E-ACC-RPT-CORE-1-180 · Cash Flow: chart

`report` · trigger `report:Cash Flow` · applies to Cash Flow report · confidence high

The chart is a bar chart with the period labels as categories. Its series come from the rows that have no parent section and carry a currency, which are the section headers, the totals and any opening and closing rows, and the last two of these are then dropped. Without opening balances this removes the Financing total and Net Change in Cash; with them it removes the repeated net change and the closing row. Quote marks are removed from series names, and the chart is typed as currency in the company currency.

**Edge cases**

- Section header rows have no period values and therefore give empty series.
- The net profit row and the account type rows are not charted because they have a parent section.

**Evidence** [cash_flow.py L491–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L491-L509) `get_chart_data`

---

<a id="e-acc-rpt-core-1-181"></a>

### E-ACC-RPT-CORE-1-181 · Consolidated receivables: companies covered

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable; also the consolidated summaries` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report, Company · confidence high

Each company selected in `companies` is replaced by itself and every company below it in the company tree, ordered by tree position, and a company already listed is not repeated. With no selection the list is empty, so the reports run for no company and return no rows.

**Evidence** [consolidated_accounts_receivable.py L110–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L110-L118) `get_consolidated_companies`; [consolidated_financial_statement.py L769–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L769-L775) `get_subsidiary_companies`

**Tests cited** `TestConsolidatedAccountsReceivable.test_group_company_expands_to_its_subsidiaries`, `TestConsolidatedAccountsReceivableSummary.test_no_companies_selected_returns_nothing`

---

<a id="e-acc-rpt-core-1-182"></a>

### E-ACC-RPT-CORE-1-182 · Consolidated receivables and payables: one engine run per company

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

The receivable report runs with account type Receivable and the customer naming setting of Selling Settings; the payable report with account type Payable and the supplier naming setting of Buying Settings. The normal receivable or payable engine is run once per company with a copy of the filters in which the company is replaced, party grouping (`group_by_party`) is set to 0 and the company list is removed. Every resulting row is tagged with that company and its parent company, the parents being read in one query.

**Settings**

- Selling Settings `cust_master_name` and Buying Settings `supp_master_name` are passed to the engine as the party naming rule.

**Porting notes**

- The cost grows linearly with the number of companies.

**Evidence** [consolidated_accounts_receivable.py L19–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L19-L24) `execute`; [consolidated_accounts_payable.py L9–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable/consolidated_accounts_payable.py#L9-L14) `execute`; [consolidated_accounts_receivable.py L88–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L88-L107) `rows_per_company`

**Tests cited** `TestConsolidatedAccountsReceivable.test_rows_carry_the_company_they_came_from`

---

<a id="e-acc-rpt-core-1-183"></a>

### E-ACC-RPT-CORE-1-183 · Consolidated receivables: total row and chart

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

After the engine flow, the consolidated report looks at the distinct non empty currencies of all rows. When there is more than one, both the automatic total row and the ageing chart are suppressed. The total row is also suppressed when `group_by_party` or `group_by_company` is set, to avoid counting subtotals twice; otherwise the engine's own choice about the total row stands. The report returns no message and no summary cards.

**Edge cases**

- The inherited engine already suppresses the total row for party currency display unless exactly one party is selected.

**Evidence** [consolidated_accounts_receivable.py L28–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L28-L42) `ConsolidatedReceivablePayable.run`; [consolidated_accounts_receivable.py L121–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L121-L122) `row_currencies`; [accounts_receivable.py L106–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L106-L110) `ReceivablePayableReport.set_defaults`

**Tests cited** `TestConsolidatedAccountsReceivable.test_no_total_or_chart_when_companies_use_different_currencies`, `TestConsolidatedAccountsReceivable.test_no_grand_total_when_subtotals_are_shown_in_party_currency`

---

<a id="e-acc-rpt-core-1-184"></a>

### E-ACC-RPT-CORE-1-184 · Consolidated receivables: grouping and subtotals

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

The rows of all companies are regrouped by party, or by company when only `group_by_company` is set; `group_by_party` wins when both are set. Groups keep the order of first appearance and rows keep their order within a group. With either option each group is followed by a subtotal, added only when its rows carry at most one currency, and then by a blank row in every case. With neither option rows are still gathered by party but no subtotal or blank row is added.

**Evidence** [consolidated_accounts_receivable.py L48–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L48-L64) `ConsolidatedReceivablePayable.get_data`; [consolidated_accounts_receivable.py L66–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L66-L72) `ConsolidatedReceivablePayable.get_grouped_rows`

**Tests cited** `TestConsolidatedAccountsReceivable.test_group_by_party_adds_one_subtotal_for_all_companies`, `TestConsolidatedAccountsReceivable.test_group_by_company_subtotals_each_company`, `TestConsolidatedAccountsReceivable.test_party_grouping_wins_when_both_are_selected`

---

<a id="e-acc-rpt-core-1-185"></a>

### E-ACC-RPT-CORE-1-185 · Consolidated receivables: subtotal content

`calculation` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

A subtotal is a bold row labelled with the party or with the company, carrying the currency of the group's first row. It sums, with missing values as 0 and without further rounding, the invoiced, paid, credit note and outstanding amounts, each ageing bucket, the future payment amount, the draft payment amount and the remaining balance.

**Evidence** [consolidated_accounts_receivable.py L80–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L80-L85) `ConsolidatedReceivablePayable.subtotal`; [consolidated_accounts_receivable.py L74–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L74-L75) `ConsolidatedReceivablePayable.party_subtotal`; [consolidated_accounts_receivable.py L77–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L77-L78) `ConsolidatedReceivablePayable.company_subtotal`; [accounts_receivable.py L228–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L228-L238) `ReceivablePayableReport.get_currency_fields`

---

<a id="e-acc-rpt-core-1-186"></a>

### E-ACC-RPT-CORE-1-186 · Consolidated receivables: company columns

`report` · trigger `report:Consolidated Accounts Receivable; report:Consolidated Accounts Payable; also the consolidated summaries` · applies to Consolidated Accounts Receivable report, Consolidated Accounts Payable report · confidence high

A Company link column of width 180, kept sticky, and a Parent Company column are inserted right after the party name column, or after the party column when there is no name column, or first when neither exists. Parent Company is a plain text column, not a link, so that permissions on the parent company do not hide rows. Every column is then aligned right when its type is numeric and left otherwise.

**Evidence** [consolidated_accounts_receivable.py L125–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L125-L152) `add_company_columns`; [consolidated_accounts_receivable.py L155–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable/consolidated_accounts_receivable.py#L155-L161) `company_column_index`

---

<a id="e-acc-rpt-core-1-187"></a>

### E-ACC-RPT-CORE-1-187 · Consolidated receivable summary: execution and company column

`report` · trigger `report:Consolidated Accounts Receivable Summary; report:Consolidated Accounts Payable Summary` · applies to Consolidated Accounts Receivable Summary report, Consolidated Accounts Payable Summary report · confidence high

The consolidated summary resolves the companies and then follows the normal summary flow: account and party type from the arguments, party naming rule from the settings, columns, then data, returning only columns and rows. The company columns are added to the normal summary columns. The receivable report uses account type Receivable with the Selling Settings naming rule, and the payable report account type Payable with the Buying Settings naming rule.

**Settings**

- Selling Settings `cust_master_name` or Buying Settings `supp_master_name` supplies the party naming rule.

**Evidence** [consolidated_accounts_receivable_summary.py L23–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L23-L28) `execute`; [consolidated_accounts_payable_summary.py L9–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_payable_summary/consolidated_accounts_payable_summary.py#L9-L14) `execute`; [consolidated_accounts_receivable_summary.py L32–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L32-L34) `ConsolidatedReceivablePayableSummary.run`; [consolidated_accounts_receivable_summary.py L36–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L36-L38) `ConsolidatedReceivablePayableSummary.get_columns`; [accounts_receivable_summary.py L25–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L25-L31) `AccountsReceivableSummary.run`

---

<a id="e-acc-rpt-core-1-188"></a>

### E-ACC-RPT-CORE-1-188 · Consolidated receivable summary: rows per party

`report` · trigger `report:Consolidated Accounts Receivable Summary; report:Consolidated Accounts Payable Summary` · applies to Consolidated Accounts Receivable Summary report · confidence high

The normal party summary is run for each company, so each company's row for a party omits parties whose outstanding rounds to zero at the currency precision (2 when none is configured). The rows are regrouped by party so that one party's companies sit together, in order of first appearance. After each party a total row is added only when its rows carry at most one currency.

**Edge cases**

- A party that appears in only one company still receives a total row.
- Grouping uses the party name alone, not the party type.

**Evidence** [consolidated_accounts_receivable_summary.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L40-L46) `ConsolidatedReceivablePayableSummary.get_data`; [consolidated_accounts_receivable_summary.py L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L48-L54) `ConsolidatedReceivablePayableSummary.get_rows_by_party`; [accounts_receivable_summary.py L35–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable_summary/accounts_receivable_summary.py#L35-L45) `AccountsReceivableSummary.get_data`

**Tests cited** `TestConsolidatedAccountsReceivableSummary.test_party_gets_a_row_per_company_plus_a_total`, `TestConsolidatedAccountsReceivableSummary.test_no_total_when_companies_use_different_currencies`, `TestConsolidatedAccountsReceivableSummary.test_company_without_transactions_is_omitted`

---

<a id="e-acc-rpt-core-1-189"></a>

### E-ACC-RPT-CORE-1-189 · Consolidated receivable summary: party total row

`calculation` · trigger `called-by:ConsolidatedReceivablePayableSummary.get_data` · applies to Consolidated Accounts Receivable Summary report · confidence high

The party total row is bold, has party type Total, an empty party and company, and the currency of the party's first row. It adds every integer or decimal value, excluding true or false values, of all the party's rows field by field, without rounding; other non-numeric fields are not carried over.

**Edge cases**

- The advance amount is included even when it arrives as the integer zero.

**Evidence** [consolidated_accounts_receivable_summary.py L56–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_accounts_receivable_summary/consolidated_accounts_receivable_summary.py#L56-L71) `ConsolidatedReceivablePayableSummary.total_row`

**Tests cited** `TestConsolidatedAccountsReceivableSummary.test_total_matches_individual_company_summaries`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-190"></a>

### E-ACC-RPT-CORE-1-190 · Consolidated statement: execution and routing

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

Without a company the report returns four empty results. For a date range filter both the start and end date are validated. The companies are the selected company and every company below it in the tree, and one currency column is made per company, labelled with the company and either the presentation currency or that company's currency. The `report` filter chooses the Balance Sheet or the Profit and Loss Statement; any other value gives the cash flow, which returns no message and no chart. This report has no report template path.

**Refused when**

- With a date range, the start date or the end date is missing.
- With a date range, the two dates fail the framework's date range check.

**Evidence** [consolidated_financial_statement.py L46–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L46-L71) `execute`; [consolidated_financial_statement.py L756–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L756-L766) `get_companies`; [consolidated_financial_statement.py L398–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L398-L413) `get_company_columns`; [financial_statements.py L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L329-L333) `validate_dates`

**Tests cited** `TestConsolidatedFinancialStatement.test_balance_sheet_executes_and_returns_rows`

---

<a id="e-acc-rpt-core-1-191"></a>

### E-ACC-RPT-CORE-1-191 · Consolidated balance sheet: sections and provisional result

`calculation` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

For the Balance Sheet the currency translator first adds the profit and loss translation difference. Asset rows with a debit balance, then Liability and Equity rows with a credit balance, are computed with one column per company. The provisional profit or loss and total credit are computed per company, in the presentation currency or else the selected company's currency. The rows are listed as assets, liabilities, equity, the unclosed years row if any, the provisional result and the total credit. With `accumulated_in_group_company` set, the total of the provisional and total credit rows becomes the selected company's value. Summary cards add all companies when a presentation currency is chosen or all share one currency, and otherwise only the selected company.

**Evidence** [consolidated_financial_statement.py L74–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L74-L90) `get_balance_sheet_data`; [consolidated_financial_statement.py L113–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L113-L134) `get_balance_sheet_data`; [consolidated_financial_statement.py L208–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L208-L212) `get_summary_companies`; [consolidated_financial_statement.py L849–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L849-L852) `set_group_company_total`; [consolidated_financial_statement.py L505–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L505-L508) `get_company_currency`

**Tests cited** `TestConsolidatedFinancialStatement.test_balance_sheet_shows_translation_reserve`

---

<a id="e-acc-rpt-core-1-192"></a>

### E-ACC-RPT-CORE-1-192 · Consolidated balance sheet: unclosed years row

`calculation` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

When the previous year is found not closed, a row labelled as unclosed fiscal years profit or loss shows each company's opening difference. For each company whose provisional result exists and is non zero, the opening difference is subtracted from that result. The row total is the sum of the differences over all companies. With `accumulated_in_group_company` set, that total is replaced by the selected company's value rounded to 3 decimals, and the provisional row total is likewise reset to the selected company's value.

**Conditions**

- At least one company's opening difference is non zero at 3 decimals.

**Edge cases**

- A company whose provisional result is exactly zero does not have its opening difference subtracted.
- Without the group company option the provisional row total is not recomputed after the subtraction.
- The total credit row is not adjusted by these lines.

**Evidence** [consolidated_financial_statement.py L92–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L92-L116) `get_balance_sheet_data`; [consolidated_financial_statement.py L849–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L849-L852) `set_group_company_total`

**Tests cited** `TestConsolidatedFinancialStatement.test_unclosed_fiscal_years_total_covers_every_company`, `TestConsolidatedFinancialStatement.test_closed_year_leaves_no_provisional_profit`

---

<a id="e-acc-rpt-core-1-193"></a>

### E-ACC-RPT-CORE-1-193 · Consolidated opening difference per company

`calculation` · trigger `called-by:consolidated_financial_statement.get_balance_sheet_data` · applies to Consolidated Financial Statement report · confidence high

For each company the opening difference starts at 0. For each of the Asset, Liability and Equity row sets that is not empty, the root account name of that root type, taken from the set's first row, is looked up for the company, and the company's opening balance found on that row set is added without changing sign, nothing found counting as 0. If any company's difference is non zero at 3 decimals, the report message says the previous financial year is not closed and the unrounded differences of all companies are returned; otherwise the message is empty and no differences are returned.

**Edge cases**

- A row set that is empty, or a company without a root account of that type, is skipped.

**Evidence** [consolidated_financial_statement.py L137–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L137-L154) `prepare_companywise_opening_balance`

**Tests cited** `TestConsolidatedFinancialStatement.test_unclosed_year_message_only_with_opening_balance`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-194"></a>

### E-ACC-RPT-CORE-1-194 · Consolidated opening balance of a root row

`calculation` · trigger `called-by:prepare_companywise_opening_balance` · applies to Consolidated Financial Statement report · confidence high

The first row whose `account_name` equals the root account name supplies the company's opening balance from its per company opening balances, 0 when the company has none there. If no row matches, nothing is returned and the caller counts 0.

**Edge cases**

- Row names prefix the account number when an account has one and translate the name, whereas the root name is looked up without either, so a numbered or translated root account is not matched by these lines.

**Evidence** [consolidated_financial_statement.py L157–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L157-L160) `get_opening_balance`; [consolidated_financial_statement.py L813–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L813-L815) `prepare_data`

---

<a id="e-acc-rpt-core-1-195"></a>

### E-ACC-RPT-CORE-1-195 · Consolidated root account name

`report` · trigger `called-by:prepare_companywise_opening_balance` · applies to Account · confidence high

The root account of a company for a root type is found among its group accounts of that root type that have no parent account. The `account_name` of the first one returned is used, and nothing is returned when there is none. No sort order is specified by these lines.

**Evidence** [consolidated_financial_statement.py L163–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L163-L177) `get_root_account_name`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-197"></a>

### E-ACC-RPT-CORE-1-197 · Budget Variance: cumulative display and row totals

`calculation` · trigger `report:Budget Variance Report` · applies to all transactions · confidence high

When `show_cumulative` is set and the period is not Yearly, each period shows the running sum of budget and actual from the first reported period, and its variance is the difference of those running sums. The running sums are not reset at a new fiscal year. When the period is Yearly the cumulative option is ignored. For periods other than Yearly each row also carries `total_budget`, `total_actual` and `total_variance`, computed from the individual period figures and never from the running sums.

**Conditions**

- Cumulative display needs `show_cumulative` set and a period other than Yearly.

**Formula**

total_variance = total_budget - total_actual

**Evidence** [budget_variance_report.py L197–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L197-L197) `build_report_data`; [budget_variance_report.py L207–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L207-L210) `build_report_data`; [budget_variance_report.py L227–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L227-L255) `build_report_data`

---

<a id="e-acc-rpt-core-1-198"></a>

### E-ACC-RPT-CORE-1-198 · Cash Flow: net profit row

`calculation` · trigger `report:Cash Flow` · applies to all transactions · confidence high

The net profit of each period is the income total minus the expense total, each taken from the second to last row of the income and expense results and rounded to 3 decimals; an empty income or expense result counts as 0. The row is labelled as profit for the year in the company currency. If every period's net profit is zero no row is produced. When the row exists, the report replaces its total with the sum of its values over the total keys, and places it first in the first section, indented under that section.

**Conditions**

- At least one period has a non zero net profit.

**Formula**

net profit = round(income total, 3) - round(expense total, 3)

**Evidence** [profit_and_loss_statement.py L162–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L162-L188) `get_net_profit_loss`; [cash_flow.py L70–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L70-L79) `execute`; [cash_flow.py L97–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L97-L108) `execute`

---

<a id="e-acc-rpt-core-1-200"></a>

### E-ACC-RPT-CORE-1-200 · Consolidated profit and loss statement

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

For the Profit and Loss Statement the rows are the income rows, then the expense rows, then the net result row when there is one. A chart is built from the three, and summary cards are built in the consolidated mode from the company columns chosen by the summary column rule [E-ACC-RPT-CORE-1-202](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-202), in the report currency. The report returns no message.

**Evidence** [consolidated_financial_statement.py L180–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L180-L203) `get_profit_loss_data`

**Tests cited** `TestConsolidatedFinancialStatement.test_profit_and_loss_reflects_child_company_income`, `TestConsolidatedFinancialStatement.test_profit_and_loss_reflects_child_company_expense`

---

<a id="e-acc-rpt-core-1-201"></a>

### E-ACC-RPT-CORE-1-201 · Consolidated income, expense and net result

`calculation` · trigger `called-by:get_profit_loss_data; called-by:get_cash_flow_data` · applies to Consolidated Financial Statement report · confidence high

Income rows with a credit balance side and expense rows with a debit balance side are computed without period closing entries, using one shared currency translator. The net result of each company column is the income total minus the expense total, each taken from the second to last row and rounded to 3 decimals, an empty section counting as 0. If the net result of every company is zero there is no net result row. Its total is the sum over all companies, and with `accumulated_in_group_company` set it is replaced by the selected company's column rounded to 3 decimals.

**Formula**

net = round(income total, 3) - round(expense total, 3)

**Evidence** [consolidated_financial_statement.py L215–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L215-L232) `get_income_expense_data`; [consolidated_financial_statement.py L849–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L849-L852) `set_group_company_total`; [profit_and_loss_statement.py L171–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L171-L188) `get_net_profit_loss`; [financial_statements.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L195-L196) `get_period_keys_for_total`

**Tests cited** `TestConsolidatedFinancialStatement.test_accumulated_profit_total_is_the_group_company_value`

---

<a id="e-acc-rpt-core-1-202"></a>

### E-ACC-RPT-CORE-1-202 · Consolidated summary cards: which companies are added

`calculation` · trigger `called-by:consolidated statement summaries` · applies to Consolidated Financial Statement report · confidence high

With a presentation currency, or when all companies share one currency, the cards add all company columns; otherwise only the selected company's column.

**Evidence** [consolidated_financial_statement.py L206–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L206-L212) `get_summary_companies`; [consolidated_financial_statement.py L192–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L192-L193) `get_profit_loss_data`; [consolidated_financial_statement.py L122–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L122-L123) `get_balance_sheet_data`

**Tests cited** `TestConsolidatedFinancialStatement.test_summary_does_not_add_columns_in_different_currencies`

---

<a id="e-acc-rpt-core-1-203"></a>

### E-ACC-RPT-CORE-1-203 · Consolidated cash flow: layout and totals

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

The consolidated cash flow uses the same three sections as the single company report. Each section starts with a header row named by its header label, with no parent and indent 0. Only in the first section, the header is followed by the net result row, when there is one, and then by the translation reserve row, when there is one, both placed under that section and counted in its total. Each account type then adds a row under its section with the report currency, followed by the section total. Net Change in Cash then sums every row that has a parent, and the summary cards are built from the totals. No message or chart is produced.

**Evidence** [consolidated_financial_statement.py L235–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L235-L305) `get_cash_flow_data`; [consolidated_financial_statement.py L68–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L68-L71) `execute`

---

<a id="e-acc-rpt-core-1-204"></a>

### E-ACC-RPT-CORE-1-204 · Consolidated cash flow: translation reserve row

`calculation` · trigger `called-by:consolidated_financial_statement.get_cash_flow_data` · applies to Consolidated Financial Statement report · confidence high

Profit in the consolidated cash flow is translated at transaction rates while the cash movements are converted at closing rates, and a reconciling row covers the difference. If any column's translation reserve, accumulated while computing income and expense, is non-zero at 3 decimals, a row labelled Foreign Currency Translation Reserve is made with each company's negated reserve rounded to 3 decimals. Its total is the sum over the companies, replaced by the selected company's value when `accumulated_in_group_company` is set. Otherwise no row is made.

**Formula**

row[company] = -round(reserve[company], 3)

**Evidence** [consolidated_financial_statement.py L308–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L308-L317) `get_translation_difference_row`; [consolidated_financial_statement.py L238–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L238-L240) `get_cash_flow_data`; [consolidated_financial_statement.py L849–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L849-L852) `set_group_company_total`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-205"></a>

### E-ACC-RPT-CORE-1-205 · Consolidated cash flow: total rows

`calculation` · trigger `called-by:consolidated_financial_statement.get_cash_flow_data` · applies to Consolidated Financial Statement report · confidence high

A consolidated cash flow total row is built with the shared total row routine over the company columns, with the group company option forced off so that every company column is summed. The summary card value is then the sum of the total row's company columns. When `accumulated_in_group_company` is set, the card value is replaced by the selected company's column only, 0 when absent. A blank row follows every total, including Net Change in Cash.

**Edge cases**

- Without a presentation currency, the total column and the summary cards add company amounts even when the companies use different currencies; these lines apply no currency check.

**Evidence** [consolidated_financial_statement.py L320–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L320-L330) `add_cash_flow_total_row`; [cash_flow.py L395–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L395-L415) `add_total_row_account`; [cash_flow.py L276–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L276-L277) `get_total_keys`

**Tests cited** `TestConsolidatedFinancialStatement.test_cash_flow_totals_fill_every_company_column`, `TestConsolidatedFinancialStatement.test_accumulated_cash_flow_section_total_is_under_the_group_company`

---

<a id="e-acc-rpt-core-1-206"></a>

### E-ACC-RPT-CORE-1-206 · Consolidated cash flow: amounts per account type

`calculation` · trigger `called-by:consolidated_financial_statement.get_cash_flow_data` · applies to Consolidated Financial Statement report · confidence high

For an account type row, each company's own movement over the whole report span is computed and then each company column is derived from those amounts. The row total is the selected company's column when `accumulated_in_group_company` is set, and otherwise the plain sum of the companies' own amounts. The ledger movement itself follows the single company rule [E-ACC-RPT-CORE-1-169](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-169), applied with the report's filters plus the account type.

**Evidence** [consolidated_financial_statement.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L333-L345) `get_account_type_based_data`; [consolidated_financial_statement.py L355–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L355-L356) `get_company_account_type_amount`

**Tests cited** `TestConsolidatedFinancialStatement.test_accumulated_cash_flow_row_total_is_the_group_company_value`

---

<a id="e-acc-rpt-core-1-207"></a>

### E-ACC-RPT-CORE-1-207 · Consolidated cash flow: report span

`defaulting` · trigger `called-by:get_account_type_based_data and CurrencyTranslator.__init__` · applies to Consolidated Financial Statement report · confidence high

The consolidated statements take their span from the period start date and period end date when `filter_based_on` is Date Range, and otherwise from the start and end dates of the fiscal year data. The fiscal year data is the earliest start and latest end of the fiscal years lying between the start date of the from fiscal year and the end date of the to fiscal year.

**Evidence** [consolidated_financial_statement.py L348–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L348-L352) `get_period_dates`; [consolidated_financial_statement.py L335–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L335-L335) `get_account_type_based_data`; [consolidated_financial_statement.py L547–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L547-L547) `CurrencyTranslator.__init__`; [financial_statements.py L304–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L304-L318) `get_fiscal_year_data`

**Tests cited** `TestConsolidatedFinancialStatement.test_cash_flow_working_capital_follows_date_range`

---

<a id="e-acc-rpt-core-1-208"></a>

### E-ACC-RPT-CORE-1-208 · Consolidated cash flow: company amount and currency

`calculation` · trigger `called-by:get_account_type_based_data` · applies to Consolidated Financial Statement report · confidence high

A company's movement for a cash flow row is negated for the Depreciation account type. If a presentation currency is chosen and differs from the company's currency, the amount is then divided by the exchange rate from the presentation currency to the company currency as of the end date and rounded to 3 decimals. Otherwise it is kept unrounded in the company currency.

**Refused when**

- No exchange rate between the presentation currency and the company currency is available for the end date.

**Formula**

presented = company amount / rate(presentation to company)

**Evidence** [consolidated_financial_statement.py L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L355-L360) `get_company_account_type_amount`; [consolidated_financial_statement.py L363–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L363-L370) `convert_to_presentation_currency_amount`; [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`; [utils.py L107–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L117) `get_rate_as_at`

**Tests cited** `TestConsolidatedFinancialStatement.test_cash_flow_converts_working_capital_to_presentation_currency`

---

<a id="e-acc-rpt-core-1-209"></a>

### E-ACC-RPT-CORE-1-209 · Consolidated cash flow: accumulating into group columns

`calculation` · trigger `called-by:get_account_type_based_data` · applies to Consolidated Financial Statement report · confidence high

Without `accumulated_in_group_company` a company column shows the company's own amount. With it, the column is the sum, rounded to 3 decimals, of the own amounts of the company and all its subsidiaries, each first converted into the column company's currency.

**Evidence** [consolidated_financial_statement.py L373–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L373-L382) `get_column_amount`

**Tests cited** `TestConsolidatedFinancialStatement.test_accumulated_cash_flow_rows_include_subsidiaries`, `TestConsolidatedFinancialStatement.test_cash_flow_accumulates_working_capital_into_group`

---

<a id="e-acc-rpt-core-1-210"></a>

### E-ACC-RPT-CORE-1-210 · Consolidated cash flow: converting a subsidiary amount

`calculation` · trigger `called-by:get_column_amount` · applies to Consolidated Financial Statement report · confidence high

A subsidiary's cash flow amount is left unchanged when a presentation currency is chosen, since it is already in that currency, or when the column company and the subsidiary have the same currency. Otherwise it is divided by the exchange rate from the column currency to the subsidiary currency as of the end date, without rounding at this step.

**Refused when**

- No exchange rate between the two currencies is available for the end date.

**Evidence** [consolidated_financial_statement.py L385–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L385-L392) `convert_to_column_currency`; [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`; [utils.py L107–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L117) `get_rate_as_at`

**Tests cited** `TestConsolidatedFinancialStatement.test_accumulated_column_uses_its_own_company_currency`

---

<a id="e-acc-rpt-core-1-211"></a>

### E-ACC-RPT-CORE-1-211 · Consolidated statement: company columns

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

One currency column is made per company. Its currency is the presentation currency when chosen and otherwise the company's default currency, shown in the label after the company name. The automatic currency formatter is applied only when no presentation currency is chosen.

**Evidence** [consolidated_financial_statement.py L395–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L395-L415) `get_company_columns`

---

<a id="e-acc-rpt-core-1-212"></a>

### E-ACC-RPT-CORE-1-212 · Consolidated statement: column order

`report` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

The consolidated statement columns are the account link (300 wide), a hidden currency column and then one column per company in tree order.

**Evidence** [consolidated_financial_statement.py L418–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L418-L438) `get_columns`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-213"></a>

### E-ACC-RPT-CORE-1-213 · Consolidated section: date range used

`calculation` · trigger `called-by:get_balance_sheet_data; called-by:get_income_expense_data` · applies to Consolidated Financial Statement report · confidence high

A statement section with no accounts of its root type is returned empty. With the fiscal year filter the end date is the end of the fiscal year data, and with a date range it is the period end date. The Balance Sheet has no start date, so all history up to the end date is read; the other reports start at the fiscal year data start or the period start date. The end date is also written back into the filters.

**Evidence** [consolidated_financial_statement.py L450–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L450-L464) `get_data`

---

<a id="e-acc-rpt-core-1-214"></a>

### E-ACC-RPT-CORE-1-214 · Consolidated section: assembly

`calculation` · trigger `called-by:get_balance_sheet_data; called-by:get_income_expense_data` · applies to Consolidated Financial Statement report · confidence high

For a section, ledger entries are loaded once for every parentless account of the root type, a query that is not limited to any company. The entries are translated into the company columns, and for Equity the translation reserve row is added. Values are rolled up into parent accounts, turned into report rows, and stripped of rows that have no value and no descendant with a value unless `show_zero_values` is set. A total row is added when any row remains.

**Porting notes**

- The number of ledger queries is the number of root accounts found times the number of companies in scope.

**Evidence** [consolidated_financial_statement.py L466–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L466-L502) `get_data`; [financial_statements.py L524–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L524-L536) `filter_out_zero_value_rows`

---

<a id="e-acc-rpt-core-1-215"></a>

### E-ACC-RPT-CORE-1-215 · Consolidated statement: report currency

`defaulting` · trigger `report:Consolidated Financial Statement` · applies to Consolidated Financial Statement report · confidence high

The statement currency is the presentation currency if given, else the default currency of the selected company.

**Evidence** [consolidated_financial_statement.py L505–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L505-L508) `get_company_currency`

---

<a id="e-acc-rpt-core-1-216"></a>

### E-ACC-RPT-CORE-1-216 · Consolidated entries: matching accounts across companies

`calculation` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report, Account · confidence high

Accounts of different companies are matched by account number and name joined as number - name, or by the name alone when there is no number. An entry whose key has no account row is ignored.

**Evidence** [consolidated_financial_statement.py L511–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L511-L520) `calculate_values`

---

<a id="e-acc-rpt-core-1-217"></a>

### E-ACC-RPT-CORE-1-217 · Consolidated entries: adding to company columns

`calculation` · trigger `called-by:consolidated_financial_statement.calculate_values` · applies to Consolidated Financial Statement report · confidence high

A ledger entry is added to every company column whose scope contains the entry's company, translated into that column's currency. An entry dated before the report start is an opening entry: its translated amount is also added to each such column's opening balance, and the row's single opening balance receives the amount computed for the last of those columns, or 0 when there is none.

**Evidence** [consolidated_financial_statement.py L523–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L523-L534) `add_entry_to_columns`

---

<a id="e-acc-rpt-core-1-218"></a>

### E-ACC-RPT-CORE-1-218 · Currency translator: initial state

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report · confidence high

The translator takes the report start and end dates from the filters or fiscal year data and keeps per column a translation reserve and an opening reserve, both starting at 0.

**Evidence** [consolidated_financial_statement.py L544–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L544-L550) `CurrencyTranslator.__init__`

---

<a id="e-acc-rpt-core-1-219"></a>

### E-ACC-RPT-CORE-1-219 · Column scope of a company

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report, Company · confidence high

A column's scope is the company itself, or, when accumulating into group companies (`accumulated_in_group_company`), the company with all its subsidiaries. An entry goes to every column whose scope includes its company.

**Evidence** [consolidated_financial_statement.py L552–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L552-L553) `CurrencyTranslator.get_column_companies`; [consolidated_financial_statement.py L555–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L555-L558) `CurrencyTranslator.get_column_scope`

---

<a id="e-acc-rpt-core-1-220"></a>

### E-ACC-RPT-CORE-1-220 · Column currency and opening test

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report · confidence high

A column's currency is the presentation currency or the column company's default currency. An entry counts as opening when its posting date is before the report start date.

**Evidence** [consolidated_financial_statement.py L560–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L560-L561) `CurrencyTranslator.get_target_currency`; [consolidated_financial_statement.py L563–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L563-L564) `CurrencyTranslator.is_opening`

---

<a id="e-acc-rpt-core-1-221"></a>

### E-ACC-RPT-CORE-1-221 · Translating an entry into a column

`calculation` · trigger `called-by:add_entry_to_columns; called-by:add_profit_and_loss_difference` · applies to Consolidated Financial Statement report · confidence high

The entry amount is debit minus credit. If the entry's currency is already the column currency, it is used unchanged. Otherwise the closing amount is the amount divided by the exchange rate from the column currency to the entry currency at the report end date. Entries that do not keep their transaction rate take the closing amount. Entries that do are valued at the transaction rate, and closing amount minus that value is added to the column's translation reserve, and to its opening reserve as well for opening entries. No rounding is applied.

**Refused when**

- No exchange rate is available for the report end date.

**Formula**

reserve += closing rate amount - transaction rate amount

**Evidence** [consolidated_financial_statement.py L566–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L566-L582) `CurrencyTranslator.translate`; [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`; [utils.py L107–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L117) `get_rate_as_at`

**Tests cited** `TestConsolidatedFinancialStatement.test_income_is_translated_at_the_transaction_rate`

---

<a id="e-acc-rpt-core-1-222"></a>

### E-ACC-RPT-CORE-1-222 · Transaction rate amount of an entry

`calculation` · trigger `called-by:CurrencyTranslator.translate` · applies to Consolidated Financial Statement report · confidence high

When the column currency equals the company's `reporting_currency` and the entry has a non-zero reporting currency debit or credit, the transaction rate value is the reporting debit minus the reporting credit. Otherwise, for example for entries posted before reporting amounts existed, the entry amount is multiplied by the exchange rate from the entry currency to the column currency on the posting date.

**Refused when**

- No exchange rate exists for the posting date.

**Evidence** [consolidated_financial_statement.py L584–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L584-L592) `CurrencyTranslator.get_transaction_rate_amount`; [utils.py L107–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L115) `get_rate_as_at`

**Tests cited** `TestConsolidatedFinancialStatement.test_balance_sheet_reserve_with_entries_without_reporting_amounts`

---

<a id="e-acc-rpt-core-1-223"></a>

### E-ACC-RPT-CORE-1-223 · Which entries keep the transaction rate

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report · confidence high

An entry keeps the rate of its transaction when its account's report type is Profit and Loss, or when its root type or its account type is Equity. All other entries are translated at the closing rate.

**Evidence** [consolidated_financial_statement.py L630–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L630-L631) `uses_transaction_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-224"></a>

### E-ACC-RPT-CORE-1-224 · Balance sheet: translation difference of unclosed profit and loss

`calculation` · trigger `called-by:get_balance_sheet_data` · applies to Consolidated Financial Statement report · confidence high

The Balance Sheet does not load income and expense, so their translation difference is computed separately before its sections. For every foreign company, the income and expense totals since the unclosed from date are translated into each column that covers the company. The translated values are discarded; only the column's translation reserve is kept.

**Evidence** [consolidated_financial_statement.py L594–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L594-L600) `CurrencyTranslator.add_profit_and_loss_difference`; [consolidated_financial_statement.py L75–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L75-L76) `get_balance_sheet_data`

---

<a id="e-acc-rpt-core-1-225"></a>

### E-ACC-RPT-CORE-1-225 · Balance sheet: from which date profit is unclosed

`calculation` · trigger `called-by:CurrencyTranslator.add_profit_and_loss_difference` · applies to Consolidated Financial Statement report, Period Closing Voucher · confidence high

The latest end date of a submitted Period Closing Voucher of the company whose ledger processing is Completed and that ends on or before the report end is looked up. If it is on or after the report start, the day after it is used; otherwise, including when there is none, the report start date is used.

**Evidence** [consolidated_financial_statement.py L602–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L602-L619) `CurrencyTranslator.get_unclosed_from_date`

---

<a id="e-acc-rpt-core-1-226"></a>

### E-ACC-RPT-CORE-1-226 · Balance sheet: foreign companies

`calculation` · trigger `called-by:CurrencyTranslator.add_profit_and_loss_difference` · applies to Consolidated Financial Statement report · confidence high

A company is foreign when its default currency differs from the currency of any column whose scope includes it.

**Evidence** [consolidated_financial_statement.py L621–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L621-L627) `CurrencyTranslator.get_foreign_companies`

---

<a id="e-acc-rpt-core-1-227"></a>

### E-ACC-RPT-CORE-1-227 · Profit and loss totals for translation

`calculation` · trigger `called-by:CurrencyTranslator.add_profit_and_loss_difference` · applies to GL Entry, Account · confidence high

For a company's unclosed income and expense, non-cancelled ledger entries of its Profit and Loss accounts up to the end date are summed per posting date, keeping entries with reporting currency amounts apart from those without. They are restricted by the from date and the finance book rule, and Period Closing Voucher entries are not excluded. Each total is tagged with the company currency and the Profit and Loss report type.

**Evidence** [consolidated_financial_statement.py L634–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L634-L672) `get_profit_and_loss_totals`

---

<a id="e-acc-rpt-core-1-228"></a>

### E-ACC-RPT-CORE-1-228 · Translation reserve row in equity

`report` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report · confidence high

If any column's translation reserve is non-zero at 3 decimals, a row named Foreign Currency Translation Reserve is inserted in the Equity section directly after the first account of the tree, as its child one level deeper. It carries each column's reserve and opening reserve and then takes part in the roll-up into the parent and the sign adjustment like any account. Otherwise no row is added.

**Evidence** [consolidated_financial_statement.py L675–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L675-L694) `add_translation_reserve_account`

**Tests cited** `TestConsolidatedFinancialStatement.test_balance_sheet_shows_translation_reserve`

---

<a id="e-acc-rpt-core-1-229"></a>

### E-ACC-RPT-CORE-1-229 · Consolidated roll-up into parents

`calculation` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report · confidence high

Accounts are processed from last to first, and every account that has a parent adds each company column value, each column opening balance and the single opening balance into the parent found by the parent's number and name key.

**Edge cases**

- If the recorded parent key matches no listed account, the lookup fails and the report stops with a runtime error; see [E-ACC-RPT-CORE-1-237](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-237) for a case that records a key without the account number.

**Evidence** [consolidated_financial_statement.py L697–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L697-L714) `accumulate_values_into_parents`

---

<a id="e-acc-rpt-core-1-230"></a>

### E-ACC-RPT-CORE-1-230 · Consolidated account tree: loading

`report` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Account · confidence high

All accounts of the root type of every covered company are read, with no filter on disabled accounts and no user permission filter. If there are none, the section is empty. Otherwise parent keys are added and the accounts are merged and ordered into one tree.

**Evidence** [consolidated_financial_statement.py L717–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L717-L727) `get_account_heads`; [consolidated_financial_statement.py L778–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L778-L801) `get_accounts`

---

<a id="e-acc-rpt-core-1-231"></a>

### E-ACC-RPT-CORE-1-231 · Consolidated account keys

`calculation` · trigger `called-by:get_account_heads` · applies to Account · confidence high

Each account gets a key made of number - name, or the name alone, which leaves out the company suffix. Each account with a parent also records the parent's key.

**Evidence** [consolidated_financial_statement.py L730–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L730-L753) `update_parent_account_names`

---

<a id="e-acc-rpt-core-1-232"></a>

### E-ACC-RPT-CORE-1-232 · Consolidated statement: companies and their subtrees

`report` · trigger `called-by:consolidated_financial_statement.execute` · applies to Company · confidence high

The columns are the selected company and every company under it, in tree order. For each of them the list of itself and its descendants is kept for accumulation.

**Evidence** [consolidated_financial_statement.py L756–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L756-L766) `get_companies`; [consolidated_financial_statement.py L769–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L769-L775) `get_subsidiary_companies`

---

<a id="e-acc-rpt-core-1-233"></a>

### E-ACC-RPT-CORE-1-233 · Consolidated row values and signs

`calculation` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report · confidence high

Each account becomes a row named number - name, both translated, carrying the presentation currency filter as its currency. For a credit balance side, each non-zero column value is negated; values are then rounded to 3 decimals. The single opening balance is negated for a credit side, while the per column opening balances are carried over unchanged. A row has a value when some column is at least the zero cutoff of the presentation currency in absolute terms, and its total adds only those columns, subject to the group company total rule [E-ACC-RPT-CORE-1-234](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-234). Each row also carries the translated account record name as `account`, the translated parent account, the indent, the root type and the report start and end dates as `year_start_date` and `year_end_date`; the start date is empty for the Balance Sheet. The sign change for a credit side is written into the account column values themselves, not only into the output row.

**Evidence** [consolidated_financial_statement.py L804–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L804-L846) `prepare_data`; [utils.py L1355–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1355-L1357) `get_zero_cutoff`; [consolidated_financial_statement.py L456–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L456-L462) `get_data`

---

<a id="e-acc-rpt-core-1-234"></a>

### E-ACC-RPT-CORE-1-234 · Consolidated row total when accumulating

`calculation` · trigger `called-by:consolidated statements` · applies to Consolidated Financial Statement report · confidence high

When accumulating into group companies, the total of a row is the selected company's column rounded to 3 decimals, because that column already contains the subsidiaries.

**Evidence** [consolidated_financial_statement.py L849–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L849-L852) `set_group_company_total`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-235"></a>

### E-ACC-RPT-CORE-1-235 · Consolidated ledger reading

`calculation` · trigger `called-by:consolidated_financial_statement.get_data` · applies to GL Entry, Company, Account · confidence high

For the selected company and every company under it, one query reads non-cancelled ledger entries up to the end date on accounts lying within the given root account's tree bounds and of the section's root type, ordered by account and date, with the finance book and date conditions of [E-ACC-RPT-CORE-1-238](/kb/rules/e-acc-rpt-core-1-2/#e-acc-rpt-core-1-238). Each entry is tagged with its company's default currency. It is filed under its account number and name key, after any missing key is added to the account list. No user permission condition is added.

**Porting notes**

- One query per company and root account; no user permission condition is added to these queries.

**Evidence** [consolidated_financial_statement.py L869–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L869-L928) `set_gl_entries_by_account`; [consolidated_financial_statement.py L939–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L939-L948) `set_gl_entries_by_account`

---

<a id="e-acc-rpt-core-1-236"></a>

### E-ACC-RPT-CORE-1-236 · Consolidated closing-rate conversion on load

`calculation` · trigger `called-by:consolidated_financial_statement.set_gl_entries_by_account` · applies to Consolidated Financial Statement report · confidence high

When a presentation currency differs from a company's currency, that company's entries that do not keep their transaction rate are converted as they are loaded: each non-zero debit and credit is divided by the exchange rate from the presentation currency to the company currency as of the end date, and the entry is relabelled with the presentation currency. Entries that keep their transaction rate are left for the translator.

**Refused when**

- No exchange rate is available for the end date.

**Evidence** [consolidated_financial_statement.py L930–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L930-L937) `set_gl_entries_by_account`; [consolidated_financial_statement.py L951–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L951-L956) `convert_closing_rate_entries`; [utils.py L175–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L175-L184) `convert_to_presentation_currency`; [utils.py L107–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L117) `get_rate_as_at`

---

<a id="e-acc-rpt-core-1-237"></a>

### E-ACC-RPT-CORE-1-237 · Consolidated accounts missing from the chart

`calculation` · trigger `called-by:consolidated_financial_statement.set_gl_entries_by_account` · applies to Account · confidence high

A ledger entry whose key is not among the listed accounts adds its account. If the account has a parent, it takes tree bounds one inside the parent's, the parent's root type and report type, the parent's account name as parent key, indent 3 and an empty opening balance map. The account is inserted right after the first listed account with the same parent key, or appended at the end.

**Edge cases**

- The parent key recorded here is the account name without its number, unlike the keys of listed accounts, so a numbered parent is not found by the later roll-up.
- An account without a parent is added without the opening balance map, so an opening entry on it would fail.

**Evidence** [consolidated_financial_statement.py L979–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L979-L1008) `validate_entries`; [consolidated_financial_statement.py L959–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L959-L976) `get_account_details`

**Tests cited** `TestConsolidatedFinancialStatement.test_child_only_account_of_foreign_child_is_converted`

---

<a id="e-acc-rpt-core-1-238"></a>

### E-ACC-RPT-CORE-1-238 · Consolidated ledger conditions

`report` · trigger `called-by:consolidated ledger queries` · applies to GL Entry · confidence high

Consolidated ledger queries exclude Period Closing Voucher entries when closing entries are ignored, and require the posting date to be on or after the from date when one is given. Entries must have a missing or empty finance book, the selected book, or, when `include_default_book_entries` is set, the company's default finance book. Unlike the single company statements, no conflict between the selected and default book is refused here, and no cost center or project filter is applied.

**Evidence** [consolidated_financial_statement.py L1011–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L1011-L1034) `get_additional_conditions`

---

<a id="e-acc-rpt-core-1-239"></a>

### E-ACC-RPT-CORE-1-239 · Consolidated section total row

`report` · trigger `called-by:consolidated_financial_statement.get_data` · applies to Consolidated Financial Statement report · confidence high

The section total row is named Total followed by the root type and balance side, in the report currency. It adds the company columns and totals of the rows that have no parent, and the total cell of each of those rows is then blanked. The total row and a following blank row are appended only when at least one such row existed.

**Evidence** [consolidated_financial_statement.py L1037–1058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L1037-L1058) `add_total_row`

---

<a id="e-acc-rpt-core-1-240"></a>

### E-ACC-RPT-CORE-1-240 · Consolidated tree ordering and depth

`report` · trigger `called-by:get_account_heads` · applies to Account · confidence high

Accounts with the same number and name key are listed once, the first one read winning. The tree is walked depth first from the accounts without a parent, the children of each node sorted and given the level as indent, and accounts at level 10 or deeper are left out. Where account names begin with a number, siblings are ordered by name; otherwise root accounts are ordered with Balance Sheet, Asset, Liability and Income accounts ahead, and other siblings by name.

**Evidence** [consolidated_financial_statement.py L1061–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L1061-L1090) `filter_accounts`; [consolidated_financial_statement.py L1078–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_financial_statement/consolidated_financial_statement.py#L1078-L1086) `filter_accounts.add_to_list`; [financial_statements.py L599–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L599-L620) `sort_accounts`

---

<a id="e-acc-rpt-core-1-241"></a>

### E-ACC-RPT-CORE-1-241 · Consolidated trial balance: execution and filter checks

`validation` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report · confidence high

The report first checks the companies, then applies the normal Trial Balance filter checks, then builds columns and data. A fiscal year is required and must exist. Missing from and to dates default to the fiscal year's start and end, the date range is checked, and a from or to date lying outside the fiscal year is replaced by the year start or year end respectively, with a message to the user.

**Refused when**

- No fiscal year is given.
- The fiscal year does not exist.
- The from and to dates fail the framework's date range check.

**Evidence** [consolidated_trial_balance.py L35–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L35-L46) `execute`; [consolidated_trial_balance.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L49-L51) `validate_filters`; [trial_balance.py L69–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L69-L108) `validate_filters`

**Tests cited** `TestConsolidatedTrialBalance.test_single_company_report`

---

<a id="e-acc-rpt-core-1-242"></a>

### E-ACC-RPT-CORE-1-242 · Consolidated trial balance: company checks

`validation` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report, Company · confidence high

With companies selected, group companies are expanded, and the topmost ancestor of the first company (or that company) defines the allowed tree. Each company must be readable by the user and lie in that tree. The list is then sorted in tree order. With no company nothing is checked.

**Refused when**

- The user may not read one of the companies.
- A company belongs to a different root company tree.

**Evidence** [consolidated_trial_balance.py L54–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L54-L79) `validate_companies`; [account.py L788–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L788-L791) `get_root_company`

**Tests cited** `TestConsolidatedTrialBalance.test_company_needs_read_permission`

---

<a id="e-acc-rpt-core-1-243"></a>

### E-ACC-RPT-CORE-1-243 · Consolidated trial balance: group expansion and order

`report` · trigger `called-by:consolidated_trial_balance.validate_companies` · applies to Company · confidence high

Each selected company stands for itself and its descendants, without duplicates; the final list is ordered by position in the company tree.

**Evidence** [consolidated_trial_balance.py L82–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L82-L90) `expand_group_companies`; [consolidated_trial_balance.py L93–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L93-L97) `sort_companies`

**Tests cited** `TestConsolidatedTrialBalance.test_group_company_includes_its_subsidiaries`

---

<a id="e-acc-rpt-core-1-244"></a>

### E-ACC-RPT-CORE-1-244 · Consolidated trial balance: assembly order

`calculation` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report · confidence high

Without companies the report is empty. Otherwise each company's trial balance is computed and merged. Then net values are applied if `show_net_values` is set, group accounts are removed and the remaining rows set to indent 0 unless `show_group_accounts` is set, and the total row is computed. The total sums every row, or only rows without a parent when group accounts are shown. The translation reserve row is then added, the total row is appended (even when there are no account rows), and finally the presentation currency is applied.

**Evidence** [consolidated_trial_balance.py L100–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L100-L141) `get_data`; [trial_balance.py L458–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L458-L465) `calculate_total_row`; [trial_balance.py L611–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L611-L617) `hide_group_accounts`

---
