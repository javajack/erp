---
title: "E-MFG-BOM-PLAN: rules 601 to 653"
description: "Rule catalogue for Bills of material, production planning and scheduling, part 6 of 6."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 6 for [Bills of material, production planning and scheduling](/kb/manufacturing/e-mfg-bom-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

The submitted lines of a BOM, without sub-assembly entries, are read (stock items, non-stock items when included, and phantoms), summed per item and stock unit and multiplied by the planned quantity. A line with its own BOM that is not a phantom is skipped entirely when its item and BOM are not among the planned sub-assemblies. Otherwise a phantom child is exploded with the line quantity, and a sub-assembly child with the planned sub-assembly total, recursively.

**Formula**

qty = sum(line.stock_qty / bom.quantity) * planned_qty

**Evidence** [production_plan.py L3127–3173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3127-L3173) `get_raw_materials_of_sub_assembly_items`; [production_plan.py L3178–3188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3178-L3188) `get_raw_materials_of_sub_assembly_items`

**Tests cited** `TestProductionPlan.test_sub_assembly_and_their_raw_materials_exists`, `TestProductionPlan.test_phantom_bom_explosion_across_multiple_po_items`

---

<a id="e-mfg-bom-plan-618"></a>

### E-MFG-BOM-PLAN-618 · One explosion per sub-assembly and accumulation of materials

`calculation` · trigger `called-by:get_items_for_material_requests` · applies to Production Plan · confidence high

A sub-assembly already exploded (same item and BOM) is not exploded again, so its total is counted once across finished-good rows. A raw material line gets a conversion factor looked up if it has none, and quantities are accumulated by material item and the BOM it came from.

**Edge cases**

- Phantom lines are never recorded as exploded, so they are walked every time.

**Evidence** [production_plan.py L3175–3176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3175-L3176) `get_raw_materials_of_sub_assembly_items`; [production_plan.py L3189–3200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3189-L3200) `get_raw_materials_of_sub_assembly_items`

**Tests cited** `TestProductionPlan.test_mr_qty_for_same_rm_with_different_sub_assemblies`, `TestProductionPlan.test_mr_qty_for_complex_bom`

---

<a id="e-mfg-bom-plan-619"></a>

### E-MFG-BOM-PLAN-619 · Which Sales Orders may be selected on a plan

`validation` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.sales_order_query` · applies to Production Plan, Sales Order · confidence high

The Sales Order picker and the order validation list each order that has a submitted line whose `stock_qty`, less counted reserved quantity, exceeds `production_plan_qty` and whose delivered quantity is below its quantity. Production Plan permission is required.

**Refused when**

- The user lacks Production Plan permission: the search is refused.

**Edge cases**

- Order status such as Closed or Stopped is not filtered here.
- No BOM test is made here.

**Evidence** [production_plan.py L3203–3224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3203-L3224) `sales_order_query`; [production_plan.py L217–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L217-L217) `ProductionPlan.validate_sales_orders`; [production_plan.js L31–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L31-L40) `<module>`

**Tests cited** `TestProductionPlan.test_sales_order_query_without_user_permission_lists_all_open_orders`

---

<a id="e-mfg-bom-plan-620"></a>

### E-MFG-BOM-PLAN-620 · Filters and restrictions of the Sales Order picker

`permission` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.sales_order_query` · applies to Sales Order · confidence high

The list can be narrowed by company, a set of order names, an item and a text contained in the order name. The user record restrictions on Sales Order, including those on its child rows, are applied. The page length limits the result and the start offsets it.

**Edge cases**

- An empty filter value, including an empty order list, is not applied.

**Evidence** [production_plan.py L3226–3247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3226-L3247) `sales_order_query`; [query.py L4–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/query.py#L4-L12) `get_user_permission_conditions_qb`

**Tests cited** `TestProductionPlan.test_sales_order_query_follows_company_user_permission`, `TestProductionPlan.test_sales_order_query_follows_item_user_permission_on_order_rows`

---

<a id="e-mfg-bom-plan-621"></a>

### E-MFG-BOM-PLAN-621 · Reserving stock for a plan from the screen

`permission` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.make_stock_reservation_entries` · applies to Production Plan, Stock Reservation Entry · confidence high

A user with write permission on the plan can reserve stock for it, optionally for chosen rows of one table. A plan passed as text is replaced by the stored plan of that name before the check. The work is then done by the internal plan reservation routine, which reserves on a submitted plan and unreserves on a cancelled one.

**Refused when**

- The user lacks write permission on the plan: the call is refused.

**Edge cases**

- A draft plan reserves nothing and unreserves nothing.
- This route does not itself test the plan `reserve_stock` flag, unlike the submit and cancel lifecycle.

**Evidence** [production_plan.py L3260–3268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3260-L3268) `make_stock_reservation_entries`; [production_plan.py L3293–3303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3293-L3303) `reserve_stock_for_production_plan`; [stock_reservation.js L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L51-L57) `<module>`; [production_plan.py L846–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L846-L850) `ProductionPlan.update_stock_reservation`

---

<a id="e-mfg-bom-plan-622"></a>

### E-MFG-BOM-PLAN-622 · A Work Order of a Production Plan must reference exactly one locked plan row

`validation` · trigger `called-by: ProductionPlanWorkOrderQuantities.validate_work_order; also called directly by WorkOrder.set_process_loss_qty (submitted Work Order with a plan), Stock Entry submit checks and Work Order quantity updates, and JobCard.update_semi_finished_good_details` · applies to Work Order, Production Plan · confidence high

Before the quantity of a Work Order is counted against a Production Plan, the plan row it refers to is found and locked for update. A Work Order that names both a finished-good row (`production_plan_item`) and a sub-assembly row (`production_plan_sub_assembly_item`) is refused. If it names a sub-assembly row, the row is read from Production Plan Sub Assembly Item, otherwise from Production Plan Item. The row must exist with that name and have this Production Plan as its parent; a Work Order that names no row, or a row of another plan, is refused.

**Conditions**

- The caller has already established that the Work Order carries a Production Plan.

**Steps**

1. Refuse when both row references are filled.
2. Choose the reference field and row type: sub-assembly when `production_plan_sub_assembly_item` is filled, else finished good.
3. Read the row (name, position, ordered quantity field, `process_loss_percentage`, `stock_uom`) filtered by name and parent plan, with a row lock; skip the read when the reference is empty.
4. Refuse when no row was found.
5. Attach the reference field, the row type and the order quantity before process loss ([E-MFG-BOM-PLAN-623](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-623)) to the returned row.

**Refused when**

- Both a finished-good row and a sub-assembly row are referenced: the user is told a Work Order may reference only one Production Plan row.
- No row is referenced, or the referenced row does not belong to this plan: the user is told the Work Order must reference a row of the named plan.

**Edge cases**

- A manually created Work Order that carries a plan but no row reference is refused at this check.

**Porting notes**

- The row lock is the serialisation point for concurrent Work Order submissions and process-loss reversals of the same plan row; it is held to the end of the transaction. Any port needs an equivalent per-row lock.

**Evidence** [work_order_quantities.py L64–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L64-L98) `ProductionPlanWorkOrderQuantities.lock_plan_row`; [work_order_quantities.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L10-L10) `<module>`

**Tests cited** `TestProductionPlanWorkOrderQuantities.test_reference_must_belong_to_plan`, `TestProductionPlanWorkOrderQuantities.test_missing_or_ambiguous_plan_reference`

---

<a id="e-mfg-bom-plan-623"></a>

### E-MFG-BOM-PLAN-623 · Quantity a plan row orders before its planned process loss

`calculation` · trigger `called-by: ProductionPlanWorkOrderQuantities.lock_plan_row and ProductionPlan.make_work_order_for_subassembly_items (subcontracted rows)` · applies to Production Plan, Work Order, Purchase Order · confidence high

The order quantity of a plan row is its planned quantity grossed up for the row's planned process loss. The base quantity is `planned_qty` for a finished-good row and `qty` for a sub-assembly row. A loss percentage of 100 or more, or a missing one, is treated as 0, and then the base quantity is used unchanged, with no rounding even for a whole-number unit. Otherwise the base is divided by (1 - loss / 100) and, when the row's stock unit must be a whole number, rounded up to the next whole unit. For a sub-assembly row of type Subcontract, this full order quantity (not the pending quantity, and with no overproduction allowance) is what is handed to the subcontract purchase order step.

**Steps**

1. Take the base quantity of the row.
2. Normalise the loss percentage (100 or more becomes 0).
3. Return the base when the loss is 0.
4. Else divide by (1 - loss / 100).
5. If the unit has `must_be_whole_number`, first round to the Work Order `qty` precision and then take the ceiling.

**Edge cases**

- A negative loss percentage is not normalised away and reduces the order quantity below the base.
- Demonstrated by test: a whole-number sub-assembly row with planned loss orders a larger whole quantity than its planned one.

**Formula**

order_qty = base when loss = 0; else base / (1 - loss/100), then ceil(round(x, precision of Work Order qty)) for whole-number units

**Evidence** [work_order_quantities.py L101–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L101-L109) `ProductionPlanWorkOrderQuantities.get_order_qty`; [work_order_quantities.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L10-L10) `<module>`; [production_plan.py L1917–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1917-L1920) `get_planned_loss_percentage`; [production_plan.py L1923–1928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1923-L1928) `get_qty_before_process_loss`; [production_plan.py L1931–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1931-L1935) `round_up_to_whole_unit`; [production_plan.py L1077–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1077-L1083) `ProductionPlan.make_work_order_for_subassembly_items`

**Tests cited** `TestProductionPlan.test_whole_number_sub_assembly_rounds_up_for_process_loss`

---

<a id="e-mfg-bom-plan-624"></a>

### E-MFG-BOM-PLAN-624 · Quantity of a plan row that one Work Order takes up

`calculation` · trigger `called-by: ProductionPlanWorkOrderQuantities.validate_work_order and get_committed_quantities` · applies to Work Order, Production Plan · confidence high

Each Work Order counts against its plan row in the row's planned (net of planned loss) terms. Let L be the row's planned loss percentage (0 when missing or 100 or more). The good quantity is the Work Order `qty` less the larger of its recorded process loss and `qty` x L / 100. The committed quantity is the largest of 0, the produced quantity and good quantity / (1 - L / 100). Loss up to the planned percentage therefore costs nothing, loss above it frees quantity to be ordered again, and finished goods already produced are never erased by excess loss. When the Work Order is completed based on Manufactured Qty only (`complete_work_order_based_on`), its recorded process loss is ignored (taken as 0).

**Steps**

1. Normalise L.
2. Zero the recorded loss when `complete_work_order_based_on` is Manufactured Qty.
3. good = qty - max(loss, qty x L/100).
4. produced = `produced_qty`; when the caller asks to credit produced quantity, divide it by (1 - L/100) so output above plan offsets another Work Order's excess loss.
5. committed = max(0, produced, good / (1 - L/100)).

**Edge cases**

- Missing quantities are read as 0.
- No rounding is applied inside this calculation; callers round.
- Demonstrated by test: with no planned loss, recorded loss reduces the count only when the completion basis is not Manufactured Qty alone.

**Formula**

committed = max(0, P, (qty - max(loss, qty*L/100)) / (1 - L/100)); P = produced_qty, or produced_qty/(1 - L/100) when produced output is credited

**Evidence** [work_order_quantities.py L212–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L212-L235) `ProductionPlanWorkOrderQuantities._get_committed_qty`; [work_order_quantities.py L240–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L240-L240) `ProductionPlanWorkOrderQuantities._get_committed_qty`; [production_plan.py L1917–1920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1917-L1920) `get_planned_loss_percentage`

**Tests cited** `TestWorkOrder.test_production_plan_ignores_loss_made_again`, `TestProductionPlanWorkOrderQuantities.test_existing_excess_loss_preserves_produced_quantity`, `TestProductionPlanWorkOrderQuantities.test_lower_loss_offsets_excess_loss_of_another_work_order`

---

<a id="e-mfg-bom-plan-625"></a>

### E-MFG-BOM-PLAN-625 · A Closed Work Order releases what it did not make

`calculation` · trigger `called-by: ProductionPlanWorkOrderQuantities._get_committed_qty when the Work Order status is Closed` · applies to Work Order, Production Plan · confidence high

A Work Order whose status is Closed makes nothing more, so it counts only for the smaller of its ordinary committed quantity ([E-MFG-BOM-PLAN-624](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-624)) and its raw produced quantity divided by (1 - L / 100), where L is the planned loss percentage of the plan row. Its unmade quantity and lost quantity become available to order again. Because closing can only lower the count, closing one Work Order never pushes another over the plan. A Stopped Work Order is not treated this way and keeps its full count.

**Edge cases**

- A closed Work Order that produced nothing counts 0.
- The cap divides the unadjusted produced quantity once, whether or not the caller credits produced output.

**Formula**

closed count = min(committed, produced_qty / (1 - L/100))

**Evidence** [work_order_quantities.py L224–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L224-L240) `ProductionPlanWorkOrderQuantities._get_committed_qty`; [work_order_quantities.py L189–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L189-L195) `ProductionPlanWorkOrderQuantities.get_committed_quantities`

**Tests cited** `TestProductionPlanWorkOrderQuantities.test_stopped_order_consumes_quantity_and_closed_order_releases_it`, `TestProductionPlan.test_work_order_closed_short_leaves_its_rest_to_order_again`, `TestProductionPlan.test_closed_work_order_that_made_all_good_output_leaves_nothing_pending`

---

<a id="e-mfg-bom-plan-626"></a>

### E-MFG-BOM-PLAN-626 · Totalling Work Order quantities per plan row

`calculation` · trigger `called-by: ProductionPlanWorkOrderQuantities.validate_work_order (submitted only, locked) and get_pending_quantities (drafts included, produced output credited)` · applies to Production Plan, Work Order · confidence high

Committed quantities are summed separately for every plan row over the Work Orders of the Production Plan. By default only submitted Work Orders count; the pending-quantity caller also counts drafts, and cancelled ones never count. The caller may exclude one Work Order, restrict to one row reference, ask for a locking read, and ask that produced output be credited. Rows are read in order of name. A Work Order with a sub-assembly reference is added to that sub-assembly row, otherwise to its finished-good row, and one with neither reference is ignored. Each contribution is computed by [E-MFG-BOM-PLAN-624](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-624) and [E-MFG-BOM-PLAN-625](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-625) using the current planned loss percentage of the row, so two rows for the same item are counted independently.

**Steps**

1. Query Work Orders with `production_plan` equal to the plan; `docstatus` = 1, or below 2 when drafts are included; ordered by name.
2. Apply the exclusion and the row filter when given; lock the rows when `for_update` is set.
3. Read the planned loss percentages: all finished-good and sub-assembly rows of the plan whose `process_loss_percentage` is above 0, keyed by row name; other rows default to 0.
4. Add each Work Order's committed quantity (from its `qty`, `produced_qty`, `process_loss_qty`, completion basis and status) to its row total.
5. Return one total map for finished-good rows and one for sub-assembly rows; rows without Work Orders read as 0.

**Porting notes**

- The submit-time check uses a locking read so that concurrent submissions see each other's committed quantities under snapshot isolation.

**Evidence** [work_order_quantities.py L144–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L144-L196) `ProductionPlanWorkOrderQuantities.get_committed_quantities`; [work_order_quantities.py L198–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L198-L210) `ProductionPlanWorkOrderQuantities.get_planned_loss_percentages`

**Tests cited** `TestProductionPlanWorkOrderQuantities.test_rows_with_same_item_are_independent`

---

<a id="e-mfg-bom-plan-627"></a>

### E-MFG-BOM-PLAN-627 · Work Order may not exceed the plan row quantity plus overproduction allowance

`validation` · trigger `called-by: WorkOrder.before_submit, WorkOrder.update_work_order_qty, WorkOrder.set_process_loss_qty and JobCard.update_semi_finished_good_details (see E-MFG-BOM-PLAN-628)` · applies to Work Order, Production Plan · confidence high

The quantity this Work Order takes up must not exceed what is left of its plan row. The maximum is the row's order quantity before process loss ([E-MFG-BOM-PLAN-623](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-623)) raised by the overproduction percentage, less the committed quantity of all other submitted Work Orders on the same row ([E-MFG-BOM-PLAN-626](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-626)), rounded up to a whole unit when the row's stock unit requires it, then rounded to the Work Order `qty` precision. This Work Order's committed quantity is computed with the loss quantity passed by the caller (0 when none is passed), without crediting produced output, and rounded to the same precision. The operation is refused when it is greater than the maximum; equality is allowed.

**Conditions**

- The Work Order has a Production Plan and a valid row reference ([E-MFG-BOM-PLAN-622](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-622)).
- Whether the Work Order counts as Closed is taken from the status stored in the database, not from the status on the document being submitted.

**Steps**

1. Lock and read the plan row.
2. Sum the other submitted Work Orders of that row with a locking read, excluding this one.
3. maximum = order quantity x (1 + allowance/100) - committed; round up for whole-number units; round to precision.
4. Compute this Work Order's committed quantity, including the Closed cap ([E-MFG-BOM-PLAN-625](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-625)).
5. Refuse if it exceeds the maximum.

**Settings**

- Manufacturing Settings.`overproduction_percentage_for_work_order`: percentage added to the row order quantity; missing is 0.

**Refused when**

- The committed quantity of this Work Order exceeds the remaining allowed quantity: an over-production error names the row position, row type, plan, the quantity after process loss and the allowed quantity (shown as not less than 0).

**Edge cases**

- A row already over-committed gives a negative maximum, so any Work Order with a positive count is refused.
- A Work Order submitted with a client-supplied Closed status is still limited.

**Formula**

maximum = round(roundup(order quantity * (1 + allowance/100) - committed by others)); refuse when this count &gt; maximum

**Evidence** [work_order_quantities.py L19–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L19-L62) `ProductionPlanWorkOrderQuantities.validate_work_order`; [production_plan.py L1931–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1931-L1935) `round_up_to_whole_unit`

**Tests cited** `TestProductionPlanWorkOrderQuantities.test_quantity_limit_on_submit`, `TestProductionPlanWorkOrderQuantities.test_overproduction_allowance`, `TestProductionPlanWorkOrderQuantities.test_process_loss_and_overproduction_allowance`, `TestProductionPlanWorkOrderQuantities.test_fractional_quantities`, `TestProductionPlanWorkOrderQuantities.test_closed_status_sent_on_submit_does_not_lift_the_limit`

---

<a id="e-mfg-bom-plan-628"></a>

### E-MFG-BOM-PLAN-628 · When the plan limit is re-checked after submission

`validation` · trigger `before_submit of Work Order; Manufacture quantity update of the Work Order; process-loss recalculation; Job Card semi-finished-goods update` · applies to Work Order, Stock Entry, Job Card, Production Plan · confidence high

The plan limit ([E-MFG-BOM-PLAN-627](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-627)) is applied at four moments, each only when the Work Order has a Production Plan. First, before a Work Order is submitted. Second, after its produced quantity is updated for the Manufacture purpose, passing the recorded process loss. Third, when a submitted Work Order's recalculated process loss is lower than the stored value, because replacement Work Orders may already have used the released quantity; it is checked with the new, lower loss before the value is written. Fourth, when a Job Card update changes the produced quantity of the Work Order's final finished good. A refusal aborts the whole transaction, including the Stock Entry or Job Card action that caused it.

**Steps**

1. Recalculation of loss: for a submitted Work Order with a plan, lock the plan row first.
2. Compute the new loss quantity.
3. Read the stored loss with a lock; if the new value is smaller, run the limit check with the new value.
4. Write `process_loss_qty`.

**Refused when**

- Any of the four events would leave the Work Order counting for more than the row allows: the over-production refusal of [E-MFG-BOM-PLAN-627](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-627).

**Edge cases**

- An equal or higher process loss is written without a check.
- Cancelling a Manufacture entry can therefore be refused while a submitted replacement Work Order holds the released quantity.

**Evidence** [work_order.py L1286–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1286-L1288) `WorkOrder.before_submit`; [work_order.py L1117–1124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1117-L1124) `WorkOrder.update_work_order_qty`; [work_order.py L1213–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1213-L1227) `WorkOrder.set_process_loss_qty`; [job_card.py L1365–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1365-L1378) `JobCard.update_semi_finished_good_details`; [work_order_quantities.py L19–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L19-L32) `ProductionPlanWorkOrderQuantities.validate_work_order`

**Tests cited** `TestProductionPlanWorkOrderQuantities.test_recorded_loss_creates_replacement`, `TestProductionPlanWorkOrderQuantities.test_partial_loss_reversal_with_overproduction_allowance`, `TestProductionPlanWorkOrderQuantities.test_job_card_loss_reversal_with_replacement`

---

<a id="e-mfg-bom-plan-629"></a>

### E-MFG-BOM-PLAN-629 · Plan row is locked before the Work Order is read or updated

`automation` · trigger `Stock Entry submit and cancel against a Work Order of a plan; Job Card update` · applies to Stock Entry, Job Card, Work Order · confidence high

Every flow that will update the quantities of a Work Order belonging to a Production Plan locks the plan row ([E-MFG-BOM-PLAN-622](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-622)) before it locks or writes the Work Order, so that all such flows take locks in the same order. This applies when a submitting Manufacture entry compares its quantity with the material transferred, when a Stock Entry updates its Work Order, when process loss is recalculated, and when a Job Card updates semi-finished goods. The lock step also enforces the row-reference refusals.

**Refused when**

- The Work Order of the plan has both or neither valid row reference: the Stock Entry or Job Card action is refused as described in [E-MFG-BOM-PLAN-622](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-622).

**Porting notes**

- The fixed order (plan row, then Work Order) is what avoids deadlocks between concurrent Manufacture entries and Work Order submissions.

**Evidence** [stock_entry.py L1401–1405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1401-L1405) `StockEntry.validate_qty_against_transferred_qty`; [stock_entry.py L3868–3880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3868-L3880) `StockEntry.update_work_order`; [work_order.py L1213–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1213-L1217) `WorkOrder.set_process_loss_qty`; [job_card.py L1365–1367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1365-L1367) `JobCard.update_semi_finished_good_details`; [work_order_quantities.py L64–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L64-L66) `ProductionPlanWorkOrderQuantities.lock_plan_row`

---

<a id="e-mfg-bom-plan-630"></a>

### E-MFG-BOM-PLAN-630 · Pending quantity still to be ordered per plan row

`calculation` · trigger `onload of a submitted Production Plan; called-by: ProductionPlan.get_production_items, make_work_order_for_subassembly_items and prepare_data_for_sub_assembly_items` · applies to Production Plan, Work Order · confidence high

For every finished-good row and every sub-assembly row made In House, the pending quantity is the order quantity before process loss, left unrounded, less the committed quantity of the row's draft and submitted Work Orders with produced output credited ([E-MFG-BOM-PLAN-626](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-626)). Only the remainder is rounded up to a whole unit (when the row's stock unit requires it), so output already made is not ordered again because of rounding. The result is rounded to the Work Order `qty` precision and never below 0. No overproduction allowance is added. Subcontract and Material Request sub-assembly rows get no entry. The values become the quantities of the new Work Orders, and a row with a quantity of 0 or less gets none. They are also sent to the form of a submitted plan as `pending_work_order_qty`, and the form treats a row as still needing a Work Order only while its value is above 0.

**Steps**

1. Sum committed quantities including drafts, crediting produced output.
2. For each eligible row: base grossed up for planned loss without unit rounding.
3. Subtract the committed total of that row.
4. Round up for whole-number units, round to precision, floor at 0.
5. Return the values keyed by reference field and row name.

**Edge cases**

- A draft Work Order reduces the pending quantity, so pressing the create button again does not duplicate it.
- The sub-assembly creation step looks up the pending value for any row that is neither Subcontract nor Material Request, while only In House rows have one; a row with another or blank manufacturing type would fail on the lookup.

**Formula**

pending = max(0, round(roundup(unrounded quantity before loss - committed)))

**Evidence** [work_order_quantities.py L111–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L111-L142) `ProductionPlanWorkOrderQuantities.get_pending_quantities`; [production_plan.py L137–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L137-L141) `ProductionPlan.onload`; [production_plan.py L996–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L996-L1028) `ProductionPlan.get_production_items`; [production_plan.py L1075–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1075-L1106) `ProductionPlan.make_work_order_for_subassembly_items`; [production_plan.py L1124–1128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1124-L1128) `ProductionPlan.prepare_data_for_sub_assembly_items`; [production_plan.py L1200–1201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1200-L1201) `ProductionPlan.create_work_order`; [production_plan.py L1931–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1931-L1935) `round_up_to_whole_unit`; [production_plan.js L249–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L249-L266) `<module>`

**Tests cited** `TestProductionPlanWorkOrderQuantities.test_whole_number_replacement_rounds_up`, `TestProductionPlanWorkOrderQuantities.test_unplanned_sub_assembly_loss_creates_replacement`, `TestProductionPlanWorkOrderQuantities.test_material_request_plan_uses_remaining_quantity`

---

<a id="e-mfg-bom-plan-631"></a>

### E-MFG-BOM-PLAN-631 · Reserve or release stock of a Production Plan by document state

`state` · trigger `on_submit and on_cancel of Production Plan (only when reserve_stock is set); api:erpnext.manufacturing.doctype.production_plan.production_plan.make_stock_reservation_entries` · applies to Production Plan, Stock Reservation Entry · confidence high

Reservation of a Production Plan processes the sub-assembly rows first and then the raw-material rows. Sub-assembly rows use quantity `required_qty` and warehouse `fg_warehouse`; raw-material rows use `required_bom_qty` and `warehouse`. When a table name is given, only that table is processed. For a submitted plan reservation entries are created ([E-MFG-BOM-PLAN-634](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-634)) and a short notice is shown if at least one was created. For a cancelled plan every submitted reservation of the plan is cancelled. For a draft plan nothing is created or cancelled. The plan is then reloaded in all cases.

**Conditions**

- A list of items passed as text is parsed; when items are passed they are used instead of the rows of the document.
- The API entry point requires write permission on the plan ([E-MFG-BOM-PLAN-632](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-632)); the submit and cancel lifecycle does not check that permission.

**Steps**

1. Parse items.
2. For each of the two tables allowed by the table filter, create a reservation helper with that table's quantity and warehouse fields.
3. Create entries when `docstatus` is 1, cancel them when it is 2.
4. Reload the plan.

**Edge cases**

- The `notify` argument is accepted but has no effect here.
- On cancel the first table pass already cancels all reservations of the plan; the second finds none.
- When items are passed without a table name, the same items are processed once for each of the two tables; the form always passes a table name.

**Porting notes**

- The routine reloads the in-memory document while its submit or cancel event is still running, so unsaved in-memory changes are lost.

**Evidence** [production_plan.py L3271–3305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3271-L3305) `reserve_stock_for_production_plan`; [production_plan.py L846–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L846-L850) `ProductionPlan.update_stock_reservation`; [production_plan.py L833–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L833-L837) `ProductionPlan.on_submit`; [production_plan.py L839–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L839-L844) `ProductionPlan.on_cancel`; [stock_reservation_entry.py L1457–1479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1457-L1479) `StockReservation.cancel_stock_reservation_entries`; [stock_reservation.js L206–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L206-L214) `<module>`

**Tests cited** `TestProductionPlan.test_stock_reservation_against_production_plan`

---

<a id="e-mfg-bom-plan-632"></a>

### E-MFG-BOM-PLAN-632 · Manual reserve and unreserve require write access to the plan

`permission` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.cancel_stock_reservation_entries and make_stock_reservation_entries` · applies to Production Plan, Stock Reservation Entry · confidence high

Both externally callable reservation methods of a Production Plan require write permission on that plan and refuse otherwise. A plan passed as text is parsed and reloaded from the database by name before the check. The reservation entries themselves are then saved, submitted or cancelled ignoring the user's permissions on Stock Reservation Entry.

**Refused when**

- The user lacks write permission on the Production Plan: the framework permission error is raised.

**Porting notes**

- A plan passed as an already-decoded object is used as sent, without reloading. Items passed to the reserve method are taken from the caller, including warehouse, quantity and an optional other voucher type and number, although permission was checked only on this plan; a port should validate them.

**Open questions**

- Whether the framework can deliver the plan argument to these methods as an object rather than text was not established.

**Evidence** [production_plan.py L3309–3320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3309-L3320) `cancel_stock_reservation_entries`; [production_plan.py L3260–3268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3260-L3268) `make_stock_reservation_entries`; [stock_reservation_entry.py L1500–1502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1500-L1502) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1475–1479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1475-L1479) `StockReservation.cancel_stock_reservation_entries`; [stock_reservation_entry.py L1549–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1549-L1552) `StockReservation.make_stock_reservation_entries`

---

<a id="e-mfg-bom-plan-633"></a>

### E-MFG-BOM-PLAN-633 · Unreserve selected reservations of a plan

`state` · trigger `api:erpnext.manufacturing.doctype.production_plan.production_plan.cancel_stock_reservation_entries (Unreserve dialog of the plan form)` · applies to Production Plan, Stock Reservation Entry · confidence high

The user's selection of reservation entry names is cancelled. Only submitted entries whose voucher is this Production Plan are affected, so names belonging to another document are ignored. Each matching entry is cancelled, a notice is shown when a selection was given and something was found, and the plan is reloaded. The plan's own document status is not checked.

**Steps**

1. Parse the list of names if it is text.
2. Select submitted entries with voucher type and number of the plan, restricted to the given names.
3. Cancel each entry ignoring permissions.
4. Reload the plan.

**Refused when**

- An entry from the same receipt is Closed because a Work Order uses it: cancellation is refused and the user is told to cancel the Work Order or unreserve first.

**Edge cases**

- An empty selection applies no name filter, so every submitted reservation of the plan is cancelled.
- The notice shown after unreserving speaks of a work order even for a Production Plan.
- Cancelling an entry runs the Stock Reservation Entry cancel checks, which may refuse it when its receipt's reservation was already taken over by a Work Order.

**Evidence** [production_plan.py L3309–3320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3309-L3320) `cancel_stock_reservation_entries`; [stock_reservation_entry.py L1452–1486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1452-L1486) `StockReservation.cancel_stock_reservation_entries`; [stock_reservation_entry.py L181–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L181-L207) `StockReservationEntry.validate_reserved_entries`

---

<a id="e-mfg-bom-plan-634"></a>

### E-MFG-BOM-PLAN-634 · Which quantity and warehouse each plan row reserves

`calculation` · trigger `called-by: reserve_stock_for_production_plan for a submitted plan` · applies to Production Plan, Stock Reservation Entry · confidence high

Each row is reserved on its own. The item is `item_code`, or `production_item` for a sub-assembly row. The warehouse is the table's warehouse field, falling back to `warehouse`; for a Production Plan a filled `from_warehouse` replaces it. The required quantity is the table's quantity field, falling back to `stock_qty`, and a row without one is skipped. The available quantity is the current stock balance less what other submitted reservations still hold there (reserved - delivered - transferred - consumed). The quantity reserved is the required quantity, or the available quantity if smaller. A row with nothing available is warned about and skipped. A partial quantity is skipped with a warning unless partial reservation is allowed.

**Steps**

1. Determine item, warehouse and required quantity.
2. Compute available quantity; when it is 0 show the not-available warning.
3. Take min(required, available); skip when 0.
4. If less than required and partial reservation is off, warn and skip.

**Settings**

- Stock Settings.`allow_partial_reservation`: when off, a row that cannot be fully covered is not reserved at all.

**Refused when**

- No stock is available for a row: a warning (not a refusal) names the row, item and warehouse.
- Only part is available and partial reservation is off: a warning (not a refusal) asks to enable it.
- The user lacks read permission on Item: the stock balance lookup refuses the whole operation.

**Edge cases**

- The required quantity is not reduced by what the row already has reserved; a repeat run relies on the allowed-quantity check ([E-MFG-BOM-PLAN-636](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-636)).
- A negative available quantity is not filtered out here; with partial reservation on it reaches the entry checks on submission ([E-MFG-BOM-PLAN-636](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-636)), which refuse it.

**Formula**

to_reserve = min(required, stock_balance - SUM(reserved - delivered - transferred - consumed))

**Evidence** [stock_reservation_entry.py L1499–1547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1499-L1547) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1488–1494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1488-L1494) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1624–1648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1624-L1648) `StockReservation.get_available_qty_to_reserve`; [stock_reservation_entry.py L1612–1622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1612-L1622) `StockReservation.throw_stock_not_exists_error`; [utils.py L149–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L149-L156) `_get_stock_balance`; [production_plan.py L3280–3299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3280-L3299) `reserve_stock_for_production_plan`

---

<a id="e-mfg-bom-plan-635"></a>

### E-MFG-BOM-PLAN-635 · Content of a plan reservation entry and the row it is keyed to

`posting` · trigger `called-by: reserve_stock_for_production_plan for each row that passes the quantity checks` · applies to Stock Reservation Entry, Production Plan · confidence medium

A new Stock Reservation Entry is saved and submitted with the item, warehouse, serial and batch flags, company, project, stock unit, the quantity reserved, the available quantity and a reservation basis of Qty. The voucher is the Production Plan (unless the passed item names another voucher). The voucher row key is the first filled of the row's `production_plan_item` value, the row name and a passed `voucher_detail_no`. The voucher quantity is the quantity field of the plan row with that key, or else the required quantity. Sub-assembly rows built from the plan carry the finished-good row name in `production_plan_item`, so when they are reserved from the document itself (as on submit) the entry is keyed to the finished-good row, not to the sub-assembly row. Raw-material rows, and rows passed by the reserve dialog, are keyed to the row itself.

**Steps**

1. Fill the entry fields.
2. Save it.
3. When serial and batch bundles are passed, switch to serial and batch based reservation and copy their serial and batch entries up to the reserved quantity.
4. Submit it.

**Edge cases**

- With a sub-assembly entry keyed to the finished-good row, no sub-assembly row has that name, so the voucher quantity equals the requested quantity and the write of `stock_reserved_qty` back to the sub-assembly row matches no row.
- Two sub-assembly rows of the same item and warehouse under one finished-good row would share that key in the allowed-quantity check.
- For entries whose source is a Stock Entry or Production Plan the row limit is not taken from the plan row.

**Open questions**

- Keying sub-assembly reservations to the finished-good row looks unintended; no test asserts the key, and it should be confirmed against a running system.

**Evidence** [stock_reservation_entry.py L1549–1574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1549-L1574) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1493–1493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1493-L1493) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1576–1582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1576-L1582) `StockReservation.get_voucher_qty`; [stock_reservation_entry.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L18-L18) `<module>`; [production_plan.py L1426–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1426-L1426) `ProductionPlan.set_sub_assembly_items_based_on_level`; [stock_reservation_entry.py L587–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L587-L623) `StockReservationEntry.update_reserved_qty_in_voucher`; [stock_reservation.js L179–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L179-L179) `<module>`; [stock_reservation.js L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L27-L27) `<module>`

---

<a id="e-mfg-bom-plan-636"></a>

### E-MFG-BOM-PLAN-636 · Allowed quantity check and write-back when a plan reservation is submitted

`validation` · trigger `before_submit and on_submit of each Stock Reservation Entry created for a plan; on_cancel for the write-back` · applies to Stock Reservation Entry, Production Plan · confidence high

A quantity-based reservation for a plan may not exceed the smaller of the quantity available in the warehouse and the voucher quantity less what other submitted reservations already hold for the same item, plan, row key and warehouse; both sides are rounded to the reserved quantity precision. It must also be greater than the delivered quantity (0 on a new entry). The plan must be submitted. After submission or cancellation, the total still held (reserved - delivered - transferred - consumed) is written to `stock_reserved_qty` of the Material Request Plan Item with that key, or else of the Production Plan Sub Assembly Item.

**Refused when**

- The plan is not submitted: reservation against it is refused.
- The quantity exceeds the allowed quantity: refused with a breakdown of actual, reserved, available, voucher, delivered and allowed quantities.
- The quantity is not greater than the delivered quantity: refused.

**Edge cases**

- The general entry checks also run: the warehouse may not be a group or disabled, it must belong to the company, and whole-number stock units are enforced.

**Formula**

allowed = round(min(available, voucher quantity - quantity already reserved))

**Evidence** [stock_reservation_entry.py L686–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L686-L694) `StockReservationEntry.validate_with_allowed_qty`; [stock_reservation_entry.py L723–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L723-L772) `StockReservationEntry.validate_with_allowed_qty`; [stock_reservation_entry.py L833–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L833-L845) `StockReservationEntry.get_total_reserved_qty`; [stock_reservation_entry.py L105–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L105-L110) `StockReservationEntry.validate_voucher`; [stock_reservation_entry.py L402–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L402-L403) `StockReservationEntry.validate_reservation_based_on_qty`; [stock_reservation_entry.py L587–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L587-L623) `StockReservationEntry.update_reserved_qty_in_voucher`; [stock_reservation_entry.py L146–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L146-L148) `StockReservationEntry.on_cancel`; [stock_reservation_entry.py L129–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L129-L133) `StockReservationEntry.on_submit`; [production_plan.py L3296–3301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3296-L3301) `reserve_stock_for_production_plan`; [stock_reservation_entry.py L84–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L84-L90) `StockReservationEntry.validate`

---

<a id="e-mfg-bom-plan-637"></a>

### E-MFG-BOM-PLAN-637 · Reserve Stock flag on a plan follows the Stock Settings

`defaulting` · trigger `validate` · applies to Production Plan · confidence high

On validation of a Production Plan, `reserve_stock` is cleared when stock reservation is disabled. Then, for a new plan only, it is ticked when automatic reservation is enabled in Stock Settings. Lifecycle reservation and unreservation on submit and cancel happen only while this flag is set, and the plan form offers reservation buttons only on a submitted plan with the flag set.

**Settings**

- Stock Settings.`enable_stock_reservation`: when off the flag is cleared on validate.
- Stock Settings.`auto_reserve_stock`: when on, a new plan gets the flag.

**Edge cases**

- The automatic ticking runs after the clearing, so a new plan can be flagged by `auto_reserve_stock` even if reservation is disabled.
- A plan submitted without the flag is not unreserved by cancellation, whatever entries exist.

**Evidence** [production_plan.py L158–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L158-L159) `ProductionPlan.validate`; [production_plan.py L199–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L199-L201) `ProductionPlan.enable_auto_reserve_stock`; [stock_reservation_entry.py L889–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L889-L892) `clear_reserve_stock_if_disabled`; [production_plan.py L846–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L846-L850) `ProductionPlan.update_stock_reservation`; [production_plan.js L283–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L283-L285) `<module>`

---

<a id="e-mfg-bom-plan-638"></a>

### E-MFG-BOM-PLAN-638 · Reservation buttons and dialog of the plan form

`defaulting` · trigger `client` · applies to Production Plan · confidence high

On a submitted plan with Reserve Stock set, each of the two tables offers a reserve button while some row's required quantity exceeds `stock_reserved_qty`, and unreserve and view buttons while some row has a reserved quantity. The sub-assembly test uses `required_qty`, the raw-material test `required_bom_qty`. The reserve dialog pre-selects rows with a positive unreserved quantity: the quantity field less `stock_reserved_qty`, or, when nothing is reserved, less delivered quantity times `conversion_factor` (1 when empty). Sub-assembly lines default to `production_item` and `fg_warehouse`, raw-material lines to `item_code` and `warehouse`. The user picks a non-group warehouse of the company and may edit quantities. The unreserve dialog lists all reservations of the plan that still hold stock, whichever button opened it.

**Refused when**

- Nothing is selected in the reserve dialog: the user is asked to select items.
- No reservation still holds stock: the user is told there is nothing to unreserve.

**Edge cases**

- The dialog does not default the raw-material warehouse from `from_warehouse`, unlike the reservation made at submit ([E-MFG-BOM-PLAN-634](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-634)).
- The Reserve Stock field is shown on the form only when stock reservation is enabled.

**Evidence** [production_plan.js L269–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L269-L333) `<module>`; [stock_reservation.js L148–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L148-L187) `<module>`; [stock_reservation.js L36–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L36-L49) `<module>`; [stock_reservation.js L125–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L125-L132) `<module>`; [stock_reservation.js L201–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L201-L242) `<module>`; [production_plan.js L12–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L12-L16) `<module>`; [production_plan.py L131–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L131-L135) `ProductionPlan.onload`; [stock_reservation_entry.py L1512–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1512-L1513) `StockReservation.make_stock_reservation_entries`

---

<a id="e-mfg-bom-plan-639"></a>

### E-MFG-BOM-PLAN-639 · Accepted finished-good quantity received against subcontract purchase lines

`calculation` · trigger `called-by: update_subcontracted_received_qty` · applies to Subcontracting Receipt, Purchase Order, Production Plan · confidence high

For a list of Purchase Order Item names, the accepted quantity (`qty`) of submitted Subcontracting Receipt Item rows is summed per Purchase Order Item, linking each receipt row to its order line through the Subcontracting Order Item. Return rows are netted in, since they link through the same order item, except returns out of the warehouse that received rejected goods on the original row. An empty list gives an empty result.

**Steps**

1. Join receipt rows to their Subcontracting Order Item.
2. Left-join the original receipt row that a return row points to (`subcontracting_receipt_item`).
3. Keep submitted rows of the requested order lines that either have no original row or whose warehouse differs from the original row's `rejected_warehouse` (missing treated as blank).
4. Sum `qty` grouped by `purchase_order_item`.

**Edge cases**

- Return quantities are negative and so reduce the total; rejected quantity never counts.
- An order line with no receipt is absent from the result.

**Evidence** [production_plan.py L3323–3351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3323-L3351) `get_subcontracted_received_qty`

**Tests cited** `TestProductionPlan.test_subcontracting_receipt_sets_the_accepted_sub_assembly_received_qty`

---

<a id="e-mfg-bom-plan-640"></a>

### E-MFG-BOM-PLAN-640 · Received quantity on subcontracted sub-assembly rows is recomputed from receipts

`automation` · trigger `on_submit and on_cancel of Subcontracting Receipt (including returns)` · applies to Subcontracting Receipt, Production Plan · confidence high

When a Subcontracting Receipt is submitted or cancelled, the `received_qty` of every Production Plan sub-assembly row linked to its subcontracting order items is recomputed from scratch. The affected rows are found through the Purchase Order Item of each order item. For each row the accepted quantities ([E-MFG-BOM-PLAN-639](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-639)) of all submitted Purchase Order Items pointing to it are added up, including purchase orders not touched by this receipt, rounded to the field precision and written; a row with nothing received is set to 0.

**Steps**

1. Collect the distinct subcontracting order items of the receipt rows; stop when there are none.
2. Find the distinct non-blank `production_plan_sub_assembly_item` values; stop when there are none.
3. Load submitted purchase order lines for those rows and their received quantities.
4. Sum per row starting from 0 and write with the precision of `received_qty`.
5. Stamp `modified` and `modified_by` on the affected plans so an open form cannot save the stale value back.

**Edge cases**

- The purchase receipt created for the service item does not change this value.
- Cancelled purchase order lines no longer contribute.

**Porting notes**

- The write goes directly to submitted rows without document events; the timestamp bump is an optimistic-concurrency guard that a port must reproduce.

**Evidence** [production_plan.py L3354–3397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3354-L3397) `update_subcontracted_received_qty`; [subcontracting_receipt.py L368–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L368-L375) `SubcontractingReceipt.update_production_plan_received_qty`; [subcontracting_receipt.py L311–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L311-L311) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L354–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L354-L354) `SubcontractingReceipt.on_cancel`

**Tests cited** `TestProductionPlan.test_subcontracting_receipt_sets_the_accepted_sub_assembly_received_qty`

---

<a id="e-mfg-bom-plan-641"></a>

### E-MFG-BOM-PLAN-641 · New forecast starts as Planned and runs its checks in order

`state` · trigger `validate` · applies to Sales Forecast · confidence high

When a Sales Forecast is new, its status is set to Planned, overriding any incoming value, so an amended or copied forecast starts as Planned. Every validation then checks, in this order, the demand quantities ([E-MFG-BOM-PLAN-642](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-642)), the parent warehouse ([E-MFG-BOM-PLAN-643](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-643)), the number of periods and delivery dates ([E-MFG-BOM-PLAN-644](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-644)) and that items are stock items ([E-MFG-BOM-PLAN-645](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-645)). The first failing check stops the save.

**Edge cases**

- Company, parent warehouse, selected items, From Date, frequency and number of periods are mandatory fields of the document, enforced by the framework.

**Evidence** [sales_forecast.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L35-L42) `SalesForecast.validate`; [sales_forecast.json L39–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L39-L104) `<module>`; [sales_forecast.json L120–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L120-L157) `<module>`

**Tests cited** `TestSalesForecastIntegration.test_amended_forecast_can_create_mps`

---

<a id="e-mfg-bom-plan-642"></a>

### E-MFG-BOM-PLAN-642 · Every demand row needs a demand quantity

`validation` · trigger `validate` · applies to Sales Forecast · confidence high

Each row of the demand table must have a `demand_qty` that is neither missing nor an empty text. Zero is accepted. The rows of the selected-items table are not checked. The form also marks the column as required.

**Refused when**

- A demand row has no quantity: a mandatory-field error names the row position.

**Edge cases**

- Negative quantities are not rejected by this check; the field is declared non-negative in the document definition, which the framework is expected to enforce.
- A forecast with no demand rows passes.

**Evidence** [sales_forecast.py L82–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L82-L85) `SalesForecast.validate_demand_qty`; [sales_forecast.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L35-L42) `SalesForecast.validate`; [sales_forecast.js L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.js#L3-L3) `<module>`; [sales_forecast_item.json L56–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast_item/sales_forecast_item.json#L56-L63) `<module>`

**Tests cited** `TestSalesForecastIntegration.test_selected_items_need_no_demand_qty`

---

<a id="e-mfg-bom-plan-643"></a>

### E-MFG-BOM-PLAN-643 · Parent warehouse must be a group warehouse of the company

`validation` · trigger `validate` · applies to Sales Forecast · confidence high

The parent warehouse of a Sales Forecast must be a group warehouse belonging to the forecast's company. The check is skipped when no warehouse record is found for the value. The form offers only group warehouses of the chosen company.

**Refused when**

- The warehouse is not a group, or belongs to another company: the user is told it must be a group warehouse of that company.

**Evidence** [sales_forecast.py L44–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L44-L53) `SalesForecast.validate_parent_warehouse`; [sales_forecast.js L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.js#L10-L17) `<module>`

**Tests cited** `TestSalesForecastIntegration.test_invalid_forecast_refused`

---

<a id="e-mfg-bom-plan-644"></a>

### E-MFG-BOM-PLAN-644 · Period count positive and no delivery before the start date

`validation` · trigger `validate` · applies to Sales Forecast · confidence high

The number of periods (`demand_number`), read as an integer, must be greater than 0. Each demand row that has a `delivery_date` must not be dated before the forecast `from_date`; the same day is allowed and rows without a date are skipped. There is no upper limit on dates or on the number of periods, and the rows are not checked against the period count or frequency.

**Refused when**

- The number of periods is 0, negative or missing: the user is told it must be greater than zero.
- A delivery date lies before the From Date: the user is told the row and both dates.

**Evidence** [sales_forecast.py L55–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L55-L65) `SalesForecast.validate_periods_and_dates`

**Tests cited** `TestSalesForecastIntegration.test_invalid_forecast_refused`

---

<a id="e-mfg-bom-plan-645"></a>

### E-MFG-BOM-PLAN-645 · Only stock items can be forecast

`validation` · trigger `validate` · applies to Sales Forecast · confidence high

Item codes are collected from both the demand rows and the selected items. If any of these items is flagged as not a stock item, the save is refused and all such items are listed. With no item codes nothing is checked.

**Refused when**

- One or more items are not stock items: the user is told only stock items can be forecast, with their names.

**Edge cases**

- Disabled items are not rejected on the server; the form filter excluding them applies only to the item field of the demand table.

**Evidence** [sales_forecast.py L67–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L67-L80) `SalesForecast.validate_stock_items`; [sales_forecast.js L19–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.js#L19-L26) `<module>`

**Tests cited** `TestSalesForecastIntegration.test_invalid_forecast_refused`

---

<a id="e-mfg-bom-plan-646"></a>

### E-MFG-BOM-PLAN-646 · Discarded or cancelled forecast is marked Cancelled

`state` · trigger `on_discard and on_cancel` · applies to Sales Forecast · confidence high

Discarding a draft Sales Forecast or cancelling a submitted one writes the status Cancelled directly to the stored record. Nothing else is changed by these events in the forecast itself.

**Evidence** [sales_forecast.py L87–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L87-L88) `SalesForecast.on_discard`; [sales_forecast.py L90–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L90-L91) `SalesForecast.on_cancel`

**Tests cited** `TestSalesForecastIntegration.test_status_follows_mps_and_cancel`

---

<a id="e-mfg-bom-plan-647"></a>

### E-MFG-BOM-PLAN-647 · Demand rows generated per selected item and period

`calculation` · trigger `called-by: SalesForecast.generate_demand` · applies to Sales Forecast · confidence high

For every selected item, in order, one demand row is created for each period index from 0 up to the number of periods minus one. The delivery date is the From Date plus that many months when the frequency is Monthly, and plus that many weeks otherwise, always computed from the From Date so month-end clamping does not accumulate. Each row gets the item code as selected, the item name, the item's stock unit and a demand quantity of 1.0 as a placeholder for the user to edit. Rows are appended after all are built. With no selected items nothing happens.

**Steps**

1. Stop when `selected_items` is empty.
2. Load item name and stock unit for the selected codes ([E-MFG-BOM-PLAN-648](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-648)).
3. For each selected row and each period index build a row.
4. Append all rows to the demand table.

**Edge cases**

- An item selected twice produces its rows twice.
- A zero or negative period count produces no rows.
- Any quantity entered on a selected-item row and its warehouse are not copied.
- Defaults of the document: frequency Monthly, 6 periods, From Date today.

**Formula**

delivery_date(i) = from_date + i months (Monthly) or from_date + i weeks (otherwise), i = 0 .. demand_number - 1

**Evidence** [sales_forecast.py L93–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L93-L104) `SalesForecast.generate_manual_demand`; [sales_forecast.py L123–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L123-L142) `SalesForecast.generate_manual_demand`; [sales_forecast.json L98–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L98-L156) `<module>`

**Tests cited** `TestSalesForecast.test_generated_dates_start_on_from_date`

---

<a id="e-mfg-bom-plan-648"></a>

### E-MFG-BOM-PLAN-648 · Matching selected item codes to Item records

`defaulting` · trigger `called-by: SalesForecast.generate_demand` · applies to Sales Forecast · confidence high

Item details are loaded in one query for all selected codes and looked up by exact code. When a selected code has no exact match, for example because it differs only in letter case, then on MariaDB an all-ASCII code is first matched case-insensitively against the all-ASCII codes returned. Otherwise, and on other databases, the item is read from the database by the code, so the database collation decides the match. The result is cached for that code. The row keeps the code as the user selected it.

**Edge cases**

- A code that matches no Item at all yields no details, and generation fails with a program error, not a user message.
- Non-ASCII codes are never lower-cased in memory because Unicode case folding can disagree with the database collation.

**Porting notes**

- Depends on the database collation being case-insensitive for item codes on MariaDB; a port must define item code matching explicitly.

**Evidence** [sales_forecast.py L97–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L97-L123) `SalesForecast.generate_manual_demand`

**Tests cited** `TestSalesForecast.test_generate_demand_with_casefold_collision`

---

<a id="e-mfg-bom-plan-649"></a>

### E-MFG-BOM-PLAN-649 · Generate Demand replaces the demand table

`integration` · trigger `api:SalesForecast.generate_demand (form button on a draft)` · applies to Sales Forecast · confidence high

The externally callable Generate Demand action first empties the demand table and then rebuilds it from the selected items ([E-MFG-BOM-PLAN-647](/kb/rules/e-mfg-bom-plan-6/#e-mfg-bom-plan-647)), so manual quantity edits are lost. It does not save; the form is marked as changed and the user saves. The button is shown only on a draft. The framework method runner requires read permission on the document and refuses a stale copy of a saved one.

**Refused when**

- The user lacks read permission on the Sales Forecast: the framework refuses the call.
- The sent document is older than the stored one: the framework refuses the call.

**Edge cases**

- With no selected items the demand table is simply left empty.

**Evidence** [sales_forecast.py L145–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L145-L147) `SalesForecast.generate_demand`; [sales_forecast.js L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.js#L29-L37) `<module>`; [sales_forecast.json L105–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.json#L105-L110) `<module>`; [handler.py L323–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L323-L331) `run_doc_method`

---

<a id="e-mfg-bom-plan-650"></a>

### E-MFG-BOM-PLAN-650 · Period covered by one forecast row

`calculation` · trigger `called-by: MasterProductionSchedule.get_sales_forecast_data and the Material Requirements Planning report (forecast consumption and daily buckets)` · applies to Sales Forecast, Master Production Schedule, Material Requirements Planning Report · confidence high

A forecast row covers a period that starts on its delivery date and ends before an exclusive end date: the start plus one calendar month when the frequency is Monthly, and the start plus 7 days for any other frequency. The Master Production Schedule takes the day before the end date as the last day of the period.

**Edge cases**

- Month arithmetic is calendar based and clamps to the end of shorter months, so periods of month-end dates can differ in length and need not abut.

**Formula**

period = [delivery_date, delivery_date + 1 month) if Monthly else [delivery_date, delivery_date + 7 days)

**Evidence** [sales_forecast.py L150–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L150-L156) `get_forecast_period`; [master_production_schedule.py L134–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L134-L136) `MasterProductionSchedule.get_sales_forecast_data`; [material_requirements_planning_report.py L1260–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1260-L1275) `MaterialRequirementsPlanningReport.consume_forecast`; [material_requirements_planning_report.py L1437–1449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.py#L1437-L1449) `convert_to_daily_bucket_data`

---

<a id="e-mfg-bom-plan-651"></a>

### E-MFG-BOM-PLAN-651 · Master Production Schedule can be created only from a submitted Planned forecast

`validation` · trigger `api:erpnext.manufacturing.doctype.sales_forecast.sales_forecast.create_mps` · applies to Sales Forecast, Master Production Schedule · confidence high

The Create MPS action maps a Sales Forecast into a new, unsaved Master Production Schedule. The forecast must be submitted and have status Planned. The caller needs permission to read the forecast and to create the schedule. The schedule gets `sales_forecast` set to the forecast name, its From Date copied, and other fields of the same name carried over by the framework mapper; neither the demand rows nor the selected items are copied directly. The form shows the button only for a submitted Planned forecast.

**Refused when**

- The forecast is not submitted: mapping is refused.
- The forecast status is not Planned (for example a schedule already exists): mapping is refused.
- The user may not read the forecast or create a schedule: the framework refuses.

**Edge cases**

- Two drafts can be mapped before either is saved; the second save is refused by the schedule's own one-per-forecast check.
- When an existing schedule is passed as the target document, the forecast is mapped into it instead of a new one.

**Evidence** [sales_forecast.py L180–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L180-L197) `create_mps`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [mapper.py L179–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L179-L184) `map_doc`; [sales_forecast.js L40–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.js#L40-L53) `<module>`; [mapper.py L86–90](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L86-L90) `get_mapped_doc`

**Tests cited** `TestSalesForecastIntegration.test_status_follows_mps_and_cancel`, `TestSalesForecastIntegration.test_second_mps_draft_of_a_forecast_is_refused`

---

<a id="e-mfg-bom-plan-652"></a>

### E-MFG-BOM-PLAN-652 · New schedule from a forecast is filled with its items, end date and actual demand

`defaulting` · trigger `called-by: create_mps (post-mapping step)` · applies to Master Production Schedule, Sales Forecast · confidence high

After mapping, the schedule's naming series is set to MPS.YY.-.######. The distinct item codes of the forecast demand rows, in first-appearance order, are added to the schedule's selected items; the forecast's own selected-items table is not used. The end date is then derived: the latest last day of the forecast periods of those items. Finally the actual demand (open orders) is fetched into the schedule items. The schedule items hold actual demand only; the forecast is applied by the requirements planning report. When no demand is found an informational notice points the user to View MRP. A new schedule is returned unsaved; fetching the demand into an already saved target schedule saves it.

**Steps**

1. Set the naming series.
2. Append one selected item per distinct code.
3. Set `to_date` to the maximum of existing item dates and, when `to_date` is empty, the forecast period end dates.
4. Fetch actual demand.
5. Show the notice when there are no items.

**Refused when**

- No open sales orders were found: an informational notice, not a refusal.

**Edge cases**

- A forecast without demand rows gives no selected items and no end date from this step.

**Evidence** [sales_forecast.py L161–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L161-L178) `create_mps.postprocess`; [sales_forecast.py L180–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L180-L195) `create_mps`; [master_production_schedule.py L114–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L114-L122) `MasterProductionSchedule.set_to_date`; [master_production_schedule.py L126–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L126-L136) `MasterProductionSchedule.get_sales_forecast_data`; [master_production_schedule.py L53–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L53-L68) `MasterProductionSchedule.get_actual_demand`

**Tests cited** `TestSalesForecastIntegration.test_mps_to_date_covers_the_last_forecast_period`

---

<a id="e-mfg-bom-plan-653"></a>

### E-MFG-BOM-PLAN-653 · Forecast status follows the existence of a schedule

`state` · trigger `on_update and after_delete of Master Production Schedule` · applies to Sales Forecast, Master Production Schedule · confidence high

Whenever a Master Production Schedule is saved or deleted, the linked Sales Forecast is set to MPS Generated if any schedule refers to it, and to Planned otherwise. When a save changes the linked forecast, the previous one is re-evaluated too. Nothing is done when there is no forecast or the forecast is not submitted, so a Cancelled or draft forecast keeps its status.

**Evidence** [sales_forecast.py L200–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sales_forecast/sales_forecast.py#L200-L209) `update_sales_forecast_status`; [master_production_schedule.py L537–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L537-L542) `MasterProductionSchedule.on_update`; [master_production_schedule.py L544–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/master_production_schedule/master_production_schedule.py#L544-L545) `MasterProductionSchedule.after_delete`

**Tests cited** `TestSalesForecastIntegration.test_status_follows_mps_and_cancel`

---
