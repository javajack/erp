---
title: "E-STK-PLAN: rules 241 to 360"
description: "Rule catalogue for Pick lists, reservation, reconciliation, material requests and putaway, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Pick lists, reservation, reconciliation, material requests and putaway](/kb/inventory/e-stk-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-plan-241"></a>

### E-STK-PLAN-241 · Allowed stock

`calculation` · trigger `called-by:StockReservationEntry.validate_reservation_based_on_qty` · applies to Stock Reservation Entry · confidence high

Persist current warehouse availability excluding self. For Sales Order except Stock Entry or Production Plan origin subtract delivered units times conversion factor, scaling packed deliveries by voucher quantity divided by parent stock or unity. For unsourced Work Order submission deduct row use instead. Otherwise use zero delivered adjustment. Cap available stock by voucher quantity less adjusted deliveries and other reservations and for source-limited sales additionally cap by pending order detail. Round result and proposed quantity separately to reserved precision.

**Conditions**

- Compute availability excluding this reservation.
- For sales orders, the origin type determines whether to deduct converted deliveries directly or apply a separate row limit.
- Only a work order with no origin undergoing submission deducts existing work order usage.

**Steps**

1. For Sales Order except Stock Entry or Production Plan origin subtract delivered units times conversion factor, scaling packed deliveries by voucher quantity divided by parent stock or unity.
2. For unsourced Work Order submission deduct row use instead.
3. Otherwise use zero delivered adjustment.
4. Cap available stock by voucher quantity less adjusted deliveries and other reservations and for source-limited sales additionally cap by pending order detail.
5. Round result and proposed quantity separately to reserved precision.

**Edge cases**

- Otherwise use zero delivered adjustment.

**Porting notes**

- Both the submission and submitted-edit paths call the quantity checks. Only submission attempts automatic tracking selection first.

**Formula**

Allowed is minimum of warehouse availability and remaining voucher capacity subject to applicable row cap.

**Evidence** [stock_reservation_entry.py L686–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L686-L728) `StockReservationEntry.validate_with_allowed_qty`; [stock_reservation_entry.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L18-L18) `<module>`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`, `TestStockReservationEntry.test_item_picked_from_two_warehouses_is_reserved`, `TestStockReservationEntryValidation.test_direct_entry_is_checked_against_its_voucher`

---

<a id="e-stk-plan-242"></a>

### E-STK-PLAN-242 · Enforce allowed stock

`validation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty` · applies to Stock Reservation Entry · confidence high

Outside submission, a nonpositive sales allowance causes an already submitted reservation to cancel itself and report the coverage. Return immediately in that case, or reject an unsubmitted entry with the same shortage. Otherwise enforce rounded upper bound and require proposed stock strictly above delivered quantity.

**Conditions**

- Outside submission, a nonpositive sales allowance causes an already submitted reservation to cancel itself and report the coverage. Return immediately in that case, or reject an unsubmitted entry with the same shortage.
- Otherwise enforce rounded upper bound and require proposed stock strictly above delivered quantity.

**Refused when**

- An unsubmitted non-submit sales change with no capacity reports coverage by reservations or deliveries.
- Excess reports allowed units with stock, holds, voucher and delivery breakdown.
- A proposal at or below delivered must exceed delivery.

**Edge cases**

- Outside submission, a nonpositive sales allowance causes an already submitted reservation to cancel itself and report the coverage. Return immediately in that case, or reject an unsubmitted entry with the same shortage.
- Otherwise enforce rounded upper bound and require proposed stock strictly above delivered quantity.

**Porting notes**

- Both the submission and submitted-edit paths call the quantity checks. Only submission attempts automatic tracking selection first.

**Evidence** [stock_reservation_entry.py L729–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L729-L772) `StockReservationEntry.validate_with_allowed_qty`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`, `TestStockReservationEntryValidation.test_direct_entry_is_checked_against_its_voucher`

---

<a id="e-stk-plan-243"></a>

### E-STK-PLAN-243 · Sales detail ceiling

`calculation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty` · applies to Stock Reservation Entry · confidence high

For ordinary order detail subtract delivered units times conversion from stock. For packed detail subtract component deliveries from packed units. Deduct net matching reservations across all warehouses excluding self.

**Conditions**

- Use the Sales Order Item branch when the detail name exists there and the packed branch otherwise.

**Steps**

1. For packed detail subtract component deliveries from packed units.
2. Deduct net matching reservations across all warehouses excluding self.

**Formula**

Pending equals ordered stock less delivered stock less other reservations.

**Evidence** [stock_reservation_entry.py L774–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L774-L794) `StockReservationEntry.get_sales_order_row_pending_qty`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`

---

<a id="e-stk-plan-244"></a>

### E-STK-PLAN-244 · Work order usage

`calculation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty` · applies to Stock Reservation Entry · confidence high

With no transferred quantity return subcontracted quantity alone. Otherwise sum submitted gross reservations for item and work detail in work in progress warehouse or originating from a manufacture transfer Stock Entry. Deduct this coverage from transferred quantity with zero floor before adding subcontracted quantity.

**Conditions**

- Return only the subcontracted quantity when the transferred quantity is falsy.
- The work in progress deduction uses submitted reservations matching the work order, row and item.

**Steps**

1. Otherwise sum submitted gross reservations for item and work detail in work in progress warehouse or originating from a manufacture transfer Stock Entry.
2. Deduct this coverage from transferred quantity with zero floor before adding subcontracted quantity.

**Edge cases**

- Otherwise sum submitted gross reservations for item and work detail in work in progress warehouse or originating from a manufacture transfer Stock Entry.

**Formula**

Used equals subcontracted plus positive uncovered transfer.

**Evidence** [stock_reservation_entry.py L796–804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L796-L804) `StockReservationEntry.get_work_order_row_used_qty`; [stock_reservation_entry.py L806–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L806-L826) `StockReservationEntry.get_qty_reserved_in_wip`

---

<a id="e-stk-plan-245"></a>

### E-STK-PLAN-245 · Other row reservations

`calculation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty` · applies to Stock Reservation Entry · confidence high

For unsourced Work Order and Subcontracting Order use other submitted entries for the same item and voucher detail across warehouses, keeping consumption counted. Otherwise exclude self and use net detail lookup across all warehouses for sales or current warehouse otherwise, narrowing by origin detail for Stock Entry or Production Plan origins.

**Conditions**

- For unsourced Work Order and Subcontracting Order use other submitted entries for the same item and voucher detail across warehouses, keeping consumption counted.
- Otherwise exclude self and use net detail lookup across all warehouses for sales or current warehouse otherwise, narrowing by origin detail for Stock Entry or Production Plan origins.

**Edge cases**

- Otherwise exclude self and use net detail lookup across all warehouses for sales or current warehouse otherwise, narrowing by origin detail for Stock Entry or Production Plan origins.

**Formula**

Production row total equals sum of `reserved_qty` less `transferred_qty` and `delivered_qty`.

**Evidence** [stock_reservation_entry.py L828–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L828-L845) `StockReservationEntry.get_total_reserved_qty`; [stock_reservation_entry.py L847–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L847-L864) `StockReservationEntry.get_row_reserved_qty`; [stock_reservation_entry.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L18-L18) `<module>`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`

---

<a id="e-stk-plan-246"></a>

### E-STK-PLAN-246 · Match movement tracking

`calculation` · trigger `called-by:StockReservationEntry.release_reversed_usage` · applies to Stock Reservation Entry · confidence high

Zero child deliveries first. For each child iterate all movement groups, taking one matching serial and removing it or for nonserial rows assigning lesser of child amount and available batch amount then reducing group supply. Persist child after every group. Repeated batch matches overwrite previous assignment. Compute the matched total by summing the lesser of each child's numeric delivery and its quantity.

**Conditions**

- For each child iterate all movement groups, taking one matching serial and removing it or for nonserial rows assigning lesser of child amount and available batch amount then reducing group supply.
- Persist child after every group.

**Steps**

1. For each child iterate all movement groups, taking one matching serial and removing it or for nonserial rows assigning lesser of child amount and available batch amount then reducing group supply.
2. Persist child after every group.
3. Repeated batch matches overwrite previous assignment.

**Edge cases**

- Zero child deliveries first.

**Formula**

Matched total sums lesser of delivered and reserved child quantities.

**Evidence** [stock_reservation_entry.py L866–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L866-L882) `StockReservationEntry.consume_serial_batch_for_material_transfer`; [stock_reservation_entry.py L885–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L885-L886) `StockReservationEntry.matched_serial_batch_qty`

---

<a id="e-stk-plan-247"></a>

### E-STK-PLAN-247 · Global reservation gate

`validation` · trigger `called-by:clear_reserve_stock_if_disabled` · applies to Stock Reservation Entry · confidence high

Clear a voucher's `reserve_stock` when support is disabled, leaving it otherwise unchanged. The separate settings validator requires support and permits only Sales Order.

**Conditions**

- Clear a voucher's `reserve_stock` when support is disabled, leaving it otherwise unchanged.
- The separate settings validator requires support and permits only Sales Order.

**Settings**

- Stock Settings `enable_stock_reservation` controls both behaviors.

**Refused when**

- Disabled support prompts enabling it.
- Other voucher types report the sales-only restriction.

**Evidence** [stock_reservation_entry.py L889–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L889-L892) `clear_reserve_stock_if_disabled`; [stock_reservation_entry.py L895–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L895-L910) `validate_stock_reservation_settings`

**Tests cited** `TestStockReservationEntry.test_validate_stock_reservation_settings`

---

<a id="e-stk-plan-248"></a>

### E-STK-PLAN-248 · Free warehouse stock

`calculation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty` · applies to Stock Reservation Entry · confidence high

Without batch use current ledger balance. Only for truthy balance subtract submitted reservations for item and warehouse with delivered below reserved, optionally excluding one entry. Do not clamp negative values. The standalone query requests a lock whereas the reservation builder method does not.

**Conditions**

- Without batch use current ledger balance.
- Only for truthy balance subtract submitted reservations for item and warehouse with delivered below reserved, optionally excluding one entry.

**Steps**

1. Only for truthy balance subtract submitted reservations for item and warehouse with delivered below reserved, optionally excluding one entry.
2. Do not clamp negative values.
3. The standalone query requests a lock whereas the reservation builder method does not.

**Edge cases**

- Without batch use current ledger balance.
- Only for truthy balance subtract submitted reservations for item and warehouse with delivered below reserved, optionally excluding one entry.

**Formula**

Free stock equals actual stock minus gross reservations plus their deliveries, transfers and consumption.

**Evidence** [stock_reservation_entry.py L913–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L913-L950) `get_available_qty_to_reserve`; [stock_reservation_entry.py L1624–1648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1624-L1648) `StockReservation.get_available_qty_to_reserve`

**Tests cited** `TestStockReservationEntry.test_get_available_qty_to_reserve`, `TestStockReservationEntry.test_cant_consume_reserved_stock`

---

<a id="e-stk-plan-249"></a>

### E-STK-PLAN-249 · Batch availability

`calculation` · trigger `called-by:StockReservationEntry.validate_reservation_based_on_serial_and_batch` · applies to Stock Reservation Entry · confidence high

For explicit batch sum matching quantities from automatic batch selection with item and warehouse, excluding supplied reservation if any. Merge ledger lots and apply point of sale reservations outside stock-level mode and stock reservations unless ignored, without adding missing lots for deductions. Expiry mode puts undated lots last. Check future depletion only for dated non-stock-level calls unless disabled and normally retain only positive quantities at ledger actual precision.

**Conditions**

- For explicit batch sum matching quantities from automatic batch selection with item and warehouse, excluding supplied reservation if any.
- Merge ledger lots and apply point of sale reservations outside stock-level mode and stock reservations unless ignored, without adding missing lots for deductions.
- Check future depletion only for dated non-stock-level calls unless disabled and normally retain only positive quantities at ledger actual precision.

**Steps**

1. Merge ledger lots and apply point of sale reservations outside stock-level mode and stock reservations unless ignored, without adding missing lots for deductions.
2. Expiry mode puts undated lots last.
3. Check future depletion only for dated non-stock-level calls unless disabled and normally retain only positive quantities at ledger actual precision.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` supplies selection order.

**Formula**

Availability equals sum of surviving matching batch quantities.

**Evidence** [stock_reservation_entry.py L918–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L918-L924) `get_available_qty_to_reserve`; [serial_and_batch_bundle.py L3829–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3913) `<module>`

**Tests cited** `TestStockReservationEntry.test_get_available_qty_to_reserve`, `TestStockReservationEntry.test_reservation_of_a_fractional_stock_qty_across_batches_reserves_the_full_qty`

---

<a id="e-stk-plan-250"></a>

### E-STK-PLAN-250 · Reservable serial tuples

`integration` · trigger `called-by:StockReservationEntry.validate_reservation_based_on_serial_and_batch` · applies to Stock Reservation Entry · confidence high

Fetch available serial and warehouse tuples with batch when requested, ignoring supplied entry. Subtract joined submitted Serial and Batch reservations matching item and warehouse where both header and child have outstanding delivery and excluding ignored name. With reserved results set subtraction loses ordering and duplicates, otherwise preserve available list.

**Conditions**

- Fetch available serial and warehouse tuples with batch when requested, ignoring supplied entry.
- Subtract joined submitted Serial and Batch reservations matching item and warehouse where both header and child have outstanding delivery and excluding ignored name.
- With reserved results set subtraction loses ordering and duplicates, otherwise preserve available list.

**Steps**

1. Subtract joined submitted Serial and Batch reservations matching item and warehouse where both header and child have outstanding delivery and excluding ignored name.
2. With reserved results set subtraction loses ordering and duplicates, otherwise preserve available list.

**Evidence** [stock_reservation_entry.py L953–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L953-L1005) `get_available_serial_nos_to_reserve`; [serial_and_batch_bundle.py L3140–3165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3165) `<module>`; [serial_and_batch_bundle.py L3629–3663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3629-L3663) `<module>`

**Tests cited** `TestStockReservationEntryValidation.test_second_delivery_from_reserved_serials_skips_delivered_ones`, `TestStockReservationEntryValidation.test_returned_serial_from_partly_delivered_reservation_can_be_reserved_again`

---

<a id="e-stk-plan-251"></a>

### E-STK-PLAN-251 · Multi-item coverage

`calculation` · trigger `called-by:StockReconciliation.validate_reserved_stock` · applies to Stock Reservation Entry · confidence high

Return empty without items. Group by item and warehouse for submitted selected items with delivered below reserved outside Closed and Delivered. Optionally require membership in warehouse list independently of item selection, returning even groups netting zero.

**Conditions**

- A nonempty item list is required.
- The reservation is submitted, not Closed or Delivered, and still has delivery below reserved stock.
- Only restrict warehouses when a nonempty list is supplied.

**Steps**

1. Group by item and warehouse for submitted selected items with delivered below reserved outside Closed and Delivered.
2. Optionally require membership in warehouse list independently of item selection, returning even groups netting zero.

**Formula**

Group total equals sum of reserved minus delivered, transferred and consumed.

**Evidence** [stock_reservation_entry.py L1031–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1031-L1063) `get_sre_reserved_qty_for_items_and_warehouses`

**Tests cited** `TestStockReconciliation.test_reconcile_all_serial_batch_counts_reserved_stock`, `TestStockReconciliation.test_reconciliation_cannot_move_stock_out_of_a_reserved_batch`

---

<a id="e-stk-plan-252"></a>

### E-STK-PLAN-252 · Sales reservation summary

`calculation` · trigger `called-by:validate_no_reserved_stock` · applies to Stock Reservation Entry · confidence high

Group submitted reservations matching voucher type and number by detail where delivered is below reserved. Return a detail map without subtracting consumption or transfers.

**Conditions**

- Group submitted reservations matching voucher type and number by detail where delivered is below reserved.
- Return a detail map without subtracting consumption or transfers.

**Formula**

Detail stock equals summed reserved less summed delivered.

**Evidence** [stock_reservation_entry.py L1066–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1085) `get_sre_reserved_qty_details_for_voucher`

**Tests cited** `TestStockReservationEntry.test_pick_list_is_blocked_for_reserved_bundle_components`, `TestStockReservationEntryValidation.test_delivery_reduces_the_order_row_reserved_qty`

---

<a id="e-stk-plan-253"></a>

### E-STK-PLAN-253 · Outstanding picks

`calculation` · trigger `called-by:create_stock_reservation_entries_for_so_items` · applies to Stock Reservation Entry · confidence high

Group submitted Pick List Item rows for a sales order by sales detail, counting only rows picked above delivered. Omit rows with no remainder.

**Conditions**

- Group submitted Pick List Item rows for a sales order by sales detail, counting only rows picked above delivered.

**Formula**

Open picks equal summed picked less delivered.

**Evidence** [stock_reservation_entry.py L1088–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1088-L1106) `get_undelivered_picked_qty_details`

**Tests cited** `TestStockReservationEntryValidation.test_receipt_reserves_stock_after_picked_qty_is_delivered`, `TestStockReservationEntryValidation.test_receipt_cannot_reserve_stock_while_picked_qty_is_undelivered`

---

<a id="e-stk-plan-254"></a>

### E-STK-PLAN-254 · Reserved warehouse list

`integration` · trigger `called-by:get_sre_reserved_warehouses_for_voucher` · applies to Stock Reservation Entry · confidence high

Return distinct warehouses ordered by reservation creation for submitted entries matching voucher type and number with delivered below reserved. Apply detail filter only when supplied, returning empty without matches.

**Conditions**

- Return distinct warehouses ordered by reservation creation for submitted entries matching voucher type and number with delivered below reserved.
- Apply detail filter only when supplied, returning empty without matches.

**Evidence** [stock_reservation_entry.py L1109–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1109-L1133) `get_sre_reserved_warehouses_for_voucher`

---

<a id="e-stk-plan-255"></a>

### E-STK-PLAN-255 · Net detail reservation

`calculation` · trigger `called-by:StockReservationEntry.get_total_reserved_qty` · applies to Stock Reservation Entry · confidence high

Select submitted entries for item and voucher type, number and detail where delivered is below reserved. Optionally exclude a name and restrict warehouse or origin detail. Return numeric zero without totals.

**Conditions**

- Select submitted entries for item and voucher type, number and detail where delivered is below reserved.
- Return numeric zero without totals.

**Steps**

1. Optionally exclude a name and restrict warehouse or origin detail.
2. Return numeric zero without totals.

**Formula**

Subtract summed deliveries, transfers and consumption from summed reservations.

**Evidence** [stock_reservation_entry.py L1136–1179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1136-L1179) `get_sre_reserved_qty_for_voucher_detail_no`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`

---

<a id="e-stk-plan-256"></a>

### E-STK-PLAN-256 · Held detail totals

`calculation` · trigger `called-by:StockEntry.get_returned_components_to_reserve` · applies to Stock Reservation Entry · confidence high

Across submitted entries matching detail names group by detail across warehouses, keeping consumed stock in coverage.

**Conditions**

- Only submitted reservations whose detail names occur in the supplied list participate.

**Formula**

Held equals sum of reserved less transferred and delivered.

**Evidence** [stock_reservation_entry.py L1182–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1182-L1192) `get_sre_held_qty_for_voucher_detail_nos`

---

<a id="e-stk-plan-257"></a>

### E-STK-PLAN-257 · Serial ownership index

`integration` · trigger `called-by:validate_reserved_serial_nos` · applies to Stock Reservation Entry · confidence high

Join tracking children by parent on submitted Serial and Batch reservations for item and warehouse with delivery below reservation. Optionally filter serial list. Map serial to reservation in child creation order without filtering child deliveries.

**Conditions**

- Join tracking children by parent on submitted Serial and Batch reservations for item and warehouse with delivery below reservation.
- Map serial to reservation in child creation order without filtering child deliveries.

**Steps**

1. Optionally filter serial list.
2. Map serial to reservation in child creation order without filtering child deliveries.

**Evidence** [stock_reservation_entry.py L1195–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1195-L1220) `get_sre_reserved_serial_nos_details`

**Tests cited** `TestStockReservationEntryValidation.test_returned_serial_from_partly_delivered_reservation_can_be_reserved_again`

---

<a id="e-stk-plan-258"></a>

### E-STK-PLAN-258 · Historical serial set

`integration` · trigger `called-by:validate_produced_serial_nos_against_reservation` · applies to Stock Reservation Entry · confidence high

For submitted tracking reservations matching voucher type and detail list return distinct non-null serials grouped into sets by detail. Include delivered entries.

**Conditions**

- For submitted tracking reservations matching voucher type and detail list return distinct non-null serials grouped into sets by detail.

**Evidence** [stock_reservation_entry.py L1223–1247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1223-L1247) `get_sre_reserved_serial_nos_for_voucher_detail_nos`

**Tests cited** `TestStockReservationEntry.test_serial_no_delivered_again_after_a_return_goes_to_the_qty_reservation`

---

<a id="e-stk-plan-259"></a>

### E-STK-PLAN-259 · Batch hold totals

`calculation` · trigger `called-by:validate_reserved_batch_nos` · applies to Stock Reservation Entry · confidence high

Join submitted tracking reservations with positive undelivered header quantity for item and warehouse, optionally restricting batches. Group by batch and order by child creation.

**Conditions**

- Join submitted tracking reservations with positive undelivered header quantity for item and warehouse, optionally restricting batches.

**Formula**

Held equals sum of child quantity less delivered.

**Evidence** [stock_reservation_entry.py L1250–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1250-L1278) `get_sre_reserved_batch_nos_details`

**Tests cited** `TestStockReservationEntry.test_batch_shared_across_sales_orders_can_be_delivered`, `TestStockReservationEntry.test_delivery_draining_a_batch_reserved_for_another_sales_order_is_blocked`

---

<a id="e-stk-plan-260"></a>

### E-STK-PLAN-260 · Outstanding reservation records

`integration` · trigger `called-by:get_sre_details_for_voucher` · applies to Stock Reservation Entry · confidence high

Return submitted entries for voucher type and number where delivered is below reserved in creation order. Include identity, item, warehouse, voucher references, tracking flags and mode with reserved quantity reduced by delivered only.

**Conditions**

- Return submitted entries for voucher type and number where delivered is below reserved in creation order.
- Include identity, item, warehouse, voucher references, tracking flags and mode with reserved quantity reduced by delivered only.

**Evidence** [stock_reservation_entry.py L1281–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1281-L1306) `get_sre_details_for_voucher`

**Tests cited** `TestStockReservationEntry.test_delivery_note_fills_partial_reservation_with_unreserved_serial_nos`

---

<a id="e-stk-plan-261"></a>

### E-STK-PLAN-261 · Outstanding tracking rows

`calculation` · trigger `called-by:get_ssb_bundle_for_voucher` · applies to Stock Reservation Entry · confidence high

Accept one name or list. For submitted matching parents with delivery below reservation select only children with quantity above delivered, in child creation order. Return serial and batch with remaining quantity.

**Conditions**

- For submitted matching parents with delivery below reservation select only children with quantity above delivered, in child creation order.

**Steps**

1. For submitted matching parents with delivery below reservation select only children with quantity above delivered, in child creation order.
2. Return serial and batch with remaining quantity.

**Formula**

Remaining equals child qty minus `delivered_qty`.

**Evidence** [stock_reservation_entry.py L1309–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1309-L1330) `get_serial_batch_entries_for_voucher`

**Tests cited** `TestStockReservationEntry.test_second_delivery_of_serial_reserved_bundle_takes_undelivered_serials`, `TestStockReservationEntryValidation.test_second_delivery_from_reserved_serials_skips_delivered_ones`

---

<a id="e-stk-plan-262"></a>

### E-STK-PLAN-262 · Delivery tracking bundle

`state` · trigger `called-by:set_reserved_serial_batch` · applies to Stock Reservation Entry · confidence high

When open entries exist initialize outward Delivery Note bundle at current date and time with first reservation's item, warehouse, tracking flags and company or cached company. Append ledger-rounded merged entries, bypass mandatory checks only in tests, save and return bundle. Otherwise return nothing.

**Conditions**

- When open entries exist initialize outward Delivery Note bundle at current date and time with first reservation's item, warehouse, tracking flags and company or cached company.
- Append ledger-rounded merged entries, bypass mandatory checks only in tests, save and return bundle.
- Otherwise return nothing.

**Steps**

1. Append ledger-rounded merged entries, bypass mandatory checks only in tests, save and return bundle.
2. Otherwise return nothing.

**Edge cases**

- Otherwise return nothing.

**Evidence** [stock_reservation_entry.py L1333–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1333-L1360) `get_ssb_bundle_for_voucher`

**Tests cited** `TestStockReservationEntry.test_bundle_component_reserved_twice_from_one_batch_delivers_both`, `TestStockReservationEntry.test_bundle_component_reserved_in_fractional_batch_qty_delivers_every_reservation`

---

<a id="e-stk-plan-263"></a>

### E-STK-PLAN-263 · Running stock rounding

`calculation` · trigger `called-by:get_ssb_bundle_for_voucher` · applies to Stock Reservation Entry · confidence high

At Serial and Batch Entry quantity precision round the cumulative raw sum after every entry. Replace quantity by rounded change from previous rounded total starting at zero. Drop zero rows then merge by serial or null and batch in first occurrence order, rounding each repeated addition.

**Conditions**

- At Serial and Batch Entry quantity precision round the cumulative raw sum after every entry.

**Steps**

1. Replace quantity by rounded change from previous rounded total starting at zero.
2. Drop zero rows then merge by serial or null and batch in first occurrence order, rounding each repeated addition.

**Formula**

Entry equals rounded difference of consecutive rounded running totals.

**Evidence** [stock_reservation_entry.py L1363–1374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1363-L1374) `merge_batch_entries`; [stock_reservation_entry.py L1377–1390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1377-L1390) `round_to_ledger_qty`

**Tests cited** `TestStockReservationEntry.test_reservation_of_a_fractional_stock_qty_delivers_what_the_ledger_posts`, `TestStockReservationEntry.test_bundle_component_reserved_twice_from_one_batch_delivers_both`, `TestStockReservationEntry.test_bundle_component_reserved_in_fractional_batch_qty_delivers_every_reservation`, `TestStockReservationEntry.test_round_to_ledger_qty_drops_an_entry_left_at_zero`

---

<a id="e-stk-plan-264"></a>

### E-STK-PLAN-264 · Tiny shortage tolerance

`calculation` · trigger `called-by:update_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Return full quantity when shortfall rounded to nine decimals is strictly below one unit at Serial and Batch Entry quantity precision, including negative shortfalls. Otherwise retain supplied quantity.

**Conditions**

- Return full quantity when shortfall rounded to nine decimals is strictly below one unit at Serial and Batch Entry quantity precision, including negative shortfalls.
- Otherwise retain supplied quantity.

**Edge cases**

- Otherwise retain supplied quantity.

**Formula**

Threshold equals 10 raised to negative quantity precision.

**Evidence** [stock_reservation_entry.py L1393–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1393-L1397) `get_qty_up_to_rounding`

**Tests cited** `TestStockReservationEntry.test_delivery_short_of_reservations_by_rounding_delivers_and_gives_back_all`, `TestStockReservationEntry.test_partial_delivery_short_by_a_full_unit_keeps_the_reservation_open`

---

<a id="e-stk-plan-265"></a>

### E-STK-PLAN-265 · Whole sales units

`calculation` · trigger `called-by:create_stock_reservation_entries_for_so_items` · applies to Stock Reservation Entry · confidence high

Use numeric factor or unity. Return stock unchanged for unity or fractional sales units. Otherwise when maximum supplied first round quotient to six places, take ceiling times factor capped at maximum. Then floor the six-place quotient and multiply by factor.

**Conditions**

- Return stock unchanged for unity or fractional sales units.
- Otherwise when maximum supplied first round quotient to six places, take ceiling times factor capped at maximum.

**Steps**

1. Return stock unchanged for unity or fractional sales units.
2. Otherwise when maximum supplied first round quotient to six places, take ceiling times factor capped at maximum.
3. Then floor the six-place quotient and multiply by factor.

**Edge cases**

- Otherwise when maximum supplied first round quotient to six places, take ceiling times factor capped at maximum.

**Formula**

Round stock divided by the effective factor to six decimals, take the floor and multiply by the factor. When a maximum applies, first replace stock with the smaller of that maximum and the ceiling of the six-place quotient multiplied by the factor.

**Evidence** [stock_reservation_entry.py L1400–1408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1400-L1408) `get_whole_sales_unit_qty`

**Tests cited** `TestStockReservationEntryValidation.test_partial_reservation_reserves_whole_sales_units`, `TestStockReservationEntryValidation.test_row_covered_with_a_fractional_conversion_factor_has_no_unreserved_stock`, `TestStockReservationEntryValidation.test_reserving_the_rest_of_a_row_in_sales_uom_is_not_partial`, `TestStockReservationEntryValidation.test_pick_list_reservation_is_not_rounded_up_to_a_whole_sales_unit`, `TestStockReservationEntryValidation.test_split_receipts_reserve_the_completed_sales_unit`

---

<a id="e-stk-plan-266"></a>

### E-STK-PLAN-266 · Detect live coverage

`state` · trigger `called-by:has_reserved_stock` · applies to Stock Reservation Entry · confidence high

Query submitted reservations by voucher and optional detail ignoring permissions and requesting names only. Return true if any has combined deliveries, transfers and consumption strictly below reserved, otherwise false.

**Conditions**

- Query submitted reservations by voucher and optional detail ignoring permissions and requesting names only.
- Return true if any has combined deliveries, transfers and consumption strictly below reserved, otherwise false.

**Evidence** [stock_reservation_entry.py L1411–1419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1411-L1419) `has_reserved_stock`; [stock_reservation_entry.py L2298–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2298-L2334) `_get_stock_reservation_entries_for_voucher`

**Tests cited** `TestStockReservationEntryValidation.test_fully_transferred_reservation_does_not_block_disabling`

---

<a id="e-stk-plan-267"></a>

### E-STK-PLAN-267 · Builder source fields

`defaulting` · trigger `called-by:StockReservation.__init__` · applies to Stock Reservation Entry · confidence high

Parse string document as work order identity and reload it. Default to items, stock quantity and warehouse. Work orders use required rows and quantity and source warehouse, overriding with work in progress if transfer skipped and sourced there. Subcontract orders use supplied rows and required quantity. Production plans apply supplied keyword overrides.

**Conditions**

- Work orders use required rows and quantity and source warehouse, overriding with work in progress if transfer skipped and sourced there.

**Steps**

1. Default to items, stock quantity and warehouse.
2. Work orders use required rows and quantity and source warehouse, overriding with work in progress if transfer skipped and sourced there.
3. Subcontract orders use supplied rows and required quantity.
4. Production plans apply supplied keyword overrides.

**Evidence** [stock_reservation_entry.py L1423–1431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1423-L1431) `StockReservation.__init__`; [stock_reservation_entry.py L1433–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1433-L1450) `StockReservation.initialize_fields`

---

<a id="e-stk-plan-268"></a>

### E-STK-PLAN-268 · Builder cancellation

`state` · trigger `called-by:StockReservation.cancel_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Decode string names. Cancel every submitted reservation for this voucher bypassing permissions, restricting by nonempty names or failing that by builder warehouse when set. Only notify if names were supplied and matches existed.

**Conditions**

- Cancel every submitted reservation for this voucher bypassing permissions, restricting by nonempty names or failing that by builder warehouse when set.
- Only notify if names were supplied and matches existed.

**Steps**

1. Cancel every submitted reservation for this voucher bypassing permissions, restricting by nonempty names or failing that by builder warehouse when set.
2. Only notify if names were supplied and matches existed.

**Edge cases**

- Only notify if names were supplied and matches existed.

**Evidence** [stock_reservation_entry.py L1452–1486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1452-L1486) `StockReservation.cancel_stock_reservation_entries`

---

<a id="e-stk-plan-269"></a>

### E-STK-PLAN-269 · Builder allocation

`calculation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Use supplied rows or configured table, item code or production item, and builder warehouse then configured field then row warehouse. Plan source warehouse overrides. Skip falsy requirement after fallback to stock quantity. When availability is falsy warn with the row index if present. Use the smaller of requirement and availability, skipping a falsy result. When partial reservations are disabled, warn and skip any smaller result.

**Conditions**

- Skip falsy requirement after fallback to stock quantity.
- When availability is falsy warn with the row index if present. Use the smaller of requirement and availability, skipping a falsy result. When partial reservations are disabled, warn and skip any smaller result.

**Steps**

1. Plan source warehouse overrides.
2. Skip falsy requirement after fallback to stock quantity.
3. When availability is falsy warn with the row index if present. Use the smaller of requirement and availability, skipping a falsy result. When partial reservations are disabled, warn and skip any smaller result.

**Settings**

- Stock Settings `allow_partial_reservation` permits reduced quantities.

**Refused when**

- Missing work order warehouse requires a source unless both transfer skipped and work in progress sourcing enabled.

**Edge cases**

- Skip falsy requirement after fallback to stock quantity.

**Formula**

Allocation equals lesser of desired and available quantity.

**Evidence** [stock_reservation_entry.py L1488–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1488-L1545) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1612–1622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1612-L1622) `StockReservation.throw_stock_not_exists_error`

---

<a id="e-stk-plan-270"></a>

### E-STK-PLAN-270 · Builder persistence

`state` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Create permission-bypassed entries with item tracking flags and stock unit, warehouse, company, project, availability, allocation and origin links. Prefer row voucher type and number over parent and normalized child reference then row name then explicit detail. Use full configured requirement from first matching detail unless Stock Entry or Production Plan origin or missing requirement, then use requested quantity. Default mode to Qty, save, apply supplied bundles in tracking mode and submit. Return whether any succeeded.

**Conditions**

- Use full configured requirement from first matching detail unless Stock Entry or Production Plan origin or missing requirement, then use requested quantity.

**Steps**

1. Prefer row voucher type and number over parent and normalized child reference then row name then explicit detail.
2. Use full configured requirement from first matching detail unless Stock Entry or Production Plan origin or missing requirement, then use requested quantity.
3. Default mode to Qty, save, apply supplied bundles in tracking mode and submit.
4. Return whether any succeeded.

**Evidence** [stock_reservation_entry.py L1547–1574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1547-L1574) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1576–1582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1576-L1582) `StockReservation.get_voucher_qty`; [stock_reservation_entry.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L18-L18) `<module>`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_from_pick_list_for_product_bundle`, `TestStockReservationEntry.test_bundle_component_picked_from_two_warehouses_is_reserved`

---

<a id="e-stk-plan-271"></a>

### E-STK-PLAN-271 · Share bundle across reservations

`calculation` · trigger `called-by:StockReservation.set_serial_batch` · applies to Stock Reservation Entry · confidence high

Read child entries from supplied bundles ordered by creation. At reserved precision take the smaller of absolute entry quantity less prior allocations by entry name and remaining reservation. Skip nonpositive results, advance both counters and append serial, batch, allocated amount and reservation warehouse.

**Conditions**

- Skip nonpositive results, advance both counters and append serial, batch, allocated amount and reservation warehouse.

**Steps**

1. At reserved precision take the smaller of absolute entry quantity less prior allocations by entry name and remaining reservation.
2. Skip nonpositive results, advance both counters and append serial, batch, allocated amount and reservation warehouse.

**Edge cases**

- Skip nonpositive results, advance both counters and append serial, batch, allocated amount and reservation warehouse.

**Formula**

Take equals rounded minimum of unused supply and remaining demand.

**Evidence** [stock_reservation_entry.py L1584–1610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1584-L1610) `StockReservation.set_serial_batch`

**Tests cited** `TestStockReservationEntry.test_bundle_component_picked_from_two_warehouses_is_reserved`

---

<a id="e-stk-plan-272"></a>

### E-STK-PLAN-272 · Start reservation transfer

`automation` · trigger `called-by:reserve_stock_for_work_order` · applies to Stock Reservation Entry · confidence high

Normalize single source name to list. Add each quantity change to both quantity and requirement of the first matching destination detail. Exit without destination rows or source reservations. Match positive destination demand to positive source stock by item and warehouse, using header reserved less delivered for Qty or child quantity less delivered otherwise.

**Conditions**

- Exit without destination rows or source reservations.
- Match positive destination demand to positive source stock by item and warehouse, using header reserved less delivered for Qty or child quantity less delivered otherwise.

**Steps**

1. Add each quantity change to both quantity and requirement of the first matching destination detail.
2. Exit without destination rows or source reservations.
3. Match positive destination demand to positive source stock by item and warehouse, using header reserved less delivered for Qty or child quantity less delivered otherwise.

**Evidence** [stock_reservation_entry.py L1650–1689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1650-L1689) `StockReservation.transfer_reservation_entries_to`

---

<a id="e-stk-plan-273"></a>

### E-STK-PLAN-273 · Group transfer shares

`calculation` · trigger `called-by:reserve_stock_for_work_order` · applies to Stock Reservation Entry · confidence high

Group by item, warehouse, destination detail and source mode. Retain first source as origin, target links, target unit and builder company. Subtract each take from supply and demand, accumulating reservation totals, batches, serials and contributions by source name. For each group update source use before creating target.

**Conditions**

- For each group update source use before creating target.

**Steps**

1. Retain first source as origin, target links, target unit and builder company.
2. Subtract each take from supply and demand, accumulating reservation totals, batches, serials and contributions by source name.
3. For each group update source use before creating target.

**Formula**

Take equals smaller remaining source and destination quantities.

**Evidence** [stock_reservation_entry.py L1689–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1689-L1734) `StockReservation.transfer_reservation_entries_to`

---

<a id="e-stk-plan-274"></a>

### E-STK-PLAN-274 · Unmatched destination

`state` · trigger `called-by:reserve_stock_for_work_order` · applies to Stock Reservation Entry · confidence high

Only destination item and warehouse pairs absent entirely from source results qualify. Alert and skip falsy availability. Otherwise insert and submit bypassing permissions with builder company, destination references, stock unit, requirement and item tracking flags. Reserve the lesser of availability and remaining demand. This path does not fill a residual shortfall on an item and warehouse pair already present in the source.

**Conditions**

- Only destination item and warehouse pairs absent entirely from source results qualify.
- Alert and skip falsy availability.
- Otherwise insert and submit bypassing permissions with builder company, destination references, stock unit, requirement and item tracking flags.
- This phase requires a nonempty reservation result, even if no source matches this particular item and warehouse.

**Steps**

1. Alert and skip falsy availability.
2. Otherwise insert and submit bypassing permissions with builder company, destination references, stock unit, requirement and item tracking flags.
3. Reserve the lesser of availability and remaining demand.

**Edge cases**

- Only destination item and warehouse pairs absent entirely from source results qualify.
- Otherwise insert and submit bypassing permissions with builder company, destination references, stock unit, requirement and item tracking flags.

**Evidence** [stock_reservation_entry.py L1736–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1736-L1766) `StockReservation.transfer_reservation_entries_to`; [stock_reservation_entry.py L1650–1689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1650-L1689) `StockReservation.transfer_reservation_entries_to`

---

<a id="e-stk-plan-275"></a>

### E-STK-PLAN-275 · Debit source coverage

`state` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

Lock each contributing reservation. Round prior delivery plus share at delivery precision, persist with Closed when reaching reserved or Reserved otherwise and refresh voucher total. For serials or batches also advance child deliveries within contribution limits.

**Conditions**

- Round prior delivery plus share at delivery precision, persist with Closed when reaching reserved or Reserved otherwise and refresh voucher total.
- For serials or batches also advance child deliveries within contribution limits.

**Steps**

1. Round prior delivery plus share at delivery precision, persist with Closed when reaching reserved or Reserved otherwise and refresh voucher total.
2. For serials or batches also advance child deliveries within contribution limits.

**Evidence** [stock_reservation_entry.py L1768–1781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1768-L1781) `StockReservation.update_delivered_qty`

---

<a id="e-stk-plan-276"></a>

### E-STK-PLAN-276 · Create transferred coverage

`state` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

Bypass permissions and copy destination identity, company, warehouse and unit. Set available, reserved and voucher amounts all to transfer total. Copy first source references, mode and tracking flags. Prefer unit rows per serial looking up batch when batch data exists, otherwise append grouped batch quantities. Save then submit.

**Conditions**

- Prefer unit rows per serial looking up batch when batch data exists, otherwise append grouped batch quantities.

**Steps**

1. Set available, reserved and voucher amounts all to transfer total.
2. Copy first source references, mode and tracking flags.
3. Prefer unit rows per serial looking up batch when batch data exists, otherwise append grouped batch quantities.
4. Save then submit.

**Evidence** [stock_reservation_entry.py L1783–1830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1783-L1830) `StockReservation.make_stock_reservation_entry`

---

<a id="e-stk-plan-277"></a>

### E-STK-PLAN-277 · Transfer supply

`integration` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

Left join tracking children of submitted source vouchers with delivery below reserved. Restrict by source type and names, optional supplied origin detail list and optionally submitted Subcontracting Inward Order Received Item names matching finished reference. Return header counters, flags, links and child tracking amounts by reservation creation then child index.

**Conditions**

- The source type and voucher names must match and a submitted reservation must still have undelivered stock.
- Apply the supplied origin row list and finished item restriction only when present.

**Steps**

1. Restrict by source type and names, optional supplied origin detail list and optionally submitted Subcontracting Inward Order Received Item names matching finished reference.
2. Return header counters, flags, links and child tracking amounts by reservation creation then child index.

**Evidence** [stock_reservation_entry.py L1832–1886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1832-L1886) `StockReservation.get_reserved_entries`

---

<a id="e-stk-plan-278"></a>

### E-STK-PLAN-278 · Transfer requirements

`calculation` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

Join submitted target documents whose normalized source link matches supplied names to details grouped by detail name and optionally limited to supplied details. For Work Order require incomplete status and production quantity above manufacturing transfers, using required less transferred and source warehouse. Subcontracting Order uses supplied raw code, full required amount and reserve warehouse. Keep demand above reserved, deduct reserved and replace warehouse with work in progress when both skip and source flags apply. Assign voucher type explicitly only for work orders.

**Conditions**

- The destination is submitted and refers to a listed source.
- Restrict to supplied destination detail names if provided.
- A work order must be outside Completed with production quantity above the quantity transferred for manufacture.
- Only rows with remaining demand above stock reserved are emitted.

**Steps**

1. For Work Order require incomplete status and production quantity above manufacturing transfers, using required less transferred and source warehouse.
2. Subcontracting Order uses supplied raw code, full required amount and reserve warehouse.
3. Keep demand above reserved, deduct reserved and replace warehouse with work in progress when both skip and source flags apply.
4. Assign voucher type explicitly only for work orders.

**Formula**

Demand equals applicable requirement less `stock_reserved_qty`.

**Evidence** [stock_reservation_entry.py L1888–1955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1888-L1955) `StockReservation.get_items_to_reserve`

---

<a id="e-stk-plan-279"></a>

### E-STK-PLAN-279 · Sales entry gate

`automation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Without source on sales submission with group header warehouse, warn and return before settings validation. Otherwise require enabled sales reservation and read partial policy.

**Conditions**

- Without source on sales submission with group header warehouse, warn and return before settings validation.
- Otherwise require enabled sales reservation and read partial policy.

**Settings**

- Stock Settings `allow_partial_reservation` controls split eligibility.

**Edge cases**

- Without source on sales submission with group header warehouse, warn and return before settings validation.
- Otherwise require enabled sales reservation and read partial policy.

**Evidence** [stock_reservation_entry.py L1958–1982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1958-L1982) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntry.test_validate_stock_reservation_settings`, `TestStockReservationEntry.test_stock_reservation_against_sales_order`

---

<a id="e-stk-plan-280"></a>

### E-STK-PLAN-280 · Explicit sales selection

`calculation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Load each supplied order detail and replace warehouse with supplied warehouse. Pick List and Purchase Receipt amounts are already stock units. For other origins multiply by supplied factor or row factor or unity. Copy origin number and detail and selected bundle.

**Conditions**

- For other origins multiply by supplied factor or row factor or unity.

**Steps**

1. Pick List and Purchase Receipt amounts are already stock units.
2. For other origins multiply by supplied factor or row factor or unity.
3. Copy origin number and detail and selected bundle.

**Refused when**

- A detail belonging to another order reports the mismatch.

**Formula**

Stock demand equals requested units times applicable conversion.

**Evidence** [stock_reservation_entry.py L1983–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1983-L2005) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntry.test_item_picked_from_two_warehouses_is_reserved`, `TestStockReservationEntry.test_stock_reservation_from_purchase_receipt`

---

<a id="e-stk-plan-281"></a>

### E-STK-PLAN-281 · Picked stock ownership

`validation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Snapshot reservations and outstanding picks, ignoring picks only for Pick List origin. Iterate prepared rows or full order when no selection, skipping rows without `reserve_stock`. After checking picks clear reservation flag on nonstock rows and skip them, warning only without origin.

**Conditions**

- Snapshot reservations and outstanding picks, ignoring picks only for Pick List origin.
- Iterate prepared rows or full order when no selection, skipping rows without `reserve_stock`.
- After checking picks clear reservation flag on nonstock rows and skip them, warning only without origin.

**Steps**

1. Iterate prepared rows or full order when no selection, skipping rows without `reserve_stock`.
2. After checking picks clear reservation flag on nonstock rows and skip them, warning only without origin.

**Refused when**

- A positive remaining pick rounded at picked precision requires reservation from the Pick List.

**Evidence** [stock_reservation_entry.py L2007–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2007-L2042) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntry.test_non_stock_bundle_component_is_not_reserved`, `TestStockReservationEntryValidation.test_receipt_reserves_stock_after_picked_qty_is_delivered`, `TestStockReservationEntryValidation.test_receipt_cannot_reserve_stock_while_picked_qty_is_undelivered`

---

<a id="e-stk-plan-282"></a>

### E-STK-PLAN-282 · Sales stock remainder

`calculation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Warn and skip group warehouses. Subtract delivered stock and existing undelivered reservations from order stock. For packed rows without delivery field scale parent delivered stock by component quantity divided by parent stock. Keep raw positive remainder only if positive at respective stock or packed precision. Skip covered rows warning only for direct reservation. Warn and skip nonpositive warehouse supply.

**Conditions**

- The row warehouse must not be a group.
- The unreserved order quantity and the warehouse supply must both be positive.
- An origin suppresses the already-covered notice.

**Steps**

1. Subtract delivered stock and existing undelivered reservations from order stock.
2. For packed rows without delivery field scale parent delivered stock by component quantity divided by parent stock.
3. Keep raw positive remainder only if positive at respective stock or packed precision.
4. Skip covered rows warning only for direct reservation.
5. Warn and skip nonpositive warehouse supply.

**Edge cases**

- Skip covered rows warning only for direct reservation.

**Formula**

Candidate equals lesser of outstanding order stock and warehouse availability.

**Evidence** [stock_reservation_entry.py L2044–2085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2044-L2085) `create_stock_reservation_entries_for_so_items`; [sales_order.py L1223–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1223-L1248) `<module>`

**Tests cited** `TestStockReservationEntryValidation.test_row_covered_with_a_fractional_conversion_factor_has_no_unreserved_stock`

---

<a id="e-stk-plan-283"></a>

### E-STK-PLAN-283 · Partial sales reservations

`calculation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Warn and skip nonpositive explicit requests, otherwise cap by requested amount if provided. Apply whole-unit calculation with a ceiling equal to the smaller of unreserved demand and supply only for Purchase Receipt and skip zero results. When remaining shortfall is positive at stock precision, warn direct callers of available sales units if request absent or underfilled. Skip partial coverage when disabled, prompting enablement if allocation equals explicit request.

**Conditions**

- Warn and skip nonpositive explicit requests, otherwise cap by requested amount if provided.
- Apply whole-unit calculation with maximum of available demand only for Purchase Receipt and skip zero results.
- When remaining shortfall is positive at stock precision, warn direct callers of available sales units if request absent or underfilled.
- Skip partial coverage when disabled, prompting enablement if allocation equals explicit request.

**Steps**

1. Apply whole-unit calculation with maximum of available demand only for Purchase Receipt and skip zero results.
2. When remaining shortfall is positive at stock precision, warn direct callers of available sales units if request absent or underfilled.
3. Skip partial coverage when disabled, prompting enablement if allocation equals explicit request.

**Settings**

- Partial coverage requires `allow_partial_reservation`.

**Edge cases**

- Skip partial coverage when disabled, prompting enablement if allocation equals explicit request.

**Formula**

Receipt maximum equals smaller of unreserved stock and warehouse availability.

**Evidence** [stock_reservation_entry.py L2086–2129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2086-L2129) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L1958–1982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1958-L1982) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntryValidation.test_partial_reservation_reserves_whole_sales_units`, `TestStockReservationEntryValidation.test_reserving_the_rest_of_a_row_in_sales_uom_is_not_partial`, `TestStockReservationEntryValidation.test_pick_list_reservation_is_not_rounded_up_to_a_whole_sales_unit`, `TestStockReservationEntryValidation.test_split_receipts_reserve_the_completed_sales_unit`

---

<a id="e-stk-plan-284"></a>

### E-STK-PLAN-284 · Save sales entries

`state` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Set item, warehouse, tracking flags, order and row, available stock, full order stock, allocation, company, stock unit and project. Copy originating references when present. For bundled rows use tracking mode and populate children before saving and submitting. Return count and issue one success alert only for positive count and enabled notification.

**Conditions**

- Only rows surviving the selection and quantity checks in [E-STK-PLAN-281](/kb/rules/e-stk-plan-3/#e-stk-plan-281) through [E-STK-PLAN-283](/kb/rules/e-stk-plan-3/#e-stk-plan-283) reach creation.
- An originating voucher is required to copy source links.
- A supplied tracking bundle triggers child selection.
- Only a positive creation count with notification enabled produces a success alert.

**Steps**

1. Copy originating references when present.
2. For bundled rows use tracking mode and populate children before saving and submitting.
3. Return count and issue one success alert only for positive count and enabled notification.

**Evidence** [stock_reservation_entry.py L2131–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2131-L2166) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_against_sales_order`, `TestStockReservationEntry.test_stock_reservation_from_pick_list`, `TestStockReservationEntry.test_stock_reservation_from_purchase_receipt`

---

<a id="e-stk-plan-285"></a>

### E-STK-PLAN-285 · Seed tracking selection

`calculation` · trigger `called-by:create_stock_reservation_entries_for_so_items` · applies to Stock Reservation Entry · confidence high

Consume supplied bundle in entry order until covered, copying serial, batch and warehouse. Allocate one per serialized row or lesser of absolute quantity and remaining demand. For any shortfall invoke serial supplementation when serialized and batch supplementation otherwise.

**Conditions**

- Consume supplied bundle in entry order until covered, copying serial, batch and warehouse.
- For any shortfall invoke serial supplementation when serialized and batch supplementation otherwise.

**Steps**

1. Allocate one per serialized row or lesser of absolute quantity and remaining demand.
2. For any shortfall invoke serial supplementation when serialized and batch supplementation otherwise.

**Formula**

Shortfall equals target less accumulated picks.

**Evidence** [stock_reservation_entry.py L2169–2188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2169-L2188) `set_reserved_serial_batch_entries`; [stock_reservation_entry.py L2191–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2191-L2195) `add_available_serial_batch_entries`

**Tests cited** `TestStockReservationEntryValidation.test_split_batch_receipts_reserve_batches_for_the_whole_sales_unit`, `TestStockReservationEntryValidation.test_split_receipts_of_one_batch_reserve_it_once`

---

<a id="e-stk-plan-286"></a>

### E-STK-PLAN-286 · Supplement serials

`defaulting` · trigger `called-by:add_available_serial_batch_entries` · applies to Stock Reservation Entry · confidence high

Skip serials already present at start. Append available tuples one unit at a time with reservation warehouse and optional third batch value when tracked. Stop when need is nonpositive or candidates run out.

**Conditions**

- Skip serials already present at start.
- Append available tuples one unit at a time with reservation warehouse and optional third batch value when tracked.
- Stop when need is nonpositive or candidates run out.

**Steps**

1. Append available tuples one unit at a time with reservation warehouse and optional third batch value when tracked.
2. Stop when need is nonpositive or candidates run out.

**Edge cases**

- Skip serials already present at start.

**Evidence** [stock_reservation_entry.py L2198–2210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2198-L2210) `add_available_serial_entries`

---

<a id="e-stk-plan-287"></a>

### E-STK-PLAN-287 · Supplement batches

`calculation` · trigger `called-by:add_available_serial_batch_entries` · applies to Stock Reservation Entry · confidence high

Sum preselected quantities by batch. For automatic batch results take lesser of amount less initial selection and remaining demand, skipping nonpositive shares. Increase first matching child or append a new warehouse row. Stop when covered.

**Conditions**

- For automatic batch results take lesser of amount less initial selection and remaining demand, skipping nonpositive shares.
- Stop when covered.

**Steps**

1. For automatic batch results take lesser of amount less initial selection and remaining demand, skipping nonpositive shares.
2. Increase first matching child or append a new warehouse row.
3. Stop when covered.

**Formula**

Remaining decreases by each accepted share.

**Evidence** [stock_reservation_entry.py L2213–2231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2213-L2231) `add_available_batch_entries`

**Tests cited** `TestStockReservationEntryValidation.test_split_batch_receipts_reserve_batches_for_the_whole_sales_unit`, `TestStockReservationEntryValidation.test_split_receipts_of_one_batch_reserve_it_once`

---

<a id="e-stk-plan-288"></a>

### E-STK-PLAN-288 · Bulk cancellation precedence

`state` · trigger `called-by:PickList.cancel_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Voucher type and number replace any explicit list with submitted matches optionally by detail. Otherwise complete origin links replace the list with submitted matching reservations with delivered below reserved ordered by creation, optionally restricted to origin detail. Cancel selected names and alert only when nonempty and notifications enabled.

**Conditions**

- Otherwise complete origin links replace the list with submitted matching reservations with delivered below reserved ordered by creation, optionally restricted to origin detail.
- Cancel selected names and alert only when nonempty and notifications enabled.

**Steps**

1. Otherwise complete origin links replace the list with submitted matching reservations with delivered below reserved ordered by creation, optionally restricted to origin detail.
2. Cancel selected names and alert only when nonempty and notifications enabled.

**Edge cases**

- Otherwise complete origin links replace the list with submitted matching reservations with delivered below reserved ordered by creation, optionally restricted to origin detail.

**Evidence** [stock_reservation_entry.py L2234–2280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2234-L2280) `cancel_stock_reservation_entries`

**Tests cited** `TestPickList.test_cancelling_a_pick_list_cancels_its_open_reservations`, `TestStockReservationEntryValidation.test_receipt_that_reserved_stock_can_be_cancelled`

---

<a id="e-stk-plan-289"></a>

### E-STK-PLAN-289 · Reservation lookup

`permission` · trigger `api:erpnext.stock.doctype.stock_reservation_entry.stock_reservation_entry.get_stock_reservation_entries_for_voucher` · applies to Stock Reservation Entry · confidence high

The public method enforces query permissions while internal calls default to bypass. Return submitted matches by voucher type and number and optional detail ordered by creation. Nonempty list fields override name, item, warehouse, detail, reserved, delivered, transferred, consumed and stock unit. Only when `ignore_status` is true require summed use strictly below reserved.

**Conditions**

- The public method enforces query permissions while internal calls default to bypass.
- Only when `ignore_status` is true require summed use strictly below reserved.

**Steps**

1. Return submitted matches by voucher type and number and optional detail ordered by creation.
2. Nonempty list fields override name, item, warehouse, detail, reserved, delivered, transferred, consumed and stock unit.
3. Only when `ignore_status` is true require summed use strictly below reserved.

**Edge cases**

- Only when `ignore_status` is true require summed use strictly below reserved.

**Evidence** [stock_reservation_entry.py L2284–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2284-L2295) `get_stock_reservation_entries_for_voucher`; [stock_reservation_entry.py L2298–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2298-L2334) `_get_stock_reservation_entries_for_voucher`

**Tests cited** `TestStockReservationEntryValidation.test_fully_transferred_reservation_does_not_block_disabling`

---

<a id="e-stk-plan-290"></a>

### E-STK-PLAN-290 · Lock tracking movements

`state` · trigger `called-by:StockReservation.update_delivered_qty` · applies to Stock Reservation Entry · confidence high

Skip empty limits. Lock joined tracking children by named reservation parent and parent type without status filters. For delivery require quantity strictly greater than delivered and process the oldest parent first. Release uses positive delivered quantity newest parent first. Both use ascending child index and release negates allocated changes.

**Conditions**

- Skip empty limits.
- Lock joined tracking children by named reservation parent and parent type without status filters.
- For delivery require quantity strictly greater than delivered and process the oldest parent first.

**Steps**

1. Lock joined tracking children by named reservation parent and parent type without status filters.
2. For delivery require quantity strictly greater than delivered and process the oldest parent first.
3. Release uses positive delivered quantity newest parent first.
4. Both use ascending child index and release negates allocated changes.

**Edge cases**

- Skip empty limits.

**Evidence** [stock_reservation_entry.py L2386–2398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2386-L2398) `move_serial_batch_delivered_qty`; [stock_reservation_entry.py L2401–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2401-L2425) `get_open_serial_batch_entries`

**Tests cited** `TestStockReservationEntry.test_batch_delivery_is_counted_once_across_reservations_of_a_row`, `TestStockReservationEntry.test_cancel_gives_back_the_qty_reservation_a_later_batch_delivery_filled`, `TestStockReservationEntry.test_cancel_of_deliveries_of_two_batches_gives_back_each_reservation`

---

<a id="e-stk-plan-291"></a>

### E-STK-PLAN-291 · Spend tracking limits

`calculation` · trigger `called-by:move_serial_batch_delivered_qty` · applies to Stock Reservation Entry · confidence high

Copy limits and batch supply with zero defaults and deduplicate supplied serials. In locked order consume a listed serial once only if its entire open amount fits remaining parent limit. For nonserial batch rows take minimum of open stock, batch supply and limit and reduce batch supply. Deduct take from parent limit and record only positive movements.

**Conditions**

- In locked order consume a listed serial once only if its entire open amount fits remaining parent limit.
- For nonserial batch rows take minimum of open stock, batch supply and limit and reduce batch supply.
- Deduct take from parent limit and record only positive movements.

**Steps**

1. In locked order consume a listed serial once only if its entire open amount fits remaining parent limit.
2. For nonserial batch rows take minimum of open stock, batch supply and limit and reduce batch supply.
3. Deduct take from parent limit and record only positive movements.

**Formula**

Batch take equals minimum of `open_qty`, batch remainder and parent remainder.

**Evidence** [stock_reservation_entry.py L2428–2449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2428-L2449) `allocate_serial_batch_qty`

**Tests cited** `TestStockReservationEntry.test_batch_delivery_is_counted_once_across_reservations_of_a_row`, `TestStockReservationEntry.test_batch_delivery_is_counted_once_across_qty_and_batch_reservations_of_a_row`, `TestStockReservationEntry.test_cancel_gives_back_the_qty_reservation_when_the_other_delivery_holds_the_batch`, `TestStockReservationEntry.test_cancel_of_a_delivery_with_two_lines_of_an_order_row`

---

<a id="e-stk-plan-292"></a>

### E-STK-PLAN-292 · Apply tracking changes

`state` · trigger `called-by:move_serial_batch_delivered_qty` · applies to Stock Reservation Entry · confidence high

Group child names by identical signed delta. In one database update per group add the delta to each stored delivered quantity.

**Conditions**

- Each distinct signed change with at least one row results in one write. An empty map causes no writes.

**Evidence** [stock_reservation_entry.py L2452–2462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2452-L2462) `add_serial_batch_delivered_qty`

**Tests cited** `TestStockReservationEntry.test_batch_delivery_is_counted_once_across_reservations_of_a_row`, `TestStockReservationEntry.test_cancel_of_deliveries_of_two_batches_gives_back_each_reservation`

---

<a id="e-stk-plan-293"></a>

### E-STK-PLAN-293 · Sales component routing

`integration` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry, Sales Order · confidence high

The internal order method separates references missing from Sales Order Item as packed details. Move requested amount to quantity, set origin type and prefer packed warehouse only for manual selection. Wrap any picked bundle as a list. Process ordinary details unless explicitly empty, then explicit packed rows or checked packed rows when no ordinary selection. Use the generic builder with packed table and quantity overrides, notifying only for requested success without prior ordinary success.

**Conditions**

- Move requested amount to quantity, set origin type and prefer packed warehouse only for manual selection.
- Process ordinary details unless explicitly empty, then explicit packed rows or checked packed rows when no ordinary selection.
- Use the generic builder with packed table and quantity overrides, notifying only for requested success without prior ordinary success.

**Steps**

1. Move requested amount to quantity, set origin type and prefer packed warehouse only for manual selection.
2. Wrap any picked bundle as a list.
3. Process ordinary details unless explicitly empty, then explicit packed rows or checked packed rows when no ordinary selection.
4. Use the generic builder with packed table and quantity overrides, notifying only for requested success without prior ordinary success.

**Evidence** [stock_reservation_entry.py L1488–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1488-L1495) `StockReservation.make_stock_reservation_entries`; [sales_order.py L1010–1070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1010-L1070) `<module>`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_from_pick_list_for_product_bundle`, `TestStockReservationEntry.test_bundle_component_picked_from_two_warehouses_is_reserved`, `TestStockReservationEntry.test_bundle_component_is_reserved_in_its_packed_row_warehouse`

---

<a id="e-stk-plan-294"></a>

### E-STK-PLAN-294 · Request form queries

`defaulting` · trigger `client` · applies to Material Request · confidence high

Initially scope items by company. On load use company stock items adding customer for customer provision or manufacturing eligibility for manufacture. Purchase replaces filters with purchase eligibility and subcontracting replaces them with stock and subcontract flags. Limit all warehouse selectors to company leaves, BOM to row item and price lists to enabled buying lists. Configure dimensions and multiple item entry and refresh dimensions and letterhead on company change. Color covered rows green and others orange.

**Conditions**

- On load use company stock items adding customer for customer provision or manufacturing eligibility for manufacture.
- Configure dimensions and multiple item entry and refresh dimensions and letterhead on company change.

**Steps**

1. On load use company stock items adding customer for customer provision or manufacturing eligibility for manufacture.
2. Purchase replaces filters with purchase eligibility and subcontracting replaces them with stock and subcontract flags.
3. Limit all warehouse selectors to company leaves, BOM to row item and price lists to enabled buying lists.
4. Configure dimensions and multiple item entry and refresh dimensions and letterhead on company change.
5. Color covered rows green and others orange.

**Evidence** [material_request.js L9–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L9-L58) `<module>`; [material_request.js L68–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L68-L103) `<module>`; [material_request.js L130–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L130-L143) `<module>`; [material_request.js L798–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L798-L817) `<module>`

---

<a id="e-stk-plan-295"></a>

### E-STK-PLAN-295 · Asynchronous price default

`defaulting` · trigger `client` · applies to Material Request · confidence high

When blank on load and a default exists, check read permission on that price list. Set only if permission succeeds, the same document is still open and selection remains blank.

**Conditions**

- When blank on load and a default exists, check read permission on that price list.
- Set only if permission succeeds, the same document is still open and selection remains blank.

**Evidence** [material_request.js L103–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L103-L128) `<module>`

---

<a id="e-stk-plan-296"></a>

### E-STK-PLAN-296 · Date propagation

`defaulting` · trigger `client` · applies to Material Request · confidence high

A nonempty header date change overwrites every row. Load, validation and rendering request date propagation when header date exists. New rows use header or first row. A row date change uses the row as source without header, otherwise the header. Refresh and transaction date change constrain past schedules and transaction date change clears header date.

**Conditions**

- Load, validation and rendering request date propagation when header date exists.
- A row date change uses the row as source without header, otherwise the header.

**Steps**

1. Load, validation and rendering request date propagation when header date exists.
2. New rows use header or first row.
3. A row date change uses the row as source without header, otherwise the header.
4. Refresh and transaction date change constrain past schedules and transaction date change clears header date.

**Evidence** [material_request.js L60–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L60-L74) `<module>`; [material_request.js L139–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L139-L157) `<module>`; [material_request.js L758–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L758-L767) `<module>`; [material_request.js L794–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L794-L796) `<module>`; [material_request.js L819–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L819-L854) `<module>`

---

<a id="e-stk-plan-297"></a>

### E-STK-PLAN-297 · Warehouse labels and defaults

`defaulting` · trigger `client` · applies to Material Request · confidence high

Require customer only for Customer Provided. For transfers propagate nonempty source default to all rows and label regular warehouse as target. Clear header source on other types, labelling warehouse as source for issue and generic otherwise.

**Conditions**

- Require customer only for Customer Provided.
- For transfers propagate nonempty source default to all rows and label regular warehouse as target.
- Clear header source on other types, labelling warehouse as source for issue and generic otherwise.

**Steps**

1. For transfers propagate nonempty source default to all rows and label regular warehouse as target.
2. Clear header source on other types, labelling warehouse as source for issue and generic otherwise.

**Evidence** [material_request.js L151–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L151-L157) `<module>`; [material_request.js L698–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L698-L721) `<module>`

---

<a id="e-stk-plan-298"></a>

### E-STK-PLAN-298 · Available request actions

`state` · trigger `client` · applies to Material Request · confidence high

Drafts offer BOM and sales order imports. Submitted stopped requests offer reopening with Submitted candidate. Other submitted requests allow stopping when either receipt or order percentage is below 100 at default float precision. Below full ordered progress offer transfer and transit plus picks if any stock exceeds picked, issue movement for issue, receipt for customer provision, purchase order and both quotations for purchases, work orders for manufacture or subcontract purchase order for subcontracting. Reload successful status changes.

**Conditions**

- Other submitted requests allow stopping when either receipt or order percentage is below 100 at default float precision.
- Below full ordered progress offer transfer and transit plus picks if any stock exceeds picked, issue movement for issue, receipt for customer provision, purchase order and both quotations for purchases, work orders for manufacture or subcontract purchase order for subcontracting.

**Steps**

1. Submitted stopped requests offer reopening with Submitted candidate.
2. Other submitted requests allow stopping when either receipt or order percentage is below 100 at default float precision.
3. Below full ordered progress offer transfer and transit plus picks if any stock exceeds picked, issue movement for issue, receipt for customer provision, purchase order and both quotations for purchases, work orders for manufacture or subcontract purchase order for subcontracting.
4. Reload successful status changes.

**Evidence** [material_request.js L159–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L159-L254) `<module>`; [material_request.js L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L257-L280) `<module>`

---

<a id="e-stk-plan-299"></a>

### E-STK-PLAN-299 · Sales order import

`integration` · trigger `client` · applies to Material Request · confidence high

Offer submitted company orders below 99.99 percent delivered except Closed and On Hold. Seed customer when available and expose delivery date filtering before mapping.

**Conditions**

- Offer submitted company orders below 99.99 percent delivered except Closed and On Hold.
- Seed customer when available and expose delivery date filtering before mapping.

**Evidence** [material_request.js L282–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L282-L298) `<module>`

---

<a id="e-stk-plan-300"></a>

### E-STK-PLAN-300 · Request item response

`defaulting` · trigger `client` · applies to Material Request · confidence high

Changing code clears rate and unit, propagates schedule and requests warehouse overwrite. Quantity, warehouse, source or factor refresh without overwrite, warning below minimum quantity. Skip uncoded rows. Send document and company context, warehouses, buying list, default currency, both exchange factors at unity, quantity or one, stock, type, rate, unit, factor and project. On success fill falsy fields and replace stock figures, minimum, name, units and factor, also description and manufacturer fields in overwrite mode. If list rate still differs reset rate then apply returned list rate.

**Conditions**

- Quantity, warehouse, source or factor refresh without overwrite, warning below minimum quantity.
- Skip uncoded rows.
- On success fill falsy fields and replace stock figures, minimum, name, units and factor, also description and manufacturer fields in overwrite mode.
- If list rate still differs reset rate then apply returned list rate.

**Steps**

1. Quantity, warehouse, source or factor refresh without overwrite, warning below minimum quantity.
2. Skip uncoded rows.
3. Send document and company context, warehouses, buying list, default currency, both exchange factors at unity, quantity or one, stock, type, rate, unit, factor and project.
4. On success fill falsy fields and replace stock figures, minimum, name, units and factor, also description and manufacturer fields in overwrite mode.
5. If list rate still differs reset rate then apply returned list rate.

**Edge cases**

- Skip uncoded rows.
- If list rate still differs reset rate then apply returned list rate.

**Evidence** [material_request.js L300–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L300-L363) `<module>`; [material_request.js L724–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L724-L756) `<module>`; [material_request.js L769–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L769-L772) `<module>`

---

<a id="e-stk-plan-301"></a>

### E-STK-PLAN-301 · BOM import

`integration` · trigger `client` · applies to Material Request · confidence high

Require active submitted BOM, company warehouse and quantity default one with explosion initially enabled. On success remove empty first row then append returned identity, description, quantity and project, selected warehouse, both units set to stock unit and factor one.

**Conditions**

- Require active submitted BOM, company warehouse and quantity default one with explosion initially enabled.
- On success remove empty first row then append returned identity, description, quantity and project, selected warehouse, both units set to stock unit and factor one.

**Refused when**

- Missing company prevents lookup.
- No returned materials reports no stock items.

**Evidence** [material_request.js L365–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L365-L432) `<module>`

---

<a id="e-stk-plan-302"></a>

### E-STK-PLAN-302 · Supplier choice

`defaulting` · trigger `client` · applies to Material Request · confidence high

Fetch default suppliers for selected request children. Count missing supplier as one distinct choice. With at most one choice map directly using first supplier or null and link triggers. Otherwise preselect all rows at pending units, disallow row additions and deletions, require quantity and supplier and allow one nonblank supplier to overwrite all. Filter out disabled suppliers and those marked `prevent_pos`.

**Conditions**

- Fetch default suppliers for selected request children.
- Otherwise preselect all rows at pending units, disallow row additions and deletions, require quantity and supplier and allow one nonblank supplier to overwrite all.

**Steps**

1. Count missing supplier as one distinct choice.
2. With at most one choice map directly using first supplier or null and link triggers.
3. Otherwise preselect all rows at pending units, disallow row additions and deletions, require quantity and supplier and allow one nonblank supplier to overwrite all.
4. Filter out disabled suppliers and those marked `prevent_pos`.

**Edge cases**

- Otherwise preselect all rows at pending units, disallow row additions and deletions, require quantity and supplier and allow one nonblank supplier to overwrite all.

**Evidence** [material_request.js L434–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L434-L498) `<module>`; [material_request.js L499–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L499-L555) `<module>`

---

<a id="e-stk-plan-303"></a>

### E-STK-PLAN-303 · Supplier split submission

`validation` · trigger `client` · applies to Material Request · confidence high

Send only checked rows after local validation. On success close selection and navigate directly only for one returned order.

**Conditions**

- Send only checked rows after local validation.
- On success close selection and navigate directly only for one returned order.

**Refused when**

- Empty selection requires an item.
- First missing supplier prompts assignment.
- First nonpositive or excessive quantity reports pending amount and unit.

**Evidence** [material_request.js L558–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L558-L611) `<module>`

---

<a id="e-stk-plan-304"></a>

### E-STK-PLAN-304 · Mapping controls

`integration` · trigger `client` · applies to Material Request · confidence high

Open quotation request with link triggers and supplier quotation, movement and pick mappings normally. Transit requires a company leaf warehouse of Transit type and opens the returned movement. Work order creation passes request and company and reloads for nonempty results.

**Conditions**

- Transit requires a company leaf warehouse of Transit type and opens the returned movement.
- Work order creation passes request and company and reloads for nonempty results.

**Steps**

1. Transit requires a company leaf warehouse of Transit type and opens the returned movement.
2. Work order creation passes request and company and reloads for nonempty results.

**Evidence** [material_request.js L613–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L613-L696) `<module>`

---

<a id="e-stk-plan-305"></a>

### E-STK-PLAN-305 · Live amounts

`calculation` · trigger `client` · applies to Material Request · confidence high

On quantity or rate change write the product of numeric inputs without explicit precision. Terms template changes fetch terms. The specialized controller bypasses ordinary item handling, party checks and tax calculation.

**Conditions**

- On quantity or rate change write the product of numeric inputs without explicit precision.

**Steps**

1. Terms template changes fetch terms.
2. The specialized controller bypasses ordinary item handling, party checks and tax calculation.

**Formula**

amount equals qty times rate.

**Evidence** [material_request.js L743–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L743-L748) `<module>`; [material_request.js L775–792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L775-L792) `<module>`; [material_request.js L833–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L833-L838) `<module>`

---

<a id="e-stk-plan-306"></a>

### E-STK-PLAN-306 · Request indicators

`state` · trigger `client` · applies to Material Request · confidence high

Stopped is red first. Noncancelled transfer progress overrides other indicators with orange Not Started, yellow In Transit or green Completed only for Transferred, otherwise yellow partial receipt on completed transit. Then Received is green. Submitted orders at default precision show orange Pending at zero, yellow partial receipt below 100 for transfer or customer provision and yellow partial order for others. At 100 preserve yellow partial statuses else show green Ordered for purchase, manufacture and subcontracting, Transferred for transfer, Issued for issue or Received for customer provision.

**Conditions**

- Noncancelled transfer progress overrides other indicators with orange Not Started, yellow In Transit or green Completed only for Transferred, otherwise yellow partial receipt on completed transit.
- Submitted orders at default precision show orange Pending at zero, yellow partial receipt below 100 for transfer or customer provision and yellow partial order for others.
- At 100 preserve yellow partial statuses else show green Ordered for purchase, manufacture and subcontracting, Transferred for transfer, Issued for issue or Received for customer provision.

**Steps**

1. Noncancelled transfer progress overrides other indicators with orange Not Started, yellow In Transit or green Completed only for Transferred, otherwise yellow partial receipt on completed transit.
2. Then Received is green.
3. Submitted orders at default precision show orange Pending at zero, yellow partial receipt below 100 for transfer or customer provision and yellow partial order for others.
4. At 100 preserve yellow partial statuses else show green Ordered for purchase, manufacture and subcontracting, Transferred for transfer, Issued for issue or Received for customer provision.

**Evidence** [material_request_list.js L1–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request_list.js#L1-L58) `<module>`

---

<a id="e-stk-plan-307"></a>

### E-STK-PLAN-307 · Picking selectors

`defaulting` · trigger `client` · applies to Pick List · confidence high

Reload 500 milliseconds after save and omit bundles during bulk cancellation. Mark zero stock red and other rows green. Limit parent and row warehouses to company excluding rejected warehouses unless allowed. Query pending company work orders, requests of matching purpose, stock items and item batches at row warehouse. Restrict bundles to item and voucher type, uncancelled with blank or own reference. Seed new bundles with item, warehouse and voucher type.

**Conditions**

- Reload 500 milliseconds after save and omit bundles during bulk cancellation.
- Limit parent and row warehouses to company excluding rejected warehouses unless allowed.

**Steps**

1. Mark zero stock red and other rows green.
2. Limit parent and row warehouses to company excluding rejected warehouses unless allowed.
3. Query pending company work orders, requests of matching purpose, stock items and item batches at row warehouse.
4. Restrict bundles to item and voucher type, uncancelled with blank or own reference.
5. Seed new bundles with item, warehouse and voucher type.

**Evidence** [pick_list.js L4–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L4-L86) `<module>`; [pick_list.js L186–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L186-L196) `<module>`

---

<a id="e-stk-plan-308"></a>

### E-STK-PLAN-308 · Pick actions

`state` · trigger `client` · applies to Pick List · confidence high

Make warehouse editable only for manual mode. Location lookup warns on empty table, otherwise refreshes locations without saving for lookup or saving for stock refresh. Submitted incomplete lists offer refresh and either Delivery Note and Sales Invoice for Delivery or Stock Entry otherwise. Synchronize returned movement and open it.

**Conditions**

- Make warehouse editable only for manual mode.
- Location lookup warns on empty table, otherwise refreshes locations without saving for lookup or saving for stock refresh.
- Submitted incomplete lists offer refresh and either Delivery Note and Sales Invoice for Delivery or Stock Entry otherwise.

**Steps**

1. Location lookup warns on empty table, otherwise refreshes locations without saving for lookup or saving for stock refresh.
2. Submitted incomplete lists offer refresh and either Delivery Note and Sales Invoice for Delivery or Stock Entry otherwise.
3. Synchronize returned movement and open it.

**Evidence** [pick_list.js L87–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L87-L154) `<module>`; [pick_list.js L253–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L253-L265) `<module>`

---

<a id="e-stk-plan-309"></a>

### E-STK-PLAN-309 · Pick reservation controls

`state` · trigger `client` · applies to Pick List · confidence high

On submitted Open Delivery show reserve for positive unreserved flag and confirmed release plus report for reserved flag. Send notifications, reset corresponding loaded flag and reload after action. Open Reserved Stock filtered by company, sales voucher type and pick origin type and name from list creation through latest location modification.

**Conditions**

- On submitted Open Delivery show reserve for positive unreserved flag and confirmed release plus report for reserved flag.
- Send notifications, reset corresponding loaded flag and reload after action.

**Steps**

1. Send notifications, reset corresponding loaded flag and reload after action.
2. Open Reserved Stock filtered by company, sales voucher type and pick origin type and name from list creation through latest location modification.

**Evidence** [pick_list.js L155–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L155-L184) `<module>`; [pick_list.js L303–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L303-L348) `<module>`

---

<a id="e-stk-plan-310"></a>

### E-STK-PLAN-310 · Demand imports

`calculation` · trigger `client` · applies to Pick List · confidence high

Work order selection prompts for finished quantity defaulting to planned less already transferred for manufacture. Write answer before checking maximum, otherwise clear locations and map work order. Request selection maps directly. Purpose changes clear locations and rebuild import controls.

**Conditions**

- Work order selection prompts for finished quantity defaulting to planned less already transferred for manufacture.
- Write answer before checking maximum, otherwise clear locations and map work order.

**Steps**

1. Write answer before checking maximum, otherwise clear locations and map work order.
2. Request selection maps directly.
3. Purpose changes clear locations and rebuild import controls.

**Refused when**

- An above-maximum response warns and stops mapping.

**Formula**

Maximum equals qty less `material_transferred_for_manufacturing`.

**Evidence** [pick_list.js L197–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L197-L239) `<module>`

---

<a id="e-stk-plan-311"></a>

### E-STK-PLAN-311 · Duplicate draft warning

`validation` · trigger `client` · applies to Pick List · confidence high

Before mapping invoice or delivery note look up existing drafts. Continue on lookup error or empty results, otherwise show linked drafts with count-sensitive confirmation and stop if declined.

**Conditions**

- Before mapping invoice or delivery note look up existing drafts.
- Continue on lookup error or empty results, otherwise show linked drafts with count-sensitive confirmation and stop if declined.

**Evidence** [pick_list.js L240–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L240-L252) `<module>`; [pick_list.js L351–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L351-L386) `<module>`

---

<a id="e-stk-plan-312"></a>

### E-STK-PLAN-312 · Order picker and scanner

`integration` · trigger `client` · applies to Pick List · confidence high

Only draft Delivery offers submitted orders with nonempty status and delivery below 100 for customer, seeding company, customer and transaction date search. Scanner fills `picked_qty` up to transaction quantity, distinguishes order, request and component references, honors quantity prompt and permits new rows only in manual mode. Serial field scanning is unsupported here.

**Conditions**

- Only draft Delivery offers submitted orders with nonempty status and delivery below 100 for customer, seeding company, customer and transaction date search.
- Scanner fills `picked_qty` up to transaction quantity, distinguishes order, request and component references, honors quantity prompt and permits new rows only in manual mode.

**Steps**

1. Scanner fills `picked_qty` up to transaction quantity, distinguishes order, request and component references, honors quantity prompt and permits new rows only in manual mode.
2. Serial field scanning is unsupported here.

**Edge cases**

- Only draft Delivery offers submitted orders with nonempty status and delivery below 100 for customer, seeding company, customer and transaction date search.

**Evidence** [pick_list.js L266–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L266-L302) `<module>`

---

<a id="e-stk-plan-313"></a>

### E-STK-PLAN-313 · Location refresh

`calculation` · trigger `client` · applies to Pick List · confidence high

Item selection loads both units from stock unit, unity factor, actual and company stock. Unit selection fetches factor and warehouse edits with item and warehouse refresh both stock amounts. Quantity or factor edits write stock without explicit rounding.

**Conditions**

- Quantity or factor edits write stock without explicit rounding.

**Steps**

1. Unit selection fetches factor and warehouse edits with item and warehouse refresh both stock amounts.
2. Quantity or factor edits write stock without explicit rounding.

**Formula**

`stock_qty` equals qty times `conversion_factor`.

**Evidence** [pick_list.js L388–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L388-L428) `<module>`; [pick_list.js L461–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L461-L474) `<module>`

---

<a id="e-stk-plan-314"></a>

### E-STK-PLAN-314 · Tracking selector

`defaulting` · trigger `client` · applies to Pick List · confidence high

Only tracked items launch selection with tracking flags and outward direction for positive quantity, inward otherwise. A returned bundle sets the link and disables legacy fields.

**Conditions**

- Only tracked items launch selection with tracking flags and outward direction for positive quantity, inward otherwise.

**Edge cases**

- Only tracked items launch selection with tracking flags and outward direction for positive quantity, inward otherwise.

**Formula**

Quantity equals absolute `total_qty` divided by factor or unity rounded at factor precision.

**Evidence** [pick_list.js L430–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L430-L458) `<module>`

---

<a id="e-stk-plan-315"></a>

### E-STK-PLAN-315 · Pick indicators

`state` · trigger `client` · applies to Pick List · confidence high

Filter on displayed status. Draft and Cancelled are red, Open and Partly Delivered orange, Partially Transferred yellow and Completed green.

**Conditions**

- Filter on displayed status.

**Evidence** [pick_list_list.js L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list_list.js#L4-L16) `<module>`

---

<a id="e-stk-plan-316"></a>

### E-STK-PLAN-316 · Count form setup

`defaulting` · trigger `client` · applies to Stock Reconciliation · confidence high

Ignore bundles and standard costs in bulk cancellation. Scan using stock unit, announcing suppressed existing quantities in scan mode. Fetch item name and filter to company stock items, batches by item and uncancelled bundles by item, voucher type and blank or own voucher. Configure company warehouse and dimension filters and apply header warehouse to rows.

**Steps**

1. Scan using stock unit, announcing suppressed existing quantities in scan mode.
2. Fetch item name and filter to company stock items, batches by item and uncancelled bundles by item, voucher type and blank or own voucher.
3. Configure company warehouse and dimension filters and apply header warehouse to rows.

**Evidence** [stock_reconciliation.js L7–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L7-L66) `<module>`; [stock_reconciliation.js L100–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L100-L116) `<module>`

---

<a id="e-stk-plan-317"></a>

### E-STK-PLAN-317 · Count editability

`defaulting` · trigger `client` · applies to Stock Reconciliation · confidence high

Lock purpose and rows for Adjustment Entry. Only ordinary or opening drafts offer warehouse fetch. New forms enable legacy fields on unbundled rows when user default is one. New draft rows follow that preference and inherit header warehouse when missing. Bundle selector uses inward direction.

**Conditions**

- Lock purpose and rows for Adjustment Entry.
- Only ordinary or opening drafts offer warehouse fetch.
- New forms enable legacy fields on unbundled rows when user default is one.
- New draft rows follow that preference and inherit header warehouse when missing.

**Steps**

1. Only ordinary or opening drafts offer warehouse fetch.
2. New forms enable legacy fields on unbundled rows when user default is one.
3. New draft rows follow that preference and inherit header warehouse when missing.
4. Bundle selector uses inward direction.

**Edge cases**

- Only ordinary or opening drafts offer warehouse fetch.

**Evidence** [stock_reconciliation.js L68–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L68-L98) `<module>`; [stock_reconciliation.js L355–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L355-L368) `<module>`

---

<a id="e-stk-plan-318"></a>

### E-STK-PLAN-318 · Replace count sheet

`integration` · trigger `client` · applies to Stock Reconciliation · confidence high

Prompt for company warehouse with optional item and empty-stock exclusion. Pass company and posting date and time. Keep table on error or empty response. Otherwise replace it, defaulting falsy quantities and rates to zero and using legacy mode for serial or batch text, else integer user default.

**Conditions**

- Prompt for company warehouse with optional item and empty-stock exclusion.
- Keep table on error or empty response.
- Otherwise replace it, defaulting falsy quantities and rates to zero and using legacy mode for serial or batch text, else integer user default.

**Steps**

1. Pass company and posting date and time.
2. Keep table on error or empty response.
3. Otherwise replace it, defaulting falsy quantities and rates to zero and using legacy mode for serial or batch text, else integer user default.

**Edge cases**

- Otherwise replace it, defaulting falsy quantities and rates to zero and using legacy mode for serial or batch text, else integer user default.

**Evidence** [stock_reconciliation.js L118–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L118-L184) `<module>`

---

<a id="e-stk-plan-319"></a>

### E-STK-PLAN-319 · Timed book refresh

`defaulting` · trigger `client` · applies to Stock Reconciliation · confidence high

Date or time edits refresh every coded row with warehouse, retaining counted quantity and valuation independently when different from current at corresponding precision. Warehouse and item edits clear explicit batch outside scan mode then refresh without retention. Selecting a batch enables legacy mode and clears bundle before refreshing. Always replace book values, current serials and legacy preference. Suppress quantity overwrite while scanning and copy serials to counted only for ordinary reconciliation outside scanning when quantity is not retained.

**Conditions**

- Date or time edits refresh every coded row with warehouse, retaining counted quantity and valuation independently when different from current at corresponding precision.
- Warehouse and item edits clear explicit batch outside scan mode then refresh without retention.
- Selecting a batch enables legacy mode and clears bundle before refreshing.
- Suppress quantity overwrite while scanning and copy serials to counted only for ordinary reconciliation outside scanning when quantity is not retained.

**Steps**

1. Warehouse and item edits clear explicit batch outside scan mode then refresh without retention.
2. Selecting a batch enables legacy mode and clears bundle before refreshing.
3. Always replace book values, current serials and legacy preference.
4. Suppress quantity overwrite while scanning and copy serials to counted only for ordinary reconciliation outside scanning when quantity is not retained.

**Evidence** [stock_reconciliation.js L186–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L186-L251) `<module>`; [stock_reconciliation.js L298–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L298-L326) `<module>`

---

<a id="e-stk-plan-320"></a>

### E-STK-PLAN-320 · Live count differences

`calculation` · trigger `client` · applies to Stock Reconciliation · confidence high

On quantity, rate or balance refresh substitute current values only for nullish inputs. Round both products separately at respective amount precisions, their difference at amount difference precision and quantity change at quantity precision. Clear legacy serial text on falsy quantity. Nonempty serial text enables legacy mode, clears bundle and sets quantity to line count after outer trimming.

**Conditions**

- On quantity, rate or balance refresh substitute current values only for nullish inputs.
- Clear legacy serial text on falsy quantity.
- Nonempty serial text enables legacy mode, clears bundle and sets quantity to line count after outer trimming.

**Steps**

1. Round both products separately at respective amount precisions, their difference at amount difference precision and quantity change at quantity precision.
2. Clear legacy serial text on falsy quantity.
3. Nonempty serial text enables legacy mode, clears bundle and sets quantity to line count after outer trimming.

**Formula**

`amount_difference` equals rounded amount less rounded `current_amount` with final rounding.

**Evidence** [stock_reconciliation.js L253–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L253-L269) `<module>`; [stock_reconciliation.js L328–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L328-L353) `<module>`

---

<a id="e-stk-plan-321"></a>

### E-STK-PLAN-321 · Accounting controls

`defaulting` · trigger `client` · applies to Stock Reconciliation · confidence high

Show difference account and cost center only for perpetual companies and filter both to company leaf records. Fetch company cost center on perpetual setup. For perpetual company request difference account on missing initial value or purpose change and set on success. For submitted or cancelled documents offer stock ledger and tracking views and general ledger only for perpetual accounting.

**Conditions**

- Show difference account and cost center only for perpetual companies and filter both to company leaf records.
- Fetch company cost center on perpetual setup.
- For perpetual company request difference account on missing initial value or purpose change and set on success.
- For submitted or cancelled documents offer stock ledger and tracking views and general ledger only for perpetual accounting.

**Steps**

1. Fetch company cost center on perpetual setup.
2. For perpetual company request difference account on missing initial value or purpose change and set on success.
3. For submitted or cancelled documents offer stock ledger and tracking views and general ledger only for perpetual accounting.

**Evidence** [stock_reconciliation.js L56–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L56-L66) `<module>`; [stock_reconciliation.js L270–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L270-L294) `<module>`; [stock_reconciliation.js L371–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L371-L411) `<module>`

---

<a id="e-stk-plan-322"></a>

### E-STK-PLAN-322 · Reservation dialogue fields

`defaulting` · trigger `client` · applies to Work Order, Production Plan, Sales Order, Stock Reservation Entry · confidence high

Default to items and normalized child link restricted to checked parent rows. Require link, read-only item, company leaf warehouse and quantity without adding or deleting rows. Sales uses stock quantity and delivery, work orders requirement and transfer, production plans requirement and delivery with production item and finished warehouse for subassemblies and BOM requirement otherwise. The child change handler resolves code by sales detail from items.

**Conditions**

- Require link, read-only item, company leaf warehouse and quantity without adding or deleting rows.
- Sales uses stock quantity and delivery, work orders requirement and transfer, production plans requirement and delivery with production item and finished warehouse for subassemblies and BOM requirement otherwise.

**Steps**

1. Require link, read-only item, company leaf warehouse and quantity without adding or deleting rows.
2. Sales uses stock quantity and delivery, work orders requirement and transfer, production plans requirement and delivery with production item and finished warehouse for subassemblies and BOM requirement otherwise.
3. The child change handler resolves code by sales detail from items.

**Evidence** [stock_reservation.js L4–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L4-L60) `<module>`; [stock_reservation.js L62–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L62-L146) `<module>`

---

<a id="e-stk-plan-323"></a>

### E-STK-PLAN-323 · Preselect outstanding amounts

`calculation` · trigger `client` · applies to Work Order, Production Plan, Sales Order, Stock Reservation Entry · confidence high

Render only with `reserve_stock`. For sales and plans subtract truthy reserved quantity or otherwise dispatched units times factor or unity from requirement. For work orders subtract subcontracted quantity and greater of reserved plus consumed or transferred, rounding to required precision. Precheck only positive amounts using configured item and warehouse fields with ordinary fields then source warehouse as fallback.

**Conditions**

- Render only with `reserve_stock`.
- For sales and plans subtract truthy reserved quantity or otherwise dispatched units times factor or unity from requirement.
- For work orders subtract subcontracted quantity and greater of reserved plus consumed or transferred, rounding to required precision.
- Precheck only positive amounts using configured item and warehouse fields with ordinary fields then source warehouse as fallback.

**Steps**

1. For sales and plans subtract truthy reserved quantity or otherwise dispatched units times factor or unity from requirement.
2. For work orders subtract subcontracted quantity and greater of reserved plus consumed or transferred, rounding to required precision.
3. Precheck only positive amounts using configured item and warehouse fields with ordinary fields then source warehouse as fallback.

**Formula**

Work remainder equals `required_qty` less `subcontracted_qty` less maximum of `stock_reserved_qty` plus `consumed_qty` and `transferred_qty`.

**Evidence** [stock_reservation.js L148–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L148-L199) `<module>`

---

<a id="e-stk-plan-324"></a>

### E-STK-PLAN-324 · Submit selected reservations

`integration` · trigger `client` · applies to Work Order, Production Plan, Sales Order, Stock Reservation Entry · confidence medium

Warn without selected rows. Otherwise send document, selected children and table name with transfer false and notification true to configured method. Close dialogue and on response clear unreserved flag and reload. Work Order and Production Plan use manufacturing methods. The sales branch assigns the field name `delivered_qty` as the method.

**Conditions**

- Warn without selected rows.
- Otherwise send document, selected children and table name with transfer false and notification true to configured method.
- Close dialogue and on response clear unreserved flag and reload.
- Work Order and Production Plan use manufacturing methods. The sales branch assigns the field name `delivered_qty` as the method.

**Steps**

1. Otherwise send document, selected children and table name with transfer false and notification true to configured method.
2. Close dialogue and on response clear unreserved flag and reload.
3. Work Order and Production Plan use manufacturing methods. The sales branch assigns the field name `delivered_qty` as the method.

**Edge cases**

- Otherwise send document, selected children and table name with transfer false and notification true to configured method.

**Open questions**

- Do any custom clients rely on the Sales Order dialogue branch? The in-tree calls identified in [E-STK-PLAN-405](/kb/rules/e-stk-plan-4/#e-stk-plan-405) and [E-STK-PLAN-406](/kb/rules/e-stk-plan-4/#e-stk-plan-406) use manufacturing documents.

**Evidence** [stock_reservation.js L45–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L45-L58) `<module>`; [stock_reservation.js L201–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L201-L227) `<module>`

---

<a id="e-stk-plan-325"></a>

### E-STK-PLAN-325 · Select releases

`calculation` · trigger `client` · applies to Work Order, Production Plan, Sales Order, Stock Reservation Entry · confidence high

Fetch voucher reservations and retain only positive net balances. Warn if none. Present fixed rows with read-only reservation, item, warehouse and net quantity. Require selection before sending names and document to plan cancellation for Production Plan or work order cancellation otherwise. Hide dialogue and clear reserved flag and reload on callback.

**Conditions**

- Fetch voucher reservations and retain only positive net balances.
- Warn if none.
- Present fixed rows with read-only reservation, item, warehouse and net quantity.
- Require selection before sending names and document to plan cancellation for Production Plan or work order cancellation otherwise.
- Hide dialogue and clear reserved flag and reload on callback.

**Steps**

1. Warn if none.
2. Present fixed rows with read-only reservation, item, warehouse and net quantity.
3. Require selection before sending names and document to plan cancellation for Production Plan or work order cancellation otherwise.
4. Hide dialogue and clear reserved flag and reload on callback.

**Formula**

Net equals `reserved_qty` minus `delivered_qty` minus `transferred_qty` minus `consumed_qty`.

**Evidence** [stock_reservation.js L229–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L229-L314) `<module>`; [stock_reservation.js L316–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L316-L365) `<module>`

---

<a id="e-stk-plan-326"></a>

### E-STK-PLAN-326 · Reservation history route

`report` · trigger `client` · applies to Work Order, Production Plan, Sales Order, Stock Reservation Entry · confidence high

Open Reserved Stock filtered by company and voucher type and name. Start on transaction date or creation and end at latest modification date among supplied child table or default items.

**Conditions**

- Start on transaction date or creation and end at latest modification date among supplied child table or default items.

**Evidence** [stock_reservation.js L367–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L367-L387) `<module>`

---

<a id="e-stk-plan-327"></a>

### E-STK-PLAN-327 · Reservation lookups

`defaulting` · trigger `client` · applies to Stock Reservation Entry · confidence high

Restrict header warehouse to company leaves. Copy nonempty parent warehouse to new and existing tracking rows on addition or change and lock child warehouse. Offer active item serials in row warehouse excluding all selected names. Offer enabled positive-stock item batches, excluding selected batches only without serial tracking.

**Conditions**

- Copy nonempty parent warehouse to new and existing tracking rows on addition or change and lock child warehouse.
- Offer enabled positive-stock item batches, excluding selected batches only without serial tracking.

**Steps**

1. Copy nonempty parent warehouse to new and existing tracking rows on addition or change and lock child warehouse.
2. Offer active item serials in row warehouse excluding all selected names.
3. Offer enabled positive-stock item batches, excluding selected batches only without serial tracking.

**Evidence** [stock_reservation_entry.js L4–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.js#L4-L71) `<module>`; [stock_reservation_entry.js L123–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.js#L123-L134) `<module>`

---

<a id="e-stk-plan-328"></a>

### E-STK-PLAN-328 · Tracking editability

`state` · trigger `client` · applies to Stock Reservation Entry · confidence high

On refresh or tracking flag changes force serialized children to one and lock quantities. Allow serial and batch columns only for corresponding flags. Disable submitted table changes for pick origins or positive combined delivered, consumed and transferred amount rounded at reservation precision. Hide incoming and outgoing rates, value difference, outward flag and stock queue and hide cancelled primary action.

**Conditions**

- On refresh or tracking flag changes force serialized children to one and lock quantities.
- Allow serial and batch columns only for corresponding flags.
- Disable submitted table changes for pick origins or positive combined delivered, consumed and transferred amount rounded at reservation precision.

**Steps**

1. Allow serial and batch columns only for corresponding flags.
2. Disable submitted table changes for pick origins or positive combined delivered, consumed and transferred amount rounded at reservation precision.
3. Hide incoming and outgoing rates, value difference, outward flag and stock queue and hide cancelled primary action.

**Evidence** [stock_reservation_entry.js L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.js#L4-L20) `<module>`; [stock_reservation_entry.js L73–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.js#L73-L125) `<module>`

---

<a id="e-stk-plan-329"></a>

### E-STK-PLAN-329 · Reservation indicators

`state` · trigger `client` · applies to Stock Reservation Entry · confidence high

Exclude Cancelled by default. Use red for Draft and Cancelled, orange for Partially Reserved, blue for Reserved, purple for Partially Delivered and green for Delivered. Other statuses lack a color mapping.

**Conditions**

- Use red for Draft and Cancelled, orange for Partially Reserved, blue for Reserved, purple for Partially Delivered and green for Delivered.

**Steps**

1. Use red for Draft and Cancelled, orange for Partially Reserved, blue for Reserved, purple for Partially Delivered and green for Delivered.
2. Other statuses lack a color mapping.

**Evidence** [stock_reservation_entry_list.js L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry_list.js#L4-L22) `<module>`

---

<a id="e-stk-plan-330"></a>

### E-STK-PLAN-330 · Request navigation

`integration` · trigger `client` · applies to Material Request · confidence high

Use `material_request` for related transactions. Within items link Sales Order, Project and Cost Center directly. Group purchasing and sales references, stock movements, receipts and picks, work orders, internal sales and accounting dimensions.

**Conditions**

- Use `material_request` for related transactions.

**Steps**

1. Within items link Sales Order, Project and Cost Center directly.
2. Group purchasing and sales references, stock movements, receipts and picks, work orders, internal sales and accounting dimensions.

**Evidence** [material_request_dashboard.py L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request_dashboard.py#L4-L22) `get_data`

---

<a id="e-stk-plan-331"></a>

### E-STK-PLAN-331 · Pick navigation

`integration` · trigger `client` · applies to Pick List · confidence high

Use `pick_list` for related transactions except reservations use `from_voucher_no` and delivery notes and invoices use `against_pick_list`. Sales Order links come from locations. Offer sales, manufacturing movement and reservation navigation.

**Conditions**

- Use `pick_list` for related transactions except reservations use `from_voucher_no` and delivery notes and invoices use `against_pick_list`.

**Steps**

1. Sales Order links come from locations.
2. Offer sales, manufacturing movement and reservation navigation.

**Evidence** [pick_list_dashboard.py L4–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list_dashboard.py#L4-L29) `get_data`

---

<a id="e-stk-plan-332"></a>

### E-STK-PLAN-332 · Demand index

`data-model` · trigger `on_doctype_update` · applies to Material Request Item · confidence high

Add an item then warehouse composite index on request details when the child schema changes.

**Conditions**

- Add an item then warehouse composite index on request details when the child schema changes.

**Evidence** [material_request_item.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.py#L69-L70) `on_doctype_update`

---

<a id="e-stk-plan-333"></a>

### E-STK-PLAN-333 · Material Request identity

`naming` · trigger `called-by:DocType` · applies to Material Request · confidence high

Material Request is a submittable document. Use the required set-once naming series MAT-MR-.YYYY.-.

**Evidence** [material_request.py L45–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L45-L100) `<module>`; [material_request.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L1-L10) `<module>`; [material_request.json L380–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L380-L391) `<module>`; [material_request.json L59–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L59-L71) `<module>`

---

<a id="e-stk-plan-334"></a>

### E-STK-PLAN-334 · Material Request rights

`permission` · trigger `called-by:DocType` · applies to Material Request · confidence high

For Material Request, Purchase Manager has amend, cancel, create, delete, email, export, import, print, read, report, share, submit, and write permissions. For Material Request, Stock Manager, Stock User, and Purchase User have amend, cancel, create, delete, email, print, read, report, share, submit, and write permissions. For Material Request, Manufacturing Manager has read and report permissions. For Material Request, Delivery Manager, Delivery User, and Maintenance User have permission to select records.

**Evidence** [material_request.py L45–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L45-L100) `<module>`; [material_request.json L391–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L391-L476) `<module>`

---

<a id="e-stk-plan-335"></a>

### E-STK-PLAN-335 · Material Request fields from `naming_series`

`data-model` · trigger `called-by:DocType` · applies to Material Request · confidence high

The Material Request schema sets these field properties. Define `naming_series` as Select, choices MAT-MR-.YYYY.-, required, excluded on copy, set once. Define `title` as Data, hidden, allowed after submission, excluded on copy. Define `material_request_type` as Select, choices Purchase, Material Transfer, Material Issue, Manufacture, Subcontracting, Customer Provided, required. Define `customer` as Link, references Customer, visible when the request is customer provided. Define `schedule_date` as Date, allowed after submission. Define `company` as Link, references Company, required, remembers last choice. Define `amended_from` as Link, references Material Request, read only, excluded on copy, ignores user permissions. Define `scan_barcode` as Data, references Barcode. Define `items` as Table, references Material Request Item, required, bulk editable.

**Conditions**

- Define `customer` as Link, references Customer, visible when the request is customer provided.

**Evidence** [material_request.py L45–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L45-L100) `<module>`; [material_request.json L54–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L54-L159) `<module>`

---

<a id="e-stk-plan-336"></a>

### E-STK-PLAN-336 · Material Request fields from `transaction_date`

`data-model` · trigger `called-by:DocType` · applies to Material Request · confidence high

The Material Request schema sets these field properties. Define `transaction_date` as Date, required, excluded on copy, default Today. Define `status` as Select, choices blank, Draft, Submitted, Stopped, Cancelled, Pending, Partially Ordered, Partially Received, Ordered, Issued, Transferred, Received, read only, excluded on copy. Define `per_ordered` as Percent, read only, excluded on copy, visible when the ordered percentage is positive. Define `per_received` as Percent, read only, excluded on copy, visible when the received percentage is positive. Define `letter_head` as Link, references Letter Head, allowed after submission. Define `select_print_heading` as Link, references Print Heading, allowed after submission. Define `terms_section_break` as Section Break, references fa fa-legal, collapse depends on terms. Define `tc_name` as Link, references Terms and Conditions. Define `terms` as Text Editor.

**Conditions**

- Define `per_ordered` as Percent, read only, excluded on copy, visible when the ordered percentage is positive.
- Define `per_received` as Percent, read only, excluded on copy, visible when the received percentage is positive.

**Evidence** [material_request.py L45–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L45-L100) `<module>`; [material_request.json L160–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L160-L264) `<module>`

---

<a id="e-stk-plan-337"></a>

### E-STK-PLAN-337 · Material Request fields from `job_card`

`data-model` · trigger `called-by:DocType` · applies to Material Request · confidence high

The Material Request schema sets these field properties. Define `job_card` as Link, references Job Card, read only. Define `set_warehouse` as Link, references Warehouse. Define `set_from_warehouse` as Link, references Warehouse, ignores user permissions, visible when the purpose is material transfer. Define `transfer_status` as Select, choices blank, Not Started, In Transit, Completed, read only, allowed after submission, excluded on copy, visible when the transit flag equals one. Define `work_order` as Link, references Work Order, read only. Define `buying_price_list` as Link, references Price List. Define `last_scanned_warehouse` as Data, virtual, visible when a last scanned warehouse exists.

**Conditions**

- Define `set_from_warehouse` as Link, references Warehouse, ignores user permissions, visible when the purpose is material transfer.
- Define `transfer_status` as Select, choices blank, Not Started, In Transit, Completed, read only, allowed after submission, excluded on copy, visible when the transit flag equals one.
- Define `last_scanned_warehouse` as Data, virtual, visible when a last scanned warehouse exists.

**Evidence** [material_request.py L45–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L45-L100) `<module>`; [material_request.json L265–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L265-L370) `<module>`

---

<a id="e-stk-plan-338"></a>

### E-STK-PLAN-338 · Material Request fields from `auto_created_via_reorder`

`data-model` · trigger `called-by:DocType` · applies to Material Request · confidence high

The Material Request schema sets these field properties. Define `auto_created_via_reorder` as Check, read only, excluded on copy, default 0, visible when the reorder flag is set.

**Conditions**

- Define `auto_created_via_reorder` as Check, read only, excluded on copy, default 0, visible when the reorder flag is set.

**Evidence** [material_request.py L45–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L45-L100) `<module>`; [material_request.json L371–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L371-L379) `<module>`

---

<a id="e-stk-plan-339"></a>

### E-STK-PLAN-339 · Material Request Item identity

`naming` · trigger `called-by:DocType` · applies to Material Request Item · confidence high

Material Request Item is a child table with no independent submission lifecycle. Generate random hash names. Track changes.

**Evidence** [material_request_item.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.py#L69-L70) `on_doctype_update`; [material_request_item.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.json#L1-L10) `<module>`; [material_request_item.json L543–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.json#L543-L554) `<module>`

---

<a id="e-stk-plan-340"></a>

### E-STK-PLAN-340 · Material Request Item rights

`permission` · trigger `called-by:DocType` · applies to Material Request Item · confidence high

Material Request Item declares no independent role grants. It is a child table within its parent document.

**Evidence** [material_request_item.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.py#L69-L70) `on_doctype_update`; [material_request_item.json L554–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.json#L554-L560) `<module>`

---

<a id="e-stk-plan-341"></a>

### E-STK-PLAN-341 · Material Request Item fields from `item_code`

`data-model` · trigger `called-by:DocType` · applies to Material Request Item · confidence high

The Material Request Item schema sets these field properties. Define `item_code` as Link, references Item, required. Define `item_name` as Data. Define `description` as Text Editor. Define `image` as Attach Image, read only, fetched from `item_code`.image. Define `qty` as Float, required. Define `uom` as Link, references UOM, required. Define `conversion_factor` as Float, required, precision 9. Define `stock_uom` as Link, references UOM, required, read only.

**Evidence** [material_request_item.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.py#L69-L70) `on_doctype_update`; [material_request_item.json L74–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.json#L74-L173) `<module>`

---

<a id="e-stk-plan-342"></a>

### E-STK-PLAN-342 · Material Request Item fields from warehouse

`data-model` · trigger `called-by:DocType` · applies to Material Request Item · confidence high

The Material Request Item schema sets these field properties. Define `warehouse` as Link, references Warehouse. Define `schedule_date` as Date, required, allowed after submission. Define `rate` as Currency, references Company:company:`default_currency`. Define `amount` as Currency, references Company:company:`default_currency`, read only. Define `stock_qty` as Float, read only, excluded on copy. Define `item_group` as Link, references Item Group, read only. Define `brand` as Link, references Brand, read only. Define `lead_time_date` as Date, read only, excluded on copy. Define `sales_order` as Link, references Sales Order, read only. Define `sales_order_item` as Data, read only, hidden, excluded on copy.

**Evidence** [material_request_item.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.py#L69-L70) `on_doctype_update`; [material_request_item.json L174–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.json#L174-L283) `<module>`

---

<a id="e-stk-plan-343"></a>

### E-STK-PLAN-343 · Material Request Item fields from project

`data-model` · trigger `called-by:DocType` · applies to Material Request Item · confidence high

The Material Request Item schema sets these field properties. Define `project` as Link, references Project. Define `production_plan` as Link, references Production Plan, read only, excluded on copy. Define `material_request_plan_item` as Data, read only, excluded on copy. Define `min_order_qty` as Float, read only, excluded on copy. Define `projected_qty` as Float, read only, allowed after submission, excluded on copy. Define `actual_qty` as Float, read only, excluded on copy. Define `ordered_qty` as Float, read only, excluded on copy, visible when the row is submitted. Define `expense_account` as Link, references Account, visible when the request is a purchase. Define `cost_center` as Link, references Cost Center. Define `page_break` as Check, allowed after submission, excluded on copy, default 0. Define `received_qty` as Float, read only, excluded on copy, visible when the row is submitted.

**Conditions**

- Define `ordered_qty` as Float, read only, excluded on copy, visible when the row is submitted.
- Define `expense_account` as Link, references Account, visible when the request is a purchase.
- Define `received_qty` as Float, read only, excluded on copy, visible when the row is submitted.

**Evidence** [material_request_item.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.py#L69-L70) `on_doctype_update`; [material_request_item.json L284–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.json#L284-L390) `<module>`

---

<a id="e-stk-plan-344"></a>

### E-STK-PLAN-344 · Material Request Item fields from `manufacture_details`

`data-model` · trigger `called-by:DocType` · applies to Material Request Item · confidence high

The Material Request Item schema sets these field properties. Define `manufacture_details` as Section Break, visible when the parent is manufacture or purchase. Define `manufacturer` as Link, references Manufacturer. Define `manufacturer_part_no` as Data, read only. Define `from_warehouse` as Link, references Warehouse, ignores user permissions, visible when the parent is a material transfer. Define `bom_no` as Link, references BOM, allowed after submission, excluded on copy. Define `job_card_item` as Data, hidden. Define `wip_composite_asset` as Link, references Asset. Define `price_list_rate` as Currency, references currency, read only, hidden.

**Conditions**

- Define `manufacture_details` as Section Break, visible when the parent is manufacture or purchase.
- Define `from_warehouse` as Link, references Warehouse, ignores user permissions, visible when the parent is a material transfer.

**Evidence** [material_request_item.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.py#L69-L70) `on_doctype_update`; [material_request_item.json L391–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.json#L391-L500) `<module>`

---

<a id="e-stk-plan-345"></a>

### E-STK-PLAN-345 · Material Request Item fields from `reorder_level`

`data-model` · trigger `called-by:DocType` · applies to Material Request Item · confidence high

The Material Request Item schema sets these field properties. Define `reorder_level` as Float, read only. Define `reorder_qty` as Float, read only. Define `projected_on_hand` as Float, read only. Define `picked_qty` as Float, read only, hidden, excluded on copy, nonnegative. Define `packed_item` as Data, read only, hidden, excluded on copy.

**Evidence** [material_request_item.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.py#L69-L70) `on_doctype_update`; [material_request_item.json L501–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request_item/material_request_item.json#L501-L542) `<module>`

---

<a id="e-stk-plan-346"></a>

### E-STK-PLAN-346 · Pick List identity

`naming` · trigger `called-by:DocType` · applies to Pick List · confidence high

Pick List is a submittable document. Use the required set-once naming series STO-PICK-.YYYY.-. Track changes.

**Evidence** [pick_list.py L59–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L59-L93) `<module>`; [pick_list.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.json#L1-L10) `<module>`; [pick_list.json L280–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.json#L280-L291) `<module>`; [pick_list.json L131–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.json#L131-L143) `<module>`

---

<a id="e-stk-plan-347"></a>

### E-STK-PLAN-347 · Pick List rights

`permission` · trigger `called-by:DocType` · applies to Pick List · confidence high

For Pick List, Stock Manager, Stock User, Manufacturing Manager, and Manufacturing User have amend, cancel, create, delete, email, export, print, read, report, share, submit, and write permissions.

**Evidence** [pick_list.py L59–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L59-L93) `<module>`; [pick_list.json L291–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.json#L291-L358) `<module>`

---

<a id="e-stk-plan-348"></a>

### E-STK-PLAN-348 · Pick List fields from company

`data-model` · trigger `called-by:DocType` · applies to Pick List · confidence high

The Pick List schema sets these field properties. Define `company` as Link, references Company, required. Define `section_break_6` as Section Break, visible when the document is draft. Define `parent_warehouse` as Link, references Warehouse. Define `customer` as Link, references Customer, visible when the purpose is delivery. Define `work_order` as Link, references Work Order, visible when the purpose is transfer for manufacture. Define `locations` as Table, references Pick List Item. Define `for_qty` as Float, read only, visible when the purpose is transfer for manufacture. Define `amended_from` as Link, references Pick List, read only, excluded on copy. Define `purpose` as Select, choices Material Transfer for Manufacture, Material Transfer, Delivery, default Material Transfer for Manufacture. Define `material_request` as Link, references Material Request, visible when the purpose is transfer or issue. Define `get_item_locations` as Button, visible when the document is draft. Define `naming_series` as Select, choices STO-PICK-.YYYY.-, required, set once. Define `group_same_items` as Check, allowed after submission, default 0.

**Conditions**

- Define `section_break_6` as Section Break, visible when the document is draft.
- Define `customer` as Link, references Customer, visible when the purpose is delivery.
- Define `work_order` as Link, references Work Order, visible when the purpose is transfer for manufacture.
- Define `for_qty` as Float, read only, visible when the purpose is transfer for manufacture.
- Define `material_request` as Link, references Material Request, visible when the purpose is transfer or issue.
- Define `get_item_locations` as Button, visible when the document is draft.

**Evidence** [pick_list.py L59–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L59-L93) `<module>`; [pick_list.json L48–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.json#L48-L156) `<module>`

---

<a id="e-stk-plan-349"></a>

### E-STK-PLAN-349 · Pick List fields from `scan_barcode`

`data-model` · trigger `called-by:DocType` · applies to Pick List · confidence high

The Pick List schema sets these field properties. Define `scan_barcode` as Data, references Barcode. Define `scan_mode` as Check, default 0. Define `prompt_qty` as Check, default 0. Define `customer_name` as Data, read only, fetched from customer.`customer_name`, visible when delivery has a customer. Define `status` as Select, choices Draft, Open, Partly Delivered, Partially Transferred, Completed, Cancelled, required, read only, hidden, excluded on copy, default Draft. Define `consider_rejected_warehouses` as Check, default 0. Define `pick_manually` as Check, default 0. Define `ignore_pricing_rule` as Check, default 0. Define `delivery_status` as Select, choices Not Delivered, Fully Delivered, Partly Delivered, hidden, excluded on copy. Define `per_delivered` as Percent, read only, excluded on copy, visible when a delivery list is saved.

**Conditions**

- Define `customer_name` as Data, read only, fetched from customer.`customer_name`, visible when delivery has a customer.
- Define `per_delivered` as Percent, read only, excluded on copy, visible when a delivery list is saved.

**Evidence** [pick_list.py L59–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L59-L93) `<module>`; [pick_list.json L157–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.json#L157-L265) `<module>`

---

<a id="e-stk-plan-350"></a>

### E-STK-PLAN-350 · Pick List Item identity

`naming` · trigger `called-by:DocType` · applies to Pick List Item · confidence high

Pick List Item is a child table with no independent submission lifecycle. No explicit autonaming strategy is declared. Track changes.

**Edge cases**

- No explicit autonaming strategy is declared.

**Evidence** [pick_list_item.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.py#L8-L48) `<module>`; [pick_list_item.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.json#L1-L10) `<module>`; [pick_list_item.json L295–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.json#L295-L306) `<module>`

---

<a id="e-stk-plan-351"></a>

### E-STK-PLAN-351 · Pick List Item rights

`permission` · trigger `called-by:DocType` · applies to Pick List Item · confidence high

Pick List Item declares no independent role grants. It is a child table within its parent document.

**Evidence** [pick_list_item.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.py#L8-L48) `<module>`; [pick_list_item.json L306–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.json#L306-L313) `<module>`

---

<a id="e-stk-plan-352"></a>

### E-STK-PLAN-352 · Pick List Item fields from qty

`data-model` · trigger `called-by:DocType` · applies to Pick List Item · confidence high

The Pick List Item schema sets these field properties. Define `qty` as Float, required, default 1. Define `picked_qty` as Float. Define `warehouse` as Link, references Warehouse, read only, required for manual picking. Define `item_name` as Data, read only, fetched from `item_code`.`item_name`. Define `description` as Text, read only, fetched from `item_code`.description. Define `serial_no` as Small Text, visible when legacy fields are on. Define `batch_no` as Link, references Batch, visible when legacy fields are on. Define `stock_uom` as Link, references UOM, read only. Define `uom` as Link, references UOM. Define `conversion_factor` as Float, read only, precision 9. Define `stock_qty` as Float, read only. Define `item_code` as Link, references Item, required.

**Conditions**

- Define `warehouse` as Link, references Warehouse, read only, required for manual picking.
- Define `serial_no` as Small Text, visible when legacy fields are on.
- Define `batch_no` as Link, references Batch, visible when legacy fields are on.

**Evidence** [pick_list_item.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.py#L8-L48) `<module>`; [pick_list_item.json L48–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.json#L48-L156) `<module>`

---

<a id="e-stk-plan-353"></a>

### E-STK-PLAN-353 · Pick List Item fields from `sales_order`

`data-model` · trigger `called-by:DocType` · applies to Pick List Item · confidence high

The Pick List Item schema sets these field properties. Define `sales_order` as Link, references Sales Order, read only. Define `sales_order_item` as Data, read only, hidden. Define `material_request` as Link, references Material Request, read only. Define `material_request_item` as Data, read only. Define `item_group` as Data, read only, fetched from `item_code`.`item_group`. Define `product_bundle_item` as Data, read only, hidden. Define `serial_and_batch_bundle` as Link, references Serial and Batch Bundle, excluded on copy, visible when legacy fields are off or row is submitted. Define `pick_serial_and_batch` as Button, visible when legacy fields are off or row is submitted. Define `stock_reserved_qty` as Float, read only, excluded on copy, nonnegative, default 0. Define `use_serial_batch_fields` as Check, default 0. Define `section_break_ecxc` as Section Break, visible when legacy fields are on. Define `delivered_qty` as Float, read only, excluded on copy, default 0.

**Conditions**

- Define `serial_and_batch_bundle` as Link, references Serial and Batch Bundle, excluded on copy, visible when legacy fields are off or row is submitted.
- Define `pick_serial_and_batch` as Button, visible when legacy fields are off or row is submitted.
- Define `section_break_ecxc` as Section Break, visible when legacy fields are on.

**Evidence** [pick_list_item.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.py#L8-L48) `<module>`; [pick_list_item.json L157–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.json#L157-L260) `<module>`

---

<a id="e-stk-plan-354"></a>

### E-STK-PLAN-354 · Pick List Item fields from `transferred_qty`

`data-model` · trigger `called-by:DocType` · applies to Pick List Item · confidence high

The Pick List Item schema sets these field properties. Define `transferred_qty` as Float, read only, excluded on copy, default 0. Define `actual_qty` as Float, read only, allowed after submission, excluded on copy. Define `company_total_stock` as Float, read only, allowed after submission, excluded on copy.

**Evidence** [pick_list_item.py L8–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.py#L8-L48) `<module>`; [pick_list_item.json L261–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list_item/pick_list_item.json#L261-L297) `<module>`

---

<a id="e-stk-plan-355"></a>

### E-STK-PLAN-355 · Putaway Rule identity

`naming` · trigger `called-by:DocType` · applies to Putaway Rule · confidence high

Putaway Rule is a master without submission. Use the naming pattern PUT-.####. Track changes.

**Conditions**

- Putaway Rule is a master without submission.

**Evidence** [putaway_rule.py L22–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L22-L42) `<module>`; [putaway_rule.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.json#L1-L10) `<module>`; [putaway_rule.json L113–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.json#L113-L124) `<module>`

---

<a id="e-stk-plan-356"></a>

### E-STK-PLAN-356 · Putaway Rule rights

`permission` · trigger `called-by:DocType` · applies to Putaway Rule · confidence high

For Putaway Rule, Stock Manager has create, delete, email, export, print, read, report, share, and write permissions. For Putaway Rule, Stock User has print, read, and report permissions. For Putaway Rule, Stock Manager at permission level 1 has email, export, print, read, report, share, and write permissions.

**Evidence** [putaway_rule.py L22–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L22-L42) `<module>`; [putaway_rule.json L124–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.json#L124-L159) `<module>`

---

<a id="e-stk-plan-357"></a>

### E-STK-PLAN-357 · Putaway Rule fields from `item_code`

`data-model` · trigger `called-by:DocType` · applies to Putaway Rule · confidence high

The Putaway Rule schema sets these field properties. Define `item_code` as Link, references Item, required. Define `item_name` as Data, read only, fetched from `item_code`.`item_name`. Define `warehouse` as Link, references Warehouse, required. Define `capacity` as Float, required, default 0. Define `stock_uom` as Link, references UOM, read only, fetched from `item_code`.`stock_uom`. Define `priority` as Int, default 1. Define `company` as Link, references Company, required. Define `disable` as Check, default 0, visible when the record is saved. Define `uom` as Link, references UOM, excluded on copy. Define `stock_capacity` as Float, read only, excluded on copy. Define `conversion_factor` as Float, read only, excluded on copy, default 1, precision 9.

**Conditions**

- Define `disable` as Check, default 0, visible when the record is saved.

**Evidence** [putaway_rule.py L22–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L22-L42) `<module>`; [putaway_rule.json L25–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.json#L25-L113) `<module>`

---

<a id="e-stk-plan-358"></a>

### E-STK-PLAN-358 · Stock Reconciliation identity

`naming` · trigger `called-by:DocType` · applies to Stock Reconciliation · confidence high

Stock Reconciliation is a submittable document. Use the required set-once naming series MAT-RECO-.YYYY.-.

**Evidence** [stock_reconciliation.py L44–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L44-L72) `<module>`; [stock_reconciliation.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.json#L1-L10) `<module>`; [stock_reconciliation.json L201–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.json#L201-L212) `<module>`; [stock_reconciliation.json L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.json#L38-L50) `<module>`

---

<a id="e-stk-plan-359"></a>

### E-STK-PLAN-359 · Stock Reconciliation rights

`permission` · trigger `called-by:DocType` · applies to Stock Reconciliation · confidence high

For Stock Reconciliation, Stock Manager has amend, cancel, create, delete, read, report, share, submit, and write permissions.

**Evidence** [stock_reconciliation.py L44–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L44-L72) `<module>`; [stock_reconciliation.json L212–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.json#L212-L232) `<module>`

---

<a id="e-stk-plan-360"></a>

### E-STK-PLAN-360 · Stock Reconciliation fields from `naming_series`

`data-model` · trigger `called-by:DocType` · applies to Stock Reconciliation · confidence high

The Stock Reconciliation schema sets these field properties. Define `naming_series` as Select, choices MAT-RECO-.YYYY.-, required, excluded on copy, set once. Define `company` as Link, references Company, required, remembers last choice. Define `purpose` as Select, choices blank, Opening Stock, Stock Reconciliation, Adjustment Entry, required. Define `is_made_from_valuation_comparison` as Check, read only, hidden, excluded on copy, default 0. Define `posting_date` as Date, required, default Today. Define `posting_time` as Time, required, default Now. Define `set_posting_time` as Check, default 0. Define `items` as Table, references Stock Reconciliation Item, required, bulk editable. Define `expense_account` as Link, references Account. Define `cost_center` as Link, references Cost Center. Define `difference_amount` as Currency, references Company:company:`default_currency`, read only.

**Evidence** [stock_reconciliation.py L44–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L44-L72) `<module>`; [stock_reconciliation.json L38–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.json#L38-L142) `<module>`

---
