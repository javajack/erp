---
title: "E-ACC-BUDGET: rules 361 to 385"
description: "Rule catalogue for Budgets, subscriptions, dunning, statements and report templates, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Budgets, subscriptions, dunning, statements and report templates](/kb/accounting/e-acc-budget/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-budget-361"></a>

### E-ACC-BUDGET-361 · Choose layout and add account breakdown

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

The formatter lays the lines out as a single table when no section has more than one column segment, and side by side otherwise. When account details were requested, each line that has account details is followed directly by one detail line per account, inside the same segment. This happens after the lines were hidden or shown, so detail lines are not filtered again.

**Evidence** [financial_report_engine.py L1387–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1387-L1399) `DataFormatter.__init__`; [financial_report_engine.py L1432–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1432-L1444) `DataFormatter._expand_segments_with_details`; [financial_report_engine.py L1592–1593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1592-L1593) `SegmentOrganizer.is_single_segment`

---

<a id="e-acc-budget-362"></a>

### E-ACC-BUDGET-362 · Emit formatted rows and columns

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

For each section, rows are formatted position by position up to the longest segment, and every non-empty result is kept with the number of segments and the period keys. Columns are generated from the base financial statement columns, passing values as accumulated when the `accumulated_values` filter is 1 or absent, and shaped for the section with the most segments.

**Evidence** [financial_report_engine.py L1401–1404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1401-L1404) `DataFormatter.format_for_display`; [financial_report_engine.py L1406–1420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1406-L1420) `DataFormatter._format_rows`; [financial_report_engine.py L1422–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1422-L1430) `DataFormatter._generate_columns`; [financial_report_engine.py L1595–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1595-L1604) `SegmentOrganizer.max_rows`

---

<a id="e-acc-budget-363"></a>

### E-ACC-BUDGET-363 · Attach line presentation flags

`report` · trigger `called-by:SingleSegmentFormatter.format_row, MultiSegmentFormatter._add_segment_data` · applies to Financial Report Template · confidence high

A formatted line carries these flags when the source line has them: bold, italic, warn if negative, the field type and the color (both trimmed). A detail line is marked as detail and given the bullet prefix. A Blank Line is marked as blank. An Account Data line also carries its trimmed filter formula as `account_filters`.

**Evidence** [financial_report_engine.py L1489–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1489-L1496) `FormattingEngine.get_formatting`; [financial_report_engine.py L1453–1487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1453-L1487) `FormattingEngine.initialize_rules`; [financial_report_engine.py L1450–1451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1450-L1451) `FormattingEngine.__init__`

---

<a id="e-acc-budget-364"></a>

### E-ACC-BUDGET-364 · Split lines into sections

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

Lines that should be shown are read in order. A Section Break closes the current section if it holds any line, and its display name labels the next section. Break lines themselves are not output here. The last section is added if it holds lines or if no section exists yet. Sections with fewer segments than the widest one are padded with empty segments.

**Edge cases**

- Of consecutive section breaks only the last label is used, and a trailing break with no lines after it produces nothing.
- A break line that is itself hidden does not split.

**Evidence** [financial_report_engine.py L1515–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1515-L1545) `SegmentOrganizer._organize_into_sections`; [financial_report_engine.py L1502–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1502-L1513) `SegmentOrganizer.__init__`

---

<a id="e-acc-budget-365"></a>

### E-ACC-BUDGET-365 · Split a section into column segments

`report` · trigger `called-by:SegmentOrganizer._organize_into_sections` · applies to Financial Report Template · confidence high

Within a section each Column Break ends the current segment, if it has lines, and its display name labels the next one. A labelled section inserts a bold header line carrying the section label at the top of the first non-empty segment, and an empty spacer line at the top of every later non-empty segment so that rows stay aligned. A final segment is added if it has lines or if the section would otherwise have none.

**Evidence** [financial_report_engine.py L1547–1589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1547-L1589) `SegmentOrganizer._organize_into_segments`

---

<a id="e-acc-budget-366"></a>

### E-ACC-BUDGET-366 · Hide calculation-only and empty lines

`report` · trigger `called-by:SegmentOrganizer._organize_into_sections` · applies to Financial Report Template · confidence high

A Blank Line is always shown. Otherwise a line marked `hidden_calculation` is hidden. A line marked `hide_when_empty` is shown only if at least one of its numeric values has an absolute value greater than 0.01. All other lines are shown. Hidden lines were already computed and remain usable in formulas.

**Edge cases**

- A value of exactly 0.01 counts as empty.

**Evidence** [financial_report_engine.py L1606–1622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1606-L1622) `SegmentOrganizer._should_show_row`

---

<a id="e-acc-budget-367"></a>

### E-ACC-BUDGET-367 · Build the common cells of a line

`report` · trigger `called-by:SingleSegmentFormatter.format_row, MultiSegmentFormatter._add_segment_data` · applies to Financial Report Template · confidence high

A line's cells are: the account cell (the account of the line, else its display name), the display name, the account name and number, the list of child account names, the company currency, the indentation level (default 0), the report start and end dates, one value per period and a total. A period without a value shows an empty text. The total stays 0 unless the `accumulated_values` filter equals 0; then it is the sum of the period values, and for a line of field type Percent that sum divided by the number of periods.

**Formula**

total = sum of period values (non-numeric counting as 0); Percent lines: total = that sum / number of periods

**Evidence** [financial_report_engine.py L1639–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1639-L1677) `RowFormatterBase._get_values`; [financial_report_engine.py L1679–1683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1679-L1683) `RowFormatterBase._get_period_value`; [financial_report_engine.py L1626–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1626-L1629) `RowFormatterBase.__init__`

---

<a id="e-acc-budget-368"></a>

### E-ACC-BUDGET-368 · Format a single-segment report

`report` · trigger `called-by:DataFormatter._format_rows` · applies to Financial Report Template · confidence high

With one segment, each output row is the common cells of the line at that position merged with its presentation flags; a position beyond the segment gives nothing. The base columns are used unchanged except that the account column is left-aligned.

**Evidence** [financial_report_engine.py L1687–1698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1687-L1698) `SingleSegmentFormatter.format_row`; [financial_report_engine.py L1700–1705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1700-L1705) `SingleSegmentFormatter.get_columns`

---

<a id="e-acc-budget-369"></a>

### E-ACC-BUDGET-369 · Format a side-by-side report

`report` · trigger `called-by:DataFormatter._format_rows` · applies to Financial Report Template · confidence high

With several segments, one output row holds the lines of all segments at the same position. Each cell key is prefixed with the segment identifier, and a map of per-segment cells and presentation flags is kept under `segment_values`. A segment with no line at that position gets an empty account cell and empty period cells and is marked blank.

**Edge cases**

- The empty account cell of a missing line is keyed with account before the segment identifier, the reverse of the order used for filled cells.
- Presentation flags are stored only in the per-segment map, not in the prefixed cells.

**Evidence** [financial_report_engine.py L1709–1719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1709-L1719) `MultiSegmentFormatter.format_row`; [financial_report_engine.py L1742–1751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1742-L1751) `MultiSegmentFormatter._add_segment_data`; [financial_report_engine.py L1753–1758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1753-L1758) `MultiSegmentFormatter._add_empty_segment`; [financial_report_engine.py L148–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L148-L149) `SegmentData.id`

---

<a id="e-acc-budget-370"></a>

### E-ACC-BUDGET-370 · Build side-by-side columns

`report` · trigger `called-by:DataFormatter._generate_columns` · applies to Financial Report Template · confidence high

The base columns are repeated once per segment, each field name prefixed with the segment identifier. The account column is left-aligned and titled with the segment label, or with Account and the segment number counted from 1. When a segment has a label, its period column titles are prefixed with that label and a dash.

**Evidence** [financial_report_engine.py L1721–1740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1721-L1740) `MultiSegmentFormatter.get_columns`

---

<a id="e-acc-budget-371"></a>

### E-ACC-BUDGET-371 · Create account breakdown lines

`report` · trigger `called-by:DataFormatter._expand_segments_with_details` · applies to Financial Report Template · confidence high

For each account under a line, a detail line is created whose values are the account's values of the line's balance type (default Closing Balance) in period order; a reversed sign is already contained in them. Its label is the account number, a hyphen and the account name, or only the name when there is no number. It is indented one level deeper, italic and not bold, and inherits the field type, reverse sign, negative warning and hide-when-empty settings of the parent.

**Edge cases**

- A line without account details produces no detail lines.
- Accounts whose balances are all zero still get a detail line.

**Evidence** [financial_report_engine.py L1768–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1768-L1790) `DetailRowBuilder.build`; [financial_report_engine.py L1792–1816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1792-L1816) `DetailRowBuilder._create_detail_row_object`; [financial_report_engine.py L90–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L90-L91) `AccountData.get_values_by_type`

---

<a id="e-acc-budget-372"></a>

### E-ACC-BUDGET-372 · Build the report chart

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

The chart takes the processed lines marked `include_in_charts`, excluding Blank Line, Column Break and Section Break. Each gives a dataset named by its display name, with every period value converted to a number rounded to 2 decimals and missing periods as 0.0. A dataset that is all zero is left out, and with no dataset there is no chart. The chart is a bar chart when `accumulated_values` is falsy or there is at most one period, and a line chart otherwise; it is typed as currency in the company currency.

**Edge cases**

- Lines hidden from the table can still appear in the chart.
- The chart uses the values from before the growth view transformation.

**Evidence** [financial_report_engine.py L1827–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1827-L1870) `ChartDataGenerator.generate`; [financial_report_engine.py L1820–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1820-L1825) `ChartDataGenerator.__init__`

---

<a id="e-acc-budget-373"></a>

### E-ACC-BUDGET-373 · Apply the growth view to formatted rows

`report` · trigger `report:Balance Sheet, Profit and Loss Statement, Cash Flow, Custom Financial Statement (when the report template filter is set)` · applies to Financial Report Template · confidence high

In the Growth view each formatted row that is not marked blank is transformed. A side-by-side row is transformed segment by segment, skipping blank segments, and each result is written both to the segment map and to the prefixed cell. A single row is updated in place. The total is not recalculated.

**Evidence** [financial_report_engine.py L1879–1887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1879-L1887) `GrowthViewTransformer.transform`; [financial_report_engine.py L1874–1877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1874-L1877) `GrowthViewTransformer.__init__`; [financial_report_engine.py L1908–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1908-L1909) `GrowthViewTransformer._transform_single_row`; [financial_report_engine.py L1911–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1911-L1920) `GrowthViewTransformer._transform_segmented_row`; [financial_report_engine.py L345–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L345-L348) `FinancialReportEngine.apply_view_transformation`

---

<a id="e-acc-budget-374"></a>

### E-ACC-BUDGET-374 · Compute period-over-period growth

`calculation` · trigger `called-by:GrowthViewTransformer._compute_growth_values` · applies to Financial Report Template · confidence high

The first period keeps its value. Each later period that has a value is replaced by its growth against the original value of the period before, a missing previous value counting as 0. With a previous value of 0 the growth is 100.0 if the current value is positive and 0.0 otherwise. Otherwise it is the difference divided by the absolute previous value, times 100, rounded to 2 decimals. Periods with no value or an empty one are left as they are.

**Formula**

growth = (current - previous) / |previous| * 100

**Evidence** [financial_report_engine.py L1889–1906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1889-L1906) `GrowthViewTransformer._compute_growth_values`; [financial_report_engine.py L1922–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1922-L1931) `GrowthViewTransformer._calculate_growth`

**Tests cited** `TestFinancialQueryBuilder.test_pl_pcv_exclusion_and_growth_view_year_over_year`

---

<a id="e-acc-budget-375"></a>

### E-ACC-BUDGET-375 · Set up spreadsheet export styles

`report` · trigger `api:spreadsheet export of a financial statement report (report module hook get_xlsx_styles)` · applies to Financial Report Template · confidence high

Template styling of a spreadsheet export applies only when the report filters name a `report_template`; otherwise the function returns nothing. Default styles are applied without currency formatting, the company currency is used for every amount, and each column of type Currency is given that currency's number format.

**Evidence** [financial_report_engine.py L1946–1966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1946-L1966) `get_xlsx_styles`; [financial_report_engine.py L1985–1990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1985-L1990) `get_xlsx_styles`; [custom_financial_statement.py L4–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/custom_financial_statement/custom_financial_statement.py#L4-L7) `<module>`; [query_report.py L821–837](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/query_report.py#L821-L837) `get_xlsx_styles`

---

<a id="e-acc-budget-376"></a>

### E-ACC-BUDGET-376 · Style exported cells line by line

`report` · trigger `api:spreadsheet export of a financial statement report (report module hook get_xlsx_styles)` · applies to Financial Report Template · confidence medium

The total row, when present, is not styled. In side-by-side rows the settings of the cell's segment override the row's. Cells without a value and non-account cells of blank lines are skipped. An account cell gets the bullet prefix format for detail lines and, in side-by-side rows, its own indentation when above 0. Another cell takes the line's field type format when it differs from the column's and is Int, Float, Percent or Currency. Bold and italic are applied as flagged. A negative numeric cell of a line that warns on negatives is colored red (#dc3545); otherwise the line color, if any, is applied.

**Edge cases**

- For a detail line the prefix variable is not reassigned, so the prefix left from the previous account cell is used, or the default bullet when that was empty.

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

<a id="e-acc-budget-378"></a>

### E-ACC-BUDGET-378 · Report the first fault of an account filter

`validation` · trigger `validate, and called-by:FilterExpressionParser.build_condition` · applies to Financial Report Template · confidence high

The direct filter check reads the row's formula as JSON and checks its structure against the allowed Account columns, passing on the row's `advanced_filtering` flag, whatever the row's data source is. A structure problem or a JSON parse failure becomes one error on the row, prefixed with the account filter label. Only the first structure problem found is reported.

**Refused when**

- A structure problem is reported as an error of the row.
- Text that is not valid JSON is reported as an invalid format with the parser's reason.

**Evidence** [financial_report_validation.py L420–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L420-L457) `AccountFilterValidator.validate_filter`; [financial_report_validation.py L499–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_validation.py#L499-L503) `AccountFilterValidator._validate_filter_structure`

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

The dispatcher requires permission on the Process Statement Of Accounts type. It selects documents with automatic email enabled, first for General Ledger whose `to_date` is today or earlier and then for Accounts Receivable whose `posting_date` is today or earlier, each with `start_date` either not set or not after today. Each selected document is sent as a scheduled run, which lets the sending step move its dates forward. The method returns true even when nothing was selected.

**Refused when**

- A user without permission on the document type is refused.

**Edge cases**

- The selection is a permission-filtered list query, so only documents visible to the caller are sent.
- An error while sending one document is not caught, so the documents after it are not processed in that run.

**Evidence** [process_statement_of_accounts.py L609–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L609-L620) `send_auto_email`

---

<a id="e-acc-budget-381"></a>

### E-ACC-BUDGET-381 · Look up customer emails with access and billing checks

`validation` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.get_customer_emails; client: customer row of Process Statement Of Accounts; called-by:fetch_customers` · applies to Process Statement Of Accounts, Customer · confidence high

The lookup first requires read permission on the named Customer. It takes the email of a billing contact linked to that customer. When there is none, the default combined mode refuses with a missing billing email message, while the billing-only mode returns an empty text. When a user picks a customer in a statement row, the form calls the combined mode and writes the primary and billing emails into the row.

**Refused when**

- A user without read permission on the Customer is refused.
- In combined mode, a customer without a billing contact email is refused and named.

**Edge cases**

- The bulk fetch uses the billing-only mode, so it never refuses for a missing billing email.

**Evidence** [process_statement_of_accounts.py L491–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L491-L527) `get_customer_emails`; [process_statement_of_accounts.js L184–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L184-L204) `<module>`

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

<a id="e-acc-budget-383"></a>

### E-ACC-BUDGET-383 · Restart a cancelled subscription

`state` · trigger `api:erpnext.accounts.doctype.subscription.subscription.Subscription.restart_subscription (form button after confirmation)` · applies to Subscription · confidence high

Only a Cancelled subscription can be restarted. The status is set to Active, `cancelation_date` is cleared and the billing period is recalculated from the supplied posting date or, without one, from today; a trial end later than the subscription start still overrides that date. The subscription is saved. Earlier invoices are neither deleted nor unlinked.

**Refused when**

- Restarting a subscription that is not Cancelled is refused.

**Evidence** [subscription.py L773–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L773-L786) `Subscription.restart_subscription`; [subscription.py L148–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L148-L151) `Subscription.get_current_invoice_start`; [subscription.js L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L74-L82) `<module>`

---

<a id="e-acc-budget-384"></a>

### E-ACC-BUDGET-384 · Force processing at the trigger date of the current period

`automation` · trigger `api:erpnext.accounts.doctype.subscription.subscription.Subscription.force_fetch_subscription_updates (form button)` · applies to Subscription · confidence high

If today is before `current_invoice_start`, the user is told that future subscriptions cannot be processed and nothing happens. Otherwise a processing date is chosen from `generate_invoice_at`: the period start for billing at the beginning, the period end for billing at the end, and the start less `number_of_days` days for billing days before. The normal processing routine then runs with that date and keeps all its eligibility checks.

**Edge cases**

- For any other billing mode the processing date stays empty, which processing treats as today.
- The button is offered only on saved subscriptions that are not Cancelled.

**Evidence** [subscription.py L788–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L788-L808) `Subscription.force_fetch_subscription_updates`; [subscription.js L91–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L91-L97) `<module>`; [subscription.js L31–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.js#L31-L55) `<module>`; [subscription.py L290–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/subscription/subscription.py#L290-L293) `Subscription.period_has_passed`

---

<a id="e-acc-budget-385"></a>

### E-ACC-BUDGET-385 · Refuse a sales person fetch that finds no customer

`validation` · trigger `api:erpnext.accounts.doctype.process_statement_of_accounts.process_statement_of_accounts.fetch_customers (form button)` · applies to Process Statement Of Accounts · confidence high

When customers are fetched for a Sales Person and the team lookup returns none, the request is refused. The other sources (Sales Partner, Customer Group and Territory) do not refuse here and can return an empty list, which the form then reports as no customers found without clearing the table. When the list is not empty, the form replaces the customer table with it.

**Refused when**

- A Sales Person selection without any customer is refused.

**Evidence** [process_statement_of_accounts.py L455–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L455-L470) `fetch_customers`; [process_statement_of_accounts.js L154–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.js#L154-L175) `<module>`

---
