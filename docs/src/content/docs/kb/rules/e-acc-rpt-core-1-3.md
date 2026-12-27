---
title: "E-ACC-RPT-CORE-1: rules 245 to 316"
description: "Rule catalogue for Financial statements, ledgers and receivable or payable reports (part 1), part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Financial statements, ledgers and receivable or payable reports (part 1)](/kb/accounting/e-acc-rpt-core-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-core-1-245"></a>

### E-ACC-RPT-CORE-1-245 · Consolidated trial balance: working currency

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

If all companies share one default currency, that currency is used and ledger reporting currency amounts are ignored. As soon as one differs, the `reporting_currency` of the first company is used.

**Evidence** [consolidated_trial_balance.py L325–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L325-L336) `get_reporting_currency`

**Tests cited** `TestConsolidatedTrialBalance.test_child_company_report_with_same_default_currency_as_parent_company`, `TestConsolidatedTrialBalance.test_child_company_with_different_default_currency_from_parent_company`

---

<a id="e-acc-rpt-core-1-246"></a>

### E-ACC-RPT-CORE-1-246 · Consolidated trial balance: closing rate requirement

`validation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

For each company the exchange rate from its default currency to the working currency is read at the to date, or today when the to date is in the future. Without a rate the report is refused, even before looking at whether the company has accounts.

**Refused when**

- No exchange rate from a company currency to the working currency is available for that date.

**Evidence** [consolidated_trial_balance.py L153–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L153-L174) `get_company_wise_tb_data`

---

<a id="e-acc-rpt-core-1-247"></a>

### E-ACC-RPT-CORE-1-247 · Consolidated trial balance: one company

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

For each company the accounts are read in tree order, and a company without accounts contributes nothing. Opening balances are computed with the closing rate. Period ledger entries from the from date to the to date are summed per account, leaving out opening entries, and leaving out period closing entries unless `with_period_closing_entry_for_current_period` is set. Values are calculated, rolled into parents, formatted, and zero rows removed unless `show_zero_values` is set.

**Evidence** [consolidated_trial_balance.py L144–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L144-L219) `get_company_wise_tb_data`

**Tests cited** `TestConsolidatedTrialBalance.test_opening_balance_sheet_amounts_translated_at_closing_rate`

---

<a id="e-acc-rpt-core-1-248"></a>

### E-ACC-RPT-CORE-1-248 · Consolidated trial balance: row values

`calculation` · trigger `called-by:get_company_wise_tb_data` · applies to Consolidated Trial Balance report · confidence high

Each row holds opening, movement and closing debit and credit rounded to 3 decimals, with the account named number - name. It has a value when any of these is at least the zero cutoff of the working currency.

**Evidence** [consolidated_trial_balance.py L222–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L222-L254) `prepare_companywise_tb_data`; [trial_balance.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L33-L40) `<module>`

---

<a id="e-acc-rpt-core-1-249"></a>

### E-ACC-RPT-CORE-1-249 · Consolidated trial balance: merging companies

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

While the merged result is empty, a company's rows are taken as they are. After that, rows are merged by account name (number - name): the six opening, movement and closing amounts are added to every row of that name, which is then marked as having a value. A row with an unknown name is inserted right after the merged row matching the name of its parent in its own company, one level deeper and re-parented to it, or appended at top level with no parent when none is found.

**Evidence** [consolidated_trial_balance.py L315–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L315-L322) `consolidate_trial_balance_data`; [consolidated_trial_balance.py L339–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L339-L369) `consolidate_gle_data`

---

<a id="e-acc-rpt-core-1-250"></a>

### E-ACC-RPT-CORE-1-250 · Consolidated trial balance: net values

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

With net values, each row's opening and closing are each netted to one side. For Asset, Equity and Expense rows the figure is debit minus credit on the debit side; for all other rows it is credit minus debit on the credit side. A negative result moves to the other side as a positive figure, and otherwise the other side is 0. Movement debit and credit are not netted.

**Evidence** [consolidated_trial_balance.py L386–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L386-L388) `prepare_opening_closing_for_ctb`; [trial_balance.py L596–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L596-L608) `prepare_opening_closing`

---

<a id="e-acc-rpt-core-1-251"></a>

### E-ACC-RPT-CORE-1-251 · Consolidated trial balance: translation reserve row

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

Whenever there are account rows, a translation reserve row is added to balance the total row, even when the differences are zero and even when all companies share a currency. A negative opening difference (total opening debit minus opening credit) is shown as opening debit and a positive one as opening credit, and the movement difference is treated the same way. Closing is opening plus movement on each side. The row is marked as an Equity type account, netted when `show_net_values` is set, and added into the total row.

**Conditions**

- There is at least one account row.

**Evidence** [consolidated_trial_balance.py L257–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L257-L292) `calculate_foreign_currency_translation_reserve`; [consolidated_trial_balance.py L124–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L124-L130) `get_data`

---

<a id="e-acc-rpt-core-1-252"></a>

### E-ACC-RPT-CORE-1-252 · Consolidated trial balance: placement of the reserve row

`report` · trigger `called-by:calculate_foreign_currency_translation_reserve` · applies to Consolidated Trial Balance report · confidence high

The reserve row is inserted right after the first row whose root type is Equity, or else the first Liability row, and becomes its child with that row's root type. Its indent is one deeper than that row only when group accounts are shown, and 0 otherwise.

**Edge cases**

- With neither root type the index is minus one, so the last row is taken as parent and the reserve row is inserted at the top.

**Evidence** [consolidated_trial_balance.py L295–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L295-L312) `get_fctr_root_row_index`; [consolidated_trial_balance.py L275–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L275-L279) `calculate_foreign_currency_translation_reserve`

---

<a id="e-acc-rpt-core-1-253"></a>

### E-ACC-RPT-CORE-1-253 · Consolidated trial balance: presentation currency

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

Presentation currency is applied last, only when one is chosen and it differs from the working currency. Every row, including the total, is relabelled with it. When the companies' currencies differ, each non-zero amount is also multiplied by the rate from the working currency to the presentation currency at the to date. When all companies share one currency, the amounts are not multiplied here because the opening and ledger entry loaders have already converted them.

**Refused when**

- No exchange rate from the working currency to the presentation currency is available for the to date.

**Evidence** [consolidated_trial_balance.py L372–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L372-L383) `update_to_presentation_currency`; [trial_balance.py L384–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L384-L385) `get_opening_balance`; [financial_statements.py L686–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L686-L687) `set_gl_entries_by_account`; [utils.py L107–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L117) `get_rate_as_at`

---

<a id="e-acc-rpt-core-1-254"></a>

### E-ACC-RPT-CORE-1-254 · Consolidated trial balance: columns

`report` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report · confidence high

The columns are the account, hidden name, number and currency, then opening, movement and closing debit and credit.

**Evidence** [consolidated_trial_balance.py L391–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L391-L462) `get_columns`

---

<a id="e-acc-rpt-core-1-255"></a>

### E-ACC-RPT-CORE-1-255 · Grouping dimension values

`report` · trigger `called-by:get_dimension_period_list` · applies to Financial statement reports, Accounting Dimension · confidence high

Without `group_by_dimension` there are no dimension values. Otherwise the records of that dimension document type are listed by name: only non-group records when the type is a tree with a group flag, only those of the company when the type has a company field, narrowed to the user's own filter selection for that dimension (given as a list or JSON text, extended with descendants for trees) and to the records the user's permission conditions allow. Disabled records are not removed.

**Edge cases**

- When the list is empty the dimension period list is empty.

**Evidence** [financial_statements.py L31–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L31-L71) `get_dimension_values`; [financial_statements.py L92–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L92-L94) `get_dimension_period_list`; [accounting_dimension.py L426–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L426-L433) `get_dimension_fieldname`

---

<a id="e-acc-rpt-core-1-256"></a>

### E-ACC-RPT-CORE-1-256 · Consolidated trial balance: which rate each amount uses

`calculation` · trigger `called-by:consolidated_trial_balance.get_company_wise_tb_data` · applies to all transactions · confidence high

When the companies do not share one currency, openings and period amounts of Balance Sheet accounts other than equity are the company currency amounts multiplied by the closing rate. Profit and Loss accounts and equity accounts (root type or account type Equity) use the reporting currency amounts stored on the ledger entries. When all companies share one currency, the company currency debit and credit are used unchanged by rate. Each closing debit and credit is opening plus movement, and net values are applied when requested.

**Formula**

translated = amount * closing rate (balance sheet, non equity) else reporting currency amount

**Evidence** [trial_balance.py L228–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L228-L248) `get_rootwise_opening_balances`; [trial_balance.py L255–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L255-L264) `get_equity_accounts`; [trial_balance.py L415–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L415-L434) `calculate_values`; [consolidated_trial_balance.py L181–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L181-L210) `get_company_wise_tb_data`

---

<a id="e-acc-rpt-core-1-257"></a>

### E-ACC-RPT-CORE-1-257 · Opening balances of accounts

`calculation` · trigger `called-by:balance sheet data building` · applies to Balance Sheet report · confidence high

When the report is not grouped by dimension, every ledger entry read that is posted before the first period's year start date (`year_start_date`, the start of the report span) adds debit minus credit to the account's opening balance. The balances are then added into parent accounts from the bottom up. In the report rows the sign is reversed for credit balance sections. Grouped by dimension, no opening balance is collected.

**Evidence** [financial_statements.py L451–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L451-L453) `calculate_values`; [financial_statements.py L465–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L465-L467) `accumulate_values_into_parents`; [financial_statements.py L490–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L490-L490) `prepare_data`

---

<a id="e-acc-rpt-core-1-258"></a>

### E-ACC-RPT-CORE-1-258 · Dimension by period columns

`calculation` · trigger `called-by:build_period_list` · applies to Financial statement reports · confidence high

With no dimension field or no dimension values the period list is empty, and likewise when the time periods are empty. Otherwise each dimension value is crossed, in value order, with every time period built from the report filters, including `accumulated_values` as filtered. The key is the scrubbed value joined to the period key, with the count of keys so far appended on a collision. The label is the value and the period label, and each cell records the dimension field, the value and the original period key.

**Evidence** [financial_statements.py L92–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L92-L139) `get_dimension_period_list`

---

<a id="e-acc-rpt-core-1-259"></a>

### E-ACC-RPT-CORE-1-259 · Choosing the period list

`report` · trigger `called-by:Balance Sheet, Profit and Loss Statement (ledger and snapshot paths) and Cash Flow` · applies to Financial statement reports · confidence high

The period list is built as a dimension by period grid when `group_by_dimension` is set and no `report_template` is chosen. Otherwise plain time periods are built from the fiscal years or entered dates and periodicity, with the caller's accumulation and fiscal year split options. The Cash Flow passes both options; the Balance Sheet and the Profit and Loss Statement pass neither.

**Evidence** [financial_statements.py L142–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L142-L164) `build_period_list`; [cash_flow.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L41-L41) `execute`; [balance_sheet.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L37-L37) `execute`; [profit_and_loss_statement.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L37-L37) `execute`

---

<a id="e-acc-rpt-core-1-260"></a>

### E-ACC-RPT-CORE-1-260 · Detecting a dimension grouped period list

`report` · trigger `called-by:financial statement helpers` · applies to Financial statement reports · confidence high

A list counts as dimension grouped when it is a non-empty list whose first period names a dimension field.

**Evidence** [financial_statements.py L171–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L171-L174) `is_dimension_grouped`

---

<a id="e-acc-rpt-core-1-261"></a>

### E-ACC-RPT-CORE-1-261 · Periods summed into totals

`calculation` · trigger `called-by:financial statement helpers` · applies to Financial statement reports · confidence high

With no periods there are no total keys. In consolidated use every entry of the given list is a key. For a dimension grouped accumulated report the last period key of each dimension value is used; for any other accumulated report only the last period; otherwise every period.

**Evidence** [financial_statements.py L192–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L192-L206) `get_period_keys_for_total`

---

<a id="e-acc-rpt-core-1-262"></a>

### E-ACC-RPT-CORE-1-262 · Report date span for periods

`calculation` · trigger `called-by:get_period_list (financial statements, financial ratios, report templates, fixed asset register, gross and net profit, deferred revenue and other period reports) and the vehicle expenses report of the hrms application` · applies to Financial statement reports · confidence high

The report span comes from the fiscal years when `filter_based_on` is Fiscal Year: the fiscal year data is read and validated and gives the start and end. Any other value uses the entered period start and end dates, which must both exist and be in order.

**Evidence** [financial_statements.py L228–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L228-L236) `get_period_list`

---

<a id="e-acc-rpt-core-1-263"></a>

### E-ACC-RPT-CORE-1-263 · Fiscal year span

`calculation` · trigger `called-by:get_period_list and the consolidated financial statement` · applies to Fiscal Year · confidence high

The fiscal year data is the earliest start date and the latest end date among fiscal years that start on or after the start of the from fiscal year and end on or before the end of the to fiscal year. When no year qualifies, the values are empty.

**Evidence** [financial_statements.py L304–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L304-L318) `get_fiscal_year_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-264"></a>

### E-ACC-RPT-CORE-1-264 · Fiscal year span validation

`validation` · trigger `called-by:get_period_list and the fixed asset register` · applies to Fiscal Year · confidence high

The span must have a start and an end date and must not end before it starts.

**Refused when**

- The span has no start date or no end date; the user is told the start year and end year are mandatory.
- The end date is before the start date; the user is told the end year cannot be before the start year.

**Evidence** [financial_statements.py L321–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L321-L326) `validate_fiscal_year`

---

<a id="e-acc-rpt-core-1-265"></a>

### E-ACC-RPT-CORE-1-265 · Date range must be complete and ordered

`validation` · trigger `called-by:get_period_list; called-by:consolidated_financial_statement.execute` · applies to Financial statement reports · confidence high

A date range needs both a from date and a to date. They are then passed to the date order check, which refuses a from date later than the to date.

**Refused when**

- The from date or the to date is missing.
- The from date is after the to date.

**Evidence** [financial_statements.py L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L329-L333) `validate_dates`; [utils.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L42-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-1-266"></a>

### E-ACC-RPT-CORE-1-266 · Cutting the span into periods

`calculation` · trigger `called-by:get_period_list` · applies to Financial statement reports · confidence high

Periods are 12, 6, 3 or 1 months long for Yearly, Half-Yearly, Quarterly or Monthly, and are cut from the span start while the start is not after the span end. Each period ends the day before start plus that step, except that the first period of a monthly date range ends at the end of its start month; an end past the span end is clipped to it. Unless fiscal years are ignored, each period records its fiscal years, and with the split option its end is also limited to the fiscal year end. The next period starts the day after.

**Refused when**

- A period start or end date that lies in no active fiscal year is refused by the fiscal year lookup, unless fiscal years are ignored.

**Evidence** [financial_statements.py L236–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L236-L269) `get_period_list`; [utils.py L133–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L133-L143) `get_fiscal_years`

---

<a id="e-acc-rpt-core-1-267"></a>

### E-ACC-RPT-CORE-1-267 · Period keys and labels

`naming` · trigger `called-by:get_period_list` · applies to Financial statement reports · confidence high

The period key is the short month and year of the end date in lower case, with the day appended when that key repeats, and spaces and hyphens replaced by underscores. Non-accumulated monthly periods are labelled with month and year; other non-accumulated periods by their own from and to dates. Accumulated periods are labelled from the later of their fiscal year start and the span start when resetting at fiscal year change, or else from the first period, up to the period end. Every period also carries the span start and end as `year_start_date` and `year_end_date`.

**Evidence** [financial_statements.py L271–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L271-L301) `get_period_list`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-268"></a>

### E-ACC-RPT-CORE-1-268 · Month count and range label

`naming` · trigger `called-by:get_period_list (labels); the month count helper has no caller found in the application` · applies to Financial statement reports · confidence high

A Yearly label is the calendar year, or two years joined by a hyphen when the two dates fall in different years. Other labels join the short month and two digit year of both dates with a hyphen. A separate helper counts the calendar months between two dates, both months included.

**Evidence** [financial_statements.py L341–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L341-L350) `get_label`; [financial_statements.py L336–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L336-L338) `get_months`

---

<a id="e-acc-rpt-core-1-269"></a>

### E-ACC-RPT-CORE-1-269 · Section data for a root type

`calculation` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Cash Flow` · applies to Financial statement reports · confidence high

A company with no accounts of the root type yields nothing. Otherwise the account tree is built and ledger entries are read once for each parentless account of that root type, up to the last period end; the reading starts at the first period's year start when only the current fiscal year is wanted and otherwise has no from date. Entries are placed into periods using the function's accumulation argument, rolled into parents and formatted using the accumulation value of the filters. Zero rows are removed unless `show_zero_values` is set, and a total row is added when rows remain and totals are requested.

**Edge cases**

- The accumulation choice passed to the row formatting comes from the filters, not from the function argument.

**Porting notes**

- The query for parentless accounts is not limited to the company; each result is read with the company filter.

**Evidence** [financial_statements.py L353–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L353-L412) `get_data`

---

<a id="e-acc-rpt-core-1-270"></a>

### E-ACC-RPT-CORE-1-270 · Currency of financial statements

`defaulting` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Cash Flow` · applies to Financial statement reports · confidence high

The presentation currency filter is used when set, otherwise the company default currency.

**Evidence** [financial_statements.py L415–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L415-L419) `get_appropriate_currency`

---

<a id="e-acc-rpt-core-1-271"></a>

### E-ACC-RPT-CORE-1-271 · Adding ledger entries into periods

`calculation` · trigger `called-by:get_data` · applies to Financial statement reports, GL Entry · confidence high

Each ledger entry adds debit minus credit to a period when it is posted on or before the period end, and either values are accumulated or it is posted on or after the period start. When values are accumulated and reset by fiscal year, the entry's fiscal year must also equal the fiscal year of the period end. In a dimension grouped list the entry's dimension value must equal the period's. Missing amounts count as 0.

**Edge cases**

- Entries taken from account closing balances carry no fiscal year in the ledger query, so they are left out of an accumulated report that resets by fiscal year.

**Formula**

value = sum(debit) - sum(credit)

**Evidence** [financial_statements.py L429–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L429-L449) `calculate_values`; [financial_statements.py L743–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L743-L753) `get_accounting_entries`

---

<a id="e-acc-rpt-core-1-272"></a>

### E-ACC-RPT-CORE-1-272 · Entry for an unknown account

`validation` · trigger `called-by:get_data` · applies to Account · confidence high

A ledger entry whose account is not in the loaded account list stops the report.

**Refused when**

- Account information for a ledger entry cannot be found.

**Evidence** [financial_statements.py L431–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L431-L439) `calculate_values`

---

<a id="e-acc-rpt-core-1-273"></a>

### E-ACC-RPT-CORE-1-273 · Rolling account values into parents

`calculation` · trigger `called-by:get_data` · applies to Account · confidence high

Processing from the last account to the first, each account adds its period values and opening balance into its parent.

**Evidence** [financial_statements.py L456–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L456-L467) `accumulate_values_into_parents`

---

<a id="e-acc-rpt-core-1-274"></a>

### E-ACC-RPT-CORE-1-274 · Row formatting and signs

`calculation` · trigger `called-by:get_data` · applies to Financial statement reports · confidence high

Each account becomes a row with the translated account and parent names (blank parent when none), indent, the first period's year start and last period's year end, currency, gross profit flag, account type, group flag and a number - name label. For a credit balance section the non-zero period values and the opening balance are negated. Period values are rounded to 3 decimals, the row has a value if any period reaches the currency's zero cutoff in absolute terms, and the total is the sum over the total keys rounded to 3 decimals.

**Evidence** [financial_statements.py L470–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L470-L513) `prepare_data`; [utils.py L1355–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1355-L1357) `get_zero_cutoff`

---

<a id="e-acc-rpt-core-1-275"></a>

### E-ACC-RPT-CORE-1-275 · Hiding zero rows while keeping ancestors

`report` · trigger `called-by:financial statement sections` · applies to Account · confidence high

A row is kept if zero values are shown or it has a value, and then all its ancestor accounts are kept too; the original order is preserved.

**Evidence** [financial_statements.py L524–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L524-L536) `filter_out_zero_value_rows`; [financial_statements.py L517–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L517-L522) `filter_out_zero_value_rows.get_all_parents`

---

<a id="e-acc-rpt-core-1-276"></a>

### E-ACC-RPT-CORE-1-276 · Section total row

`report` · trigger `called-by:get_data, the snapshot data path of Balance Sheet and Profit and Loss Statement, and the consolidated statement's own variant is separate` · applies to Financial statement reports · confidence high

The total row sums the period values, total and opening balance of the rows without a parent account, is named Total followed by the root type and side, and carries the given currency. It is appended, followed by a blank row, only when at least one such row exists. The root rows keep their own totals.

**Evidence** [financial_statements.py L539–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L539-L561) `add_total_row`; [financial_statements.py L409–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L409-L410) `get_data`

---

<a id="e-acc-rpt-core-1-277"></a>

### E-ACC-RPT-CORE-1-277 · Account tree of a company

`report` · trigger `called-by:get_data` · applies to Account · confidence high

Accounts of the company and root type are read in tree order and arranged depth first, children sorted, with indent equal to the level and nothing at level 20 or deeper.

**Evidence** [financial_statements.py L564–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L564-L572) `get_accounts`; [financial_statements.py L575–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L575-L596) `filter_accounts`; [financial_statements.py L584–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L584-L592) `filter_accounts.add_to_list`

---

<a id="e-acc-rpt-core-1-278"></a>

### E-ACC-RPT-CORE-1-278 · Sorting sibling accounts

`report` · trigger `called-by:filter_accounts` · applies to Account · confidence high

Sibling accounts are compared by a sort key which is by default the account record name (`name`, the record ID), not the descriptive account title; the account tree view passes `value` as the key instead. When the first word of the first account's key in a comparison is all digits, as on a numbered chart whose record names begin with the number, the two keys are compared as text. Otherwise, among root accounts, the first account goes ahead when it is a Balance Sheet account and the other is not, when it is Asset and the other is not, when it is Liability against Equity, or Income against Expense; in every other case it goes after. Non-root siblings are compared by the key as text.

**Edge cases**

- Numbers are compared as text, not by numeric value.
- The root comparison never reports equality.

**Evidence** [financial_statements.py L599–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L599-L620) `sort_accounts`; [financial_statements.py L602–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L602-L618) `sort_accounts.compare_accounts`; [utils.py L1514–1515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1514-L1515) `get_children`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-acc-rpt-core-1-279"></a>

### E-ACC-RPT-CORE-1-279 · Ledger reading with the last closing balance

`calculation` · trigger `called-by:get_data; called-by:Consolidated Trial Balance` · applies to Financial statement reports, GL Entry, Account Closing Balance, Period Closing Voucher · confidence high

When no from date is given, the company's latest submitted Period Closing Voucher ending before the period start date supplies Account Closing Balance entries, and ledger reading then starts the day after it and ignores opening entries. This is skipped when `ignore_account_closing_balance` is set or the user has GL Entry restrictions. The ledger entries are then read, converted to the presentation currency when one is chosen and reporting currency amounts are ignored, and grouped into lists by account.

**Settings**

- Accounts Settings `ignore_account_closing_balance`

**Evidence** [financial_statements.py L623–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L623-L692) `set_gl_entries_by_account`

---

<a id="e-acc-rpt-core-1-280"></a>

### E-ACC-RPT-CORE-1-280 · Ledger query: columns and base conditions

`report` · trigger `called-by:set_gl_entries_by_account` · applies to GL Entry, Account Closing Balance · confidence high

The query selects account, debit, credit, account currency amounts and account currency for the company of the filters, summing them when grouping by account. It adds the dimension field when grouping by dimension on a table that has it, and reporting currency amounts when wanted. Ledger entries must be not cancelled and posted up to the to date, and also not opening entries when opening entries are to be ignored and the opening check is not switched off. Closing balance rows are those of the given voucher, dated by their closing date.

**Settings**

- Accounts Settings `ignore_is_opening_check_for_reporting`: when set, opening entries are not filtered out.

**Evidence** [financial_statements.py L709–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L709-L753) `get_accounting_entries`

---

<a id="e-acc-rpt-core-1-281"></a>

### E-ACC-RPT-CORE-1-281 · Ledger query: account and permission conditions

`permission` · trigger `called-by:set_gl_entries_by_account` · applies to GL Entry, Account · confidence high

The shared conditions are applied, then an account condition when tree bounds or a root type are given, grouping if requested, and the user's permission conditions on the queried document type.

**Evidence** [financial_statements.py L755–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L755-L769) `get_accounting_entries`

---

<a id="e-acc-rpt-core-1-282"></a>

### E-ACC-RPT-CORE-1-282 · Account condition of the ledger query

`report` · trigger `called-by:get_accounting_entries` · applies to Account · confidence high

Only ledger accounts qualify, within the given tree bounds when both are present and of the root type when given.

**Evidence** [financial_statements.py L772–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L772-L783) `get_account_filter_query`

---

<a id="e-acc-rpt-core-1-283"></a>

### E-ACC-RPT-CORE-1-283 · Shared closing, date, project and cost center conditions

`report` · trigger `called-by:get_accounting_entries` · applies to GL Entry, Account Closing Balance · confidence high

Ignoring closing entries excludes Period Closing Voucher rows, or closing balance rows flagged as such. A from date limits ledger rows only. A project filter, possibly given as JSON, and a cost center filter including children are applied and written back into the filters.

**Evidence** [financial_statements.py L786–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L786-L808) `apply_additional_conditions`

---

<a id="e-acc-rpt-core-1-284"></a>

### E-ACC-RPT-CORE-1-284 · Shared finance book and dimension conditions

`validation` · trigger `called-by:get_accounting_entries` · applies to GL Entry, Finance Book · confidence high

With default book entries included, rows of the chosen book, the company default book or no book are taken; otherwise the chosen book or no book. Each filled dimension filter must match, tree values with descendants. For a tree dimension, the list expanded with its descendants is also written back into the filters.

**Refused when**

- Default book entries are included and a different finance book from the company default is chosen.

**Evidence** [financial_statements.py L810–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L810-L836) `apply_additional_conditions`

---

<a id="e-acc-rpt-core-1-285"></a>

### E-ACC-RPT-CORE-1-285 · Cost center filter expansion

`validation` · trigger `called-by:financial statement and ledger reports` · applies to Cost Center · confidence high

A comma separated text or a list of cost centers is expanded to every named cost center and its descendants, without duplicates.

**Refused when**

- A named cost center does not exist.

**Evidence** [financial_statements.py L841–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L841-L854) `get_cost_centers_with_children`

---

<a id="e-acc-rpt-core-1-286"></a>

### E-ACC-RPT-CORE-1-286 · Statement columns

`report` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Cash Flow` · applies to Financial statement reports · confidence high

The columns are the account column (field and label Section for cash flow), a hidden account name and number except for cash flow, a hidden currency when a company is given, and one currency column per period, which for a dimension period records the dimension value and marks the first column of each value. A Total column is added outside the Growth and Margin views when the list is dimension grouped, or when periodicity is not Yearly and values are not accumulated.

**Evidence** [financial_statements.py L857–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L857-L940) `get_columns`

---

<a id="e-acc-rpt-core-1-287"></a>

### E-ACC-RPT-CORE-1-287 · Periods of one company in consolidated summaries

`report` · trigger `called-by:cash flow total rows and the summary cards of Balance Sheet and Profit and Loss Statement, when accumulated in group company` · applies to Financial statement reports · confidence high

Only entries of the list equal to the company of the filters are kept. It is used where the list holds company names and group accumulation is on.

**Evidence** [financial_statements.py L943–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L943-L949) `get_filtered_list_for_consolidated_report`; [cash_flow.py L392–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L392-L393) `add_total_row_account`

---

<a id="e-acc-rpt-core-1-288"></a>

### E-ACC-RPT-CORE-1-288 · Growth view

`calculation` · trigger `called-by:Balance Sheet, Profit and Loss Statement` · applies to Financial statement reports · confidence high

In the Growth view, from the second column on, each value becomes the change against the previous column in percent, computed from the original figures and rounded to 2 decimals. It is 100 when the previous value is 0 and the current one positive, the relative change when the previous value is positive, and 0 otherwise. A missing current value stays empty, blank rows are skipped, and columns of different dimension values are not compared.

**Conditions**

- `selected_view` is Growth.

**Edge cases**

- A negative previous value gives 0.
- The first period keeps its amount.
- A present current value with a missing previous value is not handled and fails.

**Formula**

growth = (current - previous) / previous * 100

**Evidence** [financial_statements.py L952–982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L952-L982) `compute_growth_view_data`; [profit_and_loss_statement.py L94–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L94-L95) `execute`; [balance_sheet.py L116–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L116-L117) `execute`

---

<a id="e-acc-rpt-core-1-289"></a>

### E-ACC-RPT-CORE-1-289 · Margin view

`calculation` · trigger `called-by:Profit and Loss Statement` · applies to Profit and Loss Statement report · confidence high

In the Margin view of the Profit and Loss Statement every row's period value is expressed as a percentage of the income total row and rounded to 2 decimals. A missing base or value gives an empty cell; a zero base gives 0 for a zero value and empty otherwise. Without columns or a base row, for example with no income, nothing changes.

**Conditions**

- `selected_view` is Margin.

**Formula**

margin = value / base * 100

**Evidence** [financial_statements.py L985–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L985-L1018) `compute_margin_view_data`; [profit_and_loss_statement.py L97–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L97-L98) `execute`

---

<a id="e-acc-rpt-core-1-290"></a>

### E-ACC-RPT-CORE-1-290 · Mandatory date range check

`validation` · trigger `called-by:Tax Withholding Details, COGS by Item Group and Batch-Wise Balance History reports` · applies to Reports with a date range · confidence high

The from and to filters, by default `from_date` and `to_date`, must both be present and are then checked for order.

**Refused when**

- Either date is missing.
- The from date is after the to date.

**Evidence** [utils.py L23–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L23-L32) `validate_mandatory_date_range`; [utils.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L42-L43) `validate_date_range`; [tax_withholding_details.py L30–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tax_withholding_details/tax_withholding_details.py#L30-L30) `TaxWithholdingDetailsReport.validate_filters`

---

<a id="e-acc-rpt-core-1-291"></a>

### E-ACC-RPT-CORE-1-291 · Date order check

`validation` · trigger `called-by:report filter validation` · applies to Reports with a date range · confidence high

With no filters nothing is checked. When both dates are present and the from date is later than the to date the report is refused.

**Refused when**

- The from date is after the to date.

**Evidence** [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-1-292"></a>

### E-ACC-RPT-CORE-1-292 · Report currency context

`defaulting` · trigger `called-by:report currency conversion` · applies to Financial and ledger reports · confidence high

The company is the filter company, or else the default company, and the company currency is its currency. The presentation currency is the filter value or else the company currency. The report date is `to_date`, else `period_end_date`, else the end date of the `to_fiscal_year` formatted as day-month-year.

**Evidence** [utils.py L60–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L60-L79) `get_currency`; [utils.py L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L191-L197) `get_appropriate_company`; [fiscal_year.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L154-L157) `get_from_and_to_date`

---

<a id="e-acc-rpt-core-1-293"></a>

### E-ACC-RPT-CORE-1-293 · Converting an amount by exchange rate

`calculation` · trigger `called-by:report currency conversion` · applies to Currency Exchange · confidence high

A value is converted by dividing it by the exchange rate from the source currency to the target currency on the given date.

**Formula**

converted = value / rate(from, to, date)

**Evidence** [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`

---

<a id="e-acc-rpt-core-1-294"></a>

### E-ACC-RPT-CORE-1-294 · Exchange rate lookup and process-wide cache

`calculation` · trigger `called-by:report currency conversion` · applies to Currency Exchange · confidence high

Equal currencies give a rate of 1 without any lookup. Otherwise the rate is taken from a module level cache keyed by the two currencies and the date, and fetched with the standard exchange rate service when absent or zero. A fetched rate is stored for all later calls in the same process and is never cleared here; a missing rate raises the error of [E-ACC-RPT-CORE-1-295](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-295) and is not stored.

**Edge cases**

- The memo is held in the process and is not cleared by the lookup, and its key holds no site or company.

**Porting notes**

- The cache key holds no site or company; scope any rate cache to a request or tenant.
- Decide whether a corrected rate must take effect without a restart.

**Evidence** [utils.py L107–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L117) `get_rate_as_at`; [utils.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L20-L20) `<module>`

---

<a id="e-acc-rpt-core-1-295"></a>

### E-ACC-RPT-CORE-1-295 · Missing exchange rate stops the report

`validation` · trigger `called-by:get_rate_as_at` · applies to Currency Exchange · confidence high

When no rate is found the report is refused with a message naming both currencies and the date and linking to Currency Exchange.

**Refused when**

- No exchange rate from one currency to the other on the date.

**Evidence** [utils.py L112–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L112-L115) `get_rate_as_at`; [utils.py L121–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L121-L131) `throw_missing_exchange_rate`

---

<a id="e-acc-rpt-core-1-296"></a>

### E-ACC-RPT-CORE-1-296 · Presentation currency conversion of ledger amounts

`calculation` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Trial Balance, General Ledger, financial statements` · applies to GL Entry · confidence high

For each entry, debit and credit are each divided by the exchange rate from the presentation currency to the company currency at the single report date, not at the posting date. The converted value replaces debit or credit only when the original is non-zero. The entries are returned in their original order. An exception that keeps the account currency amounts without any conversion is stated in [E-ACC-RPT-CORE-1-297](/kb/rules/e-acc-rpt-core-1-3/#e-acc-rpt-core-1-297).

**Refused when**

- No exchange rate for the report date is available; the conversion is attempted even for zero amounts.

**Evidence** [utils.py L146–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L146-L188) `convert_to_presentation_currency`; [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`; [utils.py L112–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L112-L115) `get_rate_as_at`

---

<a id="e-acc-rpt-core-1-297"></a>

### E-ACC-RPT-CORE-1-297 · Using account currency amounts in place of conversion

`calculation` · trigger `called-by:General Ledger` · applies to GL Entry, Account · confidence high

When the caller sets `use_account_currency`, all entries are on accounts of one currency equal to the presentation currency and `show_amount_in_company_currency` is off, debit and credit are taken from the account currency amounts. This is not done when the account filter is exactly the company `exchange_gain_loss_account`.

**Evidence** [utils.py L150–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L150-L174) `convert_to_presentation_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-298"></a>

### E-ACC-RPT-CORE-1-298 · Item gross margin of an invoice

`report` · trigger `manual:no caller found in the repository` · applies to Sales Invoice, Item · confidence high

Missing invoice and item arguments are read from the request, and the company from the invoice. The gross profit generator is run grouped by invoice; the sum of gross profit is returned, or the grouped rows when item data is requested.

**Open questions**

- No caller of this function was found.

**Evidence** [utils.py L203–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L203-L219) `get_invoiced_item_gross_margin`

---

<a id="e-acc-rpt-core-1-299"></a>

### E-ACC-RPT-CORE-1-299 · Extra register columns

`report` · trigger `called-by:Sales Register, Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Without extra columns the query column list is an empty string. Otherwise each column is its field name, prefixed with its table when the column names a document type. A second helper copies the extra column values from a row into the output, giving nothing without columns.

**Evidence** [utils.py L223–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L223-L235) `get_query_columns`; [utils.py L239–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L239-L248) `get_values_for_columns`; [sales_register.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L41-L41) `_execute`; [purchase_register.py L91–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L91-L91) `_execute`

---

<a id="e-acc-rpt-core-1-300"></a>

### E-ACC-RPT-CORE-1-300 · Party details for registers

`report` · trigger `called-by:Sales Register, Purchase Register` · applies to Customer, Supplier · confidence high

For the parties on the report the tax id is read, plus the supplier group for suppliers or the customer group and territory for others.

**Evidence** [utils.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L252-L263) `get_party_details`; [sales_register.py L63–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L63-L64) `_execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-301"></a>

### E-ACC-RPT-CORE-1-301 · Tax account columns of invoices

`report` · trigger `called-by:Sales Register, Purchase Register` · applies to Sales Taxes and Charges, Purchase Taxes and Charges, Advance Taxes and Charges · confidence high

The distinct non-empty tax account heads of submitted tax rows of the listed invoices are read in order. Purchase taxes count only the Total and Valuation and Total categories, sales taxes all rows, and other tax tables only charges On Paid Amount or Actual.

**Evidence** [utils.py L267–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L267-L286) `get_taxes_query`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-rpt-core-1-302"></a>

### E-ACC-RPT-CORE-1-302 · Journal entries shown as payments

`report` · trigger `called-by:Sales Register and Purchase Register payment listing` · applies to Journal Entry · confidence high

When a register lists payments, submitted Journal Entry account rows whose party is the chosen party and whose account is one of the party accounts are returned as lines with the row's debit, credit and project and the journal's total as the net and grand total, after the common conditions, newest first by posting date and name.

**Conditions**

- `include_payments` is set in the register.
- A customer or supplier is selected, otherwise the register refuses.

**Edge cases**

- Each matching account row is one line and repeats the journal total.

**Evidence** [utils.py L289–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L289-L325) `get_journal_entries`; [sales_register.py L540–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L540-L550) `get_payments`; [purchase_register.py L520–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L520-L530) `get_payments`; [sales_register.py L38–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L38-L43) `_execute`

---

<a id="e-acc-rpt-core-1-303"></a>

### E-ACC-RPT-CORE-1-303 · Payment entries shown as payments

`report` · trigger `called-by:Sales Register and Purchase Register payment listing` · applies to Payment Entry · confidence high

Submitted Payment Entries of the chosen party whose `paid_from` or `paid_to` is a party account are listed newest first after the common conditions. The account shown is `paid_from` when it is a party account and `paid_to` otherwise. The net total is the paid amount and the grand total the paid amount after tax, before deductions are added.

**Evidence** [utils.py L328–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L328-L358) `get_payment_entries`; [sales_register.py L540–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L540-L549) `get_payments`; [purchase_register.py L520–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L520-L529) `get_payments`

---

<a id="e-acc-rpt-core-1-304"></a>

### E-ACC-RPT-CORE-1-304 · Payment grand total includes deductions

`calculation` · trigger `called-by:get_payment_entries` · applies to Payment Entry, Payment Entry Deduction · confidence high

For the listed payments, deduction amounts that are not exchange gain or loss are summed per payment and divided by the source exchange rate for receipts or the target exchange rate otherwise, a missing or zero rate counting as 1. The result is added to the grand total (paid amount after tax). The net total is not changed, and nothing is done when no payment is listed.

**Formula**

grand total = paid amount after tax + deductions / exchange rate

**Evidence** [utils.py L360–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L360-L375) `get_payment_entries`

---

<a id="e-acc-rpt-core-1-305"></a>

### E-ACC-RPT-CORE-1-305 · Payment debit and credit from the ledger

`calculation` · trigger `called-by:get_payment_entries` · applies to Payment Entry, GL Entry · confidence high

Each payment's debit and credit are the sums of its non-cancelled ledger entries on the party and party accounts, in company currency; a payment without such entries shows 0.

**Evidence** [utils.py L382–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L382-L399) `set_party_ledger_amounts`

---

<a id="e-acc-rpt-core-1-306"></a>

### E-ACC-RPT-CORE-1-306 · Common register conditions

`report` · trigger `called-by:register queries` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry · confidence high

Company, from date and to date filters, when given, limit the parent document's company and posting date. When listing payments, a cost center filter, including all descendants, applies to the journal account row for journal entries and to the parent document otherwise. Accounting dimension filters apply to every document type except Journal Entry, tree values being extended with their descendants.

**Evidence** [utils.py L409–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L409-L424) `apply_common_conditions`; [utils.py L452–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L452-L455) `apply_common_conditions`; [utils.py L458–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L458-L460) `get_with_descendants`; [utils.py L485–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L485-L496) `filter_invoices_based_on_dimensions`

---

<a id="e-acc-rpt-core-1-307"></a>

### E-ACC-RPT-CORE-1-307 · Item level register conditions

`report` · trigger `called-by:register invoice queries` · applies to Sales Invoice, Purchase Invoice · confidence high

When listing invoices, cost center, warehouse and item group filters, each including descendants, and an exact brand filter apply to the item rows. When any of them is used, the item table is joined, limited to rows of that document type, and duplicate results are removed.

**Evidence** [utils.py L425–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L425-L450) `apply_common_conditions`

---

<a id="e-acc-rpt-core-1-308"></a>

### E-ACC-RPT-CORE-1-308 · Tree filters include descendants

`report` · trigger `called-by:apply_common_conditions` · applies to Cost Center, Warehouse, Item Group · confidence high

A tree filter stands for the node and every node under it, read without permission limits.

**Evidence** [utils.py L458–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L458-L460) `get_with_descendants`

---

<a id="e-acc-rpt-core-1-309"></a>

### E-ACC-RPT-CORE-1-309 · Advance tax totals per document and account head

`calculation` · trigger `called-by:Sales Register, Purchase Register` · applies to Advance Taxes and Charges, Payment Entry, Sales Invoice, Purchase Invoice · confidence high

For the documents listed in the register (matched by name against the `parent` of each row), the system reads the Advance Taxes and Charges rows whose `charge_type` is On Paid Amount or Actual and whose company-currency amount `base_tax_amount` is not zero. It sums `base_tax_amount` separately for each combination of parent, `account_head` and `add_deduct_tax`. The sum is returned as `tax_amount`: unchanged when `add_deduct_tax` is Add, and multiplied by -1 otherwise. No rounding is applied here and the query has no ordering.

**Conditions**

- The caller passes the register document list and uses the names in it.

**Steps**

1. Keep rows whose parent is one of the listed names, whose charge type is On Paid Amount or Actual and whose base amount differs from zero.
2. Group by parent, account head and add-or-deduct flag.
3. Sum the base amount of each group and negate the sum unless the flag is Add.

**Edge cases**

- Rows of the On Previous Row Amount and On Previous Row Total charge types are never counted, because only On Paid Amount and Actual are selected.
- The query has no condition on document status or parent type of the rows; only the parent name is matched.
- One parent and account head can yield two result rows, one for the Add group and one for the other group.

**Formula**

tax_amount = sum(base_tax_amount) when add_deduct_tax = Add, else -sum(base_tax_amount)

**Evidence** [utils.py L463–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L463-L482) `get_advance_taxes_and_charges`; [advance_taxes_and_charges.json L35–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/advance_taxes_and_charges/advance_taxes_and_charges.json#L35-L45) `<module>`

---

<a id="e-acc-rpt-core-1-310"></a>

### E-ACC-RPT-CORE-1-310 · Merging advance tax totals into the register columns

`calculation` · trigger `report:Sales Register; report:Purchase Register, when include_payments is set` · applies to Payment Entry, Sales Invoice, Purchase Invoice · confidence high

When payments are included, the Sales Register and Purchase Register append the advance tax totals to the invoice tax totals and process both lists alike. A total whose `account_head` is also an income account column (sales) or expense account column (purchase) is added to that document's income or expense amount. Any other total is assigned, after conversion with `flt`, as the document's amount for that tax account. Because it is assigned and not added, when one payment has both an Add group and a deduct group for the same account head, only the group processed last is shown.

**Conditions**

- `include_payments` is set.

**Edge cases**

- A payment document has no entry in the income or expense map, which is built from invoice item rows. If its advance tax account head is also one of the income accounts (sales) or expense accounts (purchase), the lookup by parent fails and the report errors.

**Porting notes**

- The order of the two groups is not fixed by the query, so the surviving value is database dependent. A port should decide whether to net the two groups.

**Evidence** [sales_register.py L587–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L587-L612) `get_invoice_tax_map`; [purchase_register.py L571–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L571-L600) `get_invoice_tax_map`; [sales_register.py L553–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L553-L564) `get_invoice_income_map`; [purchase_register.py L532–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L532-L548) `get_invoice_expense_map`; [utils.py L469–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L469-L481) `get_advance_taxes_and_charges`

---

<a id="e-acc-rpt-core-1-311"></a>

### E-ACC-RPT-CORE-1-311 · Accounting dimension filters on registers

`report` · trigger `called-by:apply_common_conditions, for the Sales Invoice and Purchase Invoice queries of the Sales Register and Purchase Register and for the Payment Entry query of their ledger view` · applies to Accounting Dimension · confidence high

The system takes every enabled Accounting Dimension (`disabled` is 0). For each one whose `fieldname` has a non-empty value in the report filters, the query is restricted to parent documents whose field of that name is one of the chosen values. When the dimension's `document_type` is a tree (`is_tree`), each chosen value is first replaced by itself and all nodes under it, and this expanded list is written back into the filters. Several filled dimensions must all match; an empty dimension filter adds no restriction.

**Conditions**

- At least one enabled Accounting Dimension exists.
- The dimension filter has a value.
- The queried parent table is not Journal Entry (the caller skips this step for it).

**Steps**

1. Load the enabled dimensions.
2. Skip a dimension whose filter is empty.
3. For a tree dimension, accept a single value or a list; for each value read its `lft` and `rgt` and collect every record inside that range, ordered by `lft`.
4. Add an in-list condition on the parent document column.

**Edge cases**

- The condition is on the parent document field only; item row or account row dimension values are not examined.
- Journal entries in the ledger view are therefore not filtered by accounting dimensions at all.
- Because the filters are modified in place, a later query of the same report run expands the already expanded list again, which only repeats values.
- The descendant lookup is a plain `get_all`, so user permissions do not limit the expansion.

**Porting notes**

- A tree value that does not exist yields no `lft` and `rgt` row and the unpacking fails.
- For a non-tree dimension the filter value is handed to the in-list condition as received; the report filter control supplies a list.

**Evidence** [utils.py L485–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L485-L496) `filter_invoices_based_on_dimensions`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [accounting_dimension.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L335-L346) `get_dimension_with_children`; [utils.py L452–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L452-L453) `apply_common_conditions`; [utils.py L357–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L357-L357) `get_payment_entries`; [utils.js L344–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L344-L352) `<module>`

---

<a id="e-acc-rpt-core-1-312"></a>

### E-ACC-RPT-CORE-1-312 · Opening balance row of a party register

`calculation` · trigger `called-by:Sales Register and Purchase Register, when include_payments is set` · applies to GL Entry, Customer, Supplier · confidence high

The system first requires read permission on the chosen customer or supplier. It then resolves the party's account list with advances included and sums `debit` and `credit` of the GL Entry rows that are on those accounts, belong to that `party`, are dated strictly before the from date (`posting_date` &lt; from date) and are not cancelled (`is_cancelled` is 0). The balance is the debit sum minus the credit sum. The result is one row labelled Opening in the `account` column, in company currency ledger amounts.

**Conditions**

- The user can read the party record.
- A company is given, to resolve the accounts.

**Steps**

1. Check read permission on the party.
2. Resolve the accounts: the party account and, if one is found, the advance account.
3. Sum debit and credit of the matching ledger rows and take their difference.

**Refused when**

- The user has no read permission on the customer or supplier; the operation stops with a permission error.
- The user has no select or read permission on the resolved party account or advance account; the user is told they may not access that account.
- No company is given when the account is resolved; the user is asked to select a company.
- No party type is given when the account is resolved; the user is told it is mandatory.

**Edge cases**

- With no matching ledger rows the sums are empty values; the registers convert them to 0 with `flt`.
- There is no direct company, finance book, cost center or accounting dimension condition on the ledger rows; the company only selects the accounts.
- The query is not limited by the user's GL Entry permission conditions.
- No rounding is applied to the sums.

**Porting notes**

- An account shared between companies would let another company's rows into the sum, because the ledger query has no company condition.

**Formula**

balance = sum(debit) - sum(credit)

**Evidence** [utils.py L499–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L499-L517) `get_opening_row`; [party.py L511–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L524) `get_party_account`; [party.py L529–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L529-L532) `find_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`; [sales_register.py L66–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L66-L78) `_execute`; [purchase_register.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L64-L76) `_execute`

**Tests cited** `TestPurchaseRegister.test_ledger_view_needs_access_to_the_supplier`, `TestPurchaseRegister.test_purchase_register_ledger_view`

---

<a id="e-acc-rpt-core-1-313"></a>

### E-ACC-RPT-CORE-1-313 · Placement of the opening row and running balance in the register ledger view

`report` · trigger `report:Sales Register; report:Purchase Register, when include_payments is set` · applies to Customer, Supplier, Sales Invoice, Purchase Invoice, Payment Entry, Journal Entry · confidence high

With `include_payments` set, the Sales Register requires a customer and the Purchase Register a supplier. When the list of invoices and payments is not empty, the opening row for that party, computed for the from date and company, is put first with its `debit`, `credit` and `balance` converted with `flt` and its label in the receivable or payable account column. The document rows follow, sorted by `posting_date` ascending. Each document row's balance is the previous balance plus its debit minus its credit, starting from the opening balance.

**Conditions**

- `include_payments` is set.
- At least one invoice, payment or journal row is found.

**Steps**

1. Refuse when no party is chosen.
2. Return only the columns and a no-record message when the document list is empty; no opening row is then shown.
3. Place the opening row first.
4. Sort the document rows by posting date and accumulate the balance over them.

**Refused when**

- Sales Register: payments are requested without a customer; the user is asked to select one.
- Purchase Register: payments are requested without a supplier; the user is asked to select one.

**Edge cases**

- A party with an opening balance but no documents in the period gets no opening row.
- The from date is passed through `getdate`, which returns the current date when it is empty, so the opening balance then covers everything before today.

**Formula**

balance(n) = balance(n-1) + debit(n) - credit(n); balance(0) = opening balance

**Evidence** [sales_register.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L38-L51) `_execute`; [sales_register.py L66–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L66-L78) `_execute`; [sales_register.py L178–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L178-L184) `_execute`; [purchase_register.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L38-L51) `_execute`; [purchase_register.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L64-L76) `_execute`; [purchase_register.py L163–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L163-L169) `_execute`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`; [utils.py L499–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L499-L517) `get_opening_row`

**Tests cited** `TestPurchaseRegister.test_purchase_register_ledger_view`

---

<a id="e-acc-rpt-core-1-314"></a>

### E-ACC-RPT-CORE-1-314 · Party account permission

`permission` · trigger `called-by:get_party_account` · applies to Account, Customer, Supplier, Student · confidence high

When `get_party_account` finds a party account, the user must have permission on that specific Account. When advances are included (`include_advance`, with a party of type Customer, Supplier or Student) and an advance account is found, the same check applies to it. The permission checked is select when the user has only select permission on Account, and read otherwise. With advances included the result is a list of the party account and the advance account, or of the party account alone; without them it is the single account.

**Conditions**

- An account was found; an empty result is not checked.

**Refused when**

- The user lacks the required permission on the party account or the advance account; the operation stops with a permission error saying the account may not be accessed.

**Edge cases**

- With advances included and no party account found, the list still holds the empty party account entry.

**Evidence** [party.py L511–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L524) `get_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`; [utils.py L501–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L501-L501) `get_opening_row`

---

<a id="e-acc-rpt-core-1-315"></a>

### E-ACC-RPT-CORE-1-315 · Who counts as restricted on GL Entry

`permission` · trigger `called-by:set_gl_entries_by_account, get_rootwise_opening_balances and the snapshot entry points of General Ledger, Trial Balance, Balance Sheet and Profit and Loss Statement` · applies to GL Entry · confidence high

A user counts as restricted when the framework builds a non-empty permission condition on GL Entry for that user. With a role that grants read or select, the condition comes from an owner-only rule or else from user permissions, plus any permission query conditions; documents shared with the user are added as alternatives. Without such a role, access is limited to shared documents. When no condition results, the user is unrestricted.

**Steps**

1. Ask the framework for the GL Entry match condition of the current user.
2. Treat any non-empty condition text as restricted.

**Refused when**

- The user has neither a read or select role permission on GL Entry nor any shared GL Entry; the framework refuses with a permission error instead of returning a result.

**Edge cases**

- The test only asks whether a condition exists; it does not examine which rows the condition would remove.

**Porting notes**

- The snapshot copy of the ledger in DuckDB cannot apply database permission conditions, so this test gates every use of it.

**Evidence** [utils.py L520–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L520-L524) `has_gl_entry_restrictions`; [reportview.py L1024–1032](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/reportview.py#L1024-L1032) `build_match_conditions`; [query.py L1718–1754](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1718-L1754) `Engine.get_permission_conditions`

**Tests cited** `TestGeneralLedger.test_snapshot_reports_use_live_data_for_restricted_users`

---

<a id="e-acc-rpt-core-1-316"></a>

### E-ACC-RPT-CORE-1-316 · Restricted users get live ledger data instead of stored summaries

`permission` · trigger `report:financial statements; report:Trial Balance; report:General Ledger; report:Balance Sheet; report:Profit and Loss Statement` · applies to GL Entry, Account Closing Balance · confidence high

For a user restricted on GL Entry, the shared financial statement reader and the Trial Balance opening balance calculation ignore stored Account Closing Balance records, exactly as when the Accounts Settings field `ignore_account_closing_balance` is set. For the same user, the snapshot entry points of General Ledger, Trial Balance, Balance Sheet and Profit and Loss Statement run the live report instead of reading the DuckDB copy. Balance Sheet and Profit and Loss Statement also run live when a `report_template` is chosen.

**Conditions**

- The user has a GL Entry permission condition, or the named setting or filter applies.

**Settings**

- Accounts Settings `ignore_account_closing_balance`: when set, stored closing balances are ignored for every user by these two readers.

**Edge cases**

- An unrestricted user whose snapshot report has no synced GL Entry copy gets the refusal owned by the snapshot rules of each report, not a live fallback.

**Evidence** [financial_statements.py L640–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L640-L643) `set_gl_entries_by_account`; [trial_balance.py L180–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L180-L183) `get_rootwise_opening_balances`; [trial_balance.py L620–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L620-L624) `execute_snapshot_report`; [general_ledger.py L869–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/general_ledger/general_ledger.py#L869-L877) `execute_snapshot_report`; [balance_sheet.py L309–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L309-L313) `execute_snapshot_report`; [profit_and_loss_statement.py L225–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/profit_and_loss_statement/profit_and_loss_statement.py#L225-L229) `execute_snapshot_report`

**Tests cited** `TestGeneralLedger.test_snapshot_reports_use_live_data_for_restricted_users`

---
