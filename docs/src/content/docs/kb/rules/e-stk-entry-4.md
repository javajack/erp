---
title: "E-STK-ENTRY: rules 361 to 461"
description: "Rule catalogue for Stock entry, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Stock entry](/kb/inventory/e-stk-entry/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-entry-361"></a>

### E-STK-ENTRY-361 · Rebuild order output and transfers

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Recompute loss from submitted Manufacture headers for the order. With a submitted order and plan lock the plan row and previous order loss, validating the plan before persisting a lower loss. Sum finished detail stock quantities of submitted ordinary Manufacture entries into production. Separately sum header completion of submitted ordinary and additional manufacturing transfers, excluding corrective cards and including rows with no card. This aggregation does not negate returns.

**Conditions**

- [E-STK-ENTRY-155](/kb/rules/e-stk-entry-2/#e-stk-entry-155) requests quantity refresh with nonzero completion and no semi-finished tracking. Skip both transfer totals when operations exist and transfers are against Job Card.

**Refused when**

- With a production plan, recording a process loss lower than before is refused when the order quantity after loss exceeds what the plan row still allows: the row quantity before planned loss times (1 + overproduction allowance / 100), less what other work orders commit, rounded up to the unit and then at quantity precision.

**Edge cases**

- The summed transfer figure written here is recomputed again by the status refresh of [E-STK-ENTRY-363](/kb/rules/e-stk-entry-4/#e-stk-entry-363), which can replace it with a value derived from the item quantities actually transferred.

**Formula**

Each aggregate uses the sum of the qualifying quantities with numeric zero for a missing sum.

**Evidence** [stock_entry.py L3871–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3871-L3886) `StockEntry.update_work_order`; [work_order.py L1067–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1067-L1096) `WorkOrder.update_work_order_qty`; [work_order.py L1184–1211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1184-L1211) `WorkOrder.get_transferred_or_manufactured_qty`; [work_order.py L1213–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1213-L1227) `WorkOrder.set_process_loss_qty`; [work_order.py L1237–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1237-L1250) `WorkOrder._process_loss_qty`; [work_order_quantities.py L25–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/work_order_quantities.py#L25-L62) `ProductionPlanWorkOrderQuantities.validate_work_order`

**Tests cited** `TestStockEntry.test_work_order`, `TestStockEntry.test_work_order_manufacture_with_material_consumption`

---

<a id="e-stk-entry-362"></a>

### E-STK-ENTRY-362 · Enforce cumulative order limits

`validation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For each [E-STK-ENTRY-361](/kb/rules/e-stk-entry-4/#e-stk-entry-361) total compare against the target plus the order quantity times the applicable percentage, rounding both sides at the destination field precision. Include loss only when testing production. Persist each accepted field. Validate plan production when linked, propagate sales order balances including the direct sales row outside subassembly production, and refresh subassembly and plan status. Finally check combined transfers when the additional amount is truthy.

**Conditions**

- The quantity refresh runs for ordinary production. The combined check uses order quantity precision on the difference.

**Steps**

1. The target of an order is its quantity plus its process loss when the order is completed on the basis of Manufactured Qty, and its quantity alone otherwise.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order` governs production. For transfers a nonzero `transfer_extra_materials_percentage` supersedes it and alone supplies the combined allowance.

**Refused when**

- Reject any rounded total above its ceiling and report order, quantity and limit.
- Reject rounded production below rounded disassembly and direct cancellation of recovery first.
- Reject a negative rounded combined allowance remainder and identify the extra transfer setting.
- With a production plan, the produced result is refused when the order quantity after process loss exceeds the plan row's remaining allowance (see [E-STK-ENTRY-361](/kb/rules/e-stk-entry-4/#e-stk-entry-361)).

**Formula**

Ceiling = target + order quantity × applicable percentage / 100.

**Evidence** [stock_entry.py L3871–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3871-L3886) `StockEntry.update_work_order`; [work_order.py L1075–1138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1075-L1138) `WorkOrder.update_work_order_qty`; [work_order.py L1140–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1140-L1159) `WorkOrder.validate_additional_transferred_qty`; [work_order.py L1161–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1161-L1169) `WorkOrder.validate_produced_qty_covers_disassembly`; [work_order.py L231–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L231-L233) `WorkOrder.target_qty`

---

<a id="e-stk-entry-363"></a>

### E-STK-ENTRY-363 · Work order status after movement

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Refresh transfer coverage on a submitted order and retain Closed. For an active order start at Not Started. Positive transfer coverage, [E-STK-ENTRY-364](/kb/rules/e-stk-entry-4/#e-stk-entry-364) activity or partial production with skipped transfer makes it In Process. Separately round production and loss at production precision, round their sum again and mark Completed when at least the rounded target. An unfinished order with any nonpending operation becomes In Process.

**Conditions**

- The linked submitted order passed [E-STK-ENTRY-152](/kb/rules/e-stk-entry-2/#e-stk-entry-152).

**Steps**

1. While still Not Started with reservation enabled and any reserved or subcontracted quantity, choose Stock Partially Reserved if any required less subcontracted and reserved amount rounds positive at requirement precision. Otherwise choose Stock Reserved.
2. Persist a changed state and refresh requirements. For reserving submitted orders reload and recompute, locking the saved status before writing only if unchanged since reload and neither Stopped nor Closed.
3. The transfer coverage refresh is skipped when transfer is skipped or material is transferred against Job Card with operations. If the summed header transfer quantity is nonzero and no transfer lacks a for-quantity, it is used; otherwise take the smallest ratio of transferred to required quantity over required items included in manufacturing, times the order quantity, capped at the target, but not below the header sum, rounded at field precision.
4. Refreshing requirements recomputes returned, consumed and transferred quantities with their reservations, the bins' production reservation and the inward order allocation.

**Refused when**

- The requirement refresh refuses when a requirement's consumed quantity would exceed its reserved quantity.

**Evidence** [stock_entry.py L3871–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3871-L3886) `StockEntry.update_work_order`; [work_order.py L918–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L918-L938) `WorkOrder.update_status`; [work_order.py L940–984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L940-L984) `WorkOrder.get_status`; [work_order.py L986–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L986-L994) `WorkOrder.refresh_status`; [work_order.py L997–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L997-L1001) `WorkOrder.get_unreserved_qty`; [work_order.py L2332–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2332-L2335) `WorkOrder.refresh_material_transferred_for_manufacturing`; [work_order.py L2440–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2440-L2471) `WorkOrder.recompute_material_transferred_for_manufacturing`; [work_order.py L2162–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2162-L2177) `WorkOrder.update_required_items`; [work_order.py L2759–2767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2759-L2767) `WorkOrder.validate_reserved_qty`

**Tests cited** `TestStockEntry.test_work_order`

---

<a id="e-stk-entry-364"></a>

### E-STK-ENTRY-364 · Production activity without completed coverage

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For the order’s submitted manufacturing transfers sum all details of nonreturns with nonnull pick list or any detail having a nonnull material request. Subtract all returned transfer detail quantities on the order, regardless of request or pick. A positive difference or the existence of any submitted Material Consumption for Manufacture on that order indicates activity.

**Conditions**

- The active order status evaluation needs evidence beyond a positive transferred production quantity.

**Formula**

Activity quantity = sum of qualifying converted transfers − sum of converted returns.

**Evidence** [stock_entry.py L3871–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3871-L3886) `StockEntry.update_work_order`; [work_order.py L953–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L953-L958) `WorkOrder.get_status`; [work_order.py L1003–1052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1003-L1052) `WorkOrder._has_transferred_material`; [work_order.py L1054–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1054-L1065) `WorkOrder._has_consumed_material`

**Tests cited** `TestStockEntry.test_work_order_manufacture_with_material_consumption`

---

<a id="e-stk-entry-365"></a>

### E-STK-ENTRY-365 · Work order reservation origin

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Skip new reservations on returns. Reload the voucher and for manufacturing transfers group by actual item, using the order requirement matched by original or actual code. Retain the first destination and originating row, sum stock quantities and collect bundle references, appending only populated later bundles. For Manufacture use [E-STK-ENTRY-366](/kb/rules/e-stk-entry-4/#e-stk-entry-366). Send nonempty groups to the order reservation service with notifications enabled and transfer mode off for reservation creation.

**Conditions**

- [E-STK-ENTRY-157](/kb/rules/e-stk-entry-2/#e-stk-entry-157) permits reservation processing.

**Steps**

1. On reversal fetch submitted reservations by originating voucher name and its detail names, cancel each ignoring permissions and, if any existed, reload the order and persist its recomputed status.

**Evidence** [stock_entry.py L3895–3901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3895-L3901) `StockEntry.make_stock_reserve_for_wip_and_fg`; [stock_entry.py L3903–3909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3903-L3909) `StockEntry.skips_finished_good_reservation`; [stock_entry.py L4022–4028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4022-L4028) `StockEntry.cancel_stock_reserve_for_wip_and_fg`; [stock_entry.py L4030–4038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4030-L4038) `StockEntry.is_stock_reserve_for_work_order`; [work_order.py L2885–2906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2885-L2906) `WorkOrder.set_reserved_qty_for_wip_and_fg`; [work_order.py L2908–2933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2908-L2933) `WorkOrder.get_list_of_materials_for_reservation`; [work_order.py L3177–3194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3177-L3194) `WorkOrder.cancel_reserved_qty_for_wip_and_fg`

---

<a id="e-stk-entry-366"></a>

### E-STK-ENTRY-366 · Allocate finished receipts to demand

`calculation` · trigger `on_submit` · applies to Stock Entry · confidence high

Select demand first for a production plan subassembly, then an inward order, then an intermediate job card, otherwise sales. A card making the order product gives no card reservation. For each demand in result order round the gap at reservation precision and skip nonpositive gaps. Use its warehouse except that a work order skipping transfer and issuing from work in progress uses its work-in-progress warehouse.

**Conditions**

- The eligible nonreturn Manufacture path in [E-STK-ENTRY-365](/kb/rules/e-stk-entry-4/#e-stk-entry-365) has a demand source.

**Steps**

1. For each finished receipt in document order with matching item and populated matching target, take the lesser of remaining positive gap and unallocated stock on that row. Round both residuals at reservation precision.
2. Group by demand detail, retaining the first origin detail, target and bundle. Later shares increase the quantity only.

**Formula**

Gap = stock need − already reserved − delivered × conversion factor defaulting to one.

**Evidence** [stock_entry.py L3895–3901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3895-L3901) `StockEntry.make_stock_reserve_for_wip_and_fg`; [stock_entry.py L3903–3909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3903-L3909) `StockEntry.skips_finished_good_reservation`; [work_order.py L2935–3005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2935-L3005) `WorkOrder.get_finished_goods_for_reservation`

---

<a id="e-stk-entry-367"></a>

### E-STK-ENTRY-367 · Internal reservation demand

`calculation` · trigger `on_submit` · applies to Stock Entry · confidence high

For a subassembly use requirements for the production item on submitted nonclosed work orders in the same plan with a different subassembly reference, treating null as blank. Use required, reserved and transferred quantities and the source warehouse. For inward demand select the submitted linked inward item, using quantity, produced and delivered amounts and delivery warehouse.

**Conditions**

- [E-STK-ENTRY-366](/kb/rules/e-stk-entry-4/#e-stk-entry-366) selects a nonsales path.

**Steps**

1. For a card use the first entry row matching the intermediate output. Find its order requirement by parent and item. Subtract submitted Reserved reservations matching order name, requirement, item and target from entered quantity. Use a positive remainder as demand with zero reserved and delivered amounts, otherwise return no demand.

**Edge cases**

- For inward demand the item's produced quantity (`produced_qty`) is treated as the quantity already reserved.
- The card demand starts from the row quantity in the entry unit (`qty`), not the stock quantity.

**Formula**

Card demand = entered quantity − sum of qualifying reservations.

**Evidence** [stock_entry.py L3895–3901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3895-L3901) `StockEntry.make_stock_reserve_for_wip_and_fg`; [stock_entry.py L3903–3909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3903-L3909) `StockEntry.skips_finished_good_reservation`; [work_order.py L3007–3052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3007-L3052) `WorkOrder.get_items_to_reserve_for_job_card`; [work_order.py L3054–3088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3054-L3088) `WorkOrder.get_wo_details`; [work_order.py L3090–3107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3090-L3107) `WorkOrder.get_scio_details`

---

<a id="e-stk-entry-368"></a>

### E-STK-ENTRY-368 · Sales reservation demand

`integration` · trigger `on_submit` · applies to Stock Entry · confidence high

Skip Closed sales orders. Fetch submitted order items then submitted packed rows of the sales order matching the production item, each group by ascending index. Prefer the production plan item’s packed link over the work order’s sales item. When specified restrict ordinary rows by name and packed rows by name or parent detail. For packed demand use packed quantity, order reservation balances and delivered quantities by packed name.

**Conditions**

- [E-STK-ENTRY-366](/kb/rules/e-stk-entry-4/#e-stk-entry-366) selects the sales path.

**Evidence** [stock_entry.py L3895–3901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3895-L3901) `StockEntry.make_stock_reserve_for_wip_and_fg`; [stock_entry.py L3903–3909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3903-L3909) `StockEntry.skips_finished_good_reservation`; [work_order.py L3109–3114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3109-L3114) `WorkOrder.get_so_details`; [work_order.py L3116–3132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3116-L3132) `WorkOrder.get_sales_order_rows`; [work_order.py L3134–3141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3134-L3141) `WorkOrder.get_sales_order_row`; [work_order.py L3143–3153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3143-L3153) `WorkOrder.set_packed_item_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-369"></a>

### E-STK-ENTRY-369 · Release indirect work order quantities

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Collect subcontracted cards for each [E-STK-ENTRY-163](/kb/rules/e-stk-entry-2/#e-stk-entry-163) order and the parent purchase and subcontract orders of their items. Sum converted quantities from submitted dispatches linked to either set by actual item and nonnull source, using zero with no links. Visit submitted Work Order reservations by creation, skipping serial and batch reservations. Allocate sent quantities per item and warehouse, reducing the pool even when the stored amount already agrees.

**Conditions**

- The dispatch or its cancellation affects a reserving work order.

**Steps**

1. Persist changed transferred quantities without updating modification time. Refresh reservation status, bin and voucher quantities. Reload the order and refresh its status.

**Formula**

Transferred balance = maximum of zero and minimum of remaining sent quantity and reserved less consumed and delivered.

**Evidence** [stock_entry.py L4054–4063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4054-L4063) `StockEntry.update_wo_reservation_for_subcontracting`; [stock_entry.py L4065–4098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4065-L4098) `StockEntry.get_reserved_work_orders_for_subcontracting`; [work_order.py L3196–3242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3196-L3242) `WorkOrder.release_reserved_qty_for_subcontract_transfer`; [work_order.py L3244–3290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3244-L3290) `WorkOrder._subcontract_transferred_qty_by_item`

---

<a id="e-stk-entry-370"></a>

### E-STK-ENTRY-370 · Customer receipt identity

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For rows missing `scio_detail` fetch submitted received items of the inward order whose finished references are among the requested ones. Assign the last returned name per material and finished reference, with no explicit ordering. Check every line for customer supply and unique attribution.

**Conditions**

- Receive from Customer has an inward order.

**Refused when**

- Reject an item without the customer-provided flag and identify the row and item.
- Reject a repeated populated received detail as a duplicate receipt line.
- Reject a code differing from the referenced raw item and advise adding a row instead.
- Reject duplicate unlinked pairs of raw material and finished reference and identify the combination.
- Reject an unlinked item lacking its finished reference and request the intended finished product.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L20-L27) `SubcontractingInwardController.validate_subcontracting_inward`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`; [subcontracting_inward_controller.py L69–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L69-L128) `SubcontractingInwardController.validate_material_receipt`; [subcontracting_inward_controller.py L131–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L131-L148) `SubcontractingInwardController.set_scio_detail_for_received_items`

---

<a id="e-stk-entry-371"></a>

### E-STK-ENTRY-371 · Inward order return limits

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For each return row match the cached raw code on the received item, falling back to the inward order product code. Accumulate converted quantities by inward detail. Round each side at the current detail’s stock quantity precision.

**Conditions**

- An inward order is linked to Return Raw Material to Customer or Subcontracting Return.

**Refused when**

- Refuse a missing inward detail and identify the row as outside the order.
- Reject a different item code and prohibit changing it.
- For raw materials refuse prior returned plus cumulative return above received less work order quantity and report insufficient availability.
- For products refuse cumulative return above delivered less already returned and report insufficient returnable stock.

**Edge cases**

- A row linked to a secondary-output row of the inward order matches neither the received-item nor the finished-item table and is refused as an item mismatch.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`; [subcontracting_inward_controller.py L150–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L150-L204) `SubcontractingInwardController.validate_returns`

---

<a id="e-stk-entry-372"></a>

### E-STK-ENTRY-372 · Customer material transfer limits

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Check only customer-provided items. Load submitted customer-provided Work Order Items of the linked work order indexed by code, last match winning. Sum current converted quantities by code and round the prior plus current transfers and the larger of required and reserved amounts at the current row’s stock precision.

**Conditions**

- Material Transfer for Manufacture has an inward order.

**Refused when**

- Reject a source differing from the inward customer warehouse and identify the required warehouse.
- Reject a cumulative total above that larger amount and report excess consumption against the order.
- Reject any customer input absent from the work order and identify both.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`; [subcontracting_inward_controller.py L206–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L206-L262) `SubcontractingInwardController.validate_material_transfer`

---

<a id="e-stk-entry-373"></a>

### E-STK-ENTRY-373 · Customer material direct consumption

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Check the first finished destination against the work order finished warehouse. For customer-provided rows without finished flag, secondary type or valuation type, when the order skips transfer fetch submitted received materials by inward parent, work order inward product reference and material codes. Keep the last balance per code. Accumulate stock quantities per item and compare prior plus current consumption to received less returned, rounding both at each detail’s stock precision.

**Conditions**

- Manufacture has an inward order. Only the material checks require skipped transfer.

**Refused when**

- Reject a different finished destination. The formatting of the intended order warehouse diagnostic uses an unavailable argument index.
- Reject consumption above the net receipt and identify the customer item.
- Reject a source differing from the customer warehouse and identify the required location.
- Reject a missing customer input and identify the inward order.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L57–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L57-L67) `SubcontractingInwardController.validate_inward_order`; [subcontracting_inward_controller.py L264–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L264-L350) `SubcontractingInwardController.validate_manufacture`

---

<a id="e-stk-entry-374"></a>

### E-STK-ENTRY-374 · Customer material consumption after transfer

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For the customer inputs of [E-STK-ENTRY-373](/kb/rules/e-stk-entry-4/#e-stk-entry-373) when transfer is required, index submitted customer-provided Work Order Items by code for this work order, retaining the last result. Accumulate current stock quantities per code. Compare prior consumption plus this running amount to transferred quantity, rounding both at row stock precision.

**Conditions**

- Manufacture has an inward order and transfer is required.

**Refused when**

- Refuse consumption above transfers and identify the item and work order.
- Refuse an input absent from the work order and identify both.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L277–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L277-L289) `SubcontractingInwardController.validate_manufacture`; [subcontracting_inward_controller.py L351–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L351-L389) `SubcontractingInwardController.validate_manufacture`

---

<a id="e-stk-entry-375"></a>

### E-STK-ENTRY-375 · Customer material cost outside stock valuation

`calculation` · trigger `validate` · applies to Stock Entry · confidence high

After ordinary pricing, for inward-linked Subcontracting Delivery, Subcontracting Return or Manufacture enable zero valuation on a finished, secondary or valuation row whose valuation rate equals zero. At the end of validation for Receive from Customer set every valuation rate to zero and store the separate customer cost. The latter step has no order-link guard and does not recompute the amount.

**Conditions**

- The purpose and link conditions for the respective update hold.

**Formula**

Customer cost = basic rate + additional cost / stock quantity, rounding the result at basic rate precision.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L20-L27) `SubcontractingInwardController.validate_subcontracting_inward`; [subcontracting_inward_controller.py L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L391-L398) `SubcontractingInwardController.set_allow_zero_valuation_rate`; [subcontracting_inward_controller.py L633–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L633-L639) `SubcontractingInwardController.update_customer_provided_item_cost`

---

<a id="e-stk-entry-376"></a>

### E-STK-ENTRY-376 · Inward order warehouse check

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Require the row source or fallback target to equal the inward order’s cached customer warehouse. In the manufacturing transfer case skip items without the customer-provided flag.

**Conditions**

- An inward order is linked on Receive from Customer, Return Raw Material to Customer or Material Transfer for Manufacture.

**Refused when**

- On mismatch with a target report the required target warehouse, even when source was compared.
- On mismatch without a target report the required source warehouse.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L400–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L400-L427) `SubcontractingInwardController.validate_warehouse_`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-377"></a>

### E-STK-ENTRY-377 · Inward reservation tracking membership

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Join submitted reservations by voucher detail to tracking children. On Subcontracting Return retain positive delivered quantities and aggregate full quantities by batch. For delivery and raw return retain unequal child and delivered quantities and aggregate their differences. Retain distinct populated serials. Compare distinct bundle names from tracking children, or parsed direct serials and the direct batch when there is no bundle, against this pool.

**Conditions**

- An inward order is linked to Return Raw Material to Customer, Subcontracting Delivery or Subcontracting Return.

**Refused when**

- Reject serials outside the eligible pool and list the invalid serials.
- Reject batches outside the eligible keys and list the invalid batches.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L429–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L429-L462) `SubcontractingInwardController.validate_serial_batch_for_return_or_delivery`; [subcontracting_inward_controller.py L516–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L516-L541) `SubcontractingInwardController.get_serial_nos_and_batches_from_sres`; [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`

---

<a id="e-stk-entry-378"></a>

### E-STK-ENTRY-378 · Outstanding delivered batch quantities

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Use absolute batch quantities from each bundle or converted quantity for the direct batch. Ignore unbatched rows. For referenced inward details sum signed tracking quantities on submitted deliveries and returns joined through bundles, negating each group by detail and batch. In row order round the open amount at stock precision, defaulting to zero, then subtract the current unrounded quantity for the next comparison.

**Conditions**

- Subcontracting Return has a linked inward order and at least one batch.

**Refused when**

- Reject a current quantity rounding above the rounded open amount and identify batch, order and remaining return quantity.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L464–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L464-L493) `SubcontractingInwardController.validate_returned_batch_qty`; [subcontracting_inward_controller.py L495–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L495-L514) `SubcontractingInwardController.get_unreturned_batch_qty`; [subcontracting_inward_controller.py L1342–1347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1342-L1347) `get_batch_qty_of_row`

---

<a id="e-stk-entry-379"></a>

### E-STK-ENTRY-379 · Inward order delivery limits

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Accumulate converted quantities per inward detail. For a submitted primary detail use produced quantity when below ordered or when overproduction delivery is allowed, otherwise use ordered quantity. Subtract delivered quantity. Without a matching primary detail take the first submitted secondary detail balance of produced less delivered. Round both cumulative demand and balance at row stock precision.

**Conditions**

- Purpose is Subcontracting Delivery with save or submit action.

**Settings**

- Selling Settings `allow_delivery_of_overproduced_qty` defaults off and permits the full produced quantity when enabled.

**Refused when**

- Reject a missing inward detail and identify the item outside the order.
- Reject cumulative delivery above the limit and show item, allowed amount, stock unit and order.

**Edge cases**

- The secondary lookup assumes a result exists.

**Evidence** [stock_entry.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L461-L461) `StockEntry.validate`; [subcontracting_inward_controller.py L543–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L543-L546) `SubcontractingInwardController.validate_delivery`; [subcontracting_inward_controller.py L562–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L562-L631) `SubcontractingInwardController.validate_delivery_on_save`; [selling_settings.json L277–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L277-L283) `<module>`

---

<a id="e-stk-entry-380"></a>

### E-STK-ENTRY-380 · Inward order product movements

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

On Manufacture with a work order inward product reference, write the sums of production and loss from all submitted work orders referencing that detail. For Subcontracting Delivery or Subcontracting Return group by inward detail and by primary or secondary child type, choosing secondary for either secondary or valuation type. Add the signed stock total to delivered or returned quantity respectively. For Return Raw Material to Customer with an inward order accumulate signed stock quantities by received detail and increment its returned quantity without updating modification time.

**Conditions**

- The entry has one of the indicated purposes and the corresponding references.

**Formula**

Signed quantity is positive on submission and negative on cancellation.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L36–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L36-L44) `SubcontractingInwardController.on_cancel_subcontracting_inward`; [subcontracting_inward_controller.py L29–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L29-L34) `SubcontractingInwardController.on_submit_subcontracting_inward`; [subcontracting_inward_controller.py L744–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L744-L773) `SubcontractingInwardController.update_inward_order_item`; [subcontracting_inward_controller.py L775–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L799) `SubcontractingInwardController.update_inward_order_received_items`; [subcontracting_inward_order_item.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.py#L39-L52) `SubcontractingInwardOrderItem.update_manufacturing_qty_fields`

---

<a id="e-stk-entry-381"></a>

### E-STK-ENTRY-381 · Protect customer commitments

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence high

After refreshing inward product balances compare linked Manufacture output against delivery for the work order product. For Subcontracting Delivery outside save and submit actions check each row lacking both secondary and valuation types. On Receive from Customer check each linked received material without explicit rounding.

**Conditions**

- The entry is being cancelled under the indicated purpose.

**Refused when**

- Reject Manufacture cancellation if updated production is below delivered quantity and explain the commitment.
- Reject delivery cancellation if returned exceeds delivered quantity and identify the product.
- Reject receipt cancellation if received less returned less this row’s stock quantity is below work order quantity and identify the allocated material.

**Evidence** [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L36–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L36-L44) `SubcontractingInwardController.on_cancel_subcontracting_inward`; [subcontracting_inward_controller.py L543–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L543-L560) `SubcontractingInwardController.validate_delivery`; [subcontracting_inward_controller.py L641–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L641-L657) `SubcontractingInwardController.validate_receive_from_customer_cancel`; [subcontracting_inward_controller.py L659–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L659-L672) `SubcontractingInwardController.validate_manufacture_entry_cancel`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-382"></a>

### E-STK-ENTRY-382 · Protect secondary deliveries and billed inputs

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence high

Total secondary or valuation stock by item and destination. Index submitted noncustomer received items by inward order and product reference, keying additional items by warehouse and ordinary items by code alone. For each nonfinished secondary or valuation row compare submitted secondary deliveries for its code, target and product reference to remaining production at row stock precision. For other nonfinished rows accumulate stock by item and source with fallback to the warehouse-free key.

**Conditions**

- An inward-linked Manufacture is being cancelled. Comparisons require a matching order row.

**Refused when**

- Reject delivery above production less all matching secondary stock being cancelled and identify the secondary item.
- Reject billed less returned above the larger of required and consumed less accumulated cancellation quantities, both rounded at received item consumption precision, and identify the billed input.

**Evidence** [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L659–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L659-L666) `SubcontractingInwardController.validate_manufacture_entry_cancel`; [subcontracting_inward_controller.py L674–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L674-L742) `SubcontractingInwardController.validate_manufacture_entry_cancel`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-383"></a>

### E-STK-ENTRY-383 · Add customer receipt requirements

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For an unlinked line create an additional customer-provided received item at the next child count plus one position. Use the order, raw code, stock unit, target, converted quantity received, separate customer cost and referenced finished detail and product. Initialize consumed, work order and returned quantities to zero. Insert ignoring permissions, submit and write its name back to `scio_detail`. Existing links use [E-STK-ENTRY-384](/kb/rules/e-stk-entry-4/#e-stk-entry-384).

**Conditions**

- Receive from Customer has an inward order and the row has no received detail.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L775–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L779) `SubcontractingInwardController.update_inward_order_received_items`; [subcontracting_inward_controller.py L801–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L801-L836) `SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt`

---

<a id="e-stk-entry-384"></a>

### E-STK-ENTRY-384 · Customer material weighted cost

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Retain the last quantity and customer cost per linked detail. Select submitted received items by these names and parent order. Use positive converted quantity on submission and its negative on cancellation. Increase received quantity by that signed amount and reprice the unreturned unconsumed balance. Delete a row with neither requirement nor new receipts ignoring permissions, otherwise bulk write rate and quantity without changing modification time.

**Conditions**

- Linked customer receipt rows resolve to submitted order details.

**Formula**

Old balance = received − returned − consumed. New rate = (old rate × old balance + customer cost × signed amount) / (old balance + signed amount), rounded at `customer_provided_item_cost` precision for a positive new balance or zero otherwise.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L801–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L801-L807) `SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt`; [subcontracting_inward_controller.py L838–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L838-L888) `SubcontractingInwardController.update_inward_order_received_items_for_raw_materials_receipt`

---

<a id="e-stk-entry-385"></a>

### E-STK-ENTRY-385 · Attribute inward manufacturing inputs

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Group nonfinished inputs lacking secondary and valuation type by item and customer warehouse for customer materials or source otherwise. Add converted quantities on submission and subtract on cancellation. Select submitted received items for the inward order and work order product reference with matching codes and selected or null warehouses. Apply exact warehouse amounts first in priority. A warehouse-free record takes every still-unused pair of that code without a dedicated record.

**Conditions**

- Manufacture has an inward order. Existing detail updates require a nonempty result.

**Steps**

1. Delete zero-consumption additional noncustomer rows ignoring permissions. Bulk write other balances without changing modification time.

**Edge cases**

- The input key unpacking assumes a nonempty input set.

**Formula**

New consumption = prior consumption + assigned signed quantity, rounded at received consumption precision.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L775-L781) `SubcontractingInwardController.update_inward_order_received_items`; [subcontracting_inward_controller.py L890–970](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L890-L970) `SubcontractingInwardController.update_inward_order_received_items_for_manufacture`

---

<a id="e-stk-entry-386"></a>

### E-STK-ENTRY-386 · Create additional inward inputs

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For each uncovered item and warehouse pair from [E-STK-ENTRY-385](/kb/rules/e-stk-entry-4/#e-stk-entry-385) skip customer materials and otherwise create an additional received detail. Use the first finished code, work order product reference, item stock unit, warehouse, zero requirement and signed consumption rounded at received consumption precision. Append at order child count plus one, insert ignoring permissions and submit.

**Conditions**

- The existing received-item query returned at least one row and a noncustomer pair remains uncovered.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L938–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L938-L941) `SubcontractingInwardController.update_inward_order_received_items_for_manufacture`; [subcontracting_inward_controller.py L972–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L972-L1002) `SubcontractingInwardController.update_inward_order_received_items_for_manufacture`

---

<a id="e-stk-entry-387"></a>

### E-STK-ENTRY-387 · Reconcile inward secondary output

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Group secondary or valuation rows by item and destination and round signed stock totals at secondary produced precision. Select submitted secondary items by participating codes and warehouses and work order product reference. Keep the last result by exact pair. For a matching pair delete ignoring permissions if cancellation removes its exact production. Otherwise bulk write updated production without changing modification time.

**Conditions**

- An inward-linked Manufacture contains secondary or valuation rows.

**Steps**

1. For missing pairs use the last matching current detail to append a child at count plus one with the first finished item, reference, secondary code, unit, type, warehouse, signed production and zero deliveries. Insert ignoring permissions and submit.

**Edge cases**

- A missing pair is appended even during cancellation, in which case its production would be the negative signed total.

**Formula**

Updated production = previous production + rounded signed total, with cancellation negative.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1004–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1004-L1096) `SubcontractingInwardController.update_inward_order_secondary_items`

---

<a id="e-stk-entry-388"></a>

### E-STK-ENTRY-388 · Reserve customer receipts

`state` · trigger `on_submit` · applies to Stock Entry · confidence high

Reload each receipt line and submit a reservation for the inward order and received detail. Set voucher, reserved and available quantities to converted stock quantity. Use company, item, stock unit, target or fallback source and cached item tracking flags. Use quantity mode without a bundle, otherwise serial and batch mode with serial, batch, quantity and warehouse copied from each bundle child. Notify after all rows.

**Conditions**

- Purpose is Receive from Customer.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [subcontracting_inward_controller.py L29–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L29-L34) `SubcontractingInwardController.on_submit_subcontracting_inward`; [subcontracting_inward_controller.py L1118–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1118-L1147) `SubcontractingInwardController.create_stock_reservation_entries_for_inward`

---

<a id="e-stk-entry-389"></a>

### E-STK-ENTRY-389 · Adjust customer inputs held for work orders

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

When cancelling a customer receipt or submitting a raw material return, total converted quantity by inward detail. Release unused work order reservations for positive excess over the inward reservation balance, lowering voucher quantity only for receipt cancellation. Then release inward reservations by [E-STK-ENTRY-391](/kb/rules/e-stk-entry-4/#e-stk-entry-391). On cancelling a raw material return first check [E-STK-ENTRY-390](/kb/rules/e-stk-entry-4/#e-stk-entry-390), restore inward reservations and request restoration by the same detail totals. The release and restore rules are [E-STK-ENTRY-439](/kb/rules/e-stk-entry-4/#e-stk-entry-439) and [E-STK-ENTRY-440](/kb/rules/e-stk-entry-4/#e-stk-entry-440).

**Conditions**

- Purpose is Receive from Customer during cancellation or Return Raw Material to Customer during either lifecycle action.

**Evidence** [stock_entry.py L867–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L867-L867) `StockEntry.on_cancel`; [stock_entry.py L817–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L817-L819) `StockEntry.on_submit`; [stock_entry.py L883–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L883-L885) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1098–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1098-L1101) `SubcontractingInwardController.cancel_stock_reservation_entries_for_inward`; [subcontracting_inward_controller.py L1209–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1217) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`; [subcontracting_inward_controller.py L1219–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1219-L1224) `SubcontractingInwardController.get_inward_row_qty`; [subcontracting_inward_controller.py L1226–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1226-L1242) `SubcontractingInwardController.release_unused_work_order_reservations`

---

<a id="e-stk-entry-390"></a>

### E-STK-ENTRY-390 · Protect subsequent customer batch reservations

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence high

Collect batch selections on nonserialized items with inward detail. Read the earliest stock ledger creation for this voucher by type and name. Select later Work Order reservations originating from those details with a left join to their tracking rows. Include submitted reservations and cancelled reservations only with positive combined delivered, transferred and consumed total and a positive child delivery.

**Conditions**

- A raw material return to the customer is being cancelled and eligible batches exist.

**Refused when**

- If a later reservation has no batch or a matching batch for this detail refuse and direct cancellation of the work order first.

**Evidence** [stock_entry.py L883–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L883-L885) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1209–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1214) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`; [subcontracting_inward_controller.py L1149–1173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1149-L1173) `SubcontractingInwardController.validate_no_later_work_order_reservation`; [subcontracting_inward_controller.py L1175–1207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1175-L1207) `SubcontractingInwardController.get_later_work_order_reservations`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-391"></a>

### E-STK-ENTRY-391 · Allocate inward reservation changes

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For tracked rows join submitted reservations for the detail to tracking children filtered by all supplied serial and batch lists. Use oldest creation first on release and newest first on restoration. Set each matched serial child delivered to one on release or zero on restoration, counting its full quantity. For batches alone cap each change at the absolute first matching voucher bundle quantity less previous draws for the batch and at open child quantity on release or delivered on restoration. Add or subtract the draw from child delivery.

**Conditions**

- The release or restoration in [E-STK-ENTRY-389](/kb/rules/e-stk-entry-4/#e-stk-entry-389) applies.

**Steps**

1. For untracked rows use submitted reservations for that detail with positive room, oldest first for either operation. Allocate the lesser of room and remaining converted quantity until filled.
2. Reduce parent reserved quantity by the allocated amount on release or increase it on restoration. Refresh status and reserved bin quantity.

**Formula**

Untracked room = reserved − delivered on release, voucher quantity − reserved on restoration.

**Evidence** [stock_entry.py L867–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L867-L867) `StockEntry.on_cancel`; [stock_entry.py L817–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L817-L819) `StockEntry.on_submit`; [stock_entry.py L883–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L883-L885) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1244–1324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1244-L1324) `SubcontractingInwardController.adjust_inward_reservations`; [subcontracting_inward_controller.py L1326–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1326-L1331) `SubcontractingInwardController.update_inward_reserved_qty`

---

<a id="e-stk-entry-392"></a>

### E-STK-ENTRY-392 · Inward order progress

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

On cancellation clear each populated inward detail link if absent from all received, product and secondary child tables. Reload the linked order for status. For customer inputs sum requirement, receipts, returns and usable receipts capped at requirement per line. For primary output lines sum order quantity, production, loss, deliveries and returns. Store all percentages rounded to 2 places with modification time updates.

**Conditions**

- An inward order is linked.

**Refused when**

- When reopening a Closed inward order reject a Closed or On Hold sales order and identify its status.

**Edge cases**

- Zero denominators give zero only for raw returns, loss and product returns. The ordered and required denominators have no local guard.

**Formula**

Each percentage is 100 times its ratio. Use usable receipts / requirement, raw returns / receipts, production / ordered, loss / production, deliveries / ordered and product returns / deliveries.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L29-L35) `SubcontractingInwardController.on_submit_subcontracting_inward`; [subcontracting_inward_controller.py L36–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L36-L44) `SubcontractingInwardController.on_cancel_subcontracting_inward`; [subcontracting_inward_controller.py L1103–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1103-L1116) `SubcontractingInwardController.remove_reference_for_additional_items`; [subcontracting_inward_controller.py L1333–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1333-L1339) `SubcontractingInwardController.update_inward_order_status`; [subcontracting_inward_order.py L651–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L651-L655) `set_subcontracting_inward_order_status`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [subcontracting_inward_order.py L98–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L98-L130) `SubcontractingInwardOrder.update_status`

---

<a id="e-stk-entry-393"></a>

### E-STK-ENTRY-393 · Inward order status priority

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For a submitted inward order change Draft to Open first. Otherwise test return, delivery and production percentages in that order against at least 100, selecting Returned, Delivered or Produced at the first match. If none qualify select Ongoing for truthy total receipts and Open otherwise. Cancelled orders become Cancelled. Leave draft documents unchanged and persist only a changed status.

**Conditions**

- The linked inward order refresh has no explicit status override.

**Evidence** [stock_entry.py L846–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L846-L846) `StockEntry.on_submit`; [stock_entry.py L896–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L896-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1333–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1333-L1339) `SubcontractingInwardController.update_inward_order_status`; [subcontracting_inward_order.py L651–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L651-L655) `set_subcontracting_inward_order_status`; [subcontracting_inward_order.py L102–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L102-L130) `SubcontractingInwardOrder.update_status`; [subcontracting_inward_order.py L132–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L132-L150) `SubcontractingInwardOrder.update_status`

---

<a id="e-stk-entry-394"></a>

### E-STK-ENTRY-394 · Find reservations used by supplier movements

`integration` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For Subcontracting Delivery update delivered quantities against the inward order and `scio_detail`. For a reserving Send to Subcontractor update transferred quantities against the subcontracting order and `sco_rm_detail` excluding the target warehouse. For a reserving Material Transfer component return use the latter order, detail and transferred field but require the source warehouse. Select submitted reservations for the appropriate voucher type and number by descending reservation basis then ascending creation. Skip empty results.

**Conditions**

- One of the three purposes and its reservation guards applies.

**Edge cases**

- On component return cancellation select by actual item and source instead of supplied detail. Build one cancellation lookup per order, item and source tuple, otherwise per reference, keeping the last row and omitting null keys.

**Evidence** [stock_entry.py L819–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L819-L819) `StockEntry.on_submit`; [stock_entry.py L885–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L885-L885) `StockEntry.on_cancel`; [stock_entry.py L3912–3919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3912-L3919) `StockEntry.is_reserved_components_return`; [stock_controller.py L2520–2569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2520-L2569) `StockController.update_stock_reservation_entries`; [stock_controller.py L2571–2629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2571-L2629) `StockController.update_stock_reservation_entries`

---

<a id="e-stk-entry-395"></a>

### E-STK-ENTRY-395 · Charge supplier reservations

`calculation` · trigger `on_submit` · applies to Stock Entry · confidence high

Start with converted demand. Read bundle serials and sum absolute batch quantities, otherwise parse direct serials and take absolute stock quantity or fallback entered quantity for the direct batch. Visit [E-STK-ENTRY-394](/kb/rules/e-stk-entry-4/#e-stk-entry-394) reservations while demand remains positive. For serialized tracking give each matching open serial child delivered quantity one and remove the serial. For batches take the lesser of child quantity less delivered and remaining matching batch demand, reducing that demand and rounding updated child delivery at its field precision.

**Conditions**

- Submission has matching reservations. Quantity-only reservations use the lesser of open balance and remaining demand.

**Steps**

1. Write tracked children, add the matching amount to the applicable parent field rounded at its precision, persist the parent, refresh the voucher’s reservation, status and bin stock and reduce remaining demand.

**Formula**

Open balance = reserved − delivered − transferred − consumed.

**Evidence** [stock_entry.py L819–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L819-L819) `StockEntry.on_submit`; [stock_controller.py L2625–2696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2625-L2696) `StockController.update_stock_reservation_entries`; [stock_controller.py L3629–3636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3629-L3636) `get_reservation_open_qty`; [selling_controller.py L1659–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1659-L1684) `get_delivered_serial_batch_for_reservation`

---

<a id="e-stk-entry-396"></a>

### E-STK-ENTRY-396 · Reconstruct reservation events

`integration` · trigger `on_cancel` · applies to Stock Entry · confidence high

Join details to nondraft parents and left join their bundle entries. Use minimum stock ledger creation by detail for submission, and maximum for cancelled parents as cancellation time. Order by submission time. For ordinary supplier dispatch and inward delivery take the same purpose, order and matching detail keys. For component returns merge positive consumption on nonreturn supplier receipts with Material Transfer returns having nonblank supply detail, by order, item and warehouse in submission order.

**Conditions**

- [E-STK-ENTRY-394](/kb/rules/e-stk-entry-4/#e-stk-entry-394) is reversing reservation usage.

**Settings**

- The database `reserved_components_return_cutoff` excludes component return events at or before that timestamp when configured.

**Evidence** [stock_entry.py L885–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L885-L885) `StockEntry.on_cancel`; [stock_controller.py L2616–2623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2616-L2623) `StockController.update_stock_reservation_entries`; [stock_controller.py L2760–2767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2760-L2767) `StockController.get_reservation_usage`; [stock_controller.py L2769–2785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2769-L2785) `StockController.get_stock_entry_usage`; [stock_controller.py L2787–2804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2787-L2804) `StockController.get_receipt_consumption`; [stock_controller.py L2806–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2806-L2831) `StockController.get_components_return_usage`; [stock_controller.py L2833–2857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2833-L2857) `StockController.get_usage_query`; [stock_controller.py L3511–3527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3511-L3527) `get_ledger_entry_times`

---

<a id="e-stk-entry-397"></a>

### E-STK-ENTRY-397 · Replay reservation shares

`state` · trigger `on_cancel` · applies to Stock Entry · confidence high

Combine [E-STK-ENTRY-396](/kb/rules/e-stk-entry-4/#e-stk-entry-396) events once per key and detail, collecting serial sets and absolute batch sums. Replace this voucher’s tracking from its lines and add earlier cancelled vouchers’ cancelled outward entries by detail. Zero the affected reservation fields and child deliveries. Replay submission and prior cancellation events by time with submissions first on ties. Only take from reservations created strictly before submission, respecting any supplied detail restriction.

**Conditions**

- The voucher is cancelling reservation usage.

**Steps**

1. Take quantity shares as in [E-STK-ENTRY-395](/kb/rules/e-stk-entry-4/#e-stk-entry-395), matching serials only at zero child delivery and depleting the serial set or batch amounts. Save each share. Reverse its exact amounts at each earlier cancellation and reverse this voucher’s shares last.
2. Round each signed change at its destination field precision. Persist children then parents and refresh voucher balances, status and bins.

**Evidence** [stock_entry.py L885–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L885-L885) `StockEntry.on_cancel`; [stock_controller.py L2698–2722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2698-L2722) `StockController.rebuild_reservation_usage`; [stock_controller.py L2724–2733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2724-L2733) `StockController.set_own_serial_batch_usage`; [stock_controller.py L2735–2757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2735-L2757) `StockController.set_cancelled_serial_batch_usage`; [stock_controller.py L3530–3550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3530-L3550) `group_reservation_usage`; [stock_controller.py L3553–3557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3553-L3557) `add_serial_batch_to_usage`; [stock_controller.py L3560–3576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3560-L3576) `replay_reservation_usage`; [stock_controller.py L3579–3588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3579-L3588) `take_reservation_usage`; [stock_controller.py L3591–3593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3591-L3593) `give_back_reservation_usage`; [stock_controller.py L3596–3616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3596-L3616) `take_reservation_share`; [stock_controller.py L3619–3626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3619-L3626) `apply_reservation_share`

---

<a id="e-stk-entry-398"></a>

### E-STK-ENTRY-398 · Clone tracking for the other warehouse

`state` · trigger `called-by:make_serial_and_batch_bundle_for_transfer,get_sle_for_target_warehouse` · applies to Stock Entry · confidence high

Copy the bundle into draft with the entry company or original company, selected warehouse, requested direction defaulting inward and cancellation off. Clear the detail when voucher type changes and use a blank voucher name for a new or cancelled voucher. Exclude previously received serials. In order subtract each previously used batch amount up to absolute child quantity, rounding remainders at tracking quantity precision and retaining positive rows.

**Conditions**

- [E-STK-ENTRY-138](/kb/rules/e-stk-entry-2/#e-stk-entry-138) or [E-STK-ENTRY-139](/kb/rules/e-stk-entry-2/#e-stk-entry-139) requests a package. Neither call supplies an extra bundle or explicit quantity limits.

**Steps**

1. Renumber from one, set the outward flag and sign absolute quantities and stock value changes negative only for Outward. Copy bundle warehouse, posting instant, voucher and detail, direction and item to children.
2. Refresh incoming rate, quantity and amount with validation and permission bypasses for persistence. Save the requested outward draft, otherwise submit and check future entries outside cancellation. Return the name.

**Edge cases**

- When the copied bundle already has the same voucher type, as on a receipt cloned from another Stock Entry, the old row reference is kept on the copy.
- No check is made here for a copy whose entries were all removed.

**Evidence** [stock_entry.py L3483–3512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3483-L3512) `StockEntry.make_serial_and_batch_bundle_for_transfer`; [stock_entry.py L3514–3514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3514-L3514) `StockEntry.get_serial_batch_received_from_transit`; [stock_entry.py L3550–3561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3550-L3561) `StockEntry.get_sle_for_target_warehouse`; [stock_controller.py L1418–1445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1418-L1445) `StockController.make_package_for_transfer`; [stock_controller.py L3404–3473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3404-L3473) `make_bundle_for_material_transfer`; [stock_controller.py L3476–3490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3476-L3490) `remove_batch_qty`

**Tests cited** `TestStockEntry.test_second_end_transit_maps_only_the_serial_and_batch_still_in_transit`, `TestStockEntry.test_auto_picked_transfer_batches_keep_their_rates`, `TestStockEntry.test_transfer_with_picked_and_auto_picked_rows_keeps_batch_qty`

---

<a id="e-stk-entry-399"></a>

### E-STK-ENTRY-399 · Later tracking conflicts

`validation` · trigger `on_submit` · applies to Stock Entry · confidence high

Select distinct serial, batch and voucher identities of submitted uncancelled inward or outward children on other bundles for the same item strictly after the bundle instant. For a batch-only item check only Stock Reconciliation for the same warehouse and selected batches, skipping empty batch selections. For serialized stock check selected serials across warehouses unless serial validation is suppressed. Independently include later reconciliation children from noncancelled reconciliation ledger bundles for this item and warehouse even when serial filtering is suppressed.

**Conditions**

- An [E-STK-ENTRY-398](/kb/rules/e-stk-entry-4/#e-stk-entry-398) package was submitted outside cancellation, landed cost processing and adjustment vouchers.

**Refused when**

- Reject any later conflict and identify affected tracking and vouchers. Request reversal of the reconciliation when that is the sole cause, otherwise require reversal of later transactions or a later posting time.

**Evidence** [stock_entry.py L3550–3561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3550-L3561) `StockEntry.get_sle_for_target_warehouse`; [stock_controller.py L3466–3473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3466-L3473) `make_bundle_for_material_transfer`; [serial_and_batch_bundle.py L1243–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1243-L1321) `SerialandBatchBundle.check_future_entries_exists`; [serial_and_batch_bundle.py L1218–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1218-L1241) `SerialandBatchBundle.get_future_reconciliation_entries`; [serial_and_batch_bundle.py L1323–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1323-L1336) `SerialandBatchBundle.get_future_entries_message`

---

<a id="e-stk-entry-400"></a>

### E-STK-ENTRY-400 · Item repost selection

`automation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For [E-STK-ENTRY-347](/kb/rules/e-stk-entry-3/#e-stk-entry-347) with item reposting enabled, query voucher ledger rows grouped by item and warehouse ordered by creation ascending. For each distinct pair submit a Repost Item Valuation document for the item, warehouse and ledger posting instant ignoring links and permissions, skipping unchanged entries, passing the landed cost flag and defaulting zero-rate permission off. Omit Standard Cost pairs unless a later qualifying reconciliation exists.

**Conditions**

- A repost is needed and `item_based_reposting` is on.

**Steps**

1. Find the first uncancelled Stock Reconciliation of a different voucher for this item and warehouse by ascending posting instant then creation. Allow equal instant only with later creation or no creation boundary. On MariaDB use the forced index and update lock.
2. If that result is batched, repeat with a nonbatch requirement. The grouped input provides neither batch nor bundle for a more specific match.

**Evidence** [stock_entry.py L836–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L836-L836) `StockEntry.on_submit`; [stock_entry.py L880–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L880-L880) `StockEntry.on_cancel`; [stock_controller.py L2453–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2465) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3337–3384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3337-L3384) `create_item_wise_repost_entries`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`; [stock_ledger.py L3357–3370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3357-L3370) `get_next_reco_datetime_condition`; [stock_ledger.py L3373–3412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3373-L3412) `get_next_stock_reco`; [stock_ledger.py L3415–3416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3415-L3416) `is_batch_reco`; [stock_ledger.py L3419–3436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3419-L3436) `get_balance_setting_reco_condition`; [stock_ledger.py L3439–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3439-L3450) `get_batches_of_entry`

**Tests cited** `TestStockEntry.test_half_cent_transfer_moves_no_value_after_target_warehouse_repost`, `TestStockEntry.test_repost_restores_flattened_transfer_batch_rates`, `TestStockEntry.test_reposting_for_depedent_warehouse`

---

<a id="e-stk-entry-401"></a>

### E-STK-ENTRY-401 · Voucher repost creation

`automation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

When item reposting is off save and submit a transaction-based Repost Item Valuation carrying voucher type and name, company, posting fields, landed cost flag and skip-unchanged choice. With item reposting enabled, only for a forced submitted entry with no generated item jobs, fetch company and posting instant from the voucher and submit an accounting-only transaction request. Both paths bypass links and permissions.

**Conditions**

- [E-STK-ENTRY-347](/kb/rules/e-stk-entry-3/#e-stk-entry-347) requires reposting and the applicable voucher-level condition holds.

**Evidence** [stock_entry.py L836–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L836-L836) `StockEntry.on_submit`; [stock_entry.py L880–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L880-L880) `StockEntry.on_cancel`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`; [stock_controller.py L3387–3401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3387-L3401) `create_accounting_repost_entry`

---

<a id="e-stk-entry-402"></a>

### E-STK-ENTRY-402 · Inventory and stock expense defaults

`defaulting` · trigger `on_submit` · applies to Stock Entry · confidence high

For item-based inventory mapping use raw item if supplied, otherwise actual code, skipping blank or already mapped items. Try company-specific item, group then brand defaults for an inventory account with its currency. For the optional stock expense pair start with item defaults. Replace the pair with the group pair if the primary account is absent and with brand if still absent. Only then fill either missing field individually from Company.

**Conditions**

- [E-STK-ENTRY-142](/kb/rules/e-stk-entry-2/#e-stk-entry-142) uses item mapping or [E-STK-ENTRY-143](/kb/rules/e-stk-entry-2/#e-stk-entry-143) needs stock expense accounts.

**Porting notes**

- The expense pair is cached within the request.

**Evidence** [stock_entry.py L3580–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3580-L3581) `StockEntry.get_gl_entries`; [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`; [stock_controller.py L3690–3714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3690-L3714) `get_expenses_added_to_stock_accounts`

---

<a id="e-stk-entry-403"></a>

### E-STK-ENTRY-403 · Header copy exclusions

`data-model` · trigger `before_insert` · applies to Stock Entry · confidence high

Exclude the disassembly source, delivery note, sales invoice, purchase receipt, source and destination warehouses, supplier, supplier name, supplier address and remarks on copy. The delivery note, sales invoice, purchase receipt and supplier name fields are read-only. Keep the hidden `credit_note` link to Journal Entry distinct from the visible invoice references.

**Conditions**

- A new voucher is initialized from another record.

**Evidence** [stock_entry.json L124–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L124-L138) `<module>`; [stock_entry.json L189–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L189-L225) `<module>`; [stock_entry.json L316–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L316-L372) `<module>`; [stock_entry.json L460–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L460-L500) `<module>`; [stock_entry.json L542–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L542-L549) `<module>`; [stock_entry.json L588–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L588-L604) `<module>`; [stock_entry.py L194–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L194-L211) `<module>`; [stock_entry.py L240–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L240-L245) `<module>`

---

<a id="e-stk-entry-404"></a>

### E-STK-ENTRY-404 · Detail accounting and linkage metadata

`data-model` · trigger `client` · applies to Stock Entry Detail · confidence high

Keep the item name and calculated basic amount, additional cost, amount and valuation rate read-only. Hide the attached image and detail bill. The reference purchase receipt and putaway rule are read-only. Exclude zero-rate permission, actual quantity, putaway rule and `against_fg` from copies along with the fields in [E-STK-ENTRY-298](/kb/rules/e-stk-entry-3/#e-stk-entry-298). The inward `scio_detail` field is hidden and read-only and lacks this copy exclusion. The barcode scan flag defaults off. The landed cost voucher amount (`landed_cost_voucher_amount`) is read-only. The links `material_request`, `material_request_item`, `pick_list_item`, `original_item`, `po_detail`, `sco_rm_detail` and `job_card_item` are hidden and read-only. The source entry link `against_stock_entry`, its row key `ste_detail` and `transferred_qty` are read-only.

**Evidence** [stock_entry_detail.json L145–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L145-L181) `<module>`; [stock_entry_detail.json L195–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L195-L239) `<module>`; [stock_entry_detail.json L365–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L365-L401) `<module>`; [stock_entry_detail.json L506–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L506-L558) `<module>`; [stock_entry_detail.json L583–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L583-L665) `<module>`; [stock_entry_detail.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.py#L8-L77) `<module>`; [stock_entry_detail.json L408–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L408-L448) `<module>`; [stock_entry_detail.json L464–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L464-L492) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-entry-405"></a>

### E-STK-ENTRY-405 · Operating cost per entry

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

Start from gross completed quantity. Without operation completion use planned operation cost divided by order quantity or zero if the latter is zero, extended by gross completion. Otherwise subtract summed prior [E-STK-ENTRY-239](/kb/rules/e-stk-entry-2/#e-stk-entry-239) amounts from actual cost and the maximum prior component quantity, default zero, from operation completion. Return zero amount and quantity for a nonpositive remaining quantity.

**Conditions**

- Individual operation costing is selected under [E-STK-ENTRY-179](/kb/rules/e-stk-entry-2/#e-stk-entry-179).

**Steps**

1. For a completed operation and linked job card subtract process loss from the gross quantity and round to completion precision. Cap the resulting quantity or the ordinary gross quantity at the remaining operation quantity.
2. For an individual positive charge append the account, operating flag, operation identity and quantity. Round the amount at the Landed Cost Taxes and Charges amount precision.

**Formula**

Completed operation charge = remaining cost / remaining quantity × capped quantity.

**Evidence** [stock_entry.py L4555–4558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4558) `StockEntry.get_items`; [stock_entry.py L6448–6470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6448-L6470) `get_consumed_operating_cost`; [bom.py L2182–2185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2182-L2185) `_add_operation_cost`; [bom.py L2188–2207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2188-L2207) `_get_operation_cost_and_qty`; [bom.py L2210–2220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2210-L2220) `_append_operating_cost`

---

<a id="e-stk-entry-406"></a>

### E-STK-ENTRY-406 · Allocate workstation components

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

With a work order use operations having actual operation time and matching any supplied card operation identifier. Read positive Workstation Cost rates by ascending index for the workstation, falling back to workstation type only when workstation is absent. Retain operations with no total rate for later. Split only nonzero actual costs with nonzero total rate and positive [E-STK-ENTRY-405](/kb/rules/e-stk-entry-4/#e-stk-entry-405) amount.

**Conditions**

- The remaining cost test of [E-STK-ENTRY-179](/kb/rules/e-stk-entry-2/#e-stk-entry-179) passed.

**Steps**

1. For each component append a charge with operation, component, operating flag and the full eligible quantity. Use the cached operating component expense account for the company or the operating expense fallback.
2. If any component allocation succeeded, individually charge the retained no-rate operations. Otherwise signal failure to the caller.

**Formula**

At charge amount precision round amount × cumulative rate / total rate, then round the difference from the previous rounded cumulative amount, starting at zero.

**Evidence** [stock_entry.py L4555–4558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4558) `StockEntry.get_items`; [bom.py L2102–2111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2102-L2111) `_split_by_component_rate`; [bom.py L2114–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2114-L2166) `add_operating_cost_component_wise`; [bom.py L2169–2179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2169-L2179) `_get_operating_components`; [bom.py L2233–2237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2233-L2237) `get_component_account`

---

<a id="e-stk-entry-407"></a>

### E-STK-ENTRY-407 · Other production operation charges

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

For the finished-based branch without card and with multilevel order use [E-STK-ENTRY-240](/kb/rules/e-stk-entry-2/#e-stk-entry-240) on the order bill omitting the own operation cost of bills marked with operations while still visiting descendants. For nonzero unit cost extend by gross completion and append a rounded operating charge. Independently skip additional order cost if no order, no additional amount, zero ordered quantity or a card with a populated output different from the order product. Otherwise append the nonzero unit cost extended by completion with the operating expense account.

**Conditions**

- The operating cost procedure reaches the relevant branch. The additional amount is appended without explicit rounding here.

**Formula**

Additional cost = order additional operating cost / order quantity × completed quantity.

**Evidence** [stock_entry.py L4555–4558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4558) `StockEntry.get_items`; [bom.py L2223–2230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2223-L2230) `_add_fg_based_operating_cost`; [bom.py L2240–2242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2240-L2242) `makes_semi_finished_good`; [bom.py L2245–2263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2245-L2263) `_add_additional_operating_cost`; [bom.py L2210–2220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2210-L2220) `_append_operating_cost`

---

<a id="e-stk-entry-408"></a>

### E-STK-ENTRY-408 · Previously charged corrective cost

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

For the order select submitted Manufacture voucher names. Sum signed amounts of corrective charges whose parent belongs to those names or whose order matches and whose parent type is Subcontracting Receipt with submitted child status. Convert a missing sum to zero. Use that total in [E-STK-ENTRY-179](/kb/rules/e-stk-entry-2/#e-stk-entry-179) and flag the appended charge as corrective.

**Conditions**

- The order has a corrective amount and this is not an intermediate output under [E-STK-ENTRY-407](/kb/rules/e-stk-entry-4/#e-stk-entry-407).

**Settings**

- Manufacturing Settings `add_corrective_operation_cost_in_finished_good_valuation` defaults off. Its integer value must be truthy to add this cost.

**Formula**

Uncharged corrective cost = order corrective cost − sum of qualifying charge amounts.

**Evidence** [stock_entry.py L4555–4558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4555-L4558) `StockEntry.get_items`; [bom.py L2317–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2317-L2335) `add_operations_cost`; [bom.py L2338–2343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2338-L2343) `_corrective_cost_enabled`; [bom.py L2346–2360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2346-L2360) `_utilised_corrective_cost`; [bom.py L2363–2373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2363-L2373) `_manufacture_stock_entries`; [manufacturing_settings.json L169–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L169-L173) `<module>`

---

<a id="e-stk-entry-409"></a>

### E-STK-ENTRY-409 · Group supplier inventory

`calculation` · trigger `called-by:get_raw_material_qty_at_supplier` · applies to Stock Entry · confidence high

Join submitted Send to Subcontractor entries and submitted Material Transfer returns for the selected order to details. Order by posting date, posting time, creation and detail index. Group by actual material code, subcontracted product and order. Preserve first-row metadata. Add converted quantities to group and supplied-detail balances and to any direct batch. Negate quantities only for transfer returns.

**Conditions**

- A subtotal for supplier return availability is requested by [E-STK-ENTRY-061](/kb/rules/e-stk-entry-1/#e-stk-entry-061).

**Formula**

Supplier pool before consumption = total dispatch stock − total returned stock.

**Evidence** [stock_entry.py L1560–1566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1560-L1566) `StockEntry.validate_returned_qty_within_subcontracting_order`; [subcontracting_order.py L508–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L508-L518) `SubcontractingOrder.get_raw_material_qty_at_supplier`; [subcontracting_controller.py L743–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L743-L794) `SubcontractingController.__get_transferred_items`; [subcontracting_controller.py L952–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L952-L1005) `SubcontractingController.get_available_materials`

---

<a id="e-stk-entry-410"></a>

### E-STK-ENTRY-410 · Select supplier tracking

`state` · trigger `called-by:get_available_materials` · applies to Stock Entry · confidence high

Resolve entered serials using stored names matching the database lookup, preferring exact spelling then case-folded matching then entered spelling. On dispatch merge serials without repeats preserving order and on return remove matching names. Only without either direct serials or batch read inward tracking by raw code, subcontracted code, target and voucher. Clear a used serial list and subtract used absolute batch amounts from that bundle pool. Add those amounts to supplier batches or subtract for returns. Snapshot the resulting material groups before consumption.

**Conditions**

- The supplier availability flow of [E-STK-ENTRY-409](/kb/rules/e-stk-entry-4/#e-stk-entry-409) has transfer rows.

**Evidence** [stock_entry.py L1560–1566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1560-L1566) `StockEntry.validate_returned_qty_within_subcontracting_order`; [subcontracting_controller.py L963–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L963-L1025) `SubcontractingController.get_available_materials`; [subcontracting_controller.py L1980–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1980-L1988) `update_serial_nos_at_supplier`; [subcontracting_controller.py L1991–2003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1991-L2003) `get_stored_serial_nos`; [serial_and_batch_bundle.py L4110–4142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4110-L4142) `get_voucher_wise_serial_batch_from_bundle`

---

<a id="e-stk-entry-411"></a>

### E-STK-ENTRY-411 · Read supplier consumption

`integration` · trigger `called-by:get_available_materials` · applies to Stock Entry · confidence high

Use Subcontracting Receipt, or Purchase Receipt followed by stock-updating Purchase Invoice for legacy flow. Find submitted parents whose receipt details refer to the selected order. Join submitted supplied rows referencing those details and matching parent type to receipts in posting date, time, creation and child index order. Ignore a receipt family without matches.

**Conditions**

- [E-STK-ENTRY-410](/kb/rules/e-stk-entry-4/#e-stk-entry-410) established the transfer snapshot.

**Steps**

1. Group consumption by raw code, main code and order of the referenced receipt item. Prefer bundle children by parent where available. Otherwise assign each normalized direct serial a negative unit for positive consumption or a positive unit otherwise, retaining any batch. Without serials give a direct batch negative consumed quantity.

**Evidence** [stock_entry.py L1560–1566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1560-L1566) `StockEntry.validate_returned_qty_within_subcontracting_order`; [subcontracting_controller.py L1025–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1025-L1031) `SubcontractingController.get_available_materials`; [subcontracting_controller.py L800–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L800-L812) `SubcontractingController.__get_received_items`; [subcontracting_controller.py L814–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L814-L841) `SubcontractingController.__get_consumed_items`; [subcontracting_controller.py L843–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L843-L863) `SubcontractingController.__update_consumed_materials`; [subcontracting_controller.py L1670–1683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1670-L1683) `SubcontractingController.get_bundle_entries`; [subcontracting_controller.py L2006–2018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2006-L2018) `get_entries_from_fields`

---

<a id="e-stk-entry-412"></a>

### E-STK-ENTRY-412 · Deduct supplier use and restore returns

`calculation` · trigger `called-by:get_available_materials` · applies to Stock Entry · confidence high

Seek serials first in the product’s own group then other groups of that raw code and order. Remove a negative movement’s serial if held. Restore a positive movement’s absent serial only to a group that originally held it. Apply the signed quantity to the matched group and its batch. Start residual demand at consumed quantity and add each matched serial quantity or unmatched batched entry quantity, separately accumulating negative entry quantities for the latter batches.

**Conditions**

- [E-STK-ENTRY-411](/kb/rules/e-stk-entry-4/#e-stk-entry-411) supplies signed usage.

**Steps**

1. For all product groups first deduct positive demand from their own positive stock or applicable batch capacity. In a second pass draw from other matching groups. Deduct remaining demand including net returns from the own group when present and record positive batch shortfalls even if no own group exists.
2. Allocate positive utilized stock over each group’s supplied-detail balances in encounter order up to positive amounts. Round each group quantity and batch balance at Stock Entry Detail stock precision before summing by raw item.

**Formula**

Utilized stock = maximum of zero and snapshot amount less remaining group amount.

**Evidence** [stock_entry.py L1560–1566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1560-L1566) `StockEntry.validate_returned_qty_within_subcontracting_order`; [subcontracting_controller.py L865–876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L865-L876) `SubcontractingController.move_consumed_serial_nos`; [subcontracting_controller.py L878–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L878-L896) `SubcontractingController.move_serial_no`; [subcontracting_controller.py L898–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L898-L921) `SubcontractingController.deduct_consumed_qty`; [subcontracting_controller.py L923–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L923-L928) `SubcontractingController.deduct_from_transfer`; [subcontracting_controller.py L930–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L930-L934) `SubcontractingController.get_transfer_keys`; [subcontracting_controller.py L936–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L936-L950) `SubcontractingController.set_qty_left_on_order_rows`

---

<a id="e-stk-entry-413"></a>

### E-STK-ENTRY-413 · Closed stock periods

`validation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Use the first movement’s company or its cached warehouse company. Find the latest period end among submitted Period Closing Vouchers for that company. Without such an end skip the check. Otherwise take one submitted Completed Stock Closing Entry for the company by descending end date no later than that period end. Require warehouse, item, group and warehouse type scope fields to be unset where present in metadata.

**Conditions**

- A nonempty stock batch has a matching closing entry and a movement has a posting date.

**Refused when**

- Reject any posting date on or before that stock closing end, identify the closing entry and request cancellation of the period closing voucher first.

**Porting notes**

- The completed closing lookup is request cached.

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_ledger.py L275–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L277) `make_sl_entries`; [stock_ledger.py L128–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L128-L151) `validate_stock_frozen_by_closing_entry`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L82-L84) `_get_completed_closing_entry`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`; [stock_closing_entry.py L26–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L35) `apply_unscoped_filters`

---

<a id="e-stk-entry-414"></a>

### E-STK-ENTRY-414 · Invalidate stock closings

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Find the earliest populated posting date in the batch. For the first movement’s company or fallback warehouse company, lock the company for update when any submitted Queued, In Progress or Completed stock closing ends on or after that date. Select submitted Completed entries meeting the same company and end-date condition for update, skipping locked rows. Write Outdated on each selected record.

**Conditions**

- The batch passes [E-STK-ENTRY-413](/kb/rules/e-stk-entry-4/#e-stk-entry-413) and has at least one posting date.

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_ledger.py L275–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L277) `make_sl_entries`; [stock_ledger.py L154–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L154-L172) `mark_stock_closing_outdated`; [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`; [stock_closing_entry.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L66-L75) `has_closing_entry_to_coordinate`; [stock_closing_entry.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L78-L79) `lock_company_for_closing`

---

<a id="e-stk-entry-415"></a>

### E-STK-ENTRY-415 · Standard cost chronology

`validation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Cache one boundary per item and company. Use the latest submitted Item Standard Cost by descending effective date without filtering by posting date. Use its effective datetime unless a linked revaluation supplies the Stock Reconciliation posting instant and creation. Skip the revaluation itself and absent boundaries. At equal instants only cancellation with a known boundary creation needs the original uncancelled ledger creation by voucher type, name and detail.

**Conditions**

- The row has item, company and posting date and uses Standard Cost.

**Refused when**

- Refuse posting before that boundary, or equal-time cancellation with original creation strictly before boundary creation. Identify the standard cost, item and effective date and require a posting after revaluation.

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_ledger.py L279–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L282) `make_sl_entries`; [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`

---

<a id="e-stk-entry-416"></a>

### E-STK-ENTRY-416 · Reposting interlock and reversal rates

`state` · trigger `on_cancel` · applies to Stock Entry · confidence high

Look up one submitted Repost Item Valuation for the voucher type and name with ledger recreation off. Mark a Queued request Skipped and cancel it ignoring permissions. Other inactive states or no request need no action. Mark all active voucher ledger records cancelled and record modification time and user.

**Conditions**

- The first stock movement marks the batch as a cancellation.

**Steps**

1. After quantity negation recover a missing outgoing rate for negative quantities or incoming rate for positive quantities, clearing the opposite rate on recovery. Select one newest ledger by creation for item, voucher type, voucher name and detail, without warehouse or cancellation filtering.

**Refused when**

- Refuse cancellation when the matching repost is In Progress and report that valuation work is unfinished.

**Formula**

Recovered rate = absolute stock value change divided by absolute actual quantity, or zero for zero quantity or no result.

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_ledger.py L281–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L281-L306) `make_sl_entries`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`

**Tests cited** `TestStockEntry.test_serial_cancel`

---

<a id="e-stk-entry-417"></a>

### E-STK-ENTRY-417 · Stock freeze authority

`validation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Submit each stock ledger document with permissions bypassed, the supplied negative stock and landed cost flags and future dimension validation deferred. Even with that bypass check fixed and rolling freezes in order against the ledger posting date. A user possessing the configured exception role passes both checks.

**Conditions**

- A movement reaches ledger submission and the corresponding cutoff is set.

**Settings**

- Stock Settings `stock_frozen_upto` supplies a fixed inclusive date. A nonzero integer `stock_frozen_upto_days` supplies the rolling interval. Stock Settings `stock_auth_role` exempts its holders. None of the three fields declares a default.

**Refused when**

- Without the role refuse a date on or before the fixed cutoff and explain the cutoff and authorizing role.
- Without the role refuse when posting date plus the configured day count is on or before today. Report the interval and authorizing role. Negative intervals also participate.

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_ledger.py L309–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L309-L312) `make_sl_entries`; [stock_ledger.py L438–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L438-L447) `make_entry`; [stock_ledger_entry.py L298–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L299) `StockLedgerEntry.on_submit`; [stock_ledger_entry.py L368–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L368-L369) `StockLedgerEntry.check_stock_frozen_date`; [stock_ledger_entry.py L453–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L453-L479) `check_stock_frozen_date`; [stock_ledger_entry.py L482–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L482-L493) `throw_stock_freeze_error`; [stock_settings.json L191–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L191-L210) `<module>`

**Tests cited** `TestStockEntry.test_freeze_stocks`

---

<a id="e-stk-entry-418"></a>

### E-STK-ENTRY-418 · Reprice persisted entries on replay

`state` · trigger `called-by:process_sle` · applies to Stock Entry · confidence high

In dynamic pricing clear a negative Stock Entry movement’s outgoing rate and stop that lookup. Otherwise reprice when requested by the movement, for a positive Repack receipt, a positive Manufacture finished receipt or an explicitly recalculated matching repost voucher. Read the resulting line valuation rate as incoming rate.

**Conditions**

- The ledger processing arguments lack a truthy `sle_id`. Recalculation skips vouchers already in the processor’s recalculated set.

**Steps**

1. Load the entry lazily for update and mark it as reposting. Run [E-STK-ENTRY-086](/kb/rules/e-stk-entry-1/#e-stk-entry-086) without resetting outgoing rates or raising missing-rate errors and persist the header.
2. Persist the requested row, every target-only row, every row for Manufacture or Repack and every target with header charges. Cache the voucher as recalculated only with charges and when all targets have sources.

**Edge cases**

- When replay changes the value of a Stock Entry outgoing movement, that rate is written to the row's basic rate, the voucher is made eligible for recalculation again, and it is recalculated at once when the movement has no dependent receipt and no single ledger record was targeted.

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_entry.py L2292–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2292-L2298) `StockEntry.calculate_rate_and_amount`; [stock_ledger.py L1579–1586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1579-L1586) `update_entries_after.process_sle`; [stock_ledger.py L1961–1980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1961-L1980) `update_entries_after.get_dynamic_incoming_outgoing_rate`; [stock_ledger.py L2105–2111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2105-L2111) `update_entries_after.has_stale_outgoing_rate`; [stock_ledger.py L2128–2134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2128-L2134) `update_entries_after.recalculates_voucher`; [stock_ledger.py L2144–2149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2144-L2149) `update_entries_after.get_incoming_outgoing_rate_from_transaction`; [stock_ledger.py L2328–2348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2328-L2348) `update_entries_after.recalculate_amounts_in_stock_entry`; [stock_ledger.py L3788–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3788-L3789) `is_repack_entry`; [stock_ledger.py L3792–3798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3792-L3798) `is_manufactured_finished_good`; [stock_ledger.py L2320–2326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2320-L2326) `update_entries_after.update_rate_on_stock_entry`

**Tests cited** `TestStockEntry.test_repost_values_costed_out_row_as_of_posting_date`, `TestStockEntry.test_repack_output_stays_non_negative_after_repost`, `TestStockEntry.test_repost_restores_flattened_transfer_batch_rates`

---

<a id="e-stk-entry-419"></a>

### E-STK-ENTRY-419 · Preserve the value actually issued

`calculation` · trigger `called-by:process_sle` · applies to Stock Entry · confidence high

For positive Stock Entry movement flagged for recalculation look up one uncancelled negative movement matching voucher type, name, detail and item. No warehouse restriction or ordering is supplied. When present use the magnitude of the posted stock value change plus this line’s additional cost, even when that magnitude is zero. Otherwise retain the previous rate or bundle amount. Production pricing follows this operation.

**Conditions**

- The inward leg is positive with `recalculate_rate` enabled. The value applies directly outside bundle valuation and overrides the bundle total within it.

**Formula**

Incoming rate = (absolute source stock value change + additional cost) / actual received quantity.

**Evidence** [stock_entry.py L3536–3549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3536-L3549) `StockEntry.get_sle_for_target_warehouse`; [stock_ledger.py L1582–1586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1582-L1586) `update_entries_after.process_sle`; [stock_ledger.py L1823–1833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1823-L1833) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L1990–1995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1990-L1995) `update_entries_after.is_inward_transfer_leg`; [stock_ledger.py L2012–2017](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2012-L2017) `update_entries_after.get_incoming_rate_from_outward_leg`; [stock_ledger.py L2082–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2082-L2103) `update_entries_after.get_outward_leg_value`

**Tests cited** `TestStockEntry.test_material_transfer_on_half_cent_moves_no_value`, `TestStockEntry.test_batch_transfer_on_half_cent_moves_no_value`, `TestStockEntry.test_serial_transfer_without_serial_wise_valuation_on_half_cent_moves_no_value`, `TestStockEntry.test_half_cent_transfer_moves_no_value_after_target_warehouse_repost`, `TestStockEntry.test_additional_cost_follows_auto_picked_transfer_rows`, `TestStockEntry.test_batch_item_additional_cost_for_material_transfer_entry`

---

<a id="e-stk-entry-420"></a>

### E-STK-ENTRY-420 · Assign production rounding remainder

`calculation` · trigger `called-by:process_sle` · applies to Stock Entry · confidence high

Order details by descending amount then ascending index and take target-only rows. Choose the first finished row without zero permission to absorb rounding. Keep the prior incoming rate if the current detail is absent from these outputs, no absorber exists or any output has manual pricing. Other eligible outputs take their stored amount divided by actual quantity.

**Conditions**

- The Stock Entry has a positive ledger movement for Manufacture or Repack.

**Steps**

1. For the absorber take all stock value changes on uncancelled movements with negative quantity for the voucher, with signs reversed. Keep the prior rate if there are no such records. Add total additional charges and all output landed charges and subtract the other output amounts.
2. For bundle valuation write the chosen incoming rate to changed children and their signed quantity times rate as value change. Save the rates, recalculate bundle totals and use rate times actual quantity for this movement.

**Formula**

Absorber rate = maximum of zero and residual value divided by actual received quantity.

**Evidence** [stock_entry.py L3536–3549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3536-L3549) `StockEntry.get_sle_for_target_warehouse`; [stock_ledger.py L1582–1586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1582-L1586) `update_entries_after.process_sle`; [stock_ledger.py L1830–1833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1830-L1833) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L2019–2024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2019-L2024) `update_entries_after.is_produced_row`; [stock_ledger.py L2026–2034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2026-L2034) `update_entries_after.update_bundle_rate`; [stock_ledger.py L2036–2080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2036-L2080) `update_entries_after.get_produced_row_rate`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`

**Tests cited** `TestStockEntry.test_manufacture_outputs_split_the_consumed_value_without_a_remainder`, `TestStockEntry.test_repack_output_takes_the_consumed_value`, `TestStockEntry.test_repack_output_keeps_its_landed_cost`, `TestStockEntry.test_manufacture_keeps_the_cost_of_its_consumption_entry`, `TestStockEntry.test_repack_output_stays_non_negative_after_repost`, `TestStockEntry.test_repack_takes_manual_finished_good_value_out_of_the_cost`

---

<a id="e-stk-entry-421"></a>

### E-STK-ENTRY-421 · Bundle movement balance

`calculation` · trigger `called-by:process_sle` · applies to Stock Entry · confidence high

Standard Cost processing takes precedence. Otherwise skip this branch without a bundle or when tracking valuation is suppressed. A missing bundle document exits. For a negative nonreturn Stock Entry use outgoing tracking valuation against the previous warehouse state. Otherwise refresh the bundle’s incoming rates with negative stock choice and previous state, saving both rates and totals. Load the last nonempty stock queue by descending child index if any.

**Conditions**

- A ledger movement uses bundle valuation.

**Steps**

1. Start with the bundle amount and apply [E-STK-ENTRY-419](/kb/rules/e-stk-entry-4/#e-stk-entry-419) and [E-STK-ENTRY-420](/kb/rules/e-stk-entry-4/#e-stk-entry-420). Add movement value to warehouse stock value, snapping to zero only if the absolute result is below ten to the power negative 7. Increase balance quantity by actual quantity rounded at ledger floating precision.

**Formula**

When the new quantity rounds nonzero, valuation rate = separately rounded stock value / separately rounded balance quantity at ledger floating precision. Otherwise leave the rate unchanged.

**Evidence** [stock_entry.py L3373–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3373-L3402) `StockEntry.update_stock_ledger`; [stock_ledger.py L1604–1609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1609) `update_entries_after.process_sle`; [stock_ledger.py L1797–1844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1844) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L1987–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1987-L1988) `update_entries_after.has_bundle_valuation`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestStockEntry.test_auto_picked_transfer_batches_keep_their_rates`, `TestStockEntry.test_repost_restores_flattened_transfer_batch_rates`, `TestStockEntry.test_transfer_with_picked_and_auto_picked_rows_keeps_batch_qty`

---

<a id="e-stk-entry-422"></a>

### E-STK-ENTRY-422 · Remaining header fields

`data-model` · trigger `client` · applies to Stock Entry · confidence high

Stock Entry also has these optional header fields without conditions: a barcode input (`scan_barcode`), a letter head link (`letter_head`), a project link (`project`), a cost center link (`cost_center`) and an editable rich-text supplier address display (`address_display`). The button `get_stock_and_rate` calls the server method of the same name. The posting date is flagged for the import template and as a search index, and both header warehouses are flagged for the import template, list view and standard filters.

**Evidence** [stock_entry.json L234–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L234-L244) `<module>`; [stock_entry.json L316–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L316-L329) `<module>`; [stock_entry.json L347–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L347-L360) `<module>`; [stock_entry.json L379–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L379-L402) `<module>`; [stock_entry.json L496–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L496-L500) `<module>`; [stock_entry.json L516–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L516-L541) `<module>`; [stock_entry.json L764–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L764-L769) `<module>`; [stock_entry.py L191–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L191-L261) `StockEntry`

---

<a id="e-stk-entry-423"></a>

### E-STK-ENTRY-423 · Remaining detail fields and grid columns

`data-model` · trigger `client` · applies to Stock Entry Detail · confidence high

Each Stock Entry Detail row also carries an optional `barcode`, an editable rich-text `description`, an image preview (`image_view`) of the hidden image, a `project` link and links for the expense account (`expense_account`) and cost center (`cost_center`), whose visibility [E-STK-ENTRY-296](/kb/rules/e-stk-entry-3/#e-stk-entry-296) states. `item_code` is a mandatory, indexed Item link. The grid lists the source warehouse, target warehouse, item code, quantity and basic rate by default, and the basic rate is part of the import template.

**Evidence** [stock_entry_detail.json L91–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L91-L139) `<module>`; [stock_entry_detail.json L157–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L157-L205) `<module>`; [stock_entry_detail.json L342–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L342-L357) `<module>`; [stock_entry_detail.json L518–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L518-L524) `<module>`; [stock_entry_detail.py L17–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.py#L17-L74) `StockEntryDetail`

---

<a id="e-stk-entry-424"></a>

### E-STK-ENTRY-424 · Accounting period closing blocks saving

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Stock Entry is one of the period-closing document types, so each time it is validated on save the system looks for an enabled Accounting Period of the same company whose closed-document list marks Stock Entry as closed and whose start and end dates include the posting date (both ends inclusive). If one is found, the save is refused unless that period names an `exempted_role` that the current user holds.

**Conditions**

- An enabled period (`disabled` equal to 0) of the voucher company closes Stock Entry and covers the posting date.

**Refused when**

- Refused when the posting date falls in such a closed accounting period and the user lacks the exempted role; the message names the period.

**Edge cases**

- Only the first matching period is consulted for the exempted role.

**Evidence** [hooks.py L406–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L406-L425) `<module>`; [hooks.py L437–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L437-L439) `<module>`; [accounting_period.py L109–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L109-L153) `validate_accounting_period_on_doc_save`; [stock_entry.py L177–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L177-L217) `StockEntry`

---

<a id="e-stk-entry-425"></a>

### E-STK-ENTRY-425 · Company restriction on referenced masters

`validation` · trigger `validate` · applies to Stock Entry · confidence high

On every validation, a generic check collects the master records referenced by the voucher header and by all its child tables. For each referenced record that is flagged `restrict_to_companies`, the voucher company must appear in that record's `allowed_companies` list, otherwise the save is refused. The check is skipped for exempt document types, for documents marked as only created by the system, and when the voucher has no company.

**Refused when**

- Refused when a referenced master is restricted to companies that do not include the voucher company; the message names the master type, the records and the company.

**Evidence** [hooks.py L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L429-L436) `<module>`; [company_restriction.py L244–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L244-L257) `validate_transaction_company`; [company_restriction.py L260–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L260-L312) `validate_masters_for_company`; [company_restriction.py L16–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L16-L30) `<module>`; [stock_entry.py L177–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L177-L217) `StockEntry`

---

<a id="e-stk-entry-426"></a>

### E-STK-ENTRY-426 · No saving while a deletion job runs

`validation` · trigger `validate` · applies to Stock Entry · confidence high

On every validation, if a Transaction Deletion Record is currently marked in the cache as deleting documents of this document type (key prefix `deletion_running_doctype`), saving is refused. Ledger entry types and protected core types are skipped by the check.

**Refused when**

- Refused while a deletion job for this document type is running; the message links to the deletion record.

**Evidence** [hooks.py L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L429-L436) `<module>`; [transaction_deletion_record.py L1314–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1314-L1332) `check_for_running_deletion_job`; [stock_entry.py L177–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L177-L217) `StockEntry`

---

<a id="e-stk-entry-427"></a>

### E-STK-ENTRY-427 · Accounting dimensions and their client defaults

`defaulting` · trigger `client` · applies to Stock Entry, Stock Entry Detail · confidence high

Stock Entry and Stock Entry Detail are registered as accounting-dimension document types. In the browser the form fetches the dimensions available to the user (dropping Project), restricts each dimension lookup on rows by the row account and company, and on a new voucher with a company fills the company's default value of each dimension into the header field, when present, and into every item row. When the voucher was created by mapping and already has a value in any dimension on the header, no defaults are applied.

**Edge cases**

- A company without default dimensions, or a voucher that is already saved, receives no defaults.

**Evidence** [hooks.py L645–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L645-L665) `<module>`; [dimension_tree_filter.js L10–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L10-L29) `<module>`; [dimension_tree_filter.js L56–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L56-L73) `<module>`; [dimension_tree_filter.js L81–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L81-L110) `<module>`; [stock_entry.js L134–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L134-L134) `<module>`

---

<a id="e-stk-entry-428"></a>

### E-STK-ENTRY-428 · Item grid warehouse and amount display

`report` · trigger `client` · applies to Stock Entry · confidence high

The compact item grid shows item code and name, source and target warehouse, quantity with entered unit, amount and valuation rate. While the voucher is a draft the source warehouse is marked red (not in stock) when `actual_qty` is less than the row `qty`, otherwise green; after that it is grey. The target warehouse is blue when the row status is submitted and grey otherwise.

**Porting notes**

- This colour test compares the actual balance with the quantity in the entered unit, whereas the item code colour of [E-STK-ENTRY-300](/kb/rules/e-stk-entry-3/#e-stk-entry-300) compares it with the stock-unit quantity; the two can disagree when the units differ.

**Evidence** [stock_entry.py L112–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L112-L112) `<module>`; [stock_entry_grid.html L1–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/form_grid/stock_entry_grid.html#L1-L57) `<module>`

---

<a id="e-stk-entry-429"></a>

### E-STK-ENTRY-429 · Additional cost account choices

`validation` · trigger `client` · applies to Stock Entry · confidence high

In the additional costs table the expense account lookup offers only accounts of the voucher company whose account type is one of: Tax, Chargeable, Income Account, Expenses Included In Valuation, Expenses Included In Asset Valuation, Expense Account, Direct Expense, Indirect Expense or Stock Received But Not Billed. This restriction is applied in the browser.

**Evidence** [stock_entry.js L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L6-L6) `<module>`; [landed_taxes_and_charges_common.js L2–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/landed_taxes_and_charges_common.js#L2-L27) `<module>`

---

<a id="e-stk-entry-430"></a>

### E-STK-ENTRY-430 · Additional cost currency and company amount

`calculation` · trigger `client` · applies to Stock Entry · confidence medium

When the expense account of an additional cost row is chosen, the browser copies the account's currency into `account_currency`. If it equals the company's default currency the exchange rate is set to 1 and hidden; otherwise, when the rate is empty or equal to 1, the rate field is shown and the rate for the posting date is fetched. When the amount of a row changes, `base_amount` is the amount times the exchange rate, rounded at the precision of `base_amount`.

**Edge cases**

- A rate already entered that differs from 1 is kept when the account is changed to another foreign-currency account.
- A change of exchange rate alone does not recompute `base_amount` in these handlers.

**Formula**

base_amount = round(amount × exchange_rate, base_amount precision)

**Evidence** [landed_taxes_and_charges_common.js L29–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/landed_taxes_and_charges_common.js#L29-L76) `<module>`; [stock_entry.js L1420–1435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1420-L1435) `<module>`

---

<a id="e-stk-entry-431"></a>

### E-STK-ENTRY-431 · Posting date and time editing

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

On a draft, posting date and posting time are read-only unless the edit switch `set_posting_time` is ticked. On form refresh of a draft, an empty posting date is filled with today and an empty posting time with the current time. These rules are browser behaviour.

**Evidence** [stock_entry.js L1491–1491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1491-L1491) `<module>`; [stock_controller.js L67–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L67-L95) `<module>`

---

<a id="e-stk-entry-432"></a>

### E-STK-ENTRY-432 · Row barcode and quick-create prefill

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

Entering a barcode on a row looks up the item and then sets `item_code` to the found item and `qty` to 1. A batch created from a row is pre-filled with the row's item. A serial and batch bundle created from a row is pre-filled with item code, the row warehouse (plain, else source, else target) and the voucher type.

**Evidence** [stock_controller.js L22–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L22-L58) `<module>`; [stock_entry.js L1437–1437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1437-L1437) `<module>`

---

<a id="e-stk-entry-433"></a>

### E-STK-ENTRY-433 · Form refresh conveniences

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

On refresh the naming series field is shown only while the voucher is unsaved. If only one company exists, it is filled in when empty and the company field is hidden; otherwise an empty company is filled with the last selected company, if any. A new voucher opened right after visiting an Item and having no rows gets a row for that item. A submitted voucher with at least one row carrying a bundle offers a Serial / Batch Nos button that opens the summary report for this voucher, its posting date and company.

**Evidence** [stock_entry.js L1590–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1590-L1604) `<module>`; [utils.js L113–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L113-L133) `<module>`; [party.js L162–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L162-L174) `<module>`; [utils.js L216–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L216-L236) `<module>`

---

<a id="e-stk-entry-434"></a>

### E-STK-ENTRY-434 · Hiding serial and batch fields by user default

`data-model` · trigger `client` · applies to Stock Entry · confidence high

When the user default `enable_serial_and_batch_no_for_item` is zero or not set, the item grid of a Stock Entry hides `serial_and_batch_bundle`, `use_serial_batch_fields`, `serial_no`, `batch_no` and the bundle button, and removes them from the list columns. Nothing is changed when the default is on, or when the serial number column is already hidden. This affects only the display.

**Settings**

- User default `enable_serial_and_batch_no_for_item` controls whether the tracking fields are visible.

**Evidence** [stock_entry.js L281–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L281-L281) `<module>`; [utils.js L22–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L22-L40) `<module>`; [utils.js L58–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L58-L81) `<module>`

---

<a id="e-stk-entry-435"></a>

### E-STK-ENTRY-435 · Ledger report buttons

`report` · trigger `client` · applies to Stock Entry · confidence high

A submitted or cancelled Stock Entry offers a Stock Ledger button that opens the report filtered to the voucher number and company, from the posting date to the date of last modification, including cancelled rows when the voucher is cancelled. A submitted entry of a company with perpetual inventory also offers an Accounting Ledger button, grouped by voucher (consolidated).

**Evidence** [stock_entry.js L1594–1599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1594-L1599) `<module>`; [stock_controller.js L97–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L97-L116) `<module>`; [stock_controller.js L118–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L118-L134) `<module>`

---

<a id="e-stk-entry-436"></a>

### E-STK-ENTRY-436 · Create quality inspections from the form

`integration` · trigger `client` · applies to Stock Entry · confidence medium

The Quality Inspection creation action collects the voucher rows and, for a Stock Entry, applies no Item master flag on the server. It lists only rows that have no linked inspection and that require one under the purpose and row criteria; the inspection type is Incoming for incoming purposes (including Manufacture) and Outgoing otherwise. For each selected row an inspection is created and saved with company, voucher reference, item, description, sample size (from the row `sample_quantity`), first serial number, batch and row reference, inspected by the current user. One result opens that inspection, several open the filtered list.

**Refused when**

- Refused when a selected row's sample size is greater than its quantity.

**Edge cases**

- When every eligible row already has an inspection, or none qualifies, a message is shown and no dialog opens.
- The sample size in the dialog is compared with the quantity in the entered unit.

**Evidence** [stock_entry.js L178–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L178-L188) `<module>`; [transaction.js L3119–3154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3119-L3154) `<module>`; [transaction.js L3183–3229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3183-L3229) `<module>`; [transaction.js L21–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L21-L35) `<module>`; [stock_controller.py L3106–3120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3106-L3120) `check_item_quality_inspection`; [stock_controller.py L3144–3183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3144-L3183) `make_quality_inspections`

---

<a id="e-stk-entry-437"></a>

### E-STK-ENTRY-437 · Select alternate item dialog

`integration` · trigger `client` · applies to Stock Entry · confidence medium

The Alternate Item action lists the rows that have a source warehouse and allow an alternative, with their item, warehouse and actual quantity; choosing an item or warehouse looks up the latest available quantity. On Update, each row whose chosen alternate differs from its item gets the alternate as `item_code`, keeps its quantity, records the previous item in `original_item` and re-runs the item code handler, which refetches row details. Rows with no alternate or the same item are left unchanged.

**Edge cases**

- The item code handler clears and refetches the rate of the replaced row (see [E-STK-ENTRY-323](/kb/rules/e-stk-entry-3/#e-stk-entry-323)).

**Evidence** [stock_entry.js L317–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L317-L340) `<module>`; [utils.js L637–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L637-L648) `<module>`; [utils.js L719–745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L719-L745) `<module>`; [utils.js L747–760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L747-L760) `<module>`

---

<a id="e-stk-entry-438"></a>

### E-STK-ENTRY-438 · Putaway allocation from the form

`integration` · trigger `client` · applies to Stock Entry · confidence high

Ticking `apply_putaway_rule` sends the voucher's item rows, company, document type and purpose to the putaway allocation service. When it returns a result, the whole item table is cleared and rebuilt from the returned rows (with new row names) and the quantity handler is run for each row. Unticking does nothing.

**Refused when**

- Refused when no company is selected.

**Edge cases**

- With an empty item table nothing is sent.

**Evidence** [stock_entry.js L1128–1130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1128-L1130) `<module>`; [transaction.js L3586–3617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3586-L3617) `<module>`

---

<a id="e-stk-entry-439"></a>

### E-STK-ENTRY-439 · Release unused work order holds on inward material

`posting` · trigger `on_cancel of Receive from Customer; on_submit of Return Raw Material to Customer` · applies to Stock Entry · confidence high

When the inward order's own reservation cannot cover the quantity being removed, the shortfall is taken from stock that work orders hold beyond their need. The shortfall per inward order row is the entry's stock quantity minus the reserved quantity not yet delivered on that row, and only positive shortfalls are processed. Submitted quantity-based work order reservations taken from those rows are locked and visited newest first. A reservation never drops below what it has already delivered, transferred and consumed.

**Conditions**

- The purpose is Receive from Customer on cancellation or Return Raw Material to Customer on submission.
- At least one inward order row has a positive shortfall.

**Steps**

1. For each work order item row, compute unused quantity as total reserved minus the larger of its `required_qty` and its total used quantity.
2. For each reservation take the least of its reserved minus used quantity, the unused quantity of its work order row and the remaining shortfall of its inward row, rounded at `reserved_qty` precision; skip results of zero or less.
3. Lower `reserved_qty` by that amount without going below the used quantity; for Receive from Customer also lower `voucher_qty` by the released amount.
4. Refresh the reservation status, the reserved quantity on the work order row, the delivered quantity on the source reservations and the reserved stock in the bin, then reduce both running balances by the released amount.

**Porting notes**

- Field values are written without changing the modification timestamp.

**Formula**

Release = round(min(reserved − used, work order row unused, inward row shortfall), reserved precision).

**Evidence** [stock_entry.py L813–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L819) `StockEntry.on_submit`; [stock_entry.py L867–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L867-L867) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1226–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1226-L1242) `SubcontractingInwardController.release_unused_work_order_reservations`; [work_order.py L4628–4649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4628-L4649) `release_unused_inward_reservations`; [work_order.py L4673–4684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4673-L4684) `get_unused_inward_qty`; [work_order.py L4687–4714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4687-L4714) `get_inward_reservations`; [work_order.py L4717–4734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4717-L4734) `release_inward_reservation`

---

<a id="e-stk-entry-440"></a>

### E-STK-ENTRY-440 · Restore work order holds when a material return is cancelled

`posting` · trigger `on_cancel of Return Raw Material to Customer` · applies to Stock Entry · confidence high

Cancelling a raw material return gives work orders back the customer material that was taken from them, up to the cancelled stock quantity of each inward order row. It runs after the later-reservation check ([E-STK-ENTRY-390](/kb/rules/e-stk-entry-4/#e-stk-entry-390)) and after the inward order reservations are restored. Restoration is also capped by the quantity free on the inward row, meaning reserved and not yet delivered, and by the amount by which a work order reservation's `voucher_qty` exceeds its `reserved_qty`.

**Conditions**

- The purpose is Return Raw Material to Customer and the entry is being cancelled.

**Steps**

1. Visit submitted quantity-based work order reservations from the affected inward rows newest first, locked for update.
2. Restore the least of voucher quantity minus reserved quantity, free inward quantity and remaining return quantity, rounded at `reserved_qty` precision; skip results of zero or less.
3. Raise the reservation, refresh its status and dependent reserved quantities, and reduce the free and remaining quantities by the restored amount.

**Formula**

Restore = round(min(voucher quantity − reserved, free inward quantity, remaining return quantity), reserved precision).

**Evidence** [stock_entry.py L884–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L884-L885) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1209–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1224) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`; [work_order.py L4652–4670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4652-L4670) `restore_inward_reservations`; [work_order.py L4687–4714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4687-L4714) `get_inward_reservations`; [work_order.py L4717–4734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4717-L4734) `release_inward_reservation`

---

<a id="e-stk-entry-441"></a>

### E-STK-ENTRY-441 · Drop completed quantity without bill or work order

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

Late in validation the header completed quantity is set to zero when the entry neither uses a bill of materials (`from_bom` is off) nor names a work order. An entry with either one keeps its completed quantity. This runs after the completed-quantity checks, so those checks saw the value as entered.

**Conditions**

- Both `from_bom` and `work_order` are empty.

**Evidence** [stock_entry.py L425–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L425-L438) `StockEntry.validate`

---

<a id="e-stk-entry-442"></a>

### E-STK-ENTRY-442 · Existing incoming rate is kept

`calculation` · trigger `called-by:set_basic_rate` · applies to Stock Entry · confidence high

A target row without a source warehouse keeps the basic rate it already holds when it is not priced by hand, is not a finished item, does not permit zero valuation (or the purpose is Receive from Customer, where that permission does not zero the rate), is not deducted as an own-cost output and is not a typed secondary row linked to a bill secondary item. No valuation is looked up while the rate is non-zero, so a rate typed by a user or copied from another document stands. Only the basic amount is recomputed, as stock quantity times that rate, rounded at the basic amount precision, without rounding the rate.

**Conditions**

- The row has no `s_warehouse` and `set_basic_rate_manually` is off.
- The row is not `is_finished_item`, its `basic_rate` is not zero and it is in none of the recalculated output classes.

**Edge cases**

- A zero or empty rate on such a row is replaced by the fallback of [E-STK-ENTRY-091](/kb/rules/e-stk-entry-1/#e-stk-entry-091) unless the row permits zero valuation.
- A negative rate counts as non-zero and is kept.

**Formula**

basic amount = round(`transfer_qty` × `basic_rate`)

**Evidence** [stock_entry.py L2324–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2324-L2328) `StockEntry.set_basic_rate`; [stock_entry.py L2338–2368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2338-L2368) `StockEntry.set_basic_rate`; [stock_entry.py L2395–2403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2395-L2403) `StockEntry.set_basic_rate`; [stock_entry.py L115–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L115-L124) `is_costed_out_of_finished_item`

---

<a id="e-stk-entry-443"></a>

### E-STK-ENTRY-443 · Returnable balance is kept per actual item

`calculation` · trigger `called-by:validate_returned_qty_within_work_order` · applies to Stock Entry · confidence high

The returnable balance of [E-STK-ENTRY-058](/kb/rules/e-stk-entry-1/#e-stk-entry-058) is kept per actual `item_code`, so a substitute item and the item it replaces have separate balances. The balance is the converted sum from submitted entries of the work order and is not floored at zero, so consumption or earlier returns larger than transfers leave a negative figure. The quantity being returned counts only rows with a source warehouse (`s_warehouse`), each as entered quantity × conversion factor, with a missing factor taken as 1.

**Conditions**

- A return to the warehouse is being validated against a work order.

**Edge cases**

- A draft return is not part of the submitted balance, so two drafts can each pass against the same balance until one is submitted.
- Rows without `s_warehouse` add nothing to the returned quantity.

**Evidence** [stock_entry.py L1591–1608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1591-L1608) `StockEntry.get_returnable_qty`; [stock_entry.py L1610–1616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1610-L1616) `StockEntry.get_returned_qty_by_item`

---

<a id="e-stk-entry-444"></a>

### E-STK-ENTRY-444 · Disassembly without a finished row is refused

`validation` · trigger `validate` · applies to Stock Entry · confidence high

The finished quantity compared in [E-STK-ENTRY-066](/kb/rules/e-stk-entry-1/#e-stk-entry-066) comes only from rows marked `is_finished_item`. A disassembly with no such row therefore has a consumed finished quantity of zero and is refused when its completion quantity (`fg_completed_qty`) exceeds one unit at the stock quantity precision.

**Conditions**

- The purpose is Disassemble.

**Refused when**

- The entry is refused when the finished rows and the completion quantity differ by more than the tolerance; the user is told both figures and not to change the unit, conversion factor or quantity of the finished row.

**Edge cases**

- A missing completion quantity counts as zero, so an entry with neither passes this check.

**Evidence** [stock_entry.py L1731–1745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1731-L1745) `StockEntry.validate_finished_good_consumption`; [stock_entry.py L152–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L152-L155) `_qty_tolerance`; [stock_entry.py L419–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L419-L420) `StockEntry.validate`

---

<a id="e-stk-entry-445"></a>

### E-STK-ENTRY-445 · Source instant is read without status test

`validation` · trigger `validate` · applies to Stock Entry · confidence high

The chronology check of [E-STK-ENTRY-076](/kb/rules/e-stk-entry-1/#e-stk-entry-076) reads only `posting_date` and `posting_time` from the linked source entry. It does not test whether that entry is submitted, cancelled or of the Manufacture purpose.

**Conditions**

- A source entry (`source_stock_entry`) is linked on a disassembly.

**Refused when**

- A posting instant earlier than the source instant is refused, showing both instants and the source reference.

**Edge cases**

- A link to a record that does not exist is not handled by this step and fails when its date is read.

**Evidence** [stock_entry.py L2024–2044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2024-L2044) `StockEntry.validate_posting_datetime_with_source_entry`; [stock_entry.py L378–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L378-L379) `StockEntry.validate`

---

<a id="e-stk-entry-447"></a>

### E-STK-ENTRY-447 · Outgoing rate of serial numbers

`calculation` · trigger `called-by:set_rate_for_outgoing_items` · applies to Stock Entry · confidence high

For a source row priced from serial numbers ([E-STK-ENTRY-096](/kb/rules/e-stk-entry-1/#e-stk-entry-096)), each serial takes the incoming rate of its latest submitted, uncancelled inward bundle entry of the item with positive quantity, leaving out the current voucher, posted before the posting instant, ordered by posting instant then creation, both descending, and counted only if it is in the row's warehouse. A serial without such an entry takes the `purchase_rate` on its Serial No record when that is non-zero and the record's company matches; otherwise it takes `incoming_rate` of the latest uncancelled inward ledger record without a bundle, at or before the instant, in the same company and warehouse, that lists the serial. The row rate is the absolute value of the summed rates divided by the row's signed stock quantity.

**Conditions**

- The serials come from the row's serial field or from its bundle.
- The item is valued serial by serial.

**Settings**

- Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` disables the Serial No purchase rate during reposting.

**Edge cases**

- A serial found by none of the three sources adds nothing but still sits inside the quantity divisor, lowering the average.
- When the number of serials differs from the row quantity, the sum is still divided by the row quantity.
- During a repost the Serial No purchase rate is skipped when `do_not_fetch_incoming_rate_from_serial_no` is set.
- A bundle entry at the same instant counts only when its own ledger record passes the creation tie test.

**Evidence** [stock_entry.py L2466–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2466-L2471) `StockEntry.set_rate_for_outgoing_items`; [serial_batch_bundle.py L796–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L796-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L816–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L816-L847) `SerialNoValuation.get_serial_no_wise_incoming_rate`; [serial_batch_bundle.py L883–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L883-L887) `SerialNoValuation.get_incoming_rate`; [serial_batch_bundle.py L893–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L893-L916) `get_posted_before_sle_condition`; [deprecated_serial_batch.py L76–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L76-L103) `DeprecatedSerialNoValuation.get_incoming_value_for_serial_nos`; [deprecated_serial_batch.py L109–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L109-L124) `DeprecatedSerialNoValuation.get_last_inward_sle_for_serial_no`

---

<a id="e-stk-entry-448"></a>

### E-STK-ENTRY-448 · Outgoing rate of batch-valued batches

`calculation` · trigger `called-by:set_rate_for_outgoing_items` · applies to Stock Entry · confidence high

For a source row priced from batches ([E-STK-ENTRY-096](/kb/rules/e-stk-entry-1/#e-stk-entry-096)), a batch is valued on its own when `use_batchwise_valuation` is set on it, except that with Moving Average and Stock Settings `do_not_use_batchwise_valuation` on, no batch is. Such a batch rate is the sum of `stock_value_difference` divided by the sum of `qty` over its submitted, uncancelled inward and outward bundle entries in the warehouse before the posting instant, excluding Pick List entries and the current row, plus matching quantities and values from older ledger records that carry the batch number directly. A batch with no quantity left takes the absolute rate of its latest entry, or zero. The row rate is the absolute value of the sum of batch rate × batch quantity, divided by the row quantity.

**Conditions**

- The batches come from the row's batch field or from its bundle summed by batch.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` switches off batch-wise valuation for Moving Average items.

**Edge cases**

- When the posting date falls after a closed period with a completed stock closing, the closing balances seed the sums and only entries from the following day are added.
- A zero row quantity after falling back to the available batch quantity gives a rate of zero.

**Porting notes**

- The sums are read with row locks.

**Evidence** [stock_entry.py L2466–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2466-L2471) `StockEntry.set_rate_for_outgoing_items`; [serial_batch_bundle.py L1086–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1086-L1104) `BatchNoValuation.prepare_batches`; [serial_batch_bundle.py L946–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L946-L959) `BatchNoValuation.calculate_avg_rate`; [serial_batch_bundle.py L962–975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L962-L975) `BatchNoValuation.seed_from_stock_closing_balance`; [serial_batch_bundle.py L982–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L982-L990) `BatchNoValuation.get_closing_entry_for_seeding`; [serial_batch_bundle.py L1012–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1012-L1051) `BatchNoValuation.get_batch_stock_before_date`; [serial_batch_bundle.py L1112–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1112-L1131) `BatchNoValuation.set_stock_value_difference`; [serial_batch_bundle.py L1070–1072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1070-L1072) `BatchNoValuation.get_last_batch_rates`; [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [deprecated_serial_batch.py L141–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L141-L144) `DeprecatedBatchNoValuation.calculate_avg_rate_from_deprecarated_ledgers`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-449"></a>

### E-STK-ENTRY-449 · Outgoing rate of batches not valued individually

`calculation` · trigger `called-by:set_rate_for_outgoing_items` · applies to Stock Entry · confidence high

A batch that is not valued on its own ([E-STK-ENTRY-448](/kb/rules/e-stk-entry-4/#e-stk-entry-448)) is priced from a pooled balance. With Moving Average and batch-wise valuation not switched off in Stock Settings, the balance is that batch's own summed quantity and value over batches without `use_batchwise_valuation`; otherwise it is the warehouse's latest ledger quantity and stock value. The rate is value / quantity when both are positive. Failing that, it is the warehouse balance less the individually valued batches' quantity and value when both remainders are positive, else the plain warehouse value / quantity when both are positive, else zero.

**Conditions**

- The source row has a batch that is not in the individually valued set.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` selects between the per-batch pool and the warehouse balance for Moving Average items.

**Edge cases**

- A drained or negative pool never yields a negative rate.

**Evidence** [stock_entry.py L2466–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2466-L2471) `StockEntry.set_rate_for_outgoing_items`; [deprecated_serial_batch.py L221–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L221-L233) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`; [deprecated_serial_batch.py L260–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L260-L263) `DeprecatedBatchNoValuation.get_non_batchwise_avg_rate`; [deprecated_serial_batch.py L271–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L271-L290) `DeprecatedBatchNoValuation.get_pooled_fallback_rate`; [deprecated_serial_batch.py L511–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L511-L531) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`; [deprecated_serial_batch.py L540–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L540-L544) `DeprecatedBatchNoValuation.use_batch_pool_for_moving_average`

---

<a id="e-stk-entry-450"></a>

### E-STK-ENTRY-450 · Expense account and cost center at posting

`validation` · trigger `on_submit, called-by:get_gl_entries` · applies to Stock Entry · confidence high

While the general ledger lines are built, every entry row that has a stock ledger record with a resolvable inventory account is checked. The row must have an expense account, and when that account belongs to the Profit and Loss report type the row must also have a cost center. Unlike other stock vouchers, a Stock Entry is not required to use a Profit and Loss account here.

**Conditions**

- Accounting is active under [E-STK-ENTRY-141](/kb/rules/e-stk-entry-2/#e-stk-entry-141) and the row has stock ledger records.

**Refused when**

- A row without an expense account is refused; the message names the row and item and asks to set the account.
- The requirement that the account be Profit or Loss never applies to a Stock Entry; it refuses only other voucher types outside the exempt list.
- A row with a Profit and Loss expense account and no cost center is refused; the message names the document and item.

**Edge cases**

- Rows without stock ledger records are not checked.

**Evidence** [stock_controller.py L1325–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1325-L1360) `StockController.check_expense_account`; [stock_controller.py L1023–1035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1023-L1035) `StockController.get_gl_entries`; [stock_entry.py L3580–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3580-L3581) `StockEntry.get_gl_entries`

---

<a id="e-stk-entry-451"></a>

### E-STK-ENTRY-451 · Warehouse inventory account fallback

`defaulting` · trigger `on_submit, called-by:get_gl_entries` · applies to Stock Entry · confidence high

Without item-wise inventory accounts, the account for a stock ledger record is the one mapped to its warehouse. A warehouse missing from the map is resolved in this order: its own account, then the account of the nearest ancestor warehouse of the same company that has one, then the company's default inventory account, then the company's only non-group account of type Stock when exactly one exists. The result and its account currency are cached in the map.

**Conditions**

- Company `enable_item_wise_inventory_account` is off.

**Settings**

- Company `default_inventory_account` is the company-level fallback.

**Refused when**

- When nothing resolves for a non-group warehouse that belongs to a company, the posting is refused and the user is asked to set the warehouse account or the company default inventory account.

**Edge cases**

- A group warehouse with no result yields no account; the shared posting routine then collects the warehouse and refuses it if it belongs to a company.

**Evidence** [stock_controller.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L351-L368) `StockController.get_inventory_account_dict`; [__init__.py L68–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L68-L104) `get_warehouse_account`; [__init__.py L112–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L112-L114) `get_company_stock_accounts`; [stock_controller.py L315–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L315-L315) `StockController.use_item_inventory_account`; [stock_controller.py L1137–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1144) `StockController.get_gl_entries`; [stock_entry.py L3580–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3580-L3581) `StockEntry.get_gl_entries`

---

<a id="e-stk-entry-452"></a>

### E-STK-ENTRY-452 · Nested secondary output collection

`calculation` · trigger `called-by:get_secondary_items` · applies to Stock Entry · confidence high

On the nested route collect secondary outputs only from the bills linked on component rows, level by level. Starting at the entry's bill, add up for each linked child bill the component stock quantity times the requested quantity over the parent bill quantity, defaulting that divisor to one. Scale each child total by the child bill quantity over its exploded good quantity, query that bill's secondary rows for the scaled quantity, and recurse into it with the same scaled quantity.

**Conditions**

- Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies` is on and the linked work order uses multiple levels.

**Steps**

1. Read component rows of the bill with submitted status in index order and group by linked child bill, not by item.
2. Accumulate results by bill secondary row name, adding quantity and process loss quantity when the same child bill is reached by two paths.

**Settings**

- Manufacturing Settings `set_op_cost_and_secondary_items_from_sub_assemblies` selects this route.

**Edge cases**

- The secondary rows of the root bill itself are not queried by this route.

**Open questions**

- Are the secondary rows of the root bill meant to be left out on this route?

**Formula**

Child quantity made = required child quantity × child bill quantity / exploded good quantity, where the good quantity is the bill quantity (default one) for a phantom bill, and otherwise bill quantity less process loss if positive, else the bill quantity or one.

**Evidence** [stock_entry.py L5037–5044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5037-L5044) `StockEntry.get_secondary_items`; [bom.py L2693–2729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2693-L2729) `get_secondary_items_from_sub_assemblies`; [bom.py L2683–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2683-L2685) `get_good_qty`; [bom.py L2688–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2688-L2690) `get_exploded_good_qty`

---

<a id="e-stk-entry-453"></a>

### E-STK-ENTRY-453 · Recalculate subcontract reserved stock in the bin

`calculation` · trigger `called-by:update_subcontract_order_supplied_items` · applies to Stock Entry · confidence high

For the bin item and warehouse, take per submitted Subcontracting Order that is not Closed and has received below 100 percent the required quantity less net supplied quantity of the matching supplied rows. Sum the positive parts into `reserved_qty_for_sub_contract`, persist it, recompute projected quantity and persist that too. The stock entry calls this without arguments, so the Subcontracting Order tables are read even when the entry is linked to a Purchase Order.

**Conditions**

- A current stock entry item has a reserve warehouse on the linked order.

**Formula**

Reserved = sum over orders of maximum of zero and (required − net supplied).

**Evidence** [bin.py L164–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L164-L205) `Bin.update_reserved_qty_for_sub_contracting`; [stock_entry.py L5980–5981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5980-L5981) `StockEntry.update_subcontract_order_supplied_items`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-454"></a>

### E-STK-ENTRY-454 · Persist recalculated subcontract consumption

`state` · trigger `called-by:update_consumed_qty_in_order` · applies to Stock Entry · confidence high

For a Subcontracting Order, or an order flagged as old subcontracting flow, rebuild the available transferred materials. For each order supply row, consumption is the sum of sent quantity less quantity left. Round it at the `consumed_qty` precision and bulk update only the rows of submitted orders whose stored value differs.

**Conditions**

- A linked dispatch is being cancelled and its order has been loaded.

**Formula**

Consumed = sum of (sent on the order row − left on the order row).

**Evidence** [subcontracting_controller.py L1704–1722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1704-L1722) `SubcontractingController.__update_consumed_qty_in_subcontract_order`; [subcontracting_controller.py L1724–1735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1724-L1735) `SubcontractingController.set_consumed_qty_in_subcontract_order`; [stock_entry.py L5866–5868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5866-L5868) `StockEntry.update_consumed_qty_in_order`

---

<a id="e-stk-entry-457"></a>

### E-STK-ENTRY-457 · Purchase-order dispatch consumption lookup

`validation` · trigger `on_cancel` · applies to Stock Entry · confidence medium

When a Send to Subcontractor entry is cancelled, the consumption figure used in the coverage check of [E-STK-ENTRY-220](/kb/rules/e-stk-entry-2/#e-stk-entry-220) counts only supplied-item rows whose receipt item has a `subcontracting_order` equal to the order name. When the entry carries a `purchase_order` (the older flow, with `order_field` set to `purchase_order`), the order name is a purchase order, so the lookup finds no consumption. The consumed figure is then zero for every item, and consumption recorded by other documents against that purchase order does not block the cancellation through this comparison.

**Conditions**

- The cancelled entry has purpose Send to Subcontractor and a configured order.
- The entry has a `purchase_order`.

**Edge cases**

- The comparison can still refuse when the net quantity sent is negative enough to round above zero, because zero consumption minus a negative net is positive.

**Open questions**

- Whether the older purchase-order flow is meant to be protected against cancelling consumed dispatches elsewhere is not visible in these lines.

**Evidence** [stock_entry.py L277–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L277-L284) `StockEntry.__init__`; [stock_entry.py L5862–5882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5862-L5882) `StockEntry.update_consumed_qty_in_order`; [stock_entry.py L7690–7707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7690-L7707) `get_consumed_qty_by_item`

---

<a id="e-stk-entry-460"></a>

### E-STK-ENTRY-460 · Card materials take company account and cost center

`defaulting` · trigger `called-by:ManufactureEntry.add_raw_materials` · applies to Stock Entry, Job Card · confidence high

Every raw material read from a job card for a production entry gets the company’s `stock_adjustment_account` as expense account and the company’s `cost_center` as cost center. The builder contains a test that would keep a value belonging to the same company, but the card material query does not select `expense_account`, `cost_center` or `default_warehouse`, so each value is always missing and is always replaced. The default warehouse is set to nothing.

**Conditions**

- A production entry is being built for a job card.

**Edge cases**

- An account or cost center defined on the item, item group or card is never used for these rows by this step.
- An empty company stock adjustment account leaves the row’s expense account unset here; an empty company cost center makes row creation use the default cost center lookup.

**Porting notes**

- Do not port the same-company retention branch as live behaviour unless the query is also changed to supply the three fields.

**Evidence** [stock_entry_type.py L308–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L308-L325) `ManufactureEntry.get_items_from_job_card`; [stock_entry_type.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L335-L346) `ManufactureEntry.get_items_from_job_card`; [stock_entry.py L5701–5703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5701-L5703) `StockEntry.add_to_stock_entry_detail`; [stock_entry.py L5720–5733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5720-L5733) `StockEntry.add_to_stock_entry_detail`

---

<a id="e-stk-entry-461"></a>

### E-STK-ENTRY-461 · Detail fields produced from card materials

`defaulting` · trigger `called-by:ManufactureEntry.add_raw_materials` · applies to Stock Entry, Job Card · confidence high

A production row built from job card material carries the card’s `uom` as entered unit (the stock unit if the card has none) with a conversion factor of 1, because no factor is read from the card. It keeps the reference to the first card material row of that item (`job_card_item`), and `allow_alternative_item` is off because the query does not supply it. When several card rows share an item, their required quantities are added into the first row read, each later quantity treating an empty value as zero.

**Conditions**

- The job card has material rows.
- The reference is copied only when the entry has a `job_card`.

**Edge cases**

- A card unit that differs from the stock unit is still paired with factor 1, so the stock quantity equals the card quantity.
- A card with no material rows yields no raw material rows and no error.
- The read sets no ordering of its own, so which duplicate row supplies the reference is not defined here.

**Formula**

Grouped required quantity = first row `required_qty` + sum of `required_qty` of later rows of the same item.

**Evidence** [stock_entry_type.py L306–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L306-L333) `ManufactureEntry.get_items_from_job_card`; [stock_entry.py L5693–5705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5693-L5705) `StockEntry.add_to_stock_entry_detail`; [stock_entry.py L5741–5747](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5741-L5747) `StockEntry.add_to_stock_entry_detail`

---
