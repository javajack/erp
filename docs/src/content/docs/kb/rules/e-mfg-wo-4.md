---
title: "E-MFG-WO: rules 371 to 493"
description: "Rule catalogue for Work orders and job cards, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Work orders and job cards](/kb/manufacturing/e-mfg-wo/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-wo-371"></a>

### E-MFG-WO-371 · Status and stock effects of a reservation transfer update

`state` · trigger `called-by:WorkOrder.update_qty_in_stock_reservation` · applies to Stock Reservation Entry · confidence high

A cancelled reservation only records the quantity and gives the reversed usage back to its source reservations. A live one records the quantity (the matched serial or batch quantity where applicable), is marked Closed when transferred reaches reserved, then refreshes its status, the Bin reserved stock and the order's reserved quantity.

**Evidence** [work_order.py L2524–2540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2524-L2540) `WorkOrder.update_qty_in_stock_reservation`; [stock_reservation_entry.py L264–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L264-L279) `StockReservationEntry.release_reversed_usage`

**Tests cited** `TestWorkOrder.test_cancelled_transfer_reopens_the_reservation`

---

<a id="e-mfg-wo-372"></a>

### E-MFG-WO-372 · Incoming material demand may not exceed the pending requirement

`validation` · trigger `before_submit of Material Request and Pick List` · applies to Work Order, Material Request, Pick List · confidence high

Material requests and pick lists check their new quantities per item against the order (a pick list sends only the rows not covered by a live material request). The allowance per item is the target scaled required quantity plus the extra transfer percentage, summed over rows. Pending is that less transferred, open requested and picked quantities, rounded to the precision of `required_qty`. A larger incoming quantity is refused; items not on the order are ignored. Both check on submission; a Material Request only when it is a Material Transfer without a job card.

**Conditions**

- Callers hold a row lock on the order

**Settings**

- Manufacturing Settings `transfer_extra_materials_percentage`

**Refused when**

- The new demand for an item exceeds what is pending; the message gives the pending quantity, never below zero

**Formula**

pending = round(allowed - transferred - requested - picked)

**Evidence** [work_order.py L2554–2587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2554-L2587) `WorkOrder.validate_incoming_material_demand`; [work_order.py L3900–3908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3900-L3908) `get_allowed_transfer_qty`; [pick_list.py L315–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L315-L323) `PickList.validate_pending_qty_in_work_order`; [material_request.py L405–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L405-L413) `MaterialRequest.validate_pending_qty_in_work_order`; [pick_list.py L312–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L312-L316) `PickList.before_submit`

**Tests cited** `TestWorkOrder.test_material_request_submit_rejects_exceeding_pending_qty`, `TestWorkOrder.test_material_request_allows_transfer_extra_materials_percentage`

---

<a id="e-mfg-wo-373"></a>

### E-MFG-WO-373 · Requested quantity on required rows

`calculation` · trigger `called-by:MaterialRequest.update_requested_qty_in_work_order` · applies to Work Order, Material Request · confidence high

Each required row stores the quantity of its item requested but not yet transferred: the sum of `stock_qty` less `ordered_qty` over the lines of submitted, not Stopped Material Transfer requests of the order that have no job card, counting only lines whose `stock_qty` is greater than `ordered_qty`. A line that was transferred in excess therefore contributes nothing instead of reducing the total. Rows of the same item each show the full item total.

**Evidence** [work_order.py L2589–2593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2589-L2593) `WorkOrder.update_requested_qty_for_required_items`; [work_order.py L2595–2613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2595-L2613) `WorkOrder._material_request_pending_qty_by_item`; [material_request.py L560–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L560-L568) `MaterialRequest.update_requested_qty_in_work_order`

**Tests cited** `TestWorkOrder.test_requested_qty_tracks_open_material_requests`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-mfg-wo-374"></a>

### E-MFG-WO-374 · Picked quantity on required rows

`calculation` · trigger `called-by:MaterialRequest.update_requested_qty_in_work_order` · applies to Work Order, Pick List · confidence high

Each required row stores the picked but untransferred quantity of its item: `picked_qty` less `transferred_qty`, summed over only those lines of submitted pick lists of the order where `picked_qty` is greater than `transferred_qty`, so an over transferred line does not reduce the total. Lines tied to a live material request are excluded, because they already count as requested; lines of a stopped or non submitted request count.

**Conditions**

- Also refreshed when a pick list of the order changes

**Evidence** [work_order.py L2615–2620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2615-L2620) `WorkOrder.update_picked_qty_for_required_items`; [work_order.py L2622–2648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2622-L2648) `WorkOrder._pick_list_pending_qty_by_item`

**Tests cited** `TestWorkOrder.test_picked_qty_counts_pick_list_of_stopped_material_request`

---

<a id="e-mfg-wo-375"></a>

### E-MFG-WO-375 · Consumed quantity on required rows

`calculation` · trigger `called-by:WorkOrder.update_required_items (status updates on stock entry submit or cancel, stop, resume and close, and the ledger preview of a stock entry)` · applies to Work Order, Stock Entry · confidence high

Consumption from submitted Manufacture and Material Consumption for Manufacture entries, counted against the original item when an alternative was used, is split over the required rows of each item in proportion to required quantity (the last row takes the remainder). Each row's `returned_qty` is added to its share and the result is written to `consumed_qty` without rounding and without touching the modification time. This runs whatever the document status of the order. When the order reserves stock, each row's reservations are then updated with the consumption attributed to reservations ([E-MFG-WO-376](/kb/rules/e-mfg-wo-4/#e-mfg-wo-376)) plus the returned quantity.

**Conditions**

- Reservations are updated only when `reserve_stock` is set.
- The reservation warehouse is the order work in progress warehouse, or the row source warehouse when that is empty or when transfer is skipped and material is not taken from work in progress.

**Evidence** [work_order.py L2650–2676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2650-L2676) `WorkOrder.update_consumed_qty_for_required_items`; [work_order.py L2705–2706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2705-L2706) `WorkOrder.get_consumed_qty_by_item`; [work_order.py L3864–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3864-L3886) `get_consumed_qty_by_work_order`; [work_order.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L61-L61) `<module>`; [work_order.py L2157–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2157-L2177) `WorkOrder.update_required_items`

---

<a id="e-mfg-wo-376"></a>

### E-MFG-WO-376 · Splitting consumption over reservations of rows

`calculation` · trigger `called-by:WorkOrder.update_consumed_qty_for_required_items` · applies to Work Order, Stock Reservation Entry · confidence high

For each required row in table order, the consumption attributed to reservations is the smaller of the reserved quantity for that row in the consumption warehouse (the work in progress warehouse passed in, else the row source warehouse) and what is still unallocated of the item's consumed total; the allocated amount is then removed from the item total. Reserved quantity is summed per required row and warehouse over the submitted reservations of the order; on a Closed order, cancelled reservations that have a consumed quantity are included as well. Unless transfer is skipped, only reservations that record a source voucher (`from_voucher_no`) count. Consumption beyond the reserved quantities is not attributed to any row.

**Edge cases**

- A row without a matching reservation gets zero.

**Evidence** [work_order.py L2678–2703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2678-L2703) `WorkOrder.split_consumption_over_reservations`

**Tests cited** `TestWorkOrder.test_consumption_counts_split_batch_once_across_reservations`

---

<a id="e-mfg-wo-377"></a>

### E-MFG-WO-377 · Applying consumed quantity to reservations

`calculation` · trigger `called-by:WorkOrder.update_consumed_qty_for_required_items` · applies to Work Order, Stock Reservation Entry · confidence high

The row's reservations in the given warehouse are processed serial and batch ones first, then oldest first. Submitted ones are taken, plus cancelled ones with a consumed quantity on a Closed order, and unless transfer is skipped only those with a source voucher. Each gets `consumed_qty` set to the smaller of the consumption still left (not below zero) and its `reserved_qty`. A serial and batch reservation on a serial or batch item is then re-matched against the serial numbers and batch quantities issued by the order's submitted consumption entries, and its consumed quantity is replaced by what matched (each entry capped at its own quantity). The amount the reservation ends up holding, rounded to the `consumed_qty` precision, is subtracted before the next one.

**Steps**

1. Gather the issued serial numbers and batch quantities of the order's submitted consumption entries from their serial and batch bundles.
2. For each reservation, write the consumed quantity.
3. For a cancelled reservation, re-match serial and batch entries if it has them, give what is no longer used back to the reservations it was taken from, and recount their delivered quantity and warehouse stock balances.
4. For a submitted reservation, re-match serial and batch entries if it has them, then refresh its status, the reserved stock of the Bin and the reserved quantity on the required row.

**Evidence** [work_order.py L2708–2756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2708-L2756) `WorkOrder.update_consumed_qty_in_stock_reservation`; [work_order.py L4573–4625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4573-L4625) `get_row_wise_serial_batch`; [stock_reservation_entry.py L264–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L264-L283) `StockReservationEntry.release_reversed_usage`; [stock_reservation_entry.py L866–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L866-L887) `StockReservationEntry.consume_serial_batch_for_material_transfer`

**Tests cited** `TestWorkOrder.test_consumption_counts_split_batch_once_across_reservations`, `TestWorkOrder.test_material_consumption_uses_batch_reservation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-378"></a>

### E-MFG-WO-378 · Consumption may not exceed reservation

`validation` · trigger `called-by:WorkOrder.update_required_items` · applies to Work Order, Stock Reservation Entry · confidence high

After consumption is recalculated, the submitted reservations of the order are summed per required row (`voucher_detail_no`): reserved, transferred and consumed quantities. For every required row that has reservations, the update is refused if the total consumed quantity is greater than the total reserved quantity; the comparison is strict and unrounded. Rows without reservations are not checked, and no setting or order option switches the check off.

**Refused when**

- Consumed quantity exceeds reserved quantity for an item

**Edge cases**

- The message is filled with the consumed quantity where the item code is intended.

**Evidence** [work_order.py L2758–2767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2758-L2767) `WorkOrder.validate_reserved_qty`; [work_order.py L3416–3440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3416-L3440) `get_sre_details`; [work_order.py L2173–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2173-L2177) `WorkOrder.update_required_items`

---

<a id="e-mfg-wo-380"></a>

### E-MFG-WO-380 · Creating a BOM from a work order

`automation` · trigger `api:WorkOrder.make_bom` · applies to Work Order, BOM · confidence high

A new, unsaved BOM is built and returned for the production item: company of the order, company currency with `conversion_rate` 1, and quantity equal to `produced_qty`, or `qty` when nothing was produced. Its items are the materials actually consumed ([E-MFG-WO-381](/kb/rules/e-mfg-wo-4/#e-mfg-wo-381)), each with item, summed stock quantity and source warehouse. When the order has operations the BOM is marked as with operations and one row per order operation is added ([E-MFG-WO-382](/kb/rules/e-mfg-wo-4/#e-mfg-wo-382)). The BOM's routine then fills empty material details on each item row (unit, rate and so on) without overwriting values already set.

**Conditions**

- The form offers the button on an order with status Completed whose BOM `backflush_based_on` is Material Transferred for Manufacture; the method itself checks neither.

**Evidence** [work_order.py L2770–2787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2770-L2787) `WorkOrder.make_bom`; [work_order.js L212–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L212-L218) `<module>`; [bom.py L585–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L585-L613) `BOM.set_bom_material_details`; [work_order.py L225–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L225-L227) `WorkOrder.onload`

**Tests cited** `TestWorkOrder.test_bom_from_semi_fg_work_order_keeps_operation_time`

---

<a id="e-mfg-wo-381"></a>

### E-MFG-WO-381 · Materials of a BOM created from a work order

`calculation` · trigger `called-by:WorkOrder.make_bom` · applies to Work Order, Stock Entry · confidence high

The materials of the generated BOM are the rows of submitted Manufacture and Material Consumption for Manufacture entries of the order that have no target warehouse, so finished and secondary items with a target are left out. Their `transfer_qty` (stock unit) is summed per item code and source warehouse, ordered by the smallest row number of each group. An alternative item appears under its own code, not the item it replaced, and the same item from two source warehouses gives two rows.

**Evidence** [work_order.py L2789–2806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2789-L2806) `WorkOrder.get_consumed_items_for_bom`

---

<a id="e-mfg-wo-382"></a>

### E-MFG-WO-382 · Operations of a BOM created from a work order

`calculation` · trigger `called-by:WorkOrder.make_bom` · applies to Work Order, BOM · confidence high

Each operation row is converted in order, using the matching operation of the order's own BOM when that operation keeps its own time.

**Evidence** [work_order.py L2808–2817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2808-L2817) `WorkOrder.get_bom_operation_rows`

---

<a id="e-mfg-wo-383"></a>

### E-MFG-WO-383 · Matching a work order operation to its source BOM operation

`data-model` · trigger `called-by:WorkOrder.get_bom_operation_rows` · applies to Work Order, BOM · confidence high

Source operations are only those of the order's own BOM. A row that records `bom_operation` matches that source row only if its BOM (the row BOM, else the order BOM) and operation name still agree. A row without it is matched by BOM and operation name in order of occurrence: the n-th such row takes the n-th source row in BOM order, counting only rows that have no `bom_operation`. A match is used only if the source keeps its own time ([E-MFG-WO-384](/kb/rules/e-mfg-wo-4/#e-mfg-wo-384)); otherwise, and for rows of sub assembly BOMs, there is no source.

**Evidence** [work_order.py L2819–2833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2819-L2833) `WorkOrder.get_source_bom_operation`

---

<a id="e-mfg-wo-384"></a>

### E-MFG-WO-384 · Source operations that keep their own time

`data-model` · trigger `called-by:WorkOrder.get_bom_operation_rows` · applies to BOM, Operation · confidence high

An operation of the order's BOM keeps its own time if it is fixed time, or if its operation creates job cards by batch size and it has a batch size.

**Evidence** [work_order.py L2835–2857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2835-L2857) `WorkOrder.get_source_bom_operations`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-385"></a>

### E-MFG-WO-385 · Time and batch size of a generated BOM operation

`calculation` · trigger `called-by:WorkOrder.get_bom_operation_rows` · applies to Work Order, BOM · confidence high

The new BOM operation copies `operation`, `workstation`, `workstation_type`, `description`, `hour_rate`, `sequence_id`, `batch_size` and `quality_inspection_required` from the order row. With a source operation, its `time_in_mins`, `fixed_time` and `batch_size` are used unscaled and nothing else is computed. Otherwise, when the row has both a completed quantity and an actual operation time, the time per unit is the actual time divided by the completed quantity converted to order units; else it is the planned `time_in_mins` divided by the order `qty`. That time per unit is multiplied by the new BOM quantity, without rounding. A row belonging to a BOM other than the order BOM also gets the new BOM quantity (1 if zero) as `batch_size`.

**Formula**

time = actual_operation_time / (completed_qty * qty / operation qty) * bom qty, else time_in_mins / qty * bom qty; operation qty = output_qty when semi finished goods are tracked and it is set, else qty

**Evidence** [work_order.py L2859–2883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2859-L2883) `WorkOrder.get_bom_operation_row`; [work_order.py L107–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L107-L116) `<module>`; [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`

**Tests cited** `TestWorkOrder.test_create_bom_keeps_fixed_and_batch_operation_times`

---

<a id="e-mfg-wo-386"></a>

### E-MFG-WO-386 · Reserving stock after a transfer or manufacture entry

`automation` · trigger `called-by:StockEntry.make_stock_reserve_for_wip_and_fg` · applies to Work Order, Stock Entry · confidence high

Return entries are ignored. The entry is reloaded. A Manufacture entry reserves finished goods when the order has a `sales_order`, is a plan sub assembly or is for a subcontracting inward order, or the entry has a job card. A Material Transfer for Manufacture entry reserves the transferred materials. With no rows to reserve nothing happens; otherwise reservations are created for those rows without transferring from the plan or inward order. A message is shown when at least one reservation is created, and the order status is recomputed.

**Conditions**

- The caller runs this only on submit of a stock entry with a work order, of purpose Material Transfer for Manufacture or Manufacture, whose order has `reserve_stock` set.
- If the order is Closed, the reservation routine cancels its reservations instead of creating new ones.

**Evidence** [work_order.py L2885–2906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2885-L2906) `WorkOrder.set_reserved_qty_for_wip_and_fg`; [stock_entry.py L4030–4038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4030-L4038) `StockEntry.is_stock_reserve_for_work_order`; [stock_entry.py L3895–3909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3895-L3909) `StockEntry.make_stock_reserve_for_wip_and_fg`; [work_order.py L3365–3388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3365-L3388) `reserve_stock_for_work_order`

---

<a id="e-mfg-wo-387"></a>

### E-MFG-WO-387 · Material rows to reserve from a transfer entry

`calculation` · trigger `called-by:WorkOrder.set_reserved_qty_for_wip_and_fg` · applies to Work Order, Stock Entry · confidence high

All rows of the transfer entry are combined per item code. The first row of an item supplies the target warehouse, the source row reference and the first serial and batch bundle; later rows add their `transfer_qty` and, if present, their bundle. The required row reserved against is looked up by the original item when an alternative was transferred, else by the item; when the item has several required rows the last one is used.

**Edge cases**

- An item with no required row gets no row reference.
- Rows are not filtered by target warehouse or finished flag.

**Evidence** [work_order.py L2908–2933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2908-L2933) `WorkOrder.get_list_of_materials_for_reservation`

**Tests cited** `TestWorkOrder.test_alternative_item_transfer_uses_the_work_order_reservation`

---

<a id="e-mfg-wo-388"></a>

### E-MFG-WO-388 · Which demand a manufactured finished good is reserved for

`automation` · trigger `called-by:WorkOrder.set_reserved_qty_for_wip_and_fg` · applies to Work Order · confidence high

The demand that a manufactured finished good is reserved for is chosen in this order. A plan sub assembly order reserves for other orders of the plan that need the item. Otherwise an inward order reserves for its inward order line. Otherwise, an entry with a job card reserves for this order's own required material; if the card's finished good is the production item itself, nothing is reserved (the sales order is not used either), and a card without a finished good also yields nothing. Otherwise the sales order lines are used.

**Evidence** [work_order.py L2938–2952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2938-L2952) `WorkOrder.get_finished_goods_for_reservation`

---

<a id="e-mfg-wo-389"></a>

### E-MFG-WO-389 · Distributing produced quantity over reservation demands

`calculation` · trigger `called-by:WorkOrder.set_reserved_qty_for_wip_and_fg` · applies to Work Order, Stock Reservation Entry · confidence high

For each demand row the quantity needed is its stock quantity less the quantity already reserved less the delivered quantity times its conversion factor (1 when blank), rounded to the precision of the reservation `reserved_qty`; demands needing zero or less are skipped. Entry rows that are finished items with a target warehouse equal to the demand warehouse and the same item supply it, taking the smaller of the need and the row's still unused `transfer_qty`, shared across all demands. For a demand on another Work Order that skips transfer and draws from work in progress, the demand warehouse is that order's `wip_warehouse`. Takes are added up per demand row; the source row reference and serial and batch bundle come from the first entry row only.

**Edge cases**

- When several entry rows feed one demand, the bundles of the second and later rows are not passed to the reservation.

**Formula**

need = round(stock_qty - stock_reserved_qty - delivered_qty * conversion_factor)

**Evidence** [work_order.py L2954–3005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2954-L3005) `WorkOrder.get_finished_goods_for_reservation`

**Tests cited** `TestWorkOrder.test_finished_good_is_reserved_for_the_sales_order_row_of_the_work_order`, `TestWorkOrder.test_finished_good_is_reserved_for_a_partly_delivered_sales_order_row`

---

<a id="e-mfg-wo-390"></a>

### E-MFG-WO-390 · Reserving a job card output for the same work order

`calculation` · trigger `called-by:WorkOrder.get_finished_goods_for_reservation` · applies to Work Order, Job Card · confidence high

Only the first entry row whose item is the job card's finished good is looked at. The required row is the order's required material row for that item. From the row quantity `qty` (in the entry row's own unit, not converted to the stock unit) the `reserved_qty` of submitted reservations of the order with status Reserved for that required row and target warehouse is subtracted. A positive remainder becomes one demand against the required row, in the row's target warehouse; otherwise nothing is reserved.

**Edge cases**

- Reservations in any status other than Reserved are not subtracted.

**Evidence** [work_order.py L3007–3052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3007-L3052) `WorkOrder.get_items_to_reserve_for_job_card`

---

<a id="e-mfg-wo-391"></a>

### E-MFG-WO-391 · Demand of other plan orders for a sub assembly

`report` · trigger `called-by:WorkOrder.get_finished_goods_for_reservation` · applies to Work Order, Production Plan · confidence high

Required rows for the production item are taken from other submitted, not Closed orders of the same plan whose sub assembly reference differs. Required quantity is the demand and transferred quantity counts as delivered.

**Evidence** [work_order.py L3054–3088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3054-L3088) `WorkOrder.get_wo_details`

---

<a id="e-mfg-wo-392"></a>

### E-MFG-WO-392 · Demand of an inward order line

`report` · trigger `called-by:WorkOrder.get_finished_goods_for_reservation` · applies to Work Order, Subcontracting Inward Order · confidence high

The demand is the submitted inward order line: ordered quantity, produced quantity counted as already reserved, delivery warehouse and delivered quantity.

**Evidence** [work_order.py L3090–3107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3090-L3107) `WorkOrder.get_scio_details`

---

<a id="e-mfg-wo-393"></a>

### E-MFG-WO-393 · Demand of sales order lines

`report` · trigger `called-by:WorkOrder.get_finished_goods_for_reservation` · applies to Work Order, Sales Order · confidence high

A sales order with status Closed yields no demand. Otherwise the demand is the matching sales order lines of the production item followed by the matching packed item lines ([E-MFG-WO-394](/kb/rules/e-mfg-wo-4/#e-mfg-wo-394)). A packed line takes its `qty` as stock quantity, the quantity still reserved for it on the sales order (reserved less delivered over submitted reservations, zero if none), and its share of the bundle line's delivered quantity: bundle delivered quantity times conversion factor times packed quantity divided by bundle stock quantity (1 if zero).

**Formula**

packed delivered = delivered_qty * conversion_factor * packed qty / (bundle stock_qty or 1)

**Evidence** [work_order.py L3109–3114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3109-L3114) `WorkOrder.get_so_details`; [work_order.py L3143–3153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3143-L3153) `WorkOrder.set_packed_item_qty`; [packed_item.py L832–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L832-L855) `get_delivered_qty_of_packed_items`

---

<a id="e-mfg-wo-394"></a>

### E-MFG-WO-394 · Selecting sales lines and packed lines of a work order

`data-model` · trigger `called-by:WorkOrder.get_so_details` · applies to Work Order, Sales Order · confidence high

Submitted lines of the sales order for the production item are read in row order. If a specific line is known it narrows sales lines by name and packed lines by name or parent line.

**Evidence** [work_order.py L3116–3132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3116-L3132) `WorkOrder.get_sales_order_rows`

**Tests cited** `TestWorkOrder.test_sales_order_work_orders_reserve_against_their_own_row`

---

<a id="e-mfg-wo-395"></a>

### E-MFG-WO-395 · The specific sales line of a work order

`data-model` · trigger `called-by:WorkOrder.get_sales_order_rows` · applies to Work Order, Production Plan · confidence high

The packed item recorded on the order's plan item wins; otherwise the order's sales order line is used.

**Evidence** [work_order.py L3134–3141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3134-L3141) `WorkOrder.get_sales_order_row`

---

<a id="e-mfg-wo-397"></a>

### E-MFG-WO-397 · Voucher line references of a work order

`data-model` · trigger `called-by:WorkOrder.get_voucher_details` · applies to Work Order · confidence medium

For a Manufacture entry of an order with a sales order, the reference is the submitted sales line of the production item with no reserved quantity; otherwise the required rows keyed by item. No caller of this method was found.

**Open questions**

- The method appears unused in the application.

**Evidence** [work_order.py L3155–3175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3155-L3175) `WorkOrder.get_voucher_details`

---

<a id="e-mfg-wo-398"></a>

### E-MFG-WO-398 · Cancelling reservations made by a stock entry

`automation` · trigger `called-by:StockEntry.cancel_stock_reserve_for_wip_and_fg (on_cancel, before the work order is updated)` · applies to Work Order, Stock Reservation Entry · confidence high

All submitted reservations whose source voucher is this stock entry and one of its rows are cancelled with permission checks ignored. The search does not filter on the reserving document, so reservations made from the entry for a sales order or another document are cancelled as well. If any existed, the Work Order is reloaded and its status recomputed and saved.

**Conditions**

- Runs on cancel of a stock entry with a work order, of purpose Material Transfer for Manufacture or Manufacture, whose order has `reserve_stock` set; a Manufacture entry is skipped when the order has no sales order, job card link, plan sub assembly or inward order.

**Evidence** [work_order.py L3177–3194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3177-L3194) `WorkOrder.cancel_reserved_qty_for_wip_and_fg`; [stock_entry.py L4022–4030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4022-L4030) `StockEntry.cancel_stock_reserve_for_wip_and_fg`; [stock_entry.py L4030–4038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4030-L4038) `StockEntry.is_stock_reserve_for_work_order`

**Tests cited** `TestWorkOrder.test_cancelled_transfer_reopens_the_reservation`

---

<a id="e-mfg-wo-399"></a>

### E-MFG-WO-399 · Releasing own reservation for stock sent to a subcontractor

`calculation` · trigger `on_submit and on_cancel of a Send to Subcontractor Stock Entry (StockEntry.update_wo_reservation_for_subcontracting)` · applies to Work Order, Stock Reservation Entry · confidence high

The affected orders are those of the job cards named on the lines of the entry's subcontracting order or purchase order that reserve stock. For each, the quantity sent to subcontractors per item and warehouse ([E-MFG-WO-400](/kb/rules/e-mfg-wo-4/#e-mfg-wo-400)) is spread over its submitted quantity-based reservations, oldest first; serial and batch ones are skipped. Each takes at most its reserved less consumed less delivered quantity, never below zero, and the value is written to `transferred_qty`, including back to zero after a cancellation. Only changed reservations have status, Bin reserved stock and required row reserved quantity refreshed. The order is then reloaded and its status refreshed, leaving Stopped or Closed orders and concurrently changed statuses alone.

**Conditions**

- The entry purpose is Send to Subcontractor

**Formula**

transferred = max(min(sent, reserved - consumed - delivered), 0)

**Evidence** [work_order.py L3209–3242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3209-L3242) `WorkOrder.release_reserved_qty_for_subcontract_transfer`; [stock_entry.py L4065–4098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4065-L4098) `StockEntry.get_reserved_work_orders_for_subcontracting`; [work_order.py L986–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L986-L994) `WorkOrder.refresh_status`; [work_order.py L3207–3215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3207-L3215) `WorkOrder.release_reserved_qty_for_subcontract_transfer`

**Tests cited** `TestWorkOrder.test_send_to_subcontractor_can_consume_work_order_reserved_stock`

---

<a id="e-mfg-wo-400"></a>

### E-MFG-WO-400 · Stock sent to subcontractors for a work order

`calculation` · trigger `called-by:WorkOrder.release_reserved_qty_for_subcontract_transfer, WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order, Stock Entry · confidence high

The subcontracted job cards of the order are found (any document status), then the subcontracting orders and purchase orders whose lines name those cards. The `transfer_qty` of all rows with a source warehouse in submitted Send to Subcontractor entries linked to any of those orders is summed per item and source warehouse. Without job cards or such orders the result is empty.

**Edge cases**

- Rows of those entries are not restricted to this order's job cards, so material sent for other work on the same subcontracting or purchase order is counted too.
- Material returned by a separate return entry is not subtracted.
- Cancelled transfers drop out, so a recompute restores the reservation.

**Evidence** [work_order.py L3244–3290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3244-L3290) `WorkOrder._subcontract_transferred_qty_by_item`; [work_order.py L2305–2310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2305-L2310) `WorkOrder.update_transferred_qty_for_required_items`

---

<a id="e-mfg-wo-401"></a>

### E-MFG-WO-401 · Additional items are removed when their transfer is cancelled

`automation` · trigger `called-by:StockEntry.update_work_order` · applies to Work Order, Stock Entry · confidence high

When a stock entry with a work order and a non-zero finished quantity is cancelled, every required row whose `voucher_detail_reference` is a row of that entry and whose item equals that row's item (or original item) is deleted. No setting or purpose is checked, so only rows created by [E-MFG-WO-402](/kb/rules/e-mfg-wo-4/#e-mfg-wo-402) can match.

**Evidence** [work_order.py L3292–3298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3292-L3298) `WorkOrder.remove_additional_items`; [stock_entry.py L3874–3878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3874-L3878) `StockEntry.update_work_order`

---

<a id="e-mfg-wo-402"></a>

### E-MFG-WO-402 · Extra materials transferred are added to required items

`automation` · trigger `called-by:StockEntry.update_work_order (submit)` · applies to Work Order, Stock Entry · confidence high

On submit of a Material Transfer for Manufacture entry, every entry row whose item (original item if set) is not among the required items is added to the order as a new required row. It is skipped when Manufacturing Settings validates components against the BOM, or when the entry's job card is a corrective job card. The row takes that item code, the source warehouse, item name, `transfer_qty` as required quantity, stock unit, `basic_rate` as rate, row amount, description, submitted status, the additional item flag and a reference to the entry row, and is inserted directly. Each entry row gives its own required row, even for the same item.

**Conditions**

- The entry has a work order and a non-zero `fg_completed_qty`.

**Settings**

- Manufacturing Settings `validate_components_quantities_per_bom`: when on, nothing is added

**Porting notes**

- Rows are inserted directly into the submitted order.

**Evidence** [work_order.py L3300–3341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3300-L3341) `WorkOrder.add_additional_items`; [stock_entry.py L3868–3880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3868-L3880) `StockEntry.update_work_order`

---

<a id="e-mfg-wo-403"></a>

### E-MFG-WO-403 · Requesting reservation for a work order

`permission` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_stock_reservation_entries` · applies to Work Order · confidence high

The public entry point loads the order when given as text and requires write permission on it before reserving stock.

**Evidence** [work_order.py L3344–3352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3344-L3352) `make_stock_reservation_entries`

**Tests cited** `TestWorkOrder.test_manufacturing_user_can_reserve_stock`

---

<a id="e-mfg-wo-404"></a>

### E-MFG-WO-404 · Reservation behaviour by order state

`automation` · trigger `called-by:WorkOrder.update_stock_reservation (on submit, close and cancel), make_stock_reservation_entries, WorkOrder.set_reserved_qty_for_wip_and_fg` · applies to Work Order, Stock Reservation Entry · confidence high

A cancelled or Closed order has its submitted reservations cancelled; for an order that skips transfer and draws from work in progress, only those in its `wip_warehouse`. A submitted order, when the caller allows transfer (the default), takes over the reservations of its production plan if the plan still holds reserved stock, else those of its subcontracting inward order line together with the excess customer quantity; otherwise new reservations are created, for the listed rows if given, and a message is shown if any was created. A draft order reserves nothing. In every case the order is then reloaded and its status recomputed and saved.

**Conditions**

- The automatic calls are made only when `reserve_stock` is set.
- The Reserve dialog of the Work Order form passes transfer off, so it always creates new reservations.

**Evidence** [work_order.py L3361–3388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3361-L3388) `reserve_stock_for_work_order`; [stock_reservation_entry.py L1437–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1437-L1444) `StockReservation.initialize_fields`; [stock_reservation_entry.py L1452–1482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1452-L1482) `StockReservation.cancel_stock_reservation_entries`; [work_order.py L1333–1335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1333-L1335) `WorkOrder.update_stock_reservation`; [stock_reservation.js L206–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L206-L212) `<module>`

**Tests cited** `TestWorkOrder.test_work_order_reserves_available_stock_when_its_plan_holds_none`

---

<a id="e-mfg-wo-405"></a>

### E-MFG-WO-405 · Unreserving selected entries of a work order

`permission` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.cancel_stock_reservation_entries` · applies to Work Order, Stock Reservation Entry · confidence high

The public entry point requires write permission on the order, accepts the order and list as text, and cancels the listed reservations.

**Evidence** [work_order.py L3391–3402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3391-L3402) `cancel_stock_reservation_entries`

---

<a id="e-mfg-wo-406"></a>

### E-MFG-WO-406 · Cancelling reservations and recomputing status

`automation` · trigger `called-by:cancel_stock_reservation_entries` · applies to Work Order · confidence high

Only submitted reservations of this Work Order whose names are in the list are cancelled, with permission checks ignored, and a message is shown if any was. The order is then reloaded and its status recomputed and saved. No permission check on the order is made here.

**Edge cases**

- An empty list is treated as no list: every submitted reservation of the order is cancelled (only those in the work in progress warehouse when transfer is skipped and material is taken from it), without the message.

**Evidence** [work_order.py L3405–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3405-L3413) `unreserve_stock_for_work_order`; [stock_reservation_entry.py L1452–1486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1452-L1486) `StockReservation.cancel_stock_reservation_entries`

---

<a id="e-mfg-wo-407"></a>

### E-MFG-WO-407 · Consumed quantity of one item for a work order

`report` · trigger `called-by:get_consumed_qty` · applies to Work Order, Stock Entry · confidence medium

Stock quantity of rows with a source warehouse in submitted consumption purpose entries of the order, attributed to the original item for alternatives, is summed. No caller was found in the application code searched.

**Open questions**

- The function appears unused.

**Evidence** [work_order.py L3443–3467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3443-L3467) `get_consumed_qty`

---

<a id="e-mfg-wo-408"></a>

### E-MFG-WO-408 · Allocated quantity of inward order materials

`calculation` · trigger `called-by:WorkOrder.update_subcontracting_inward_order_received_items` · applies to Work Order, Subcontracting Inward Order · confidence high

Per raw material, summed over the required rows of submitted Work Orders of the inward order line: a row of a Closed order, or one that used more than it requires, counts the used quantity; any other row counts its required quantity. Used quantity is `transferred_qty` less `returned_qty` when transferred exceeds `consumed_qty`, else consumed less returned (consumed includes the returned quantity). Materials with no such row are absent from the result.

**Evidence** [work_order.py L3470–3504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3470-L3504) `get_work_order_allocated_qty`

---

<a id="e-mfg-wo-409"></a>

### E-MFG-WO-409 · Operation choices for a BOM or work order

`permission` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.get_bom_operations` · applies to BOM, Work Order · confidence high

The search returns operations of the given parent document (a BOM by default), filtered by typed text. It returns nothing when the parent is missing, and requires read permission on it, or select permission when that is all the user has.

**Evidence** [work_order.py L3507–3521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3507-L3521) `get_bom_operations`

---

<a id="e-mfg-wo-410"></a>

### E-MFG-WO-410 · Item details offered when choosing the item to produce

`defaulting` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.get_item_details` · applies to Work Order, Item, BOM · confidence high

Read permission on the item is required. A disabled item, or one whose end of life is today or earlier, yields an empty result. Otherwise its unit, description, name, alternative and include in manufacturing flags are returned, and unless BOM data is skipped, a BOM with its project, material basis, alternative flag, item name and scrap warehouse requirement.

**Conditions**

- The Work Order form calls it when the production item changes; the production plan also uses it

**Evidence** [work_order.py L3525–3546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3525-L3546) `get_item_details`; [work_order.py L3573–3584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3573-L3584) `get_item_details`; [work_order.js L614–626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L614-L626) `<module>`

---

<a id="e-mfg-wo-411"></a>

### E-MFG-WO-411 · Choosing the default BOM of an item

`defaulting` · trigger `called-by:get_item_details` · applies to Work Order, BOM · confidence high

Without a project the submitted default BOM of the item is used; with a project the lookup filters only item and project, not default or submission status. A variant without one falls back to the template's default BOM. If none exists with a project, the lookup is repeated without it and a notice shown; without a project a missing BOM is refused when the caller asks to raise, else only warned and basic details returned.

**Refused when**

- No default BOM for the item and the caller requires one

**Edge cases**

- The project filter can pick a draft or cancelled BOM; the variant fallback filters only on item and default, not on project or submission.
- When a project is given and neither lookup finds any BOM, the code goes on to read the project from a BOM that does not exist.

**Open questions**

- The outcome of that missing BOM read was not established; it depends on the framework lookup with an empty name.

**Evidence** [work_order.py L3548–3571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3548-L3571) `get_item_details`; [work_order.py L3573–3580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3573-L3580) `get_item_details`

---

<a id="e-mfg-wo-412"></a>

### E-MFG-WO-412 · Creating a work order draft from a BOM

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_work_order` · applies to Work Order, BOM · confidence high

Write permission on Work Order is required. An unsaved order is built with item details, the BOM, its semi finished goods tracking flag, company (default company if omitted) and multi level option (off unless given). For a variant item whose chosen BOM belongs to another item, the variant's own submitted default BOM replaces it when one exists. With a positive quantity, items and operations are loaded. When variant items are passed and the order does not use the multi level BOM, they are substituted into `required_items` ([E-MFG-WO-413](/kb/rules/e-mfg-wo-4/#e-mfg-wo-413)).

**Refused when**

- The user lacks write permission on Work Order

**Edge cases**

- BOM related fields copied from item details (project, material basis, alternative flag, item name) come from the item's default or project BOM, which can differ from the BOM chosen for the order.

**Evidence** [work_order.py L3587–3627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3587-L3627) `make_work_order`; [bom.js L441–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.js#L441-L465) `<module>`

**Tests cited** `TestWorkOrder.test_variant_work_order_requires_the_template_row_in_stock_uom`

---

<a id="e-mfg-wo-413"></a>

### E-MFG-WO-413 · Applying variant substitutions to required items

`calculation` · trigger `called-by:make_work_order` · applies to Work Order, BOM · confidence high

Variant substitutions are applied by the caller only to a single level order (`use_multi_level_bom` off). Each chosen variant gets its item details, the dialog's source warehouse (else the item's default warehouse for the company) and operation, its quantity in stock units ([E-MFG-WO-414](/kb/rules/e-mfg-wo-4/#e-mfg-wo-414)), a rate ([E-MFG-WO-361](/kb/rules/e-mfg-wo-3/#e-mfg-wo-361)) and `amount` as required quantity times rate, unrounded. The values overwrite the first required row of the template item, replacing its item and quantity; if there is none the row is appended.

**Conditions**

- The same helper fills BOM rows for variant BOMs, where the rate is multiplied by the conversion factor and rounded to the BOM rate precision

**Edge cases**

- Item details come back empty for a disabled or expired variant, and reading its stock unit then fails.
- When the order quantity is zero the required rows were not loaded, so each variant is appended.

**Evidence** [work_order.py L3630–3667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3630-L3667) `add_variant_item`; [work_order.py L3703–3706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3703-L3706) `get_template_rm_item`; [work_order.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3624-L3625) `make_work_order`; [work_order.py L3531–3546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3531-L3546) `get_item_details`; [work_order.py L3660–3667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3660-L3667) `add_variant_item`

---

<a id="e-mfg-wo-414"></a>

### E-MFG-WO-414 · Variant quantity converted to stock unit

`calculation` · trigger `called-by:add_variant_item` · applies to Work Order · confidence high

The dialog quantity is in the template row's unit (stock unit if none). Stock quantity is that quantity times the item's conversion factor for the unit, rounded to the precision of `required_qty`, and becomes the required quantity.

**Formula**

required_qty = round(qty * conversion_factor)

**Evidence** [work_order.py L3670–3683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3670-L3683) `_variant_row_qty`

---

<a id="e-mfg-wo-416"></a>

### E-MFG-WO-416 · Whether a scrap warehouse is mandatory

`validation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.check_if_scrap_warehouse_mandatory` · applies to Work Order, BOM · confidence high

A scrap warehouse is flagged mandatory when the BOM has a secondary item of type Scrap or with valuation type Valuation Rate. Without a BOM the answer is no. The form marks the field required from the answer; no permission check is made.

**Conditions**

- The form asks when a draft order with a BOM is loaded.

**Evidence** [work_order.py L3709–3718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3709-L3718) `check_if_scrap_warehouse_mandatory`; [bom.py L1645–1649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1645-L1649) `BOM.has_scrap_items`; [work_order.js L118–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L118-L131) `<module>`

---

<a id="e-mfg-wo-417"></a>

### E-MFG-WO-417 · Reloading operations of a saved work order

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.set_work_order_ops` · applies to Work Order · confidence medium

A post only entry point reloads the named order's operations from its BOM and saves it; permission is left to the save.

**Open questions**

- No caller was found in the application.

**Evidence** [work_order.py L3721–3725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3721-L3725) `set_work_order_ops`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-418"></a>

### E-MFG-WO-418 · Building a stock entry from a work order

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_stock_entry` · applies to Work Order, Stock Entry · confidence high

Read permission on the order is required. An unsaved entry of the requested purpose is built with the order, its company, BOM and multi level option, with the quantity as given (zero allowed), else order quantity less produced. A group work in progress warehouse is not used. A Material Transfer for Manufacture targets the work in progress warehouse. Every other purpose takes from the work in progress warehouse, or from the source warehouse when the order skips transfer without using WIP, into the finished goods warehouse, and takes the BOM `inspection_required` flag. The project is copied, and the subcontracting inward order for transfer and manufacture. For Disassemble the entry instead takes from the finished goods warehouse into the given target warehouse, else the source warehouse, and records the chosen source entry. The additional transfer flag is set as passed, items are then fetched, and finished good serial and batch numbers are set unless disassembling.

**Formula**

default qty = qty - produced_qty

**Evidence** [work_order.py L3728–3786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3728-L3786) `make_stock_entry`; [work_order.js L1382–1393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1382-L1393) `<module>`

**Tests cited** `TestWorkOrder.test_make_stock_entry_for_customer_provided_item`

---

<a id="e-mfg-wo-419"></a>

### E-MFG-WO-419 · Purpose specific fields of generated stock entries

`defaulting` · trigger `called-by:make_stock_entry` · applies to Stock Entry · confidence high

For purposes Material Transfer for Manufacture and Manufacture the order's subcontracting inward order is carried onto the entry. Every purpose other than the transfer also takes the BOM's `inspection_required` when the order has a BOM. A Disassemble entry takes from the finished goods warehouse into the requested target warehouse (else the order's `source_warehouse`) and records the source stock entry if given. The standard Stock Entry Type of the purpose is set and the additional transfer flag is stored as passed.

**Evidence** [work_order.py L3750–3781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3750-L3781) `make_stock_entry`; [stock_entry.py L2850–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2850-L2854) `StockEntry.set_stock_entry_type`

---

<a id="e-mfg-wo-420"></a>

### E-MFG-WO-420 · Quantity still available to disassemble

`calculation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.get_disassembly_available_qty` · applies to Stock Entry · confidence high

Read permission on the source entry is required. The available quantity is its finished quantity less process loss less the finished quantity of other submitted Disassemble entries referring to it, rounded to the precision of `fg_completed_qty`. An unknown entry gives zero. The entry currently being edited (`current_se_name`) is left out of the already disassembled total.

**Conditions**

- The stock entry validation refuses a larger disassembly

**Formula**

available = round(fg_completed_qty - process_loss_qty - disassembled)

**Evidence** [work_order.py L3789–3812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3789-L3812) `get_disassembly_available_qty`; [stock_entry.py L1711–1713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1711-L1713) `StockEntry.validate_source_stock_entry`

**Tests cited** `TestWorkOrder.test_disassembly_available_qty_has_no_float_noise`, `TestWorkOrder.test_disassembly_after_process_loss_uses_the_finished_good_qty`

---

<a id="e-mfg-wo-421"></a>

### E-MFG-WO-421 · Company default manufacturing warehouses

`defaulting` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.get_default_warehouse` · applies to Work Order, Company · confidence high

Select permission on the company is required. Its default work in progress, finished goods and scrap warehouses are returned; new forms and production plan order creation use them.

**Evidence** [work_order.py L3815–3825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3815-L3825) `get_default_warehouse`; [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`; [work_order.js L110–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L110-L116) `<module>`

---

<a id="e-mfg-wo-423"></a>

### E-MFG-WO-423 · Which required rows belong to a job card operation

`data-model` · trigger `called-by:distribute_transfers_over_rows` · applies to Work Order, Job Card · confidence high

When both the row and the job card have an operation row number, the numbers must be equal. Otherwise a row without an operation matches any, and a row with one must match the operation name.

**Evidence** [work_order.py L3856–3861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3856-L3861) `is_row_of_operation`

---

<a id="e-mfg-wo-424"></a>

### E-MFG-WO-424 · Proportional split of a quantity over rows

`calculation` · trigger `called-by:distribute_over_rows` · applies to Work Order · confidence high

Each row but the last gets the quantity times its share of total required quantity (zero if the total is zero); the last gets whatever remains. No rounding is applied.

**Formula**

share = qty * row required / total required; last = qty - other shares

**Evidence** [work_order.py L3911–3918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3911-L3918) `split_item_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-425"></a>

### E-MFG-WO-425 · Splitting item totals over required rows

`calculation` · trigger `called-by:WorkOrder.update_consumed_qty_for_required_items` · applies to Work Order · confidence high

Required rows are grouped by item and each group's total (zero when absent) is split proportionally by required quantity. It serves consumed and returned quantities and the BOM variance report.

**Evidence** [work_order.py L3889–3897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3889-L3897) `distribute_over_rows`; [work_order.py L2547–2552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2547-L2552) `WorkOrder.update_returned_qty`

---

<a id="e-mfg-wo-426"></a>

### E-MFG-WO-426 · Consumed quantity by item for work orders

`calculation` · trigger `called-by:WorkOrder.get_consumed_qty_by_item, BOM Variance Report` · applies to Work Order, Stock Entry · confidence medium

Stock quantity of rows with a source warehouse in submitted entries of the consumption purposes is summed per order and item, using the original item when set. Returns are excluded by their purpose.

**Open questions**

- The exclusion of returns relies on the purpose list; is_return is not filtered.

**Evidence** [work_order.py L3864–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3864-L3886) `get_consumed_qty_by_work_order`

---

<a id="e-mfg-wo-427"></a>

### E-MFG-WO-427 · Allowed quantity to transfer for a required row

`calculation` · trigger `called-by:WorkOrder.validate_incoming_material_demand, Stock Entry transfer checks` · applies to Work Order, Stock Entry · confidence high

The allowance for a required row is its requirement for the order's target quantity plus the extra transfer percentage of the original required quantity. Without an order, the target part is the plain quantity passed in. With an order, the target quantity is `qty` plus `process_loss_qty` when the order completes on Manufactured Qty, else `qty`; if that differs from `qty`, the requirement is scaled by target over `qty` and rounded up for a whole number unit (after rounding to 9 decimals).

**Settings**

- Manufacturing Settings `transfer_extra_materials_percentage`

**Formula**

allowed = scaled required + required * percentage / 100

**Evidence** [work_order.py L3900–3908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3900-L3908) `get_allowed_transfer_qty`; [work_order.py L230–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L230-L233) `WorkOrder.target_qty`; [work_order.py L235–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L235-L245) `WorkOrder.get_required_qty_for_target`; [stock_entry.py L6559–6564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6559-L6564) `ceil_qty_if_uom_has_whole_number`

---

<a id="e-mfg-wo-429"></a>

### E-MFG-WO-429 · Item details of an edited row

`defaulting` · trigger `called-by:WorkOrder.set_details_for_edited_items` · applies to Work Order, Item · confidence high

Item name, description, alternative and include in manufacturing flags come from the item, unless the row already carries the new item's name (and the previous row did not have it), so form choices survive.

**Evidence** [work_order.py L3921–3930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3921-L3930) `set_item_details`

---

<a id="e-mfg-wo-430"></a>

### E-MFG-WO-430 · Detecting an edited required row

`validation` · trigger `called-by:WorkOrder.set_details_for_edited_items` · applies to Work Order · confidence high

A previously saved row is edited when its item code changed. A new row is edited when rate or item name is missing or it matches no BOM item.

**Evidence** [work_order.py L3933–3936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3933-L3936) `is_edited_item`

---

<a id="e-mfg-wo-431"></a>

### E-MFG-WO-431 · Matching a row to a BOM item

`data-model` · trigger `called-by:is_edited_item` · applies to Work Order, BOM · confidence high

BOM items are looked up by item and operation, then item and operation row, then item code alone; the first hit wins.

**Evidence** [work_order.py L3939–3942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3939-L3942) `find_bom_item`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-432"></a>

### E-MFG-WO-432 · Batch size flags of operations

`data-model` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to Operation · confidence high

For the named operations, whether each creates job cards by batch size is read in one query without a row limit; no names give an empty result.

**Evidence** [work_order.py L3945–3958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3945-L3958) `get_batch_size_flags`

---

<a id="e-mfg-wo-433"></a>

### E-MFG-WO-433 · Operation time per unit

`calculation` · trigger `called-by:WorkOrder.set_work_order_operations` · applies to Work Order, BOM · confidence high

Batch based operations (by operation flag or BOM quantity costing) with a batch size take time times units divided by batch size. Others take time times the quantity factor for sub assemblies, or time divided by BOM quantity at the top level.

**Formula**

per batch: time * units / batch_size; else time * qty or time / qty

**Evidence** [work_order.py L3961–3965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3961-L3965) `get_operation_time_per_unit`

---

<a id="e-mfg-wo-434"></a>

### E-MFG-WO-434 · Output a work order counts against its sales order

`calculation` · trigger `called-by:WorkOrder.get_work_order_qty_against_sales_order, WorkOrder.get_ordered_qty_of_plan_item, WorkOrder.validate_work_order_against_so, Sales Order get_work_order_items` · applies to Work Order, Sales Order · confidence high

The loss is the larger of the recorded counted loss and the plan item's loss percentage of the order quantity. The counted output is the larger of produced quantity and order quantity less that loss. A Closed order counts only what it produced.

**Formula**

loss = max(recorded, qty * pct / 100); counted = Closed ? produced : max(produced, qty - loss)

**Evidence** [work_order.py L3968–3975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3968-L3975) `qty_against_sales_order`

**Tests cited** `TestWorkOrder.test_sales_order_counts_planned_process_loss_from_production_plan`, `TestWorkOrder.test_closed_work_order_keeps_produced_qty_on_sales_order`

---

<a id="e-mfg-wo-435"></a>

### E-MFG-WO-435 · Recorded process loss counted by completion basis

`calculation` · trigger `called-by:qty_against_sales_order, get_planned_qty (stock_balance), Subcontracting Inward Order` · applies to Work Order · confidence high

Recorded process loss counts only when the completion basis is not Manufactured Qty; otherwise it is zero because the lost quantity is made again.

**Evidence** [work_order.py L3978–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3978-L3979) `counted_process_loss_qty`; [stock_balance.py L258–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L258-L262) `get_planned_qty`

---

<a id="e-mfg-wo-436"></a>

### E-MFG-WO-436 · Status change guard

`validation` · trigger `called-by:stop_unstop` · applies to Work Order · confidence high

Only the statuses the action allows may be set, and only on a submitted order. Stop and resume allow Stopped and Resumed; close allows Closed.

**Refused when**

- The requested status is not allowed for this action
- The order is not submitted

**Evidence** [work_order.py L3982–3987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3982-L3987) `validate_status_change`; [work_order.py L3999–3999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3999-L3999) `stop_unstop`; [work_order.py L4071–4071](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4071-L4071) `close_work_order`

---

<a id="e-mfg-wo-437"></a>

### E-MFG-WO-437 · Stopping and resuming a work order

`state` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.stop_unstop` · applies to Work Order, Bin · confidence high

Write permission on Work Order and on the particular order is required. A Closed order cannot be stopped or resumed. The status is updated, planned quantity recomputed, the user notified, and the new status returned. The status passed must be Stopped or Resumed and the order must be submitted ([E-MFG-WO-436](/kb/rules/e-mfg-wo-4/#e-mfg-wo-436)).

**Refused when**

- The order is Closed
- The requested status is not Stopped or Resumed, or the order is not submitted.

**Evidence** [work_order.py L3990–4009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3990-L4009) `stop_unstop`; [work_order.js L1396–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1396-L1399) `<module>`; [work_order.py L3982–3987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3982-L3987) `validate_status_change`

**Tests cited** `TestJobCard.test_no_timer_action_when_work_order_closed_or_stopped`, `TestWorkOrder.test_job_card_cancel_keeps_closed_and_stopped_status`

---

<a id="e-mfg-wo-438"></a>

### E-MFG-WO-438 · Sales order search for a work order

`report` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.query_sales_order` · applies to Work Order, Sales Order · confidence high

The sales order picker lists submitted orders, respecting the user's permissions, that hold the production item as a line or as a packed item. The typed text is not applied as a filter.

**Edge cases**

- No paging arguments are passed to the query.

**Evidence** [work_order.py L4012–4027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4012-L4027) `query_sales_order`

---

<a id="e-mfg-wo-439"></a>

### E-MFG-WO-439 · Creating job cards on request

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_job_card` · applies to Work Order, Job Card · confidence medium

For each chosen operation, its row data is read from the order (BOM falling back to the parent BOM), the quantity validated, then split by batch size into as many job cards as needed, inserting each. No capacity planning is applied, and no explicit permission check precedes the insert.

**Conditions**

- The dialog offers operations whose completed plus loss differs from their target and prefills the positive pending quantity

**Open questions**

- The pending quantity checked is the one sent by the client; the server does not recompute it here.

**Evidence** [work_order.py L4030–4045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4030-L4045) `make_job_card`; [work_order.js L409–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L409-L420) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-440"></a>

### E-MFG-WO-440 · Operation data copied to a requested job card

`data-model` · trigger `called-by:make_job_card` · applies to Work Order, Job Card · confidence high

The order operation row named by the dialog supplies `idx`, workstation and workstation type, source, finished goods and work in progress warehouses, finished good, BOM (the row's, else the parent BOM sent by the caller), the subcontracting flag and output quantity; these replace what the dialog sent. Operation name, quantity, pending quantity, batch size and sequence number stay as sent by the dialog. A name that is not an operation row of the order returns nothing, and merging that empty result fails, so the request is aborted.

**Evidence** [work_order.py L4048–4062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4048-L4062) `get_operation_details`; [work_order.py L4035–4045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4035-L4045) `make_job_card`

---

<a id="e-mfg-wo-441"></a>

### E-MFG-WO-441 · Quantity checks for requested job cards

`validation` · trigger `called-by:make_job_card` · applies to Work Order, Job Card · confidence high

Before cards are created for an operation requested by the user, its requested quantity must be greater than zero and must not exceed its `pending_qty`; missing values count as zero. Both values are those sent with the request.

**Refused when**

- The quantity is zero or negative
- The quantity exceeds the pending quantity

**Evidence** [work_order.py L4189–4204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4189-L4204) `validate_operation_data`

---

<a id="e-mfg-wo-442"></a>

### E-MFG-WO-442 · Closing a work order

`state` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.close_work_order` · applies to Work Order, Job Card · confidence high

Write permission on the order is required; it must be submitted and not already Closed. With operations, any submitted job card in Work In Progress among those visible to the user blocks closing. The status is set, the closing side effects run, and the status returned.

**Steps**

1. Set status.
2. Update sales order, material request, planned and ordered quantities and Bin reservation.
3. Update stock reservations when reserving.
4. Update inward order received items and discard draft job cards.

**Refused when**

- The order is already Closed
- Job cards are in Work In Progress

**Evidence** [work_order.py L4065–4094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4065-L4094) `close_work_order`; [work_order.py L1311–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1311-L1323) `WorkOrder.on_close_or_cancel`

**Tests cited** `TestWorkOrder.test_close_work_order`

---

<a id="e-mfg-wo-443"></a>

### E-MFG-WO-443 · Quantity basis of an operation

`calculation` · trigger `called-by:job card creation, batch splitting, loss conversion, BOM generation and other operation calculations` · applies to Work Order, Job Card · confidence high

The quantity an operation works on is its `output_qty` when the order tracks semi finished goods and that quantity is non-zero. In every other case it is the order's `qty`.

**Evidence** [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`

---

<a id="e-mfg-wo-444"></a>

### E-MFG-WO-444 · Process loss carried from earlier operations

`calculation` · trigger `called-by:get_operation_target_qty, WorkOrder.onload, Job Card and Stock Entry loss calculations` · applies to Work Order, Job Card · confidence high

When the order tracks semi finished goods there is no upstream loss (zero). Otherwise operation rows are sorted and grouped by `sequence_id` and walked in ascending order, stopping before the group of the given operation when one is given. Each group adds the largest `process_loss_qty` among its rows; from the second group on, each row's loss is first capped at what remained: the smallest `completed_qty` of the previous group less the row's completed quantity, never below zero. The total is not rounded.

**Edge cases**

- Without a given operation every group counts, which gives the loss before the finished goods.
- A missing sequence number counts as zero.

**Formula**

loss += max(min(row loss, max(available - row completed, 0))); available = min(completed)

**Evidence** [work_order.py L4104–4130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4104-L4130) `get_upstream_process_loss`

**Tests cited** `TestWorkOrder.test_operation_targets_include_upstream_process_loss`, `TestJobCard.test_upstream_process_loss_in_manufacturing`

---

<a id="e-mfg-wo-445"></a>

### E-MFG-WO-445 · Target quantity of an operation

`calculation` · trigger `called-by:WorkOrder.update_operation_status, WorkOrder.onload, WorkOrder.show_create_job_card_button` · applies to Work Order, Job Card · confidence high

The target is the operation quantity less upstream loss, rounded to the precision of `completed_qty`.

**Formula**

target = round(operation qty - upstream loss)

**Evidence** [work_order.py L4133–4138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4133-L4138) `get_operation_target_qty`

**Tests cited** `TestWorkOrder.test_operation_target_rounds_upstream_process_loss`

---

<a id="e-mfg-wo-446"></a>

### E-MFG-WO-446 · Splitting an operation quantity into job cards

`calculation` · trigger `called-by:WorkOrder.create_job_card, make_job_card` · applies to Work Order, Job Card · confidence high

If the operation does not create cards by batch size, the row's batch size is replaced by the row's requested `qty`, or by the operation quantity when none was requested. The next card takes one batch when the remaining quantity is at least the batch size, and the remainder is reduced by it; otherwise the card takes all that remains. The card quantity, then serial numbers, are set on the row and the leftover is returned; callers repeat until nothing is left.

**Edge cases**

- A batch size of zero or blank sends the whole remaining quantity to one card.
- No rounding is applied, so a fractional leftover becomes its own card.

**Evidence** [work_order.py L4141–4154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4141-L4154) `split_qty_based_on_batch_size`; [work_order.py L4041–4045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4041-L4045) `make_job_card`

**Tests cited** `TestWorkOrder.test_batch_size_for_fg_item`

---

<a id="e-mfg-wo-447"></a>

### E-MFG-WO-447 · Serial numbers allotted to a job card

`automation` · trigger `called-by:split_qty_based_on_batch_size` · applies to Job Card, Serial No · confidence high

Only for orders with `has_serial_no`: the serial numbers of the order and production item, less those on draft or submitted job cards of this order for the same operation row (`operation_id`), are sorted, and the first ones up to the whole part of the card quantity are stored on the row, one per line. If none are left the value is empty; no shortage is reported.

**Evidence** [work_order.py L4157–4171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4157-L4171) `get_serial_nos_for_job_card`

---

<a id="e-mfg-wo-448"></a>

### E-MFG-WO-448 · Serial numbers belonging to a work order

`data-model` · trigger `called-by:get_serial_nos_for_job_card` · applies to Serial No, Work Order · confidence high

All serial number records of the order and production item are listed regardless of status.

**Evidence** [work_order.py L4174–4186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4174-L4186) `get_serial_nos_for_work_order`

---

<a id="e-mfg-wo-449"></a>

### E-MFG-WO-449 · Initial fields of a job card

`data-model` · trigger `called-by:make_job_card, WorkOrder.prepare_data_for_job_card` · applies to Job Card, Work Order · confidence high

A new card records the order, operation, workstation type and workstation, the row number as `operation_row_id`, the operation row id, today's posting date, the card quantity (the split quantity, else the order quantity), and the order's BOM, project and company. From the operation row it takes `sequence_id`, `hour_rate`, serial numbers, skip material transfer, backflush from work in progress, finished good, the semi finished BOM (row `bom_no`) and the subcontracting flag. Time required is the row `time_in_mins` (0 if absent) divided by the operation quantity, times the card quantity, unrounded. Source warehouse is the row's else the order's; target warehouse is the row finished goods warehouse else the order's.

**Edge cases**

- For cards requested from the form the operation row is the dialog data plus a few server values, so no hour rate is supplied from the order.

**Formula**

time_required = time_in_mins / operation qty * card qty

**Evidence** [work_order.py L4207–4228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4207-L4228) `create_job_card`; [work_order.py L4232–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4232-L4237) `create_job_card`

---

<a id="e-mfg-wo-450"></a>

### E-MFG-WO-450 · Work in progress warehouse, materials and insertion of a job card

`automation` · trigger `called-by:make_job_card, WorkOrder.prepare_data_for_job_card` · applies to Job Card, Work Order · confidence high

The card's work in progress warehouse is the order's, else the row's, when the order does not skip transfer or takes material from work in progress; otherwise it is the order's source warehouse, else the row's. Required items are loaded on the card when semi finished goods are tracked, or when material is transferred against job cards and transfer is not skipped; secondary items are also loaded for semi finished goods. On automatic creation mandatory field checks are ignored, time logs are scheduled first if capacity planning was requested, the card is inserted and a message with its link is shown. With capacity planning the status is then forced to Open so the added time logs do not mark it as in progress.

**Evidence** [work_order.py L4229–4260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4229-L4260) `create_job_card`; [work_order.py L4240–4260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4240-L4260) `create_job_card`

---

<a id="e-mfg-wo-451"></a>

### E-MFG-WO-451 · Operation row lookup by operation and workstation

`data-model` · trigger `called-by:get_work_order_operation_data` · applies to Work Order · confidence medium

The first operation row matching both operation and workstation is returned. No caller was found.

**Open questions**

- Appears unused.

**Evidence** [work_order.py L4263–4266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4263-L4266) `get_work_order_operation_data`

---

<a id="e-mfg-wo-452"></a>

### E-MFG-WO-452 · Creating a pick list for a quantity

`integration` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.create_pick_list (Work Order form, Pick List Get Items)` · applies to Work Order, Pick List · confidence high

The quantity comes from the argument, else from `for_qty` in the target document, and must be positive ([E-MFG-WO-457](/kb/rules/e-mfg-wo-4/#e-mfg-wo-457)). The share of the order it represents, quantity divided by order `qty` with no upper cap, drives the material allocation ([E-MFG-WO-453](/kb/rules/e-mfg-wo-4/#e-mfg-wo-453), [E-MFG-WO-454](/kb/rules/e-mfg-wo-4/#e-mfg-wo-454)). The submitted order is mapped to an unsaved Pick List with only the required rows that have an allocation, not copying `transferred_qty`; an empty list is refused. Its purpose is set to Material Transfer for Manufacture, `for_qty` recorded, and item locations filled unless it is to be picked manually.

**Refused when**

- The quantity is not a positive finite number.
- No material is left to transfer, request or pick.

**Evidence** [work_order.py L4269–4287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4269-L4287) `create_pick_list`; [work_order.py L4290–4298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4290-L4298) `_pick_list_mapping`; [work_order.js L1353–1362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1353-L1362) `<module>`; [work_order.py L4378–4382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4378-L4382) `_validated_for_qty`; [work_order.py L4385–4390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4385-L4390) `_validate_material_is_pending`

**Tests cited** `TestWorkOrder.test_pick_list_rejects_nonpositive_qty`, `TestWorkOrder.test_material_transferred_full_via_pick_list_flow`

---

<a id="e-mfg-wo-453"></a>

### E-MFG-WO-453 · Allocating requested material demand: pending pool

`calculation` · trigger `called-by:create_pick_list` · applies to Work Order, Material Request, Pick List · confidence high

Per item, the pending pool is the sum over its required rows of the requirement for the order's target quantity, less requested and picked quantities (taken once per item, from its first row) and transferred quantities (summed over rows), rounded to the precision of `required_qty`. The item's demand is its total required quantity times the requested fraction, rounded ([E-MFG-WO-455](/kb/rules/e-mfg-wo-4/#e-mfg-wo-455)), and capped at the pool.

**Edge cases**

- The pool itself is not rounded up for whole number units, so a fractional pending quantity can be allocated.
- A zero or negative pool allocates nothing for the item.

**Formula**

pool = round(target - requested - picked - transferred); demand = min(round(required * fraction), pool)

**Evidence** [work_order.py L4302–4334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4302-L4334) `_allocate_material_demand`

**Tests cited** `TestWorkOrder.test_material_request_qty_capped_at_pending_qty`

---

<a id="e-mfg-wo-454"></a>

### E-MFG-WO-454 · Allocating demand over warehouse and operation groups

`calculation` · trigger `called-by:_allocate_material_demand` · applies to Work Order · confidence high

Each item, source warehouse and operation group gets the smaller of its required quantity times the fraction and its proportional share of the pool, rounded, and never above what remains of the item's demand. Items with no required quantity and zero results are skipped.

**Formula**

group = min(round(min(required * fraction, pool * required / item required)), remaining)

**Evidence** [work_order.py L4336–4348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4336-L4348) `_allocate_material_demand`; [work_order.py L4359–4361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4359-L4361) `_allocation_key`

**Tests cited** `TestWorkOrder.test_material_request_qty_scales_with_requested_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-455"></a>

### E-MFG-WO-455 · Rounding of material demand

`calculation` · trigger `called-by:_allocate_material_demand` · applies to Work Order · confidence high

Whole number units round up after first rounding to 9 decimals, so tiny float excess adds no unit; other units round to the field precision.

**Formula**

whole: ceil(round(q, 9)); else round(q, precision)

**Evidence** [work_order.py L4351–4356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4351-L4356) `_round_demand`

---

<a id="e-mfg-wo-456"></a>

### E-MFG-WO-456 · One request line per item unless duplicates are allowed

`calculation` · trigger `called-by:make_material_request` · applies to Material Request, Work Order · confidence high

For a material request only, when Buying Settings `allow_multiple_items` is off, the allocations of all warehouse and operation groups of an item are added into the item's first group. Only the row of that group is then requested, so its source warehouse becomes the origin for the whole quantity.

**Settings**

- Buying Settings `allow_multiple_items`

**Evidence** [work_order.py L4364–4375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4364-L4375) `_merge_allocation_per_item`; [work_order.py L4510–4511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4510-L4511) `make_material_request`

---

<a id="e-mfg-wo-457"></a>

### E-MFG-WO-457 · Requested quantity must be positive

`validation` · trigger `called-by:create_pick_list, make_material_request` · applies to Material Request, Pick List · confidence high

The quantity for a pick list or material request is converted to a number (missing or non-numeric becomes zero) and refused unless it is finite and greater than zero. A material request without a quantity skips this check.

**Refused when**

- The quantity is zero, negative or not finite.

**Evidence** [work_order.py L4378–4382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4378-L4382) `_validated_for_qty`; [work_order.py L4503–4507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4503-L4507) `make_material_request`; [work_order.py L4271–4274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4271-L4274) `create_pick_list`

---

<a id="e-mfg-wo-458"></a>

### E-MFG-WO-458 · No pending material to request or pick

`validation` · trigger `called-by:make_material_request` · applies to Material Request, Pick List · confidence high

If no rows remain after mapping, creation is refused because everything is already transferred, requested or picked.

**Refused when**

- All required items are already covered

**Evidence** [work_order.py L4385–4390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4385-L4390) `_validate_material_is_pending`; [work_order.py L4516–4516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4516-L4516) `make_material_request`; [work_order.py L4280–4280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4280-L4280) `create_pick_list`

---

<a id="e-mfg-wo-459"></a>

### E-MFG-WO-459 · Pick list line quantities

`calculation` · trigger `called-by:create_pick_list` · applies to Pick List · confidence high

Each mapped pick list row takes the allocation of its item, source warehouse and operation group as both quantity and stock quantity, in the item's stock unit with conversion factor 1. The allocation is consumed by the first row of the group, so further rows of the same group, and rows with no positive allocation, are deleted.

**Evidence** [work_order.py L4393–4403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4393-L4403) `_set_pick_list_item_qty`

---

<a id="e-mfg-wo-460"></a>

### E-MFG-WO-460 · Reserved quantity for production: status and demand filter

`calculation` · trigger `called-by:Bin.update_reserved_qty_for_production, Bin.set_pending_and_reserved_qty` · applies to Bin, Work Order · confidence high

The reserved quantity of an item in a warehouse sums over required rows of submitted orders drawing from it that are not Stopped, Completed or Closed, whose target required quantity exceeds transferred or consumed, and whose item is not made by an earlier operation of the same order. No result is zero.

**Edge cases**

- With the optional production plan arguments the query takes the raw required quantity of orders that have a plan and applies no status or remaining quantity filter; neither Bin caller passes them.
- The sum is not rounded.

**Evidence** [work_order.py L4437–4461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4437-L4461) `get_reserved_qty_for_production`; [bin.py L153–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L153-L153) `Bin.update_reserved_qty_for_production`; [work_order.py L4419–4423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4419-L4423) `get_reserved_qty_for_production`; [bin.py L91–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L91-L91) `Bin.set_pending_and_reserved_qty`

**Tests cited** `TestWorkOrder.test_reserved_qty_for_production_submit`

---

<a id="e-mfg-wo-461"></a>

### E-MFG-WO-461 · Reserved quantity for production: per row quantity

`calculation` · trigger `called-by:get_reserved_qty_for_production` · applies to Bin, Work Order · confidence high

Without skipping transfer the row holds target required less transferred, else target required less consumed, never below zero. Quantity taken over by subcontracting orders is removed: the row is capped at target required less subcontracted, and zero if that is not positive.

**Formula**

q = max(required - transferred or consumed, 0); q = max(min(q, required - subcontracted), 0)

**Evidence** [work_order.py L4419–4435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4419-L4435) `get_reserved_qty_for_production`

---

<a id="e-mfg-wo-462"></a>

### E-MFG-WO-462 · Target required quantity used for reservation

`calculation` · trigger `called-by:get_reserved_qty_for_production` · applies to Work Order, Bin · confidence high

When the order completes on Manufactured Qty and has process loss, the requirement of a row is `required_qty` times (`qty` plus `process_loss_qty`) divided by `qty`, rounded up when the item's stock unit must be a whole number; otherwise it is the plain required quantity.

**Edge cases**

- The round up is applied directly in the database without first trimming floating point noise, unlike the in-document calculation.

**Formula**

required * (qty + loss) / qty

**Evidence** [work_order.py L4464–4478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4464-L4478) `_target_required_qty`; [work_order.py L4414–4417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4414-L4417) `get_reserved_qty_for_production`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-463"></a>

### E-MFG-WO-463 · Materials made by an earlier operation are not reserved

`data-model` · trigger `called-by:get_reserved_qty_for_production` · applies to Work Order · confidence high

A required row is left out when an operation of the same order whose position is earlier than the row's `operation_row_id` produces the row's item as its finished good. Rows with no operation row number are never left out.

**Evidence** [work_order.py L4481–4492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4481-L4492) `_earlier_operation_making_item`

---

<a id="e-mfg-wo-464"></a>

### E-MFG-WO-464 · Creating a material request for transfer

`integration` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_material_request` · applies to Work Order, Material Request · confidence high

Permission to create Material Requests is required. The quantity comes from the argument, else from the mapping arguments; without one the fraction is 1 (the whole requirement, still capped by what is pending), else it is the validated quantity divided by order `qty`. The allocation is computed ([E-MFG-WO-453](/kb/rules/e-mfg-wo-4/#e-mfg-wo-453), [E-MFG-WO-454](/kb/rules/e-mfg-wo-4/#e-mfg-wo-454), [E-MFG-WO-456](/kb/rules/e-mfg-wo-4/#e-mfg-wo-456)) and the submitted order is mapped to an unsaved request of type Material Transfer carrying the order in `work_order`, with only allocated rows; no rows is refused.

**Refused when**

- The user may not create Material Requests.
- A supplied quantity is not positive.
- No material is left to transfer, request or pick.

**Evidence** [work_order.py L4495–4518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4495-L4518) `make_material_request`; [work_order.py L4521–4537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4521-L4537) `_material_request_mapping`; [work_order.js L1335–1337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1335-L1337) `<module>`; [work_order.py L4378–4382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4378-L4382) `_validated_for_qty`; [work_order.py L4385–4390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4385-L4390) `_validate_material_is_pending`

**Tests cited** `TestWorkOrder.test_material_request_maps_only_selected_rows`, `TestWorkOrder.test_material_request_rejects_nonpositive_qty`

---

<a id="e-mfg-wo-465"></a>

### E-MFG-WO-465 · Material request line values

`defaulting` · trigger `called-by:make_material_request` · applies to Material Request · confidence high

Each request line takes its group allocation as quantity (the line is deleted if there is none), the order's work in progress warehouse as destination, today as schedule date, the row's source warehouse as origin and the row's stock unit as unit.

**Evidence** [work_order.py L4540–4548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4540-L4548) `_set_material_request_item`; [work_order.py L4528–4533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4528-L4533) `_material_request_mapping`

---

<a id="e-mfg-wo-466"></a>

### E-MFG-WO-466 · Returning unconsumed materials of a work order

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_stock_return_entry` · applies to Work Order, Stock Entry · confidence high

Read permission on the order is required. `get_available_materials` builds one entry per item, warehouse and original item from the detail rows that have a source warehouse in the order's submitted Stock Entries of the purposes Manufacture, Material Consumption for Manufacture and Material Transfer for Manufacture, and keeps an entry even when its remaining quantity is zero or negative. Nothing is returned only when there are no such rows at all. Otherwise an unsaved Material Transfer for Manufacture entry with `is_return` on is built for the order's company and BOM with the standard type, moving material back from the warehouse it was transferred to into the warehouse it came from. A material gets a row only when its remaining quantity, rounded up for a whole number unit, is not zero at the precision of `qty`, so after full consumption the returned entry has no item rows.

**Edge cases**

- An empty return entry, not an empty result, is produced when everything transferred has been consumed.
- A negative remaining quantity is not filtered out.

**Evidence** [work_order.py L4551–4570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4551-L4570) `make_stock_return_entry`; [stock_entry.py L5296–5299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5296-L5299) `StockEntry.add_transfered_raw_materials_in_items`; [stock_entry.py L6951–6997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6951-L6997) `get_available_materials`; [stock_entry.py L7116–7155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7116-L7155) `get_stock_entry_data`; [stock_entry.py L5321–5348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5321-L5348) `StockEntry.add_transfered_raw_materials_in_items`; [stock_entry.py L5485–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5485-L5505) `StockEntry.update_item_in_stock_entry_detail`

**Tests cited** `TestWorkOrder.test_non_consumed_material_return_against_work_order`, `TestWorkOrder.test_return_entry_uses_work_order_company`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-mfg-wo-467"></a>

### E-MFG-WO-467 · Serial and batch numbers issued per item and warehouse

`data-model` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items, WorkOrder.update_consumed_qty_in_stock_reservation` · applies to Work Order, Stock Entry · confidence high

From submitted entries of the order with the given purposes (material transfer by default), outward entries of non cancelled serial and batch bundles are grouped by item and warehouse into a serial set and absolute quantities per batch.

**Evidence** [work_order.py L4573–4625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4573-L4625) `get_row_wise_serial_batch`; [work_order.py L2723–2723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2723-L2723) `WorkOrder.update_consumed_qty_in_stock_reservation`

---

<a id="e-mfg-wo-468"></a>

### E-MFG-WO-468 · Releasing unused customer material from work orders

`calculation` · trigger `on_cancel of a Receive from Customer Stock Entry; on_submit of a Return Raw Material to Customer Stock Entry` · applies to Stock Reservation Entry, Subcontracting Inward Order · confidence high

For each inward order row of the entry, the shortfall is the entry's stock quantity less what is still reserved on that row for the inward order; only positive shortfalls are processed. The work order reservations taken from those rows ([E-MFG-WO-471](/kb/rules/e-mfg-wo-4/#e-mfg-wo-471)) are walked newest first, and each releases the smallest of its reserved less used quantity, the work order row's surplus ([E-MFG-WO-470](/kb/rules/e-mfg-wo-4/#e-mfg-wo-470)) and the remaining shortfall, rounded to the reserved quantity precision; zero or less is skipped. The quantity actually released reduces the surplus and shortfall. For a cancelled receipt the material is gone, so the source voucher quantity of the reservation is lowered too.

**Formula**

release = round(min(reserved - used, surplus, shortfall))

**Evidence** [work_order.py L4628–4649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4628-L4649) `release_unused_inward_reservations`; [subcontracting_inward_controller.py L1237–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1237-L1242) `SubcontractingInwardController.release_unused_work_order_reservations`; [subcontracting_inward_controller.py L1224–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1224-L1242) `SubcontractingInwardController.release_unused_work_order_reservations`; [subcontracting_inward_controller.py L1098–1100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1098-L1100) `SubcontractingInwardController.cancel_stock_reservation_entries_for_inward`; [subcontracting_inward_controller.py L1209–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1217) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`

---

<a id="e-mfg-wo-469"></a>

### E-MFG-WO-469 · Restoring customer material to work orders after a return is cancelled

`calculation` · trigger `on_cancel of a Return Raw Material to Customer Stock Entry` · applies to Stock Reservation Entry, Subcontracting Inward Order · confidence high

When a return entry is cancelled, the quantity based work order reservations taken from the returned inward order rows ([E-MFG-WO-471](/kb/rules/e-mfg-wo-4/#e-mfg-wo-471)) are walked newest first. Each is raised by the smallest of `voucher_qty` less `reserved_qty`, the free reserved quantity of the inward row (`free_qty`) and the returned quantity still to restore (`return_qty`), rounded to the precision of `reserved_qty`; a result of zero or less is skipped. After each raise both the free quantity and the quantity still to restore of that inward row are reduced by the amount, so later reservations of the same row can only receive what remains.

**Evidence** [work_order.py L4652–4670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4652-L4670) `restore_inward_reservations`; [subcontracting_inward_controller.py L1219–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1219-L1224) `SubcontractingInwardController.get_inward_row_qty`; [subcontracting_inward_controller.py L1211–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1211-L1214) `<module>`; [work_order.py L4704–4713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4704-L4713) `get_inward_reservations`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-mfg-wo-470"></a>

### E-MFG-WO-470 · Surplus of a work order row reservation

`calculation` · trigger `called-by:release_unused_inward_reservations` · applies to Work Order, Stock Reservation Entry · confidence high

For each work order required row among the reservations selected for the inward rows concerned, the needed quantity is the larger of the row's required quantity and the total used by those reservations; the surplus is their total reserved quantity less that need.

**Edge cases**

- Reservations of the same required row that come from other inward rows are not part of either total.

**Formula**

surplus = sum reserved - max(required, sum used)

**Evidence** [work_order.py L4673–4684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4673-L4684) `get_unused_inward_qty`

---

<a id="e-mfg-wo-471"></a>

### E-MFG-WO-471 · Selecting inward order reservations

`data-model` · trigger `called-by:release_unused_inward_reservations` · applies to Stock Reservation Entry · confidence high

Submitted quantity based work order reservations sourced from the given inward order rows are selected newest first and locked, with used quantity as delivered plus transferred plus consumed.

**Evidence** [work_order.py L4687–4714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4687-L4714) `get_inward_reservations`

---

<a id="e-mfg-wo-472"></a>

### E-MFG-WO-472 · Changing a work order reservation and returning the difference

`posting` · trigger `called-by:release_unused_inward_reservations` · applies to Stock Reservation Entry, Bin · confidence high

The reservation is locked, lowered by the quantity (raised when negative) but not below what it used, rounded to its precision, optionally with its voucher quantity lowered equally. Status, voucher reserved quantity, source reservations and Bin reserved stock are refreshed, and the actual released quantity returned.

**Formula**

reserved = round(max(reserved - qty, used))

**Evidence** [work_order.py L4717–4734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4717-L4734) `release_inward_reservation`

---

<a id="e-mfg-wo-476"></a>

### E-MFG-WO-476 · Header source warehouse is copied to every required item

`defaulting` · trigger `client` · applies to Work Order · confidence high

Choosing the header `source_warehouse` on the Work Order form writes it into the `source_warehouse` of every row of `required_items`, overwriting row values. An empty header value or an empty table changes nothing.

**Evidence** [work_order.js L147–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L147-L153) `<module>`; [transaction.js L3453–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3453-L3460) `<module>`

---

<a id="e-mfg-wo-477"></a>

### E-MFG-WO-477 · Label of the secondary items table

`report` · trigger `client` · applies to Work Order · confidence high

After the Work Order form is drawn, the secondary items table is labelled as taken from manufacture entries when the server flagged `secondary_items_generated`, and as taken from the BOM otherwise.

**Evidence** [work_order.js L134–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L134-L141) `<module>`

---

<a id="e-mfg-wo-478"></a>

### E-MFG-WO-478 · Material request and pick list from the work order form

`integration` · trigger `client` · applies to Work Order · confidence high

Both actions first compute the maximum requestable quantity ([E-MFG-WO-079](/kb/rules/e-mfg-wo-1/#e-mfg-wo-079)). When it is 0 or less, a message says that everything is already transferred, requested or picked, and nothing is created. Otherwise the user confirms a quantity in the quantity prompt, capped at that maximum with no allowance added ([E-MFG-WO-080](/kb/rules/e-mfg-wo-1/#e-mfg-wo-080)). Material Request then opens the document mapped by `make_material_request` with `for_qty`, and Create Pick List opens the one built by `create_pick_list` with `for_qty`.

**Refused when**

- Nothing is left to request or pick.

**Evidence** [work_order.js L1326–1345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1326-L1345) `<module>`; [work_order.js L1346–1368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1346-L1368) `<module>`

---

<a id="e-mfg-wo-480"></a>

### E-MFG-WO-480 · Manual time log skips the material transfer and pause checks

`validation` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.make_time_log` · applies to Job Card · confidence high

Unlike starting the timer, adding a manual time log to a Job Card (see [E-MFG-WO-217](/kb/rules/e-mfg-wo-2/#e-mfg-wo-217)) does not check that raw materials have been transferred and does not refuse a paused card. It checks only write permission, the draft state, the operation sequence and whatever the card's own save validations check.

**Refused when**

- The cited timer start refuses a paused card and tells the user to resume it instead; the manual time log has no such refusal.

**Evidence** [job_card.py L2673–2685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2673-L2685) `make_time_log`; [job_card.py L2249–2255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2249-L2255) `JobCard.start_timer`; [job_card.py L905–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L905-L938) `JobCard.add_time_log`

---

<a id="e-mfg-wo-482"></a>

### E-MFG-WO-482 · Resuming a job

`state` · trigger `api:JobCard.resume_job` · applies to Job Card · confidence high

Resuming a Job Card needs write permission on it, a draft card, a card that is paused and no time log with a From Time and no To Time. The paused flag (`is_paused`) is then written directly and one new log is added per employee on the card, or one without an employee when the card has none, from the given start time (default now) with completed quantity 0. Each new row is written at once and the card status is stored as Work In Progress. The time logs are then validated and the card is saved, which runs its normal validations. Resuming does not itself repeat the raw material transfer check made when the timer is started (see [E-MFG-WO-195](/kb/rules/e-mfg-wo-2/#e-mfg-wo-195)).

**Conditions**

- The caller has write permission.
- The card is a draft, is paused and has no running time log.

**Refused when**

- The caller lacks write permission on the Job Card.
- The card is not paused: the user is told the named card is not paused.
- A time log with a From Time and no end is still open: the user is told to set its To Time and then resume.
- The card is submitted or cancelled: refused by the draft check ([E-MFG-WO-198](/kb/rules/e-mfg-wo-2/#e-mfg-wo-198)).

**Evidence** [job_card.py L1873–1897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1873-L1897) `JobCard.resume_job`; [job_card.py L2185–2197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2185-L2197) `JobCard.add_time_logs_for_employess`; [job_card.py L2450–2452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2450-L2452) `JobCard.has_open_time_log`; [job_card.py L2161–2177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2161-L2177) `JobCard.add_time_logs`; [job_card.py L2339–2344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2339-L2344) `JobCard.validate_docstatus`

**Tests cited** `TestJobCard.test_job_card_timer_action_edge_cases`

---

<a id="e-mfg-wo-486"></a>

### E-MFG-WO-486 · Single timer row uses the list query limited to one card

`report` · trigger `api:erpnext.manufacturing.doctype.job_card.timer.get_job_card_timer` · applies to Job Card · confidence high

The single row request (see [E-MFG-WO-232](/kb/rules/e-mfg-wo-2/#e-mfg-wo-232)) runs the list routine filtered by the card name, with the default offset 0 and limit 1, so the record level permissions of the list apply in addition to the read check, and the timer action is likewise left empty without write permission.

**Evidence** [timer.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L49-L51) `get_job_card_timer`; [timer.py L54–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L54-L69) `get_timer_rows`; [timer.py L75–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L75-L76) `get_timer_rows`

---

<a id="e-mfg-wo-487"></a>

### E-MFG-WO-487 · Displayed non stock costs differ from the costs charged on manufacture

`data-model` · trigger `called-by:reading the non_stock_items property of a Work Order` · applies to Work Order · confidence high

The non stock list shown on a Work Order (see [E-MFG-WO-253](/kb/rules/e-mfg-wo-3/#e-mfg-wo-253)) is for display: it is scaled by the ordered quantity and reads the BOM's direct items only. The cost charged on a manufacture entry is computed separately, from the exploded items when the order uses a multi level BOM (outside job cards), and scaled by the entry's finished quantity divided by the BOM quantity.

**Evidence** [work_order.py L293–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L293-L309) `WorkOrder.non_stock_items`; [bom.py L2049–2082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2049-L2082) `add_non_stock_items_cost`

---

<a id="e-mfg-wo-488"></a>

### E-MFG-WO-488 · Material request completion follows the work order

`integration` · trigger `WorkOrder on_submit, on_cancel and close_work_order` · applies to Work Order, Material Request · confidence high

When a Work Order names both a material request and its line, the request is asked to recompute the completed (ordered) quantity of that line. The request's own rules apply: a Purchase request is left untouched, and for a Manufacture request the quantity is validated against the request allowance before it is stored.

**Evidence** [work_order.py L1881–1885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1881-L1885) `WorkOrder.update_completed_qty_in_material_request`; [material_request.py L502–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L502-L505) `MaterialRequest.update_completed_qty`; [material_request.py L538–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L538-L541) `MaterialRequest.update_completed_qty`

---

<a id="e-mfg-wo-489"></a>

### E-MFG-WO-489 · Serial or batch numbers of the finished good on a generated stock entry

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_stock_entry` · applies to Work Order · confidence high

Unless the purpose is Disassemble, the generated entry tries to pre-fill the finished good. It happens only when the order's production item is serialised or batched and Manufacturing Settings `make_serial_no_batch_from_work_order` is on; each finished item row of the production item that has no bundle yet gets a bundle built from the first available serial numbers, as many as the whole part of the row quantity. Otherwise nothing is added.

**Settings**

- Manufacturing Settings `make_serial_no_batch_from_work_order`: off means no pre-filled serial numbers.

**Evidence** [work_order.py L3783–3786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3783-L3786) `make_stock_entry`; [stock_entry.py L6085–6112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6085-L6112) `StockEntry.set_serial_no_batch_for_finished_good`

---

<a id="e-mfg-wo-490"></a>

### E-MFG-WO-490 · Creating a work order from a BOM still requires a default BOM

`validation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_work_order` · applies to Work Order · confidence high

The item details are looked up before the chosen BOM is applied, with refusal turned on. So even though a `bom_no` is passed, the request is refused when the item has no submitted default BOM (and its template has no default BOM) and no project was given. The BOM then set on the order is the passed one, or the variant's own default ([E-MFG-WO-412](/kb/rules/e-mfg-wo-4/#e-mfg-wo-412)).

**Refused when**

- No default BOM can be found for the item or its template when no project is given.

**Evidence** [work_order.py L3602–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3602-L3622) `make_work_order`; [work_order.py L3548–3571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3548-L3571) `get_item_details`

---

<a id="e-mfg-wo-491"></a>

### E-MFG-WO-491 · Reservation warehouse of an order that consumes from work in progress without transfer

`defaulting` · trigger `called-by:reserve_stock_for_work_order` · applies to Work Order · confidence medium

For a Work Order with `skip_transfer` and `from_wip_warehouse` set, every newly created reservation uses the order's `wip_warehouse` instead of the warehouse on the row being reserved. This applies to the order's required materials and also to finished good demand rows passed in after a manufacture entry, whose target warehouse is therefore overridden.

**Open questions**

- Whether overriding the finished goods warehouse is intended is not stated in the code.

**Evidence** [stock_reservation_entry.py L1437–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1437-L1444) `StockReservation.initialize_fields`; [stock_reservation_entry.py L1509–1512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1509-L1512) `StockReservation.make_stock_reservation_entries`; [work_order.py L3365–3366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3365-L3366) `reserve_stock_for_work_order`

---

<a id="e-mfg-wo-492"></a>

### E-MFG-WO-492 · Arguments of the public reservation request

`integration` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_stock_reservation_entries` · applies to Work Order · confidence high

Beyond the permission check of [E-MFG-WO-403](/kb/rules/e-mfg-wo-4/#e-mfg-wo-403): an order sent as text contributes only its name and the saved order is loaded, so unsaved form changes are ignored. Transfer of existing plan or inward order reservations is allowed unless the caller passes it off, and a row list sent as text is parsed. The `notify` argument is accepted but has no effect.

**Evidence** [work_order.py L3344–3352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3344-L3352) `make_stock_reservation_entries`; [work_order.py L3355–3388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3355-L3388) `reserve_stock_for_work_order`

---

<a id="e-mfg-wo-493"></a>

### E-MFG-WO-493 · Contents of the operation search result

`report` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.get_bom_operations` · applies to Work Order · confidence high

Beyond [E-MFG-WO-409](/kb/rules/e-mfg-wo-4/#e-mfg-wo-409): the search reads the operation name of every BOM operation row matching all filters the caller sent (parent, parent type and any others), with the typed text matched anywhere in the name. The result is neither made distinct nor paged, so an operation used in several rows appears several times.

**Edge cases**

- The paging arguments of the search are ignored.

**Evidence** [work_order.py L3509–3521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3509-L3521) `get_bom_operations`

---
