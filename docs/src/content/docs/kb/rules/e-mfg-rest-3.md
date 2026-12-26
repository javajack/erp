---
title: "E-MFG-REST: rules 241 to 360"
description: "Rule catalogue for Remaining manufacturing documents and reports, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Remaining manufacturing documents and reports](/kb/manufacturing/e-mfg-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-rest-241"></a>

### E-MFG-REST-241 · Manufacturer details per item

`report` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

All Item Manufacturer records are collected per item: the list of manufacturers and the list of part numbers.

**Evidence** [bom_stock_analysis.py L313–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L313-L322) `get_manufacturer_records`

---

<a id="e-mfg-rest-242"></a>

### E-MFG-REST-242 · BOM Variance Report columns

`report` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

Columns are work order, BOM No (only when no `bom_no` filter), finished good, ordered quantity, produced quantity, raw material, required quantity and consumed quantity.

**Evidence** [bom_variance_report.py L15–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L15-L19) `execute`; [bom_variance_report.py L22–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L22-L69) `get_columns`

---

<a id="e-mfg-rest-243"></a>

### E-MFG-REST-243 · Work orders in the variance report

`report` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

Only submitted Work Orders with `produced_qty` above 0 that the user may read are listed. A `work_order` filter selects one; otherwise a `bom_no` filter selects those of that BOM.

**Evidence** [bom_variance_report.py L72–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L72-L82) `get_data`; [bom_variance_report.py L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L108-L114) `get_work_order_query`

---

<a id="e-mfg-rest-244"></a>

### E-MFG-REST-244 · Required quantity scaled to actual output

`calculation` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

Each work order row is followed by its material rows. A material's required quantity is scaled by produced quantity over the expected output, where expected output is the ordered `qty` reduced by the BOM `process_loss_percentage`; if that is zero the ordered quantity is used.

**Formula**

required = required_qty * produced_qty / (qty * (1 - loss% / 100))

**Evidence** [bom_variance_report.py L83–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L83-L94) `get_data`; [bom_variance_report.py L97–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L97-L105) `get_planned_loss_percentage`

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

**Evidence** [bom_variance_report.py L134–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L134-L144) `set_consumed_qty`; [work_order.py L3864–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3864-L3886) `get_consumed_qty_by_work_order`; [work_order.py L3911–3918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3911-L3918) `split_item_qty`; [work_order.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L61-L61) `<module>`

---

<a id="e-mfg-rest-247"></a>

### E-MFG-REST-247 · Work order picker of the variance report

`integration` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

The picker lists submitted Work Orders with production whose name starts with the typed text, in name order with paging, narrowed by `bom_no` when given.

**Evidence** [bom_variance_report.py L149–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L149-L162) `get_work_orders`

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

**Formula**

operating_cost = hour_rate * total_time_in_mins / 60

**Evidence** [cost_of_poor_quality_report.py L22–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L22-L55) `get_data`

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

---

<a id="e-mfg-rest-252"></a>

### E-MFG-REST-252 · Time and cost limited to the date window

`calculation` · trigger `report:Cost of Poor Quality Report` · applies to Cost of Poor Quality Report · confidence high

With a date filter, each card's time logs that have both times are cut to the window and empty pieces dropped. Overlapping pieces are merged before counting minutes. Total time is rounded to 2 decimals and cost is `hour_rate` times the unrounded minutes divided by 60; a card without pieces shows 0.

**Evidence** [cost_of_poor_quality_report.py L58–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L58-L59) `get_data`; [cost_of_poor_quality_report.py L105–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L105-L130) `clip_to_date_range`; [cost_of_poor_quality_report.py L133–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.py#L133-L136) `clip_time_log`; [job_card.py L2621–2646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2621-L2646) `get_workstation_minutes`

---

<a id="e-mfg-rest-253"></a>

### E-MFG-REST-253 · Downtime Analysis selection and hours

`calculation` · trigger `report:Downtime Analysis` · applies to Downtime Analysis report · confidence high

A From date after the To date is refused. Downtime Entries the user may list that overlap the window are read, optionally for one workstation, without a row limit. Each shows the hours of the part inside the window; the column is labelled in hours although the stored field is minutes.

**Refused when**

- Refused when the From date is later than the To date.

**Formula**

hours = min(to_time, to_date) - max(from_time, from_date)

**Evidence** [downtime_analysis.py L12–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.py#L12-L17) `execute`; [downtime_analysis.py L20–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.py#L20-L50) `get_data`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-mfg-rest-254"></a>

### E-MFG-REST-254 · Downtime Analysis chart

`report` · trigger `report:Downtime Analysis` · applies to Downtime Analysis report · confidence high

A bar chart sums, per workstation in name order, the row hours each rounded to 2 decimals.

**Evidence** [downtime_analysis.py L53–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.py#L53-L72) `get_chart_data`

---

<a id="e-mfg-rest-255"></a>

### E-MFG-REST-255 · Downtime Analysis columns

`report` · trigger `report:Downtime Analysis` · applies to Downtime Analysis report · confidence high

Columns are entry, machine, operator, from time, to time, downtime in hours, stop reason and remarks.

**Evidence** [downtime_analysis.py L75–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.py#L75-L103) `get_columns`

---

<a id="e-mfg-rest-256"></a>

### E-MFG-REST-256 · Forecast report setup

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

A From date after the To date is refused. The source document type is `based_on_document` and its item table; the measure is `qty` or `amount`, shown as Float or company currency. The report builds history, forecasts, totals, columns, chart and summary.

**Refused when**

- Refused when the From date is later than the To date.

**Evidence** [exponential_smoothing_forecasting.py L15–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L15-L18) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [exponential_smoothing_forecasting.py L45–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L45-L52) `ForecastingReport.__init__`; [exponential_smoothing_forecasting.py L54–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L54-L64) `ForecastingReport.execute_report`

---

<a id="e-mfg-rest-257"></a>

### E-MFG-REST-257 · Forecast history periods and averages

`calculation` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

Periods of the chosen periodicity run from `from_date` minus `no_of_years` years to `to_date`, ignoring fiscal years. History is summed per item and warehouse into the period containing its date. The average is the sum of period values divided by the number of non-zero periods.

**Formula**

avg = sum(period values) / count(non-zero periods)

**Evidence** [exponential_smoothing_forecasting.py L66–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L66-L101) `ForecastingReport.prepare_periodical_data`; [financial_statements.py L236–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L236-L258) `get_period_list`

---

<a id="e-mfg-rest-258"></a>

### E-MFG-REST-258 · Forecast history selection

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

Read permission on the source document type is required. History is the submitted documents of the company dated before `from_date` that the user may see, using `posting_date` for Delivery Note and Sales Invoice and `transaction_date` otherwise, with `stock_qty` as quantity and `base_amount` as amount. Item and warehouse (with its child warehouses) filters apply.

**Refused when**

- Refused without read permission on the source document type.

**Evidence** [exponential_smoothing_forecasting.py L103–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L103-L146) `ForecastingReport.get_data_for_forecast`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

---

<a id="e-mfg-rest-259"></a>

### E-MFG-REST-259 · Exponential smoothing step

`calculation` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

Walking the periods in order, the first period with data gets the average (or its value) as forecast. Each later period gets the previous forecast plus `smoothing_constant` times previous actual minus previous forecast. A period starting on or after `from_date` uses its own forecast as the actual. A zero forecast is not carried into the chain.

**Formula**

F(t) = F(t-1) + alpha * (A(t-1) - F(t-1))

**Evidence** [exponential_smoothing_forecasting.py L22–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L22-L41) `ExponentialSmoothingForecast.forecast_future_data`

---

<a id="e-mfg-rest-260"></a>

### E-MFG-REST-260 · Forecast rows

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

One row per item and warehouse pair with history; no rows when there is none.

**Evidence** [exponential_smoothing_forecasting.py L148–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L148-L155) `ForecastingReport.prepare_final_data`

---

<a id="e-mfg-rest-261"></a>

### E-MFG-REST-261 · Forecast total row

`calculation` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

When there are rows, a Total Quantity row sums every period's actual and forecast values.

**Evidence** [exponential_smoothing_forecasting.py L157–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L157-L175) `ForecastingReport.add_total`

---

<a id="e-mfg-rest-262"></a>

### E-MFG-REST-262 · Forecast columns

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

After item and warehouse, Yearly, Half-Yearly and Quarterly show every period and other periodicities only periods from `from_date`. Periods from `from_date` show the forecast and are labelled so; earlier ones show actuals.

**Evidence** [exponential_smoothing_forecasting.py L177–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L177-L218) `ForecastingReport.get_columns`

---

<a id="e-mfg-rest-263"></a>

### E-MFG-REST-263 · Forecast chart

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

A line chart takes the total row: demand for periods before `from_date` and forecast for all periods.

**Evidence** [exponential_smoothing_forecasting.py L220–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L220-L252) `ForecastingReport.get_chart_data`

---

<a id="e-mfg-rest-264"></a>

### E-MFG-REST-264 · Forecast summary figures

`report` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

The summary shows total past demand, total past forecast and total future forecast in the company currency or quantity.

**Evidence** [exponential_smoothing_forecasting.py L254–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L254-L278) `ForecastingReport.get_summary_data`

---

<a id="e-mfg-rest-265"></a>

### E-MFG-REST-265 · Job Card Summary selection

`report` · trigger `report:Job Card Summary` · applies to Job Card Summary report · confidence high

A From date after the To date is refused. Job Cards with `docstatus` below 2 and `posting_date` in the range are listed with the user's permissions, filtered by work orders, production items, workstation, operation, status and company. Each shows the earliest start and latest end of its time logs.

**Refused when**

- Refused when the From date is later than the To date.

**Open questions**

- Whether the framework list call applies a default row limit.

**Evidence** [job_card_summary.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L13-L20) `execute`; [job_card_summary.py L23–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L23-L79) `get_data`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

---

<a id="e-mfg-rest-266"></a>

### E-MFG-REST-266 · Job Card Summary chart

`calculation` · trigger `report:Job Card Summary` · applies to Job Card Summary report · confidence high

Monthly buckets cover the range from the start of the first month. Cards are counted by posting date as Completed when their status is Completed and as Open otherwise, shown as a bar chart.

**Evidence** [job_card_summary.py L82–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L82-L97) `get_chart_data`; [job_card_summary.py L100–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L100-L121) `prepare_chart_data`; [stock_analytics.py L76–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L76-L99) `get_period_date_ranges`

---

<a id="e-mfg-rest-267"></a>

### E-MFG-REST-267 · Job Card Summary columns

`report` · trigger `report:Job Card Summary` · applies to Job Card Summary report · confidence high

Columns are job card, posting date, status (only without a status filter), work order, production item, item name, workstation, operation, completed quantity, from time, to time and time in minutes.

**Evidence** [job_card_summary.py L124–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.py#L124-L189) `get_columns`

---

<a id="e-mfg-rest-268"></a>

### E-MFG-REST-268 · MRP run order

`automation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

A From date after the To date is refused. The run reads schedule demand, adds sales forecast demand, loads BOM materials and stock, adds unplanned sales orders, reads open work orders, purchase orders and component sales orders, and then nets the rows. Quantities use the precision of the schedule's planned quantity.

**Refused when**

- Refused when the From date is later than the To date.

**Evidence** [material_requirements_planning_report.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L29-L35) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [material_requirements_planning_report.py L39–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L39-L41) `MaterialRequirementsPlanningReport.__init__`; [material_requirements_planning_report.py L43–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L43-L63) `MaterialRequirementsPlanningReport.generate_mrp`

---

<a id="e-mfg-rest-269"></a>

### E-MFG-REST-269 · Demand from the Master Production Schedule

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Schedule items with delivery date in the range are read, narrowed by parent warehouse, schedule and item code when given. Each planned quantity is multiplied by the conversion factor of its unit.

**Evidence** [material_requirements_planning_report.py L854–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L854-L901) `MaterialRequirementsPlanningReport.get_mps_data`; [material_requirements_planning_report.py L1618–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1618-L1619) `get_uom_conversion_factor`

---

<a id="e-mfg-rest-270"></a>

### E-MFG-REST-270 · Items planned by MRP

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The items are the distinct items of the schedule rows plus, when a schedule is chosen, the items of its sales forecast.

**Evidence** [material_requirements_planning_report.py L903–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L903-L926) `MaterialRequirementsPlanningReport.get_items_from_mps`

---

<a id="e-mfg-rest-271"></a>

### E-MFG-REST-271 · Unplanned sales order demand

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Submitted Sales Orders not Closed, Completed or Stopped are read for the planned items, by delivery date in range and warehouse (descendants of a group). Pending quantity is `qty` minus `delivered_qty`, times `conversion_factor`.

**Evidence** [material_requirements_planning_report.py L65–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L65-L112) `MaterialRequirementsPlanningReport.add_non_planned_orders`; [material_requirements_planning_report.py L151–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L151-L156) `MaterialRequirementsPlanningReport.get_orders_to_skip`

---

<a id="e-mfg-rest-272"></a>

### E-MFG-REST-272 · Only demand beyond the schedule is added

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Orders already listed on the schedule reduce the planned quantity of the same item and date, not below 0. Other order demand per item and date, minus the remaining planned quantity, is added as an unplanned row when positive.

**Formula**

unplanned = order demand - max(planned - demand of listed orders, 0)

**Evidence** [material_requirements_planning_report.py L114–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L114-L126) `MaterialRequirementsPlanningReport.add_non_planned_orders`; [material_requirements_planning_report.py L128–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L128-L149) `MaterialRequirementsPlanningReport.get_demand_beyond_mps`

---

<a id="e-mfg-rest-273"></a>

### E-MFG-REST-273 · Stock balances used by MRP

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Bin quantities are summed per item, restricted to the chosen warehouse or a group's descendants. Reserved stock is reduced, not below 0, by the part of work order reservations already counted as reserved for production.

**Evidence** [material_requirements_planning_report.py L158–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L158-L203) `MaterialRequirementsPlanningReport.get_item_wise_bin_details`

---

<a id="e-mfg-rest-274"></a>

### E-MFG-REST-274 · Work order reservation overlap

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Per item and warehouse, the overlap is the smaller of the open quantity of submitted work order Stock Reservation Entries (reserved minus delivered, transferred and consumed) and the Bin `reserved_qty_for_production`, not below 0, summed per item.

**Evidence** [material_requirements_planning_report.py L1281–1307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1281-L1307) `get_stock_reserved_for_work_orders`; [material_requirements_planning_report.py L1310–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1310-L1320) `get_reserved_for_production_by_warehouse`

---

<a id="e-mfg-rest-275"></a>

### E-MFG-REST-275 · Scheduled sales orders are released from reservations

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

For sales orders listed on the chosen schedule, each pending quantity (stock units, positive only) is subtracted from the item's `reserved_qty` and added to `projected_qty`.

**Evidence** [material_requirements_planning_report.py L205–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L205-L239) `MaterialRequirementsPlanningReport.update_mps_data_with_bin_details`

---

<a id="e-mfg-rest-276"></a>

### E-MFG-REST-276 · Sales forecast demand

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Rows of submitted Sales Forecasts (that of the schedule when chosen) from one month before `from_date` to `to_date` are read by warehouse and item, reduced by scheduled demand of the same period, spread evenly per day and limited to the report dates.

**Evidence** [material_requirements_planning_report.py L1203–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1203-L1253) `MaterialRequirementsPlanningReport.get_sales_forecast_data`

---

<a id="e-mfg-rest-277"></a>

### E-MFG-REST-277 · Forecast consumed by scheduled demand

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Forecast periods are a month, or 7 days for other frequencies. In order of period end, each forecast row is reduced by scheduled planned quantities of the item dated inside its period, and that demand is used only once.

**Evidence** [material_requirements_planning_report.py L1255–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1255-L1278) `MaterialRequirementsPlanningReport.consume_forecast`; [sales_forecast.py L150–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L150-L156) `get_forecast_period`

---

<a id="e-mfg-rest-278"></a>

### E-MFG-REST-278 · Daily buckets for forecasts

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

A forecast row is split into one row per day of its period, each with the quantity divided by the number of days.

**Evidence** [material_requirements_planning_report.py L1434–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1434-L1454) `convert_to_daily_bucket_data`

---

<a id="e-mfg-rest-279"></a>

### E-MFG-REST-279 · Forecast merged into demand rows

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Daily forecast quantities are totalled per item and date. If schedule rows exist for that key the quantity is split among them; otherwise a new demand row is added for the report warehouse.

**Evidence** [material_requirements_planning_report.py L241–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L241-L276) `MaterialRequirementsPlanningReport.update_sales_forecast_data`

---

<a id="e-mfg-rest-280"></a>

### E-MFG-REST-280 · Splitting a forecast across schedule rows

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Shares are proportional to planned quantity; with no planned quantity the first row takes all. When the quantity is whole and the item's stock unit must be whole, shares are floored and the remaining units go to the largest remainders.

**Evidence** [material_requirements_planning_report.py L1627–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1627-L1637) `split_forecast_qty`; [material_requirements_planning_report.py L1640–1650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1640-L1650) `round_shares_keeping_total`

---

<a id="e-mfg-rest-281"></a>

### E-MFG-REST-281 · MRP result assembly

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Detailed rows are filtered by material type, the chart is built from them, and in bucket view the rows are pivoted into periods.

**Evidence** [material_requirements_planning_report.py L278–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L278-L286) `MaterialRequirementsPlanningReport.get_mrp_data`; [material_requirements_planning_report.py L305–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L305-L311) `MaterialRequirementsPlanningReport.get_chart_data`

---

<a id="e-mfg-rest-282"></a>

### E-MFG-REST-282 · Material type filter

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

All keeps every row. Finished Goods keeps rows of type Manufacture and Raw Materials those of type Purchase, shown without indent.

**Edge cases**

- A blank choice matches only rows without a type, which are the separator rows.

**Evidence** [material_requirements_planning_report.py L288–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L288-L303) `MaterialRequirementsPlanningReport.filter_based_on_type_of_materials`

---

<a id="e-mfg-rest-283"></a>

### E-MFG-REST-283 · MRP detailed chart

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Rows with a delivery date from today on are grouped by date; demand adds each planned quantity rounded up and supply adds stock in hand, purchase and work order quantities. Both are rounded up in a bar chart titled demand against supply.

**Evidence** [material_requirements_planning_report.py L313–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L313-L366) `MaterialRequirementsPlanningReport.get_detailed_view_chart_data`

---

<a id="e-mfg-rest-284"></a>

### E-MFG-REST-284 · Chart date labels

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Labels show day and month, adding the year when the dates span more than one year.

**Evidence** [material_requirements_planning_report.py L368–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L368-L370) `MaterialRequirementsPlanningReport.get_detailed_chart_labels`

---

<a id="e-mfg-rest-285"></a>

### E-MFG-REST-285 · MRP bucket chart

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Demand and supply are totalled per period by delivery date, showing at most 15 Daily or 12 Weekly periods; weekly labels show the day range.

**Evidence** [material_requirements_planning_report.py L372–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L372-L435) `MaterialRequirementsPlanningReport.get_bucket_view_chart_data`

---

<a id="e-mfg-rest-286"></a>

### E-MFG-REST-286 · MRP periods

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Periods start at `from_date`, moved back to Monday for Weekly or the first of the month for Monthly, and step by 1 day, 7 days or 1 month up to `to_date`.

**Evidence** [material_requirements_planning_report.py L1145–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1145-L1188) `MaterialRequirementsPlanningReport.get_dates`

---

<a id="e-mfg-rest-287"></a>

### E-MFG-REST-287 · MRP bucket view rows

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

One row per item code keeps the first row's lead time, BOM and capacity, and adds required quantity to the period containing the delivery date, or the release date when `bucket_view` is not Delivery Date.

**Edge cases**

- Separator rows without an item form one extra blank row.

**Evidence** [material_requirements_planning_report.py L437–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L437-L476) `MaterialRequirementsPlanningReport.get_bucket_view_data`

---

<a id="e-mfg-rest-288"></a>

### E-MFG-REST-288 · MRP demand rows

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Schedule and forecast rows are processed by delivery date. Demand is planned quantity plus sales forecast quantity, plus unplanned order quantity on unplanned rows. BOM data gives minimum order quantity, purchase unit, safety stock and supplier. Demand items are netted and separated by blank rows.

**Formula**

planned = scheduled + forecast (+ unplanned)

**Evidence** [material_requirements_planning_report.py L478–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L478-L509) `MaterialRequirementsPlanningReport.get_detailed_view_data`

---

<a id="e-mfg-rest-289"></a>

### E-MFG-REST-289 · MRP row type, capacity and explosion

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Each row is Purchase when the item is purchasable and has no BOM, else Manufacture. Items with materials get a capacity per bucket and their materials exploded with the parent's release date and required quantity.

**Evidence** [material_requirements_planning_report.py L510–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L510-L531) `MaterialRequirementsPlanningReport.get_detailed_view_data`; [material_requirements_planning_report.py L1372–1373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1372-L1373) `get_type_of_material`; [material_requirements_planning_report.py L1457–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1457-L1472) `get_item_capacity`

---

<a id="e-mfg-rest-290"></a>

### E-MFG-REST-290 · MRP lead time and release date

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Lead days are rounded up and subtracted from the delivery date. Manufacturing takes `manufacturing_time_in_mins` times quantity divided by 1440 plus buffer, 0 for no quantity; purchase takes `purchase_time` plus buffer, 0 when no purchase time is set.

**Formula**

release_date = delivery_date - ceil(lead_time)

**Evidence** [material_requirements_planning_report.py L533–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L533-L538) `MaterialRequirementsPlanningReport.set_lead_time`; [material_requirements_planning_report.py L1405–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1405-L1418) `get_item_lead_time`

---

<a id="e-mfg-rest-291"></a>

### E-MFG-REST-291 · Netting order of one MRP row

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Earlier unplanned component orders are added to demand, then demand is netted in turn against safety stock reservation, stock on hand, purchase supply and work order supply.

**Evidence** [material_requirements_planning_report.py L572–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L572-L583) `MaterialRequirementsPlanningReport.update_required_qty`

---

<a id="e-mfg-rest-292"></a>

### E-MFG-REST-292 · Component sales orders due earlier are absorbed

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Sales order demand of the item dated on or before the row's delivery date is added to its planned and unplanned quantities once, and kept as dated demand parts.

**Evidence** [material_requirements_planning_report.py L540–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L540-L556) `MaterialRequirementsPlanningReport.add_non_planned_so`

---

<a id="e-mfg-rest-293"></a>

### E-MFG-REST-293 · Safety stock reservation

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

When `add_safety_stock` is on and the item has safety stock, once per item the safety stock is taken from free stock and any shortfall is added to the required quantity as earliest demand.

**Evidence** [material_requirements_planning_report.py L585–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L585-L600) `MaterialRequirementsPlanningReport.reserve_safety_stock`

---

<a id="e-mfg-rest-294"></a>

### E-MFG-REST-294 · Stock in hand covers demand

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Free stock is actual quantity minus reserved stock, production, subcontracting and production plan reservations. When positive it covers demand, is shown as in hand and is consumed for later rows.

**Evidence** [material_requirements_planning_report.py L558–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L558-L564) `MaterialRequirementsPlanningReport.add_bin_details`; [material_requirements_planning_report.py L1360–1369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1360-L1369) `get_free_stock`

---

<a id="e-mfg-rest-295"></a>

### E-MFG-REST-295 · Dated supply covers only later demand

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Purchase and work order supplies of the item are used earliest first. A supply covers only demand parts dated on or after it, its used quantity is consumed, and covered quantity reduces the required quantity.

**Evidence** [material_requirements_planning_report.py L566–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L566-L567) `MaterialRequirementsPlanningReport.add_po_details`; [material_requirements_planning_report.py L569–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L569-L570) `MaterialRequirementsPlanningReport.add_wo_details`; [material_requirements_planning_report.py L1323–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1323-L1339) `apply_dated_supply`; [material_requirements_planning_report.py L1342–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1342-L1357) `cover_demand`

---

<a id="e-mfg-rest-296"></a>

### E-MFG-REST-296 · Open work orders as supply

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Submitted Work Orders not Stopped, Closed or Completed give `qty` minus `produced_qty` of the production item on the planned end date, per item and date, limited by the finished goods warehouse.

**Evidence** [material_requirements_planning_report.py L602–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L602-L637) `MaterialRequirementsPlanningReport.get_work_order_data`

---

<a id="e-mfg-rest-297"></a>

### E-MFG-REST-297 · Open purchase orders as supply

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Submitted Purchase Order rows whose order is not Stopped, Closed, Completed or Received give `qty` minus `received_qty` times `conversion_factor` on the `schedule_date`, per item and date.

**Evidence** [material_requirements_planning_report.py L639–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L639-L678) `MaterialRequirementsPlanningReport.get_purchase_order_data`

---

<a id="e-mfg-rest-298"></a>

### E-MFG-REST-298 · Subcontracting orders as supply

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Open submitted Subcontracting Orders (not Stopped, Closed or Completed) add `qty` minus `received_qty` per item and date to the purchase supply.

**Evidence** [material_requirements_planning_report.py L680–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L680-L688) `MaterialRequirementsPlanningReport.get_purchase_order_data`; [material_requirements_planning_report.py L780–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L780-L809) `MaterialRequirementsPlanningReport.get_subcontracted_data`

---

<a id="e-mfg-rest-299"></a>

### E-MFG-REST-299 · Sales order demand for components

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Only for components that are not themselves scheduled items, pending quantities (stock units) of Sales Orders not Stopped, Closed, Completed or Received are grouped by item and delivery date, and packed item demand is added.

**Evidence** [material_requirements_planning_report.py L690–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L690-L741) `MaterialRequirementsPlanningReport.get_sales_order_data`

---

<a id="e-mfg-rest-300"></a>

### E-MFG-REST-300 · Packed item demand from product bundles

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

For pending submitted order lines, each Packed Item adds its `qty` times pending quantity divided by the line quantity, for component items and the chosen warehouse.

**Evidence** [material_requirements_planning_report.py L743–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L743-L778) `MaterialRequirementsPlanningReport.get_packed_items_sales_order`

---

<a id="e-mfg-rest-301"></a>

### E-MFG-REST-301 · MRP material explosion

`calculation` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Each material row plans its per unit quantity times the parent's required quantity, is netted, gets its own release date, and passes both on to its materials.

**Formula**

planned = material qty * parent required qty

**Evidence** [material_requirements_planning_report.py L811–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L811-L852) `MaterialRequirementsPlanningReport.update_rm_details`

---

<a id="e-mfg-rest-302"></a>

### E-MFG-REST-302 · MRP: item planning data and BOM tree per item

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The Material Requirements Planning Report reads, once for every item taken from the schedule and forecast, the item master values `default_bom` (kept as `bom_no`), `safety_stock`, `min_order_qty`, `purchase_uom` and `is_purchase_item`, then overlays the company-specific details of rule [E-MFG-REST-314](/kb/rules/e-mfg-rest-3/#e-mfg-rest-314). The item is added to the finished-goods list (`fg_items`). When the item has a BOM number, its whole component tree is loaded (rule [E-MFG-REST-303](/kb/rules/e-mfg-rest-3/#e-mfg-rest-303)) and kept as `raw_materials`.

**Conditions**

- Called while the report is generated, with the items of the Master Production Schedule rows and of its Sales Forecast.

**Edge cases**

- An item repeated in the list is read from the database only once but its overlay and BOM tree are evaluated again.

**Evidence** [material_requirements_planning_report.py L928–953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L928-L953) `MaterialRequirementsPlanningReport.get_raw_materials_data`; [material_requirements_planning_report.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L48-L51) `MaterialRequirementsPlanningReport.generate_mrp`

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

**Tests cited** `TestMaterialRequirementsPlanningReport.test_buckets_include_the_period_that_ends_on_a_bucket_boundary`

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

**Evidence** [material_requirements_planning_report.py L1203–1245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1203-L1245) `MaterialRequirementsPlanningReport.get_sales_forecast_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_forecast_is_limited_to_the_report_dates`

---

<a id="e-mfg-rest-311"></a>

### E-MFG-REST-311 · MRP: forecast periods are reduced, split into days and clipped

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.update_sales_forecast_data` · applies to Material Requirements Planning Report · confidence high

The forecast lines are first reduced by scheduled demand (rule [E-MFG-REST-312](/kb/rules/e-mfg-rest-3/#e-mfg-rest-312)). A line whose remaining quantity rounds to zero at `qty_precision` (the precision of the schedule item `planned_qty`) is dropped. Each remaining line covers its `delivery_date` up to, but excluding, one month later when the `frequency` is Monthly, otherwise 7 days later, and is split evenly into one entry per day of that period with the unrounded share of the quantity. Only the daily entries inside the report dates are kept.

**Formula**

daily quantity = period quantity / days in the period

**Evidence** [material_requirements_planning_report.py L1246–1253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1246-L1253) `MaterialRequirementsPlanningReport.get_sales_forecast_data`; [material_requirements_planning_report.py L1434–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1434-L1454) `convert_to_daily_bucket_data`; [sales_forecast.py L150–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L150-L156) `get_forecast_period`; [material_requirements_planning_report.py L39–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L39-L41) `MaterialRequirementsPlanningReport.__init__`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_daily_share_of_a_weekly_forecast_keeps_its_total`, `TestMaterialRequirementsPlanningReport.test_monthly_forecast_is_spread_from_its_own_date`, `TestMaterialRequirementsPlanningReport.test_forecast_used_up_by_mps_demand_adds_no_rows`

---

<a id="e-mfg-rest-312"></a>

### E-MFG-REST-312 · MRP: scheduled demand consumes the forecast

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_sales_forecast_data` · applies to Material Requirements Planning Report · confidence high

Before forecast quantities are used, the schedule rows lying between the earliest period start and the latest period end of the forecast lines are read again, even outside the report dates. Forecast lines are processed by period end, then period start. For each line, every schedule quantity (`planned_qty`) of the same item dated on or after the period start and before the period end is used to reduce it: the smaller of the two remaining quantities is subtracted from both, so one scheduled quantity cannot consume two forecasts.

**Conditions**

- There is at least one forecast line.

**Edge cases**

- The schedule rows used here carry the same warehouse, schedule and item filters and the stock-unit conversion as the main schedule read; the report rows themselves are not reduced.

**Porting notes**

- The quantities are changed in memory only.

**Formula**

consumed = min(forecast remaining, demand remaining)

**Evidence** [material_requirements_planning_report.py L1255–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1255-L1278) `MaterialRequirementsPlanningReport.consume_forecast`; [material_requirements_planning_report.py L854–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L854-L901) `MaterialRequirementsPlanningReport.get_mps_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_mps_demand_uses_up_the_forecast_of_its_period`, `TestMaterialRequirementsPlanningReport.test_mps_demand_before_the_report_dates_uses_up_its_forecast_period`, `TestMaterialRequirementsPlanningReport.test_overlapping_forecast_periods_use_up_demand_in_any_row_order`

---

<a id="e-mfg-rest-313"></a>

### E-MFG-REST-313 · MRP: forecast share of each schedule row

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.update_sales_forecast_data` · applies to Material Requirements Planning Report · confidence high

When forecast demand for an item and date meets one or more schedule rows of the same item and date, the forecast quantity is divided among them in proportion to their `planned_qty`. If their total is zero the first row receives everything. When the quantity is a whole number and the item stock unit has `must_be_whole_number`, shares are rounded down and the missing units are given one each to the largest remainders (ties in original order), so the total is kept. Each share is added to the row `sales_forecast_qty`.

**Formula**

share of a row = quantity * planned quantity of the row / total planned quantity

**Evidence** [material_requirements_planning_report.py L1627–1637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1627-L1637) `split_forecast_qty`; [material_requirements_planning_report.py L1640–1642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1640-L1642) `is_whole_number_item`; [material_requirements_planning_report.py L1645–1650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1645-L1650) `round_shares_keeping_total`; [material_requirements_planning_report.py L247–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L247-L263) `MaterialRequirementsPlanningReport.update_sales_forecast_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_forecasts_of_one_date_are_added_before_splitting`, `TestMaterialRequirementsPlanningReport.test_forecast_is_counted_once_across_warehouse_rows`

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

**Formula**

manufacturing days = max(minutes per unit, 0) * quantity / 1440 + buffer days; lead time = ceil(days)

**Evidence** [material_requirements_planning_report.py L1405–1418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1405-L1418) `get_item_lead_time`; [material_requirements_planning_report.py L1421–1431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1421-L1431) `get_item_lead_time_details`; [material_requirements_planning_report.py L533–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L533-L538) `MaterialRequirementsPlanningReport.set_lead_time`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_manufacture_lead_time_preserves_fractional_days`, `TestMaterialRequirementsPlanningReport.test_manufacturing_duration_boundaries_and_missing_operation_time`, `TestMaterialRequirementsPlanningReport.test_manufacturing_buffer_moves_release_date_earlier`

---

<a id="e-mfg-rest-317"></a>

### E-MFG-REST-317 · MRP: item production capacity per bucket

`calculation` · trigger `called-by:MaterialRequirementsPlanningReport.get_detailed_view_data` · applies to Material Requirements Planning Report · confidence high

For rows that have components, the capacity is the item's `capacity_per_day` from its Item Lead Time record, truncated to a whole number, times 7 for Weekly buckets, 1 for Daily and 30 for any other bucket size, rounded up. It is zero when no capacity is recorded.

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

**Tests cited** `TestMaterialRequirementsPlanningReport.test_free_stock_counts_a_work_order_reservation_once`, `TestMaterialRequirementsPlanningReport.test_stock_reserved_in_wip_after_transfer_is_not_free`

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

**Evidence** [material_requirements_planning_report.py L1323–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1323-L1339) `apply_dated_supply`; [material_requirements_planning_report.py L566–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L566-L570) `MaterialRequirementsPlanningReport.add_po_details`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_planned_purchase_order_shows_every_order_used`

---

<a id="e-mfg-rest-321"></a>

### E-MFG-REST-321 · MRP: supply cannot cover demand that falls due earlier

`calculation` · trigger `called-by:apply_dated_supply; called-by:MaterialRequirementsPlanningReport.add_bin_details` · applies to Material Requirements Planning Report · confidence high

A row's demand is held as dated parts. A quantity is applied to the parts in order: a part that is already covered, or whose date is earlier than the supply date, is skipped; otherwise the smaller of the part and the remaining supply is taken from both. Stock on hand has no supply date and may cover any part. The row `required_qty` is reduced by the total covered.

**Evidence** [material_requirements_planning_report.py L1342–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1342-L1357) `cover_demand`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_supply_after_an_earlier_sale_does_not_cover_it`, `TestMaterialRequirementsPlanningReport.test_supply_covers_the_later_demand_merged_into_a_row`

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

### E-MFG-REST-323 · Make orders from MRP: grouping, refusals and nothing to order

`validation` · trigger `api:erpnext.manufacturing.report.material_requirements_planning_report.material_requirements_planning_report.make_order` · applies to Purchase Order, Work Order · confidence high

Each remaining Purchase row with a `default_supplier` is grouped by supplier and `release_date`; each Manufacture row with a `bom_no` becomes a work order candidate. Rows lacking these are collected per item. Any missing BOM refuses the whole request, then any missing supplier does; nothing is created in either case. If no order results, a message says either that the selected rows are already covered (when at least one was covered) or that there is nothing to order. Otherwise purchase orders are created first, then work orders.

**Refused when**

- A Manufacture row to be ordered has no BOM; the items are listed.
- A Purchase row to be ordered has no default supplier; the items are listed.

**Edge cases**

- The method returns no value.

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

The screen requires `company`, `from_date` (default 7 days after today), `to_date` (default 3 months after today), `warehouse` (default the user's) and `mps`. Choosing a schedule copies its `from_date` and `to_date` into the filters. `item_code` is limited to stock items, `type_of_material` defaults to All, `add_safety_stock` is on, `bucket_view` defaults to Delivery Date and `bucket_size` to Monthly.

**Conditions**

- These requirements exist only in the report screen.

**Evidence** [material_requirements_planning_report.js L4–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.js#L4-L113) `<module>`

---

<a id="e-mfg-rest-326"></a>

### E-MFG-REST-326 · Purchase orders created from MRP rows

`automation` · trigger `called-by:make_order` · applies to Purchase Order · confidence high

One draft Purchase Order is inserted per pair of supplier and release date, with `supplier`, `company`, `mps`, `transaction_date` set to the release date and one line per row (rule [E-MFG-REST-327](/kb/rules/e-mfg-rest-3/#e-mfg-rest-327)). The order fills its missing values before insertion, and the user is told the order number. It is not submitted.

**Edge cases**

- Two rows of one item in the same group give two lines.

**Evidence** [material_requirements_planning_report.py L1534–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1534-L1554) `make_purchase_orders`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_make_order_creates_draft_purchase_and_work_orders`, `TestMaterialRequirementsPlanningReport.test_purchase_order_gets_defaults_from_set_missing_values`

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

**Evidence** [material_requirements_planning_report.py L1557–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1557-L1580) `get_purchase_order_item`; [material_requirements_planning_report.py L1612–1614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1612-L1614) `get_item_uom`; [material_requirements_planning_report.py L1622–1624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1622-L1624) `is_whole_number`; [material_requirements_planning_report.py L501–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L501-L503) `MaterialRequirementsPlanningReport.get_detailed_view_data`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_purchase_order_qty_is_converted_to_the_purchase_uom`, `TestMaterialRequirementsPlanningReport.test_mps_qty_in_another_uom_is_ordered_in_that_uom`

---

<a id="e-mfg-rest-328"></a>

### E-MFG-REST-328 · Unit conversion factor of an item

`calculation` · trigger `called-by:get_purchase_order_item; called-by:get_uom_conversion_factor` · applies to all transactions · confidence high

The conversion factor of a unit for an item is 1.0 when the item code or item is missing or the unit is the stock unit. Otherwise it is taken from the unit conversion table of the item or its template (`variant_of`) with the same stock unit, failing that from the general unit conversion between the two units, and finally 1.0.

**Porting notes**

- The report caches the factor per item and unit within a request.

**Evidence** [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [material_requirements_planning_report.py L1617–1619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1617-L1619) `get_uom_conversion_factor`

---

<a id="e-mfg-rest-329"></a>

### E-MFG-REST-329 · Work orders created from MRP rows

`automation` · trigger `called-by:make_order` · applies to Work Order · confidence high

One draft Work Order is inserted per Manufacture row, with `production_item`, `bom_no`, `company`, `mps`, the item stock unit and the row `required_qty`; for a whole-number unit the quantity is first rounded to the Work Order `qty` precision and then up. `wip_warehouse` is the row `default_warehouse` and `fg_warehouse` the override or that default. The planned start is `release_date` or today, the planned end `delivery_date` or today. Mandatory-field checks are skipped and the user is told the number.

**Edge cases**

- The minimum order quantity is not applied to work orders.

**Evidence** [material_requirements_planning_report.py L1583–1609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1583-L1609) `make_work_orders`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_sub_assembly_work_order_uses_the_stock_uom`, `TestMaterialRequirementsPlanningReport.test_make_order_uses_the_bom_passed_on_the_row`

---

<a id="e-mfg-rest-330"></a>

### E-MFG-REST-330 · Parent work order does not explode a sub-assembly ordered with it

`automation` · trigger `called-by:make_order` · applies to Work Order · confidence high

When a selected Manufacture row is the parent (`parent_row_id`) of another selected Manufacture row, the parent's Work Order gets `use_multi_level_bom` set to 0, because the sub-assembly's own work order plans its materials. Parents whose sub-assemblies were not selected keep the default.

**Evidence** [material_requirements_planning_report.py L1584–1598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1584-L1598) `make_work_orders`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_only_the_parent_ordered_with_its_sub_assembly_skips_its_materials`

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

The Process Loss Report refuses a `from_date` later than `to_date` and then lists work order, `production_item`, status, `qty_to_manufacture`, `produced_qty`, `process_loss_qty`, `total_pl_value`, `total_fg_value` and `total_rm_value`. The screen offers company (default the user's), item, work order, and dates defaulting to the start of the year and today.

**Refused when**

- The from date is after the to date.

**Evidence** [process_loss_report.py L19–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L19-L25) `execute`; [process_loss_report.py L98–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L98-L151) `get_columns`; [process_loss_report.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.js#L4-L42) `<module>`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestProcessLossReport.test_quantities_follow_the_report_dates`

---

<a id="e-mfg-rest-333"></a>

### E-MFG-REST-333 · Process Loss Report: which work orders and figures

`report` · trigger `report:Process Loss Report` · applies to Process Loss Report · confidence high

Work orders are joined to their submitted Stock Entries of purpose Manufacture for the filtered company with `posting_date` inside the dates, inclusive. Figures are summed per work order: `process_loss_qty`, finished goods value (`total_incoming_value`) and raw material value (`total_outgoing_value`). Only work orders whose summed loss is greater than 0 are listed. Optional `item` and `work_order` filters restrict by production item and name. No record-permission filtering or sort order is applied.

**Open questions**

- The finished goods value is the total incoming value of the entries, which may include value of other incoming lines than the finished item.

**Evidence** [process_loss_report.py L28–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L28-L65) `get_data`; [process_loss_report.py L89–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L89-L95) `get_stock_entry_conditions`

**Tests cited** `TestProcessLossReport.test_work_order_with_process_loss_is_listed`, `TestProcessLossReport.test_work_order_without_process_loss_is_not_listed`, `TestProcessLossReport.test_item_filter_scopes_rows`, `TestProcessLossReport.test_work_order_filter_scopes_rows`

---

<a id="e-mfg-rest-334"></a>

### E-MFG-REST-334 · Process Loss Report: manufactured and output quantity

`calculation` · trigger `called-by:get_data` · applies to Process Loss Report · confidence high

Per Manufacture Stock Entry, over its lines flagged `is_finished_item`, the manufactured quantity is the sum of `transfer_qty` of lines whose item is the work order's `production_item`, and the output quantity is the sum of `transfer_qty` of all such lines. Both are summed per work order, with 0 when there are none.

**Evidence** [process_loss_report.py L68–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L68-L86) `get_finished_items`; [process_loss_report.py L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L37-L44) `get_data`

---

<a id="e-mfg-rest-335"></a>

### E-MFG-REST-335 · Process Loss Report: value of the loss

`calculation` · trigger `called-by:get_data` · applies to Process Loss Report · confidence high

The value of the lost quantity is the finished goods value shared over output plus loss: `process_loss_qty` times `total_fg_value`, divided by the sum of `output_qty` and `process_loss_qty`. No rounding is applied.

**Formula**

total_pl_value = process_loss_qty * total_fg_value / (output_qty + process_loss_qty)

**Evidence** [process_loss_report.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.py#L154-L157) `update_data_with_total_pl_value`

**Tests cited** `TestProcessLossReport.test_process_loss_value_for_partial_production`, `TestProcessLossReport.test_process_loss_value_for_intermediate_operation`

---

<a id="e-mfg-rest-336"></a>

### E-MFG-REST-336 · Production Analytics: run, filters and columns

`report` · trigger `report:Production Analytics` · applies to Production Analytics · confidence high

Production Analytics refuses a from date after the to date, then shows one row per status with a first `status` column and one numeric column per period, plus a line chart. The screen requires company, from and to date (default the current fiscal year) and `range` (Weekly, Monthly by default, Quarterly or Yearly).

**Refused when**

- The from date is after the to date.

**Evidence** [production_analytics.py L19–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L19-L25) `execute`; [production_analytics.py L28–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L28-L32) `get_columns`; [production_analytics.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.js#L4-L42) `<module>`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestProductionAnalytics.test_report_shape`

---

<a id="e-mfg-rest-337"></a>

### E-MFG-REST-337 · Production Analytics: period ranges and labels

`calculation` · trigger `called-by:get_data` · applies to Production Analytics · confidence high

Periods start at the from date rounded down to the start of its month, quarter, week or fiscal year according to `range`, and follow each other without gaps until the to date, which ends the last period. Each period is labelled from its end date: ISO week and year, month and year, quarter and year, or the fiscal year.

**Evidence** [production_analytics.py L104–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L104-L109) `build_ranges`; [stock_analytics.py L76–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L76-L123) `get_period_date_ranges`; [stock_analytics.py L126–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L126-L140) `get_period`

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

**Tests cited** `TestProductionAnalytics.test_counts_follow_user_permissions`

---

<a id="e-mfg-rest-340"></a>

### E-MFG-REST-340 · Production Analytics: status classification per period

`calculation` · trigger `report:Production Analytics` · applies to Production Analytics · confidence high

The rows are Not Started, Overdue, Pending, Completed, Closed and Stopped. A Completed work order counts in the period of its `actual_end_date` and is ignored without one or outside the periods. Every other order counts in the period of its creation date, and is ignored when that date is outside all periods even if it was read because of its end date. Not Started, Closed and Stopped keep their status; any other status counts as Overdue when `planned_end_date` is before today, otherwise as Pending.

**Evidence** [production_analytics.py L58–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L58-L94) `get_data`; [production_analytics.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L16-L16) `<module>`

**Tests cited** `TestProductionAnalytics.test_submitted_work_order_increments_status_count`

---

<a id="e-mfg-rest-341"></a>

### E-MFG-REST-341 · Production Plan Summary: run, filter and columns

`report` · trigger `report:Production Plan Summary` · applies to Production Plan Summary, Production Plan · confidence high

The Production Plan Summary takes one `production_plan` and shows item code, item name, sales order, `document_type`, `document_name`, `bom_level`, `qty`, `produced_qty` and `pending_qty`. The screen requires the plan, offers only submitted plans, is opened from the submitted Production Plan, and colours the item red while `pending_qty` is above 0 and green otherwise. The server applies no record-permission filter to the orders it reads.

**Evidence** [production_plan_summary.py L10–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L10-L15) `execute`; [production_plan_summary.py L18–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L18-L26) `get_data`; [production_plan_summary.py L175–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L175-L215) `get_column`; [production_plan_summary.js L4–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.js#L4-L33) `<module>`

**Tests cited** `TestProductionPlanSummary.test_summary_scoped_to_its_own_plan`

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

**Tests cited** `TestProductionPlanSummary.test_summary_with_pending_work_order`, `TestProductionPlanSummary.test_summary_reflects_produced_qty`

---

<a id="e-mfg-rest-343"></a>

### E-MFG-REST-343 · Production Plan Summary: total row of a finished good

`calculation` · trigger `report:Production Plan Summary` · applies to Production Plan Summary, Production Plan · confidence high

After its work order rows each plan item gets a summary row with `planned_qty` as quantity, the sum of produced quantities and a pending quantity. Without work orders the whole planned quantity is pending. With work orders, loss that was already replaced by ordering more than planned is not pending: unreplaced loss is total process loss minus the excess of ordered over planned (both floored at zero), and pending is planned minus produced minus unreplaced loss.

**Edge cases**

- Over-production makes the pending quantity negative.

**Formula**

pending = planned - produced - max(loss - max(ordered - planned, 0), 0)

**Evidence** [production_plan_summary.py L73–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L73-L85) `get_production_plan_item_details`; [production_plan_summary.py L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L132-L138) `get_summary_pending_qty`

**Tests cited** `TestProductionPlanSummary.test_summary_without_work_order`, `TestProductionPlanSummary.test_process_loss_is_not_pending`, `TestProductionPlanSummary.test_replacement_work_order_for_lost_qty_is_not_negative`, `TestProductionPlanSummary.test_split_work_orders_with_lost_qty_leave_nothing_pending`, `TestProductionPlanSummary.test_replacement_work_order_keeps_lost_qty_pending`

---

<a id="e-mfg-rest-344"></a>

### E-MFG-REST-344 · Production Plan Summary: rounding of pending quantity

`calculation` · trigger `called-by:get_summary_pending_qty` · applies to Production Plan Summary, Production Plan · confidence high

A pending quantity is quantity minus produced minus process loss, with missing values as zero, rounded to the precision of the Work Order `qty` field.

**Evidence** [production_plan_summary.py L141–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.py#L141-L144) `get_pending_qty`

**Tests cited** `TestProductionPlanSummary.test_pending_qty_is_rounded_to_the_qty_precision`

---

<a id="e-mfg-rest-345"></a>

### E-MFG-REST-345 · Production Plan Summary: sub-assembly rows

`report` · trigger `report:Production Plan Summary` · applies to Production Plan Summary, Production Plan · confidence high

Under each plan item, each of its sub-assembly items lists its submitted orders oldest first: Purchase Order Item parents when `type_of_manufacturing` is Subcontract, otherwise work orders. Each row is indented one level below the sub-assembly `indent`, shows the sub-assembly `qty`, BOM level, produced quantity and the pending quantity from the still open quantity, which then drops by the produced quantity. A sub-assembly with no submitted order produces no row.

**Edge cases**

- A purchase order with several lines for one sub-assembly is listed once per line, each with the same figures.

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

<a id="e-mfg-rest-348"></a>

### E-MFG-REST-348 · Production Planning Report: filters in the browser

`defaulting` · trigger `client` · applies to Production Planning Report · confidence high

The screen requires `company` and `based_on` (Sales Order by default, or Material Request, Work Order). The `order_by` choices follow it: Delivery Date or Total Amount, Required Date, or Planned Start Date. `docnames` offers submitted documents of the company. `raw_material_warehouse` and `include_subassembly_raw_materials` are hidden for Work Order. An item name is shown red when the order quantity exceeds the available quantity, and a raw material name when `required_qty` exceeds `allotted_qty`.

**Evidence** [production_planning_report.js L4–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.js#L4-L114) `<module>`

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

For Work Orders the materials are the submitted Work Order Item rows that have a `source_warehouse`. The required quantity is what remains: `required_qty` less the issued quantity, which is the larger of `transferred_qty` and `consumed_qty` minus `returned_qty`, not below zero, rounded to the report precision.

**Conditions**

- There is at least one open order.

**Edge cases**

- Rows without a source warehouse are not reported.

**Formula**

required = round(max(required - (max(transferred, consumed) - returned), 0))

**Evidence** [production_planning_report.py L145–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L145-L173) `ProductionPlanReport.get_raw_materials`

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

Stock is read from Bins of the involved items and warehouses, one balance per item and warehouse (`actual_qty`, `ordered_qty`, `projected_qty`). A `raw_material_warehouse` filter adds that warehouse and all its descendants.

**Conditions**

- There are orders with raw materials.

**Evidence** [production_planning_report.py L238–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L238-L255) `ProductionPlanReport.get_bin_details`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

---

<a id="e-mfg-rest-356"></a>

### E-MFG-REST-356 · Production Planning Report: expected purchases

`report` · trigger `called-by:ProductionPlanReport.execute_report` · applies to Production Planning Report · confidence high

Expected arrivals are grouped by item and warehouse from submitted Purchase Orders not Closed, Completed or Cancelled, using lines with `qty` above `received_qty`. The arrival quantity is the sum of the unreceived quantity times `conversion_factor`, and the arrival date the earliest `schedule_date`.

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

Except for Work Orders the required quantity is per-unit quantity times pending quantity, rounded to the report precision. Candidate warehouses are chosen thus: for a Work Order row with a warehouse, that warehouse; otherwise the item's default warehouse, else the raw material warehouse tree, else the order warehouse. A `raw_material_warehouse` filter, when set, finally replaces the choice with that warehouse and its descendants.

**Evidence** [production_planning_report.py L313–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L313-L333) `ProductionPlanReport.update_raw_materials`

**Tests cited** `TestProductionPlanningReport.test_material_without_default_warehouse_uses_the_order_warehouse`, `TestProductionPlanningReport.test_material_is_allotted_from_its_default_warehouse`

---

<a id="e-mfg-rest-359"></a>

### E-MFG-REST-359 · Production Planning Report: allotting stock across warehouses

`calculation` · trigger `called-by:ProductionPlanReport.update_raw_materials` · applies to Production Planning Report · confidence high

Warehouses are tried in order until nothing remains. Where the balance rounded to the report precision is positive, the allotment is the smaller of the remaining quantity and the balance, rounded; the remainder is reduced and the balance consumed. With a raw material warehouse a row is emitted only where something was allotted, or for the last warehouse when nothing at all was; without it every tried warehouse emits a row. The first row emitted for an order also carries the order fields, and rows carry the expected purchase of that item and warehouse.

**Edge cases**

- A material with no remaining requirement produces no row.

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
