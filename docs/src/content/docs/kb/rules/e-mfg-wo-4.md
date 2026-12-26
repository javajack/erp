---
title: "E-MFG-WO: rules 361 to 475"
description: "Rule catalogue for Work orders and job cards, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Work orders and job cards](/kb/manufacturing/e-mfg-wo/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-wo-361"></a>

### E-MFG-WO-361 · Rate of an edited raw material

`calculation` · trigger `called-by:WorkOrder.set_details_for_edited_items` · applies to Work Order, BOM · confidence high

The rate is costed the way the BOM costs raw materials, for the row's quantity, stock unit and source warehouse, then converted to company currency with the BOM conversion rate (1 when blank).

**Evidence** [work_order.py L3686–3700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3686-L3700) `get_raw_material_rate`

---

<a id="e-mfg-wo-362"></a>

### E-MFG-WO-362 · Required item amounts

`calculation` · trigger `validate` · applies to Work Order · confidence high

Each required row's amount is rate times required quantity, rounded to the amount precision.

**Formula**

amount = round(rate * required_qty)

**Evidence** [work_order.py L2293–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2293-L2295) `WorkOrder.set_required_item_amounts`

**Tests cited** `TestWorkOrder.test_required_item_amount_follows_qty_change`

---

<a id="e-mfg-wo-363"></a>

### E-MFG-WO-363 · Transferred quantity per required row and reservation update

`calculation` · trigger `called-by:WorkOrder.update_required_items` · applies to Work Order, Stock Entry · confidence high

Unless transfer is skipped, net transfers are distributed over the required rows and written to each. When stock is reserved, the row's reservations receive the transferred quantity plus stock sent to subcontractors from the same item and warehouse; what reservations could not take stays available to other rows of that key. Then the order's transferred quantity is recomputed per item.

**Evidence** [work_order.py L2297–2325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2297-L2325) `WorkOrder.update_transferred_qty_for_required_items`

**Tests cited** `TestWorkOrder.test_stock_sent_to_subcontractor_is_not_reserved_again`

---

<a id="e-mfg-wo-364"></a>

### E-MFG-WO-364 · Distributing transfers over rows of the same item

`calculation` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order · confidence high

A job card transfer is kept on the rows of its operation (matched by operation row number, else by operation name or blank), falling back to all rows of the item. Within those, rows with the matching source warehouse are preferred. The quantity is split in proportion to required quantity, the last row taking the remainder.

**Edge cases**

- If total required is zero, the last row receives everything.

**Evidence** [work_order.py L3828–3853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3828-L3853) `distribute_transfers_over_rows`; [work_order.py L3856–3861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3856-L3861) `is_row_of_operation`; [work_order.py L3911–3918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3911-L3918) `split_item_qty`

**Tests cited** `TestWorkOrder.test_same_material_from_two_warehouses_keeps_its_rows`

---

<a id="e-mfg-wo-365"></a>

### E-MFG-WO-365 · Net transferred quantity by item

`calculation` · trigger `called-by:WorkOrder.refresh_material_transferred_for_manufacturing` · applies to Work Order, Stock Entry · confidence high

Stock quantity of submitted transfer rows of the order is summed per original item (or the item itself), leaving out corrective job card entries. Outward mode takes non return entries and all job card entries, job card returns counting negative. Return mode takes only returns without a job card, capped per item at what was transferred.

**Evidence** [work_order.py L2337–2368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2337-L2368) `WorkOrder._material_transfer_qty_by_item`; [work_order.py L2370–2382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2370-L2382) `WorkOrder._material_transfer_filter`; [work_order.py L2384–2386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2384-L2386) `WorkOrder._signed_transfer_qty`; [work_order.py L2388–2395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2388-L2395) `WorkOrder._cap_returned_qty_to_transferred`

**Tests cited** `TestWorkOrder.test_material_returns_net_off_transferred_materials`

---

<a id="e-mfg-wo-366"></a>

### E-MFG-WO-366 · Net transfers keyed by item, warehouse and operation

`calculation` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order, Stock Entry · confidence high

The same outward transfer set is grouped by original item, warehouse and the job card's operation. The warehouse is the source warehouse for a normal row and the target warehouse for a job card return, so a return reduces the quantity of the warehouse it came from.

**Evidence** [work_order.py L2397–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2397-L2435) `WorkOrder._material_transfer_qty_by_item_warehouse_and_operation`

---

<a id="e-mfg-wo-367"></a>

### E-MFG-WO-367 · Returned quantity on required rows

`calculation` · trigger `called-by:WorkOrder.update_required_items` · applies to Work Order, Stock Entry · confidence high

Returned quantity per item (returns made without a job card) is split over the rows of that item in proportion to required quantity and written to each row.

**Evidence** [work_order.py L2547–2552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2547-L2552) `WorkOrder.update_returned_qty`; [work_order.py L3889–3897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3889-L3897) `distribute_over_rows`

---

<a id="e-mfg-wo-368"></a>

### E-MFG-WO-368 · Refreshing the transferred quantity: cases that use entry quantities

`calculation` · trigger `called-by:WorkOrder.refresh_material_transferred_for_manufacturing` · applies to Work Order, Stock Entry · confidence high

Orders skipping transfer, and orders with operations transferring against job cards, are left unchanged. If the finished quantities of the transfer entries sum to a nonzero value and no plain transfer entry (no job card, not return or additional) has a zero finished quantity, that sum is stored.

**Evidence** [work_order.py L2332–2335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2332-L2335) `WorkOrder.refresh_material_transferred_for_manufacturing`; [work_order.py L2440–2450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2440-L2450) `WorkOrder.recompute_material_transferred_for_manufacturing`; [work_order.py L2473–2485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2473-L2485) `WorkOrder._has_transfer_without_for_quantity`

---

<a id="e-mfg-wo-369"></a>

### E-MFG-WO-369 · Refreshing the transferred quantity from the least supplied material

`calculation` · trigger `called-by:WorkOrder.recompute_material_transferred_for_manufacturing` · applies to Work Order · confidence high

Otherwise the fraction transferred is computed for each item included in manufacturing with positive required quantity, and the smallest is applied to the order quantity, capped at the target quantity. The result is at least the finished quantity sum, rounded to the field precision. With no such item nothing is written.

**Formula**

value = round(max(min(min fraction * qty, target), sum of finished quantities))

**Evidence** [work_order.py L2452–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2452-L2471) `WorkOrder.recompute_material_transferred_for_manufacturing`

**Tests cited** `TestWorkOrder.test_work_order_material_transferred_qty_with_process_loss`

---

<a id="e-mfg-wo-370"></a>

### E-MFG-WO-370 · Applying transferred quantity to a row reservations

`calculation` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order, Stock Reservation Entry · confidence high

The row's submitted reservations for its source warehouse are filled, serial and batch based ones first, then oldest. A Closed order also includes cancelled ones that had transfers. Each takes at most reserved less consumed; a serial and batch one takes only what matches. The unabsorbed quantity is returned.

**Evidence** [work_order.py L2489–2522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2489-L2522) `WorkOrder.update_qty_in_stock_reservation`; [work_order.py L2542–2545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2542-L2545) `WorkOrder.update_qty_in_stock_reservation`

**Tests cited** `TestWorkOrder.test_transfer_stays_on_the_oldest_reservation`, `TestWorkOrder.test_transfer_of_other_batch_keeps_reservation_open`

---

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

Material requests and pick lists check their new quantities per item. The allowance per item is the target scaled required quantity plus the extra transfer percentage, summed over rows. Pending is that less transferred, open requested and picked quantities, rounded to the precision of `required_qty`. A larger incoming quantity is refused; items not on the order are ignored. Both check on submission; a Material Request only when it is a Material Transfer without a job card.

**Conditions**

- Callers hold a row lock on the order

**Settings**

- Manufacturing Settings `transfer_extra_materials_percentage`

**Refused when**

- The new demand for an item exceeds what is pending; the message gives the pending quantity, never below zero

**Formula**

pending = round(allowed - transferred - requested - picked)

**Evidence** [work_order.py L2554–2587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2554-L2587) `WorkOrder.validate_incoming_material_demand`; [work_order.py L3900–3908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3900-L3908) `get_allowed_transfer_qty`; [pick_list.py L315–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L315-L323) `PickList.validate_pending_qty_in_work_order`; [material_request.py L405–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L405-L413) `MaterialRequest.validate_pending_qty_in_work_order`

**Tests cited** `TestWorkOrder.test_material_request_submit_rejects_exceeding_pending_qty`, `TestWorkOrder.test_material_request_allows_transfer_extra_materials_percentage`

---

<a id="e-mfg-wo-373"></a>

### E-MFG-WO-373 · Requested quantity on required rows

`calculation` · trigger `called-by:MaterialRequest.update_requested_qty_in_work_order` · applies to Work Order, Material Request · confidence high

Each required row stores the quantity of its item requested but not yet transferred: stock quantity less ordered quantity over submitted, not Stopped Material Transfer requests of the order that have no job card. Rows of the same item each show the full item total.

**Evidence** [work_order.py L2589–2593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2589-L2593) `WorkOrder.update_requested_qty_for_required_items`; [work_order.py L2595–2613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2595-L2613) `WorkOrder._material_request_pending_qty_by_item`; [material_request.py L560–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L560-L568) `MaterialRequest.update_requested_qty_in_work_order`

**Tests cited** `TestWorkOrder.test_requested_qty_tracks_open_material_requests`

---

<a id="e-mfg-wo-374"></a>

### E-MFG-WO-374 · Picked quantity on required rows

`calculation` · trigger `called-by:MaterialRequest.update_requested_qty_in_work_order` · applies to Work Order, Pick List · confidence high

Each required row stores the picked but untransferred quantity of its item from submitted pick lists of the order. Lines tied to a live material request are excluded, because they already count as requested; lines of a stopped or non submitted request count.

**Conditions**

- Also refreshed when a pick list of the order changes

**Evidence** [work_order.py L2615–2620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2615-L2620) `WorkOrder.update_picked_qty_for_required_items`; [work_order.py L2622–2648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2622-L2648) `WorkOrder._pick_list_pending_qty_by_item`

**Tests cited** `TestWorkOrder.test_picked_qty_counts_pick_list_of_stopped_material_request`

---

<a id="e-mfg-wo-375"></a>

### E-MFG-WO-375 · Consumed quantity on required rows

`calculation` · trigger `called-by:WorkOrder.update_required_items` · applies to Work Order, Stock Entry · confidence high

Consumption from submitted Manufacture and consumption entries, counted by original item, is split over the rows by required quantity, and each row's returned quantity is added. When stock is reserved, reservations in the work in progress warehouse (the row source when transfer is skipped and material is not taken from WIP) are updated too.

**Conditions**

- The row consumed quantity includes returned quantity

**Evidence** [work_order.py L2650–2676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2650-L2676) `WorkOrder.update_consumed_qty_for_required_items`; [work_order.py L2705–2706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2705-L2706) `WorkOrder.get_consumed_qty_by_item`; [work_order.py L3864–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3864-L3886) `get_consumed_qty_by_work_order`; [work_order.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L61-L61) `<module>`

---

<a id="e-mfg-wo-376"></a>

### E-MFG-WO-376 · Splitting consumption over reservations of rows

`calculation` · trigger `called-by:WorkOrder.update_consumed_qty_for_required_items` · applies to Work Order, Stock Reservation Entry · confidence high

Each row in order takes up to its reserved quantity (in the consumption warehouse) from the item's consumed total. Reservations are the submitted ones, plus consumed cancelled ones on a Closed order; unless transfer is skipped only reservations created from another voucher count.

**Evidence** [work_order.py L2678–2703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2678-L2703) `WorkOrder.split_consumption_over_reservations`

**Tests cited** `TestWorkOrder.test_consumption_is_shared_over_row_reservations_of_one_material`

---

<a id="e-mfg-wo-377"></a>

### E-MFG-WO-377 · Applying consumed quantity to reservations

`calculation` · trigger `called-by:WorkOrder.update_consumed_qty_for_required_items` · applies to Work Order, Stock Reservation Entry · confidence high

The row's reservations, serial and batch ones first then oldest, each take up to their reserved quantity of the remaining consumption; serial and batch ones keep only what matches. Cancelled ones (Closed orders) release reversed usage; live ones refresh status, Bin and voucher quantities.

**Evidence** [work_order.py L2708–2756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2708-L2756) `WorkOrder.update_consumed_qty_in_stock_reservation`

**Tests cited** `TestWorkOrder.test_consumption_counts_split_batch_once_across_reservations`, `TestWorkOrder.test_material_consumption_uses_batch_reservation`

---

<a id="e-mfg-wo-378"></a>

### E-MFG-WO-378 · Consumption may not exceed reservation

`validation` · trigger `called-by:WorkOrder.update_required_items` · applies to Work Order, Stock Reservation Entry · confidence high

Over the submitted reservations of each required row, the total consumed quantity may not exceed the total reserved quantity. Rows without reservations are not checked.

**Refused when**

- Consumed quantity exceeds reserved quantity for an item

**Edge cases**

- The message is filled with the consumed quantity where the item code is intended.

**Evidence** [work_order.py L2758–2767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2758-L2767) `WorkOrder.validate_reserved_qty`; [work_order.py L3416–3440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3416-L3440) `get_sre_details`

---

<a id="e-mfg-wo-379"></a>

### E-MFG-WO-379 · Reservation totals per required row

`data-model` · trigger `called-by:WorkOrder.validate_reserved_qty` · applies to Stock Reservation Entry · confidence high

Submitted reservations of the order are summed per required row: reserved, transferred and consumed quantities.

**Evidence** [work_order.py L3416–3440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3416-L3440) `get_sre_details`

---

<a id="e-mfg-wo-380"></a>

### E-MFG-WO-380 · Creating a BOM from a work order

`automation` · trigger `api:WorkOrder.make_bom` · applies to Work Order, BOM · confidence high

An unsaved BOM is built for the production item in company currency with conversion rate 1 and quantity equal to the produced quantity, or the order quantity when nothing was produced. Its items are the materials actually consumed; operations are added when the order has them, and material details are filled.

**Conditions**

- The form offers it on a Completed order when the backflush basis is Material Transferred for Manufacture

**Evidence** [work_order.py L2770–2787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2770-L2787) `WorkOrder.make_bom`; [work_order.js L212–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L212-L218) `<module>`

**Tests cited** `TestWorkOrder.test_bom_from_semi_fg_work_order_keeps_operation_time`

---

<a id="e-mfg-wo-381"></a>

### E-MFG-WO-381 · Materials of a BOM created from a work order

`report` · trigger `called-by:WorkOrder.make_bom` · applies to Work Order, Stock Entry · confidence high

Stock quantities of rows without a target warehouse in submitted Manufacture and consumption entries of the order are summed per item and source warehouse, ordered by their smallest row number.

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

A row that records its source operation row matches it only if BOM and operation name still agree. Otherwise rows are matched by BOM and operation in order of occurrence. A match is used only if the source keeps its own time.

**Evidence** [work_order.py L2819–2833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2819-L2833) `WorkOrder.get_source_bom_operation`

---

<a id="e-mfg-wo-384"></a>

### E-MFG-WO-384 · Source operations that keep their own time

`data-model` · trigger `called-by:WorkOrder.get_bom_operation_rows` · applies to BOM, Operation · confidence high

An operation of the order's BOM keeps its own time if it is fixed time, or if its operation creates job cards by batch size and it has a batch size.

**Evidence** [work_order.py L2835–2857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2835-L2857) `WorkOrder.get_source_bom_operations`

---

<a id="e-mfg-wo-385"></a>

### E-MFG-WO-385 · Time and batch size of a generated BOM operation

`calculation` · trigger `called-by:WorkOrder.get_bom_operation_rows` · applies to Work Order, BOM · confidence high

Listed fields are copied. With a source operation its time, fixed flag and batch size are used. Otherwise time per unit is actual time divided by the processed quantity in order units when both exist, else planned time divided by order quantity, times the BOM quantity. A sub assembly operation gets the BOM quantity (or 1) as batch size.

**Formula**

time = actual_operation_time / (completed_qty * qty / operation qty) * bom qty, else time_in_mins / qty * bom qty

**Evidence** [work_order.py L2859–2883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2859-L2883) `WorkOrder.get_bom_operation_row`; [work_order.py L107–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L107-L116) `<module>`

**Tests cited** `TestWorkOrder.test_create_bom_keeps_fixed_and_batch_operation_times`

---

<a id="e-mfg-wo-386"></a>

### E-MFG-WO-386 · Reserving stock after a transfer or manufacture entry

`automation` · trigger `called-by:StockEntry.make_stock_reserve_for_wip_and_fg` · applies to Work Order, Stock Entry · confidence high

Return entries are ignored. A Manufacture entry reserves finished goods when the order has a sales order, is a plan sub assembly or inward order, or the entry has a job card. A transfer entry reserves the transferred materials in their target warehouses. Nothing happens with no rows; otherwise reservations are created and the user notified.

**Conditions**

- The order has Reserve Stock set

**Evidence** [work_order.py L2885–2906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2885-L2906) `WorkOrder.set_reserved_qty_for_wip_and_fg`; [stock_entry.py L4030–4038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4030-L4038) `StockEntry.is_stock_reserve_for_work_order`

---

<a id="e-mfg-wo-387"></a>

### E-MFG-WO-387 · Material rows to reserve from a transfer entry

`calculation` · trigger `called-by:WorkOrder.set_reserved_qty_for_wip_and_fg` · applies to Work Order, Stock Entry · confidence high

Entry rows are combined per item: quantities and serial and batch bundles are accumulated, the first row supplying target warehouse and source line. The required row is found through the original item when an alternative was transferred.

**Evidence** [work_order.py L2908–2933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2908-L2933) `WorkOrder.get_list_of_materials_for_reservation`

**Tests cited** `TestWorkOrder.test_alternative_item_transfer_uses_the_work_order_reservation`

---

<a id="e-mfg-wo-388"></a>

### E-MFG-WO-388 · Which demand a manufactured finished good is reserved for

`automation` · trigger `called-by:WorkOrder.set_reserved_qty_for_wip_and_fg` · applies to Work Order · confidence high

A sub assembly order reserves for the other plan orders that need the item; otherwise an inward order for its inward line; otherwise a job card entry for this order's materials, unless the card makes the production item itself (then nothing); otherwise the sales order.

**Evidence** [work_order.py L2938–2952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2938-L2952) `WorkOrder.get_finished_goods_for_reservation`

---

<a id="e-mfg-wo-389"></a>

### E-MFG-WO-389 · Distributing produced quantity over reservation demands

`calculation` · trigger `called-by:WorkOrder.set_reserved_qty_for_wip_and_fg` · applies to Work Order, Stock Reservation Entry · confidence high

Each demand needs its quantity less already reserved less delivered times conversion factor, rounded to the reservation precision. Finished rows of the entry with the same item and target warehouse supply it, never exceeding their unused quantity. For a skip transfer order drawing from WIP the demand warehouse is its WIP warehouse.

**Formula**

need = round(stock_qty - stock_reserved_qty - delivered_qty * conversion_factor)

**Evidence** [work_order.py L2954–3005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2954-L3005) `WorkOrder.get_finished_goods_for_reservation`

**Tests cited** `TestWorkOrder.test_manufacture_row_split_across_rows_reserves_each_serial_no_once`, `TestWorkOrder.test_manufacture_after_partial_delivery_reserves_the_rest`

---

<a id="e-mfg-wo-390"></a>

### E-MFG-WO-390 · Reserving a job card output for the same work order

`calculation` · trigger `called-by:WorkOrder.get_finished_goods_for_reservation` · applies to Work Order, Job Card · confidence high

For the first entry row of the card's finished good, the quantity still to reserve is the row quantity less reservations with status Reserved for that required row and warehouse. A positive remainder is reserved against the order's required row.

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

A Closed sales order yields no demand. Otherwise the matching sales lines and packed item lines of the production item are used; packed lines take their quantity as stock quantity, plus their reserved and delivered quantities.

**Evidence** [work_order.py L3109–3114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3109-L3114) `WorkOrder.get_so_details`; [work_order.py L3143–3153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3143-L3153) `WorkOrder.set_packed_item_qty`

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

<a id="e-mfg-wo-396"></a>

### E-MFG-WO-396 · Packed line quantities for reservation

`calculation` · trigger `called-by:WorkOrder.get_so_details` · applies to Sales Order · confidence high

Each packed line gets its quantity as stock quantity, the quantity reserved for the sales order (zero if none) and its delivered quantity.

**Evidence** [work_order.py L3143–3153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3143-L3153) `WorkOrder.set_packed_item_qty`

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

`automation` · trigger `called-by:StockEntry.cancel_stock_reserve_for_wip_and_fg` · applies to Work Order, Stock Reservation Entry · confidence high

Submitted reservations created from the entry's rows are cancelled without permission checks. If any existed, the order's status is recomputed and saved.

**Evidence** [work_order.py L3177–3194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3177-L3194) `WorkOrder.cancel_reserved_qty_for_wip_and_fg`

---

<a id="e-mfg-wo-399"></a>

### E-MFG-WO-399 · Releasing own reservation for stock sent to a subcontractor

`calculation` · trigger `called-by:StockEntry.update_wo_reservation_for_subcontracting` · applies to Work Order, Stock Reservation Entry · confidence high

The sent quantity per item and warehouse is spread over the order's submitted quantity based reservations, oldest first; serial and batch ones are skipped. Each takes at most reserved less consumed less delivered, never below zero, recorded as transferred quantity, also back to zero after cancellation. Changed ones refresh status and balances, then the order status is refreshed.

**Conditions**

- The entry purpose is Send to Subcontractor

**Formula**

transferred = max(min(sent, reserved - consumed - delivered), 0)

**Evidence** [work_order.py L3209–3242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3209-L3242) `WorkOrder.release_reserved_qty_for_subcontract_transfer`

**Tests cited** `TestWorkOrder.test_send_to_subcontractor_can_consume_work_order_reserved_stock`, `TestWorkOrder.test_subcontracting_refreshes_the_saved_work_order_status`

---

<a id="e-mfg-wo-400"></a>

### E-MFG-WO-400 · Stock sent to subcontractors for a work order

`calculation` · trigger `called-by:WorkOrder.release_reserved_qty_for_subcontract_transfer` · applies to Work Order, Stock Entry · confidence high

Through the order's subcontracted job cards, the related subcontracting and purchase orders are found, and the stock quantity of submitted Send to Subcontractor entries for them is summed per item and source warehouse. Without job cards or orders the result is empty.

**Evidence** [work_order.py L3244–3290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3244-L3290) `WorkOrder._subcontract_transferred_qty_by_item`

---

<a id="e-mfg-wo-401"></a>

### E-MFG-WO-401 · Additional items are removed when their transfer is cancelled

`automation` · trigger `called-by:StockEntry.update_work_order` · applies to Work Order, Stock Entry · confidence high

On cancellation, required rows that were created by a row of the cancelled entry (same item and source row reference) are deleted.

**Evidence** [work_order.py L3292–3298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3292-L3298) `WorkOrder.remove_additional_items`; [stock_entry.py L3874–3878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3874-L3878) `StockEntry.update_work_order`

---

<a id="e-mfg-wo-402"></a>

### E-MFG-WO-402 · Extra materials transferred are added to required items

`automation` · trigger `called-by:StockEntry.update_work_order` · applies to Work Order, Stock Entry · confidence high

On submit of a transfer entry, unless components are validated against the BOM or the entry is for a corrective job card, every row whose item (or original item) is not required is added as a required row flagged as additional, with source warehouse, quantity, rate and amount from the entry and a reference to its row.

**Settings**

- Manufacturing Settings `validate_components_quantities_per_bom`: when on, nothing is added

**Porting notes**

- Rows are inserted directly into the submitted order.

**Evidence** [work_order.py L3300–3341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3300-L3341) `WorkOrder.add_additional_items`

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

`automation` · trigger `called-by:make_stock_reservation_entries` · applies to Work Order, Stock Reservation Entry · confidence high

A cancelled or Closed order has its reservations cancelled. A submitted order takes over the reservations of its production plan when transferring and the plan holds stock, else those of its inward order with any extra quantity, else creates new entries and notifies. The status is then recomputed. Draft orders reserve nothing.

**Evidence** [work_order.py L3361–3388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3361-L3388) `reserve_stock_for_work_order`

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

The listed reservation entries are cancelled, then the order is reloaded and its status recomputed and saved. No permission check is made here.

**Evidence** [work_order.py L3405–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3405-L3413) `unreserve_stock_for_work_order`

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

Per item, over submitted orders of the inward line: a Closed order, or one that used more than required, counts the used quantity; others count required quantity. Used is transferred less returned when transferred exceeds consumed, else consumed less returned.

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

- The project filter can pick a draft or cancelled BOM; the variant fallback does not filter on submission.

**Evidence** [work_order.py L3548–3571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3548-L3571) `get_item_details`

---

<a id="e-mfg-wo-412"></a>

### E-MFG-WO-412 · Creating a work order draft from a BOM

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_work_order` · applies to Work Order, BOM · confidence high

Write permission on Work Order is required. An unsaved order is built with item details, the BOM, its semi finished goods tracking flag, company (default company if omitted) and multi level option (off unless given). For a variant item whose chosen BOM belongs to another item, the variant's own submitted default BOM replaces it when one exists. With a positive quantity, items and operations are loaded.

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

Variant substitutions apply only to single level orders. Each chosen variant gets its item details, source warehouse (else the item default for the company), unit and quantity, a rate and amount as stock quantity times rate. It overwrites the first required row of the template item, or is appended.

**Conditions**

- The same helper fills BOM rows for variant BOMs, where the rate is multiplied by the conversion factor and rounded to the BOM rate precision

**Evidence** [work_order.py L3630–3667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3630-L3667) `add_variant_item`; [work_order.py L3703–3706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3703-L3706) `get_template_rm_item`; [work_order.py L3624–3625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3624-L3625) `make_work_order`

---

<a id="e-mfg-wo-414"></a>

### E-MFG-WO-414 · Variant quantity converted to stock unit

`calculation` · trigger `called-by:add_variant_item` · applies to Work Order · confidence high

The dialog quantity is in the template row's unit (stock unit if none). Stock quantity is that quantity times the item's conversion factor for the unit, rounded to the precision of `required_qty`, and becomes the required quantity.

**Formula**

required_qty = round(qty * conversion_factor)

**Evidence** [work_order.py L3670–3683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3670-L3683) `_variant_row_qty`

---

<a id="e-mfg-wo-415"></a>

### E-MFG-WO-415 · BOM based rate of a substituted material

`calculation` · trigger `called-by:add_variant_item` · applies to Work Order, BOM · confidence high

The raw material rate is computed by the BOM's own costing method for the quantity, stock unit and source warehouse without notices, then multiplied by the BOM conversion rate (1 when blank).

**Formula**

rate = bom raw material rate * conversion_rate

**Evidence** [work_order.py L3686–3700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3686-L3700) `get_raw_material_rate`

---

<a id="e-mfg-wo-416"></a>

### E-MFG-WO-416 · Whether a scrap warehouse is mandatory

`validation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.check_if_scrap_warehouse_mandatory` · applies to Work Order, BOM · confidence high

A scrap warehouse is flagged mandatory when the BOM has a secondary item of type Scrap or with valuation type Valuation Rate. Without a BOM the answer is no. The form marks the field required from the answer; no permission check is made.

**Conditions**

- The form asks on refresh of draft orders with a BOM

**Evidence** [work_order.py L3709–3718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3709-L3718) `check_if_scrap_warehouse_mandatory`; [bom.py L1645–1649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L1645-L1649) `BOM.has_scrap_items`; [work_order.js L118–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L118-L131) `<module>`

---

<a id="e-mfg-wo-417"></a>

### E-MFG-WO-417 · Reloading operations of a saved work order

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.set_work_order_ops` · applies to Work Order · confidence medium

A post only entry point reloads the named order's operations from its BOM and saves it; permission is left to the save.

**Open questions**

- No caller was found in the application.

**Evidence** [work_order.py L3721–3725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3721-L3725) `set_work_order_ops`

---

<a id="e-mfg-wo-418"></a>

### E-MFG-WO-418 · Building a stock entry from a work order

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_stock_entry` · applies to Work Order, Stock Entry · confidence high

Read permission on the order is required. An unsaved entry of the requested purpose is built for its company and BOM with quantity as given (zero allowed), else order quantity less produced. A group work in progress warehouse is not used. Transfer purposes target that warehouse; other purposes take from it, or from the source warehouse when skipping transfer without WIP, into the target warehouse. Items are then fetched, and serial and batch numbers set unless disassembling.

**Formula**

default qty = qty - produced_qty

**Evidence** [work_order.py L3728–3786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3728-L3786) `make_stock_entry`; [work_order.js L1382–1393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1382-L1393) `<module>`

**Tests cited** `TestWorkOrder.test_make_stock_entry_for_customer_provided_item`

---

<a id="e-mfg-wo-419"></a>

### E-MFG-WO-419 · Purpose specific fields of generated stock entries

`defaulting` · trigger `called-by:make_stock_entry` · applies to Stock Entry · confidence high

Inward order links are carried for transfer and Manufacture purposes only. Non transfer purposes take the BOM's inspection requirement. Disassembly takes from the target warehouse of the order into the requested warehouse (else the order source warehouse) and may record the source entry. The standard entry type of the purpose is set.

**Evidence** [work_order.py L3750–3781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3750-L3781) `make_stock_entry`; [stock_entry.py L2850–2854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2850-L2854) `StockEntry.set_stock_entry_type`

---

<a id="e-mfg-wo-420"></a>

### E-MFG-WO-420 · Quantity still available to disassemble

`calculation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.get_disassembly_available_qty` · applies to Stock Entry · confidence high

Read permission on the source entry is required. The available quantity is its finished quantity less process loss less the finished quantity of other submitted Disassemble entries referring to it, rounded to the precision of `fg_completed_qty`. An unknown entry gives zero.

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

<a id="e-mfg-wo-422"></a>

### E-MFG-WO-422 · Spreading transfers over required rows of an operation

`calculation` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order · confidence high

Each transfer total for an item, warehouse and operation goes only to that item's rows; totals for unknown items are dropped. If it has an operation, rows of that operation are used, else all. Rows with the same source warehouse are preferred. The total is split by required quantity and accumulated per row.

**Evidence** [work_order.py L3828–3853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3828-L3853) `distribute_transfers_over_rows`

**Tests cited** `TestWorkOrder.test_job_card_transfer_takes_only_its_operation_rows`, `TestWorkOrder.test_job_card_transfer_is_credited_to_its_operation`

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

---

<a id="e-mfg-wo-425"></a>

### E-MFG-WO-425 · Splitting item totals over required rows

`calculation` · trigger `called-by:WorkOrder.update_consumed_qty_for_required_items` · applies to Work Order · confidence high

Required rows are grouped by item and each group's total (zero when absent) is split proportionally by required quantity. It serves consumed and returned quantities and the BOM variance report.

**Evidence** [work_order.py L3889–3897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3889-L3897) `distribute_over_rows`; [work_order.py L2547–2552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2547-L2552) `WorkOrder.update_returned_qty`

---

<a id="e-mfg-wo-426"></a>

### E-MFG-WO-426 · Consumed quantity by item for work orders

`calculation` · trigger `called-by:WorkOrder.get_consumed_qty_by_item` · applies to Work Order, Stock Entry · confidence medium

Stock quantity of rows with a source warehouse in submitted entries of the consumption purposes is summed per order and item, using the original item when set. Returns are excluded by their purpose.

**Open questions**

- The exclusion of returns relies on the purpose list; is_return is not filtered.

**Evidence** [work_order.py L3864–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3864-L3886) `get_consumed_qty_by_work_order`

---

<a id="e-mfg-wo-427"></a>

### E-MFG-WO-427 · Allowed quantity to transfer for a required row

`calculation` · trigger `called-by:WorkOrder.validate_incoming_material_demand` · applies to Work Order, Stock Entry · confidence high

The allowance is the required quantity for the order's target quantity (the plain required quantity without an order) plus the extra transfer percentage of the original required quantity.

**Settings**

- Manufacturing Settings `transfer_extra_materials_percentage`

**Formula**

allowed = target required + required * percentage / 100

**Evidence** [work_order.py L3900–3908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3900-L3908) `get_allowed_transfer_qty`

---

<a id="e-mfg-wo-428"></a>

### E-MFG-WO-428 · Required quantity scaled to the target quantity

`calculation` · trigger `called-by:get_allowed_transfer_qty` · applies to Work Order · confidence high

If the target quantity equals the order quantity the required quantity is unchanged; otherwise it is scaled up by the extra quantity over the order quantity and rounded up for whole number units.

**Formula**

required + required * (target - qty) / qty

**Evidence** [work_order.py L235–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L235-L245) `WorkOrder.get_required_qty_for_target`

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

`calculation` · trigger `called-by:WorkOrder.get_work_order_qty_against_sales_order` · applies to Work Order, Sales Order · confidence high

The loss is the larger of the recorded counted loss and the plan item's loss percentage of the order quantity. The counted output is the larger of produced quantity and order quantity less that loss. A Closed order counts only what it produced.

**Formula**

loss = max(recorded, qty * pct / 100); counted = Closed ? produced : max(produced, qty - loss)

**Evidence** [work_order.py L3968–3975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3968-L3975) `qty_against_sales_order`

**Tests cited** `TestWorkOrder.test_sales_order_counts_planned_process_loss_from_production_plan`, `TestWorkOrder.test_closed_work_order_keeps_produced_qty_on_sales_order`

---

<a id="e-mfg-wo-435"></a>

### E-MFG-WO-435 · Recorded process loss counted by completion basis

`calculation` · trigger `called-by:qty_against_sales_order` · applies to Work Order · confidence high

Recorded process loss counts only when the completion basis is not Manufactured Qty; otherwise it is zero because the lost quantity is made again.

**Evidence** [work_order.py L3978–3979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3978-L3979) `counted_process_loss_qty`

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

Write permission on Work Order and on the particular order is required. A Closed order cannot be stopped or resumed. The status is updated, planned quantity recomputed, the user notified, and the new status returned.

**Refused when**

- The order is Closed

**Evidence** [work_order.py L3990–4009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3990-L4009) `stop_unstop`; [work_order.js L1396–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1396-L1399) `<module>`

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

---

<a id="e-mfg-wo-440"></a>

### E-MFG-WO-440 · Operation data copied to a requested job card

`data-model` · trigger `called-by:make_job_card` · applies to Work Order, Job Card · confidence high

The matching operation row supplies position, workstation and type, three warehouses, finished good, BOM (row first), subcontracting flag and output quantity; an unknown row supplies nothing.

**Evidence** [work_order.py L4048–4062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4048-L4062) `get_operation_details`

---

<a id="e-mfg-wo-441"></a>

### E-MFG-WO-441 · Quantity checks for requested job cards

`validation` · trigger `called-by:make_job_card` · applies to Work Order, Job Card · confidence high

The requested quantity of an operation must be greater than zero and not above its pending quantity.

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

`calculation` · trigger `called-by:WorkOrder.create_job_card` · applies to Work Order, Job Card · confidence high

For semi finished goods tracking, an operation with an output quantity uses it; otherwise the order quantity is the operation quantity.

**Evidence** [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`

---

<a id="e-mfg-wo-444"></a>

### E-MFG-WO-444 · Process loss carried from earlier operations

`calculation` · trigger `called-by:get_operation_target_qty` · applies to Work Order, Job Card · confidence high

Semi finished goods tracking has no upstream loss. Otherwise sequence groups are walked in order, stopping before the given operation's group. Each group adds the largest loss of its rows, capped after the first group at the previous group's smallest completed quantity less the row's completed quantity.

**Formula**

loss += max(min(row loss, max(available - row completed, 0))); available = min(completed)

**Evidence** [work_order.py L4104–4130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4104-L4130) `get_upstream_process_loss`

**Tests cited** `TestWorkOrder.test_operation_targets_include_upstream_process_loss`, `TestJobCard.test_upstream_process_loss_in_manufacturing`

---

<a id="e-mfg-wo-445"></a>

### E-MFG-WO-445 · Target quantity of an operation

`calculation` · trigger `called-by:WorkOrder.update_operation_status` · applies to Work Order, Job Card · confidence high

The target is the operation quantity less upstream loss, rounded to the precision of `completed_qty`.

**Formula**

target = round(operation qty - upstream loss)

**Evidence** [work_order.py L4133–4138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4133-L4138) `get_operation_target_qty`

**Tests cited** `TestWorkOrder.test_operation_target_rounds_upstream_process_loss`

---

<a id="e-mfg-wo-446"></a>

### E-MFG-WO-446 · Splitting an operation quantity into job cards

`calculation` · trigger `called-by:make_job_card` · applies to Work Order, Job Card · confidence high

Unless the operation creates cards by batch size, the whole quantity (or operation quantity) is one batch. A card takes the batch size, or the remainder, and the leftover quantity is returned; serial numbers are assigned to the card.

**Edge cases**

- A batch size of zero sends the whole remaining quantity to one card.

**Evidence** [work_order.py L4141–4154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4141-L4154) `split_qty_based_on_batch_size`

**Tests cited** `TestWorkOrder.test_batch_size_for_fg_item`

---

<a id="e-mfg-wo-447"></a>

### E-MFG-WO-447 · Serial numbers allotted to a job card

`automation` · trigger `called-by:split_qty_based_on_batch_size` · applies to Job Card, Serial No · confidence high

For serialised orders, serial numbers of the order not already on a non cancelled job card of the same operation are sorted and the first ones, up to the card's whole quantity, are assigned.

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

`data-model` · trigger `called-by:make_job_card` · applies to Job Card, Work Order · confidence high

A card records the order, operation, workstation, row, today's date, quantity, BOM, project, company, sequence, rate and serials. Time required is operation minutes divided by operation quantity, times card quantity. Source and target warehouses come from the row, else the order.

**Formula**

time_required = time_in_mins / operation qty * card qty

**Evidence** [work_order.py L4207–4228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4207-L4228) `create_job_card`

---

<a id="e-mfg-wo-450"></a>

### E-MFG-WO-450 · Work in progress warehouse, materials and insertion of a job card

`automation` · trigger `called-by:WorkOrder.prepare_data_for_job_card` · applies to Job Card, Work Order · confidence high

Unless transfer is skipped without using WIP, the card's work in progress warehouse is the order's, else the row's; otherwise the order or row source warehouse. Required items are loaded for semi finished goods, or job card based transfer. Automatic creation ignores mandatory checks, inserts and announces it; with capacity planning time logs are scheduled and the status forced to Open.

**Evidence** [work_order.py L4229–4260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4229-L4260) `create_job_card`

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

`integration` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.create_pick_list` · applies to Work Order, Pick List · confidence high

The quantity (from the argument or target document) must be a positive finite number. The fraction of the order quantity is allocated over pending materials; only allocated rows are mapped from the submitted order, and if none, it is refused. The list is for transfer, records the quantity and finds locations unless picking manually.

**Evidence** [work_order.py L4269–4287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4269-L4287) `create_pick_list`; [work_order.py L4290–4298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4290-L4298) `_pick_list_mapping`; [work_order.js L1353–1362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1353-L1362) `<module>`

**Tests cited** `TestWorkOrder.test_pick_list_rejects_nonpositive_qty`, `TestWorkOrder.test_material_transferred_full_via_pick_list_flow`

---

<a id="e-mfg-wo-453"></a>

### E-MFG-WO-453 · Allocating requested material demand: pending pool

`calculation` · trigger `called-by:create_pick_list` · applies to Work Order, Material Request, Pick List · confidence high

Per item, the pending pool is the target scaled required quantity less requested, picked and transferred quantities, rounded to the precision of `required_qty`. Requested and picked are counted once per item, transferred summed over rows. The item's demand is the required total times the fraction, rounded, and capped at the pool.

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

When Buying Settings does not allow repeated items, the allocation of an item's groups is summed into the first group.

**Settings**

- Buying Settings `allow_multiple_items`

**Evidence** [work_order.py L4364–4375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4364-L4375) `_merge_allocation_per_item`; [work_order.py L4510–4511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4510-L4511) `make_material_request`

---

<a id="e-mfg-wo-457"></a>

### E-MFG-WO-457 · Requested quantity must be positive

`validation` · trigger `called-by:create_pick_list` · applies to Material Request, Pick List · confidence high

A required row is matched to a BOM item by trying item and operation, then item and operation row, then the item code alone; the first key present wins.

**Refused when**

- The quantity is zero, negative or not finite

**Evidence** [work_order.py L4378–4382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4378-L4382) `_validated_for_qty`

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

Each mapped row takes its group allocation (rows without one are deleted); quantity and stock quantity equal it, in the item's stock unit with conversion factor 1. The allocation is consumed once.

**Evidence** [work_order.py L4393–4403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4393-L4403) `_set_pick_list_item_qty`

---

<a id="e-mfg-wo-460"></a>

### E-MFG-WO-460 · Reserved quantity for production: status and demand filter

`calculation` · trigger `called-by:Bin.update_reserved_qty_for_production` · applies to Bin, Work Order · confidence high

The reserved quantity of an item in a warehouse sums over required rows of submitted orders drawing from it that are not Stopped, Completed or Closed, whose target required quantity exceeds transferred or consumed, and whose item is not made by an earlier operation of the same order. No result is zero.

**Edge cases**

- Optional production plan arguments restrict to orders with a plan and use raw required quantity; no caller passes them.

**Evidence** [work_order.py L4437–4461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4437-L4461) `get_reserved_qty_for_production`; [bin.py L153–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L153-L153) `Bin.update_reserved_qty_for_production`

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

When the completion basis is Manufactured Qty and loss is recorded, the required quantity is scaled by order quantity plus loss over order quantity, rounded up for whole number units; otherwise it is the plain required quantity.

**Formula**

required * (qty + loss) / qty

**Evidence** [work_order.py L4464–4478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4464-L4478) `_target_required_qty`

---

<a id="e-mfg-wo-463"></a>

### E-MFG-WO-463 · Materials made by an earlier operation are not reserved

`data-model` · trigger `called-by:get_reserved_qty_for_production` · applies to Work Order · confidence high

A row is excluded when an operation of the same order with an earlier position than the row's operation produces that item as its finished good.

**Evidence** [work_order.py L4481–4492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4481-L4492) `_earlier_operation_making_item`

---

<a id="e-mfg-wo-464"></a>

### E-MFG-WO-464 · Creating a material request for transfer

`integration` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_material_request` · applies to Work Order, Material Request · confidence high

Permission to create Material Requests is required. Without a quantity the fraction is 1, else the validated quantity over order quantity. Allocated rows of the submitted order are mapped to a Material Transfer request, and no rows is refused.

**Evidence** [work_order.py L4495–4518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4495-L4518) `make_material_request`; [work_order.py L4521–4537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4521-L4537) `_material_request_mapping`; [work_order.js L1335–1337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1335-L1337) `<module>`

**Tests cited** `TestWorkOrder.test_material_request_maps_only_selected_rows`, `TestWorkOrder.test_material_request_rejects_nonpositive_qty`

---

<a id="e-mfg-wo-465"></a>

### E-MFG-WO-465 · Material request line values

`defaulting` · trigger `called-by:make_material_request` · applies to Material Request · confidence high

Each line takes its allocation (deleted if none), the order's work in progress warehouse as destination, today's schedule date, and the row's source warehouse as origin.

**Evidence** [work_order.py L4540–4548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4540-L4548) `_set_material_request_item`; [work_order.py L4528–4533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4528-L4533) `_material_request_mapping`

---

<a id="e-mfg-wo-466"></a>

### E-MFG-WO-466 · Returning unconsumed materials of a work order

`automation` · trigger `api:erpnext.manufacturing.doctype.work_order.work_order.make_stock_return_entry` · applies to Work Order, Stock Entry · confidence high

Read permission on the order is required. If transferred material remains unconsumed, an unsaved return transfer entry is built for the order's company and BOM with those items and the standard type; otherwise nothing is returned.

**Evidence** [work_order.py L4551–4570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4551-L4570) `make_stock_return_entry`; [stock_entry.py L5296–5299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5296-L5299) `StockEntry.add_transfered_raw_materials_in_items`

**Tests cited** `TestWorkOrder.test_non_consumed_material_return_against_work_order`, `TestWorkOrder.test_return_entry_uses_work_order_company`

---

<a id="e-mfg-wo-467"></a>

### E-MFG-WO-467 · Serial and batch numbers issued per item and warehouse

`data-model` · trigger `called-by:WorkOrder.update_transferred_qty_for_required_items` · applies to Work Order, Stock Entry · confidence high

From submitted entries of the order with the given purposes (material transfer by default), outward entries of non cancelled serial and batch bundles are grouped by item and warehouse into a serial set and absolute quantities per batch.

**Evidence** [work_order.py L4573–4625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4573-L4625) `get_row_wise_serial_batch`

---

<a id="e-mfg-wo-468"></a>

### E-MFG-WO-468 · Releasing unused customer material from work orders

`calculation` · trigger `called-by:SubcontractingInwardController.release_unused_work_order_reservations` · applies to Stock Reservation Entry, Subcontracting Inward Order · confidence high

When an inward order row is short, its reservations on work orders are released, newest first, each by the smallest of its unused reservation, the work order row's surplus, and the remaining shortfall, rounded to reserved quantity precision. The source voucher quantity is lowered too when material is gone for good.

**Formula**

release = round(min(reserved - used, surplus, shortfall))

**Evidence** [work_order.py L4628–4649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4628-L4649) `release_unused_inward_reservations`; [subcontracting_inward_controller.py L1237–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1237-L1242) `SubcontractingInwardController.release_unused_work_order_reservations`

---

<a id="e-mfg-wo-469"></a>

### E-MFG-WO-469 · Restoring customer material to work orders after a return is cancelled

`calculation` · trigger `called-by:subcontracting inward stock entry cancellation` · applies to Stock Reservation Entry, Subcontracting Inward Order · confidence high

When a return entry is cancelled, work order reservations from those inward rows are raised back by the smallest of the gap to their original quantity, the inward row's free reserved quantity and the returned quantity, rounded, newest first.

**Evidence** [work_order.py L4652–4670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4652-L4670) `restore_inward_reservations`; [subcontracting_inward_controller.py L1219–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1219-L1224) `SubcontractingInwardController.get_inward_row_qty`; [subcontracting_inward_controller.py L1211–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1211-L1214) `<module>`

---

<a id="e-mfg-wo-470"></a>

### E-MFG-WO-470 · Surplus of a work order row reservation

`calculation` · trigger `called-by:release_unused_inward_reservations` · applies to Work Order, Stock Reservation Entry · confidence high

Per work order row, the surplus is total reserved less the larger of required quantity and total used.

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

<a id="e-mfg-wo-473"></a>

### E-MFG-WO-473 · Cached workstation hour rate

`defaulting` · trigger `called-by:WorkOrder.set_operation_cost` · applies to Workstation, Work Order · confidence high

An operation's missing or stale hour rate is taken from the workstation, zero if none, cached per request.

**Evidence** [work_order.py L4737–4739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4737-L4739) `get_hour_rate`; [work_order.py L801–803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L801-L803) `WorkOrder.set_operation_cost`

---

<a id="e-mfg-wo-474"></a>

### E-MFG-WO-474 · Work order dashboard links

`report` · trigger `api:work_order_dashboard.get_data` · applies to Work Order · confidence high

The dashboard links records by work order: stock entries, job cards, pick lists, serial numbers, batches (by reference name), material requests and reservations (by voucher number).

**Evidence** [work_order_dashboard.py L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order_dashboard.py#L4-L16) `get_data`

---

<a id="e-mfg-wo-475"></a>

### E-MFG-WO-475 · Index on required items

`data-model` · trigger `called-by:on_doctype_update` · applies to Work Order Item · confidence high

Required items are indexed on item code and source warehouse, supporting the reserved quantity lookup.

**Evidence** [work_order_item.py L50–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.py#L50-L51) `on_doctype_update`

---
