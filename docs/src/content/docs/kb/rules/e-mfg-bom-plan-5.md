---
title: "E-MFG-BOM-PLAN: rules 493 to 619"
description: "Rule catalogue for Bills of material, production planning and scheduling, part 5 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 6 for [Bills of material, production planning and scheduling](/kb/manufacturing/e-mfg-bom-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-bom-plan-493"></a>

### E-MFG-BOM-PLAN-493 · Effects of cancelling a Production Plan

`state` · trigger `on_cancel` · applies to Production Plan, Work Order, Sales Order · confidence high

Cancellation sets `status` to `Cancelled`, deletes the plan's draft Work Orders, recalculates the stock bins, rewrites the planned quantity on the Sales Order lines without this plan, and cancels its stock reservations when the plan reserves stock.

**Open questions**

- Submitted Work Orders, Material Requests and Purchase Orders are not handled here; whether cancellation is blocked by them depends on the framework's link checks.

**Evidence** [production_plan.py L839–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L839-L844) `ProductionPlan.on_cancel`

---

<a id="e-mfg-bom-plan-494"></a>

### E-MFG-BOM-PLAN-494 · Stock reservation on plan submit and cancel

`posting` · trigger `on_submit, on_cancel` · applies to Production Plan, Stock Reservation Entry · confidence high

Nothing happens unless `reserve_stock` is set. Otherwise, first for sub-assembly rows (quantity `required_qty`, warehouse `fg_warehouse`) and then for raw material rows (quantity `required_bom_qty`, warehouse `warehouse`), reservations are created for a submitted plan, with a notice when any was made, or cancelled for a cancelled plan. The plan is then reloaded.

**Porting notes**

- No Production Plan write permission is required on this path.

**Evidence** [production_plan.py L846–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L846-L850) `ProductionPlan.update_stock_reservation`; [production_plan.py L3280–3305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3280-L3305) `reserve_stock_for_production_plan`; [production_plan.py L3271–3279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3271-L3279) `reserve_stock_for_production_plan`

**Tests cited** `TestProductionPlan.test_stock_reservation_against_production_plan`

---

<a id="e-mfg-bom-plan-495"></a>

### E-MFG-BOM-PLAN-495 · Linking raw material rows to their sub-assembly rows on submit

`validation` · trigger `on_submit` · applies to Production Plan · confidence high

Each `mr_items` row is linked, in `sub_assembly_item_reference`, to the first sub-assembly row whose `production_item` equals the row's `main_item_code` and whose BOM equals its `from_bom`. When none matches and the plan reserves stock, submission is refused if the row has both values and its main item is not the item of `from_bom` (so it should have belonged to a sub-assembly).

**Refused when**

- A raw material of a sub-assembly has no matching sub-assembly row on a reserving plan: the user is told to fetch sub assemblies and raw materials again.

**Evidence** [production_plan.py L852–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L852-L873) `ProductionPlan.add_reference_to_raw_materials`

---

<a id="e-mfg-bom-plan-496"></a>

### E-MFG-BOM-PLAN-496 · Writing planned quantity back to Sales Order lines

`posting` · trigger `on_submit, on_cancel` · applies to Production Plan, Sales Order · confidence high

For every order line named by the plan's assembly rows or references, `production_plan_qty` on the Sales Order line is set to the total computed over all submitted plans, zero when none remains. It is a recomputation, not an increment.

**Evidence** [production_plan.py L875–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L875-L888) `ProductionPlan.update_sales_order`

---

<a id="e-mfg-bom-plan-497"></a>

### E-MFG-BOM-PLAN-497 · Planned quantity per order line across submitted plans

`calculation` · trigger `called-by:update_sales_order, validate_sales_order_planned_qty` · applies to Production Plan, Sales Order · confidence high

The planned quantity of a Sales Order line is summed from every submitted plan, whatever its `status`, so a closed or completed plan keeps using up its full planned quantity. Three sources are added per order and line: `planned_qty` of submitted assembly rows that have an order line and no bundle parent, grouped by order and line; the shares of consolidated rows allotted to references; and the number of bundles planned through their components. The summed result is not rounded again, and a missing value counts as zero.

**Evidence** [production_plan.py L890–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L890-L912) `ProductionPlan.get_so_wise_planned_qty`; [production_plan.py L1687–1705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1687-L1705) `get_planned_qty_of_references`; [production_plan.py L1726–1736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1726-L1736) `get_plans_with_references`; [production_plan.py L1739–1748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1739-L1748) `get_planned_qty_by_order_row`

**Tests cited** `TestProductionPlan.test_consolidated_production_plan_qty_above_references_is_recorded_on_sales_order`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-499"></a>

### E-MFG-BOM-PLAN-499 · Recalculating stock bins reserved for the plan

`posting` · trigger `on_submit, on_cancel, called-by:set_status, update_status_and_bin_qty` · applies to Production Plan, Bin · confidence high

The affected item and warehouse pairs are every raw material row and every `In House` sub-assembly row (`production_item` in its `fg_warehouse`), optionally limited to given items. For each pair with a warehouse the Bin is created if missing, locked, and its quantity reserved for Production Plan is recomputed from open plans, saved, unless both the new and the old value are empty.

**Evidence** [production_plan.py L914–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L914-L925) `ProductionPlan.update_bin_qty`; [utils.py L322–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L322-L328) `get_or_make_bin`; [bin.py L119–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L119-L133) `Bin.update_reserved_qty_for_production_plan`

**Tests cited** `TestProductionPlan.test_reserved_qty_for_production_plan_for_material_requests`, `TestProductionPlan.test_row_warehouse_of_plan_company_reserves_bin_on_submit`

---

<a id="e-mfg-bom-plan-500"></a>

### E-MFG-BOM-PLAN-500 · Deleting draft Work Orders of a cancelled plan

`state` · trigger `on_cancel` · applies to Production Plan, Work Order · confidence high

On cancellation, every draft Work Order (`docstatus` 0) that names the plan is deleted, for finished goods and sub-assemblies alike.

**Edge cases**

- The deletion is an ordinary one that does not skip permission checks, so a user who may cancel the plan but not delete Work Orders is stopped.

**Evidence** [production_plan.py L927–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L927-L931) `ProductionPlan.delete_draft_work_order`

---

<a id="e-mfg-bom-plan-501"></a>

### E-MFG-BOM-PLAN-501 · Releasing untouched reservations when a plan is closed

`state` · trigger `called-by:set_status` · applies to Production Plan, Stock Reservation Entry · confidence high

All submitted Stock Reservation Entries of the plan with status `Reserved` or `Partially Reserved` are cancelled, ignoring the user's permissions. Reservations in other statuses are kept.

**Evidence** [production_plan.py L933–947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L933-L947) `ProductionPlan.cancel_untouched_stock_reservations`

**Tests cited** `TestProductionPlan.test_closing_a_plan_releases_its_untouched_reservations`

---

<a id="e-mfg-bom-plan-502"></a>

### E-MFG-BOM-PLAN-502 · Closing and re-opening a plan

`permission` · trigger `api:run_doc_method Production Plan.set_status` · applies to Production Plan · confidence high

Closing or re-opening reloads the plan and is allowed only when it is submitted; any status change through this method needs write permission. Closing writes `Closed`, cancels untouched reservations and recalculates the bins. Re-opening recomputes the status and saves it, and recalculates bins when the caller asks and the result is not `Completed`.

**Refused when**

- Close or re-open on a plan that is not submitted: the user is told only a submitted plan can be closed or re-opened.
- The user lacks write permission: a permission error is raised.

**Edge cases**

- Re-opening does not recreate the reservations that closing cancelled.

**Evidence** [production_plan.py L949–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L949-L967) `ProductionPlan.set_status`; [production_plan.py L978–982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L978-L982) `ProductionPlan.set_status`

**Tests cited** `TestProductionPlan.test_only_submitted_plan_can_be_closed_or_reopened`, `TestProductionPlan.test_submitted_plan_can_be_closed_and_reopened`, `TestProductionPlan.test_unreserve_qty_on_closing_of_pp`, `TestProductionPlan.test_set_status_requires_write_permission`

---

<a id="e-mfg-bom-plan-503"></a>

### E-MFG-BOM-PLAN-503 · Status derivation of a Production Plan

`state` · trigger `validate, called-by:update_status_and_bin_qty, update_production_plan_status` · applies to Production Plan · confidence high

A recomputation without a close flag leaves a `Closed` plan unchanged. Otherwise the base status follows the document state: `Draft`, `Submitted` or `Cancelled`. If `total_produced_qty` is above 0 it becomes `In Process`, or `Completed` when all items are completed. Unless `Completed`, the material request rule and then the ordered quantity rule may override it.

**Conditions**

- The method stores the value itself only for close or re-open; other callers save it.

**Evidence** [production_plan.py L958–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L958-L961) `ProductionPlan.set_status`; [production_plan.py L969–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L969-L976) `ProductionPlan.set_status`; [material_request.py L632–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L632-L637) `update_production_plan_status`

**Tests cited** `TestProductionPlan.test_qty_based_status`, `TestProductionPlan.test_closed_plan_stays_closed_on_production`

---

<a id="e-mfg-bom-plan-505"></a>

### E-MFG-BOM-PLAN-505 · Status In Process from ordered quantities

`state` · trigger `called-by:set_status` · applies to Production Plan · confidence high

If any assembly row or sub-assembly row has a non-zero `ordered_qty`, the status becomes `In Process`; this overrides `Material Requested`.

**Evidence** [production_plan.py L984–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L984-L989) `ProductionPlan.update_ordered_status`; [production_plan.py L975–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L975-L976) `ProductionPlan.set_status`

---

<a id="e-mfg-bom-plan-506"></a>

### E-MFG-BOM-PLAN-506 · Status Material Requested

`state` · trigger `called-by:set_status` · applies to Production Plan · confidence high

Considering only raw material rows with `quantity` above zero, if there is at least one and every one has `requested_qty` not less than `quantity`, the status becomes `Material Requested`.

**Evidence** [production_plan.py L991–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L991-L994) `ProductionPlan.update_requested_status`

**Tests cited** `TestProductionPlan.test_partial_material_request_keeps_the_plan_open_for_requests`, `TestProductionPlan.test_plan_with_all_raw_materials_in_stock_is_not_material_requested`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-507"></a>

### E-MFG-BOM-PLAN-507 · Work Order data for finished goods rows

`integration` · trigger `called-by:make_work_order_for_finished_goods` · applies to Production Plan, Work Order · confidence high

One data set is prepared per assembly row: item, `include_exploded_items` as multi-level flag, order and request references, BOM, description, unit, company, the BOM's `default_source_warehouse` as source, the row `warehouse` as finished goods warehouse, plan and row links, bundle parent, planned start date, and the project of the plan or else of the Sales Order. The quantity is the row's pending Work Order quantity.

**Evidence** [production_plan.py L996–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L996-L1028) `ProductionPlan.get_production_items`

---

<a id="e-mfg-bom-plan-510"></a>

### E-MFG-BOM-PLAN-510 · Creating Work Orders and subcontract orders from a plan

`integration` · trigger `api:run_doc_method Production Plan.make_work_order` · applies to Production Plan, Work Order, Purchase Order · confidence high

The action first refuses a closed or completed plan, reloads the stored plan, reads the company's default warehouses, creates Work Orders for finished goods and then for sub-assemblies, creates subcontract Purchase Orders, lists what was created, and separately reports when no Work Orders or no Purchase Orders were made. Finding nothing to create is not a failure: the Work Order list and the Purchase Order list are tested separately and each empty one only produces a notice, so a plan without subcontracted sub-assemblies still reports that no Purchase Orders were created.

**Conditions**

- The user needs the `select` right on the Company.

**Open questions**

- The method does not itself test that the plan is submitted; the form offers the button only for submitted plans.

**Evidence** [production_plan.py L1030–1050](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1030-L1050) `ProductionPlan.make_work_order`; [work_order.py L3816–3825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3816-L3825) `get_default_warehouse`

**Tests cited** `TestProductionPlan.test_repeated_create_does_not_duplicate_drafts`, `TestProductionPlan.test_closed_plan_creates_no_documents`

---

<a id="e-mfg-bom-plan-511"></a>

### E-MFG-BOM-PLAN-511 · No new documents from a closed or completed plan

`validation` · trigger `called-by:make_work_order, load_saved_plan_for_material_request` · applies to Production Plan · confidence high

The plan status is read from the database for a saved plan (from memory for a new one); `Closed` or `Completed` refuses the creation of further documents.

**Refused when**

- The plan is closed or completed: the user is told the plan and its status (invalid-status error).

**Evidence** [production_plan.py L1052–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1052-L1060) `ProductionPlan.validate_plan_is_open`; [production_plan.py L1332–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1332-L1332) `ProductionPlan.load_saved_plan_for_material_request`

**Tests cited** `TestProductionPlan.test_closed_plan_creates_no_documents`

---

<a id="e-mfg-bom-plan-513"></a>

### E-MFG-BOM-PLAN-513 · Sub-assembly rows: subcontract, request or in-house

`integration` · trigger `called-by:make_work_order` · applies to Production Plan, Work Order, Purchase Order · confidence high

`Subcontract` rows are grouped by supplier with the full order quantity (row quantity enlarged for planned loss) and handed to the Purchase Order step, which deducts what is already ordered. `Material Request` rows are skipped. Other rows get a Work Order with the BOM's `default_source_warehouse`, company default warehouses and the row's own fields, for the pending quantity; rows with nothing pending are skipped.

**Edge cases**

- The pending quantities hold only `In House` rows, so a row with any other or empty manufacturing type that is not subcontract or request would fail on lookup.
- The row's `fg_warehouse`, when set, replaces the company default.

**Evidence** [production_plan.py L1074–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1074-L1106) `ProductionPlan.make_work_order_for_subassembly_items`; [work_order_quantities.py L101–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L101-L109) `ProductionPlanWorkOrderQuantities.get_order_qty`; [production_plan.py L2134–2145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2134-L2145) `consolidate_subcontracted_po`; [production_plan.py L1108–1136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1108-L1136) `ProductionPlan.prepare_data_for_sub_assembly_items`

**Tests cited** `TestProductionPlan.test_production_plan_for_subcontracting_po`, `TestProductionPlan.test_subassembly_work_order_uses_raw_material_default_warehouses`

---

<a id="e-mfg-bom-plan-514"></a>

### E-MFG-BOM-PLAN-514 · Work Order data built from a sub-assembly row

`defaulting` · trigger `called-by:ProductionPlan.make_work_order_for_subassembly_items` · applies to Production Plan · confidence high

For a sub-assembly row that is to be made in house, the plan copies these fields from the row into the Work Order data, each only when the row value is non-empty: `production_item`, `item_name`, `fg_warehouse`, `description`, `bom_no`, `stock_uom`, `bom_level`, `schedule_date`, `sales_order` and `sales_order_item`. The quantity (`qty`) is the pending quantity handed in by the caller. The data then always gets `use_multi_level_bom` 0, the plan name in `production_plan` and the row name in `production_plan_sub_assembly_item`. A non-empty row warehouse therefore replaces the company default finished-goods warehouse that the caller had put into the data.

**Conditions**

- The row `type_of_manufacturing` is neither Subcontract nor Material Request (the caller skips those).

**Steps**

1. Copy the listed non-empty row fields.
2. If no pending quantity was passed, compute it with the Work Order quantity service and take the entry for this row.
3. Set the quantity and the three plan links.

**Edge cases**

- An empty row value leaves whatever the caller had already put in the data, such as the company default warehouse.
- Without a passed pending quantity the lookup assumes the row is one the quantity service covers (in-house rows only).

**Evidence** [production_plan.py L1108–1136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1108-L1136) `ProductionPlan.prepare_data_for_sub_assembly_items`; [production_plan.py L1089–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1089-L1099) `ProductionPlan.make_work_order_for_subassembly_items`; [production_plan.py L1077–1087](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1077-L1087) `ProductionPlan.make_work_order_for_subassembly_items`

**Tests cited** `TestProductionPlan.test_subassembly_work_order_uses_raw_material_default_warehouses`

---

<a id="e-mfg-bom-plan-515"></a>

### E-MFG-BOM-PLAN-515 · Quantity already covered by subcontract Purchase Orders

`calculation` · trigger `called-by:ProductionPlan.make_subcontracted_purchase_order` · applies to Production Plan, Purchase Order · confidence high

The quantity already ordered from subcontractors is the sum of the finished-good quantity (`fg_item_qty`) of all Purchase Order Item rows that carry this plan in `production_plan` and whose document status is below 2, grouped by `production_plan_sub_assembly_item`. Draft Purchase Orders therefore count as well as submitted ones, and cancelled ones do not.

**Edge cases**

- Rows with no sub-assembly link are grouped under an empty key and do not match any sub-assembly row.

**Evidence** [production_plan.py L1138–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1138-L1147) `ProductionPlan.get_subcontracted_qty`

**Tests cited** `TestProductionPlan.test_production_plan_for_subcontracting_po`, `TestProductionPlan.test_repeated_create_does_not_duplicate_drafts`

---

<a id="e-mfg-bom-plan-516"></a>

### E-MFG-BOM-PLAN-516 · Net subcontract quantity still to order

`calculation` · trigger `called-by:ProductionPlan.make_subcontracted_purchase_order` · applies to Production Plan, Purchase Order · confidence high

Before creating subcontract Purchase Orders, each pending row in every supplier group is compared with the quantity already ordered for the same sub-assembly row. When the row quantity is less than or equal to the ordered quantity the row is removed. When something, but less than the row quantity, has been ordered, the ordered quantity is subtracted from the row. A supplier whose group becomes empty gets no Purchase Order.

**Edge cases**

- No rounding is applied after the subtraction.
- A missing ordered quantity counts as zero; a row with zero or negative quantity is removed.

**Formula**

open = row quantity - ordered quantity; the row is kept only if the row quantity exceeds the ordered quantity

**Evidence** [production_plan.py L2134–2145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2134-L2145) `consolidate_subcontracted_po`

**Tests cited** `TestProductionPlan.test_repeated_create_does_not_duplicate_drafts`

---

<a id="e-mfg-bom-plan-517"></a>

### E-MFG-BOM-PLAN-517 · Subcontract Purchase Orders created from sub-assembly rows

`integration` · trigger `called-by:ProductionPlan.make_work_order` · applies to Production Plan, Purchase Order · confidence high

When the plan has subcontracted sub-assembly rows, the system creates one draft Purchase Order per `supplier` value, after netting off what is already ordered. The header takes the plan company, the supplier, `is_subcontracted` 1 and a `schedule_date` equal to the date of the first row of the group, or today when that row has none. Each line carries the finished good (`fg_item`), the finished-good quantity (`fg_item_qty`), the row `fg_warehouse`, the BOM, the plan and sub-assembly row links, and copies of `schedule_date`, `qty`, `description`, `production_plan_item`, `sales_order` and `sales_order_item`. The Purchase Order then assigns service items, fills missing values and is inserted as a draft with mandatory-field checks and validation switched off. It is not submitted.

**Conditions**

- At least one sub-assembly row is of type Subcontract; with an empty map the routine returns at once.

**Steps**

1. Return if there is nothing to order.
2. Net off quantities already on Purchase Orders.
3. For each supplier, build header and lines.
4. Assign service items, fill defaults, insert, remember the name.

**Edge cases**

- Rows with no supplier are grouped together and produce a Purchase Order with an empty supplier, because mandatory checks are off.
- Insert is not run with permissions ignored, so the user needs the right to create Purchase Orders.

**Porting notes**

- The source relies on the framework skipping `validate` for documents flagged to ignore validation.

**Evidence** [production_plan.py L1149–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1149-L1188) `ProductionPlan.make_subcontracted_purchase_order`; [production_plan.py L1076–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1076-L1084) `ProductionPlan.make_work_order_for_subassembly_items`

**Tests cited** `TestProductionPlan.test_production_plan_for_subcontracting_po`, `TestProductionPlan.test_subcontract_purchase_order_fills_ordered_qty`

---

<a id="e-mfg-bom-plan-518"></a>

### E-MFG-BOM-PLAN-518 · Service item and quantity on subcontract Purchase Order lines

`defaulting` · trigger `called-by:ProductionPlan.make_subcontracted_purchase_order` · applies to Purchase Order · confidence high

On a new subcontracting Purchase Order (`is_subcontracted`, not the old subcontracting flow), every line that has a finished good but no `item_code` is matched to an active Subcontracting BOM of that finished good. A matched line takes the service item as `item_code`, the service unit as `uom`, and a quantity equal to `fg_item_qty` times the BOM `conversion_factor`. A line without a match keeps no service item and keeps the quantity copied from the plan row.

**Conditions**

- `is_subcontracted` is set and `is_old_subcontracting_flow` is not.

**Edge cases**

- When several active Subcontracting BOMs exist for one finished good, the last one returned by the query wins.
- The lookup first runs an order read-permission check.

**Open questions**

- The standard buying defaults (`set_missing_values`: supplier details, price list currency, item details) then run; they belong to the buying package.

**Formula**

service qty = fg_item_qty * conversion_factor

**Evidence** [purchase_order.py L788–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L788-L805) `PurchaseOrder.set_service_items_for_finished_goods`; [subcontracting_bom.py L214–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L214-L230) `get_subcontracting_boms_for_finished_goods`; [production_plan.py L1183–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1183-L1184) `ProductionPlan.make_subcontracted_purchase_order`

---

<a id="e-mfg-bom-plan-519"></a>

### E-MFG-BOM-PLAN-519 · Creation message lists only the documents created

`automation` · trigger `called-by:ProductionPlan.make_work_order` · applies to Production Plan, Work Order, Purchase Order · confidence high

After Work Orders or Purchase Orders are created, the user is shown a message saying which ones were created, as a link to the list filtered to those names. Muting of messages is switched off first so the message appears. When the list is empty, nothing is shown by this step.

**Conditions**

- The list of created names is not empty.

**Evidence** [production_plan.py L1190–1195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1190-L1195) `ProductionPlan.show_list_created_message`; [production_plan.py L1043–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1043-L1044) `ProductionPlan.make_work_order`

---

<a id="e-mfg-bom-plan-520"></a>

### E-MFG-BOM-PLAN-520 · Creating a Work Order from plan data

`integration` · trigger `called-by:ProductionPlan.make_work_order_for_finished_goods` · applies to Production Plan, Work Order · confidence high

For each finished-good row, multi-level BOM use is switched off when the plan has any sub-assembly rows, and empty work-in-progress, finished-goods and scrap warehouses are filled from the company defaults. A Work Order (from a finished-good or sub-assembly row) is created only when the quantity is greater than zero. The data is copied onto a new Work Order, `reserve_stock` is taken from the plan, `planned_start_date` from the data or else its `schedule_date`, and a non-empty `warehouse` value replaces `fg_warehouse`. Operations and required items are built from the BOM, the company is set to the plan company, and the order is inserted as a draft with mandatory-field checks and validation switched off. An over-production error on insert is silently discarded and no name is returned.

**Conditions**

- The data quantity, read as a number with a missing value as zero, is above 0.

**Steps**

1. Skip if quantity is not positive.
2. Copy data, set reservation flag, start date and finished-goods warehouse.
3. Build operations and required items.
4. Insert with checks off; swallow the over-production error.

**Edge cases**

- The insert still checks the user create permission on Work Order.
- The quantity ceiling check against the plan row runs when the Work Order is submitted, not by this insert.

**Open questions**

- With validation switched off it is unclear from the code which step of the insert could still raise `OverProductionError`; the handler may be unreachable.

**Evidence** [production_plan.py L1197–1222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1197-L1222) `ProductionPlan.create_work_order`; [production_plan.py L1101–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1101-L1106) `ProductionPlan.make_work_order_for_subassembly_items`; [production_plan.py L1062–1072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1062-L1072) `ProductionPlan.make_work_order_for_finished_goods`; [production_plan.py L2986–2989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2986-L2989) `set_default_warehouses`

**Tests cited** `TestProductionPlan.test_production_plan_start_date`

---

<a id="e-mfg-bom-plan-521"></a>

### E-MFG-BOM-PLAN-521 · Operations and materials of a plan-created Work Order

`defaulting` · trigger `called-by:ProductionPlan.create_work_order` · applies to Work Order · confidence high

While the plan builds a Work Order, its operations list is cleared and rebuilt from the BOM. Nothing is added when there is no BOM, or when multi-level BOM use is off and the BOM has no operations. Required materials are filled only when both a BOM and a non-zero quantity are present, from the BOM items (exploded when `use_multi_level_bom` is set). Each material source warehouse is the BOM line warehouse, else the Work Order `source_warehouse`, else the item default warehouse, else the item group default for the company.

**Edge cases**

- A Work Order `source_warehouse` that differs from the BOM default source warehouse overrides the line warehouses.

**Open questions**

- Operation timing and the remaining defaults are owned by the Work Order package.

**Evidence** [production_plan.py L1212–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1212-L1213) `ProductionPlan.create_work_order`; [work_order.py L1922–1930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1922-L1930) `WorkOrder.set_work_order_operations`; [work_order.py L2221–2266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2221-L2266) `WorkOrder.set_required_items`

---

<a id="e-mfg-bom-plan-522"></a>

### E-MFG-BOM-PLAN-522 · Subcontracting request rows must be subcontracted items

`validation` · trigger `api:ProductionPlan.make_material_request` · applies to Production Plan · confidence high

Before Material Requests are created, every plan material row whose `material_request_type` is Subcontracting must belong to an item flagged `is_sub_contracted_item`. The first row that fails stops the whole action, so nothing is created.

**Refused when**

- A row of type Subcontracting names an item that is not marked as a subcontracted item; the user is told the item is not a subcontracted item.

**Edge cases**

- Only the row type is tested; a row with an empty type that later defaults to Subcontracting from the item is not checked here.

**Evidence** [production_plan.py L1224–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1224-L1231) `ProductionPlan.validate_mr_subcontracted`; [production_plan.py L1236–1236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1236-L1236) `ProductionPlan.make_material_request`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-523"></a>

### E-MFG-BOM-PLAN-523 · Preconditions for creating Material Requests

`permission` · trigger `api:ProductionPlan.make_material_request` · applies to Production Plan · confidence high

The action works on the stored plan, not on the rows sent by the screen. The plan must already exist in the database; it is reloaded from the database, the user must have write permission on it, and it must not be Closed or Completed. Only the choice to submit the new requests (`submit_material_request`, read as 0 or 1) is kept from the calling form.

**Refused when**

- The plan has not been saved: the user is told to save it before creating Material Requests.
- The stored plan status is Closed or Completed: the user is told the plan is in that state.

**Edge cases**

- This method does not test the document status, so a draft plan is not refused here; the form offers the button only on submitted plans.
- Without write permission the framework refuses the call.

**Evidence** [production_plan.py L1324–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1324-L1332) `ProductionPlan.load_saved_plan_for_material_request`; [production_plan.py L1052–1060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1052-L1060) `ProductionPlan.validate_plan_is_open`; [production_plan.py L1233–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1233-L1235) `ProductionPlan.make_material_request`

**Tests cited** `TestProductionPlan.test_material_request_uses_the_stored_plan_rows`, `TestProductionPlan.test_material_request_is_made_from_the_stored_plan_rows`, `TestProductionPlan.test_closed_plan_creates_no_documents`

---

<a id="e-mfg-bom-plan-524"></a>

### E-MFG-BOM-PLAN-524 · Draft Material Request quantity per plan row

`calculation` · trigger `called-by:ProductionPlan.make_material_request` · applies to Production Plan, Material Request · confidence high

Quantities already sitting in draft Material Requests are summed as stock-unit quantity (`stock_qty`) of Material Request Item rows that carry this plan and are in document status 0, grouped by the plan material row (`material_request_plan_item`). This stops a second creation from duplicating drafts.

**Evidence** [production_plan.py L1334–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1334-L1343) `ProductionPlan.get_draft_requested_qty`; [production_plan.py L1241–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1241-L1244) `ProductionPlan.make_material_request`

**Tests cited** `TestProductionPlan.test_material_request_is_not_planned_twice`, `TestProductionPlan.test_draft_request_in_another_unit_counts_in_plan_units`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-525"></a>

### E-MFG-BOM-PLAN-525 · Quantity still to request for a plan material row

`calculation` · trigger `called-by:ProductionPlan.make_material_request` · applies to Production Plan · confidence high

For each plan material row the open quantity is the row `quantity` minus the already requested quantity (`requested_qty`) minus the draft request quantity converted into the row unit by dividing by `conversion_factor` (1 when missing or zero). The result is rounded to the precision of `quantity`. If it is positive and the row unit is marked as whole-number only, it is rounded up to the next integer. A row whose result is zero or less is skipped.

**Edge cases**

- `requested_qty` is not written by this action: when Material Requests that carry plan links are submitted (or cancelled) it is recalculated as the stock quantity of the submitted request lines divided by `conversion_factor` (1 when missing), and the plan status is recomputed.

**Porting notes**

- Rounding follows the framework system rounding method, which is the legacy banker rounding when none is configured.

**Formula**

open = round(quantity - requested_qty - (draft stock quantity) / (conversion_factor or 1), precision of quantity); if open &gt; 0 and the unit is whole-number then open = ceil(open)

**Evidence** [production_plan.py L1751–1761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1751-L1761) `get_qty_to_request`; [production_plan.py L1244–1246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1244-L1246) `ProductionPlan.make_material_request`; [material_request.py L643–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L643-L656) `update_plan_item_requested_qty`; [material_request.py L632–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L632-L637) `update_production_plan_status`; [material_request.py L623–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L623-L629) `MaterialRequest.update_requested_qty_in_production_plan`; [data.py L1242–1248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1248) `rounded`

**Tests cited** `TestProductionPlan.test_draft_request_in_another_unit_counts_in_plan_units`, `TestProductionPlan.test_remaining_request_in_a_whole_number_unit_is_rounded_up`, `TestProductionPlan.test_partial_material_request_keeps_the_plan_open_for_requests`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-526"></a>

### E-MFG-BOM-PLAN-526 · Grouping and header of generated Material Requests

`integration` · trigger `api:ProductionPlan.make_material_request` · applies to Production Plan, Material Request · confidence high

Rows with an open quantity are grouped into one Material Request per combination of Sales Order and request type. The request type is the row `material_request_type`, else the item `default_material_request_type`. Each new request gets today as `transaction_date`, status Draft, the plan company and that type.

**Conditions**

- The open quantity of the row is greater than 0.
- The row warehouse, if any, is not a group warehouse.

**Refused when**

- A row with an open quantity targets a group warehouse: the user is told no Material Request can be created for that item in that group warehouse.

**Edge cases**

- Customer is not part of the grouping although the key has a slot for it, which is always empty.
- Rows without a Sales Order are grouped together per type.
- The first refusal stops the action before any request is saved.

**Evidence** [production_plan.py L1243–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1243-L1278) `ProductionPlan.make_material_request`

---

<a id="e-mfg-bom-plan-527"></a>

### E-MFG-BOM-PLAN-527 · Lines of generated Material Requests

`defaulting` · trigger `api:ProductionPlan.make_material_request` · applies to Production Plan, Material Request · confidence high

Each request line takes the item, the open quantity and unit of the plan row, the row `warehouse`, the Sales Order, the plan and the plan row links. The source warehouse (`from_warehouse`) is copied only for Material Transfer requests and is empty for all other types. The required-by date (`schedule_date`) is the row date, or else today plus the item `lead_time_days` (read as an integer). The project is the project of the Sales Order when the row has one, otherwise empty.

**Edge cases**

- The plan project field is not used here; only the Sales Order project is.
- No conversion factor is copied to the line; it is left to the Material Request defaulting.

**Evidence** [production_plan.py L1261–1262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1261-L1262) `ProductionPlan.make_material_request`; [production_plan.py L1280–1299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1280-L1299) `ProductionPlan.make_material_request`

**Tests cited** `TestProductionPlan.test_production_plan_mr_creation`, `TestProductionPlan.test_from_warehouse_for_purchase_material_request`

---

<a id="e-mfg-bom-plan-528"></a>

### E-MFG-BOM-PLAN-528 · Saving, submitting and reporting generated Material Requests

`integration` · trigger `api:ProductionPlan.make_material_request` · applies to Production Plan, Material Request · confidence high

When no row produced a request the user is told all items are already requested and nothing is saved. Otherwise each request has permission checks switched off, fills its missing values, is saved and, when `submit_material_request` is set, is also submitted. A final message lists links to every request created.

**Edge cases**

- The branch announcing that no request was created cannot be reached, because an empty list has already returned.
- The user does not need create rights on Material Request, since permissions are ignored.

**Porting notes**

- All requests are saved in one server request; a failure in a later one relies on the database transaction to undo the earlier ones.

**Evidence** [production_plan.py L1301–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1301-L1322) `ProductionPlan.make_material_request`

**Tests cited** `TestProductionPlan.test_production_plan_material_request_skips_zero_qty_items`

---

<a id="e-mfg-bom-plan-529"></a>

### E-MFG-BOM-PLAN-529 · Preconditions for fetching sub-assembly items

`validation` · trigger `api:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

Fetching sub-assemblies first empties the sub-assembly table and then checks each finished-good row in order. When stock is to be netted off (`skip_available_sub_assembly_item`), a `sub_assembly_warehouse` must be chosen. Each row must have an `item_code` and a `bom_no`. A row whose BOM tracks semi-finished goods (`track_semi_finished_goods`) is not an error: the user is told that such a BOM cannot be used for sub-assembly items and the row is skipped.

**Refused when**

- Stock netting is on and no sub-assembly warehouse is set: the user is told, with the row number, to select the Sub Assembly Warehouse.
- A finished-good row has no item: the user is told to select an item code in that row.
- A finished-good row has no BOM: the user is told to select the BOM in that row.

**Edge cases**

- With no finished-good rows none of the checks runs.
- The method does not save the plan; the form calls it on the unsaved document.

**Evidence** [production_plan.py L1345–1373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1345-L1373) `ProductionPlan.get_sub_assembly_items`

---

<a id="e-mfg-bom-plan-530"></a>

### E-MFG-BOM-PLAN-530 · Exploding each finished good into sub-assemblies

`calculation` · trigger `api:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

For each accepted finished-good row the system explodes its BOM starting from the planned quantity, grossed up for the BOM process loss when `consider_process_loss` is set. The exploded rows are annotated per finished good and collected. One shared stock cache is used for all rows, so stock netted off for one finished good is not available again to the next. The gross-up leaves the quantity unchanged when no loss applies; when loss applies and the row's stock unit must be whole, the result is rounded up to a whole unit. The rows are checked one at a time as they are reached, so the first failing row ends the whole fetch (the checks are stated in [E-MFG-BOM-PLAN-529](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-529)), and the explosion itself is stated in [E-MFG-BOM-PLAN-532](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-532), [E-MFG-BOM-PLAN-533](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-533) and [E-MFG-BOM-PLAN-534](/kb/rules/e-mfg-bom-plan-5/#e-mfg-bom-plan-534).

**Conditions**

- The row passed the checks and its BOM does not track semi-finished goods.

**Refused when**

- Stock netting is on and no sub-assembly warehouse is chosen: the user is told to select it, with the row number.
- A finished-good row has no item: the user is told to select one.
- A finished-good row has no BOM: the user is told to select one.

**Evidence** [production_plan.py L1348–1353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1348-L1353) `ProductionPlan.get_sub_assembly_items`; [production_plan.py L1371–1388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1371-L1388) `ProductionPlan.get_sub_assembly_items`; [production_plan.py L1353–1369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1353-L1369) `ProductionPlan.get_sub_assembly_items`; [production_plan.py L1923–1928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1923-L1928) `get_qty_before_process_loss`; [production_plan.py L1931–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1931-L1935) `round_up_to_whole_unit`

**Tests cited** `TestProductionPlan.test_remaining_sub_assembly_stock_consumed_across_finished_goods`, `TestProductionPlan.test_sales_order_references_for_sub_assembly_items`

---

<a id="e-mfg-bom-plan-531"></a>

### E-MFG-BOM-PLAN-531 · Finishing the sub-assembly table

`state` · trigger `api:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

If at least one row was exploded, the result is empty and stock netting is on, a note says enough sub-assembly stock exists in the warehouse and that the netting checkbox can be cleared to proceed anyway. When `combine_sub_items` is set, identical rows are then merged. The rows are numbered from 1, added to the plan, and default subcontracting suppliers are assigned.

**Edge cases**

- Rows netted to zero quantity are still added, so the note appears only when the exploded BOMs yield no sub-assembly row at all.
- Choosing how to manufacture can be forced for all rows through the `manufacturing_type` argument used earlier in the method.

**Evidence** [production_plan.py L1390–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1390-L1415) `ProductionPlan.get_sub_assembly_items`; [production_plan.py L1346–1346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1346-L1346) `ProductionPlan.get_sub_assembly_items`

---

<a id="e-mfg-bom-plan-532"></a>

### E-MFG-BOM-PLAN-532 · Recursive sub-assembly requirement per BOM line

`calculation` · trigger `called-by:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

The BOM lines are read in line order, and only lines that have their own BOM are expanded. For each, the required quantity is the line `stock_qty` divided by the parent BOM quantity, multiplied by the quantity to produce. That gross figure is stored as `required_qty`. The netting step below may reduce the quantity to make (`stock_qty`), and the children of the line BOM are then expanded from that quantity, one level deeper.

**Edge cases**

- Lines without a BOM are ignored here.
- The BOM read requires permission on the BOM, and line items are read with the user item permissions.
- If the user's item permissions hide one of the BOM's items, the fetch fails with a programming error instead of skipping the line.

**Formula**

required = line.stock_qty / bom.quantity * to_produce

**Evidence** [production_plan.py L2921–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2921-L2927) `get_sub_assembly_items`; [production_plan.py L2972–2983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2972-L2983) `get_sub_assembly_items`; [bom.py L2004–2033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2004-L2033) `get_children`; [bom.py L2017–2028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2017-L2028) `get_children`

**Tests cited** `TestProductionPlan.test_calculation_of_sub_assembly_items`, `TestProductionPlan.test_production_plan_with_multi_level_bom`

---

<a id="e-mfg-bom-plan-533"></a>

### E-MFG-BOM-PLAN-533 · Netting projected stock off sub-assembly requirements

`calculation` · trigger `called-by:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

When a warehouse is given, the stock of each sub-assembly item is read once per item from that warehouse and everything under it, summed, and cached. When netting is on, the available quantity starts as the projected quantity and is consumed across all occurrences: if it covers the requirement, the requirement becomes zero and the remainder stays available; if it is positive but smaller, the requirement is reduced by it and nothing remains. A zero or negative availability changes nothing.

**Conditions**

- A warehouse is given (for reading stock) and `skip_available_sub_assembly_item` is set (for netting).

**Edge cases**

- Netting consumes stock for phantom lines too, before their children are expanded.
- A negative projected quantity does not increase the requirement.

**Porting notes**

- The cache is keyed by item only and lives for one fetch.

**Evidence** [production_plan.py L2929–2941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2929-L2941) `get_sub_assembly_items`; [production_plan.py L2785–2797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2785-L2797) `_aggregate_bin_details`

**Tests cited** `TestProductionPlan.test_pooled_sub_assembly_stock_consumed_once_across_branches`, `TestProductionPlan.test_group_sub_assembly_warehouse_pools_child_stock`, `TestProductionPlan.test_skip_available_qty_for_sub_assembly_items`

---

<a id="e-mfg-bom-plan-534"></a>

### E-MFG-BOM-PLAN-534 · Sub-assembly row contents and process-loss gross-up

`calculation` · trigger `called-by:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

A non-phantom sub-assembly line produces a plan row; a phantom line produces none but its children are still expanded. The row loss percentage is that of the line BOM when process loss is considered, otherwise 0. The net quantity is first rounded up to a whole unit for whole-number stock units. The row stores parent item, item, description, unit, BOM, subcontract flag, depth, net `stock_qty` and gross `required_qty` (both rounded to the sub-assembly `qty` precision), loss percentage, actual and projected stock, and the parent BOM as `main_bom`. The quantity passed to the children is then grossed up for that loss.

**Edge cases**

- A phantom line passes its netted quantity down with no rounding and no loss gross-up.
- Actual and projected quantities are 0 when no stock was read.

**Evidence** [production_plan.py L2922–2925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2922-L2925) `get_sub_assembly_items`; [production_plan.py L2943–2970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2943-L2970) `get_sub_assembly_items`

**Tests cited** `TestProductionPlan.test_phantom_bom_explosion`, `TestProductionPlan.test_whole_number_sub_assembly_rounds_up_for_process_loss`, `TestProductionPlan.test_whole_number_sub_assembly_rounds_up_without_process_loss`

---

<a id="e-mfg-bom-plan-535"></a>

### E-MFG-BOM-PLAN-535 · Annotating exploded sub-assembly rows

`defaulting` · trigger `called-by:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

Every exploded row takes `qty` equal to its net `stock_qty`, the finished-good row name as `production_plan_item`, and that row planned start date as `schedule_date`. The manufacturing type is the one passed in, else Subcontract for a subcontracted item and In House otherwise. The finished-goods warehouse is the plan `sub_assembly_warehouse` unless that warehouse is a group, in which case it is left as it was. The Sales Order links are copied only when sub-assemblies are not combined. A finished-good row that is not yet saved receives a new random `temporary_name` of length 10, used as the link until saving.

**Edge cases**

- An empty `sub_assembly_warehouse` leaves the row warehouse empty.
- For unsaved rows a temporary name already on the row is overwritten by a new one.

**Evidence** [production_plan.py L1417–1437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1417-L1437) `ProductionPlan.set_sub_assembly_items_based_on_level`

**Tests cited** `TestProductionPlan.test_sub_assembly_items_fetched_before_save_stay_linked`, `TestProductionPlan.test_parent_warehouse_for_sub_assembly_items`

---

<a id="e-mfg-bom-plan-536"></a>

### E-MFG-BOM-PLAN-536 · Default supplier for subcontracted sub-assemblies

`defaulting` · trigger `called-by:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

For sub-assembly rows of type Subcontract, the supplier is looked up from the Item Default records of the items that have a `default_supplier`. If none of the items has one, rows are left unchanged. Otherwise every Subcontract row gets the default supplier of its item, or an empty supplier when its item has none. Other types are not touched.

**Edge cases**

- The lookup is not filtered by company, so with defaults for several companies the value chosen depends on the order the database returns them.

**Evidence** [production_plan.py L1439–1463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1439-L1463) `ProductionPlan.set_default_supplier_for_subcontracting_order`

**Tests cited** `TestProductionPlan.test_production_plan_subassembly_default_supplier`

---

<a id="e-mfg-bom-plan-537"></a>

### E-MFG-BOM-PLAN-537 · Combining identical sub-assembly rows

`calculation` · trigger `called-by:ProductionPlan.get_sub_assembly_items` · applies to Production Plan · confidence high

When sub-assemblies are consolidated, rows are merged if they share item, finished-goods warehouse, BOM and manufacturing type. The merged row keeps all other values of the first such row, adds up `qty`, `required_qty` and `stock_qty`, and takes the highest `bom_level`. Row order follows the first appearance of each combination.

**Conditions**

- `combine_sub_items` is set.

**Edge cases**

- The merged row keeps the finished-good row link of the first occurrence only.
- No rounding is applied to the sums.
- Parent item, main BOM, schedule date and loss percentage of later rows are discarded.

**Evidence** [production_plan.py L1465–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1465-L1495) `ProductionPlan.combine_subassembly_items`; [production_plan.py L1407–1409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1407-L1409) `ProductionPlan.get_sub_assembly_items`

**Tests cited** `TestProductionPlan.test_production_plan_combine_subassembly`, `TestProductionPlan.test_consolidated_subassembly_required_qty_with_projected_stock`

---

<a id="e-mfg-bom-plan-538"></a>

### E-MFG-BOM-PLAN-538 · When a Production Plan counts as complete

`state` · trigger `called-by:ProductionPlan.set_status` · applies to Production Plan · confidence high

All items are complete when every finished-good row has `planned_qty` minus `produced_qty` below 0.000001 and every submitted Work Order of the plan that is not Closed or Stopped has status Completed. If any row is short, Work Orders are not looked at.

**Edge cases**

- With no qualifying Work Order the Work Order condition is satisfied.
- Over-production satisfies the row condition.
- The status routine asks only when some quantity has been produced.
- Sub-assembly rows are not tested for produced quantity; only their Work Orders' status is.

**Evidence** [production_plan.py L1497–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1497-L1513) `ProductionPlan.all_items_completed`; [production_plan.py L969–972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L969-L972) `ProductionPlan.set_status`

**Tests cited** `TestProductionPlan.test_qty_based_status`, `TestProductionPlan.test_plan_reservation_released_when_last_work_order_is_closed`

---

<a id="e-mfg-bom-plan-539"></a>

### E-MFG-BOM-PLAN-539 · Sales Order reserved quantity that reduces what can be planned

`calculation` · trigger `called-by:ProductionPlan.get_so_items` · applies to Production Plan, Sales Order, Stock Reservation Entry · confidence high

When planning against a Sales Order line, only the stock reserved that is not the output of the line own production counts against it: the line `stock_reserved_qty` minus the open reservations that came from a Stock Entry of a Work Order for that line, either directly or through a plan finished-good row for that line. Open means reserved minus delivered, transferred and consumed quantity, over submitted reservations.

**Edge cases**

- No matching reservation counts as 0.

**Formula**

counted reserved = stock_reserved_qty - open reservations of own Work Order output

**Evidence** [production_plan.py L1516–1518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1516-L1518) `_reserved_qty_from_stock`; [production_plan.py L1521–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1521-L1545) `_reserved_work_order_output_qty`; [production_plan.py L465–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L465-L466) `ProductionPlan.get_so_items`; [production_plan.py L2323–2323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2323-L2323) `get_sales_orders`; [production_plan.py L3220–3220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3220-L3220) `sales_order_query`; [production_plan.py L788–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L788-L788) `ProductionPlan.get_so_items_to_validate`

**Tests cited** `TestProductionPlan.test_reserved_work_order_output_is_not_counted_twice`, `TestProductionPlan.test_reserved_part_of_sales_order_is_not_planned_again`, `TestProductionPlan.test_reserved_output_of_work_order_without_sales_order_item_still_counts`

---

<a id="e-mfg-bom-plan-540"></a>

### E-MFG-BOM-PLAN-540 · Open reservation of a bundle component

`calculation` · trigger `called-by:ProductionPlan.get_so_items` · applies to Sales Order, Stock Reservation Entry · confidence high

A product bundle component reserves stock against its Packed Item row. Its open reservation is the sum over submitted Sales Order reservations for that row of reserved minus delivered, transferred and consumed quantity, or 0 if there are none. All reservation sources are counted, including Work Order output.

**Evidence** [production_plan.py L1548–1560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1548-L1560) `_reserved_packed_item_qty`; [production_plan.py L496–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L496-L501) `ProductionPlan.get_so_items`

---

<a id="e-mfg-bom-plan-541"></a>

### E-MFG-BOM-PLAN-541 · Quantity of a Material Request line already planned

`calculation` · trigger `called-by:ProductionPlan.get_mr_items` · applies to Production Plan, Material Request · confidence high

The quantity already planned for a Material Request line is the total `planned_qty` of Production Plan Item rows that reference it (`material_request_item`) and are submitted. It is used both to find requests still pending and to cap the quantity fetched.

**Evidence** [production_plan.py L1563–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1563-L1569) `get_mr_item_planned_qty_query`; [production_plan.py L344–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L344-L344) `ProductionPlan.get_pending_material_requests`; [production_plan.py L576–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L576-L576) `ProductionPlan.get_mr_items`

**Tests cited** `TestProductionPlan.test_manufacture_request_in_another_uom_keeps_its_pending_qty`

---

<a id="e-mfg-bom-plan-543"></a>

### E-MFG-BOM-PLAN-543 · Bundle component quantity already on submitted plans

`calculation` · trigger `called-by:ProductionPlan.before_submit` · applies to Production Plan, Sales Order · confidence high

The quantity already planned for a bundle component of a Sales Order line is the sum of `planned_qty` of submitted Production Plan Item rows that have a Sales Order, that line and a `product_bundle_item`, grouped by line and component. An empty list of lines gives an empty result.

**Edge cases**

- Consolidated rows whose Sales Order was cleared are not counted here.

**Evidence** [production_plan.py L1591–1607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1591-L1607) `get_planned_bundle_component_qty`; [production_plan.py L751–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L751-L751) `ProductionPlan.validate_bundle_component_planned_qty`

**Tests cited** `TestProductionPlan.test_planned_bundle_components_are_not_planned_again`

---

<a id="e-mfg-bom-plan-544"></a>

### E-MFG-BOM-PLAN-544 · Reserved stock of bundle components excluding production output

`calculation` · trigger `called-by:ProductionPlan.before_submit` · applies to Sales Order, Stock Reservation Entry · confidence high

Reserved stock per bundle component of a Sales Order line is the open quantity (reserved minus delivered, transferred and consumed) of submitted Sales Order reservations made against the Packed Item rows of the line, grouped by line and component. Reservations whose source is a Stock Entry are left out, because production output is already counted through Work Order quantities. An empty list of lines gives an empty result.

**Evidence** [production_plan.py L1610–1634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1610-L1634) `get_reserved_bundle_component_qty`; [production_plan.py L752–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L752-L752) `ProductionPlan.validate_bundle_component_planned_qty`

**Tests cited** `TestProductionPlan.test_reserved_bundle_component_is_not_planned_again`

---

<a id="e-mfg-bom-plan-545"></a>

### E-MFG-BOM-PLAN-545 · Bundle sets planned on a Sales Order line

`calculation` · trigger `called-by:ProductionPlan.get_so_wise_planned_qty` · applies to Production Plan, Sales Order · confidence high

How many bundles of a Sales Order line are planned is judged by its least planned manufactured component. For each component, planned quantity is multiplied by the line `stock_qty` and divided by the component quantity in the bundle, then rounded to the precision of `production_plan_qty`. The smallest of these over the components is the result for the line, so a component never planned gives 0.

**Formula**

bundles = min over components of round(planned * line.stock_qty / component_qty)

**Evidence** [production_plan.py L1637–1652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1637-L1652) `get_planned_bundle_qty`; [production_plan.py L906–906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L906-L906) `ProductionPlan.get_so_wise_planned_qty`

**Tests cited** `TestProductionPlan.test_bundle_on_two_sales_order_lines`, `TestProductionPlan.test_planned_qty_of_bundle_component_on_two_rows`

---

<a id="e-mfg-bom-plan-546"></a>

### E-MFG-BOM-PLAN-546 · Which bundle components count as manufactured

`data-model` · trigger `called-by:get_planned_bundle_qty` · applies to Sales Order · confidence high

The components considered are Packed Item rows of the given Sales Orders with a quantity above 0 whose item has at least one active BOM. Their quantities are summed per order, order line, line stock quantity and component item. Components without an active BOM are ignored.

**Edge cases**

- The BOM test checks only the active flag, not submission.

**Evidence** [production_plan.py L1655–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1655-L1675) `_get_manufactured_bundle_components`

---

<a id="e-mfg-bom-plan-547"></a>

### E-MFG-BOM-PLAN-547 · Refusal when planning more than a Sales Order leaves open

`validation` · trigger `before_submit` · applies to Production Plan · confidence high

Submitting a plan is refused when a Sales Order line, or a bundle component of it, would be planned above what is left. The message states the requested quantity and unit, the item, the Sales Order and the quantity still open, shown as 0 when negative.

**Refused when**

- The planned quantity exceeds the open quantity of the Sales Order line or bundle component: the user is told how much is left to plan.

**Evidence** [production_plan.py L1678–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1678-L1684) `throw_sales_order_qty_exceeded`; [production_plan.py L738–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L738-L739) `ProductionPlan.validate_sales_order_planned_qty`; [production_plan.py L775–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L775-L776) `ProductionPlan.validate_bundle_component_planned_qty`

**Tests cited** `TestProductionPlan.test_production_plan_cannot_exceed_sales_order_qty`

---

<a id="e-mfg-bom-plan-548"></a>

### E-MFG-BOM-PLAN-548 · Consolidated plan quantities per Sales Order reference

`calculation` · trigger `called-by:ProductionPlan.get_so_wise_planned_qty` · applies to Production Plan, Sales Order · confidence high

For combined rows, the planned quantity of each contributing Sales Order line is derived from the reference rows of all submitted plans that mention any of the given Sales Orders. If there are no such plans the result is empty. All reference rows of those plans, ordered by row position, are matched with the planned quantity of the plan combined rows and split among them.

**Evidence** [production_plan.py L1687–1705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1687-L1705) `get_planned_qty_of_references`; [production_plan.py L905–905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L905-L905) `ProductionPlan.get_so_wise_planned_qty`

**Tests cited** `TestProductionPlan.test_consolidated_orders_make_one_row_and_record_planned_qty`

---

<a id="e-mfg-bom-plan-549"></a>

### E-MFG-BOM-PLAN-549 · Submitted plans that reference given Sales Orders

`data-model` · trigger `called-by:get_planned_qty_of_references` · applies to Production Plan · confidence high

The plans taken into account are the distinct submitted Production Plans that have at least one combined-row reference to one of the given Sales Orders.

**Evidence** [production_plan.py L1726–1736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1726-L1736) `get_plans_with_references`

---

<a id="e-mfg-bom-plan-550"></a>

### E-MFG-BOM-PLAN-550 · Planned quantity of rows without a Sales Order

`calculation` · trigger `called-by:get_planned_qty_of_references` · applies to Production Plan · confidence high

Combined rows are those of the given plans with an empty `sales_order`. Their `planned_qty` is summed per plan and `sales_order_item` value, which is the key the reference rows point to.

**Evidence** [production_plan.py L1739–1748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1739-L1748) `get_planned_qty_by_order_row`

---

<a id="e-mfg-bom-plan-551"></a>

### E-MFG-BOM-PLAN-551 · Splitting a combined row quantity over its order lines

`calculation` · trigger `called-by:get_planned_qty_of_references` · applies to Production Plan · confidence high

The planned quantity of a combined row is handed to its references in order: each gets the smaller of its own quantity and what remains (never below zero). Whatever is left after all references, such as a quantity raised by the planner, is added to the first reference of that row, which stands for the row own order line. A reduced row therefore leaves later references with less or nothing.

**Formula**

share of a reference = min(its qty, max(remaining, 0)); remaining = remaining - share; the first reference also gets the final remaining

**Evidence** [production_plan.py L1708–1723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1708-L1723) `allocate_reference_qty`; [production_plan.py L825–831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L825-L831) `ProductionPlan.get_allocated_references`

**Tests cited** `TestProductionPlan.test_reduced_consolidated_row_records_only_its_planned_qty`, `TestProductionPlan.test_consolidated_production_plan_qty_above_references_is_recorded_on_sales_order`

---

<a id="e-mfg-bom-plan-552"></a>

### E-MFG-BOM-PLAN-552 · Raw material download (CSV)

`report` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.download_raw_materials` · applies to Production Plan · confidence high

The download computes the raw material list for the plan as sent by the screen, with quantities also read from the chosen warehouses, and returns a CSV file named after the plan. Columns are item code, item name, description, stock unit, warehouse, required quantity per BOM, projected, on-hand, ordered, planned, reserved-for-production and safety stock quantities, required quantity and unit. The missing conversion factor refusal is suppressed during this calculation.

**Edge cases**

- The call goes through the same permission and input checks as the raw material calculation.
- The document `warehouse` value is cleared before calculating.
- Because the calculation is asked for parent warehouse data, choosing source warehouses other than the receiving one makes the file list transfer rows and the remaining purchase rows.

**Porting notes**

- A request-level flag that suppresses the conversion factor refusal is switched on and not switched back off in this function.

**Evidence** [production_plan.py L1765–1794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1765-L1794) `download_raw_materials`; [production_plan.py L1851–1851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1851-L1851) `download_raw_materials`; [production_plan.py L2689–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2689-L2690) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_download_raw_materials_shows_uom_of_required_qty`

---

<a id="e-mfg-bom-plan-553"></a>

### E-MFG-BOM-PLAN-553 · Merging download rows for the same item and warehouse

`calculation` · trigger `report:download_raw_materials` · applies to Production Plan · confidence high

Rows of the calculated list with the same item and warehouse are merged into one line. The later row quantity is converted to stock units and then divided by the first row conversion factor (1 when missing), so it is added in the first row unit. The required quantity is rounded to the precision of the plan material `quantity`, and so is the sum of the per-BOM required quantities.

**Edge cases**

- All other columns of a merged line, including the stock figures and the unit, stay those of the first row.

**Formula**

merged quantity = first quantity + (later quantity * later factor) / first factor

**Evidence** [production_plan.py L1792–1827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1792-L1827) `download_raw_materials`; [production_plan.py L2261–2262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2261-L2262) `_stock_quantity`

**Tests cited** `TestProductionPlan.test_download_raw_materials_merges_transfer_and_purchase_in_one_uom`, `TestProductionPlan.test_download_without_for_warehouse_counts_transfer_stock_once`

---

<a id="e-mfg-bom-plan-554"></a>

### E-MFG-BOM-PLAN-554 · Other-warehouse stock lines in the download

`report` · trigger `report:download_raw_materials` · applies to Production Plan · confidence high

When the plan has no receiving warehouse (`for_warehouse`), each new item and warehouse line is followed by one line for every other warehouse of the company that has a stock record for the item, showing only warehouse, projected, on-hand, ordered, planned and reserved-for-production quantities.

**Edge cases**

- The stock is read through the internal helper, which ignores the user warehouse permissions.
- Merged duplicate rows do not repeat these lines.

**Evidence** [production_plan.py L1829–1849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1829-L1849) `download_raw_materials`

**Tests cited** `TestProductionPlan.test_download_raw_materials_puts_other_warehouse_qty_under_its_columns`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-555"></a>

### E-MFG-BOM-PLAN-555 · Raw materials from the flattened BOM

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan, Sales Order · confidence high

The flattened list of the BOM (BOM Explosion Item) is read, leaving out sub-assembly entries and cancelled lines, and by default also non-stock items unless they are included. Each item quantity is the sum of line `stock_qty` divided by the BOM quantity, multiplied by the planned quantity. It is grouped by item and stock unit and joined to the company item defaults, purchase unit, minimum order quantity, safety stock and default request type.

**Edge cases**

- A missing BOM quantity counts as 1.
- Source warehouse and description come from any one of the grouped lines.
- No process loss of lower-level BOMs is added by this query.

**Formula**

qty = sum(line.stock_qty / bom.quantity) * planned_qty

**Evidence** [production_plan.py L1854–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1854-L1895) `get_exploded_items`

---

<a id="e-mfg-bom-plan-556"></a>

### E-MFG-BOM-PLAN-556 · Conversion factor and de-duplication of flattened materials

`defaulting` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

For a flattened material without a conversion factor for its purchase unit, the factor is looked up from the item, its template or the global unit table. Materials are recorded by item code and an item already recorded is not overwritten or added to.

**Edge cases**

- If the same item appears under two stock units only the first is kept.

**Evidence** [production_plan.py L1897–1902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1897-L1902) `get_exploded_items`

---

<a id="e-mfg-bom-plan-557"></a>

### E-MFG-BOM-PLAN-557 · Process loss percentage a plan orders for

`calculation` · trigger `called-by:ProductionPlan.set_process_loss_percentage` · applies to Production Plan, BOM · confidence high

A plan allows for process loss only when `consider_process_loss` is set; otherwise the percentage is 0. When set, the percentage is the BOM `process_loss_percentage`, except that a value of 100 or more is treated as 0 (nothing can be made up for a total loss). A missing value counts as 0. On every validation of the plan each assembly row's `process_loss_percentage` is overwritten with this value.

**Settings**

- Production Plan `consider_process_loss` switches the allowance on.

**Evidence** [production_plan.py L1910–1914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1910-L1914) `get_plan_process_loss_percentage`; [production_plan.py L1905–1907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1905-L1907) `get_planned_process_loss_percentage`; [production_plan.py L1917–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1917-L1920) `get_planned_loss_percentage`; [production_plan.py L246–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L246-L248) `ProductionPlan.set_process_loss_percentage`

**Tests cited** `TestProductionPlan.test_plan_ignores_process_loss_unless_considered`

---

<a id="e-mfg-bom-plan-558"></a>

### E-MFG-BOM-PLAN-558 · Gross-up of a quantity for process loss

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan, Work Order · confidence high

To obtain a wanted good quantity, it is divided by one minus the loss percentage over 100, and then rounded up to a whole unit if the unit is whole-number only. When the loss percentage is zero (or 100 or more, or missing) the quantity is returned unchanged and is not rounded.

**Formula**

q = qty / (1 - loss/100), then whole-unit rounding

**Evidence** [production_plan.py L1923–1928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1923-L1928) `get_qty_before_process_loss`; [production_plan.py L1917–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1917-L1920) `get_planned_loss_percentage`

**Tests cited** `TestProductionPlan.test_raw_materials_cover_finished_good_process_loss`, `TestProductionPlan.test_raw_materials_cover_sub_assembly_process_loss`

---

<a id="e-mfg-bom-plan-559"></a>

### E-MFG-BOM-PLAN-559 · Rounding up to a whole manufacturing unit

`calculation` · trigger `called-by:get_qty_before_process_loss` · applies to Production Plan, Work Order · confidence high

If the unit is marked as whole-number only, the quantity is first rounded to the precision of the Work Order `qty` field, to remove calculation noise, and then rounded up to the next integer. For other units, or with no unit, the quantity is returned as it is.

**Evidence** [production_plan.py L1931–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1931-L1935) `round_up_to_whole_unit`

---

<a id="e-mfg-bom-plan-560"></a>

### E-MFG-BOM-PLAN-560 · Purchase unit conversion factor lookup

`calculation` · trigger `called-by:get_subitems, _merge_subitem, get_exploded_items, get_items_for_material_requests` · applies to Item · confidence high

The factor from a given unit to the item stock unit is taken from the item unit conversion table; if absent and the item is a variant, from the template table; if still absent, from the global unit conversion table. That global lookup returns 1 for identical units, else a direct factor, else the inverse of the reverse factor, else a factor derived through a shared unit, and otherwise nothing.

**Edge cases**

- Derived and inverse factors are rounded to the precision of the global factor `value`; table factors are used as stored.

**Evidence** [production_plan.py L1938–1948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1938-L1948) `get_uom_conversion_factor`; [item.py L1776–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1776-L1800) `get_uom_conv_factor`; [item.py L1819–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1819-L1839) `get_uom_conv_factor`; [production_plan.py L1897–1899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1897-L1899) `get_exploded_items`; [production_plan.py L2059–2060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2059-L2060) `_merge_subitem`; [production_plan.py L2647–2649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2647-L2649) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_purchase_uom_falls_back_to_uom_conversion_factor`, `TestProductionPlan.test_variant_inherits_purchase_uom_conversion_factor_of_template`

---

<a id="e-mfg-bom-plan-561"></a>

### E-MFG-BOM-PLAN-561 · Level-by-level BOM material query

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

When materials are gathered level by level, the lines of one BOM are read in line order, leaving out sub-assembly entries and cancelled lines. Stock items are read, plus non-stock items when included, and phantom lines in any case. Lines are grouped by item and do-not-explode flag, and each group quantity is the parent quantity times the sum of line `stock_qty` over BOM quantity times the planned quantity.

**Edge cases**

- A missing BOM quantity counts as 1 and an empty result as 0.
- The default planned quantity is 1.
- Lines of one item with the same do-not-explode flag form one group even when they name different child BOMs; only the greatest BOM name is kept, so the whole group quantity follows that BOM, and the other details come from any one of the lines.

**Formula**

qty = parent_qty * sum(line.stock_qty / bom.quantity) * planned_qty

**Evidence** [production_plan.py L1962–2012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1962-L2012) `get_subitems`

**Tests cited** `TestProductionPlan.test_production_plan_without_multi_level`

---

<a id="e-mfg-bom-plan-562"></a>

### E-MFG-BOM-PLAN-562 · Which lines of a level are dropped or exploded

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

Each line takes the child BOM named on it, else the item default BOM unless the line is marked do-not-explode. A line whose item and child BOM are marked as a sub-assembly to be requested by Material Request is dropped here. A line that matches a planned sub-assembly of type Subcontract is dropped when subcontracted items are excluded. A line is exploded when it is a phantom, or exploding is on and it has a child BOM, and in addition it is a planned sub-assembly or passes the item-type test, and its quantity is above 0. Otherwise it is itself a material.

**Edge cases**

- The planned sub-assembly match uses the BOM written on the line, so a line relying on the item default BOM does not match.

**Evidence** [production_plan.py L2014–2032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2014-L2032) `get_subitems`

**Tests cited** `TestProductionPlan.test_do_not_explode_line_of_a_planned_sub_assembly_is_requested`, `TestProductionPlan.test_exploded_branch_follows_the_bom_selected_on_the_line`, `TestProductionPlan.test_sub_assembly_rows_are_not_requested_as_raw_materials`

---

<a id="e-mfg-bom-plan-563"></a>

### E-MFG-BOM-PLAN-563 · Recursion into child BOMs and removal of phantoms

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

An exploded phantom line passes its quantity to its child BOM unchanged. Any other exploded line first grosses up the quantity for the child BOM process loss (when the plan considers it) before exploding. Phantom items are removed from the returned materials.

**Evidence** [production_plan.py L2033–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2033-L2051) `get_subitems`

**Tests cited** `TestProductionPlan.test_phantom_bom_explosion`, `TestProductionPlan.test_raw_materials_cover_sub_assembly_process_loss`

---

<a id="e-mfg-bom-plan-564"></a>

### E-MFG-BOM-PLAN-564 · Accumulating a repeated material line

`calculation` · trigger `called-by:get_subitems` · applies to Production Plan · confidence high

If a material item is already recorded, the new line quantity is added to it and all other details stay from the first occurrence. A new item without a purchase-unit conversion factor gets one looked up before being recorded.

**Evidence** [production_plan.py L2054–2061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2054-L2061) `_merge_subitem`

**Tests cited** `TestProductionPlan.test_do_not_explode_line_is_not_merged_with_an_exploded_line`

---

<a id="e-mfg-bom-plan-565"></a>

### E-MFG-BOM-PLAN-565 · Item-type test for exploding a material line

`calculation` · trigger `called-by:get_subitems` · applies to Production Plan · confidence high

A line qualifies for explosion when its default request type is Manufacture or Purchase and it is not subcontracted, or it is subcontracted and subcontracted items are included, or it is a phantom. Lines of other request types, or with none, are not exploded unless they are planned sub-assemblies.

**Evidence** [production_plan.py L2064–2069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2064-L2069) `_should_explode_subitem`

**Tests cited** `TestProductionPlan.test_do_not_explode_line_is_requested_without_subcontracted_items`

---

<a id="e-mfg-bom-plan-566"></a>

### E-MFG-BOM-PLAN-566 · Purchase unit used for a raw material request

`defaulting` · trigger `called-by:get_material_request_items` · applies to Production Plan, Item · confidence high

A purchase unit is applied only when the item default request type on the row is Purchase and the item has a `purchase_uom` that differs from its stock unit. Otherwise the request is in the stock unit.

**Evidence** [production_plan.py L2177–2184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2177-L2184) `get_mr_purchase_uom`

**Tests cited** `TestProductionPlan.test_transfer_type_raw_material_stays_in_stock_uom`, `TestProductionPlan.test_material_request_item_for_purchase_uom`

---

<a id="e-mfg-bom-plan-567"></a>

### E-MFG-BOM-PLAN-567 · Requested quantity and unit of a raw material row

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan, Sales Order · confidence high

The shortage in stock units is computed first. The conversion factor is looked up for the purchase unit: from the unit table of the item or of its template (same stock unit), the non-template entry first, otherwise from the global unit table, and it is 1 when no purchase unit applies or nothing is found. The factor read with the BOM material is not used. The minimum order quantity is taken only when `consider_minimum_order_qty` is set. When transfers from other warehouses will follow, the quantity is the shortage rounded up to a whole stock unit if needed, divided by the factor, with no minimum applied. Otherwise it is converted to the purchase unit, rounded up for a whole-number request unit, and switched back to stock units if it would give a fractional quantity of a whole-number stock unit.

**Evidence** [production_plan.py L2086–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2086-L2103) `get_material_request_items`; [production_plan.py L2129–2131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2129-L2131) `get_material_request_items`; [get_item_details.py L1884–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1884-L1915) `get_conversion_factor`

**Tests cited** `TestProductionPlan.test_whole_number_purchase_uom_is_rounded_after_conversion`, `TestProductionPlan.test_transfer_rounds_up_to_a_whole_stock_uom`

---

<a id="e-mfg-bom-plan-568"></a>

### E-MFG-BOM-PLAN-568 · Fields of a generated raw material row

`defaulting` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan, Sales Order · confidence high

The generated row holds item, name, quantity, factor, unit, stock unit, gross BOM quantity (`required_bom_qty`), safety stock, stock figures of the availability scope (0 when absent), minimum order quantity, default request type as `material_request_type`, Sales Order, description, and the parent item and BOM (`main_item_code`, `from_bom`). The warehouse is the receiving warehouse, else the BOM line source warehouse, else the item default warehouse, else the item group default for the company. A row is always returned, even when its quantity is zero.

**Evidence** [production_plan.py L2090–2090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2090-L2090) `get_material_request_items`; [production_plan.py L2104–2131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2104-L2131) `get_material_request_items`; [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`

**Tests cited** `TestProductionPlan.test_raw_materials_keep_their_own_default_warehouse`

---

<a id="e-mfg-bom-plan-569"></a>

### E-MFG-BOM-PLAN-569 · Shortage of a raw material after projected stock and safety stock

`calculation` · trigger `called-by:get_material_request_items` · applies to Production Plan, Sales Order · confidence high

Projected stock counts only when the plan is set to consider it (`ignore_existing_ordered_qty`); then it is the projected quantity of the shortage scope, not below 0. What is still available is that figure less what earlier rows of the same item and warehouse have already used. The shortage is the required quantity minus (available minus safety stock), not below 0, where safety stock counts only when included. The used amount then increases by the required quantity minus the shortage, so safety stock is added once across repeated rows.

**Settings**

- `ignore_existing_ordered_qty` (screen label: consider projected quantity): when on, projected stock is deducted.
- `include_safety_stock`: adds the item safety stock to the need.

**Edge cases**

- The used amount can become negative when safety stock is added, which raises availability for later rows and so avoids adding it twice.

**Formula**

available = P - consumed; shortage = max(0, qty - (available - safety)); consumed += qty - shortage

**Evidence** [production_plan.py L2374–2385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2374-L2385) `_required_qty_for_mr`

**Tests cited** `TestProductionPlan.test_safety_stock_added_once_for_repeated_raw_material`, `TestProductionPlan.test_safety_stock_added_once_with_negative_or_ignored_projected_qty`, `TestProductionPlan.test_projected_qty_cascading_across_multiple_sales_orders`

---

<a id="e-mfg-bom-plan-570"></a>

### E-MFG-BOM-PLAN-570 · Missing purchase unit conversion factor

`validation` · trigger `called-by:get_material_request_items` · applies to Item · confidence high

An empty purchase unit is filled with the stock unit on the row. If the two units differ and the row has no conversion factor, the calculation is refused unless quantities are being shown in stock units for the download.

**Refused when**

- The item has a purchase unit different from its stock unit and no conversion factor: the user is told the factor between the two units is missing for that item.

**Edge cases**

- This test applies to every row, whatever its request type.
- The factor tested is the one read with the material from the item's purchase unit table, not the factor that the request row later looks up.

**Evidence** [production_plan.py L2388–2400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2388-L2400) `_adjust_required_qty_for_uom`

**Tests cited** `TestProductionPlan.test_missing_purchase_uom_conversion_factor_throws`

---

<a id="e-mfg-bom-plan-571"></a>

### E-MFG-BOM-PLAN-571 · Rounding up raw material quantities in whole-number units

`calculation` · trigger `called-by:get_material_request_items` · applies to Production Plan · confidence high

For a unit marked whole-number only, the quantity is rounded to the precision of the plan material `quantity` and then rounded up to an integer. Otherwise it is unchanged.

**Evidence** [production_plan.py L2171–2174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2171-L2174) `round_up_whole_uom`

---

<a id="e-mfg-bom-plan-572"></a>

### E-MFG-BOM-PLAN-572 · Conversion to purchase unit that still meets a minimum

`calculation` · trigger `called-by:get_material_request_items` · applies to Production Plan · confidence high

A stock quantity is divided by the conversion factor and rounded to the precision of the plan material `quantity`. The minimum applied is the smaller of the minimum order quantity and the required quantity. If that minimum is not zero and the rounded figure converted back falls below it, the quantity is instead the exact minimum divided by the factor, rounded upwards at that precision.

**Formula**

m = min(minimum, required); q = round(required / factor); if m is not 0 and q * factor &lt; m &lt;= required then q = (m / factor rounded upwards at the precision)

**Evidence** [production_plan.py L2187–2198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2187-L2198) `_quantity_in_purchase_uom`

**Tests cited** `TestProductionPlan.test_min_order_qty_conversion_takes_grid_ceiling`, `TestProductionPlan.test_min_order_qty_keeps_small_shortages_in_purchase_uom`

---

<a id="e-mfg-bom-plan-573"></a>

### E-MFG-BOM-PLAN-573 · Applying minimum order quantities across the plan

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

After all rows are built, minimum order quantities are applied separately to each group of rows with the same item, warehouse, request type and supplier. Inside a group the Sales Orders are processed one by one, and the amount bought above need for one order is carried forward as surplus for the next.

**Conditions**

- `consider_minimum_order_qty` is set.

**Settings**

- `consider_minimum_order_qty` switches this on.

**Evidence** [production_plan.py L2201–2205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2201-L2205) `_apply_minimum_order_qty`; [production_plan.py L2753–2754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2753-L2754) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_minimum_order_qty_surplus_carries_across_sales_orders`, `TestProductionPlan.test_minimum_order_qty_disabled_for_repeated_raw_material`

---

<a id="e-mfg-bom-plan-574"></a>

### E-MFG-BOM-PLAN-574 · Rows eligible for minimum order treatment

`data-model` · trigger `called-by:_apply_minimum_order_qty` · applies to Production Plan · confidence high

Only rows of request type Purchase or Subcontracting with a quantity above 0 take part. Transfers and all other types are left alone.

**Evidence** [production_plan.py L2208–2222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2208-L2222) `_purchase_rows_by_item`

**Tests cited** `TestProductionPlan.test_minimum_order_qty_does_not_transfer_surplus_stock`, `TestProductionPlan.test_minimum_order_qty_respects_purchase_groups_and_sales_orders`

---

<a id="e-mfg-bom-plan-575"></a>

### E-MFG-BOM-PLAN-575 · Order in which Sales Orders share minimum-order surplus

`calculation` · trigger `called-by:_apply_minimum_order_qty` · applies to Production Plan · confidence high

Rows of a group are bucketed by Sales Order, with no Sales Order treated as an empty name, and the buckets are processed in name order so that the result does not depend on query order.

**Evidence** [production_plan.py L2225–2230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2225-L2230) `_rows_by_sales_order`

**Tests cited** `TestProductionPlan.test_minimum_order_qty_allocation_uses_sales_order_name`, `TestProductionPlan.test_minimum_order_qty_groups_rows_without_sales_order`

---

<a id="e-mfg-bom-plan-576"></a>

### E-MFG-BOM-PLAN-576 · Minimum order quantity for one Sales Order

`calculation` · trigger `called-by:_apply_minimum_order_qty` · applies to Production Plan · confidence high

The order demand is the stock quantity of its rows. The surplus of earlier orders first reduces its rows. If what remains is above 0 but below the highest minimum order quantity among the rows, the first row with a positive quantity is raised by the difference. The new surplus is the old surplus plus what is now bought minus the original demand.

**Edge cases**

- An order fully covered by surplus buys nothing.
- Surplus includes over-purchase caused by unit rounding.

**Formula**

new surplus = old surplus + purchased - demand

**Evidence** [production_plan.py L2233–2249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2233-L2249) `_apply_minimum_order_qty_to_order`

**Tests cited** `TestProductionPlan.test_minimum_order_qty_surplus_covers_later_rows`, `TestProductionPlan.test_minimum_order_qty_surplus_includes_rounding`, `TestProductionPlan.test_minimum_order_qty_shortfall_uses_stock_uom`

---

<a id="e-mfg-bom-plan-577"></a>

### E-MFG-BOM-PLAN-577 · Covering rows from earlier surplus

`calculation` · trigger `called-by:_apply_minimum_order_qty_to_order` · applies to Production Plan · confidence high

Rows are reduced in order by as much of the remaining surplus as each needs, in stock units, stopping as soon as nothing more can be covered.

**Edge cases**

- A row with zero quantity ends the pass, so rows after it are not reduced.

**Evidence** [production_plan.py L2252–2258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2252-L2258) `_cover_from_surplus`

**Tests cited** `TestProductionPlan.test_minimum_order_qty_does_not_purchase_when_stock_covers_demand`

---

<a id="e-mfg-bom-plan-578"></a>

### E-MFG-BOM-PLAN-578 · Stock equivalent of a request row

`calculation` · trigger `called-by:_apply_minimum_order_qty_to_order` · applies to Production Plan · confidence high

A row quantity in stock units is its `quantity` times `conversion_factor`, the factor counting as 1 when missing or zero.

**Evidence** [production_plan.py L2261–2262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2261-L2262) `_stock_quantity`

---

<a id="e-mfg-bom-plan-579"></a>

### E-MFG-BOM-PLAN-579 · Writing a stock quantity back to a request row

`calculation` · trigger `called-by:_apply_minimum_order_qty_to_order` · applies to Production Plan · confidence high

A target stock quantity is converted into the row unit, using that same target as the minimum so the converted value does not fall short of it. It is rounded up to an integer for a whole-number row unit, and then checked so that the stock unit quantity stays whole.

**Evidence** [production_plan.py L2265–2271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2265-L2271) `_set_stock_quantity`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-580"></a>

### E-MFG-BOM-PLAN-580 · Falling back to stock units to keep whole quantities

`calculation` · trigger `called-by:get_material_request_items` · applies to Production Plan · confidence high

When the stock unit is whole-number only and the row quantity times its factor, rounded to the precision of the Material Request Item `stock_qty`, is not an integer, the row is changed to the stock unit: factor 1 and quantity equal to the intended stock quantity rounded up.

**Evidence** [production_plan.py L2274–2286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2274-L2286) `_keep_stock_qty_whole`

**Tests cited** `TestProductionPlan.test_purchase_uom_without_a_whole_stock_qty_is_requested_in_stock_uom`

---

<a id="e-mfg-bom-plan-581"></a>

### E-MFG-BOM-PLAN-581 · Fetching open Sales Orders for planning

`automation` · trigger `called-by:ProductionPlan.get_open_sales_orders` · applies to Production Plan, Sales Order · confidence high

Open Sales Orders are those of the plan company that are submitted, are not Stopped or Closed, and have a line whose `stock_qty`, less the counted reserved quantity, exceeds its `production_plan_qty` and whose delivered quantity is below its ordered quantity. The line item must have an active BOM (its own or its template), or the order must carry a packed component under that line item with an active BOM. Each order is returned once with its name, date, customer and `base_grand_total`, with no ordering and no limit.

**Edge cases**

- No user-permission restriction is applied by this query.
- Fully delivered lines are not offered.
- The Work Order quantity of a line is not tested here, so a listed order can yield no rows when items are fetched.

**Evidence** [production_plan.py L2289–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2289-L2326) `get_sales_orders`; [production_plan.py L2350–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2350-L2356) `get_sales_orders`; [production_plan.py L304–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L304-L305) `ProductionPlan.get_open_sales_orders`; [sales_order.py L2240–2242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2240-L2242) `make_production_plan`

**Tests cited** `TestProductionPlan.test_get_sales_orders_skips_orders_without_a_bom_item`, `TestProductionPlan.test_fully_delivered_sales_orders_are_not_planned`, `TestProductionPlan.test_get_sales_order_with_variant`

---

<a id="e-mfg-bom-plan-582"></a>

### E-MFG-BOM-PLAN-582 · Filters on open Sales Orders

`automation` · trigger `called-by:ProductionPlan.get_open_sales_orders` · applies to Production Plan, Sales Order · confidence high

Each filter applies only when filled in: order date from `from_date` to `to_date` inclusive, line delivery date from `from_delivery_date` to `to_delivery_date` inclusive, exact `customer`, exact `project`, and `sales_order_status` matched against the order status. An `item_code` filter applies only when that item exists; it restricts the lines to the item and narrows the own-BOM test to the condition from `get_bom_item_condition`, or else to BOMs of the line item.

**Edge cases**

- The packed component test is not narrowed by the item filter.

**Evidence** [production_plan.py L2328–2348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2328-L2348) `get_sales_orders`

---

<a id="e-mfg-bom-plan-583"></a>

### E-MFG-BOM-PLAN-583 · BOM test for an ordered item or its template

`data-model` · trigger `called-by:get_sales_orders` · applies to Sales Order, BOM · confidence high

A Sales Order line item can be manufactured when an active BOM exists for the item itself or for the template it is a variant of. Only the active flag is tested.

**Evidence** [production_plan.py L2359–2371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2359-L2371) `get_item_or_template_bom_query`; [production_plan.py L444–444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L444-L444) `ProductionPlan.get_so_items`

---

<a id="e-mfg-bom-plan-584"></a>

### E-MFG-BOM-PLAN-584 · Stock figures per warehouse for planning

`report` · trigger `called-by:get_bin_details` · applies to Production Plan, Bin · confidence high

Stock records (Bin) of one item are summed per warehouse: projected, actual, ordered, reserved for production and planned quantities, missing sums being 0. Only warehouses of the given company count. Unless all warehouses are requested, the scope is the given warehouse, else the row source warehouse, else the row default warehouse, and includes that warehouse and everything below it in the tree. With none of these, all company warehouses are returned.

**Edge cases**

- Warehouses without a stock record for the item produce no row.
- The row may arrive as a JSON string and is parsed.
- Permission restrictions on warehouses apply only when the caller asks for them.

**Evidence** [production_plan.py L2409–2442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2409-L2442) `_get_bin_details`

**Tests cited** `TestProductionPlan.test_group_raw_material_warehouse_aggregates_child_stock`

---

<a id="e-mfg-bom-plan-585"></a>

### E-MFG-BOM-PLAN-585 · Callable stock-detail lookups

`permission` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.get_pooled_bin_details` · applies to Production Plan, Bin · confidence high

Two callable lookups require read permission on Production Plan and apply the user permissions to the warehouses. `get_bin_details` returns one line per warehouse. `get_pooled_bin_details` adds those lines into a single set of figures for the given warehouse and its children.

**Refused when**

- The caller lacks read permission on Production Plan (either lookup): the call is refused.

**Evidence** [production_plan.py L2404–2406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2404-L2406) `get_bin_details`; [production_plan.py L2446–2448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2446-L2448) `get_pooled_bin_details`

**Tests cited** `TestProductionPlan.test_pooled_bin_details_sum_group_warehouse_children`

---

<a id="e-mfg-bom-plan-587"></a>

### E-MFG-BOM-PLAN-587 · Summing stock figures over warehouses

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan, Bin · confidence high

Stock lines are added field by field (projected, actual, ordered, reserved for production, planned), missing values counting as 0; with no lines every figure is 0.

**Evidence** [production_plan.py L2785–2797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2785-L2797) `_aggregate_bin_details`

---

<a id="e-mfg-bom-plan-588"></a>

### E-MFG-BOM-PLAN-588 · Fetching Sales Order header details for planning

`permission` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.get_so_details` · applies to Production Plan, Sales Order · confidence high

When a planner picks a Sales Order on the form, the date, customer and `grand_total` of that submitted order are returned. It requires Production Plan permission and that the user record restrictions allow that Sales Order; no Sales Order role is needed. A draft or cancelled order yields nothing.

**Refused when**

- The user lacks Production Plan permission or is restricted from that Sales Order: the call is refused.

**Edge cases**

- This returns `grand_total` in the order currency, whereas the bulk fetch of open orders fills the same column from the company-currency total.

**Evidence** [production_plan.py L2452–2462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2452-L2462) `get_so_details`; [__init__.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L237) `require_user_permission`; [production_plan.js L682–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L682-L704) `<module>`

---

<a id="e-mfg-bom-plan-589"></a>

### E-MFG-BOM-PLAN-589 · Expanding selected warehouses

`defaulting` · trigger `called-by:get_items_for_material_requests` · applies to Warehouse · confidence high

The warehouses chosen for material transfer (a list or JSON text) are expanded: a warehouse with descendants is replaced by all its descendants, and one without is kept as is.

**Edge cases**

- The group itself is not included, while intermediate groups among its descendants are.

**Evidence** [production_plan.py L2465–2478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2465-L2478) `get_warehouse_list`

**Tests cited** `TestProductionPlan.test_get_warehouse_list_group`, `TestProductionPlan.test_get_warehouse_list_single`

---

<a id="e-mfg-bom-plan-590"></a>

### E-MFG-BOM-PLAN-590 · Scoping a raw material request from the caller

`permission` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

Because the plan data is supplied by the caller, two checks run. If its name is that of an existing plan, the user must have permission on that plan. In every item row of `po_items`, `items` and `sub_assembly_items` that is a key-value row, the values `item_code`, `warehouse`, `bom_no`, `sales_order`, `uom` and `purchase_uom` must be text or empty, so they cannot act as query filters.

**Refused when**

- One of the listed row values is neither text nor empty: a permission error says that field is invalid.

**Edge cases**

- An unsaved plan with a temporary name is not permission-checked per record.
- Rows that are not key-value objects are not inspected.
- The raw material rows and the warehouse fields of the plan header are not covered by this type check.

**Evidence** [production_plan.py L2481–2497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2481-L2497) `_authorize_mr_request`; [production_plan.py L2500–2504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2500-L2504) `_iter_mr_rows`

---

<a id="e-mfg-bom-plan-591"></a>

### E-MFG-BOM-PLAN-591 · Entry and input guards of the raw material calculation

`permission` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.get_items_for_material_requests` · applies to Production Plan, Sales Order · confidence high

The calculation needs read permission on Production Plan and works on the supplied data without saving. A raw material group warehouse requires a receiving warehouse (`for_warehouse`). The material table is emptied, and the finished goods are taken from `po_items`, or from `items` when that is empty. Sub-assembly rows of type Material Request are appended as extra demand lines with their quantity as `required_qty`. At least one demand line must name an item. When the plan names an existing Production Plan, read permission on that plan is also required, and any non text value in the item, warehouse, BOM, sales order or unit fields of the supplied rows is refused. The sub-assembly lines are appended before the emptiness test, so an empty finished-good list that is present passes the test on the appended rows alone.

**Refused when**

- No demand line has an item: the user is told that items to manufacture are required to pull raw materials.
- A raw material group warehouse is set without a receiving warehouse: the user is told For Warehouse is required.
- The caller lacks read permission on the named plan: a permission error is raised.
- A row value that must be text is not: a permission error names the field.

**Edge cases**

- The form replaces its material table with the returned rows; nothing is saved by the calculation.
- If the data carries neither `po_items` nor `items` while a sub-assembly row of type Material Request exists, the call fails with a programming error instead of the refusal message.

**Evidence** [production_plan.py L2507–2546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2507-L2546) `get_items_for_material_requests`; [sales_order.py L2292–2292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2292-L2292) `make_raw_material_request`; [production_plan.js L520–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L520-L546) `<module>`; [production_plan.py L2481–2497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2481-L2497) `_authorize_mr_request`; [production_plan.py L2774–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2774-L2782) `_validate_group_warehouse_target`

**Tests cited** `TestProductionPlan.test_requested_sub_assembly_gets_item_default_warehouse`

---

<a id="e-mfg-bom-plan-592"></a>

### E-MFG-BOM-PLAN-592 · Receiving warehouse required with a group warehouse

`validation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

If `raw_material_group_warehouse` is set, `for_warehouse` must also be set, because the group only widens where availability is looked up and materials still need a real receiving warehouse.

**Refused when**

- The group warehouse is set without a receiving warehouse: the user is told For Warehouse is required.

**Evidence** [production_plan.py L2774–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2774-L2782) `_validate_group_warehouse_target`

**Tests cited** `TestProductionPlan.test_for_warehouse_required_with_group_when_getting_raw_materials`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-593"></a>

### E-MFG-BOM-PLAN-593 · Source warehouses considered for transfer

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

When warehouses are passed, they are expanded to their descendants, duplicates are removed, and the receiving warehouse (`for_warehouse`) is removed from the list.

**Edge cases**

- If nothing is left, no transfers are planned.
- Removing duplicates does not keep the order of selection.

**Evidence** [production_plan.py L2517–2521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2517-L2521) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_no_transfer_from_receiving_warehouse_to_itself`

---

<a id="e-mfg-bom-plan-594"></a>

### E-MFG-BOM-PLAN-594 · Sub-assembly quantities used to net their materials

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence medium

When netting is on (`skip_available_sub_assembly_item`) and sub-assembly rows exist, each row not of type Material Request has its quantity grossed up for its own `process_loss_percentage`. These are summed per item, BOM and manufacturing type, and then keyed by item and BOM only. If the same item and BOM appear under two manufacturing types, one total replaces the other instead of being added.

**Evidence** [production_plan.py L2555–2566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2555-L2566) `get_items_for_material_requests`

---

<a id="e-mfg-bom-plan-595"></a>

### E-MFG-BOM-PLAN-595 · Linking sub-assembly decisions to finished-good rows

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

For each finished-good row the calculation collects the item and BOM pairs of its sub-assemblies: those to be requested by Material Request, and the manufacturing type of the others. With `combine_sub_items` every row gets the union over all rows. Rows are matched by name or `temporary_name`, duplicated temporary names being made unique first. A row with `include_exploded_items` unset is given it when sub-assembly rows exist.

**Evidence** [production_plan.py L2568–2581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2568-L2581) `get_items_for_material_requests`; [production_plan.py L2148–2158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2148-L2158) `_get_sub_assemblies_by_plan_row`

**Tests cited** `TestProductionPlan.test_sub_assembly_bought_for_one_row_is_still_made_for_another`, `TestProductionPlan.test_combined_bought_sub_assembly_skips_components_for_every_finished_good`, `TestProductionPlan.test_requested_sub_assembly_components_are_not_requested`

---

<a id="e-mfg-bom-plan-596"></a>

### E-MFG-BOM-PLAN-596 · Unique temporary names for copied rows

`data-model` · trigger `called-by:ProductionPlan._rename_temporary_references` · applies to Production Plan · confidence high

A finished-good row whose `temporary_name` equals that of an earlier row, as happens when a row is copied, gets a new random name of length 10. Sub-assemblies linked to that name therefore stay with the first row.

**Evidence** [production_plan.py L2161–2168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2161-L2168) `reset_shared_temporary_names`; [production_plan.py L293–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L293-L293) `ProductionPlan._rename_temporary_references`; [production_plan.py L2572–2572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2572-L2572) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_sub_assemblies_stay_with_row_copied_before_save`

---

<a id="e-mfg-bom-plan-597"></a>

### E-MFG-BOM-PLAN-597 · Planned quantity and options per demand line

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

The quantity of a line is its `required_qty`, else its `planned_qty`; a BOM line without `required_qty` is grossed up for BOM process loss when the plan considers it. A line that carries `ignore_existing_ordered_qty` turns that option on for itself and all later lines and for the final netting. A line with `required_qty` explodes its `bom` value, always includes non-stock items and includes subcontracted items exactly when exploded items are included. Other lines explode `bom_no` using the plan `include_subcontracted_items` and `include_non_stock_items`.

**Refused when**

- A line with a BOM has no planned or required quantity: the user is told, with the row number, to enter the planned quantity.

**Edge cases**

- A line that has `required_qty` but only `bom_no` and no `bom` is exploded from no BOM and contributes nothing.

**Evidence** [production_plan.py L2583–2601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2583-L2601) `get_items_for_material_requests`

---

<a id="e-mfg-bom-plan-598"></a>

### E-MFG-BOM-PLAN-598 · Choosing how a BOM line is exploded

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

With exploded items included, netting on and sub-assembly rows present, materials come level by level from the planned sub-assemblies, sharing one record of sub-assemblies already exploded across all lines. Otherwise, with exploded items and subcontracted items both included and no sub-assembly requested by Material Request for the line, the flattened BOM is used. In every other case the BOM is walked level by level.

**Conditions**

- The line has a BOM to explode.

**Settings**

- `include_exploded_items`, `skip_available_sub_assembly_item`, `include_subcontracted_items` choose the method.

**Evidence** [production_plan.py L2603–2643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2603-L2643) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_production_plan_with_multi_level_bom`, `TestProductionPlan.test_sub_assembly_and_their_raw_materials_exists`, `TestProductionPlan.test_exploded_row_keeps_sub_assemblies_it_does_not_explode`

---

<a id="e-mfg-bom-plan-599"></a>

### E-MFG-BOM-PLAN-599 · Demand line without a BOM

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan, Sales Order · confidence high

A line with an item but no BOM requests the item itself. Data come from the item with the company default row laid over it. The purchase unit is `purchase_uom` or else the stock unit, the factor is looked up only when a purchase unit is defined (else 1), and the quantity is the line quantity, or 1 when that is empty or zero.

**Edge cases**

- A sub-assembly row for Material Request whose quantity was netted to zero is still requested as 1.
- The item path does not apply the plan's choice about non-stock items, so a line without a BOM is requested even when its item is not a stock item.

**Evidence** [production_plan.py L2644–2667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2644-L2667) `get_items_for_material_requests`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`; [production_plan.py L2597–2598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2597-L2598) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_material_request_for_sub_assembly_items`

---

<a id="e-mfg-bom-plan-600"></a>

### E-MFG-BOM-PLAN-600 · Grouping materials by Sales Order

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan, Sales Order · confidence high

Materials of each line are grouped under the line Sales Order, or under one empty group when `combine_items` is set. Each quantity is rounded to the precision of the plan material `quantity`, and a material already in the group has the new quantity added to it, other details staying from the first occurrence.

**Evidence** [production_plan.py L2669–2681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2669-L2681) `get_items_for_material_requests`

---

<a id="e-mfg-bom-plan-601"></a>

### E-MFG-BOM-PLAN-601 · Availability and receiving warehouses per material

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan, Sales Order · confidence high

The receiving warehouse is `for_warehouse` and the lookup scope is `raw_material_group_warehouse` or else the receiving warehouse; when empty, each falls back to the material source warehouse, else its default warehouse. Stock of the scope and its children is summed and shown on the row. Only materials with a quantity above 0 produce rows, and consumption of projected stock is tracked across all of them per item and shortage warehouse.

**Edge cases**

- With no warehouse at all, stock of all company warehouses is summed.
- This stock read ignores the user warehouse permissions.

**Evidence** [production_plan.py L2683–2702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2683-L2702) `get_items_for_material_requests`; [production_plan.py L2720–2736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2720-L2736) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_group_raw_material_warehouse_aggregates_child_stock`, `TestProductionPlan.test_safety_stock_is_separate_for_each_item_and_warehouse`

---

<a id="e-mfg-bom-plan-602"></a>

### E-MFG-BOM-PLAN-602 · Stock counted toward the shortage when transferring

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

Transfers are planned when warehouses remain and either projected stock is considered or the caller asks for parent warehouse data (the download). In that case, if the scope differs from the receiving warehouse, only the receiving warehouse stock reduces the shortage, since the rest of the scope is offered as transfers. If there is no scope warehouse, the selected source warehouses are left out of the shortage, except the item group default warehouse.

**Evidence** [production_plan.py L2689–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2689-L2690) `get_items_for_material_requests`; [production_plan.py L2702–2718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2702-L2718) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_group_transfer_buys_shortage_of_for_warehouse`, `TestProductionPlan.test_selected_item_group_warehouse_counts_as_available`, `TestProductionPlan.test_transfer_counts_stock_of_selected_default_warehouse`

---

<a id="e-mfg-bom-plan-603"></a>

### E-MFG-BOM-PLAN-603 · Splitting shortages into transfers and requests

`automation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

When transfers are planned, available source locations are found once per item for the total need of all its rows, and each row is then split against that shared list, so the same stock is not offered twice. The split rows replace the originals.

**Conditions**

- Transfer planning applies.

**Evidence** [production_plan.py L2738–2751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2738-L2751) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_transfer_batches_share_stock_across_requirements`, `TestProductionPlan.test_transfer_shared_stock_uses_stock_uom`

---

<a id="e-mfg-bom-plan-604"></a>

### E-MFG-BOM-PLAN-604 · Result and notice of the raw material calculation

`automation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

When no material rows result, a note says that stock is sufficient for the receiving warehouse, so no Material Request is needed, and that the projected quantity option can be enabled to proceed. The rows are returned in every case.

**Edge cases**

- Without transfers, a material fully covered by stock still produces a row with zero quantity, so the note does not appear for it.

**Evidence** [production_plan.py L2756–2771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2756-L2771) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_plan_with_all_raw_materials_in_stock_is_not_material_requested`

---

<a id="e-mfg-bom-plan-605"></a>

### E-MFG-BOM-PLAN-605 · Purchase remainder after transfers

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

The row quantity is turned back into stock units by multiplying by its factor when a factor exists and the row `purchase_uom` differs from the stock unit. After transfers, a remainder above zero at the precision of the material quantity becomes a request row of the original type and unit. It is converted to the request unit (honouring the minimum order quantity only if that option is on), rounded up for whole-number units, and kept whole in stock units. A fully transferred row yields no request row.

**Edge cases**

- The generated rows carry no `purchase_uom` key, so the multiplication happens for every row with a factor.
- Without supplied locations they are looked up for this single row.

**Evidence** [production_plan.py L2800–2825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2800-L2825) `get_materials_from_other_locations`

**Tests cited** `TestProductionPlan.test_transfer_is_taken_off_the_shortage_before_rounding_to_purchase_uom`, `TestProductionPlan.test_transfer_and_purchase_mrp_for_purchase_uom`, `TestProductionPlan.test_min_order_qty_grid_ceiling_from_other_locations`, `TestProductionPlan.test_remaining_purchase_qty_rounded_to_precision`

---

<a id="e-mfg-bom-plan-606"></a>

### E-MFG-BOM-PLAN-606 · Sharing the gross BOM quantity over split rows

`calculation` · trigger `called-by:get_materials_from_other_locations` · applies to Production Plan · confidence high

So that reservations count the need once, the original `required_bom_qty` is spread over the rows a material was split into: every row but the last takes the smaller of its quantity and what is left, rounded to the precision of `required_bom_qty`, and the last takes the rest.

**Edge cases**

- With no resulting rows nothing is done.
- The last row can exceed its own quantity.

**Open questions**

- A purchase row quantity is in the request unit while the BOM quantity is in stock units; the cap compares them directly.

**Evidence** [production_plan.py L2828–2838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2828-L2838) `_split_required_bom_qty`

**Tests cited** `TestProductionPlan.test_reserved_qty_for_production_plan_with_split_raw_material`

---

<a id="e-mfg-bom-plan-607"></a>

### E-MFG-BOM-PLAN-607 · Finding stock locations for transfer

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Bin, Warehouse · confidence high

The need per item is the sum over its rows of quantity times factor, negative values counting as 0. Items with a positive need are looked up in the selected warehouses, keeping all locations; items without need get an empty list. For items without serial or batch tracking, locations are stock records with positive actual quantity, in record creation order, excluding rejected warehouses.

**Edge cases**

- Serial and batch items are located by separate serial and batch lookups.
- No shortage warning is raised by the lookup.

**Evidence** [production_plan.py L2841–2858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2841-L2858) `_get_transfer_locations`; [pick_list.py L1485–1536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1485-L1536) `get_available_item_locations`; [pick_list.py L1780–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1780-L1800) `get_available_item_locations_for_other_item`

**Tests cited** `TestProductionPlan.test_receiving_warehouse_does_not_crowd_out_transfer_stock`

---

<a id="e-mfg-bom-plan-608"></a>

### E-MFG-BOM-PLAN-608 · Allocating transfers from source locations

`calculation` · trigger `called-by:get_materials_from_other_locations` · applies to Production Plan · confidence high

Locations are used in order until the need is zero at the material quantity precision. The receiving warehouse of the row is never a source. From each location the smaller of need and location quantity is taken, rounded to that precision, and removed from the location for later rows. Amounts from the same warehouse are combined into one Material Transfer row with that `from_warehouse`, in the stock unit with factor 1.

**Edge cases**

- Zero or negative takes are skipped.
- The unmet need is returned for purchase.

**Evidence** [production_plan.py L2861–2896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2861-L2896) `_transfer_from_locations`

**Tests cited** `TestProductionPlan.test_transfer_batches_keep_source_warehouses_and_requirements_separate`, `TestProductionPlan.test_transfer_shared_stock_rounds_away_float_residue`, `TestProductionPlan.test_material_request_qty_purchase_and_material_transfer`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-bom-plan-609"></a>

### E-MFG-BOM-PLAN-609 · Defaults when an item is picked in the finished goods table

`defaulting` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.get_item_data` · applies to Production Plan Item · confidence high

Choosing an item in a finished-good row fills its BOM, stock unit and description. The user needs read permission on the item. The BOM is the default submitted BOM of the item, else the default BOM of its template. When there is none the lookup fails with a message. A disabled or end-of-life item returns empty values.

**Refused when**

- No default BOM exists for the item or its template: the user is told the default BOM was not found.
- The user may not read the item: the call is refused.

**Evidence** [production_plan.py L2900–2907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2900-L2907) `get_item_data`; [work_order.py L3526–3572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3526-L3572) `get_item_details`; [production_plan.js L620–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L620-L640) `<module>`

---

<a id="e-mfg-bom-plan-610"></a>

### E-MFG-BOM-PLAN-610 · Company default warehouses on finished-good Work Orders

`defaulting` · trigger `called-by:ProductionPlan.make_work_order_for_finished_goods` · applies to Production Plan, Work Order · confidence high

Work Order data of a finished good takes the company default for each of the work-in-progress, finished-goods and scrap warehouses only where the data has no value yet. The finished-good row warehouse, which is already in the data as `fg_warehouse`, therefore wins.

**Evidence** [production_plan.py L2986–2989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2986-L2989) `set_default_warehouses`; [production_plan.py L1069–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1069-L1069) `ProductionPlan.make_work_order_for_finished_goods`; [production_plan.py L1013–1013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1013-L1013) `ProductionPlan.get_production_items`

---

<a id="e-mfg-bom-plan-611"></a>

### E-MFG-BOM-PLAN-611 · Stock reserved by open Production Plans

`calculation` · trigger `called-by:Bin.update_reserved_qty_for_production_plan` · applies to Production Plan, Bin · confidence high

The quantity of an item reserved by plans in a warehouse is the sum, over every open plan that needs the item in any warehouse, of that plan remaining need in the warehouse after its Work Orders. When no open plan needs the item at all the result is no value, which differs from zero.

**Evidence** [production_plan.py L2992–3004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2992-L3004) `get_reserved_qty_for_production_plan`; [production_plan.py L3022–3025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3022-L3025) `_get_plan_reservations`

**Tests cited** `TestProductionPlan.test_reserved_qty_for_production_plan_for_material_requests`, `TestProductionPlan.test_plan_reservation_ignores_work_orders_of_other_plans`

---

<a id="e-mfg-bom-plan-612"></a>

### E-MFG-BOM-PLAN-612 · Offsetting a plan reservation with its Work Orders

`calculation` · trigger `called-by:get_reserved_qty_for_production_plan` · applies to Production Plan, Work Order · confidence high

Within one plan, each warehouse need is first reduced by Work Order requirements from the same warehouse, not below zero. Work Order requirements that found no need in their own warehouse, limited to the total still remaining, are then deducted from the remaining warehouses in proportion to what each still needs.

**Edge cases**

- A plan with nothing remaining contributes 0.

**Formula**

remaining(w) = max(plan(w) - work order(w), 0); unmatched = min(sum of work order - (sum of plan - sum of remaining), sum of remaining); result(w) = remaining(w) - remaining(w) * unmatched / sum of remaining

**Evidence** [production_plan.py L3007–3019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3007-L3019) `_get_remaining_reserved_qty`

**Tests cited** `TestProductionPlan.test_plan_reservation_offsets_work_order_in_another_warehouse`, `TestProductionPlan.test_plan_reservation_offsets_are_distributed_across_warehouses`

---

<a id="e-mfg-bom-plan-613"></a>

### E-MFG-BOM-PLAN-613 · What an open plan needs: materials and sub-assemblies

`calculation` · trigger `called-by:get_reserved_qty_for_production_plan` · applies to Production Plan, Bin · confidence high

The need of a plan per warehouse combines two sources for the item: the `required_bom_qty` of material rows by row warehouse, and the `required_qty` of In House sub-assembly rows producing the item, by `fg_warehouse`. Only submitted plans that are not Completed or Closed count. Missing values count as 0.

**Evidence** [production_plan.py L3028–3042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3028-L3042) `_get_material_request_plan_query`; [production_plan.py L3045–3063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3045-L3063) `_get_sub_assembly_plan_query`; [production_plan.py L3066–3067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3066-L3067) `_is_open_plan`; [production_plan.py L3093–3098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3093-L3098) `_group_by_plan_and_warehouse`

**Tests cited** `TestProductionPlan.test_plan_reservation_released_when_plan_completes`

---

<a id="e-mfg-bom-plan-614"></a>

### E-MFG-BOM-PLAN-614 · Work Order requirements that release a plan reservation

`calculation` · trigger `called-by:get_reserved_qty_for_production_plan` · applies to Work Order, Bin · confidence high

The offsetting quantities are the `required_qty` of Work Order materials for the item in submitted Work Orders of those plans, grouped by plan and source warehouse. Materials without a source warehouse are ignored.

**Edge cases**

- The Work Order status is not filtered, so stopped, closed and completed submitted Work Orders still release the reservation.

**Evidence** [production_plan.py L3070–3090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3070-L3090) `_get_work_order_reservations`

**Tests cited** `TestProductionPlan.test_plan_reservation_kept_for_work_order_without_source_warehouse`

---

<a id="e-mfg-bom-plan-615"></a>

### E-MFG-BOM-PLAN-615 · Writing the plan reservation to the stock record

`posting` · trigger `called-by:ProductionPlan.update_bin_qty` · applies to Bin · confidence high

The computed figure is stored on the Bin as `reserved_qty_for_production_plan` and projected quantity is recalculated, which subtracts it. Nothing is written when no open plan needs the item and the Bin figure is already zero; a missing result otherwise stores 0.

**Edge cases**

- A deprecated callable alias for sub-assemblies returns the same figure.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | none | none | item quantity reserved by open plans; reduces projected quantity, no value posting | recomputed when the plan is cancelled, closed or completed |

**Evidence** [bin.py L119–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L119-L137) `Bin.update_reserved_qty_for_production_plan`; [bin.py L101–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L101-L110) `Bin.set_projected_qty`; [production_plan.py L921–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L921-L925) `ProductionPlan.update_bin_qty`; [production_plan.py L3256–3257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3256-L3257) `get_reserved_qty_for_sub_assembly`

**Tests cited** `TestProductionPlan.test_reserved_qty_for_production_plan_for_work_order`

---

<a id="e-mfg-bom-plan-616"></a>

### E-MFG-BOM-PLAN-616 · List of open Production Plans

`data-model` · trigger `called-by:get_non_completed_production_plans` · applies to Production Plan · confidence high

An open plan is a submitted plan whose status is neither Completed nor Closed; a helper returns their distinct names.

**Edge cases**

- No caller of this helper was found in the searched sources.

**Evidence** [production_plan.py L3101–3109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3101-L3109) `get_non_completed_production_plans`

---

<a id="e-mfg-bom-plan-617"></a>

### E-MFG-BOM-PLAN-617 · Materials gathered through the planned sub-assemblies

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

The lines of one BOM are read to find the materials needed for a planned quantity. Only submitted lines not flagged `is_sub_assembly_item` are read, that is, lines whose item is not produced by an operation of that BOM ([E-MFG-BOM-PLAN-205](/kb/rules/e-mfg-bom-plan-2/#e-mfg-bom-plan-205)); of those, stock items are kept, non-stock items too when the caller includes them, and phantom lines always. Lines are summed per item and stock unit, and each sum of `stock_qty` divided by the BOM quantity is multiplied by the planned quantity. A line with its own BOM that is not a phantom is skipped entirely, neither bought nor exploded, when its item and BOM are not among the planned sub-assemblies. Otherwise a line with a BOM is exploded recursively: a phantom child with the line's computed quantity, and a sub-assembly child with the planned total of that sub-assembly.

**Conditions**

- The caller uses this route only for a demand row with a BOM and `include_exploded_items` set, when `skip_available_sub_assembly_item` is set and the plan has sub-assembly rows.

**Edge cases**

- Each result also carries the item name, description, source warehouse, minimum order quantity, safety stock, default material request type, purchase unit and its conversion factor, the company default warehouse of the item, and the BOM and its item that the line came from.
- No rounding is applied to the quantities.

**Porting notes**

- Lines are grouped only by item and stock unit, so when one BOM lists the same item twice with different `bom_no`, description, source warehouse or phantom flag, the database picks which value represents the group; a port should define this.

**Formula**

qty = sum(line.stock_qty / bom.quantity) * planned_qty

**Evidence** [production_plan.py L3127–3173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3127-L3173) `get_raw_materials_of_sub_assembly_items`; [production_plan.py L3178–3188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3178-L3188) `get_raw_materials_of_sub_assembly_items`; [production_plan.py L2605–2617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2605-L2617) `get_items_for_material_requests`

**Tests cited** `TestProductionPlan.test_sub_assembly_and_their_raw_materials_exists`, `TestProductionPlan.test_phantom_bom_explosion_across_multiple_po_items`

---

<a id="e-mfg-bom-plan-618"></a>

### E-MFG-BOM-PLAN-618 · One explosion per sub-assembly and accumulation of materials

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

While exploding through planned sub-assemblies, a non-phantom sub-assembly already exploded (same item and BOM) is not exploded again, so its planned total is counted once even when several finished-good rows use it. A raw material line that has a purchase unit but no conversion factor gets one looked up: from the item's own unit conversion table, else from its template item's table, else from the general unit conversion factors. Quantities are then added up by material item and the BOM the line came from; the first line seen for that pair supplies all its other attributes.

**Edge cases**

- Phantom lines are never recorded as exploded, so they are walked every time.

**Evidence** [production_plan.py L3175–3176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3175-L3176) `get_raw_materials_of_sub_assembly_items`; [production_plan.py L3189–3200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3189-L3200) `get_raw_materials_of_sub_assembly_items`; [production_plan.py L1938–1948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1938-L1948) `get_uom_conversion_factor`

**Tests cited** `TestProductionPlan.test_mr_qty_for_same_rm_with_different_sub_assemblies`, `TestProductionPlan.test_mr_qty_for_complex_bom`

---

<a id="e-mfg-bom-plan-619"></a>

### E-MFG-BOM-PLAN-619 · The Sales Order check on a plan uses a narrower query than the picker

`validation` · trigger `validate, api:run_doc_method Production Plan.validate_sales_orders` · applies to Production Plan, Sales Order · confidence high

The plan's Sales Order check ([E-MFG-BOM-PLAN-457](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-457)) calls the picker query ([E-MFG-BOM-PLAN-458](/kb/rules/e-mfg-bom-plan-4/#e-mfg-bom-plan-458)) with only the plan company and the order names. The plan's `item_code` filter, search text and paging are not passed, although the form's picker does pass the item. The query still applies the acting user's Sales Order record restrictions, so on save a listed order that this user may not see is treated as having nothing to produce and the plan is refused.

**Conditions**

- The plan has at least one row naming a Sales Order.

**Refused when**

- None of the listed Sales Orders is returned by the restricted query: the user is told no items are available in the order or orders.
- A particular listed Sales Order is not returned: the user is told no items are available in it for production.

**Edge cases**

- With no listed order the query runs without an order filter and its result is not used to refuse anything.

**Evidence** [production_plan.py L212–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L212-L235) `ProductionPlan.validate_sales_orders`; [production_plan.py L3226–3247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3226-L3247) `sales_order_query`; [production_plan.js L31–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L31-L40) `<module>`

---
