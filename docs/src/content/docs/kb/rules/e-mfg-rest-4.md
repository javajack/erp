---
title: "E-MFG-REST: rules 372 to 406"
description: "Rule catalogue for Remaining manufacturing documents and reports, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Remaining manufacturing documents and reports](/kb/manufacturing/e-mfg-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

For the listed orders, submitted stock entries (`docstatus` 1) give what is still held per order, item and warehouse from the summed `transfer_qty`: a Material Transfer for Manufacture that is not a return adds at the target warehouse; a return of that transfer subtracts at the source warehouse, and so do Manufacture and Material Consumption for Manufacture entries whether returns or not. Entry lines without that warehouse are ignored. Only positive per-order balances count, added across orders per item and warehouse.

**Edge cases**

- A substitute item is tracked under its own item code, not under the original item it replaces.
- Consumption by one order never releases the stock held for another, because negative per-order balances are discarded.

**Evidence** [work_order_stock_report.py L103–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L103-L115) `get_stock_held_in_wip`; [work_order_stock_report.py L95–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L95-L100) `<module>`; [work_order_stock_report.py L118–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L118-L138) `get_work_order_stock_moves`

**Tests cited** `TestWorkOrderStockReport.test_separately_consumed_stock_is_no_longer_held`, `TestWorkOrderStockReport.test_returned_stock_is_no_longer_held`, `TestWorkOrderStockReport.test_one_order_consumption_does_not_release_another_order_stock`, `TestWorkOrderStockReport.test_substitute_transfer_does_not_hide_the_original_item_in_wip`

---

<a id="e-mfg-rest-375"></a>

### E-MFG-REST-375 · Work Order Stock Report: deducting held stock from balances

`calculation` · trigger `called-by:get_item_list` · applies to Work Order Stock Report, Work Order · confidence high

Each held quantity is subtracted from the balance of the same item and warehouse, never leaving less than zero; a negative balance with held stock therefore becomes zero. Items and warehouses without a balance are ignored. Held stock is computed only for the orders the report lists, so stock still sitting in work in progress for a Completed, Stopped or Closed order counts as free.

**Evidence** [work_order_stock_report.py L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L89-L92) `set_aside_transferred_stock`; [work_order_stock_report.py L196–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L196-L207) `get_work_orders`; [work_order_stock_report.py L24–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L24-L29) `get_item_list`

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

The quantity of a material line already in work in progress is `transferred_qty` minus `consumed_qty`, not below zero. No separate deduction is made for returned material, because the stored `consumed_qty` of a line already includes the returned quantity.

**Evidence** [work_order_stock_report.py L85–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L85-L86) `get_in_wip_qty`; [work_order.py L2666–2668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2666-L2668) `WorkOrder.update_consumed_qty_for_required_items`

**Tests cited** `TestWorkOrderStockReport.test_material_in_wip_counts_as_available`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-378"></a>

### E-MFG-REST-378 · Work Order Stock Report: availability and buildable quantity

`calculation` · trigger `called-by:get_item_list` · applies to Work Order Stock Report, Work Order · confidence high

For a line the pending quantity is order `qty` minus `produced_qty`; the per-unit need is `required_qty` over `qty` (0 when `qty` is 0); the required quantity is per-unit need times pending, rounded to the precision of the Work Order Item `required_qty`. Available is the non-negative net stock taken for the required quantity less WIP, plus WIP. The line is in stock when available, rounded, is at least required; then the buildable quantity is the whole order quantity and the flag is Y, else buildable is available over per-unit need, unrounded, and the flag is N.

**Edge cases**

- A line without a source warehouse reads only the filter warehouse itself, not its children, so a group filter warehouse or no filter gives it no stock.
- An order produced beyond its quantity has a negative requirement and is shown as in stock.
- Buildable quantity of a fully stocked line is the full order quantity even when part of it is already produced.
- Each row shows 1 as the required item count and 1 or 0 as in stock.

**Formula**

required = round(required_qty / qty * (qty - produced)); buildable = available / per_unit

**Evidence** [work_order_stock_report.py L53–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L53-L82) `get_row`; [work_order_stock_report.py L175–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.py#L175-L193) `get_stock`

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

**Open questions**

- Whether orders lacking an end date are excluded under the Planned Date or Actual Date basis depends on the framework handling of empty values and was not established.

**Evidence** [work_order_summary.py L28–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L28-L66) `get_data`

**Tests cited** `TestWorkOrderSummary.test_work_order_planned_for_later_is_listed`, `TestWorkOrderSummary.test_work_order_ending_later_on_the_to_date_is_listed`

---

<a id="e-mfg-rest-382"></a>

### E-MFG-REST-382 · Work Order Summary: age

`calculation` · trigger `report:Work Order Summary` · applies to Work Order Summary, Work Order · confidence high

The age of an order is 0 when Completed; otherwise the days from its `actual_start_date`, or else `planned_start_date`, to today, not below 0. Every other status, including Stopped and Closed, keeps ageing. Only orders whose age is at least the `age` filter are kept.

**Edge cases**

- An order with neither start date gets age 0, because the framework reads an empty date as today.

**Formula**

age = max(today - start_date, 0)

**Evidence** [work_order_summary.py L68–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L68-L79) `get_data`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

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

The quantity chart always uses monthly periods (it sets `range` to Monthly), from the first day of the from date month to the to date, each labelled by month and year. An order belongs to the period containing its `planned_start_date`; the period sums the pending quantity of rule [E-MFG-REST-388](/kb/rules/e-mfg-rest-4/#e-mfg-rest-388) and `produced_qty`.

**Edge cases**

- Orders selected by creation or actual date whose planned start lies outside the periods are not charted, while a planned start earlier in the first month than the from date is charted.
- A work order without a planned start date is charted in the period containing today, if there is one.

**Evidence** [work_order_summary.py L169–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.py#L169-L193) `prepare_chart_data`; [stock_analytics.py L76–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L76-L123) `get_period_date_ranges`; [stock_analytics.py L76–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L76-L99) `get_period_date_ranges`; [stock_analytics.py L132–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L132-L133) `get_period`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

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

<a id="e-mfg-rest-390"></a>

### E-MFG-REST-390 · Company field on the Blanket Order form

`defaulting` · trigger `client` · applies to Blanket Order · confidence high

On every refresh of a Blanket Order form, if the browser knows exactly one company, an empty `company` is filled with it and the field is hidden. With several companies, an empty `company` is filled with the last selected company when there is one, and the field stays visible.

**Evidence** [blanket_order.js L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L26-L28) `<module>`; [utils.js L123–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L123-L133) `<module>`

---

<a id="e-mfg-rest-391"></a>

### E-MFG-REST-391 · What a job card row on the workstation dashboard shows

`report` · trigger `client` · applies to Workstation, Job Card · confidence high

Each listed job card shows its link with a status indicator, the finished good or else the production item, `for_quantity` with its unit, the operation link and a running timer in hours, minutes and seconds. Above the cards are the two scan boxes for starting and completing a job.

**Evidence** [workstation_job_card.html L23–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation_job_card.html#L23-L51) `<module>`; [workstation.js L121–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L121-L160) `<module>`

---

<a id="e-mfg-rest-392"></a>

### E-MFG-REST-392 · Stock Entry form falls back when material consumption is off

`validation` · trigger `client` · applies to Stock Entry, Manufacturing Settings · confidence high

When the purpose of a Stock Entry is changed, the form asks for the material consumption switch ([E-MFG-REST-164](/kb/rules/e-mfg-rest-2/#e-mfg-rest-164)). If the switch is off and the purpose is Material Consumption for Manufacture, the form sets the purpose back to Manufacture and shows an error.

**Settings**

- Manufacturing Settings `material_consumption`, read through `is_material_consumption_enabled`

**Refused when**

- Material consumption is not enabled in Manufacturing Settings and the user chose the consumption purpose.

**Edge cases**

- This check is made by the form; the query method itself refuses nothing.

**Evidence** [stock_entry.js L825–835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L825-L835) `<module>`; [manufacturing_settings.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L94-L101) `is_material_consumption_enabled`

---

<a id="e-mfg-rest-393"></a>

### E-MFG-REST-393 · Values the Plant Floor sends for Add Stock and Move Stock

`defaulting` · trigger `client; api:erpnext.manufacturing.doctype.plant_floor.plant_floor.PlantFloor.make_stock_entry` · applies to Plant Floor, Stock Entry · confidence high

Beyond [E-MFG-REST-169](/kb/rules/e-mfg-rest-2/#e-mfg-rest-169): for a Material Receipt the form sends the floor `warehouse` as `to_warehouse` and no source; for the other action, a Material Transfer, it sends the floor `warehouse` as `from_warehouse` and the warehouse the user picked as `to_warehouse`, with the floor `company` and the chosen item as `item_code`. The server method takes these values as sent and does not compare them with the Plant Floor; it only returns the draft, which the form opens.

**Conditions**

- The quantity must be filled in the form.

**Refused when**

- The form refuses a missing quantity.

**Evidence** [plant_floor.js L284–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L284-L315) `<module>`; [plant_floor.py L53–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L53-L69) `PlantFloor.make_stock_entry`

---

<a id="e-mfg-rest-394"></a>

### E-MFG-REST-394 · Operation search without a routing filters by parent name only

`report` · trigger `api:erpnext.manufacturing.doctype.routing.routing.get_operations` · applies to Routing, BOM · confidence high

Beyond [E-MFG-REST-178](/kb/rules/e-mfg-rest-2/#e-mfg-rest-178): without a `routing` filter the BOM Operation rows are restricted only by parent name to the collected Routing and BOM names, with no test of `parenttype`, and no sort order is set. The typed text is matched as a substring of `operation`.

**Open questions**

- No client script that calls this search was found in the checkout.

**Evidence** [routing.py L94–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L94-L123) `get_operations`

---

<a id="e-mfg-rest-395"></a>

### E-MFG-REST-395 · No company permission check for the user default holiday list

`permission` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_default_holiday_list` · applies to Workstation, Company · confidence high

Beyond [E-MFG-REST-181](/kb/rules/e-mfg-rest-2/#e-mfg-rest-181): the read permission and existence tests apply only to a `company` passed by the caller. When none is passed, the `default_holiday_list` of the user default Company is returned without any permission test.

**Evidence** [workstation.py L406–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L406-L418) `get_default_holiday_list`

**Tests cited** `TestWorkstation.test_new_workstation_gets_default_holiday_list`

---

<a id="e-mfg-rest-396"></a>

### E-MFG-REST-396 · How a Job Card without raw materials is recognised

`validation` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_raw_materials` · applies to Job Card · confidence high

Beyond [E-MFG-REST-198](/kb/rules/e-mfg-rest-2/#e-mfg-rest-198): a Job Card is treated as having no raw materials when the query returns nothing or the first returned row has an empty `item_code`.

**Refused when**

- Refused when the Job Card has no raw materials to transfer.

**Evidence** [workstation.py L334–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L334-L353) `get_raw_materials`

**Tests cited** `TestWorkstation.test_get_raw_materials_without_items`

---

<a id="e-mfg-rest-397"></a>

### E-MFG-REST-397 · The action name is tested before the Job Card is loaded

`permission` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.update_job_card` · applies to Job Card · confidence high

Beyond [E-MFG-REST-206](/kb/rules/e-mfg-rest-2/#e-mfg-rest-206): the allowed action test comes first, before the Job Card is loaded and before the write permission test, and fails as a permission error even for a card that does not exist.

**Refused when**

- Refused with a permission error when the action name is not one of the allowed ones.

**Evidence** [workstation.py L547–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L547-L556) `update_job_card`

**Tests cited** `TestWorkstation.test_update_job_card_rejects_disallowed_method`

---

<a id="e-mfg-rest-398"></a>

### E-MFG-REST-398 · Which refusal a scanned Job Card gets

`validation` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.validate_job_card` · applies to Job Card · confidence high

Beyond [E-MFG-REST-207](/kb/rules/e-mfg-rest-2/#e-mfg-rest-207): the expected status is compared exactly with the stored one. A mismatch gives the message about starting again when the expected status is Open, and the message about completing for every other expected status, naming the card and its current status.

**Refused when**

- Refused as not startable again when Open was expected and the card is in another status.
- Refused as not completable when another status was expected and does not match.

**Evidence** [workstation.py L574–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L574-L591) `validate_job_card`

---

<a id="e-mfg-rest-399"></a>

### E-MFG-REST-399 · BOM browser tests existence before permission

`permission` · trigger `api:erpnext.manufacturing.page.bom_browser.bom_browser.get_bom_tree` · applies to BOM · confidence high

Beyond [E-MFG-REST-217](/kb/rules/e-mfg-rest-2/#e-mfg-rest-217): the existence test runs before the permission test, so a user without access can tell an unknown BOM name from an existing one. The name is HTML-escaped in the not found message.

**Refused when**

- Refused as not found when no BOM has that name.

**Evidence** [bom_browser.py L57–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L57-L61) `get_bom_tree`

**Tests cited** `TestBOMBrowser.test_missing_bom_is_not_found_and_its_name_is_escaped`

---

<a id="e-mfg-rest-400"></a>

### E-MFG-REST-400 · Monthly forecast: the month that contains From date

`calculation` · trigger `report:Exponential Smoothing Forecasting` · applies to Exponential Smoothing Forecasting report · confidence high

With Monthly `periodicity` the periods after the first one are calendar months. When `from_date` is not the first day of a month, the month containing it starts before `from_date`, so it is treated as a history period: it holds only the history dated before `from_date`, its forecast is computed from that partial actual, and it has no column in the table. The first forecast column shown is the following month.

**Conditions**

- `periodicity` is Monthly.
- `from_date` falls inside a month, not on its first day.

**Evidence** [financial_statements.py L242–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L242-L269) `get_period_list`; [exponential_smoothing_forecasting.py L196–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L196-L206) `ForecastingReport.get_columns`; [exponential_smoothing_forecasting.py L26–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L26-L41) `ExponentialSmoothingForecast.forecast_future_data`; [exponential_smoothing_forecasting.py L123–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.py#L123-L128) `ForecastingReport.get_data_for_forecast`

---

<a id="e-mfg-rest-401"></a>

### E-MFG-REST-401 · MRP: access and data scope

`permission` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

The report is open to the roles System Manager, Manufacturing Manager, Manufacturing User, Purchase Manager, Purchase User, Stock User and Stock Manager. Its sales order, work order, purchase order and stock queries are built directly or with the unchecked list call, so they apply no record-level permissions and no `company` filter. The `warehouse` filter, when given, is what narrows them.

**Edge cases**

- The browser filters require a warehouse (rule [E-MFG-REST-325](/kb/rules/e-mfg-rest-3/#e-mfg-rest-325)); a server call without one reads supply and demand of all companies.

**Evidence** [material_requirements_planning_report.json L1–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.json#L1-L49) `<module>`; [material_requirements_planning_report.py L74–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L74-L105) `MaterialRequirementsPlanningReport.add_non_planned_orders`; [material_requirements_planning_report.py L165–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L165-L189) `MaterialRequirementsPlanningReport.get_item_wise_bin_details`; [material_requirements_planning_report.py L606–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L606-L626) `MaterialRequirementsPlanningReport.get_work_order_data`; [material_requirements_planning_report.py L645–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L645-L669) `MaterialRequirementsPlanningReport.get_purchase_order_data`; [material_requirements_planning_report.py L702–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L702-L724) `MaterialRequirementsPlanningReport.get_sales_order_data`

---

<a id="e-mfg-rest-402"></a>

### E-MFG-REST-402 · MRP: how the warehouse filter expands

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

For stock balances, sales order, work order, purchase order, subcontracting order and packed item demand or supply, a `warehouse` filter that names a group warehouse is replaced by its descendants, not including the group itself; a non-group warehouse is used alone. The descendants are fetched with a permission-checked list call, so warehouses the user may not see are left out.

**Conditions**

- A `warehouse` filter is set.

**Edge cases**

- A group without descendants, or without any the user may see, gives an empty list and so matches no records.
- The sales forecast read also includes the group itself (rule [E-MFG-REST-310](/kb/rules/e-mfg-rest-3/#e-mfg-rest-310)).

**Evidence** [material_requirements_planning_report.py L94–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L94-L99) `MaterialRequirementsPlanningReport.add_non_planned_orders`; [material_requirements_planning_report.py L183–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L183-L189) `MaterialRequirementsPlanningReport.get_item_wise_bin_details`; [material_requirements_planning_report.py L621–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L621-L626) `MaterialRequirementsPlanningReport.get_work_order_data`; [material_requirements_planning_report.py L664–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L664-L669) `MaterialRequirementsPlanningReport.get_purchase_order_data`; [material_requirements_planning_report.py L717–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L717-L722) `MaterialRequirementsPlanningReport.get_sales_order_data`; [material_requirements_planning_report.py L771–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L771-L776) `MaterialRequirementsPlanningReport.get_packed_items_sales_order`; [material_requirements_planning_report.py L802–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L802-L807) `MaterialRequirementsPlanningReport.get_subcontracted_data`; [nestedset.py L455–469](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L455-L469) `get_descendants_of`

---

<a id="e-mfg-rest-403"></a>

### E-MFG-REST-403 · Make orders from MRP: nothing to order, and creation order

`automation` · trigger `api:erpnext.manufacturing.report.material_requirements_planning_report.material_requirements_planning_report.make_order` · applies to Material Requirements Planning Report · confidence high

When no row ends up as a purchase group or work order candidate, nothing is created and the user is told either that the selected rows are already covered by stock or existing orders, when at least one row was skipped as covered, or that there is nothing to order from them. Otherwise all purchase orders are created first and then all work orders, both with the given `company`, `warehouse` override and `mps`. The method returns no value.

**Evidence** [material_requirements_planning_report.py L1497–1499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1497-L1499) `make_order`; [material_requirements_planning_report.py L1519–1531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1519-L1531) `make_order`

**Tests cited** `TestMaterialRequirementsPlanningReport.test_make_order_creates_nothing_when_every_row_is_covered`

---

<a id="e-mfg-rest-404"></a>

### E-MFG-REST-404 · MRP: which subcontracting supply lines are read

`report` · trigger `report:Material Requirements Planning Report` · applies to Material Requirements Planning Report · confidence high

Beyond the status, quantity and warehouse behaviour of rule [E-MFG-REST-298](/kb/rules/e-mfg-rest-3/#e-mfg-rest-298), the subcontracting supply read has no date or company filter, so open orders of any `schedule_date` count. The item filter is applied only when the run has at least one finished or component item. A line received beyond its ordered quantity gives a negative figure that lowers the total of the same item and date.

**Formula**

supply qty = qty - received_qty

**Evidence** [material_requirements_planning_report.py L784–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L784-L809) `MaterialRequirementsPlanningReport.get_subcontracted_data`

---

<a id="e-mfg-rest-405"></a>

### E-MFG-REST-405 · Make orders from MRP: the passed rows and overrides are trusted

`permission` · trigger `api:erpnext.manufacturing.report.material_requirements_planning_report.material_requirements_planning_report.make_order` · applies to Purchase Order, Work Order · confidence high

Apart from the permission and company checks of rule [E-MFG-REST-322](/kb/rules/e-mfg-rest-3/#e-mfg-rest-322), the whitelisted method `make_order` checks nothing about its inputs: the row quantities, items, suppliers and BOMs, the `warehouse` override and the `mps` value are used as the caller sends them, without matching them to the company or to a report run. Permission to create Work Orders is not checked here and is left to the insert of each Work Order.

**Refused when**

- Refused when the user may not create Purchase Orders; the user is told they are not permitted to make them.
- Refused when the named `company` does not exist.

**Evidence** [material_requirements_planning_report.py L1475–1499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1475-L1499) `make_order`; [material_requirements_planning_report.py L1604–1605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1604-L1605) `make_work_orders`

---

<a id="e-mfg-rest-406"></a>

### E-MFG-REST-406 · Production Planning Report: access and data scope

`permission` · trigger `report:Production Planning Report` · applies to Production Planning Report · confidence high

The Production Planning Report is offered to the Manufacturing User, Stock User and Manufacturing Manager roles. Its open orders, materials, default warehouses, stock and expected purchases are read directly from the database without record or user permission checks, so a user with access to the report sees them regardless of such restrictions.

**Edge cases**

- The company restriction on open orders is applied only when a company value is sent; the server does not require it.

**Porting notes**

- Decide deliberately whether a port applies company and record permissions here.

**Evidence** [production_planning_report.json L1–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.json#L1-L33) `<module>`; [production_planning_report.py L120–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L120-L125) `ProductionPlanReport.get_open_orders`; [production_planning_report.py L146–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L146-L165) `ProductionPlanReport.get_raw_materials`; [production_planning_report.py L248–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.py#L248-L253) `ProductionPlanReport.get_bin_details`

---
