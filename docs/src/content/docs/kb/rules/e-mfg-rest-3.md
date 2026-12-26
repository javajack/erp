---
title: "E-MFG-REST: rules 244 to 371"
description: "Rule catalogue for Remaining manufacturing documents and reports, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Remaining manufacturing documents and reports](/kb/manufacturing/e-mfg-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-rest-244"></a>

### E-MFG-REST-244 · Required quantity scaled to actual output

`calculation` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

Each work order row is followed by its material rows. A material's required quantity is scaled by produced quantity over the expected output, where expected output is the ordered `qty` reduced by the BOM `process_loss_percentage`; if that is zero the ordered quantity is used.

**Formula**

required = required_qty * produced_qty / (qty * (1 - loss% / 100))

**Evidence** [bom_variance_report.py L83–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L83-L94) `get_data`; [bom_variance_report.py L97–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L97-L105) `get_planned_loss_percentage`

**Tests cited** `TestBOMVarianceReport.test_planned_process_loss_is_not_excess_consumption`

---

<a id="e-mfg-rest-245"></a>

### E-MFG-REST-245 · Work order materials for the variance report

`report` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

Material rows are the Work Order Item rows of the listed orders in row order, each given its consumed quantity and raw material code.

**Evidence** [bom_variance_report.py L117–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L117-L131) `get_materials_by_work_order`; [bom_variance_report.py L134–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L134-L144) `set_consumed_qty`

---

<a id="e-mfg-rest-246"></a>

### E-MFG-REST-246 · Consumed quantity per material row

`calculation` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

Consumption is the `transfer_qty` of source-warehouse rows in submitted Manufacture and Material Consumption for Manufacture entries, counted under `original_item` when set. It is shared among rows of the same item in proportion to `required_qty`, the last row taking the remainder.

**Edge cases**

- The split uses the unscaled `required_qty` of the work order rows; when those add up to zero the last row takes everything. Consumption of an item that is on no Work Order Item row is not shown.

**Evidence** [bom_variance_report.py L134–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L134-L144) `set_consumed_qty`; [work_order.py L3864–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3864-L3886) `get_consumed_qty_by_work_order`; [work_order.py L3911–3918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3911-L3918) `split_item_qty`; [work_order.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L61-L61) `<module>`; [work_order.py L3912–3918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3912-L3918) `split_item_qty`; [work_order.py L3890–3897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3890-L3897) `distribute_over_rows`; [bom_variance_report.py L83–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L83-L91) `get_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-247"></a>

### E-MFG-REST-247 · Work order picker of the variance report

`integration` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

The picker lists submitted Work Orders with `produced_qty` above 0 that the user is permitted to see and whose name starts with the typed text, in name order with paging, narrowed by `bom_no` when given.

**Evidence** [bom_variance_report.py L149–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L149-L162) `get_work_orders`; [bom_variance_report.py L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L108-L114) `get_work_order_query`

**Tests cited** `TestBOMVarianceReport.test_work_order_search_follows_permissions`

---

<a id="e-mfg-rest-248"></a>

### E-MFG-REST-248 · Cost of Poor Quality preconditions and columns

`validation` · trigger `report:Cost of Poor Quality Report` · applies to Cost of Poor Quality Report · confidence high

A From date after the To date is refused. Columns are job card, work order, item, item name, operation, serial number, batch, workstation, operating cost and total time in minutes.

**Refused when**

- Refused when the From date is later than the To date.

**Evidence** [cost_of_poor_quality_report.py L17–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L17-L19) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [cost_of_poor_quality_report.py L143–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L143-L195) `get_columns`

---

<a id="e-mfg-rest-249"></a>

### E-MFG-REST-249 · Corrective job cards and their cost

`calculation` · trigger `report:Cost of Poor Quality Report` · applies to Cost of Poor Quality Report · confidence high

Nothing is listed unless some Operation is flagged `is_corrective_operation`. Submitted Job Cards with `is_corrective_job_card` are read with operating cost equal to `hour_rate` times `total_time_in_mins` divided by 60.

**Edge cases**

- The job card query adds no user permission filter.

**Formula**

operating_cost = hour_rate * total_time_in_mins / 60

**Evidence** [cost_of_poor_quality_report.py L22–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L22-L55) `get_data`; [cost_of_poor_quality_report.py L36–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L36-L55) `get_data`

---

<a id="e-mfg-rest-250"></a>

### E-MFG-REST-250 · Cost of Poor Quality filters

`report` · trigger `report:Cost of Poor Quality Report` · applies to Cost of Poor Quality Report · confidence high

Job card name, work order, workstation, company, batch and production item match exactly; serial number matches as a substring. An `operation` filter restricts to that operation; without it no operation restriction is applied to the job cards. A date filter keeps cards having a time log that overlaps the window.

**Evidence** [cost_of_poor_quality_report.py L26–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L26-L29) `get_data`; [cost_of_poor_quality_report.py L63–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L63-L87) `append_filters`; [cost_of_poor_quality_report.py L90–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L90-L102) `get_overlapping_time_logs`

---

<a id="e-mfg-rest-251"></a>

### E-MFG-REST-251 · Exact serial number match

`report` · trigger `report:Cost of Poor Quality Report` · applies to Cost of Poor Quality Report · confidence high

After the substring match, only cards whose serial number list (split on commas and new lines) contains the value are kept.

**Evidence** [cost_of_poor_quality_report.py L56–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L56-L57) `get_data`; [cost_of_poor_quality_report.py L139–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L139-L140) `keep_exact_serial_no`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

**Tests cited** `TestCostOfPoorQualityReport.test_serial_filter_matches_whole_serial_nos`

---

<a id="e-mfg-rest-252"></a>

### E-MFG-REST-252 · Time and cost limited to the date window

`calculation` · trigger `report:Cost of Poor Quality Report` · applies to Cost of Poor Quality Report · confidence high

With a date filter, each card's time logs that have both times are cut to the window and empty pieces dropped. Overlapping pieces are merged before counting minutes. Total time is rounded to 2 decimals and cost is `hour_rate` times the unrounded minutes divided by 60; a card without pieces shows 0.

**Evidence** [cost_of_poor_quality_report.py L58–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L58-L59) `get_data`; [cost_of_poor_quality_report.py L105–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L105-L130) `clip_to_date_range`; [cost_of_poor_quality_report.py L133–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L133-L136) `clip_time_log`; [job_card.py L2621–2646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2621-L2646) `get_workstation_minutes`

**Tests cited** `TestCostOfPoorQualityReport.test_date_filter_costs_only_the_time_inside_the_range`, `TestCostOfPoorQualityReport.test_date_filter_counts_parallel_operators_once`, `TestCostOfPoorQualityReport.test_date_filter_skips_open_time_logs`

---

<a id="e-mfg-rest-253"></a>

### E-MFG-REST-253 · Downtime Analysis selection and hours

`calculation` · trigger `report:Downtime Analysis` · applies to Downtime Analysis report · confidence high

The Downtime Analysis report turns the From and To filters into date-times and then refuses a From later than To. It lists the `Downtime Entry` records whose `from_time` is strictly before the To value and whose `to_time` is strictly after the From value, optionally for one `workstation`, using the permission-checked list call with no row limit. For each record the `downtime` value is recalculated as the hours between the later of `from_time` and the From value and the earlier of `to_time` and the To value, rounded to 6 decimals; the stored `downtime` value is not used in the result.

**Conditions**

- The overlap tests are strict, so an entry that only touches a window boundary is not listed.

**Refused when**

- Refused when the From date is later than the To date; the user is told From Date must be before To Date.

**Edge cases**

- A missing From or To filter is replaced by the current moment, because the date-time conversion of an empty value returns now; with both missing only entries running at this instant are listed. The screen makes both filters mandatory, so this concerns callers such as dashboard charts.
- The shipped `Dashboard Chart` record of this report carries fixed filters for June to July 2020, while the chart built by the dashboard fixtures passes an empty filter set (rule [E-MFG-REST-116](/kb/rules/e-mfg-rest-1/#e-mfg-rest-116)).

**Open questions**

- Which of the two dashboard chart definitions is in force on a given installation.

**Formula**

hours = round((min(to_time, to_date) - max(from_time, from_date)) in seconds / 3600, 6)

**Evidence** [downtime_analysis.py L12–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.py#L12-L17) `execute`; [downtime_analysis.py L20–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.py#L20-L50) `get_data`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [data.py L367–369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L367-L369) `time_diff_in_hours`; [data.py L165–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L165-L166) `get_datetime`; [last_month_downtime_analysis.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_chart/last_month_downtime_analysis/last_month_downtime_analysis.json#L1-L27) `<module>`; [dashboard_fixtures.py L135–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L135-L147) `get_charts`

**Tests cited** `TestDowntimeAnalysis.test_downtime_is_computed_in_hours`, `TestDowntimeAnalysis.test_entry_crossing_the_range_is_clipped`, `TestDowntimeAnalysis.test_reversed_date_range_is_refused`, `TestDowntimeAnalysis.test_workstation_filter_scopes_rows`

---

<a id="e-mfg-rest-254"></a>

### E-MFG-REST-254 · Downtime Analysis chart

`report` · trigger `report:Downtime Analysis` · applies to Downtime Analysis report · confidence high

The Downtime Analysis chart is a bar chart with one bar per `workstation`, the labels being the distinct workstations of the rows in ascending name order. For each workstation the report adds up the row `downtime` hours, rounding every row to 2 decimals before adding; the total itself is not rounded again. The single data series is the machine downtime.

**Edge cases**

- With no rows the chart is returned with no labels and no values.

**Formula**

bar(workstation) = sum(round(row downtime, 2))

**Evidence** [downtime_analysis.py L53–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.py#L53-L72) `get_chart_data`

**Tests cited** `TestDowntimeAnalysis.test_chart_aggregates_downtime_per_workstation`

---

<a id="e-mfg-rest-255"></a>

### E-MFG-REST-255 · Downtime Analysis columns

`report` · trigger `report:Downtime Analysis` · applies to Downtime Analysis report · confidence high

The Downtime Analysis columns are the entry, machine (`workstation`), operator, `from_time`, `to_time`, downtime in hours, `stop_reason` and `remarks`. The report definition has `add_total_row` set, so a total row is appended to the table, and it is open to the roles System Manager, Manufacturing User and Manufacturing Manager.

**Evidence** [downtime_analysis.py L75–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.py#L75-L103) `get_columns`; [downtime_analysis.json L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.json#L1-L33) `<module>`

---

<a id="e-mfg-rest-256"></a>

### E-MFG-REST-256 · Forecast report setup

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

The Exponential Smoothing Forecasting report first refuses a From date later than the To date. The history source is the document type in `based_on_document`, and its item table is that name followed by the word Item. The measure is `qty` when `based_on_field` is Qty and `amount` for any other value; quantities are shown as Float and amounts as Currency in the company currency of the `company` filter. The report then builds the history buckets, the forecast, the rows, the total row, the columns, the chart and the summary, in that order.

**Steps**

1. Bucket the history by period.
2. Compute the forecast per row.
3. Build rows and the total row.
4. Build columns, then the chart, then the summary (the summary uses lists that the chart step fills).

**Refused when**

- Refused when the From date is later than the To date.

**Edge cases**

- The server does not check the values of `smoothing_constant` or `no_of_years`; the allowed choices exist only in the screen filters (rule [E-MFG-REST-092](/kb/rules/e-mfg-rest-1/#e-mfg-rest-092)).

**Porting notes**

- The report is open to the roles listed in its definition: Manufacturing User, Stock User, Manufacturing Manager, Stock Manager, Sales Manager and Sales User.

**Evidence** [exponential_smoothing_forecasting.py L15–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L15-L18) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [exponential_smoothing_forecasting.py L45–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L45-L52) `ForecastingReport.__init__`; [exponential_smoothing_forecasting.py L54–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L54-L64) `ForecastingReport.execute_report`; [exponential_smoothing_forecasting.json L1–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.json#L1-L41) `<module>`; [exponential_smoothing_forecasting.js L40–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.js#L40-L90) `<module>`

---

<a id="e-mfg-rest-257"></a>

### E-MFG-REST-257 · Forecast history periods and averages

`calculation` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

The history window starts at `from_date` minus `no_of_years` whole years and ends at `to_date`, and is cut into periods of the chosen `periodicity` without regard to fiscal years. Each history line is added, as `qty` or `amount`, to the period whose start and end dates include its document date, per pair of item code and warehouse. The average of a pair is the sum of its period values divided by the number of periods whose value is not zero; negative periods count, and a pair with no non-zero period has no average.

**Steps**

1. For Monthly, the first period ends on the last day of the month of the window start; for the other periodicities each period is 3, 6 or 12 months from its start.
2. Each next period starts the day after the previous one ends; the last is cut at the window end.
3. Each period is keyed by the month and year of its end date, with the day added when that key repeats.

**Edge cases**

- History older than the window start is still read; such a line creates or joins a row but is added to no period, so a pair with only old history appears as a row of zeros.
- Missing amounts or quantities count as zero.
- Return documents with negative quantities reduce the period value.

**Formula**

avg = sum(period values) / count(periods with a non-zero value)

**Evidence** [exponential_smoothing_forecasting.py L66–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L66-L101) `ForecastingReport.prepare_periodical_data`; [financial_statements.py L236–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L236-L258) `get_period_list`; [financial_statements.py L260–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L260-L278) `get_period_list`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-258"></a>

### E-MFG-REST-258 · Forecast history selection

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

Read permission on the source document type is required. The history is every line of submitted documents of the `company` dated strictly before `from_date`, with no lower date limit, restricted to the documents the user is permitted to see. The document date is `posting_date` for Delivery Note and Sales Invoice and `transaction_date` otherwise, the quantity is the line `stock_qty` and the amount is the line `base_amount` in company currency. An `item_code` filter restricts the item, and a `warehouse` filter restricts the line warehouse to that warehouse and all of its descendants, whatever the user's permissions on those warehouses.

**Refused when**

- Refused without read permission on the source document type.

**Edge cases**

- The query does not filter on return flags or on document status fields other than submission, so returns and closed documents are included.
- Lines without a warehouse form their own row and are excluded when a `warehouse` filter is set.

**Evidence** [exponential_smoothing_forecasting.py L103–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L103-L146) `ForecastingReport.get_data_for_forecast`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

**Tests cited** `TestExponentialSmoothingForecasting.test_report_follows_document_permissions`, `TestExponentialSmoothingForecasting.test_select_only_access_does_not_show_invoice_figures`

---

<a id="e-mfg-rest-259"></a>

### E-MFG-REST-259 · Exponential smoothing step

`calculation` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

For each item and warehouse row the report walks the periods in order. The first period with a non-zero value receives as forecast the row average `avg`, or that period's value when the average is zero. Every later period receives the previous forecast plus `smoothing_constant` times the difference between the previous actual and the previous forecast. For a period starting on or after `from_date` the actual carried forward is its own forecast, so the forecast stays flat from the second future period on; for an earlier period it is the period's value, taken as zero when it has none. No rounding is applied.

**Edge cases**

- Periods before the first non-zero value have no forecast.
- A forecast that computes to exactly zero is stored but not carried into the chain, so every later period repeats the same calculation from the last non-zero step and is also zero.
- Forecasts can be negative when history is negative.

**Formula**

F(t) = F(prev) + smoothing_constant * (A(prev) - F(prev)); A = F for periods on or after from_date, else the period value

**Evidence** [exponential_smoothing_forecasting.py L22–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L22-L41) `ExponentialSmoothingForecast.forecast_future_data`

**Tests cited** `TestExponentialSmoothingForecasting.test_future_forecast_stays_flat`

---

<a id="e-mfg-rest-260"></a>

### E-MFG-REST-260 · Forecast rows

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

The report emits one row per pair of item code and warehouse found in the history, in the order the pairs were first met in the unsorted query result. When the history is empty there are no rows.

**Edge cases**

- A row keeps the fields of the first history line of its pair, plus the period values, forecasts and average.

**Evidence** [exponential_smoothing_forecasting.py L148–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L148-L155) `ForecastingReport.prepare_final_data`

---

<a id="e-mfg-rest-261"></a>

### E-MFG-REST-261 · Forecast total row

`calculation` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

When there is at least one row, one more row labelled Total Quantity in `item_code` is appended. For every period it holds the sum over all rows of the period value and of the forecast, a missing figure counting as zero; no rounding is applied. The label is the same when the report is based on amounts.

**Edge cases**

- The total row has no warehouse.
- With no rows no total row is added.

**Evidence** [exponential_smoothing_forecasting.py L157–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L157-L175) `ForecastingReport.add_total`

---

<a id="e-mfg-rest-262"></a>

### E-MFG-REST-262 · Forecast columns

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

The columns are item code and warehouse, followed by period columns. With Yearly, Half-Yearly or Quarterly `periodicity` every period has a column of width 180; with Monthly only periods starting on or after `from_date` have one, of width 100. A period starting on or after `from_date` shows the forecast field and its label is marked as a forecast; an earlier period shows the historical value. Period columns are Float or Currency according to the measure and default to 0.

**Edge cases**

- There is no item name column.
- In Monthly view no history columns are shown at all.

**Evidence** [exponential_smoothing_forecasting.py L177–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L177-L218) `ForecastingReport.get_columns`

---

<a id="e-mfg-rest-263"></a>

### E-MFG-REST-263 · Forecast chart

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

When there are rows, a line chart is built from the total row, with every period as a label. The demand series holds the total values of periods starting before `from_date` only, and the forecast series holds the total forecast of all periods. With no rows no chart is returned.

**Evidence** [exponential_smoothing_forecasting.py L220–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L220-L252) `ForecastingReport.get_chart_data`

---

<a id="e-mfg-rest-264"></a>

### E-MFG-REST-264 · Forecast summary figures

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

When there are rows, the summary shows three figures taken from the total row: total past demand (sum of values of periods starting before `from_date`), total past forecast (sum of forecasts of those periods) and total future forecast (sum of forecasts of the other periods, marked green). Each carries the company currency and the Float or Currency data type of the measure, without rounding. With no rows no summary is returned.

**Evidence** [exponential_smoothing_forecasting.py L254–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L254-L278) `ForecastingReport.get_summary_data`; [exponential_smoothing_forecasting.py L230–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L230-L241) `ForecastingReport.get_chart_data`

---

<a id="e-mfg-rest-265"></a>

### E-MFG-REST-265 · Job Card Summary selection

`report` · trigger `report:Job Card Summary` · applies to Job Card Summary report · confidence high

The Job Card Summary report refuses a From date later than the To date. It lists, with the user's permissions and no row limit, the `Job Card` records whose `docstatus` is below 2 (draft and submitted) and whose `posting_date` lies between the two dates. The work order and production item filters accept several values; `workstation`, `operation`, `status` and `company` must match exactly. Each row shows the earliest `from_time` and the latest `to_time` of the card's time logs, while `total_time_in_mins` and `total_completed_qty` are the values stored on the card.

**Conditions**

- The time logs are read only when at least one job card matched; a card without time logs has no from and to time.

**Refused when**

- Refused when the From date is later than the To date; the user is told From Date must be before To Date.

**Edge cases**

- Cancelled job cards are never listed.
- The time log dates are not limited to the report dates.

**Porting notes**

- The list call passes no order, so rows come in the document type's default order.

**Evidence** [job_card_summary.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L13-L20) `execute`; [job_card_summary.py L23–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L23-L79) `get_data`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestJobCardSummary.test_job_cards_are_listed`, `TestJobCardSummary.test_status_filter`, `TestJobCardSummary.test_operation_filter_scopes_rows`, `TestJobCardSummary.test_date_filter_excludes_out_of_range`

---

<a id="e-mfg-rest-266"></a>

### E-MFG-REST-266 · Job Card Summary chart

`calculation` · trigger `report:Job Card Summary` · applies to Job Card Summary report · confidence high

The Job Card Summary chart is a bar chart over monthly periods. The first period starts on the first day of the month of the From date, each period runs one month, and the last ends on the To date. Each listed card is counted in the period containing its `posting_date`, as Completed when its `status` is Completed and as Open for every other status. Periods are labelled with month and year, and a period without cards shows zero.

**Steps**

1. The report sets the period frequency to Monthly, replacing any value passed in.
2. It builds the periods, then counts the listed rows into them.

**Edge cases**

- Because the rows are already limited to the report dates, the first period does not count cards dated before the From date.
- When no card matches, the chart is still built with zero counts.

**Evidence** [job_card_summary.py L82–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L82-L97) `get_chart_data`; [job_card_summary.py L100–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L100-L121) `prepare_chart_data`; [stock_analytics.py L76–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L76-L99) `get_period_date_ranges`; [stock_analytics.py L126–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L126-L140) `get_period`

**Tests cited** `TestJobCardSummary.test_chart_includes_period_boundaries_and_empty_months`, `TestJobCardSummary.test_chart_respects_job_card_permissions`

---

<a id="e-mfg-rest-267"></a>

### E-MFG-REST-267 · Job Card Summary columns

`report` · trigger `report:Job Card Summary` · applies to Job Card Summary report · confidence high

The Job Card Summary columns are job card, `posting_date`, then `status` only when no status filter is set, work order, production item, item name, `workstation`, `operation`, `total_completed_qty`, `from_time`, `to_time` and `total_time_in_mins` labelled as time required in minutes. The report definition has `add_total_row` set, so a total row is appended, and it is open to the roles Manufacturing User, Stock User, Manufacturing Manager and Stock Manager.

**Evidence** [job_card_summary.py L124–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L124-L189) `get_columns`; [job_card_summary.json L1–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.json#L1-L38) `<module>`

---

<a id="e-mfg-rest-268"></a>

### E-MFG-REST-268 · MRP run order

`automation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The Material Requirements Planning Report refuses a From date later than the To date, builds the rows and chart and then the columns. The run builds the time buckets, reads the schedule demand and the items planned, adds sales forecast demand, loads item data and BOM component trees, reads stock balances, adds sales order demand beyond the schedule, reads open work orders, purchase and subcontracting orders and component sales orders, and finally nets the rows. The quantity precision `qty_precision` is that of the Master Production Schedule Item `planned_qty` field.

**Settings**

- The precision of `planned_qty` comes from the field's own precision if set, else the system default `float_precision`, else 3.

**Refused when**

- Refused when the From date is later than the To date; the user is told From Date must be before To Date.

**Edge cases**

- The supply, demand and safety-stock state is rebuilt on every run; nothing is stored in any document.

**Evidence** [material_requirements_planning_report.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L29-L35) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [material_requirements_planning_report.py L39–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L39-L41) `MaterialRequirementsPlanningReport.__init__`; [material_requirements_planning_report.py L43–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L43-L63) `MaterialRequirementsPlanningReport.generate_mrp`; [meta.py L942–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L942-L954) `get_field_precision`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-269"></a>

### E-MFG-REST-269 · Demand from the Master Production Schedule

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The report reads the item lines of Master Production Schedules whose `delivery_date` lies between the report's From and To dates (bounds included), ordered by delivery date. Each filter is applied only when given: `warehouse` must equal the schedule's `parent_warehouse` exactly, `mps` selects the schedule and `item_code` the line item. Each line's `planned_qty` is converted to stock units by multiplying it with the conversion factor of the line `uom` for the item (1.0 when the unit is the stock unit or no factor is found).

**Edge cases**

- A group warehouse is not expanded to its descendants here, unlike the other reads of the report.
- There is no company or document status filter.
- The rows carry the schedule's parent warehouse but no line warehouse.

**Porting notes**

- The same read is repeated with other date bounds when forecasts are consumed (rule [E-MFG-REST-312](/kb/rules/e-mfg-rest-3/#e-mfg-rest-312)).

**Formula**

planned_qty (stock units) = planned_qty * conversion factor(item, uom)

**Evidence** [material_requirements_planning_report.py L854–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L854-L901) `MaterialRequirementsPlanningReport.get_mps_data`; [material_requirements_planning_report.py L1618–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1618-L1619) `get_uom_conversion_factor`; [get_item_details.py L1887–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1887-L1915) `get_conversion_factor`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_mps_qty_in_another_uom_is_ordered_in_that_uom`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-270"></a>

### E-MFG-REST-270 · Items planned by MRP

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The planned items are the distinct item codes of the schedule rows, in order of first appearance. When an `mps` filter is set, all item codes of the Sales Forecast named on that schedule are appended, without removing duplicates. The appended forecast items are not limited by the report's dates, warehouse or `item_code` filter.

**Edge cases**

- Because the list also drives the sales order read, an `item_code` filter does not stop sales orders of other forecast items from appearing.
- A schedule without a forecast adds nothing.

**Evidence** [material_requirements_planning_report.py L903–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L903-L926) `MaterialRequirementsPlanningReport.get_items_from_mps`; [material_requirements_planning_report.py L92–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L92-L92) `MaterialRequirementsPlanningReport.add_non_planned_orders`

---

<a id="e-mfg-rest-271"></a>

### E-MFG-REST-271 · Unplanned sales order demand

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

When the run has planned items, the report reads lines of submitted Sales Orders that are not Closed, Completed or Stopped, for those items, with a line `delivery_date` within the report dates (bounds included) and, when a `warehouse` filter is set, in that warehouse (rule [E-MFG-REST-402](/kb/rules/e-mfg-rest-4/#e-mfg-rest-402)). The pending quantity of a line is `qty` minus `delivered_qty`, times `conversion_factor`. Sales orders listed in the schedule's own sales order table (`Production Plan Sales Order` rows whose parent is the `mps`) are read separately as already planned and are left out of the demand.

**Conditions**

- The list of planned items is not empty.

**Edge cases**

- The query has no company filter.
- Over-delivered lines give a negative pending quantity that reduces the total of the same item and date.
- Without an `mps` filter no sales order is treated as already listed.

**Evidence** [material_requirements_planning_report.py L65–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L65-L112) `MaterialRequirementsPlanningReport.add_non_planned_orders`; [material_requirements_planning_report.py L151–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L151-L156) `MaterialRequirementsPlanningReport.get_orders_to_skip`

---

<a id="e-mfg-rest-272"></a>

### E-MFG-REST-272 · Only demand beyond the schedule is added

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The schedule and forecast rows give a planned total of `planned_qty` per item and delivery date. The pending quantity of sales orders listed on the schedule is subtracted from that total, never taking it below zero, because those orders are what the schedule planned. The remaining planned total is then subtracted from the pending quantity of all other orders of the same item and date, and only a positive remainder becomes a new demand row, marked `is_adhoc`, with that quantity as `adhoc_qty`.

**Edge cases**

- The new row takes its warehouse and delivery date from the first order line of that item and date, and uses the item code as item name.
- Only `planned_qty` counts as planned: forecast quantity on a schedule or forecast row is not offset against sales orders, so both are demanded.

**Formula**

adhoc_qty = sum(pending of other orders) - max(sum(planned_qty) - sum(pending of listed orders), 0); row added only when &gt; 0

**Evidence** [material_requirements_planning_report.py L114–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L114-L126) `MaterialRequirementsPlanningReport.add_non_planned_orders`; [material_requirements_planning_report.py L128–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L128-L149) `MaterialRequirementsPlanningReport.get_demand_beyond_mps`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_order_outside_the_mps_is_kept_beside_its_planned_orders`, `TestMaterialRequirementsPlanningReport.test_sales_order_in_the_mps_is_not_added_again`

---

<a id="e-mfg-rest-273"></a>

### E-MFG-REST-273 · Stock balances used by MRP

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Stock balances are read from `Bin` for all finished and component items and summed per item: `actual_qty`, `reserved_stock`, `indented_qty`, `reserved_qty_for_production`, `reserved_qty_for_sub_contract`, `reserved_qty_for_production_plan`, `reserved_qty` and `projected_qty`. A `warehouse` filter restricts the sum to that warehouse (rule [E-MFG-REST-402](/kb/rules/e-mfg-rest-4/#e-mfg-rest-402)). The summed `reserved_stock` is then reduced by the work order reservation overlap (rule [E-MFG-REST-318](/kb/rules/e-mfg-rest-3/#e-mfg-rest-318)), not below zero, and the reservation release of rule [E-MFG-REST-275](/kb/rules/e-mfg-rest-3/#e-mfg-rest-275) is applied.

**Edge cases**

- An item without any `Bin` row has no balance entry, so it starts with no free stock.
- With no items the result is empty.
- The query has no company filter.

**Evidence** [material_requirements_planning_report.py L158–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L158-L203) `MaterialRequirementsPlanningReport.get_item_wise_bin_details`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_free_stock_counts_a_work_order_reservation_once`, `TestMaterialRequirementsPlanningReport.test_stock_reserved_in_wip_after_transfer_is_not_free`, `TestMaterialRequirementsPlanningReport.test_stock_committed_to_work_orders_is_not_on_hand`

---

<a id="e-mfg-rest-275"></a>

### E-MFG-REST-275 · Scheduled sales orders are released from reservations

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

When an `mps` filter is set and that schedule lists sales orders, every submitted line of those orders for a planned or component item gives a pending quantity of `qty` minus `delivered_qty`, times `conversion_factor`. A positive pending quantity is subtracted from the item's summed `reserved_qty` and added to its `projected_qty`. Netting uses neither of these two figures, so this adjustment does not change the free stock or any reported quantity.

**Conditions**

- An `mps` filter is set.
- There are items, the schedule lists sales orders and those orders have matching submitted lines.
- The item has a `Bin` balance entry.

**Edge cases**

- Lines with zero or negative pending quantity are skipped.
- The order lines are not filtered by warehouse or order status.

**Formula**

pending = (qty - delivered_qty) * conversion_factor; reserved_qty -= pending; projected_qty += pending

**Evidence** [material_requirements_planning_report.py L205–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L205-L239) `MaterialRequirementsPlanningReport.update_mps_data_with_bin_details`; [material_requirements_planning_report.py L1360–1369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1360-L1369) `get_free_stock`; [material_requirements_planning_report.py L558–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L558-L564) `MaterialRequirementsPlanningReport.add_bin_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-279"></a>

### E-MFG-REST-279 · Forecast merged into demand rows

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The daily forecast quantities are totalled per item and delivery date. When one or more schedule rows exist for the same item and date, the total is shared among them as their `sales_forecast_qty` (rule [E-MFG-REST-313](/kb/rules/e-mfg-rest-3/#e-mfg-rest-313)). Otherwise a new demand row is added with that `sales_forecast_qty`, the item code as item name, a `projected_qty` of 0, the report's `warehouse` filter as warehouse and no planned quantity. When there is no forecast data nothing is changed.

**Edge cases**

- Forecast rows are added after the list of planned items was built, so their items get item data only if already in that list (rule [E-MFG-REST-270](/kb/rules/e-mfg-rest-3/#e-mfg-rest-270)).
- An existing `sales_forecast_qty` that is missing counts as zero.

**Evidence** [material_requirements_planning_report.py L241–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L241-L276) `MaterialRequirementsPlanningReport.update_sales_forecast_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_forecast_is_counted_once_across_warehouse_rows`, `TestMaterialRequirementsPlanningReport.test_forecasts_of_one_date_are_added_before_splitting`, `TestMaterialRequirementsPlanningReport.test_daily_share_of_a_weekly_forecast_keeps_its_total`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-281"></a>

### E-MFG-REST-281 · MRP result assembly

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The detailed rows are computed and netted first, then filtered by material type (rule [E-MFG-REST-282](/kb/rules/e-mfg-rest-3/#e-mfg-rest-282)). The chart is built from the filtered rows, as a bucket chart when `show_in_bucket_view` is set and a per-date chart otherwise. In bucket view the filtered rows are then pivoted into one row per item (rule [E-MFG-REST-287](/kb/rules/e-mfg-rest-3/#e-mfg-rest-287)); otherwise they are returned as they are.

**Evidence** [material_requirements_planning_report.py L278–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L278-L286) `MaterialRequirementsPlanningReport.get_mrp_data`; [material_requirements_planning_report.py L305–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L305-L311) `MaterialRequirementsPlanningReport.get_chart_data`

---

<a id="e-mfg-rest-282"></a>

### E-MFG-REST-282 · Material type filter

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

With `type_of_material` All every row is kept, including the blank separator rows. With Finished Goods only rows of type Manufacture are kept, with Raw Materials only rows of type Purchase, and each kept row gets indent 0. Filtering happens after netting, so rows that are hidden have still consumed stock and supply.

**Edge cases**

- A blank or missing choice matches only rows without a type, which are the separator rows.
- Components of type Manufacture appear under Finished Goods.

**Evidence** [material_requirements_planning_report.py L288–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L288-L303) `MaterialRequirementsPlanningReport.filter_based_on_type_of_materials`

---

<a id="e-mfg-rest-283"></a>

### E-MFG-REST-283 · MRP detailed chart

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

In the per-date chart, rows without a delivery date and rows dated before today are left out, and the rest are grouped by delivery date in ascending order. Demand adds, per row, `planned_qty` rounded to `qty_precision` and then up to a whole number; supply adds `in_hand_qty`, `po_ordered_qty` and `wo_ordered_qty` without per-row rounding. Each supply total is rounded to `qty_precision` and then up. All items and component levels are added together, and every remaining date is shown, as a bar chart of demand against supply.

**Formula**

demand(date) = sum(ceil(round(planned_qty, p))); supply(date) = ceil(round(sum(in_hand_qty + po_ordered_qty + wo_ordered_qty), p))

**Evidence** [material_requirements_planning_report.py L313–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L313-L366) `MaterialRequirementsPlanningReport.get_detailed_view_chart_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_detailed_chart_includes_full_date_range`, `TestMaterialRequirementsPlanningReport.test_detailed_chart_excludes_past_and_empty_delivery_dates`, `TestMaterialRequirementsPlanningReport.test_float_noise_in_qty_does_not_round_up_chart_and_lead_time`

---

<a id="e-mfg-rest-284"></a>

### E-MFG-REST-284 · Chart date labels

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Labels show day and month, adding the year when the dates span more than one year.

**Evidence** [material_requirements_planning_report.py L368–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L368-L370) `MaterialRequirementsPlanningReport.get_detailed_chart_labels`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_detailed_chart_distinguishes_delivery_dates_across_years`

---

<a id="e-mfg-rest-285"></a>

### E-MFG-REST-285 · MRP bucket chart

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

In bucket view the chart adds, for each time bucket that contains at least one row by delivery date, the demand (`planned_qty` rounded to `qty_precision`, then up, per row) and the supply (`in_hand_qty` plus `po_ordered_qty` plus `wo_ordered_qty`, the bucket total rounded to `qty_precision` and then up). Only the first 15 such buckets are shown for Daily and the first 12 for Weekly `bucket_size`; Monthly has no limit. Weekly labels show the start day and the end day with month, and other sizes use the bucket label. Past buckets are not excluded.

**Edge cases**

- The chart always uses the delivery date, even when `bucket_view` is Release Date.
- A blank separator row that reaches the chart has no date, which the date conversion reads as today, so it can create a zero bucket for the current period. Separator rows reach it only when the material type choice is All or blank; Finished Goods and Raw Materials remove them first (rule [E-MFG-REST-282](/kb/rules/e-mfg-rest-3/#e-mfg-rest-282)).

**Formula**

demand = sum(ceil(round(planned_qty, p))); supply = ceil(round(sum(in_hand_qty + po_ordered_qty + wo_ordered_qty), p))

**Evidence** [material_requirements_planning_report.py L372–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L372-L435) `MaterialRequirementsPlanningReport.get_bucket_view_chart_data`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

---

<a id="e-mfg-rest-287"></a>

### E-MFG-REST-287 · MRP bucket view rows

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Bucket view gives one row per item code, in order of first appearance, keeping the first row's item name, lead time, parent BOM, BOM, indent and capacity, with every bucket starting at zero. Each row's `required_qty` is added to the bucket that contains its `delivery_date` when `bucket_view` is Delivery Date, and its `release_date` for any other value. No rounding is applied.

**Edge cases**

- A quantity whose date lies outside all buckets, for example a release date before the first bucket, is not shown anywhere.
- Blank separator rows have no item code and merge into one extra blank row, but only when they pass the material type filter, which runs first (rule [E-MFG-REST-282](/kb/rules/e-mfg-rest-3/#e-mfg-rest-282)): choice All keeps them, a blank choice keeps them and nothing else, and Finished Goods or Raw Materials drops them before the pivot.

**Formula**

cell(item, bucket) = sum(required_qty of the item's rows dated inside the bucket)

**Evidence** [material_requirements_planning_report.py L437–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L437-L476) `MaterialRequirementsPlanningReport.get_bucket_view_data`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-mfg-rest-288"></a>

### E-MFG-REST-288 · MRP demand rows

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Schedule, forecast and sales order demand rows are processed in order of delivery date, rows of one date keeping their order of addition. Each row takes the BOM data keyed by its item and chosen BOM, else by its item. Its `demand_qty` is `planned_qty` plus `sales_forecast_qty`, and `planned_qty` becomes that demand, plus `adhoc_qty` on a sales order row. `min_order_qty`, `purchase_uom`, `safety_stock` and `default_supplier` are copied from the item data when they have a value, and the row is then netted. A blank row separates each top-level item block from the previous one.

**Edge cases**

- The row `bom_no` is overwritten with the BOM of the data used, and is empty when the item has no data or no BOM.
- The default warehouse is not copied to top-level rows.

**Formula**

demand_qty = planned_qty + sales_forecast_qty; planned_qty = demand_qty (+ adhoc_qty)

**Evidence** [material_requirements_planning_report.py L478–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L478-L509) `MaterialRequirementsPlanningReport.get_detailed_view_data`

---

<a id="e-mfg-rest-289"></a>

### E-MFG-REST-289 · MRP row type, capacity and explosion

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

After netting, each top-level row gets its type (rule [E-MFG-REST-315](/kb/rules/e-mfg-rest-3/#e-mfg-rest-315)), its capacity when its BOM has components (rule [E-MFG-REST-317](/kb/rules/e-mfg-rest-3/#e-mfg-rest-317)), its lead time and release date, and a `row_id`. The `row_id` is the schedule row name when there is one, else the item code, delivery date and a marker telling sales order demand from forecast demand. When the BOM has components they are exploded below the row, using the row's `release_date` as their delivery date and its `required_qty` as the parent quantity (rule [E-MFG-REST-301](/kb/rules/e-mfg-rest-3/#e-mfg-rest-301)).

**Edge cases**

- Components are exploded even when the parent's required quantity is zero; they then carry zero planned quantity from this parent.

**Evidence** [material_requirements_planning_report.py L510–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L510-L531) `MaterialRequirementsPlanningReport.get_detailed_view_data`; [material_requirements_planning_report.py L1372–1373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1372-L1373) `get_type_of_material`; [material_requirements_planning_report.py L1457–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1457-L1472) `get_item_capacity`

---

<a id="e-mfg-rest-290"></a>

### E-MFG-REST-290 · MRP lead time and release date

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The lead time of a row is looked up with its item, type and `required_qty` rounded to `qty_precision` (the day formula is rule [E-MFG-REST-316](/kb/rules/e-mfg-rest-3/#e-mfg-rest-316)). The result is rounded up to whole days into `lead_time`, and `release_date` is the delivery date minus that many calendar days.

**Edge cases**

- The release date may lie in the past; it is not moved and no holiday calendar is applied.

**Formula**

lead_time = ceil(days); release_date = delivery_date - lead_time

**Evidence** [material_requirements_planning_report.py L533–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L533-L538) `MaterialRequirementsPlanningReport.set_lead_time`; [material_requirements_planning_report.py L1405–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1405-L1418) `get_item_lead_time`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_manufacture_lead_time_preserves_fractional_days`, `TestMaterialRequirementsPlanningReport.test_float_noise_in_qty_does_not_round_up_chart_and_lead_time`

---

<a id="e-mfg-rest-291"></a>

### E-MFG-REST-291 · Netting order of one MRP row

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Netting one row first absorbs earlier component sales orders, sorts the row's dated demand parts by date and sets `required_qty` to `planned_qty` and `in_hand_qty` to zero. The requirement is then adjusted by the safety stock reservation and covered in turn by stock in hand, by purchase and subcontracting supply and by work order supply. Stock and supply used by a row are no longer available to rows processed later.

**Steps**

1. Add component sales orders due on or before the row date.
2. Sort the demand parts by date; set required to planned.
3. Reserve safety stock.
4. Cover from free stock.
5. Cover from purchase supply.
6. Cover from work order supply.

**Porting notes**

- The result depends on processing order: top-level rows by delivery date, each followed depth-first by its components.

**Evidence** [material_requirements_planning_report.py L572–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L572-L583) `MaterialRequirementsPlanningReport.update_required_qty`; [material_requirements_planning_report.py L558–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L558-L564) `MaterialRequirementsPlanningReport.add_bin_details`; [material_requirements_planning_report.py L1323–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1323-L1339) `apply_dated_supply`

---

<a id="e-mfg-rest-292"></a>

### E-MFG-REST-292 · Component sales orders due earlier are absorbed

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Before a row is netted, all not yet used component sales order demand of its item dated on or before the row's delivery date is added to the row's `adhoc_qty` and `planned_qty`, and each quantity is kept as a demand part with its own date. Each such demand is removed once used, so only the first processed row dated on or after it receives it. The demand quantity column is not changed.

**Edge cases**

- Sales order demand dated after every row of the item is never shown.
- A demand without a delivery date is compared as dated today.
- A negative pending quantity (over-delivery) reduces the row's planned quantity.

**Evidence** [material_requirements_planning_report.py L540–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L540-L556) `MaterialRequirementsPlanningReport.add_non_planned_so`; [material_requirements_planning_report.py L726–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L726-L731) `MaterialRequirementsPlanningReport.get_sales_order_data`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_raw_material_sales_orders_raise_the_requirement`, `TestMaterialRequirementsPlanningReport.test_supply_after_an_earlier_sale_does_not_cover_it`

---

<a id="e-mfg-rest-293"></a>

### E-MFG-REST-293 · Safety stock reservation

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

When `add_safety_stock` is on and the row has a non-zero `safety_stock`, the first processed row of each item reserves it once per run. The reserved amount is the smaller of the safety stock and the free stock (taken as zero when negative), and it is removed from the item's `actual_qty`. The unreserved remainder is added to the row's `required_qty` and placed as the first demand part, with the date of the row's earliest demand; the planned quantity is unchanged.

**Conditions**

- `add_safety_stock` is set.
- The row's `safety_stock` is not zero.
- The item has not had its safety stock reserved in this run.

**Edge cases**

- An item without a `Bin` balance starts from zero stock, so the whole safety stock is added to the requirement.

**Formula**

reserved = min(safety_stock, max(free, 0)); required_qty += safety_stock - reserved

**Evidence** [material_requirements_planning_report.py L585–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L585-L600) `MaterialRequirementsPlanningReport.reserve_safety_stock`; [material_requirements_planning_report.py L1360–1369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1360-L1369) `get_free_stock`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_safety_stock_is_ordered_once_and_only_when_stock_is_short`

---

<a id="e-mfg-rest-294"></a>

### E-MFG-REST-294 · Stock in hand covers demand

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

If the item has a balance entry and its free stock (rule [E-MFG-REST-319](/kb/rules/e-mfg-rest-3/#e-mfg-rest-319)) is positive, the stock covers the row's demand parts regardless of their dates. The covered quantity is set as `in_hand_qty`, reduces `required_qty`, and is subtracted from the item's `actual_qty` so later rows cannot use it again. Otherwise `in_hand_qty` stays zero.

**Evidence** [material_requirements_planning_report.py L558–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L558-L564) `MaterialRequirementsPlanningReport.add_bin_details`; [material_requirements_planning_report.py L1360–1369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1360-L1369) `get_free_stock`; [material_requirements_planning_report.py L1342–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1342-L1357) `cover_demand`

---

<a id="e-mfg-rest-295"></a>

### E-MFG-REST-295 · Purchase and work order supply taken by a row

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

A row's `po_ordered_qty` accumulates what it takes from the open purchase and subcontracting supply, and its `wo_ordered_qty` what it takes from the open work order supply; the two are separate pools, and purchase supply is applied first. In each pool the item's supplies are used earliest date first, a supply covering only demand parts dated on or after it, and the used quantity leaves the pool (details in rules [E-MFG-REST-320](/kb/rules/e-mfg-rest-3/#e-mfg-rest-320) and [E-MFG-REST-321](/kb/rules/e-mfg-rest-3/#e-mfg-rest-321)).

**Evidence** [material_requirements_planning_report.py L566–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L566-L567) `MaterialRequirementsPlanningReport.add_po_details`; [material_requirements_planning_report.py L569–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L569-L570) `MaterialRequirementsPlanningReport.add_wo_details`; [material_requirements_planning_report.py L1323–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1323-L1339) `apply_dated_supply`; [material_requirements_planning_report.py L1342–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1342-L1357) `cover_demand`; [material_requirements_planning_report.py L581–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L581-L582) `MaterialRequirementsPlanningReport.update_required_qty`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_supply_covers_the_later_demand_merged_into_a_row`, `TestMaterialRequirementsPlanningReport.test_planned_purchase_order_shows_every_order_used`

---

<a id="e-mfg-rest-296"></a>

### E-MFG-REST-296 · Open work orders as supply

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Work order supply comes from submitted Work Orders that are not Stopped, Closed or Completed, for the planned and component items. The quantity is `qty` minus `produced_qty`, dated `planned_end_date`, restricted by the `warehouse` filter on `fg_warehouse`, and summed per item and end date. The query has no date or company filter, so work orders ending at any time are read.

**Edge cases**

- Process loss is not subtracted from the open quantity.
- An over-produced order gives a negative quantity, which covers nothing.
- With no planned or component items the item filter is not applied.

**Formula**

supply qty = qty - produced_qty

**Evidence** [material_requirements_planning_report.py L602–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L602-L637) `MaterialRequirementsPlanningReport.get_work_order_data`

---

<a id="e-mfg-rest-297"></a>

### E-MFG-REST-297 · Open purchase orders as supply

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Purchase supply comes from submitted Purchase Order lines whose order is not Stopped, Closed, Completed or Received, for the planned and component items. The quantity is `qty` minus `received_qty`, times `conversion_factor`, dated the line `schedule_date`, restricted to the `warehouse` filter and summed per item and date. There is no date or company filter.

**Edge cases**

- Orders on hold are not excluded.

**Formula**

supply qty = (qty - received_qty) * conversion_factor

**Evidence** [material_requirements_planning_report.py L639–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L639-L678) `MaterialRequirementsPlanningReport.get_purchase_order_data`

---

<a id="e-mfg-rest-298"></a>

### E-MFG-REST-298 · Subcontracting orders as supply

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Open submitted Subcontracting Orders (not Stopped, Closed or Completed) add their lines to the purchase supply for the planned and component items. The quantity is `qty` minus `received_qty`, without a conversion factor, dated `schedule_date`, restricted to the line `warehouse` by the filter, and added to any purchase supply of the same item and date.

**Evidence** [material_requirements_planning_report.py L680–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L680-L688) `MaterialRequirementsPlanningReport.get_purchase_order_data`; [material_requirements_planning_report.py L780–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L780-L809) `MaterialRequirementsPlanningReport.get_subcontracted_data`

---

<a id="e-mfg-rest-299"></a>

### E-MFG-REST-299 · Sales order demand for components

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Component sales order demand is read only when the run has component items, and direct order lines only for components that are not also planned finished items. It takes lines of submitted Sales Orders not Stopped, Closed, Completed or Received, with pending quantity (`qty` minus `delivered_qty`, times `conversion_factor`), restricted by the `warehouse` filter and summed per item and delivery date. Product bundle component demand (rule [E-MFG-REST-300](/kb/rules/e-mfg-rest-3/#e-mfg-rest-300)) is added to the same totals.

**Conditions**

- The run has at least one component item.

**Edge cases**

- There is no date or company filter, so overdue and far-future orders are read.
- Orders listed on the schedule are not excluded here.
- Negative pending quantities are not filtered out.
- Product bundle demand is also read for components that are planned items themselves.

**Evidence** [material_requirements_planning_report.py L690–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L690-L741) `MaterialRequirementsPlanningReport.get_sales_order_data`; [material_requirements_planning_report.py L768–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L768-L769) `MaterialRequirementsPlanningReport.get_packed_items_sales_order`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_sales_order_of_an_mps_item_used_in_a_bom_is_counted_once`, `TestMaterialRequirementsPlanningReport.test_sales_orders_of_other_items_are_left_out_when_no_mps_row_is_in_range`

---

<a id="e-mfg-rest-300"></a>

### E-MFG-REST-300 · Packed item demand from product bundles

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

For product bundles, each `Packed Item` of a submitted Sales Order line whose order is not Stopped, Closed, Completed or Received and whose pending quantity (`qty` minus `delivered_qty` of the order line) is positive contributes its packed `qty` times pending quantity divided by the line quantity. The result is dated the order line `delivery_date`, is limited to component items, and the `warehouse` filter applies to the packed item row's warehouse.

**Formula**

demand = packed qty * (line qty - delivered_qty) / line qty

**Evidence** [material_requirements_planning_report.py L743–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L743-L778) `MaterialRequirementsPlanningReport.get_packed_items_sales_order`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_bundle_sales_orders_count_only_undelivered_components`

---

<a id="e-mfg-rest-301"></a>

### E-MFG-REST-301 · MRP material explosion

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Each component line of an exploded BOM becomes a row whose `planned_qty` is the component quantity per unit times the parent row's `required_qty`, whose `delivery_date` is the parent's `release_date` and whose `indent` is one deeper than the component level. The row carries the report `warehouse` filter, the component's default warehouse and supplier, `min_order_qty`, `purchase_uom` and `safety_stock`, the parent BOM, its own sub-BOM and a `row_id` made from the parent row id and the BOM line. It then gets its type, a capacity when it has components, is netted, gets its lead time and release date, and its own components are exploded the same way, depth first.

**Edge cases**

- The sub-BOM exploded is the one on the BOM line, not the component item's default BOM.
- No rounding is applied to the planned quantity.
- A parent fully covered by stock or supply gives its components zero planned quantity from it, though earlier component sales orders and safety stock can still create a requirement.

**Porting notes**

- Release dates chain level by level: each level is due when its parent must start.

**Formula**

planned_qty = component quantity per unit * parent required_qty

**Evidence** [material_requirements_planning_report.py L811–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L811-L852) `MaterialRequirementsPlanningReport.update_rm_details`; [material_requirements_planning_report.py L572–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L572-L583) `MaterialRequirementsPlanningReport.update_required_qty`; [material_requirements_planning_report.py L985–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L985-L996) `MaterialRequirementsPlanningReport.get_raw_materials`; [material_requirements_planning_report.py L1458–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1458-L1472) `get_item_capacity`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_raw_material_qty_uses_the_bom_quantity`

---

<a id="e-mfg-rest-302"></a>

### E-MFG-REST-302 · MRP: item planning data and BOM tree per item

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The Material Requirements Planning Report reads, once for every item taken from the schedule and forecast, the item master values `default_bom` (kept as `bom_no`), `safety_stock`, `min_order_qty`, `purchase_uom` and `is_purchase_item`, then overlays the company-specific details of rule [E-MFG-REST-314](/kb/rules/e-mfg-rest-3/#e-mfg-rest-314). The item is added to the finished-goods list (`fg_items`). When the item has a BOM number, its whole component tree is loaded (rule [E-MFG-REST-303](/kb/rules/e-mfg-rest-3/#e-mfg-rest-303)) and kept as `raw_materials`.

**Conditions**

- Called while the report is generated, with the items of the Master Production Schedule rows and of its Sales Forecast.

**Edge cases**

- An item repeated in the list is read from the database only once but its overlay and BOM tree are evaluated again.
- The overlaid details are the four item fields again plus the company's default warehouse and supplier, with the item group supplier as fallback (rule [E-MFG-REST-314](/kb/rules/e-mfg-rest-3/#e-mfg-rest-314)).

**Evidence** [material_requirements_planning_report.py L928–953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L928-L953) `MaterialRequirementsPlanningReport.get_raw_materials_data`; [material_requirements_planning_report.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L48-L51) `MaterialRequirementsPlanningReport.generate_mrp`; [material_requirements_planning_report.py L1377–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1377-L1402) `get_item_details`

---

<a id="e-mfg-rest-303"></a>

### E-MFG-REST-303 · MRP: a BOM chosen on a schedule row replaces the item default

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

After the per-item data is built, each Master Production Schedule row that names a `bom_no` different from the item default BOM gets its own entry keyed by the pair of `item_code` and `bom_no`: a copy of the item data with that BOM and with the component tree of that BOM. Rows without a `bom_no`, rows naming the default BOM and pairs already handled get no extra entry, so they use the item entry.

**Conditions**

- The row has a `bom_no`.

**Evidence** [material_requirements_planning_report.py L955–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L955-L966) `MaterialRequirementsPlanningReport.get_raw_materials_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_bom_selected_on_the_mps_row_is_used`

---

<a id="e-mfg-rest-304"></a>

### E-MFG-REST-304 · MRP: component tree of a BOM and quantity per unit

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_raw_materials_data` · applies to Material Requirements Planning Report · confidence high

For a BOM the report reads its component lines only when the BOM is submitted (`docstatus` 1), giving for each the line name, `item_code`, `stock_qty`, sub-BOM, item name and stock unit. The quantity of a component needed for one unit of the parent is the line `stock_qty` divided by the BOM `quantity`, with no rounding. Each component is enriched with the item details of rule [E-MFG-REST-314](/kb/rules/e-mfg-rest-3/#e-mfg-rest-314), recorded in the raw-material list (`rm_items`), and, when it has its own `bom_no`, expanded recursively one `indent` level deeper.

**Porting notes**

- The recursion has no depth limit or cycle guard of its own, and it issues one query per BOM and per component; no sort order is given to the line query.

**Open questions**

- The order of components is the framework default for this query and was not established.

**Formula**

quantity per unit = line stock quantity / BOM quantity

**Evidence** [material_requirements_planning_report.py L968–998](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L968-L998) `MaterialRequirementsPlanningReport.get_raw_materials`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_raw_material_qty_uses_the_bom_quantity`

---

<a id="e-mfg-rest-305"></a>

### E-MFG-REST-305 · MRP: columns of the bucket view

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

When `show_in_bucket_view` is set, the columns are item code, item name, a whole-number `capacity` column whose heading names the chosen `bucket_size`, and one numeric column per time bucket, keyed by the bucket start date and headed by the bucket label.

**Evidence** [material_requirements_planning_report.py L1000–1036](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1000-L1036) `MaterialRequirementsPlanningReport.get_columns`

---

<a id="e-mfg-rest-306"></a>

### E-MFG-REST-306 · MRP: columns of the detailed view

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

When the bucket view is off, the columns are item code, item name, `type_of_material`, a hidden `warehouse`, `demand_qty`, `adhoc_qty`, `planned_qty`, `in_hand_qty`, `po_ordered_qty`, `wo_ordered_qty`, `safety_stock`, `required_qty`, `min_order_qty`, `delivery_date`, `lead_time`, `release_date` and `bom_no`.

**Evidence** [material_requirements_planning_report.py L1038–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1038-L1143) `MaterialRequirementsPlanningReport.get_columns`

---

<a id="e-mfg-rest-307"></a>

### E-MFG-REST-307 · MRP: time buckets

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.generate_mrp` · applies to Material Requirements Planning Report · confidence high

The report builds its time buckets on every run. The first bucket starts at `from_date`, moved back to the Monday of its week for Weekly buckets or to the first day of its month for Monthly buckets. Buckets are added while their start is on or before `to_date`: Daily steps by 1 day, Monthly by one month, and any other size by 7 days. A bucket ends the day before the next one starts, so the last one may run past `to_date`. The label is month and year for Monthly, start and end day with month for Weekly, and otherwise the end day with month.

**Evidence** [material_requirements_planning_report.py L1145–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1145-L1180) `MaterialRequirementsPlanningReport.get_dates`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_buckets_include_the_period_that_ends_on_a_bucket_boundary`, `TestMaterialRequirementsPlanningReport.test_buckets_include_the_period_that_ends_on_a_bucket_boundary`

---

<a id="e-mfg-rest-308"></a>

### E-MFG-REST-308 · MRP: week boundaries

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_dates` · applies to Material Requirements Planning Report · confidence high

The first date of a week is the Monday on or before the given date, returned as year-month-day text; the matching helper for the last date returns the Sunday of the same week. A text input is parsed in year-month-day form first. No caller of the last-date helper was found in the manufacturing module.

**Evidence** [material_requirements_planning_report.py L1182–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1182-L1188) `MaterialRequirementsPlanningReport.get_first_date_of_week`; [material_requirements_planning_report.py L1190–1196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1190-L1196) `MaterialRequirementsPlanningReport.get_last_date_of_week`

---

<a id="e-mfg-rest-309"></a>

### E-MFG-REST-309 · MRP: report date range test

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_sales_forecast_data` · applies to Material Requirements Planning Report · confidence high

A date lies in the report range when it is not before `from_date` and not after `to_date`. Both bounds are inclusive and a missing bound does not restrict.

**Evidence** [material_requirements_planning_report.py L1198–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1198-L1201) `MaterialRequirementsPlanningReport.is_in_date_range`

---

<a id="e-mfg-rest-310"></a>

### E-MFG-REST-310 · MRP: which forecast lines are read

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The report reads the `items` lines of submitted Sales Forecasts in line order, with the forecast `frequency`, `delivery_date` and `demand_qty`. With an `mps` filter only the forecast named in that Master Production Schedule is read. Lines must be dated on or after one month before `from_date` (an earlier period can still run into the range) and on or before `to_date`. A `warehouse` filter applies to the forecast `parent_warehouse`, including all descendants when the warehouse is a group, and an `item_code` filter applies to the line item.

**Edge cases**

- When an `mps` filter is set and that schedule names no forecast, the query matches no forecast by name.
- Without an `mps` filter the lines of all submitted forecasts are read and add up.
- There is no company filter, and `demand_qty` is taken as it is, without a unit conversion.

**Evidence** [material_requirements_planning_report.py L1203–1245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1203-L1245) `MaterialRequirementsPlanningReport.get_sales_forecast_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_forecast_is_limited_to_the_report_dates`

---

<a id="e-mfg-rest-311"></a>

### E-MFG-REST-311 · MRP: forecast periods are reduced, split into days and clipped

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.update_sales_forecast_data` · applies to Material Requirements Planning Report · confidence high

The forecast lines are first reduced by scheduled demand (rule [E-MFG-REST-312](/kb/rules/e-mfg-rest-3/#e-mfg-rest-312)). A line whose remaining quantity rounds to zero at `qty_precision` (the precision of the schedule item `planned_qty`) is dropped. Each remaining line covers its `delivery_date` up to, but excluding, one month later when the `frequency` is Monthly, otherwise 7 days later, and is split evenly into one entry per day of that period with the unrounded share of the quantity. Only the daily entries inside the report dates are kept.

**Edge cases**

- Any frequency other than Monthly is treated as a 7 day period.
- A negative remaining quantity is not zero, so it is kept and split.

**Formula**

daily quantity = period quantity / days in the period

**Evidence** [material_requirements_planning_report.py L1246–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1246-L1253) `MaterialRequirementsPlanningReport.get_sales_forecast_data`; [material_requirements_planning_report.py L1434–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1434-L1454) `convert_to_daily_bucket_data`; [sales_forecast.py L150–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L150-L156) `get_forecast_period`; [material_requirements_planning_report.py L39–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L39-L41) `MaterialRequirementsPlanningReport.__init__`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_daily_share_of_a_weekly_forecast_keeps_its_total`, `TestMaterialRequirementsPlanningReport.test_monthly_forecast_is_spread_from_its_own_date`, `TestMaterialRequirementsPlanningReport.test_forecast_used_up_by_mps_demand_adds_no_rows`, `TestMaterialRequirementsPlanningReport.test_monthly_forecast_is_spread_from_its_own_date`, `TestMaterialRequirementsPlanningReport.test_forecast_is_limited_to_the_report_dates`

---

<a id="e-mfg-rest-312"></a>

### E-MFG-REST-312 · MRP: scheduled demand consumes the forecast

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_sales_forecast_data` · applies to Material Requirements Planning Report · confidence high

Before forecast quantities are used, the schedule rows lying between the earliest period start and the latest period end of the forecast lines are read again, even outside the report dates. Forecast lines are processed by period end, then period start. For each line, every schedule quantity (`planned_qty`) of the same item dated on or after the period start and before the period end is used to reduce it: the smaller of the two remaining quantities is subtracted from both, so one scheduled quantity cannot consume two forecasts.

**Conditions**

- There is at least one forecast line.

**Edge cases**

- The schedule rows used here carry the same warehouse, schedule and item filters and the stock-unit conversion as the main schedule read; the report rows themselves are not reduced.
- A demand dated on the day the period ends is outside the period.
- A negative forecast line takes the smaller (negative) value: the line becomes zero and the matched demand grows, available to later lines.

**Porting notes**

- The quantities are changed in memory only.

**Formula**

consumed = min(forecast remaining, demand remaining)

**Evidence** [material_requirements_planning_report.py L1255–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1255-L1278) `MaterialRequirementsPlanningReport.consume_forecast`; [material_requirements_planning_report.py L854–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L854-L901) `MaterialRequirementsPlanningReport.get_mps_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_mps_demand_uses_up_the_forecast_of_its_period`, `TestMaterialRequirementsPlanningReport.test_mps_demand_before_the_report_dates_uses_up_its_forecast_period`, `TestMaterialRequirementsPlanningReport.test_overlapping_forecast_periods_use_up_demand_in_any_row_order`, `TestMaterialRequirementsPlanningReport.test_mps_demand_uses_up_the_forecast_of_its_period`, `TestMaterialRequirementsPlanningReport.test_forecast_used_up_by_mps_demand_adds_no_rows`, `TestMaterialRequirementsPlanningReport.test_mps_demand_before_the_report_dates_uses_up_its_forecast_period`

---

<a id="e-mfg-rest-313"></a>

### E-MFG-REST-313 · MRP: forecast share of each schedule row

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.update_sales_forecast_data` · applies to Material Requirements Planning Report · confidence high

When forecast demand for an item and date meets one or more schedule rows of the same item and date, the forecast quantity is divided among them in proportion to their `planned_qty`. If their total is zero the first row receives everything. When the quantity is a whole number and the item stock unit has `must_be_whole_number`, shares are rounded down and the missing units are given one each to the largest remainders (ties in original order), so the total is kept. Each share is added to the row `sales_forecast_qty`.

**Formula**

share of a row = quantity * planned quantity of the row / total planned quantity

**Evidence** [material_requirements_planning_report.py L1627–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1627-L1637) `split_forecast_qty`; [material_requirements_planning_report.py L1640–1642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1640-L1642) `is_whole_number_item`; [material_requirements_planning_report.py L1645–1650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1645-L1650) `round_shares_keeping_total`; [material_requirements_planning_report.py L247–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L247-L263) `MaterialRequirementsPlanningReport.update_sales_forecast_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_forecasts_of_one_date_are_added_before_splitting`, `TestMaterialRequirementsPlanningReport.test_forecast_is_counted_once_across_warehouse_rows`, `TestMaterialRequirementsPlanningReport.test_forecast_is_counted_once_across_warehouse_rows`, `TestMaterialRequirementsPlanningReport.test_daily_share_of_a_weekly_forecast_keeps_its_total`

---

<a id="e-mfg-rest-314"></a>

### E-MFG-REST-314 · MRP: company-specific item details and supplier fallback

`defaulting` · trigger `called-by:MaterialRequirementsPlanningReport.get_raw_materials` · applies to Material Requirements Planning Report · confidence high

For an item and company the report reads `safety_stock`, `min_order_qty`, `purchase_uom` and `is_purchase_item` from the item (only a safety stock of 0 if the item is not found), then overlays `default_warehouse` and `default_supplier` from the Item Default row of that company. When no default supplier results, it takes the `default_supplier` of the Item Default row of the item's `item_group` for the same company. The result is cached for the duration of the request.

**Evidence** [material_requirements_planning_report.py L1376–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1376-L1402) `get_item_details`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_make_order_falls_back_to_item_group_default_supplier`

---

<a id="e-mfg-rest-315"></a>

### E-MFG-REST-315 · MRP: material type

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_detailed_view_data` · applies to Material Requirements Planning Report · confidence high

A row is of type Purchase when its item is a purchase item (`is_purchase_item`) and the row has no BOM number; in every other case, including a purchase item with a BOM, it is Manufacture.

**Evidence** [material_requirements_planning_report.py L1372–1373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1372-L1373) `get_type_of_material`; [material_requirements_planning_report.py L511–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L511-L511) `MaterialRequirementsPlanningReport.get_detailed_view_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_purchase_item_without_bom_is_purchased`

---

<a id="e-mfg-rest-316"></a>

### E-MFG-REST-316 · MRP: lead time of a row

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.set_lead_time` · applies to Material Requirements Planning Report · confidence high

Lead time comes from the Item Lead Time record of the item. For a Manufacture row it is zero when the quantity is zero or less; otherwise the non-negative `manufacturing_time_in_mins` times the quantity, divided by 1440 (a 24-hour day), plus `buffer_time` in days. For a Purchase row it is `purchase_time` plus `buffer_time`, or zero (buffer ignored) when `purchase_time` is empty. The report rounds the result up to whole days and sets `release_date` that many calendar days before `delivery_date`.

**Conditions**

- The quantity passed in is the net `required_qty` rounded to `qty_precision`.

**Edge cases**

- An item with no lead time record gets zero days.
- The purchase branch ignores the buffer only when `purchase_time` is null; a stored value of 0 still adds `buffer_time`.

**Formula**

manufacturing days = max(minutes per unit, 0) * quantity / 1440 + buffer days; lead time = ceil(days)

**Evidence** [material_requirements_planning_report.py L1405–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1405-L1418) `get_item_lead_time`; [material_requirements_planning_report.py L1421–1431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1421-L1431) `get_item_lead_time_details`; [material_requirements_planning_report.py L533–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L533-L538) `MaterialRequirementsPlanningReport.set_lead_time`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_manufacture_lead_time_preserves_fractional_days`, `TestMaterialRequirementsPlanningReport.test_manufacturing_duration_boundaries_and_missing_operation_time`, `TestMaterialRequirementsPlanningReport.test_manufacturing_buffer_moves_release_date_earlier`, `TestMaterialRequirementsPlanningReport.test_manufacture_lead_time_preserves_fractional_days`

---

<a id="e-mfg-rest-317"></a>

### E-MFG-REST-317 · MRP: item production capacity per bucket

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_detailed_view_data` · applies to Material Requirements Planning Report · confidence high

For rows that have components, the capacity is the item's `capacity_per_day` from its Item Lead Time record, truncated to a whole number, times 7 for Weekly buckets, 1 for Daily and 30 for any other bucket size, rounded up. It is zero when no capacity is recorded.

**Edge cases**

- Capacity is shown only as a column of the bucket view (rule [E-MFG-REST-305](/kb/rules/e-mfg-rest-3/#e-mfg-rest-305)).

**Formula**

capacity = ceil(int(daily capacity) * days in bucket)

**Evidence** [material_requirements_planning_report.py L1457–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1457-L1472) `get_item_capacity`; [material_requirements_planning_report.py L510–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L510-L513) `MaterialRequirementsPlanningReport.get_detailed_view_data`

---

<a id="e-mfg-rest-318"></a>

### E-MFG-REST-318 · MRP: work order reservations are not counted twice

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_item_wise_bin_details` · applies to Material Requirements Planning Report · confidence high

Work Order stock reservations overlap with the Bin quantity reserved for production, so the report finds the overlap per item. It sums, per item and warehouse, `reserved_qty` minus `delivered_qty`, `transferred_qty` and `consumed_qty` over submitted Stock Reservation Entries for Work Orders whose status is not Delivered, Cancelled or Closed, takes for each warehouse the smaller of that figure and the Bin `reserved_qty_for_production` there (never below zero), and adds the warehouses up. The item's `reserved_stock` is then reduced by this overlap, not below zero.

**Conditions**

- Restricted to the selected warehouses (and their descendants for a group) when a warehouse filter is set.

**Porting notes**

- A warehouse with no Bin record counts a production reservation of zero.

**Evidence** [material_requirements_planning_report.py L1281–1307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1281-L1307) `get_stock_reserved_for_work_orders`; [material_requirements_planning_report.py L1310–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1310-L1320) `get_reserved_for_production_by_warehouse`; [material_requirements_planning_report.py L192–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L192-L196) `MaterialRequirementsPlanningReport.get_item_wise_bin_details`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_free_stock_counts_a_work_order_reservation_once`, `TestMaterialRequirementsPlanningReport.test_stock_reserved_in_wip_after_transfer_is_not_free`, `TestMaterialRequirementsPlanningReport.test_free_stock_counts_a_work_order_reservation_once`, `TestMaterialRequirementsPlanningReport.test_stock_reserved_in_wip_after_transfer_is_not_free`

---

<a id="e-mfg-rest-319"></a>

### E-MFG-REST-319 · MRP: free stock

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.add_bin_details` · applies to Material Requirements Planning Report · confidence high

The stock the report may use is `actual_qty` minus `reserved_stock`, `reserved_qty_for_production`, `reserved_qty_for_sub_contract` and `reserved_qty_for_production_plan`; it can be negative, in which case no stock is allotted to demand.

**Formula**

free = actual_qty - (reserved_stock + reserved_qty_for_production + reserved_qty_for_sub_contract + reserved_qty_for_production_plan)

**Evidence** [material_requirements_planning_report.py L1360–1369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1360-L1369) `get_free_stock`; [material_requirements_planning_report.py L558–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L558-L564) `MaterialRequirementsPlanningReport.add_bin_details`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_stock_committed_to_work_orders_is_not_on_hand`

---

<a id="e-mfg-rest-320"></a>

### E-MFG-REST-320 · MRP: dated supply covers demand in date order

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.add_po_details; called-by:MaterialRequirementsPlanningReport.add_wo_details` · applies to Material Requirements Planning Report · confidence high

Open purchase and work order supply of the row's item is applied from the earliest supply date to the latest, only while the row's `required_qty` is positive. Each supply covers what it can (rule [E-MFG-REST-321](/kb/rules/e-mfg-rest-3/#e-mfg-rest-321)); the covered quantity is removed from the shared supply, an exhausted supply is deleted so later rows cannot use it, and the loop stops once the row is covered. The total covered is shown as planned purchase or work order quantity.

**Edge cases**

- A supply without a date is ordered and compared as dated today.
- A supply whose remaining quantity is zero or negative is removed when it is visited.

**Evidence** [material_requirements_planning_report.py L1323–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1323-L1339) `apply_dated_supply`; [material_requirements_planning_report.py L566–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L566-L570) `MaterialRequirementsPlanningReport.add_po_details`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_planned_purchase_order_shows_every_order_used`, `TestMaterialRequirementsPlanningReport.test_planned_purchase_order_shows_every_order_used`

---

<a id="e-mfg-rest-321"></a>

### E-MFG-REST-321 · MRP: supply cannot cover demand that falls due earlier

`calculation` · trigger `called-by:apply_dated_supply; called-by:MaterialRequirementsPlanningReport.add_bin_details` · applies to Material Requirements Planning Report · confidence high

A row's demand is held as dated parts. A quantity is applied to the parts in order: a part that is already covered, or whose date is earlier than the supply date, is skipped; otherwise the smaller of the part and the remaining supply is taken from both. Stock on hand has no supply date and may cover any part. The row `required_qty` is reduced by the total covered.

**Edge cases**

- A supply dated the same day as a demand part can cover it.

**Evidence** [material_requirements_planning_report.py L1342–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1342-L1357) `cover_demand`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_supply_after_an_earlier_sale_does_not_cover_it`, `TestMaterialRequirementsPlanningReport.test_supply_covers_the_later_demand_merged_into_a_row`, `TestMaterialRequirementsPlanningReport.test_supply_after_an_earlier_sale_does_not_cover_it`, `TestMaterialRequirementsPlanningReport.test_supply_covers_the_later_demand_merged_into_a_row`

---

<a id="e-mfg-rest-322"></a>

### E-MFG-REST-322 · Make orders from MRP: permission, inputs and rows skipped

`permission` · trigger `api:erpnext.manufacturing.report.material_requirements_planning_report.material_requirements_planning_report.make_order; client` · applies to Purchase Order, Work Order · confidence high

The method `make_order` turns selected report rows into orders. It first requires permission to create Purchase Orders, even when only work orders will result, then parses `selected_rows` if given as text and requires the `company` to exist. A row whose `required_qty`, rounded to the precision of the Purchase Order Item `qty`, is zero or less is counted as already covered and ignored. The rows are used as sent by the caller and are not re-read from the report.

**Refused when**

- The user lacks permission to create Purchase Orders.
- The company does not exist.

**Edge cases**

- A blank separator row has no required quantity and is counted as covered.

**Evidence** [material_requirements_planning_report.py L1475–1499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1475-L1499) `make_order`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_make_order_skips_rows_that_are_already_covered`, `TestMaterialRequirementsPlanningReport.test_make_order_ignores_a_requirement_left_over_by_rounding`

---

<a id="e-mfg-rest-323"></a>

### E-MFG-REST-323 · Make orders from MRP: grouping and refusals

`validation` · trigger `api:erpnext.manufacturing.report.material_requirements_planning_report.material_requirements_planning_report.make_order` · applies to Purchase Order, Work Order · confidence high

Each row still to be ordered is classified by its `type_of_material`. A Purchase row with a `default_supplier` is grouped by the pair of supplier and `release_date`, and a Manufacture row with a `bom_no` becomes a work order candidate. Rows lacking the supplier or BOM are collected once per item code. Any missing BOM refuses the whole request, and otherwise any missing supplier does; nothing is created in either case.

**Refused when**

- A Manufacture row to be ordered has no BOM; the items are listed.
- A Purchase row to be ordered has no default supplier; the items are listed.

**Edge cases**

- Rows of any other or empty type are ignored without a message.
- Covered rows never cause a refusal.

**Porting notes**

- All inserts happen in one request and rely on the request transaction to undo earlier orders if a later one fails.

**Evidence** [material_requirements_planning_report.py L1501–1531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1501-L1531) `make_order`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_make_order_rejects_manufactured_item_without_bom`, `TestMaterialRequirementsPlanningReport.test_make_order_rejects_purchase_item_without_supplier`, `TestMaterialRequirementsPlanningReport.test_make_order_creates_nothing_when_every_row_is_covered`

---

<a id="e-mfg-rest-324"></a>

### E-MFG-REST-324 · Make orders from MRP: client steps before calling

`validation` · trigger `client` · applies to Material Requirements Planning Report · confidence high

On the report screen the button that makes orders refuses when no row is ticked or when the bucket view is on. It then asks whether to use default warehouses (on by default); if not, a warehouse is mandatory and is sent as the override. The company and `mps` filter values are sent with the rows.

**Conditions**

- Browser only; the server method does not repeat the row-selection or bucket-view checks.

**Refused when**

- No row is selected.
- The bucket view is switched on.

**Evidence** [material_requirements_planning_report.js L121–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.js#L121-L180) `<module>`

---

<a id="e-mfg-rest-325"></a>

### E-MFG-REST-325 · MRP: report filters and schedule dates in the browser

`defaulting` · trigger `client` · applies to Material Requirements Planning Report · confidence high

The screen requires `company`, `from_date` (default 7 days after today), `to_date` (default 3 months after today), `warehouse` (default the user's) and `mps`. Choosing a schedule copies its `from_date` and `to_date` into the filters. `item_code` is limited to stock items, `type_of_material` defaults to All, `add_safety_stock` is on, `bucket_view` defaults to Delivery Date and `bucket_size` to Monthly. `type_of_material` offers blank, Finished Goods, Raw Materials and All. `bucket_view` (Delivery Date or Release Date) and `bucket_size` (Daily, Weekly or Monthly) are shown only when `show_in_bucket_view` is ticked.

**Conditions**

- These requirements exist only in the report screen.

**Evidence** [material_requirements_planning_report.js L4–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.js#L4-L113) `<module>`

---

<a id="e-mfg-rest-326"></a>

### E-MFG-REST-326 · Purchase orders created from MRP rows

`automation` · trigger `called-by:make_order` · applies to Purchase Order · confidence high

For each pair of supplier and release date one Purchase Order is inserted, with `supplier`, `company`, `mps`, `transaction_date` set to the release date and one line per row (rule [E-MFG-REST-327](/kb/rules/e-mfg-rest-3/#e-mfg-rest-327)). The order's own missing values are filled before it is inserted, and the user is told its number. It stays a draft.

**Edge cases**

- Two rows of one item in the same group give two lines.
- The release date is used as order date even when it lies in the past.

**Porting notes**

- The insert does not bypass permission or mandatory checks, so the order's normal validation can refuse it.

**Evidence** [material_requirements_planning_report.py L1534–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1534-L1554) `make_purchase_orders`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_make_order_creates_draft_purchase_and_work_orders`, `TestMaterialRequirementsPlanningReport.test_purchase_order_gets_defaults_from_set_missing_values`, `TestMaterialRequirementsPlanningReport.test_purchase_order_gets_defaults_from_set_missing_values`, `TestMaterialRequirementsPlanningReport.test_make_order_creates_draft_purchase_and_work_orders`

---

<a id="e-mfg-rest-327"></a>

### E-MFG-REST-327 · Purchase order line quantity, unit and warehouse

`calculation` · trigger `called-by:make_purchase_orders` · applies to Purchase Order · confidence high

The line unit is the row `purchase_uom`, else the row `uom`, else the item purchase unit, else its stock unit. The stock quantity to buy is the larger of `required_qty` and `min_order_qty`; it is divided by the conversion factor (rule [E-MFG-REST-328](/kb/rules/e-mfg-rest-3/#e-mfg-rest-328), 1.0 if missing). For a unit that must be whole the result is rounded up, then lowered by 1 if one unit less still covers the stock quantity at the precision of `stock_qty`. The schedule date is `delivery_date` or today; the warehouse is the override or else the row `default_warehouse`.

**Edge cases**

- The minimum order quantity is applied to each row separately, not to the order total for the item.
- Top-level report rows do not receive a `default_warehouse` from the item data, so without an override their line warehouse is left to the order's own defaults.

**Formula**

stock_qty = max(required_qty, min_order_qty); qty = stock_qty / factor, ceiled when the unit is whole

**Evidence** [material_requirements_planning_report.py L1557–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1557-L1580) `get_purchase_order_item`; [material_requirements_planning_report.py L1612–1614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1612-L1614) `get_item_uom`; [material_requirements_planning_report.py L1622–1624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1622-L1624) `is_whole_number`; [material_requirements_planning_report.py L501–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L501-L503) `MaterialRequirementsPlanningReport.get_detailed_view_data`; [get_item_details.py L1887–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1887-L1915) `get_conversion_factor`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_purchase_order_qty_is_converted_to_the_purchase_uom`, `TestMaterialRequirementsPlanningReport.test_mps_qty_in_another_uom_is_ordered_in_that_uom`, `TestMaterialRequirementsPlanningReport.test_purchase_order_qty_is_converted_to_the_purchase_uom`, `TestMaterialRequirementsPlanningReport.test_mps_qty_in_another_uom_is_ordered_in_that_uom`

---

<a id="e-mfg-rest-328"></a>

### E-MFG-REST-328 · Unit conversion factor of an item

`calculation` · trigger `called-by:get_purchase_order_item; called-by:get_uom_conversion_factor` · applies to all transactions · confidence high

The conversion factor of a unit for an item is 1.0 when the item code or item is missing or the unit is the stock unit. Otherwise it is taken from the unit conversion table of the item or its template (`variant_of`) with the same stock unit, failing that from the general unit conversion between the two units, and finally 1.0. When both the item and its template define the unit, the definition of the record without variants (the item rather than the template) is taken first.

**Porting notes**

- The report caches the factor per item and unit within a request.

**Evidence** [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [material_requirements_planning_report.py L1617–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1617-L1619) `get_uom_conversion_factor`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-329"></a>

### E-MFG-REST-329 · Work orders created from MRP rows

`automation` · trigger `called-by:make_order` · applies to Work Order · confidence high

One draft Work Order is inserted per Manufacture row, with `production_item`, `bom_no`, `company`, `mps`, the item stock unit and the row `required_qty`; for a whole-number unit the quantity is first rounded to the Work Order `qty` precision and then up. `wip_warehouse` is the row `default_warehouse` and `fg_warehouse` the override or that default. The planned start is `release_date` or today, the planned end `delivery_date` or today. Mandatory-field checks are skipped and the user is told the number.

**Edge cases**

- The minimum order quantity is not applied to work orders.
- Only mandatory-field checks are skipped; the Work Order's normal validation still runs and can refuse the insert.
- When neither an override nor a row default gives a finished goods warehouse, the Work Order takes the BOM target warehouse, else the company default, else the item's default warehouse.

**Evidence** [material_requirements_planning_report.py L1583–1609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1583-L1609) `make_work_orders`; [work_order.py L732–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L732-L733) `WorkOrder.set_default_warehouse`; [work_order.py L751–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L751-L756) `WorkOrder.get_default_fg_warehouse`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_sub_assembly_work_order_uses_the_stock_uom`, `TestMaterialRequirementsPlanningReport.test_make_order_uses_the_bom_passed_on_the_row`, `TestMaterialRequirementsPlanningReport.test_sub_assembly_work_order_uses_the_stock_uom`

---

<a id="e-mfg-rest-330"></a>

### E-MFG-REST-330 · Parent work order does not explode a sub-assembly ordered with it

`automation` · trigger `called-by:make_order` · applies to Work Order · confidence high

When a selected Manufacture row is the parent (`parent_row_id`) of another selected Manufacture row, the parent's Work Order gets `use_multi_level_bom` set to 0, because the sub-assembly's own work order plans its materials. Parents whose sub-assemblies were not selected keep the default.

**Conditions**

- The sub-assembly row is itself among the rows ordered, so a covered sub-assembly row does not count.

**Evidence** [material_requirements_planning_report.py L1584–1598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1584-L1598) `make_work_orders`; [material_requirements_planning_report.py L1497–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1497-L1509) `make_order`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_only_the_parent_ordered_with_its_sub_assembly_skips_its_materials`, `TestMaterialRequirementsPlanningReport.test_only_the_parent_ordered_with_its_sub_assembly_skips_its_materials`

---

<a id="e-mfg-rest-331"></a>

### E-MFG-REST-331 · Work order without a work-in-progress warehouse gets the company default

`defaulting` · trigger `called-by:make_work_orders` · applies to Work Order · confidence high

A Work Order created from a row without a `default_warehouse` has no `wip_warehouse`; the Work Order's own warehouse defaulting then takes the company `default_wip_warehouse`, unless `skip_transfer` is set.

**Evidence** [work_order.py L729–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L729-L731) `WorkOrder.set_default_warehouse`; [material_requirements_planning_report.py L1600–1600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1600-L1600) `make_work_orders`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_work_order_keeps_the_company_wip_warehouse`

---

<a id="e-mfg-rest-332"></a>

### E-MFG-REST-332 · Process Loss Report: run, filters and columns

`report` · trigger `report:Process Loss Report` · applies to Process Loss Report · confidence high

The Process Loss Report refuses a `from_date` later than `to_date` and then lists work order, `production_item`, status, `qty_to_manufacture`, `produced_qty`, `process_loss_qty`, `total_pl_value`, `total_fg_value` and `total_rm_value`, the values being shown as plain numbers. The screen offers company (default the user's), item, work order, and dates defaulting to the start of the year and today. The report is open to the Manufacturing User role only.

**Refused when**

- The from date is after the to date.

**Edge cases**

- The screen marks its filters with a key named `mandatory`; the server code does not check that company or dates are given.

**Evidence** [process_loss_report.py L19–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L19-L25) `execute`; [process_loss_report.py L98–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L98-L151) `get_columns`; [process_loss_report.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.js#L4-L42) `<module>`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [process_loss_report.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.json#L1-L27) `<module>`

**Tests cited** `TestProcessLossReport.test_quantities_follow_the_report_dates`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-333"></a>

### E-MFG-REST-333 · Process Loss Report: which work orders and figures

`report` · trigger `report:Process Loss Report` · applies to Process Loss Report · confidence high

Work orders are joined to their submitted Stock Entries of purpose Manufacture for the filtered company with `posting_date` inside the dates, inclusive. Over all those entries of one work order, including entries without loss, the report sums `process_loss_qty`, the finished goods value (`total_incoming_value`) and the raw material value (`total_outgoing_value`). Only work orders whose summed loss is greater than 0 are listed. Optional `item` and `work_order` filters restrict by production item and name. No record-permission filtering or sort order is applied.

**Open questions**

- The finished goods value is the total incoming value of the entries, which may include value of other incoming lines than the finished item.

**Evidence** [process_loss_report.py L28–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L28-L65) `get_data`; [process_loss_report.py L89–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L89-L95) `get_stock_entry_conditions`

**Tests cited** `TestProcessLossReport.test_work_order_with_process_loss_is_listed`, `TestProcessLossReport.test_work_order_without_process_loss_is_not_listed`, `TestProcessLossReport.test_item_filter_scopes_rows`, `TestProcessLossReport.test_work_order_filter_scopes_rows`, `TestProcessLossReport.test_work_order_with_process_loss_is_listed`, `TestProcessLossReport.test_work_order_without_process_loss_is_not_listed`

---

<a id="e-mfg-rest-334"></a>

### E-MFG-REST-334 · Process Loss Report: manufactured and output quantity

`calculation` · trigger `called-by:get_data` · applies to Process Loss Report · confidence high

Per Manufacture Stock Entry, over its lines flagged `is_finished_item`, the manufactured quantity is the sum of `transfer_qty` of lines whose item is the work order's `production_item`, and the output quantity is the sum of `transfer_qty` of all such lines. Both are summed per work order, with 0 when there are none.

**Edge cases**

- An entry whose finished item differs from the work order's `production_item` counts in the output quantity but not in the manufactured quantity.

**Evidence** [process_loss_report.py L68–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L68-L86) `get_finished_items`; [process_loss_report.py L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L37-L44) `get_data`

**Tests cited** `TestProcessLossReport.test_quantities_follow_the_report_dates`, `TestProcessLossReport.test_process_loss_value_for_intermediate_operation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-335"></a>

### E-MFG-REST-335 · Process Loss Report: value of the loss

`calculation` · trigger `called-by:get_data` · applies to Process Loss Report · confidence high

The value of the lost quantity is the finished goods value shared over output plus loss: `process_loss_qty` times `total_fg_value`, divided by the sum of `output_qty` and `process_loss_qty`. No rounding is applied.

**Edge cases**

- Listed work orders have a loss above zero, so the divisor is positive unless the output quantity is negative.

**Formula**

total_pl_value = process_loss_qty * total_fg_value / (output_qty + process_loss_qty)

**Evidence** [process_loss_report.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L154-L157) `update_data_with_total_pl_value`; [process_loss_report.py L52–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L52-L52) `get_data`

**Tests cited** `TestProcessLossReport.test_process_loss_value_for_partial_production`, `TestProcessLossReport.test_process_loss_value_for_intermediate_operation`, `TestProcessLossReport.test_process_loss_value_for_partial_production`

---

<a id="e-mfg-rest-336"></a>

### E-MFG-REST-336 · Production Analytics: run, filters and columns

`report` · trigger `report:Production Analytics` · applies to Production Analytics · confidence high

Production Analytics refuses a from date after the to date, then shows one row per status with a first `status` column and one numeric column per period, plus a line chart. The screen requires company, from and to date (default the current fiscal year) and `range` (Weekly, Monthly by default, Quarterly or Yearly). The report definition has `add_total_row` set, so a total row is appended, and it is open to the roles Manufacturing User and Stock User.

**Refused when**

- The from date is after the to date.

**Evidence** [production_analytics.py L19–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L19-L25) `execute`; [production_analytics.py L28–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L28-L32) `get_columns`; [production_analytics.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.js#L4-L42) `<module>`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [production_analytics.json L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.json#L1-L30) `<module>`

**Tests cited** `TestProductionAnalytics.test_report_shape`

---

<a id="e-mfg-rest-337"></a>

### E-MFG-REST-337 · Production Analytics: period ranges and labels

`calculation` · trigger `called-by:get_data` · applies to Production Analytics · confidence high

Periods start at the from date rounded down to the start of its calendar month, calendar quarter, week or fiscal year according to `range`, last one month, three months, 7 days or 12 months, and follow each other until the to date, which ends the last period. Each period is labelled from its end date: ISO week number and year of the last day of that week for Weekly, month and year for Monthly, quarter and year for Quarterly, and for Yearly the end date of the fiscal year that contains it, not the fiscal year's name.

**Settings**

- The first day of a week follows the system setting, Sunday by default.

**Refused when**

- For Yearly, a date that lies in no active fiscal year is refused.

**Edge cases**

- The first period can start before the from date; work orders are still read only from the from date (rule [E-MFG-REST-339](/kb/rules/e-mfg-rest-3/#e-mfg-rest-339)).
- The fiscal year used for rounding the start is looked up without the company.

**Evidence** [production_analytics.py L104–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L104-L109) `build_ranges`; [stock_analytics.py L76–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L76-L123) `get_period_date_ranges`; [stock_analytics.py L126–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L126-L140) `get_period`; [data.py L518–525](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L518-L525) `get_first_day_of_week`; [utils.py L127–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L127-L143) `get_fiscal_years`

---

<a id="e-mfg-rest-338"></a>

### E-MFG-REST-338 · Production Analytics: period lookup and chart

`report` · trigger `called-by:get_data` · applies to Production Analytics · confidence high

A date belongs to the first period whose start and end include it, both inclusive; a date outside all periods belongs to none. The line chart has one series per status with the counts in period order.

**Evidence** [production_analytics.py L97–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L97-L101) `get_period_for_date`; [production_analytics.py L112–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L112-L121) `get_chart_data`

---

<a id="e-mfg-rest-339"></a>

### E-MFG-REST-339 · Production Analytics: which work orders are counted

`report` · trigger `called-by:get_data` · applies to Production Analytics · confidence high

Submitted work orders of the company that the user is permitted to see are read when their `creation` time or their `actual_end_date` lies from the from date to 23:59:59 on the to date.

**Evidence** [production_analytics.py L35–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L35-L55) `get_work_orders`

**Tests cited** `TestProductionAnalytics.test_counts_follow_user_permissions`, `TestProductionAnalytics.test_counts_follow_user_permissions`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-340"></a>

### E-MFG-REST-340 · Production Analytics: status classification per period

`calculation` · trigger `report:Production Analytics` · applies to Production Analytics · confidence high

The rows are Not Started, Overdue, Pending, Completed, Closed and Stopped. A Completed work order counts in the period of its `actual_end_date` and is ignored without one or outside the periods. Every other order counts in the period of its creation date, and is ignored when that date is outside all periods even if it was read because of its end date. Not Started, Closed and Stopped keep their status; any other status counts as Overdue when `planned_end_date` is before today, otherwise as Pending.

**Edge cases**

- A Completed order read only through its creation date, with an end date outside all periods, is not counted.

**Evidence** [production_analytics.py L58–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L58-L94) `get_data`; [production_analytics.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L16-L16) `<module>`

**Tests cited** `TestProductionAnalytics.test_submitted_work_order_increments_status_count`, `TestProductionAnalytics.test_submitted_work_order_increments_status_count`, `TestProductionAnalytics.test_report_shape`

---

<a id="e-mfg-rest-341"></a>

### E-MFG-REST-341 · Production Plan Summary: run, filter and columns

`report` · trigger `report:Production Plan Summary` · applies to Production Plan Summary, Production Plan · confidence high

The Production Plan Summary takes one `production_plan` and shows item code, item name, sales order, `document_type`, `document_name`, `bom_level`, `qty`, `produced_qty` (produced or received) and `pending_qty`. The screen requires the plan, offers only submitted plans and colours the item red while `pending_qty` is above 0 and green otherwise. The report is open to the Manufacturing User role, and the server applies no record-permission filter to the orders it reads.

**Evidence** [production_plan_summary.py L10–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L10-L15) `execute`; [production_plan_summary.py L18–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L18-L26) `get_data`; [production_plan_summary.py L175–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L175-L215) `get_column`; [production_plan_summary.js L4–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.js#L4-L33) `<module>`; [production_plan_summary.json L1–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.json#L1-L27) `<module>`

**Tests cited** `TestProductionPlanSummary.test_summary_scoped_to_its_own_plan`, `TestProductionPlanSummary.test_summary_scoped_to_its_own_plan`

---

<a id="e-mfg-rest-342"></a>

### E-MFG-REST-342 · Production Plan Summary: rows per work order of a finished good

`report` · trigger `report:Production Plan Summary` · applies to Production Plan Summary, Production Plan · confidence high

For each plan item (`po_items`) the submitted work orders matching its `production_plan_item`, BOM and item are taken oldest first. Each gives a row at level 0 with its produced quantity, the quantity still open at that point as `qty`, and that quantity less produced and process loss as pending. The open quantity of the next order is reduced by the produced quantity only.

**Conditions**

- Only orders linked to this plan contribute figures; the lookup is filled from work orders of the plan.

**Formula**

pending = open quantity - produced - loss; next open quantity = open quantity - produced

**Evidence** [production_plan_summary.py L29–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L29-L72) `get_production_plan_item_details`; [production_plan_summary.py L147–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L147-L161) `get_work_order_details`

**Tests cited** `TestProductionPlanSummary.test_summary_with_pending_work_order`, `TestProductionPlanSummary.test_summary_reflects_produced_qty`, `TestProductionPlanSummary.test_summary_with_pending_work_order`, `TestProductionPlanSummary.test_summary_reflects_produced_qty`

---

<a id="e-mfg-rest-343"></a>

### E-MFG-REST-343 · Production Plan Summary: total row of a finished good

`calculation` · trigger `report:Production Plan Summary` · applies to Production Plan Summary, Production Plan · confidence high

After its work order rows each plan item gets a summary row with `planned_qty` as quantity, the sum of produced quantities and a pending quantity. Without work orders the whole planned quantity is pending. With work orders, loss that was already replaced by ordering more than planned is not pending: unreplaced loss is total process loss minus the excess of ordered over planned (both floored at zero), and pending is planned minus produced minus unreplaced loss.

**Edge cases**

- Over-production makes the pending quantity negative.
- The total row has no sales order, item name or document.
- Without any work order the pending quantity is the planned quantity.

**Formula**

pending = planned - produced - max(loss - max(ordered - planned, 0), 0)

**Evidence** [production_plan_summary.py L73–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L73-L85) `get_production_plan_item_details`; [production_plan_summary.py L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L132-L138) `get_summary_pending_qty`

**Tests cited** `TestProductionPlanSummary.test_summary_without_work_order`, `TestProductionPlanSummary.test_process_loss_is_not_pending`, `TestProductionPlanSummary.test_replacement_work_order_for_lost_qty_is_not_negative`, `TestProductionPlanSummary.test_split_work_orders_with_lost_qty_leave_nothing_pending`, `TestProductionPlanSummary.test_replacement_work_order_keeps_lost_qty_pending`, `TestProductionPlanSummary.test_summary_without_work_order`

---

<a id="e-mfg-rest-344"></a>

### E-MFG-REST-344 · Production Plan Summary: rounding of pending quantity

`calculation` · trigger `called-by:get_summary_pending_qty` · applies to Production Plan Summary, Production Plan · confidence high

A pending quantity is quantity minus produced minus process loss, with missing values as zero, rounded to the precision of the Work Order `qty` field.

**Evidence** [production_plan_summary.py L141–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L141-L144) `get_pending_qty`

**Tests cited** `TestProductionPlanSummary.test_pending_qty_is_rounded_to_the_qty_precision`, `TestProductionPlanSummary.test_pending_qty_is_rounded_to_the_qty_precision`

---

<a id="e-mfg-rest-345"></a>

### E-MFG-REST-345 · Production Plan Summary: sub-assembly rows

`report` · trigger `report:Production Plan Summary` · applies to Production Plan Summary, Production Plan · confidence high

Under each plan item, each of its sub-assembly items lists its submitted orders oldest first: Purchase Order Item parents when `type_of_manufacturing` is Subcontract, otherwise work orders. Each row is indented one level below the sub-assembly `indent`, shows the sub-assembly `qty`, BOM level, produced quantity and the pending quantity from the still open quantity, which then drops by the produced quantity. A sub-assembly with no submitted order produces no row.

**Edge cases**

- A purchase order with several lines for one sub-assembly is listed once per line, each with the same figures.
- The sub-assembly rows follow the finished good's total row and have no total row of their own.
- An order not indexed for this plan shows zero produced.

**Evidence** [production_plan_summary.py L88–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L88-L129) `get_production_plan_sub_assembly_item_details`

---

<a id="e-mfg-rest-346"></a>

### E-MFG-REST-346 · Production Plan Summary: received quantity of purchase orders

`calculation` · trigger `report:Production Plan Summary` · applies to Production Plan Summary, Production Plan · confidence high

Submitted Purchase Order Items of the plan are indexed by order and by finished item (`fg_item`) or else item. Their produced quantity is `received_qty`; for a subcontracting line it is divided by the service quantity per finished unit (`qty` over `fg_item_qty`, or 1 if that ratio is zero). Only the first line found per order and item is kept, so further lines are not added.

**Edge cases**

- A subcontracting line with a zero `fg_item_qty` makes the division fail.

**Formula**

finished received = received quantity / (service quantity / finished quantity)

**Evidence** [production_plan_summary.py L164–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L164-L172) `get_purchase_order_details`

---

<a id="e-mfg-rest-347"></a>

### E-MFG-REST-347 · Production Planning Report: run order and precision

`report` · trigger `report:Production Planning Report` · applies to Production Planning Report · confidence high

The Production Planning Report selects open orders, loads their raw materials, item default warehouses, stock and open purchases, allots stock and then builds the columns. Quantities are rounded to the system default `float_precision`, or 3 when that is not set.

**Evidence** [production_planning_report.py L19–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L19-L23) `ProductionPlanReport.__init__`; [production_planning_report.py L25–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L25-L34) `ProductionPlanReport.execute_report`; [production_planning_report.py L14–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L14-L15) `execute`

---

<a id="e-mfg-rest-349"></a>

### E-MFG-REST-349 · Production Planning Report: open work orders

`report` · trigger `report:Production Planning Report` · applies to Production Planning Report · confidence high

When based on Work Order, submitted work orders whose status is not Completed, Stopped or Closed are selected, for the company and `docnames` filters when given. The warehouse is `fg_warehouse` and the order quantity `qty`. They are ordered by `planned_start_date` when `order_by` is Planned Start Date, then by name.

**Evidence** [production_planning_report.py L36–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L36-L65) `ProductionPlanReport.get_open_orders`; [production_planning_report.py L120–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L120-L126) `ProductionPlanReport.get_open_orders`

---

<a id="e-mfg-rest-350"></a>

### E-MFG-REST-350 · Production Planning Report: open sales order and material request lines

`report` · trigger `report:Production Planning Report` · applies to Production Planning Report · confidence high

For Sales Order, lines of submitted orders are selected where `stock_qty` exceeds `produced_qty`, `per_delivered` is under 100 and the status is not Completed or Closed; the order is by delivery date or by `base_grand_total` descending. For Material Request, lines of submitted requests of type Manufacture with `per_ordered` under 100 and status not Stopped are selected, ordered by `schedule_date` when `order_by` is Required Date. Both then order by document and line, and honour the company and `docnames` filters. The quantity is `stock_qty`.

**Evidence** [production_planning_report.py L67–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L67-L125) `ProductionPlanReport.get_open_orders`

---

<a id="e-mfg-rest-351"></a>

### E-MFG-REST-351 · Production Planning Report: pending quantity of an order line

`calculation` · trigger `called-by:ProductionPlanReport.get_open_orders` · applies to Production Planning Report · confidence high

The quantity still to make is the order quantity minus the largest of `produced_qty`, `delivered_qty` times `conversion_factor`, and `ordered_qty`, each zero when absent. Lines with nothing left (zero or less) are dropped. The quantity is not rounded here.

**Formula**

pending = qty - max(produced, delivered * conversion_factor, ordered)

**Evidence** [production_planning_report.py L128–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L128-L135) `ProductionPlanReport.set_pending_qty`

**Tests cited** `TestProductionPlanningReport.test_only_pending_quantities_are_planned`, `TestProductionPlanningReport.test_pending_qty_is_not_rounded_before_bom_expansion`

---

<a id="e-mfg-rest-352"></a>

### E-MFG-REST-352 · Production Planning Report: materials of work orders

`calculation` · trigger `called-by:ProductionPlanReport.execute_report` · applies to Production Planning Report · confidence high

For Work Orders the materials are the submitted Work Order Item rows of the selected orders that have a `source_warehouse`. The required quantity is what remains: `required_qty` less the issued quantity, which is the larger of `transferred_qty` and `consumed_qty` minus `returned_qty`, not below zero, rounded to the report precision. Those source warehouses are added to the warehouses whose stock and purchases are looked up.

**Conditions**

- There is at least one open order.

**Edge cases**

- Rows without a source warehouse are not reported.

**Porting notes**

- The stored `consumed_qty` already includes `returned_qty`, which is why the returned quantity is deducted after taking the larger figure.

**Formula**

required = round(max(required - (max(transferred, consumed) - returned), 0))

**Evidence** [production_planning_report.py L145–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L145-L173) `ProductionPlanReport.get_raw_materials`; [work_order.py L2666–2668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2666-L2668) `WorkOrder.update_consumed_qty_for_required_items`

**Tests cited** `TestProductionPlanningReport.test_extra_transfer_leaves_no_negative_demand`, `TestProductionPlanningReport.test_returned_material_is_needed_again`

---

<a id="e-mfg-rest-353"></a>

### E-MFG-REST-353 · Production Planning Report: materials from BOMs

`calculation` · trigger `called-by:ProductionPlanReport.execute_report` · applies to Production Planning Report · confidence high

For Sales Orders and Material Requests the line BOM is used, or the item `default_bom` when it has none (and is remembered on the line). With `include_subassembly_raw_materials` the BOM Explosion Item rows give the quantity per unit as `qty_consumed_per_unit`; otherwise BOM Item rows give `stock_qty` divided by the BOM `quantity`. Only submitted BOMs are read, ordered by BOM and line.

**Edge cases**

- An order whose BOM yields no material line is left out of the report.

**Evidence** [production_planning_report.py L175–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L175-L222) `ProductionPlanReport.get_raw_materials`

**Tests cited** `TestProductionPlanningReport.test_required_qty_is_in_the_stock_uom`

---

<a id="e-mfg-rest-354"></a>

### E-MFG-REST-354 · Production Planning Report: default warehouses of items

`report` · trigger `called-by:ProductionPlanReport.execute_report` · applies to Production Planning Report · confidence high

When there are orders and items, the company's Item Default rows of all produced and material items are read; their `default_warehouse` is remembered per item and added to the warehouses whose stock and purchases are looked up.

**Evidence** [production_planning_report.py L224–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L224-L236) `ProductionPlanReport.get_item_details`

---

<a id="e-mfg-rest-355"></a>

### E-MFG-REST-355 · Production Planning Report: stock balances used

`report` · trigger `called-by:ProductionPlanReport.execute_report` · applies to Production Planning Report · confidence high

Stock is read only from Bins whose item is a produced or material item and whose warehouse is in the collected warehouse list, keeping one balance per item and warehouse (`actual_qty`, `ordered_qty`, `projected_qty`). A `raw_material_warehouse` filter adds that warehouse and all its descendants, read without permission checks. Nothing is read when there is no open order or no material.

**Edge cases**

- The balances are held in memory and reduced as orders consume them, so the order of the orders decides who gets scarce stock.

**Evidence** [production_planning_report.py L238–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L238-L255) `ProductionPlanReport.get_bin_details`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

---

<a id="e-mfg-rest-356"></a>

### E-MFG-REST-356 · Production Planning Report: expected purchases

`report` · trigger `called-by:ProductionPlanReport.execute_report` · applies to Production Planning Report · confidence high

Expected arrivals are grouped by item and warehouse from submitted Purchase Orders not Closed, Completed or Cancelled, using lines with `qty` above `received_qty`, limited to the report items and warehouses but not to the chosen company. The arrival quantity is the sum of the unreceived quantity times `conversion_factor`, and the arrival date the earliest `schedule_date`.

**Edge cases**

- An arrival is shown on every material row of that item and warehouse and is never used up or added to the allotted quantity.

**Formula**

arrival_qty = sum((qty - received_qty) * conversion_factor)

**Evidence** [production_planning_report.py L257–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L257-L287) `ProductionPlanReport.get_purchase_details`

**Tests cited** `TestProductionPlanningReport.test_arrival_qty_is_in_the_stock_uom`

---

<a id="e-mfg-rest-357"></a>

### E-MFG-REST-357 · Production Planning Report: finished stock available to each order

`calculation` · trigger `called-by:ProductionPlanReport.execute_report` · applies to Production Planning Report · confidence high

Orders are processed in the selected order; one without raw materials (keyed by work order name or BOM) is skipped. Its available quantity is the smaller of the actual stock of the produced item in the order warehouse and the pending quantity, when stock is positive, and is deducted from that balance so later orders and picks cannot reuse it. `for_warehouse` records the order warehouse. The pending quantity itself is not reduced.

**Evidence** [production_planning_report.py L289–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L289-L311) `ProductionPlanReport.prepare_data`

---

<a id="e-mfg-rest-358"></a>

### E-MFG-REST-358 · Production Planning Report: required quantity and source warehouses of a material

`calculation` · trigger `called-by:ProductionPlanReport.prepare_data` · applies to Production Planning Report · confidence high

Except for Work Orders the required quantity is per-unit quantity times the pending order quantity, rounded to the report precision. The warehouses to pick from are chosen in this order of precedence: the `raw_material_warehouse` filter with all its descendants when set; else, for a Work Order material row, its source warehouse; else the default warehouse of the item when it has one; else the warehouse of the order.

**Edge cases**

- An order without a warehouse, for an item without a default warehouse, has no balance to read and so shows the whole requirement as unallotted.

**Porting notes**

- The same material record is reused by all orders sharing a BOM and is overwritten while picking; copy it per order in a port.

**Formula**

required_qty = round(required_qty_per_unit * qty_to_manufacture, precision)

**Evidence** [production_planning_report.py L313–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L313-L333) `ProductionPlanReport.update_raw_materials`

**Tests cited** `TestProductionPlanningReport.test_material_without_default_warehouse_uses_the_order_warehouse`, `TestProductionPlanningReport.test_material_is_allotted_from_its_default_warehouse`

---

<a id="e-mfg-rest-359"></a>

### E-MFG-REST-359 · Production Planning Report: allotting stock across warehouses

`calculation` · trigger `called-by:ProductionPlanReport.update_raw_materials` · applies to Production Planning Report · confidence high

Candidate warehouses are tried in turn until nothing remains. Where the balance rounded to the report precision is positive, the allotment is the smaller of the remaining quantity and the balance, rounded; the remainder is reduced and the balance consumed. Without a raw material warehouse filter there is only one candidate, so each material gets one row whether or not stock exists. With the filter a row is emitted only where something was allotted, or for the last warehouse when nothing at all was.

**Edge cases**

- A material with no remaining requirement produces no row, and an order whose materials all have none does not appear at all.
- Every emitted row repeats the full `required_qty`, so summing that column over several warehouse rows overstates the need.
- Only the first row emitted for an order carries the order fields.

**Porting notes**

- Each emitted row also carries the expected purchase of that item and warehouse when there is one.

**Evidence** [production_planning_report.py L343–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L343-L376) `ProductionPlanReport.pick_materials_from_warehouses`

**Tests cited** `TestProductionPlanningReport.test_next_warehouse_allots_only_the_remaining_qty`, `TestProductionPlanningReport.test_fractional_requirement_is_fully_allotted`, `TestProductionPlanningReport.test_fractional_requirements_are_fully_allotted_across_orders`

---

<a id="e-mfg-rest-360"></a>

### E-MFG-REST-360 · Production Planning Report: shortfall row

`calculation` · trigger `called-by:ProductionPlanReport.prepare_data` · applies to Production Planning Report · confidence high

With a raw material warehouse, when a material was only partly allotted, one extra row is added for the rest: its warehouse is the raw material warehouse, `required_qty` the remainder and `allotted_qty` zero. When nothing was allotted no extra row is added, because the last warehouse row already shows the full requirement.

**Evidence** [production_planning_report.py L335–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L335-L341) `ProductionPlanReport.update_raw_materials`

**Tests cited** `TestProductionPlanningReport.test_shortfall_is_reported_once`

---

<a id="e-mfg-rest-361"></a>

### E-MFG-REST-361 · Production Planning Report: blank order fields of material rows

`report` · trigger `called-by:ProductionPlanReport.pick_materials_from_warehouses` · applies to Production Planning Report · confidence high

Every material row starts with empty `work_order`, `sales_order`, `production_item`, `production_item_name`, `qty_to_manufacture` and `produced_qty`, so that only the first row of an order shows them.

**Evidence** [production_planning_report.py L378–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L378-L388) `ProductionPlanReport.get_args`

---

<a id="e-mfg-rest-362"></a>

### E-MFG-REST-362 · Production Planning Report: columns

`report` · trigger `report:Production Planning Report` · applies to Production Planning Report · confidence high

The columns are the document `name`, item, item name, `for_warehouse`, `qty_to_manufacture`, `available_qty`, an ordering column labelled with `order_by` (`delivery_date`; `base_grand_total` as currency for Sales Orders ordered by Total Amount; `schedule_date` for Material Requests; `planned_start_date` for Work Orders), then material code and name, `warehouse`, `required_qty`, `allotted_qty`, `arrival_date` and `arrival_qty`.

**Evidence** [production_planning_report.py L390–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L390-L473) `ProductionPlanReport.get_columns`

---

<a id="e-mfg-rest-363"></a>

### E-MFG-REST-363 · Quality Inspection Summary: rows and filters

`report` · trigger `report:Quality Inspection Summary` · applies to Quality Inspection Summary, Quality Inspection · confidence high

The summary lists submitted Quality Inspections the user is permitted to see whose `report_date` lies between the two dates, oldest first, optionally restricted by `status`, `item_code` and `inspected_by`. A from date after the to date is refused. The screen defaults the dates to the last twelve months up to today and offers Accepted or Rejected as status.

**Refused when**

- The from date is after the to date.

**Open questions**

- A dashboard chart runs this report with no filters; how the framework treats the then empty date range was not established.

**Evidence** [quality_inspection_summary.py L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/quality_inspection_summary/quality_inspection_summary.py#L11-L17) `execute`; [quality_inspection_summary.py L20–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/quality_inspection_summary/quality_inspection_summary.py#L20-L44) `get_data`; [quality_inspection_summary.js L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/quality_inspection_summary/quality_inspection_summary.js#L4-L39) `<module>`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [dashboard_fixtures.py L101–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L101-L117) `<module>`

**Tests cited** `TestQualityInspectionSummary.test_draft_inspections_are_left_out`

---

<a id="e-mfg-rest-364"></a>

### E-MFG-REST-364 · Quality Inspection Summary: chart

`report` · trigger `report:Quality Inspection Summary` · applies to Quality Inspection Summary, Quality Inspection · confidence high

A donut chart counts the listed inspections that are Rejected and Accepted, in that order; other statuses are not counted.

**Evidence** [quality_inspection_summary.py L47–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/quality_inspection_summary/quality_inspection_summary.py#L47-L67) `get_chart_data`

**Tests cited** `TestQualityInspectionSummary.test_cancelled_status_does_not_break_the_chart`, `TestQualityInspectionSummary.test_chart_counts_only_permitted_inspections`

---

<a id="e-mfg-rest-365"></a>

### E-MFG-REST-365 · Quality Inspection Summary: columns

`report` · trigger `report:Quality Inspection Summary` · applies to Quality Inspection Summary, Quality Inspection · confidence high

The columns are id, `report_date`, status (only when no status filter is chosen), item code, item name, `sample_size`, `inspection_type`, `reference_type`, `reference_name` and `inspected_by`.

**Evidence** [quality_inspection_summary.py L70–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/quality_inspection_summary/quality_inspection_summary.py#L70-L128) `get_columns`

---

<a id="e-mfg-rest-366"></a>

### E-MFG-REST-366 · Consumed Materials: which work orders and company restriction

`report` · trigger `report:Work Order Consumed Materials` · applies to Work Order Consumed Materials, Work Order · confidence high

The report lists material lines of submitted work orders whose status is In Process, Completed, Stopped or Closed and whose `creation` lies between the two dates; `name`, `production_item`, `company` and `status` filters narrow this, a chosen status replacing the four-status list. Lines are read without record permission checks, except that Company user permissions applying to Work Order restrict the companies read. A from date after the to date is refused. The report is open to the Manufacturing User and Stock User roles.

**Refused when**

- The from date is after the to date.

**Edge cases**

- A user without any Company permission that applies to Work Order is not restricted by company.

**Evidence** [work_order_consumed_materials.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L12-L19) `execute`; [work_order_consumed_materials.py L75–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L75-L88) `get_filter_condition`; [work_order_consumed_materials.py L22–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L22-L30) `get_data`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [work_order_consumed_materials.json L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.json#L1-L32) `<module>`

**Tests cited** `TestWorkOrderConsumedMaterials.test_closed_work_orders_are_listed`, `TestWorkOrderConsumedMaterials.test_company_user_permission_limits_work_orders`

---

<a id="e-mfg-rest-367"></a>

### E-MFG-REST-367 · Consumed Materials: net and extra consumption

`calculation` · trigger `report:Work Order Consumed Materials` · applies to Work Order Consumed Materials, Work Order · confidence high

Net consumption is `consumed_qty` minus `returned_qty`. Extra consumption is net consumption minus `required_qty` when net consumption is non-zero and larger, else 0; for a line flagged `is_additional_item` it is the whole net consumption. With `show_extra_consumed_materials` only lines with non-zero extra consumption are listed. No rounding is applied.

**Edge cases**

- An additional item with no net consumption has no extra consumption and is left out when only excess lines are asked for.

**Porting notes**

- The stored `consumed_qty` of a material line includes its `returned_qty`, so it must be deducted to obtain the real consumption.

**Formula**

net = consumed - returned; extra = net - required (if positive)

**Evidence** [work_order_consumed_materials.py L32–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L32-L42) `get_data`; [work_order.py L2666–2668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2666-L2668) `WorkOrder.update_consumed_qty_for_required_items`

**Tests cited** `TestWorkOrderConsumedMaterials.test_returned_qty_is_in_the_stock_uom`, `TestWorkOrderConsumedMaterials.test_consumed_qty_leaves_out_the_returned_qty`

---

<a id="e-mfg-rest-368"></a>

### E-MFG-REST-368 · Consumed Materials: grouping and columns

`report` · trigger `report:Work Order Consumed Materials` · applies to Work Order Consumed Materials, Work Order · confidence high

Lines are grouped by work order and production item; after the first line of a group `name`, `status`, `production_item`, `qty` and `produced_qty` are blanked. Columns are those five, raw material code and name, required, transferred, consumed, extra consumed and returned quantity.

**Evidence** [work_order_consumed_materials.py L44–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L44-L54) `get_data`; [work_order_consumed_materials.py L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L57-L72) `get_fields`; [work_order_consumed_materials.py L91–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L91-L138) `get_columns`

---

<a id="e-mfg-rest-370"></a>

### E-MFG-REST-370 · Work Order Stock Report: which work orders

`report` · trigger `report:Work Order Stock Report` · applies to Work Order Stock Report, Work Order · confidence high

The report covers submitted work orders in status Not Started, In Process, Stock Reserved or Stock Partially Reserved, ordered by `planned_start_date` then name; stock is shared out in that order. No company filter or record permission is applied. The only filter is an optional warehouse.

**Evidence** [work_order_stock_report.py L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L13-L17) `execute`; [work_order_stock_report.py L196–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L196-L207) `get_work_orders`; [work_order_stock_report.js L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.js#L4-L12) `<module>`

**Tests cited** `TestWorkOrderStockReport.test_closed_and_stopped_work_orders_are_left_out`

---

<a id="e-mfg-rest-371"></a>

### E-MFG-REST-371 · Work Order Stock Report: row assembly

`report` · trigger `report:Work Order Stock Report` · applies to Work Order Stock Report, Work Order · confidence high

With no work order the report is empty. Otherwise one row is made per material line of each order; a line whose source warehouse has no warehouse left after the warehouse filter is skipped. The rows are finally sorted by work order name, keeping the allocation that was done in start date order.

**Evidence** [work_order_stock_report.py L20–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L20-L38) `get_item_list`

**Tests cited** `TestWorkOrderStockReport.test_rows_are_listed_by_work_order_name`, `TestWorkOrderStockReport.test_warehouse_filter_limits_the_rows`

---
