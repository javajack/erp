---
title: "E-ACC-BUDGET: rules 372 to 399"
description: "Rule catalogue for Budgets, subscriptions, dunning, statements and report templates, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Budgets, subscriptions, dunning, statements and report templates](/kb/accounting/e-acc-budget/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-budget-372"></a>

### E-ACC-BUDGET-372 · Build the report chart

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

The chart takes the processed lines marked `include_in_charts`, excluding Blank Line, Column Break and Section Break. Each gives a dataset named by its display name, with every period value converted to a number rounded to 2 decimals and missing periods as 0.0. A dataset that is all zero is left out, and with no dataset there is no chart. The chart is a bar chart when `accumulated_values` is falsy or there is at most one period, and a line chart otherwise; it is typed as currency in the company currency.

**Settings**

- System Settings `rounding_method` sets how the 2-decimal rounding treats halves.

**Edge cases**

- Lines hidden from the table by `hidden_calculation` or `hide_when_empty` can still appear in the chart, which reads all processed lines.
- The chart uses the values from before the growth view transformation, which changes only the formatted rows.
- An absent `accumulated_values` filter gives a bar chart, although the columns treat it as accumulated.
- Lines of field type Percent are plotted on the same Currency chart.

**Evidence** [financial_report_engine.py L1827–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1827-L1870) `ChartDataGenerator.generate`; [financial_report_engine.py L1820–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1820-L1825) `ChartDataGenerator.__init__`; [financial_report_engine.py L219–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L219-L227) `FinancialReportEngine.execute`; [financial_report_engine.py L1423–1428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1423-L1428) `DataFormatter._generate_columns`; [data.py L1244–1248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1244-L1248) `rounded`; [financial_report_engine.py L1606–1620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1606-L1620) `SegmentOrganizer._should_show_row`

---

<a id="e-acc-budget-373"></a>

### E-ACC-BUDGET-373 · Apply the growth view to formatted rows

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

In the Growth view each formatted row that is not marked blank is transformed. A side-by-side row is transformed segment by segment, skipping blank segments, and each result is written both to the segment map and to the prefixed cell. A single row is updated in place. The total is not recalculated.

**Edge cases**

- The transformation changes values only; the column definitions are not altered, so the percentages sit in the period columns defined for amounts.
- Percent lines are turned into growth percentages like amount lines.

**Evidence** [financial_report_engine.py L1879–1887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1879-L1887) `GrowthViewTransformer.transform`; [financial_report_engine.py L1874–1877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1874-L1877) `GrowthViewTransformer.__init__`; [financial_report_engine.py L1908–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1908-L1909) `GrowthViewTransformer._transform_single_row`; [financial_report_engine.py L1911–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1911-L1920) `GrowthViewTransformer._transform_segmented_row`; [financial_report_engine.py L345–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L345-L348) `FinancialReportEngine.apply_view_transformation`; [financial_report_engine.py L1423–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1423-L1430) `DataFormatter._generate_columns`

---

<a id="e-acc-budget-374"></a>

### E-ACC-BUDGET-374 · Compute period-over-period growth

`calculation` · trigger `called-by:GrowthViewTransformer._compute_growth_values` · applies to Financial Report Template · confidence high

The first period keeps its value. Each later period that has a value is replaced by its growth against the original value of the period before, a missing previous value counting as 0. With a previous value of 0 the growth is 100.0 if the current value is positive and 0.0 otherwise. Otherwise it is the difference divided by the absolute previous value, times 100, rounded to 2 decimals. Periods with no value or an empty one are left as they are.

**Formula**

growth = (current - previous) / |previous| * 100

**Evidence** [financial_report_engine.py L1889–1906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1889-L1906) `GrowthViewTransformer._compute_growth_values`; [financial_report_engine.py L1922–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1922-L1931) `GrowthViewTransformer._calculate_growth`

**Tests cited** `TestFinancialQueryBuilder.test_pl_pcv_exclusion_and_growth_view_year_over_year`, `TestFinancialQueryBuilder.test_pl_pcv_exclusion_and_growth_view_year_over_year`

---

<a id="e-acc-budget-375"></a>

### E-ACC-BUDGET-375 · Set up spreadsheet export styles

`report` · trigger `api:spreadsheet export of a financial statement report (report module hook get_xlsx_styles)` · applies to Financial Report Template · confidence high

The spreadsheet styling of the template engine applies only when the report filters name a `report_template`; otherwise it returns nothing and the framework uses its own default styles. It applies the framework's default styling (header, filter rows, bold total row, indentation) without currency formatting, then takes the company currency for every amount. It registers bold, italic and a red warning style, and number formats for Int (General), Float and Percent (the float precision, Percent followed by a literal percent sign) and Currency (the currency's symbol and precision). Every column of type Currency is given the currency format.

**Settings**

- The default `float_precision` sets the decimals of Float and Percent cells; the currency precision sets those of Currency cells.

**Evidence** [financial_report_engine.py L1946–1966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1946-L1966) `get_xlsx_styles`; [financial_report_engine.py L1985–1990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1985-L1990) `get_xlsx_styles`; [custom_financial_statement.py L4–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/custom_financial_statement/custom_financial_statement.py#L4-L7) `<module>`; [query_report.py L821–837](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L821-L837) `get_xlsx_styles`; [xlsxutils.py L210–234](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/xlsxutils.py#L210-L234) `XLSXStyleBuilder.apply_default_styles`; [xlsxutils.py L406–418](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/xlsxutils.py#L406-L418) `XLSXStyleBuilder.get_number_format`; [balance_sheet.py L9–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/balance_sheet/balance_sheet.py#L9-L12) `<module>`

---

<a id="e-acc-budget-376"></a>

### E-ACC-BUDGET-376 · Style exported cells line by line

`report` · trigger `api:spreadsheet export of a financial statement report (report module hook get_xlsx_styles)` · applies to Financial Report Template · confidence medium

The total row, when present, is not styled. In a row with more than one segment, the settings of the cell's segment override the row's for columns of that segment. Cells whose value is absent or empty, and non-account cells of blank lines, are skipped. An account cell gets the bullet prefix format for detail lines and, in side-by-side rows, its own indentation when above 0. Another cell takes the number format of the line's field type when it differs from the column's and is Int, Float, Percent or Currency. Bold and italic are applied as flagged. A negative numeric cell of a line that warns on negatives is colored red (#dc3545); in every other case the line color, if set, is applied.

**Edge cases**

- For a detail line the prefix variable is not assigned, so the prefix left from the previous non-detail account cell is used, or the default bullet when that was empty.
- From the code, if the first account cell ever styled belonged to a detail line, the variable would be unassigned and the export would fail; detail lines normally follow their parent line.
- A warning line whose value is not negative still gets its own line color.

**Evidence** [financial_report_engine.py L1993–2052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1993-L2052) `get_xlsx_styles`; [financial_report_engine.py L1971–1983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1971-L1983) `get_xlsx_styles`; [financial_report_engine.py L1955–1966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1955-L1966) `get_xlsx_styles`

---

<a id="e-acc-budget-377"></a>

### E-ACC-BUDGET-377 · Add twelve equal allocation rows to a new distribution

`defaulting` · trigger `client: Monthly Distribution form load of an unsaved document; api: get_months` · applies to Monthly Distribution · confidence high

Opening a new Monthly Distribution calls `get_months`, which appends one row for each month from January to December with row positions 1 to 12 and a percentage allocation of 100 divided by 12, left unrounded. Existing rows are not removed or checked, so a second call adds twelve more rows.

**Formula**

allocation per month = 100.0 / 12

**Evidence** [monthly_distribution.py L29–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L29-L51) `MonthlyDistribution.get_months`; [monthly_distribution.js L5–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.js#L5-L10) `<module>`

---

<a id="e-acc-budget-379"></a>

### E-ACC-BUDGET-379 · Download the combined statement only with read access

`permission` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.download_statements` · applies to Process Statement Of Accounts · confidence high

The download method loads the named Process Statement Of Accounts, requires read permission on it, and builds one combined PDF. When there is a result, the response is set to a file download named after the document with a .pdf suffix; when no customer produced a statement, the response is left unset and the form reports that there are no records. The form refuses to start the download while it has unsaved changes. Nothing on the document is changed.

**Refused when**

- A user without read permission on the document is refused.

**Evidence** [process_statement_of_accounts.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L538-L546) `download_statements`; [process_statement_of_accounts.js L25–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L25-L42) `<module>`

---

<a id="e-acc-budget-380"></a>

### E-ACC-BUDGET-380 · Send all statements that are due today

`automation` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.send_auto_email` · applies to Process Statement Of Accounts · confidence high

The dispatcher requires permission on the Process Statement Of Accounts type. It selects documents with automatic email enabled, first for General Ledger whose `to_date` is today or earlier and then for Accounts Receivable whose `posting_date` is today or earlier, each with `start_date` either not set or not after today. Each selected document is sent as a scheduled run, which lets the sending step move its dates forward. The method returns true even when nothing was selected. The framework scheduler also runs this method from the `daily_maintenance` list.

**Refused when**

- A user without permission on the document type is refused.

**Edge cases**

- The selection is a permission-filtered list query, so only documents visible to the caller are sent.
- An error while sending one document is not caught, so the documents after it are not processed in that run.

**Evidence** [process_statement_of_accounts.py L609–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L609-L620) `send_auto_email`; [hooks.py L569–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L589) `<module>`

---

<a id="e-acc-budget-382"></a>

### E-ACC-BUDGET-382 · Cancel a subscription and bill the open part

`state` · trigger `api:erpnext.accounts.doctype.subscription.subscription.Subscription.cancel_subscription (form button after confirmation); called-by:Subscription.process` · applies to Subscription, Sales Invoice, Purchase Invoice · confidence high

Cancelling a subscription that is already Cancelled is refused. Otherwise the status becomes Cancelled and `cancelation_date` becomes today. A final invoice is created only if the previous status was exactly Active, `generate_invoice_at` is not the beginning of the period, and today is on or after `current_invoice_start`; its service period runs from that start to today and no posting date is passed. Trialing, Grace Period and Unpaid subscriptions get no final invoice. The subscription is then saved.

**Refused when**

- A second cancellation is refused.

**Edge cases**

- The final invoice path does not test whether the period was already billed.

**Evidence** [subscription.py L750–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L750-L771) `Subscription.cancel_subscription`; [subscription.js L61–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L61-L72) `<module>`

---

<a id="e-acc-budget-386"></a>

### E-ACC-BUDGET-386 · Status code of the budget check conflict error

`integration` · trigger `A budget check detects a concurrent change and raises BudgetCheckConflictError.` · applies to Budget · confidence high

The conflict error `BudgetCheckConflictError` is declared as both a query deadlock error and a retryable background job error, and answers web requests with HTTP status 508, set on the class itself. The retry semantics and the point where it is raised are described by [E-ACC-BUDGET-120](/kb/rules/e-acc-budget-1/#e-acc-budget-120).

**Porting notes**

- A
- p
- o
- r
- t
- n
- e
- e
- d
- s
- a
- d
- i
- s
- t
- i
- n
- c
- t
- r
- e
- t
- r
- y
- a
- b
- l
- e
- c
- o
- n
- f
- l
- i
- c
- t
- r
- e
- s
- p
- o
- n
- s
- e
- s
- o
- t
- h
- a
- t
- c
- a
- l
- l
- e
- r
- s
- c
- a
- n
- t
- e
- l
- l
- i
- t
- a
- p
- a
- r
- t
- f
- r
- o
- m
- a
- b
- u
- d
- g
- e
- t
- r
- e
- f
- u
- s
- a
- l
- .

**Evidence** [budget.py L29–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L29-L32) `BudgetCheckConflictError`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-budget-387"></a>

### E-ACC-BUDGET-387 · Navigate the bisect tree

`state` · trigger `api:erpnext.accounts.doctype.bisect_accounting_statements.bisect_accounting_statements.BisectAccountingStatements.bisect_left, bisect_right, move_up` · applies to Bisect Accounting Statements, Bisect Nodes · confidence high

Three POST methods move the current position in the bisect tree: `bisect_left` to the left child, `bisect_right` to the right child and `move_up` to the parent (`root`) of the current node. The methods accept only POST requests. Each does nothing at all, and shows no message, when `current_node` is not set. When the wanted neighbour exists, the method sets `current_node` to it, copies the neighbour's `period_from_date` and `period_to_date` into `current_from_date` and `current_to_date`, obtains the summaries for it (cached or newly calculated, [E-ACC-BUDGET-071](/kb/rules/e-acc-budget-1/#e-acc-budget-071)) and saves the settings record, so the save validations of the document, including the date order check, apply again. When it does not exist, only a message is shown and nothing changes.

**Conditions**

- `current_node` is not empty.

**Steps**

1. Load the current node.
2. Look for the left child, right child or parent as requested.
3. If present, move to it, copy its dates, fetch or calculate its summaries and save; otherwise show a message.

**Edge cases**

- A node covering a single day has no children, so going left or right only shows the message.
- At the root, moving up only shows the message.

**Porting notes**

- Saving the settings record runs its date order check ([E-ACC-BUDGET-067](/kb/rules/e-acc-budget-1/#e-acc-budget-067)).

**Evidence** [bisect_accounting_statements.py L188–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L188-L199) `BisectAccountingStatements.bisect_left`; [bisect_accounting_statements.py L202–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L202-L213) `BisectAccountingStatements.bisect_right`; [bisect_accounting_statements.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L216-L227) `BisectAccountingStatements.move_up`; [bisect_accounting_statements.py L187–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bisect_accounting_statements/bisect_accounting_statements.py#L187-L227) `BisectAccountingStatements.bisect_left`

---

<a id="e-acc-budget-388"></a>

### E-ACC-BUDGET-388 · A fee-only notice does not set the interest start date

`calculation` · trigger `validate` · applies to Dunning · confidence high

The search for earlier notices that may have collected interest returns only overdue rows with `interest` above zero, from submitted notices other than the current one. A paid notice whose rows carried no interest, for example one that charged only a fee, therefore never moves the date from which the next notice charges interest. How the returned rows are used is stated in [E-ACC-BUDGET-164](/kb/rules/e-acc-budget-2/#e-acc-budget-164).

**Evidence** [dunning.py L650–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/dunning/dunning.py#L650-L674) `get_earlier_dunning_rows`

---

<a id="e-acc-budget-390"></a>

### E-ACC-BUDGET-390 · Account preview applies the filter of every supplied row

`report` · trigger `api:erpnext.accounts.doctype.financial_report_template.financial_report_engine.get_filtered_accounts` · applies to Financial Report Template · confidence high

Beyond the checks of [E-ACC-BUDGET-332](/kb/rules/e-acc-budget-3/#e-acc-budget-332), the account preview method hands the supplied rows to the account matching of [E-ACC-BUDGET-331](/kb/rules/e-acc-budget-3/#e-acc-budget-331) unchanged. Neither step looks at the data source of a row, so any supplied row with a non-empty `calculation_formula` is read as an account filter and must be a valid one. Restricting the preview to Account Data rows is done only by the caller.

**Conditions**

- A company is given and the caller passes the permission checks of [E-ACC-BUDGET-332](/kb/rules/e-acc-budget-3/#e-acc-budget-332).

**Refused when**

- A missing company is refused with a company-required message before anything else is checked.
- A supplied row whose formula is not a valid account filter refuses the whole request, whatever its data source.

**Evidence** [financial_report_engine.py L1043–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1043-L1054) `get_filtered_accounts`; [financial_report_engine.py L493–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L493-L497) `DataCollector.get_filtered_accounts`; [financial_report_engine.py L847–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L847-L855) `FilterExpressionParser.build_condition`; [financial_report_validation.py L420–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L420-L430) `AccountFilterValidator.validate_filter`

**Tests cited** `TestAccountFilter.test_endpoint_requires_company`, `TestAccountFilter.test_endpoint_rejects_invalid_field`

---

<a id="e-acc-budget-391"></a>

### E-ACC-BUDGET-391 · Which stored filters a category rename can rewrite

`automation` · trigger `called-by:AccountCategory.after_rename` · applies to Account Category, Financial Report Row · confidence medium

In addition to [E-ACC-BUDGET-350](/kb/rules/e-acc-budget-3/#e-acc-budget-350), the rename rewrite reads each stored formula as a Python literal, not as JSON. A formula that contains the JSON words true, false or null therefore cannot be parsed and keeps the old category name. Only a list of exactly three items is treated as a condition: its first item must equal `account_category` exactly, while the operator is lowercased before it is compared with like and not like. Any other shape that is not a mapping is returned unchanged.

**Edge cases**

- In a list value only text items are mapped; other items are kept.
- Only parse errors (`ValueError`, `SyntaxError`) are caught, so a condition on the category field whose operator is not text raises an error during the rename.

**Open questions**

- That the parser rejects the JSON words true, false and null rests on the behaviour of the language literal parser, which was not run here.

**Evidence** [financial_report_engine.py L1008–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1008-L1030) `FormulaFieldUpdater._update_recursive`; [financial_report_engine.py L1032–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1032-L1040) `FormulaFieldUpdater._update_value`; [financial_report_engine.py L992–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L992-L1001) `FormulaFieldUpdater.update_in_rows`; [account_category.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L45-L49) `AccountCategory.after_rename`

---

<a id="e-acc-budget-392"></a>

### E-ACC-BUDGET-392 · Seeded months are unsaved rows with fixed English names

`defaulting` · trigger `api:MonthlyDistribution.get_months` · applies to Monthly Distribution · confidence high

In addition to [E-ACC-BUDGET-377](/kb/rules/e-acc-budget-4/#e-acc-budget-377), the seeding method only appends rows to the in-memory Monthly Distribution and saves nothing; the rows persist only if the user saves the form. The `month` values are the twelve fixed English month names, which later period lookups compare with month names derived from dates.

**Edge cases**

- The percentage check of the distribution runs only when it is saved, not when the rows are seeded.

**Evidence** [monthly_distribution.py L29–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L29-L51) `MonthlyDistribution.get_months`; [monthly_distribution.py L53–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L53-L57) `MonthlyDistribution.validate`; [monthly_distribution.py L75–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/monthly_distribution/monthly_distribution.py#L75-L81) `get_percentage`

---

<a id="e-acc-budget-393"></a>

### E-ACC-BUDGET-393 · The form download builds the statements twice

`integration` · trigger `client: Download button; api:download_statements` · applies to Process Statement Of Accounts · confidence high

In addition to [E-ACC-BUDGET-379](/kb/rules/e-acc-budget-4/#e-acc-budget-379), the form first calls the download method in the background to see whether it returns anything, and then navigates to the same address to receive the file. Each call builds the combined statement anew with `get_report_pdf`, so the reports are run twice and the delivered file reflects the data at the second run.

**Conditions**

- The form has no unsaved changes and the first call returns content.

**Evidence** [process_statement_of_accounts.py L539–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L539-L546) `download_statements`; [process_statement_of_accounts.js L29–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L29-L42) `<module>`

---

<a id="e-acc-budget-394"></a>

### E-ACC-BUDGET-394 · A scheduled run sends one statement per configuration however many periods were missed

`automation` · trigger `api:send_auto_email (POST; also the daily maintenance scheduler)` · applies to Process Statement Of Accounts · confidence high

In addition to [E-ACC-BUDGET-380](/kb/rules/e-acc-budget-4/#e-acc-budget-380), the dispatcher passes only the document name and the scheduler flag to the sending method, without a posting date. A configuration whose report date is several intervals old therefore sends one statement built for the stored dates, and the dates then move past today in one step as described in [E-ACC-BUDGET-274](/kb/rules/e-acc-budget-3/#e-acc-budget-274). The dispatcher method itself accepts only POST requests.

**Conditions**

- The configuration was selected by the dispatcher.

**Refused when**

- A user without permission on the Process Statement Of Accounts type is refused.

**Evidence** [process_statement_of_accounts.py L609–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L609-L620) `send_auto_email`; [process_statement_of_accounts.py L588–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L588-L597) `send_emails`

**Tests cited** `TestProcessStatementOfAccounts.test_auto_email_recovers_missed_runs_and_preserves_schedule`

---

<a id="e-acc-budget-395"></a>

### E-ACC-BUDGET-395 · A group budget is compared node by node

`validation` · trigger `called-by:BudgetValidation.validate` · applies to Budget, GL Entry, Purchase Order, Material Request · confidence high

When a budget is set on a group node of a tree dimension, the controller copies that budget to a separate key for the group and for every node under it. Existing orders, requests and actuals are queried with the dimension equal to the single node of the key, and current rows are grouped by the same value. Each node is therefore compared with the full budget amount using only its own spend; spend of sibling and child nodes is never added together. If two budgets produce the same key for an account, only the one read last is applied.

**Conditions**

- The budgeted dimension value is a group of a tree dimension.

**Edge cases**

- Several nodes can each stay within the full amount while their combined spend is far above it.

**Porting notes**

- The separate older check in the Budget module sums actuals over the whole subtree, so the two checks disagree for group budgets. Decide which behaviour is intended.

**Open questions**

- Is per-node comparison for group budgets intended? It was read from the code and not run.

**Evidence** [budget_controller.py L135–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L135-L143) `BudgetValidation.build_budget_keys`; [budget_controller.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L116-L120) `BudgetValidation.get_child_nodes`; [budget_controller.py L163–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L163-L166) `BudgetValidation.build_item_keys`; [budget_controller.py L295–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L295-L302) `BudgetValidation.get_actual_expense`; [budget_controller.py L236–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L236-L239) `BudgetValidation.get_ordered_amount`; [budget_controller.py L267–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L267-L270) `BudgetValidation.get_requested_amount`; [budget.py L838–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L838-L850) `get_actual_expense`

---

<a id="e-acc-budget-396"></a>

### E-ACC-BUDGET-396 · Spend of one fiscal year is compared with a budget amount for the whole range

`calculation` · trigger `called-by:BudgetValidation.validate` · applies to Budget, GL Entry, Purchase Order, Material Request · confidence high

A budget is selected when the document date lies between its `budget_start_date` and `budget_end_date`, and its whole `budget_amount` is the annual limit used. Orders, requests and actuals are counted only within the fiscal year of the document date. For a budget spanning several fiscal years, the distribution rows divide `budget_amount` over the whole range, so spend from earlier years is not deducted while allocations from earlier years remain in the accumulated limit.

**Conditions**

- The budget range covers more than one fiscal year.

**Porting notes**

- For a single-year budget the two windows coincide. For longer budgets decide whether limits and spend should cover the same period.

**Open questions**

- Is `budget_amount` meant as a total for the range or as a yearly figure? The distribution code treats it as a total.

**Evidence** [budget_controller.py L207–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L207-L212) `BudgetValidation.get_budget_records`; [budget_controller.py L56–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L56-L56) `BudgetValidation.initialize_dict`; [budget_controller.py L234–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L234-L234) `BudgetValidation.get_ordered_amount`; [budget_controller.py L265–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L265-L265) `BudgetValidation.get_requested_amount`; [budget_controller.py L298–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L298-L301) `BudgetValidation.get_actual_expense`; [budget.py L335–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L335-L347) `Budget._regenerate_distribution`; [budget.py L349–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L349-L356) `Budget.get_budget_periods`

---

<a id="e-acc-budget-397"></a>

### E-ACC-BUDGET-397 · Cancellation during processing can raise a further invoice

`posting` · trigger `called-by:Subscription.process` · applies to Subscription, Sales Invoice, Purchase Invoice · confidence medium

Processing can cancel a subscription with `cancel_at_period_end` right after it has billed a period, and the cancellation raises its own final invoice ([E-ACC-BUDGET-382](/kb/rules/e-acc-budget-4/#e-acc-budget-382)) while the stored status is still Active and billing is not at the period beginning. When an `end_date` is passed by the next period, the period has not been advanced, so a second invoice from `current_invoice_start` to today covers the period just billed, provided today is not before that start. Without an early return the period is advanced first, so a run late enough for today to reach the new start raises an invoice for part of the following period.

**Conditions**

- `cancel_at_period_end` is set.
- The status is Active and `generate_invoice_at` is not the beginning of the period.
- Today is on or after `current_invoice_start`.

**Porting notes**

- Check whether the period is already billed before raising a final invoice.

**Open questions**

- Derived from reading the code; the case of period-end billing with an end date and period-end cancellation was not run and no test covering it was found.

**Evidence** [subscription.py L621–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L621-L636) `Subscription.process`; [subscription.py L641–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L641-L645) `Subscription.process`; [subscription.py L759–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L759-L769) `Subscription.cancel_subscription`; [subscription.py L535–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L535-L536) `Subscription.create_invoice`

---

<a id="e-acc-budget-398"></a>

### E-ACC-BUDGET-398 · A restart after the end date builds a period that ends before it starts

`state` · trigger `api:Subscription.restart_subscription` · applies to Subscription · confidence medium

In addition to [E-ACC-BUDGET-229](/kb/rules/e-acc-budget-2/#e-acc-budget-229), a restart does not check or change `end_date`. The new period is derived from the restart date and its end is then capped at `end_date`, so restarting after that date gives a current period whose end is earlier than its start. The restarted subscription is saved with status Active.

**Conditions**

- The subscription is Cancelled and has an `end_date` before the restart date.

**Refused when**

- Restarting a subscription that is not Cancelled is refused.

**Open questions**

- Whether another validation blocks such a save was not run; the end date validation reads the start date of the subscription, not the new period.

**Evidence** [subscription.py L780–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L780-L786) `Subscription.restart_subscription`; [subscription.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L195-L196) `Subscription.get_current_invoice_end`; [subscription.py L387–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L387-L400) `Subscription.validate_end_date`

---

<a id="e-acc-budget-399"></a>

### E-ACC-BUDGET-399 · Forcing an end-of-period subscription early bills before the period ends

`posting` · trigger `api:Subscription.force_fetch_subscription_updates` · applies to Subscription · confidence high

In addition to [E-ACC-BUDGET-230](/kb/rules/e-acc-budget-2/#e-acc-budget-230), for billing at the period end the forced run passes `current_invoice_end` as posting date even when today is still inside the period. That date equals the trigger, so an eligible period can be billed early. When the proration setting is on, the quantity price factor is taken from the days elapsed up to today, not up to the period end.

**Conditions**

- Today is on or after `current_invoice_start`.
- `generate_invoice_at` is the end of the period.

**Refused when**

- A current period that starts after today only shows a message and nothing is processed.

**Evidence** [subscription.py L796–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L796-L808) `Subscription.force_fetch_subscription_updates`; [subscription.py L820–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L820-L825) `get_prorata_factor`; [subscription.py L658–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L658-L672) `Subscription.can_generate_new_invoice`

---
