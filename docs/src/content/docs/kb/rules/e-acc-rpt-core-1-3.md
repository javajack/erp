---
title: "E-ACC-RPT-CORE-1: rules 241 to 307"
description: "Rule catalogue for Financial statements, ledgers and receivable or payable reports (part 1), part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Financial statements, ledgers and receivable or payable reports (part 1)](/kb/accounting/e-acc-rpt-core-1/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rpt-core-1-241"></a>

### E-ACC-RPT-CORE-1-241 · Consolidated trial balance: working currency

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

If all companies share one default currency, that currency is used and ledger reporting currency amounts are ignored. As soon as one differs, the `reporting_currency` of the first company is used.

**Evidence** [consolidated_trial_balance.py L325–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L325-L336) `get_reporting_currency`

**Tests cited** `TestConsolidatedTrialBalance.test_child_company_report_with_same_default_currency_as_parent_company`, `TestConsolidatedTrialBalance.test_child_company_with_different_default_currency_from_parent_company`

---

<a id="e-acc-rpt-core-1-242"></a>

### E-ACC-RPT-CORE-1-242 · Consolidated trial balance: closing rate requirement

`validation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

For each company the exchange rate from its default currency to the working currency is read at the to date, or today when the to date is in the future. Without a rate the report is refused, even before looking at whether the company has accounts.

**Refused when**

- No exchange rate from a company currency to the working currency is available for that date.

**Evidence** [consolidated_trial_balance.py L153–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L153-L174) `get_company_wise_tb_data`

---

<a id="e-acc-rpt-core-1-243"></a>

### E-ACC-RPT-CORE-1-243 · Consolidated trial balance: one company

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

The company's accounts are read in tree order; openings are computed with the closing rate; period entries are summed per account, excluding opening entries and, unless `with_period_closing_entry_for_current_period` is set, period closing entries. Values are calculated, rolled into parents, formatted and zero rows removed unless `show_zero_values`.

**Evidence** [consolidated_trial_balance.py L144–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L144-L219) `get_company_wise_tb_data`

**Tests cited** `TestConsolidatedTrialBalance.test_opening_balance_sheet_amounts_translated_at_closing_rate`

---

<a id="e-acc-rpt-core-1-244"></a>

### E-ACC-RPT-CORE-1-244 · Consolidated trial balance: row values

`calculation` · trigger `called-by:get_company_wise_tb_data` · applies to Consolidated Trial Balance report · confidence high

Each row holds opening, movement and closing debit and credit rounded to 3 decimals, with the account named number - name. It has a value when any of these is at least the zero cutoff of the working currency.

**Evidence** [consolidated_trial_balance.py L222–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L222-L254) `prepare_companywise_tb_data`; [trial_balance.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L33-L40) `<module>`

---

<a id="e-acc-rpt-core-1-245"></a>

### E-ACC-RPT-CORE-1-245 · Consolidated trial balance: merging companies

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

While the result is empty a company's rows are taken as they are. Later rows are merged by account name: all six amounts are added to every row of that name. An unknown name is inserted right after the row matching its parent's name, one level deeper, or appended at top level when the parent is not found.

**Evidence** [consolidated_trial_balance.py L315–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L315-L322) `consolidate_trial_balance_data`; [consolidated_trial_balance.py L339–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L339-L369) `consolidate_gle_data`

---

<a id="e-acc-rpt-core-1-246"></a>

### E-ACC-RPT-CORE-1-246 · Consolidated trial balance: net values

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

With net values each row's opening and closing are netted to one side: Asset, Equity and Expense rows are netted as debit minus credit and others as credit minus debit, a negative result moving to the other side as a positive figure.

**Evidence** [consolidated_trial_balance.py L386–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L386-L388) `prepare_opening_closing_for_ctb`; [trial_balance.py L596–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/trial_balance/trial_balance.py#L596-L608) `prepare_opening_closing`

---

<a id="e-acc-rpt-core-1-247"></a>

### E-ACC-RPT-CORE-1-247 · Consolidated trial balance: translation reserve row

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

The reserve balances the total row. A negative opening difference (debit minus credit) goes to opening debit and a positive one to opening credit; the movement difference likewise. Closing is opening plus movement. The row is netted if net values are shown, marked as an Equity account, and added into the total row.

**Conditions**

- There is data and a total row.

**Evidence** [consolidated_trial_balance.py L257–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L257-L292) `calculate_foreign_currency_translation_reserve`

---

<a id="e-acc-rpt-core-1-248"></a>

### E-ACC-RPT-CORE-1-248 · Consolidated trial balance: placement of the reserve row

`report` · trigger `called-by:calculate_foreign_currency_translation_reserve` · applies to Consolidated Trial Balance report · confidence high

The reserve row goes right after the first Equity row, or the first Liability row when there is no equity, and becomes its child; its indent is one deeper only when group accounts are shown.

**Edge cases**

- With neither root type the index is minus one, so the last row is taken as parent and the reserve is inserted at the top.

**Evidence** [consolidated_trial_balance.py L295–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L295-L312) `get_fctr_root_row_index`; [consolidated_trial_balance.py L275–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L275-L279) `calculate_foreign_currency_translation_reserve`

---

<a id="e-acc-rpt-core-1-249"></a>

### E-ACC-RPT-CORE-1-249 · Consolidated trial balance: presentation currency

`calculation` · trigger `called-by:consolidated_trial_balance.get_data` · applies to Consolidated Trial Balance report · confidence high

When a presentation currency differs from the working currency, every row is relabelled with it. The amounts are multiplied by the rate at the to date only when reporting currency amounts are in use; with a common default currency they are not multiplied here.

**Evidence** [consolidated_trial_balance.py L372–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L372-L383) `update_to_presentation_currency`

---

<a id="e-acc-rpt-core-1-250"></a>

### E-ACC-RPT-CORE-1-250 · Consolidated trial balance: columns

`report` · trigger `report:Consolidated Trial Balance` · applies to Consolidated Trial Balance report · confidence high

The columns are the account, hidden name, number and currency, then opening, movement and closing debit and credit.

**Evidence** [consolidated_trial_balance.py L391–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/consolidated_trial_balance/consolidated_trial_balance.py#L391-L462) `get_columns`

---

<a id="e-acc-rpt-core-1-251"></a>

### E-ACC-RPT-CORE-1-251 · Grouping dimension values

`report` · trigger `called-by:get_dimension_period_list` · applies to Financial statement reports, Accounting Dimension · confidence high

Without `group_by_dimension` there are none. Otherwise the values of the dimension document type are listed by name: only leaf values of a tree, only those of the company when the type has one, narrowed to the user's filter selection (with descendants for trees) and to permitted records. Disabled values are not removed.

**Evidence** [financial_statements.py L31–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L31-L71) `get_dimension_values`; [accounting_dimension.py L430–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L430-L433) `get_dimension_fieldname`

---

<a id="e-acc-rpt-core-1-252"></a>

### E-ACC-RPT-CORE-1-252 · Dimension by period columns

`calculation` · trigger `called-by:build_period_list` · applies to Financial statement reports · confidence high

With no dimension values or no periods the list is empty. Otherwise every dimension value is crossed with every time period; the key is the scrubbed value plus the period key, with a suffix if two keys collide, and the label is value - period.

**Evidence** [financial_statements.py L92–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L92-L139) `get_dimension_period_list`

---

<a id="e-acc-rpt-core-1-253"></a>

### E-ACC-RPT-CORE-1-253 · Choosing the period list

`report` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Cash Flow` · applies to Financial statement reports · confidence high

Grouping by dimension is used when a dimension is chosen and no report template; otherwise plain time periods are built from the filters.

**Evidence** [financial_statements.py L151–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L151-L164) `build_period_list`

---

<a id="e-acc-rpt-core-1-254"></a>

### E-ACC-RPT-CORE-1-254 · Detecting a dimension grouped period list

`report` · trigger `called-by:financial statement helpers` · applies to Financial statement reports · confidence high

A list counts as dimension grouped when it is a non-empty list whose first period names a dimension field.

**Evidence** [financial_statements.py L171–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L171-L174) `is_dimension_grouped`

---

<a id="e-acc-rpt-core-1-255"></a>

### E-ACC-RPT-CORE-1-255 · Periods summed into totals

`calculation` · trigger `called-by:financial statement helpers` · applies to Financial statement reports · confidence high

With no periods there are no keys. Consolidated use returns the given list. Dimension grouped accumulated reports take the last period of each dimension value; other accumulated reports only the last period; non-accumulated reports all periods.

**Evidence** [financial_statements.py L192–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L192-L206) `get_period_keys_for_total`

---

<a id="e-acc-rpt-core-1-256"></a>

### E-ACC-RPT-CORE-1-256 · Report date span for periods

`calculation` · trigger `called-by:get_period_list` · applies to Financial statement reports · confidence high

With `filter_based_on` Fiscal Year the span runs from the earliest start to the latest end of the fiscal years between the chosen ones, after checking them; otherwise the entered start and end dates are used after checking that both exist and are in order.

**Evidence** [financial_statements.py L228–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L228-L236) `get_period_list`

---

<a id="e-acc-rpt-core-1-257"></a>

### E-ACC-RPT-CORE-1-257 · Fiscal year span

`calculation` · trigger `called-by:get_period_list` · applies to Fiscal Year · confidence high

The span is the minimum start and maximum end of the fiscal years that start on or after the from year's start and end on or before the to year's end.

**Evidence** [financial_statements.py L304–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L304-L318) `get_fiscal_year_data`

---

<a id="e-acc-rpt-core-1-258"></a>

### E-ACC-RPT-CORE-1-258 · Fiscal year span validation

`validation` · trigger `called-by:get_period_list` · applies to Fiscal Year · confidence high

The span must have a start and an end date and must not end before it starts.

**Refused when**

- The start or end year yields no dates.
- The end date is before the start date.

**Evidence** [financial_statements.py L321–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L321-L326) `validate_fiscal_year`

---

<a id="e-acc-rpt-core-1-259"></a>

### E-ACC-RPT-CORE-1-259 · Date range must be complete and ordered

`validation` · trigger `called-by:get_period_list; called-by:consolidated_financial_statement.execute` · applies to Financial statement reports · confidence high

Both dates are required and are then checked for order. Every amount column is formatted in the currency held on the row.

**Refused when**

- The from date or the to date is missing.

**Evidence** [financial_statements.py L329–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L329-L333) `validate_dates`

---

<a id="e-acc-rpt-core-1-260"></a>

### E-ACC-RPT-CORE-1-260 · Cutting the span into periods

`calculation` · trigger `called-by:get_period_list` · applies to Financial statement reports · confidence high

Periods are 12, 6, 3 or 1 months for Yearly, Half-Yearly, Quarterly or Monthly. Each ends one day before the start of the next step, except that a monthly date range's first period ends at the end of its start month, and no period passes the span end. Unless fiscal years are ignored, each records its fiscal years, and with the split option it is also cut at the fiscal year end.

**Evidence** [financial_statements.py L236–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L236-L269) `get_period_list`

---

<a id="e-acc-rpt-core-1-261"></a>

### E-ACC-RPT-CORE-1-261 · Period keys and labels

`naming` · trigger `called-by:get_period_list` · applies to Financial statement reports · confidence high

The key is the end month and year, with the day added when it repeats, with spaces and hyphens replaced. Non-accumulated monthly periods are labelled month and year; other non-accumulated ones by their own dates; accumulated ones from the later of fiscal year start and span start to the period end, or from the first period when not resetting at fiscal year change. All periods carry the span start and end.

**Evidence** [financial_statements.py L271–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L271-L301) `get_period_list`

---

<a id="e-acc-rpt-core-1-262"></a>

### E-ACC-RPT-CORE-1-262 · Month count and range label

`naming` · trigger `called-by:get_period_list` · applies to Financial statement reports · confidence high

A yearly label is the year, or two years joined when the dates fall in different years; other labels join the short month and year of both dates. A month count helper counts calendar months inclusive.

**Evidence** [financial_statements.py L341–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L341-L350) `get_label`; [financial_statements.py L336–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L336-L338) `get_months`

---

<a id="e-acc-rpt-core-1-263"></a>

### E-ACC-RPT-CORE-1-263 · Section data for a root type

`calculation` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Cash Flow` · applies to Financial statement reports · confidence high

A company with no accounts of the root type yields nothing. Entries are read for each root account of that type up to the last period end, from the first period's year start when only the current fiscal year is wanted and otherwise from the beginning. Values are computed per period, rolled up, formatted, stripped of zero rows and totalled when requested.

**Edge cases**

- The accumulation choice passed to the row formatting comes from the filters, not from the function argument.

**Evidence** [financial_statements.py L365–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L365-L412) `get_data`

---

<a id="e-acc-rpt-core-1-264"></a>

### E-ACC-RPT-CORE-1-264 · Currency of financial statements

`defaulting` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Cash Flow` · applies to Financial statement reports · confidence high

The presentation currency filter is used when set, otherwise the company default currency.

**Evidence** [financial_statements.py L415–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L415-L419) `get_appropriate_currency`

---

<a id="e-acc-rpt-core-1-265"></a>

### E-ACC-RPT-CORE-1-265 · Adding ledger entries into periods

`calculation` · trigger `called-by:get_data` · applies to Financial statement reports, GL Entry · confidence high

An entry is added (debit minus credit) to a period when it is dated on or before the period end and, unless accumulated, on or after its start; accumulated reports that reset by fiscal year also require the same fiscal year as the period end. Dimension grouped periods take only their value. Separately, entries before the first year start add to the opening balance when not dimension grouped.

**Formula**

value = sum(debit) - sum(credit)

**Evidence** [financial_statements.py L429–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L429-L453) `calculate_values`

---

<a id="e-acc-rpt-core-1-266"></a>

### E-ACC-RPT-CORE-1-266 · Entry for an unknown account

`validation` · trigger `called-by:get_data` · applies to Account · confidence high

A ledger entry whose account is not in the loaded account list stops the report.

**Refused when**

- Account information for a ledger entry cannot be found.

**Evidence** [financial_statements.py L431–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L431-L439) `calculate_values`

---

<a id="e-acc-rpt-core-1-267"></a>

### E-ACC-RPT-CORE-1-267 · Rolling account values into parents

`calculation` · trigger `called-by:get_data` · applies to Account · confidence high

Processing from the last account to the first, each account adds its period values and opening balance into its parent.

**Evidence** [financial_statements.py L458–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L458-L467) `accumulate_values_into_parents`

---

<a id="e-acc-rpt-core-1-268"></a>

### E-ACC-RPT-CORE-1-268 · Row formatting and signs

`calculation` · trigger `called-by:get_data` · applies to Financial statement reports · confidence high

Each account row carries the account and parent, indent, year dates, currency and a number - name label. For credit side sections non-zero values and the opening balance are negated. Period values are rounded to 3 decimals, a row has a value if any reaches the currency's zero cutoff, and the total sums the total keys.

**Evidence** [financial_statements.py L470–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L470-L513) `prepare_data`; [utils.py L1355–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1355-L1357) `get_zero_cutoff`

---

<a id="e-acc-rpt-core-1-269"></a>

### E-ACC-RPT-CORE-1-269 · Hiding zero rows while keeping ancestors

`report` · trigger `called-by:financial statement sections` · applies to Account · confidence high

A row is kept if zero values are shown or it has a value, and then all its ancestor accounts are kept too; the original order is preserved.

**Evidence** [financial_statements.py L524–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L524-L536) `filter_out_zero_value_rows`; [financial_statements.py L517–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L517-L522) `filter_out_zero_value_rows.get_all_parents`

---

<a id="e-acc-rpt-core-1-270"></a>

### E-ACC-RPT-CORE-1-270 · Section total row

`report` · trigger `called-by:get_data; called-by:_get_data_duckdb` · applies to Financial statement reports · confidence high

The total row sums period values, total and opening balance of the rows without a parent account, is named Total with root type and side, and is followed by a blank row. Nothing is appended without a root row.

**Evidence** [financial_statements.py L539–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L539-L561) `add_total_row`

---

<a id="e-acc-rpt-core-1-271"></a>

### E-ACC-RPT-CORE-1-271 · Account tree of a company

`report` · trigger `called-by:get_data` · applies to Account · confidence high

Accounts of the company and root type are read in tree order and arranged depth first, children sorted, with indent equal to the level and nothing at level 20 or deeper.

**Evidence** [financial_statements.py L564–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L564-L572) `get_accounts`; [financial_statements.py L575–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L575-L596) `filter_accounts`; [financial_statements.py L584–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L584-L592) `filter_accounts.add_to_list`

---

<a id="e-acc-rpt-core-1-272"></a>

### E-ACC-RPT-CORE-1-272 · Sorting sibling accounts

`report` · trigger `called-by:filter_accounts` · applies to Account · confidence high

If an account's key starts with digits, siblings are compared by the key as text. Otherwise root accounts are ordered with Balance Sheet before others, Asset first, Liability before Equity and Income before Expense; all other siblings are compared by the key as text.

**Edge cases**

- Numbers are compared as text, not by numeric value.

**Evidence** [financial_statements.py L599–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L599-L620) `sort_accounts`; [financial_statements.py L602–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L602-L618) `sort_accounts.compare_accounts`

---

<a id="e-acc-rpt-core-1-273"></a>

### E-ACC-RPT-CORE-1-273 · Ledger reading with the last closing balance

`calculation` · trigger `called-by:get_data; called-by:Consolidated Trial Balance` · applies to Financial statement reports, GL Entry, Account Closing Balance, Period Closing Voucher · confidence high

When no from date is given, the latest submitted Period Closing Voucher ending before the period start date supplies Account Closing Balance entries and ledger reading starts the day after it, ignoring opening entries. This is skipped when `ignore_account_closing_balance` is set or the user has GL Entry restrictions. Entries are converted to the presentation currency when reporting currency is ignored, and grouped by account.

**Settings**

- Accounts Settings `ignore_account_closing_balance`

**Evidence** [financial_statements.py L641–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L641-L692) `set_gl_entries_by_account`

---

<a id="e-acc-rpt-core-1-274"></a>

### E-ACC-RPT-CORE-1-274 · Ledger query: columns and base conditions

`report` · trigger `called-by:set_gl_entries_by_account` · applies to GL Entry, Account Closing Balance · confidence high

Debit, credit and account currency amounts of the company are selected, summed per account when grouping by account, with the dimension field when grouping by dimension and reporting currency amounts when wanted. Ledger rows must be not cancelled and dated up to the to date, without opening entries when a closing balance is used unless that check is ignored. Closing balance rows are those of the voucher.

**Evidence** [financial_statements.py L709–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L709-L753) `get_accounting_entries`

---

<a id="e-acc-rpt-core-1-275"></a>

### E-ACC-RPT-CORE-1-275 · Ledger query: account and permission conditions

`permission` · trigger `called-by:set_gl_entries_by_account` · applies to GL Entry, Account · confidence high

The shared conditions are applied, then an account condition when tree bounds or a root type are given, grouping if requested, and the user's permission conditions on the queried document type.

**Evidence** [financial_statements.py L755–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L755-L769) `get_accounting_entries`

---

<a id="e-acc-rpt-core-1-276"></a>

### E-ACC-RPT-CORE-1-276 · Account condition of the ledger query

`report` · trigger `called-by:get_accounting_entries` · applies to Account · confidence high

Only ledger accounts qualify, within the given tree bounds when both are present and of the root type when given.

**Evidence** [financial_statements.py L772–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L772-L783) `get_account_filter_query`

---

<a id="e-acc-rpt-core-1-277"></a>

### E-ACC-RPT-CORE-1-277 · Shared closing, date, project and cost center conditions

`report` · trigger `called-by:get_accounting_entries` · applies to GL Entry, Account Closing Balance · confidence high

Ignoring closing entries excludes Period Closing Voucher rows, or closing balance rows flagged as such. A from date limits ledger rows only. A project filter, possibly given as JSON, and a cost center filter including children are applied and written back into the filters.

**Evidence** [financial_statements.py L786–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L786-L808) `apply_additional_conditions`

---

<a id="e-acc-rpt-core-1-278"></a>

### E-ACC-RPT-CORE-1-278 · Shared finance book and dimension conditions

`validation` · trigger `called-by:get_accounting_entries` · applies to GL Entry, Finance Book · confidence high

With default book entries included, rows of the chosen book, the company default book or no book are taken; otherwise the chosen book or no book. Each filled dimension filter must match, tree values with descendants.

**Refused when**

- Default book entries are included and a different finance book from the company default is chosen.

**Evidence** [financial_statements.py L810–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L810-L836) `apply_additional_conditions`

---

<a id="e-acc-rpt-core-1-279"></a>

### E-ACC-RPT-CORE-1-279 · Cost center filter expansion

`validation` · trigger `called-by:financial statement and ledger reports` · applies to Cost Center · confidence high

A comma separated text or a list of cost centers is expanded to every named cost center and its descendants, without duplicates.

**Refused when**

- A named cost center does not exist.

**Evidence** [financial_statements.py L841–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L841-L854) `get_cost_centers_with_children`

---

<a id="e-acc-rpt-core-1-280"></a>

### E-ACC-RPT-CORE-1-280 · Statement columns

`report` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Cash Flow` · applies to Financial statement reports · confidence high

The columns are the account (Section for cash flow), hidden account name and number except for cash flow, a hidden currency with a company, one currency column per period, and a Total column outside the Growth and Margin views when grouped by dimension or when the periodicity is not Yearly and values are not accumulated.

**Evidence** [financial_statements.py L865–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L865-L940) `get_columns`

---

<a id="e-acc-rpt-core-1-281"></a>

### E-ACC-RPT-CORE-1-281 · Periods of one company in consolidated summaries

`report` · trigger `called-by:report summaries with group accumulation` · applies to Financial statement reports · confidence high

Only the entry equal to the chosen company is kept from the list.

**Evidence** [financial_statements.py L943–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L943-L949) `get_filtered_list_for_consolidated_report`

---

<a id="e-acc-rpt-core-1-282"></a>

### E-ACC-RPT-CORE-1-282 · Growth view

`calculation` · trigger `called-by:Balance Sheet, Profit and Loss Statement` · applies to Financial statement reports · confidence high

From the second period on, each value becomes the change against the previous period in percent rounded to 2 decimals, computed from the original figures: 100 when the previous value is 0 and the current positive, the relative change when the previous is positive, and 0 otherwise. A missing current value stays empty, and periods of different dimension values are not compared.

**Edge cases**

- A negative previous value gives 0.
- The first period keeps its amount.

**Formula**

growth = (current - previous) / previous * 100

**Evidence** [financial_statements.py L953–982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L953-L982) `compute_growth_view_data`

---

<a id="e-acc-rpt-core-1-283"></a>

### E-ACC-RPT-CORE-1-283 · Margin view

`calculation` · trigger `called-by:Profit and Loss Statement` · applies to Profit and Loss Statement report · confidence high

Each period value is expressed as a percentage of the base row, the income total, rounded to 2 decimals. A missing base or value gives empty; a zero base gives 0 for a zero value and empty otherwise. Without periods or a base row nothing changes.

**Formula**

margin = value / base * 100

**Evidence** [financial_statements.py L987–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L987-L1018) `compute_margin_view_data`

---

<a id="e-acc-rpt-core-1-284"></a>

### E-ACC-RPT-CORE-1-284 · Mandatory date range check

`validation` · trigger `called-by:validate_mandatory_date_range` · applies to Reports with a date range · confidence high

The two named date filters must both be present and are then checked for order.

**Refused when**

- Either date is missing.

**Evidence** [utils.py L23–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L23-L32) `validate_mandatory_date_range`

---

<a id="e-acc-rpt-core-1-285"></a>

### E-ACC-RPT-CORE-1-285 · Date order check

`validation` · trigger `called-by:report filter validation` · applies to Reports with a date range · confidence high

With no filters nothing is checked. When both dates are present and the from date is later than the to date the report is refused.

**Refused when**

- The from date is after the to date.

**Evidence** [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-acc-rpt-core-1-286"></a>

### E-ACC-RPT-CORE-1-286 · Report currency context

`defaulting` · trigger `called-by:report currency conversion` · applies to Financial and ledger reports · confidence high

The company is the filter company or else the default company. The presentation currency is the filter value or the company currency. The report date is `to_date`, else `period_end_date`, else the end date of the `to_fiscal_year` formatted as day-month-year.

**Evidence** [utils.py L60–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L60-L79) `get_currency`; [utils.py L192–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L192-L197) `get_appropriate_company`

---

<a id="e-acc-rpt-core-1-287"></a>

### E-ACC-RPT-CORE-1-287 · Converting an amount by exchange rate

`calculation` · trigger `called-by:report currency conversion` · applies to Currency Exchange · confidence high

A value is converted by dividing it by the exchange rate from the source currency to the target currency on the given date.

**Formula**

converted = value / rate(from, to, date)

**Evidence** [utils.py L91–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L91-L93) `convert`

---

<a id="e-acc-rpt-core-1-288"></a>

### E-ACC-RPT-CORE-1-288 · Exchange rate lookup and caching

`calculation` · trigger `called-by:report currency conversion` · applies to Currency Exchange · confidence high

Equal currencies give a rate of 1. Otherwise the rate is taken from a module level memo keyed by both currencies and the date, and fetched with the standard exchange rate service when absent or zero.

**Edge cases**

- The memo is held in the process and is not cleared by the lookup, and its key holds no site or company.

**Porting notes**

- Scope any rate cache to a request or tenant.

**Evidence** [utils.py L107–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L107-L117) `get_rate_as_at`; [utils.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L20-L20) `<module>`

---

<a id="e-acc-rpt-core-1-289"></a>

### E-ACC-RPT-CORE-1-289 · Missing exchange rate stops the report

`validation` · trigger `called-by:get_rate_as_at` · applies to Currency Exchange · confidence high

When no rate is found the report is refused with a message naming both currencies and the date and linking to Currency Exchange.

**Refused when**

- No exchange rate from one currency to the other on the date.

**Evidence** [utils.py L112–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L112-L115) `get_rate_as_at`; [utils.py L121–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L121-L131) `throw_missing_exchange_rate`

---

<a id="e-acc-rpt-core-1-290"></a>

### E-ACC-RPT-CORE-1-290 · Presentation currency conversion of ledger amounts

`calculation` · trigger `called-by:Balance Sheet, Profit and Loss Statement, Trial Balance, General Ledger, financial statements` · applies to GL Entry · confidence high

Each entry's non-zero debit and credit are replaced by the company currency amount converted into the presentation currency at the report date rate. Zero amounts are left as they are and the entries are returned in the same order.

**Evidence** [utils.py L146–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L146-L188) `convert_to_presentation_currency`

---

<a id="e-acc-rpt-core-1-291"></a>

### E-ACC-RPT-CORE-1-291 · Using account currency amounts in place of conversion

`calculation` · trigger `called-by:General Ledger` · applies to GL Entry, Account · confidence high

When the caller sets `use_account_currency`, all entries are on accounts of one currency equal to the presentation currency and `show_amount_in_company_currency` is off, debit and credit are taken from the account currency amounts. This is not done when the account filter is exactly the company `exchange_gain_loss_account`.

**Evidence** [utils.py L150–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L150-L174) `convert_to_presentation_currency`

---

<a id="e-acc-rpt-core-1-292"></a>

### E-ACC-RPT-CORE-1-292 · Item gross margin of an invoice

`report` · trigger `manual:no caller found in the repository` · applies to Sales Invoice, Item · confidence high

Missing invoice and item arguments are read from the request, and the company from the invoice. The gross profit generator is run grouped by invoice; the sum of gross profit is returned, or the grouped rows when item data is requested.

**Open questions**

- No caller of this function was found.

**Evidence** [utils.py L203–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L203-L219) `get_invoiced_item_gross_margin`

---

<a id="e-acc-rpt-core-1-293"></a>

### E-ACC-RPT-CORE-1-293 · Extra register columns

`report` · trigger `called-by:Sales Register, Purchase Register` · applies to Sales Register report, Purchase Register report · confidence high

Without extra columns the query column list is an empty string. Otherwise each column is its field name, prefixed with its table when the column names a document type. A second helper copies the extra column values from a row into the output, giving nothing without columns.

**Evidence** [utils.py L223–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L223-L235) `get_query_columns`; [utils.py L239–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L239-L248) `get_values_for_columns`; [sales_register.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L41-L41) `_execute`; [purchase_register.py L91–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L91-L91) `_execute`

---

<a id="e-acc-rpt-core-1-294"></a>

### E-ACC-RPT-CORE-1-294 · Party details for registers

`report` · trigger `called-by:Sales Register, Purchase Register` · applies to Customer, Supplier · confidence high

For the parties on the report the tax id is read, plus the supplier group for suppliers or the customer group and territory for others.

**Evidence** [utils.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L252-L263) `get_party_details`; [sales_register.py L63–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L63-L64) `_execute`

---

<a id="e-acc-rpt-core-1-295"></a>

### E-ACC-RPT-CORE-1-295 · Tax account columns of invoices

`report` · trigger `called-by:Sales Register, Purchase Register` · applies to Sales Taxes and Charges, Purchase Taxes and Charges, Advance Taxes and Charges · confidence high

The distinct non-empty tax account heads of submitted tax rows of the listed invoices are read in order. Purchase taxes count only the Total and Valuation and Total categories, sales taxes all rows, and other tax tables only charges On Paid Amount or Actual.

**Evidence** [utils.py L267–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L267-L286) `get_taxes_query`

---

<a id="e-acc-rpt-core-1-296"></a>

### E-ACC-RPT-CORE-1-296 · Advance tax amounts of payments

`calculation` · trigger `called-by:Sales Register, Purchase Register` · applies to Advance Taxes and Charges · confidence high

For the listed documents, non-zero advance tax rows with charge type On Paid Amount or Actual are summed per document and account head; Add rows are positive and the others negative.

**Evidence** [utils.py L464–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L464-L482) `get_advance_taxes_and_charges`

---

<a id="e-acc-rpt-core-1-297"></a>

### E-ACC-RPT-CORE-1-297 · Journal entries shown as payments

`report` · trigger `called-by:register payment listing` · applies to Journal Entry · confidence high

Submitted journal entry rows of the chosen party on the party accounts are listed with their debit, credit and the journal total as the document amount, after the common conditions, newest first.

**Conditions**

- Payments are included in the register.

**Edge cases**

- Each matching account row is one line and repeats the journal total.

**Evidence** [utils.py L290–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L290-L325) `get_journal_entries`

---

<a id="e-acc-rpt-core-1-298"></a>

### E-ACC-RPT-CORE-1-298 · Payment entries shown as payments

`report` · trigger `called-by:register payment listing` · applies to Payment Entry · confidence high

Submitted payment entries of the chosen party whose paid from or paid to account is a party account are listed newest first after the common conditions. The party account side is shown as the account.

**Evidence** [utils.py L329–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L329-L358) `get_payment_entries`; [sales_register.py L540–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L540-L549) `get_payments`

---

<a id="e-acc-rpt-core-1-299"></a>

### E-ACC-RPT-CORE-1-299 · Payment grand total includes deductions

`calculation` · trigger `called-by:get_payment_entries` · applies to Payment Entry, Payment Entry Deduction · confidence high

Deductions that are not exchange gain or loss are summed per payment, divided by the source rate for receipts or the target rate otherwise (1 when missing), and added to the after tax paid amount.

**Formula**

grand total = paid amount after tax + deductions / exchange rate

**Evidence** [utils.py L360–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L360-L375) `get_payment_entries`

---

<a id="e-acc-rpt-core-1-300"></a>

### E-ACC-RPT-CORE-1-300 · Payment debit and credit from the ledger

`calculation` · trigger `called-by:get_payment_entries` · applies to Payment Entry, GL Entry · confidence high

Each payment's debit and credit are the sums of its non-cancelled ledger entries on the party and party accounts, in company currency; a payment without such entries shows 0.

**Evidence** [utils.py L382–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L382-L399) `set_party_ledger_amounts`

---

<a id="e-acc-rpt-core-1-301"></a>

### E-ACC-RPT-CORE-1-301 · Common register conditions

`report` · trigger `called-by:register queries` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry · confidence high

Company, from date and to date filters limit the parent's posting date and company when given. For payments the cost center filter, including all descendants, applies to the journal row for journal entries and to the parent otherwise. Dimension filters apply to every document except journal entries.

**Evidence** [utils.py L409–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L409-L424) `apply_common_conditions`; [utils.py L452–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L452-L455) `apply_common_conditions`; [utils.py L460–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L460-L460) `get_with_descendants`

---

<a id="e-acc-rpt-core-1-302"></a>

### E-ACC-RPT-CORE-1-302 · Item level register conditions

`report` · trigger `called-by:register invoice queries` · applies to Sales Invoice, Purchase Invoice · confidence high

For invoices, cost center, warehouse and item group filters (each with descendants) and the brand filter apply to item rows. When any is used the item table is joined for that document type and duplicates are removed.

**Evidence** [utils.py L425–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L425-L450) `apply_common_conditions`

---

<a id="e-acc-rpt-core-1-303"></a>

### E-ACC-RPT-CORE-1-303 · Tree filters include descendants

`report` · trigger `called-by:apply_common_conditions` · applies to Cost Center, Warehouse, Item Group · confidence high

A tree filter stands for the node and every node under it, read without permission limits.

**Evidence** [utils.py L458–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L458-L460) `get_with_descendants`

---

<a id="e-acc-rpt-core-1-304"></a>

### E-ACC-RPT-CORE-1-304 · Accounting dimension filters on registers

`report` · trigger `called-by:apply_common_conditions; called-by:register queries` · applies to Accounting Dimension · confidence high

Every filled accounting dimension filter restricts the parent document to the chosen values, expanded to descendants for tree dimensions.

**Evidence** [utils.py L486–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L486-L496) `filter_invoices_based_on_dimensions`

---

<a id="e-acc-rpt-core-1-305"></a>

### E-ACC-RPT-CORE-1-305 · Opening balance row of a party register

`calculation` · trigger `called-by:Sales Register, Purchase Register when payments are included` · applies to GL Entry, Customer, Supplier · confidence high

Read permission on the party is required. Debit, credit and balance (debit minus credit) are summed over non-cancelled entries of the party on its receivable or payable and advance accounts, dated before the from date.

**Refused when**

- The user may not read the party.
- The user may not access the party account.

**Edge cases**

- The query has no company condition on ledger rows other than through the accounts.

**Formula**

balance = sum(debit) - sum(credit)

**Evidence** [utils.py L500–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L500-L517) `get_opening_row`; [sales_register.py L67–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/sales_register/sales_register.py#L67-L78) `_execute`; [purchase_register.py L65–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/purchase_register/purchase_register.py#L65-L76) `_execute`

---

<a id="e-acc-rpt-core-1-306"></a>

### E-ACC-RPT-CORE-1-306 · Party account permission

`permission` · trigger `called-by:get_party_account` · applies to Account, Customer, Supplier · confidence high

The party account and any advance account returned for a party must be selectable, or readable, by the user.

**Refused when**

- The user has no select or read permission on the account.

**Evidence** [party.py L511–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L524) `get_party_account`; [party.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L571-L576) `check_account_permission`; [utils.py L501–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L501-L501) `get_opening_row`

---

<a id="e-acc-rpt-core-1-307"></a>

### E-ACC-RPT-CORE-1-307 · GL Entry restriction test for snapshot reads

`permission` · trigger `called-by:financial statements and trial balance closing balance use` · applies to GL Entry · confidence high

The user counts as restricted when GL Entry permission conditions exist for them; snapshot data and closing balances cannot apply such conditions.

**Evidence** [utils.py L520–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L520-L524) `has_gl_entry_restrictions`; [financial_statements.py L636–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L636-L642) `set_gl_entries_by_account`

---
