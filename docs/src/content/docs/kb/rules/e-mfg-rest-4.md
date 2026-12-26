---
title: "E-MFG-REST: rules 361 to 389"
description: "Rule catalogue for Remaining manufacturing documents and reports, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Remaining manufacturing documents and reports](/kb/manufacturing/e-mfg-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

The report lists material lines of submitted work orders whose status is In Process, Completed, Stopped or Closed and whose `creation` lies between the dates; `name`, `production_item`, `company` and `status` filters narrow or replace these. If the user has Company user permissions that apply to Work Order, only those companies are read. A from date after the to date is refused.

**Refused when**

- The from date is after the to date.

**Edge cases**

- A chosen status replaces the four-status list.

**Evidence** [work_order_consumed_materials.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L12-L19) `execute`; [work_order_consumed_materials.py L75–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L75-L88) `get_filter_condition`; [work_order_consumed_materials.py L22–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L22-L30) `get_data`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`

**Tests cited** `TestWorkOrderConsumedMaterials.test_closed_work_orders_are_listed`, `TestWorkOrderConsumedMaterials.test_company_user_permission_limits_work_orders`

---

<a id="e-mfg-rest-367"></a>

### E-MFG-REST-367 · Consumed Materials: net and extra consumption

`calculation` · trigger `report:Work Order Consumed Materials` · applies to Work Order Consumed Materials, Work Order · confidence high

Net consumption is `consumed_qty` minus `returned_qty`. Extra consumption is net consumption minus `required_qty` when net consumption is non-zero and larger, else 0; for a line flagged `is_additional_item` it is the whole net consumption. With `show_extra_consumed_materials` only lines with non-zero extra consumption are listed. No rounding is applied.

**Formula**

net = consumed - returned; extra = net - required (if positive)

**Evidence** [work_order_consumed_materials.py L32–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L32-L42) `get_data`

**Tests cited** `TestWorkOrderConsumedMaterials.test_returned_qty_is_in_the_stock_uom`, `TestWorkOrderConsumedMaterials.test_consumed_qty_leaves_out_the_returned_qty`

---

<a id="e-mfg-rest-368"></a>

### E-MFG-REST-368 · Consumed Materials: grouping and columns

`report` · trigger `report:Work Order Consumed Materials` · applies to Work Order Consumed Materials, Work Order · confidence high

Lines are grouped by work order and production item; after the first line of a group `name`, `status`, `production_item`, `qty` and `produced_qty` are blanked. Columns are those five, raw material code and name, required, transferred, consumed, extra consumed and returned quantity.

**Evidence** [work_order_consumed_materials.py L44–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L44-L54) `get_data`; [work_order_consumed_materials.py L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L57-L72) `get_fields`; [work_order_consumed_materials.py L91–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.py#L91-L138) `get_columns`

---

<a id="e-mfg-rest-369"></a>

### E-MFG-REST-369 · Consumed Materials: filters in the browser

`defaulting` · trigger `client` · applies to Work Order Consumed Materials, Work Order · confidence high

The screen requires company, and dates from one month ago to today. The work order choices are limited to the four reported statuses, `production_item` is hidden once a work order is chosen, and a raw material name is red when its extra consumption is above 0.

**Evidence** [work_order_consumed_materials.js L4–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.js#L4-L69) `<module>`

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

<a id="e-mfg-rest-372"></a>

### E-MFG-REST-372 · Work Order Stock Report: data read

`report` · trigger `called-by:get_item_list` · applies to Work Order Stock Report, Work Order · confidence high

Material lines of the orders are read in line order (`idx`), BOM descriptions by BOM name, and Bin `actual_qty` for the line items in the warehouses of all source warehouses plus the filter warehouse. With no line or warehouse there is no stock.

**Evidence** [work_order_stock_report.py L162–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L162-L172) `get_work_order_items`; [work_order_stock_report.py L155–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L155-L159) `get_bom_descriptions`; [work_order_stock_report.py L175–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L175-L193) `get_stock`

---

<a id="e-mfg-rest-373"></a>

### E-MFG-REST-373 · Work Order Stock Report: resolving source warehouses

`report` · trigger `called-by:get_item_list` · applies to Work Order Stock Report, Work Order · confidence high

A group source warehouse is replaced by all its descendants and itself; another warehouse stands alone. When a warehouse filter is set (itself expanded to its descendants), only resolved warehouses inside it are kept.

**Evidence** [work_order_stock_report.py L41–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L41-L50) `get_source_warehouses`; [work_order_stock_report.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L26-L26) `get_item_list`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

**Tests cited** `TestWorkOrderStockReport.test_group_source_warehouse_counts_child_warehouse_stock`

---

<a id="e-mfg-rest-374"></a>

### E-MFG-REST-374 · Work Order Stock Report: stock already held in WIP is set aside

`calculation` · trigger `called-by:set_aside_transferred_stock` · applies to Work Order Stock Report, Work Order · confidence high

For the listed orders, submitted stock entries give what is still held per order, item and warehouse: non-return Material Transfer for Manufacture adds at the target warehouse; returns of that transfer, Manufacture and Material Consumption for Manufacture subtract at the source warehouse. Only positive per-order balances count, added across orders per item and warehouse.

**Evidence** [work_order_stock_report.py L103–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L103-L115) `get_stock_held_in_wip`; [work_order_stock_report.py L95–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L95-L100) `<module>`; [work_order_stock_report.py L118–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L118-L138) `get_work_order_stock_moves`

**Tests cited** `TestWorkOrderStockReport.test_separately_consumed_stock_is_no_longer_held`, `TestWorkOrderStockReport.test_returned_stock_is_no_longer_held`, `TestWorkOrderStockReport.test_one_order_consumption_does_not_release_another_order_stock`, `TestWorkOrderStockReport.test_substitute_transfer_does_not_hide_the_original_item_in_wip`

---

<a id="e-mfg-rest-375"></a>

### E-MFG-REST-375 · Work Order Stock Report: deducting held stock from balances

`calculation` · trigger `called-by:get_item_list` · applies to Work Order Stock Report, Work Order · confidence high

Each held quantity is subtracted from the balance of the same item and warehouse, never leaving less than zero; a negative balance with held stock therefore becomes zero. Items and warehouses without a balance are ignored.

**Evidence** [work_order_stock_report.py L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L89-L92) `set_aside_transferred_stock`

**Tests cited** `TestWorkOrderStockReport.test_transferred_stock_is_not_counted_again_for_another_order`

---

<a id="e-mfg-rest-376"></a>

### E-MFG-REST-376 · Work Order Stock Report: allocating stock to a line

`calculation` · trigger `called-by:get_row` · applies to Work Order Stock Report, Work Order · confidence high

The available quantity of a line is the net sum of the balances of its warehouses, and that whole figure is returned. What is consumed is the smaller of the needed quantity and that sum (not below zero), taken warehouse by warehouse from positive balances only, so later orders see the rest.

**Evidence** [work_order_stock_report.py L141–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L141-L152) `allocate_stock`

**Tests cited** `TestWorkOrderStockReport.test_stock_is_shared_out_between_work_orders`, `TestWorkOrderStockReport.test_negative_stock_in_one_warehouse_offsets_the_others`

---

<a id="e-mfg-rest-377"></a>

### E-MFG-REST-377 · Work Order Stock Report: material already in WIP for a line

`calculation` · trigger `called-by:get_row` · applies to Work Order Stock Report, Work Order · confidence high

The quantity of a line already in work in progress is `transferred_qty` minus `consumed_qty`, not below zero.

**Evidence** [work_order_stock_report.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L85-L86) `get_in_wip_qty`

**Tests cited** `TestWorkOrderStockReport.test_material_in_wip_counts_as_available`

---

<a id="e-mfg-rest-378"></a>

### E-MFG-REST-378 · Work Order Stock Report: availability and buildable quantity

`calculation` · trigger `called-by:get_item_list` · applies to Work Order Stock Report, Work Order · confidence high

For a line the pending quantity is order `qty` minus `produced_qty`; the per-unit need is `required_qty` over `qty` (0 when `qty` is 0); the required quantity is per-unit need times pending, rounded to the precision of the Work Order Item `required_qty`. Available is the non-negative stock figure for the required quantity less WIP, plus WIP. A line without a source warehouse uses only the filter warehouse. The line is in stock when available, rounded, is at least required; then the buildable quantity is the order quantity and the flag is Y, else buildable is available over per-unit need and the flag is N.

**Edge cases**

- Without a source warehouse and without a filter warehouse no stock is counted.
- Each row shows 1 as the required item count and 1 or 0 as in stock.

**Formula**

required = round(required_qty / qty * (qty - produced)); buildable = available / per_unit

**Evidence** [work_order_stock_report.py L53–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L53-L82) `get_row`

**Tests cited** `TestWorkOrderStockReport.test_multi_level_materials_are_checked_against_stock`, `TestWorkOrderStockReport.test_stock_summed_across_warehouses_is_rounded`, `TestWorkOrderStockReport.test_negative_stock_does_not_offset_material_in_wip`

---

<a id="e-mfg-rest-379"></a>

### E-MFG-REST-379 · Work Order Stock Report: columns

`report` · trigger `report:Work Order Stock Report` · applies to Work Order Stock Report, Work Order · confidence high

The columns are work order, BOM, description, item code, source warehouse, order quantity (`qty`), status, `req_items`, `instock`, `buildable_qty` and `ready_to_build`.

**Evidence** [work_order_stock_report.py L210–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L210-L279) `get_columns`

---

<a id="e-mfg-rest-380"></a>

### E-MFG-REST-380 · Work Order Summary: run and filters

`report` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

The summary refuses a from date after the to date and treats a missing `age` filter as 0. It returns rows, columns and a chart chosen by `charts_based_on`. The screen requires company and dates (default the last three months), with `based_on` Creation Date by default. Dashboard charts also run it by status, age and quantity.

**Refused when**

- The from date is after the to date.

**Open questions**

- The dashboard chart settings pass no dates; how the framework supplies them was not established.

**Evidence** [work_order_summary.py L14–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L14-L25) `execute`; [work_order_summary.js L4–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.js#L4-L73) `<module>`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [dashboard_fixtures.py L90–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L90-L172) `<module>`

---

<a id="e-mfg-rest-381"></a>

### E-MFG-REST-381 · Work Order Summary: selection by filters

`report` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

Draft and submitted work orders (`docstatus` below 2) that the user is permitted to see are filtered by sales orders, production items, status and company, ordered by `planned_start_date`. With `based_on` Planned Date the planned start must be on or after the from date and the planned end before the day after the to date; Actual Date applies the same to the actual dates; otherwise `creation` must lie between the dates.

**Evidence** [work_order_summary.py L28–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L28-L66) `get_data`

**Tests cited** `TestWorkOrderSummary.test_work_order_planned_for_later_is_listed`, `TestWorkOrderSummary.test_work_order_ending_later_on_the_to_date_is_listed`

---

<a id="e-mfg-rest-382"></a>

### E-MFG-REST-382 · Work Order Summary: age

`calculation` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

The age of an order is 0 when Completed; otherwise the days from its `actual_start_date`, or else `planned_start_date`, to today, not below 0. Only orders whose age is at least the `age` filter are kept.

**Open questions**

- What the age is for an order with neither an actual nor a planned start date depends on the framework day difference and was not established.

**Formula**

age = max(today - start_date, 0)

**Evidence** [work_order_summary.py L68–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L68-L79) `get_data`

---

<a id="e-mfg-rest-383"></a>

### E-MFG-REST-383 · Work Order Summary: chart selection

`report` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

The chart is by status when `charts_based_on` is Status, by age when it is Age, and otherwise by quantity.

**Evidence** [work_order_summary.py L82–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L82-L88) `get_chart_data`

---

<a id="e-mfg-rest-384"></a>

### E-MFG-REST-384 · Work Order Summary: status chart

`report` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

A donut counts the listed orders for each non-blank option of the Work Order `status` field.

**Porting notes**

- Counts are looked up with the translated status label, so a translated user interface may show zeros.

**Evidence** [work_order_summary.py L91–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L91-L110) `get_chart_based_on_status`

**Tests cited** `TestWorkOrderSummary.test_chart_counts_only_permitted_work_orders`

---

<a id="e-mfg-rest-385"></a>

### E-MFG-REST-385 · Work Order Summary: age chart

`report` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

A donut groups listed orders other than Completed by age in days: up to 30, over 30 up to 60, over 60 up to 90, and over 90.

**Evidence** [work_order_summary.py L113–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L113-L144) `get_chart_based_on_age`

**Tests cited** `TestWorkOrderSummary.test_age_chart_puts_new_work_orders_in_the_first_bucket`

---

<a id="e-mfg-rest-386"></a>

### E-MFG-REST-386 · Work Order Summary: quantity chart periods

`calculation` · trigger `called-by:get_chart_based_on_qty` · applies to Work Order Summary, Work Order · confidence high

The quantity chart always uses monthly periods over the date filters (it sets `range` to Monthly). An order belongs to the period containing its `planned_start_date`; the period sums the pending quantity of rule [E-MFG-REST-388](/kb/rules/e-mfg-rest-4/#e-mfg-rest-388) and `produced_qty`.

**Edge cases**

- Orders selected by creation or actual date whose planned start lies outside the periods are not charted.
- A work order without a planned start date is compared through the framework date conversion, whose result for an empty value was not established.

**Evidence** [work_order_summary.py L169–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L169-L193) `prepare_chart_data`; [stock_analytics.py L76–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L76-L123) `get_period_date_ranges`

---

<a id="e-mfg-rest-387"></a>

### E-MFG-REST-387 · Work Order Summary: quantity chart series

`report` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

The quantity chart is a stacked bar with a Pending and a Completed series per period label.

**Evidence** [work_order_summary.py L147–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L147-L166) `get_chart_based_on_qty`

**Tests cited** `TestWorkOrderSummary.test_quantity_chart_has_nothing_pending_for_finished_orders`

---

<a id="e-mfg-rest-388"></a>

### E-MFG-REST-388 · Work Order Summary: pending quantity

`calculation` · trigger `called-by:prepare_chart_data` · applies to Work Order Summary, Work Order · confidence high

A Completed, Closed or Stopped order has nothing pending; otherwise pending is `qty` minus `produced_qty` minus `process_loss_qty`, unrounded and possibly negative.

**Formula**

pending = qty - produced_qty - process_loss_qty

**Evidence** [work_order_summary.py L196–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L196-L200) `get_pending_qty`

**Tests cited** `TestWorkOrderSummary.test_pending_qty_by_status_and_process_loss`

---

<a id="e-mfg-rest-389"></a>

### E-MFG-REST-389 · Work Order Summary: columns

`report` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

The columns are id, status (only without a status filter), production item, produce and produced quantity, sales order, created on, planned start and end. Actual start, actual end and `age` are added unless the status filter is Not Started, and `lead_time` in minutes only when it is Completed.

**Evidence** [work_order_summary.py L203–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L203-L289) `get_columns`

---
