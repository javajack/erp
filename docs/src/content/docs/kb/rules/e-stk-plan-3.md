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

### E-STK-PLAN-241 · Maximum quantity a reservation may hold

`calculation` · trigger `before_submit and on_update_after_submit` · applies to Stock Reservation Entry · confidence high

The available quantity of the item in the warehouse, ignoring this reservation ([E-STK-PLAN-248](/kb/rules/e-stk-plan-3/#e-stk-plan-248)), is stored on the reservation. Allowed quantity is the smaller of that and voucher quantity less deliveries of the row less quantity held by others ([E-STK-PLAN-245](/kb/rules/e-stk-plan-3/#e-stk-plan-245)). For a Sales Order not sourced from a Stock Entry or Production Plan, deliveries are the order row delivered quantity times its conversion factor; for a packed component that figure is scaled by voucher quantity over the bundle row stock quantity (1 if zero). For a Work Order without an origin, on submission only, deliveries are the usage of [E-STK-PLAN-244](/kb/rules/e-stk-plan-3/#e-stk-plan-244). Sources limited by Stock Entry or Production Plan add the cap of [E-STK-PLAN-243](/kb/rules/e-stk-plan-3/#e-stk-plan-243). Allowed and proposed quantities are each rounded at the reserved quantity precision.

**Conditions**

- Called for Qty mode ([E-STK-PLAN-222](/kb/rules/e-stk-plan-2/#e-stk-plan-222)) and with the tracked total ([E-STK-PLAN-235](/kb/rules/e-stk-plan-2/#e-stk-plan-235)).

**Formula**

allowed = min(`available_qty`, `voucher_qty` - delivered - held by others)

**Evidence** [stock_reservation_entry.py L686–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L686-L727) `StockReservationEntry.validate_with_allowed_qty`; [stock_reservation_entry.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L18-L18) `<module>`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`, `TestStockReservationEntry.test_item_picked_from_two_warehouses_is_reserved`, `TestStockReservationEntryValidation.test_direct_entry_is_checked_against_its_voucher`

---

<a id="e-stk-plan-242"></a>

### E-STK-PLAN-242 · Refusals and self-cancellation against the allowed quantity

`validation` · trigger `before_submit and on_update_after_submit` · applies to Stock Reservation Entry · confidence high

For a Sales Order, outside submission, if the allowed quantity is zero or less, an already submitted reservation cancels itself and shows a message, and an unsubmitted one is refused. Otherwise a proposed quantity above the allowed quantity is refused with a breakdown (current stock, reserved stock as stock less available, available, voucher, delivered, held by others, allowed). A proposed quantity not above the delivered quantity is also refused.

**Conditions**

- The comparison of proposed with allowed uses the rounded values; with delivered it is at or below.

**Refused when**

- A sales reservation with no room left that is not yet submitted is refused as already reserved or delivered.
- A quantity above the allowed quantity is refused.
- A quantity at or below the delivered quantity, including zero on a new entry, is refused.

**Edge cases**

- After self-cancellation the remaining checks are skipped.

**Evidence** [stock_reservation_entry.py L729–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L729-L772) `StockReservationEntry.validate_with_allowed_qty`; [stock_reservation_entry.py L726–727](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L726-L727) `StockReservationEntry.validate_with_allowed_qty`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`, `TestStockReservationEntryValidation.test_direct_entry_is_checked_against_its_voucher`

---

<a id="e-stk-plan-243"></a>

### E-STK-PLAN-243 · Undelivered quantity of a sales order row for source-limited reservations

`calculation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty` · applies to Stock Reservation Entry · confidence high

For a Sales Order Item the pending quantity is stock quantity less delivered quantity times conversion factor. For a Packed Item it is the component quantity less its share of the bundle row deliveries: delivered quantity times conversion factor times component quantity over bundle stock quantity (1 if zero). The net quantity held by other reservations of the order row, in every warehouse, is then subtracted.

**Conditions**

- Used for Sales Order reservations sourced from a Stock Entry or Production Plan.

**Edge cases**

- The result can be negative and is not clamped.

**Formula**

pending = ordered - delivered - held by others

**Evidence** [stock_reservation_entry.py L774–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L774-L794) `StockReservationEntry.get_sales_order_row_pending_qty`; [packed_item.py L832–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L832-L855) `get_delivered_qty_of_packed_items`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`

---

<a id="e-stk-plan-244"></a>

### E-STK-PLAN-244 · Work order row quantity already used without a reservation

`calculation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty` · applies to Stock Reservation Entry · confidence high

If the Work Order row has no transferred quantity, the used quantity is its subcontracted quantity. Otherwise the reserved quantity of submitted reservations for the same item and row that sit in the work order WIP warehouse, or came from a Material Transfer for Manufacture Stock Entry, is subtracted from the transferred quantity, floored at zero, and added to the subcontracted quantity.

**Conditions**

- Applies on submission of a Work Order reservation without an origin.

**Formula**

used = `subcontracted_qty` + max(`transferred_qty` - reserved in WIP, 0)

**Evidence** [stock_reservation_entry.py L796–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L796-L826) `StockReservationEntry.get_work_order_row_used_qty`; [stock_reservation_entry.py L806–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L806-L826) `StockReservationEntry.get_qty_reserved_in_wip`

---

<a id="e-stk-plan-245"></a>

### E-STK-PLAN-245 · Quantity held by other reservations of the row

`calculation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty` · applies to Stock Reservation Entry · confidence high

For a Work Order or Subcontracting Order reservation without an origin, other submitted reservations of the same item and row in any warehouse count their reserved less transferred and delivered quantity, so consumed stock stays counted. Otherwise the net held quantity (also deducting consumption) of other submitted reservations of the row is used: across all warehouses for Sales Order, else only the same warehouse, and only those from the same source row when the origin is Stock Entry or Production Plan.

**Conditions**

- This reservation itself is excluded.

**Formula**

row basis: sum(`reserved_qty` - `transferred_qty` - `delivered_qty`)

**Evidence** [stock_reservation_entry.py L828–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L828-L864) `StockReservationEntry.get_total_reserved_qty`; [stock_reservation_entry.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L18-L18) `<module>`; [stock_reservation_entry.py L1158–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1158-L1164) `get_sre_reserved_qty_for_voucher_detail_no`; [stock_reservation_entry.py L847–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L847-L864) `StockReservationEntry.get_row_reserved_qty`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`

---

<a id="e-stk-plan-246"></a>

### E-STK-PLAN-246 · Matching tracking rows against stock movements

`calculation` · trigger `called-by:StockReservationEntry.release_reversed_usage and Work Order usage updates` · applies to Stock Reservation Entry · confidence high

All tracking row delivered quantities are first set to zero. Each row is then compared with every movement group: a serial number found in a group is marked delivered 1 and removed from the group; a row without a serial number whose batch is in a group takes the smaller of its quantity and the remaining batch quantity, which is reduced. The row is saved once, after all groups. A later group holding the same batch overwrites the earlier assignment, even with zero. The matched total is the sum over rows of the smaller of delivered and reserved quantity.

**Conditions**

- The movement groups passed in are consumed (changed) by the matching.

**Formula**

matched = sum(min(`delivered_qty`, `qty`))

**Evidence** [stock_reservation_entry.py L866–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L866-L882) `StockReservationEntry.consume_serial_batch_for_material_transfer`; [stock_reservation_entry.py L884–886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L884-L886) `StockReservationEntry.matched_serial_batch_qty`; [work_order.py L2531–2532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2531-L2532) `WorkOrder.update_qty_in_stock_reservation`; [work_order.py L2748–2749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L2748-L2749) `WorkOrder.update_consumed_qty_in_stock_reservation`

---

<a id="e-stk-plan-247"></a>

### E-STK-PLAN-247 · Reserve-stock flag cleared when reservation is disabled

`defaulting` · trigger `validate of the referencing voucher` · applies to Sales Order, Work Order, Production Plan, Subcontracting Order · confidence high

When stock reservation is disabled in Stock Settings, the voucher `reserve_stock` flag is set to zero in memory. When enabled the flag is left as entered. Sales Order, Work Order, Production Plan and Subcontracting Order call this.

**Settings**

- Stock Settings `enable_stock_reservation`.

**Evidence** [stock_reservation_entry.py L889–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L889-L892) `clear_reserve_stock_if_disabled`; [sales_order.py L957–960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L957-L960) `SalesOrder.validate_reserved_stock`

**Tests cited** `TestStockReservationEntry.test_validate_stock_reservation_settings`

---

<a id="e-stk-plan-248"></a>

### E-STK-PLAN-248 · Free quantity of an item in a warehouse

`calculation` · trigger `called-by:StockReservationEntry.validate_with_allowed_qty, reservation creation and transfer` · applies to Stock Reservation Entry · confidence high

Without a batch the current ledger balance of the item and warehouse is taken (zero if none). Only if it is nonzero, the net quantity of submitted reservations of that item and warehouse whose delivered quantity is below reserved, excluding one named reservation when given, is subtracted. The module function locks those reservation rows; the builder method with the same logic does not. A negative result is not clamped.

**Conditions**

- No batch was named.

**Refused when**

- Reading the balance requires read permission on Item.

**Formula**

free = balance - sum(`reserved_qty` - `delivered_qty` - `transferred_qty` - `consumed_qty`)

**Evidence** [stock_reservation_entry.py L913–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L913-L950) `get_available_qty_to_reserve`; [stock_reservation_entry.py L1624–1648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1624-L1648) `StockReservation.get_available_qty_to_reserve`; [utils.py L151–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L151-L163) `_get_stock_balance`

**Tests cited** `TestStockReservationEntry.test_get_available_qty_to_reserve`, `TestStockReservationEntry.test_cant_consume_reserved_stock`

---

<a id="e-stk-plan-249"></a>

### E-STK-PLAN-249 · Free quantity of one batch

`calculation` · trigger `called-by:StockReservationEntry.validate_reservation_based_on_serial_and_batch` · applies to Stock Reservation Entry · confidence high

For a named batch the free quantity is the sum of that batch in the warehouse from the automatic batch selection: ledger batch quantities of the item, excluding disabled and expired batches, less point-of-sale holds and open reservations, keeping positive quantities only. The named reservation is excluded from the reservation deduction and from ledger vouchers. Without a date no later-entry check applies.

**Conditions**

- A batch number and warehouse are given.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` sets the selection order.

**Evidence** [stock_reservation_entry.py L918–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L918-L924) `get_available_qty_to_reserve`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3866–3890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3866-L3890) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3904–3906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3904-L3906) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4062–4065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4062-L4065) `get_available_batches`; [serial_and_batch_bundle.py L3815–3816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3815-L3816) `get_reserved_batches_for_sre`

**Tests cited** `TestStockReservationEntry.test_get_available_qty_to_reserve`, `TestStockReservationEntry.test_reservation_of_a_fractional_stock_qty_across_batches_reserves_the_full_qty`

---

<a id="e-stk-plan-250"></a>

### E-STK-PLAN-250 · Serial numbers free to reserve

`calculation` · trigger `called-by:StockReservationEntry.validate_reservation_based_on_serial_and_batch and reservation creation from a sales order` · applies to Stock Reservation Entry · confidence high

Available serial numbers of the item in the warehouse are fetched as serial and warehouse pairs, plus batch for batch items, ignoring the named reservation. Those in open Serial and Batch reservations of the item and warehouse (parent and row both not fully delivered, named reservation excluded) are removed. When anything is reserved the result is an unordered set difference; otherwise the fetched order is kept.

**Conditions**

- Fetching itself already applies the holds described in [E-STK-PLAN-402](/kb/rules/e-stk-plan-4/#e-stk-plan-402) to [E-STK-PLAN-404](/kb/rules/e-stk-plan-4/#e-stk-plan-404).

**Edge cases**

- Callers creating new rows therefore cannot rely on FIFO order when other reservations exist.

**Open questions**

- When no reservation is named, the exclusion list passed to the underlying fetch holds a missing value; how the query builder renders that was not established.

**Evidence** [stock_reservation_entry.py L953–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L953-L1005) `get_available_serial_nos_to_reserve`; [stock_reservation_entry.py L2200–2200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2200-L2200) `add_available_serial_entries`

**Tests cited** `TestStockReservationEntryValidation.test_second_delivery_from_reserved_serials_skips_delivered_ones`, `TestStockReservationEntryValidation.test_returned_serial_from_partly_delivered_reservation_can_be_reserved_again`

---

<a id="e-stk-plan-251"></a>

### E-STK-PLAN-251 · Multi-item coverage

`calculation` · trigger `called-by:StockReconciliation.validate_reserved_stock, Stock Balance report and item dashboard` · applies to Stock Reservation Entry · confidence high

For a list of items the open reserved quantity (reserved less delivered, transferred and consumed) is summed per item and warehouse over submitted reservations that are not Closed or Delivered and have delivered less than reserved. The warehouse list, when nonempty, restricts warehouses independently of the items, so every listed item is matched with every listed warehouse. An empty item list or no match gives an empty result.

**Conditions**

- A nonempty item list is required.
- The reservation is submitted, not Closed or Delivered, and still has delivery below reserved stock.
- Only restrict warehouses when a nonempty list is supplied.

**Edge cases**

- A group whose net is zero is still returned.

**Formula**

Group total equals sum of reserved minus delivered, transferred and consumed.

**Evidence** [stock_reservation_entry.py L1031–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1031-L1063) `get_sre_reserved_qty_for_items_and_warehouses`

**Tests cited** `TestStockReconciliation.test_reconcile_all_serial_batch_counts_reserved_stock`, `TestStockReconciliation.test_reconciliation_cannot_move_stock_out_of_a_reserved_batch`

---

<a id="e-stk-plan-252"></a>

### E-STK-PLAN-252 · Open reserved quantity per voucher row

`calculation` · trigger `called-by:Sales Order, Work Order, Pick List, item update, subcontracting inward and reservation creation` · applies to Stock Reservation Entry · confidence high

For a voucher type and number, submitted reservations with delivered below reserved are grouped by voucher detail, returning summed reserved less summed delivered quantity.

**Conditions**

- Transferred and consumed quantities are not subtracted, and warehouses are combined.

**Formula**

sum(`reserved_qty`) - sum(`delivered_qty`)

**Evidence** [stock_reservation_entry.py L1066–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1085) `get_sre_reserved_qty_details_for_voucher`; [stock_reservation_entry.py L2008–2008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2008-L2008) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntry.test_pick_list_is_blocked_for_reserved_bundle_components`, `TestStockReservationEntryValidation.test_delivery_reduces_the_order_row_reserved_qty`

---

<a id="e-stk-plan-253"></a>

### E-STK-PLAN-253 · Picked but undelivered quantity of a sales order

`calculation` · trigger `called-by:create_stock_reservation_entries_for_so_items` · applies to Stock Reservation Entry · confidence high

For submitted Pick List Item rows of the sales order with picked quantity above delivered quantity, picked less delivered is summed per sales order item. The reservation creator skips this lookup when it is reserving from a Pick List.

**Conditions**

- Stock reservations are not consulted.

**Formula**

sum(`picked_qty` - `delivered_qty`)

**Evidence** [stock_reservation_entry.py L1088–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1088-L1106) `get_undelivered_picked_qty_details`; [stock_reservation_entry.py L2009–2011](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2009-L2011) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntryValidation.test_receipt_reserves_stock_after_picked_qty_is_delivered`, `TestStockReservationEntryValidation.test_receipt_cannot_reserve_stock_while_picked_qty_is_undelivered`

---

<a id="e-stk-plan-254"></a>

### E-STK-PLAN-254 · Warehouses holding open reservations of a voucher

`integration` · trigger `no caller found in the Python sources searched` · applies to Stock Reservation Entry · confidence high

Returns the distinct warehouses of submitted reservations of a voucher type and number whose delivered quantity is below reserved, optionally for one voucher detail, ordered by reservation creation; an empty list if none.

**Conditions**

- The detail filter applies only when a detail is given.

**Evidence** [stock_reservation_entry.py L1109–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1109-L1133) `get_sre_reserved_warehouses_for_voucher`

---

<a id="e-stk-plan-255"></a>

### E-STK-PLAN-255 · Net detail reservation

`calculation` · trigger `called-by:StockReservationEntry.get_total_reserved_qty and StockReservationEntry.get_sales_order_row_pending_qty` · applies to Stock Reservation Entry · confidence high

Select submitted entries for item and voucher type, number and detail where delivered is below reserved. Optionally exclude a name and restrict warehouse or origin detail. Return numeric zero without totals.

**Conditions**

- Select submitted entries for item and voucher type, number and detail where delivered is below reserved.
- Return numeric zero without totals.

**Steps**

1. Optionally exclude a name and restrict warehouse or origin detail.
2. Return numeric zero without totals.

**Formula**

Subtract summed deliveries, transfers and consumption from summed reservations.

**Evidence** [stock_reservation_entry.py L1136–1179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1136-L1179) `get_sre_reserved_qty_for_voucher_detail_no`; [stock_reservation_entry.py L791–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L791-L793) `StockReservationEntry.get_sales_order_row_pending_qty`

**Tests cited** `TestStockReservationEntry.test_sales_order_row_reservation_limit_counts_every_warehouse`

---

<a id="e-stk-plan-256"></a>

### E-STK-PLAN-256 · Quantity still held per voucher row, consumption included

`calculation` · trigger `called-by:StockEntry.get_returned_components_to_reserve` · applies to Stock Reservation Entry · confidence high

Submitted reservations whose voucher detail is in the given list are grouped by detail across all warehouses and voucher types, returning reserved less transferred and delivered quantity. Consumed stock stays counted as held.

**Conditions**

- Only listed detail names appear; a name without reservations is absent from the result.

**Formula**

sum(`reserved_qty` - `transferred_qty` - `delivered_qty`)

**Evidence** [stock_reservation_entry.py L1182–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1182-L1192) `get_sre_held_qty_for_voucher_detail_nos`

---

<a id="e-stk-plan-257"></a>

### E-STK-PLAN-257 · Which reservation holds each serial number

`integration` · trigger `called-by:validate_reserved_serial_nos` · applies to Stock Reservation Entry · confidence high

For an item and warehouse, submitted Serial and Batch reservations with delivered below reserved are joined to their rows, ordered by row creation and optionally filtered to given serial numbers, and returned as a map from serial number to reservation name. Rows already delivered are not filtered out, and a later row overwrites an earlier one for the same serial.

**Conditions**

- An empty or missing serial list applies no filter.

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

### E-STK-PLAN-260 · Open reservations of a voucher

`integration` · trigger `called-by:Sales Order to Delivery Note or Sales Invoice mapping and Subcontracting Receipt` · applies to Stock Reservation Entry · confidence high

Lists submitted reservations of a voucher type and number whose delivered quantity is below reserved, oldest first, with name, item, warehouse, voucher references, tracking flags, mode and reserved less delivered quantity.

**Conditions**

- Consumed and transferred quantities are not subtracted.

**Evidence** [stock_reservation_entry.py L1281–1306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1281-L1306) `get_sre_details_for_voucher`; [sales_order.py L1593–1594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1593-L1594) `make_delivery_note`

**Tests cited** `TestStockReservationEntry.test_delivery_note_fills_partial_reservation_with_unreserved_serial_nos`

---

<a id="e-stk-plan-261"></a>

### E-STK-PLAN-261 · Open serial and batch rows of given reservations

`calculation` · trigger `called-by:get_ssb_bundle_for_voucher and set_reserved_serial_batch` · applies to Stock Reservation Entry · confidence high

Accepts one reservation name or a list. For submitted ones with delivered below reserved, returns the rows with quantity above delivered quantity as serial number, batch and remaining quantity, in row creation order.

**Conditions**

- Fully delivered rows are omitted.

**Formula**

`qty` - `delivered_qty`

**Evidence** [stock_reservation_entry.py L1309–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1309-L1330) `get_serial_batch_entries_for_voucher`; [sales_order.py L1453–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1453-L1454) `set_reserved_serial_batch`

**Tests cited** `TestStockReservationEntry.test_second_delivery_of_serial_reserved_bundle_takes_undelivered_serials`, `TestStockReservationEntryValidation.test_second_delivery_from_reserved_serials_skips_delivered_ones`

---

<a id="e-stk-plan-262"></a>

### E-STK-PLAN-262 · Serial and batch bundle built from reservations for delivery

`integration` · trigger `called-by:set_reserved_serial_batch when mapping a Sales Order to a selling document` · applies to Stock Reservation Entry · confidence high

If the reservations have open tracking rows, a new outward bundle of voucher type Delivery Note dated now is created with item, warehouse and tracking flags of the first reservation and its company (else read from that reservation), filled with the rounded and merged rows, and saved. Without open rows nothing is returned. The caller uses it when not using the serial and batch fields, or when the rows span two or more batches.

**Conditions**

- The list passed in is non-empty.

**Edge cases**

- The caller reads the name of the returned bundle without testing for nothing.
- Mandatory checks are skipped only in tests.

**Evidence** [stock_reservation_entry.py L1333–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1333-L1360) `get_ssb_bundle_for_voucher`; [sales_order.py L1447–1463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1447-L1463) `set_reserved_serial_batch`

**Tests cited** `TestStockReservationEntry.test_bundle_component_reserved_twice_from_one_batch_delivers_both`, `TestStockReservationEntry.test_bundle_component_reserved_in_fractional_batch_qty_delivers_every_reservation`

---

<a id="e-stk-plan-263"></a>

### E-STK-PLAN-263 · Running stock rounding

`calculation` · trigger `called-by:get_ssb_bundle_for_voucher` · applies to Stock Reservation Entry · confidence high

At Serial and Batch Entry quantity precision round the cumulative raw sum after every entry. Replace quantity by rounded change from previous rounded total starting at zero. Drop zero rows then merge by serial or null and batch in first occurrence order, rounding each repeated addition.

**Conditions**

- Applied to the open tracking rows before they enter a bundle.

**Steps**

1. Round the running total after each row and keep the difference from the previous rounded total.
2. Drop rows that became zero.
3. Merge rows with the same serial and batch, rounding each addition.

**Edge cases**

- Because rows are rounded as differences of running totals, the total equals the rounded sum of the raw quantities and each row is within one unit of precision of its own quantity.

**Formula**

Entry equals rounded difference of consecutive rounded running totals.

**Evidence** [stock_reservation_entry.py L1363–1374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1363-L1374) `merge_batch_entries`; [stock_reservation_entry.py L1377–1390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1377-L1390) `round_to_ledger_qty`; [stock_reservation_entry.py L1352–1353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1352-L1353) `get_ssb_bundle_for_voucher`

**Tests cited** `TestStockReservationEntry.test_reservation_of_a_fractional_stock_qty_delivers_what_the_ledger_posts`, `TestStockReservationEntry.test_bundle_component_reserved_twice_from_one_batch_delivers_both`, `TestStockReservationEntry.test_bundle_component_reserved_in_fractional_batch_qty_delivers_every_reservation`, `TestStockReservationEntry.test_round_to_ledger_qty_drops_an_entry_left_at_zero`

---

<a id="e-stk-plan-264"></a>

### E-STK-PLAN-264 · Tiny shortage tolerance

`calculation` · trigger `called-by:selling document delivery and return tracking updates` · applies to Stock Reservation Entry · confidence high

A quantity that falls short of the full quantity by less than one unit of the Serial and Batch Entry quantity precision (the shortfall first rounded to nine decimals) is replaced by the full quantity; an excess is also replaced. Otherwise the quantity is returned unchanged.

**Conditions**

- The comparison is strict: a shortfall of a whole unit of precision is not forgiven.

**Edge cases**

- Used when delivering batch quantity against a reservation row and when giving it back.

**Formula**

Threshold equals 10 raised to negative quantity precision.

**Evidence** [stock_reservation_entry.py L1393–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1393-L1397) `get_qty_up_to_rounding`; [selling_controller.py L1297–1304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1297-L1304) `SellingController.update_stock_reservation_entries`

**Tests cited** `TestStockReservationEntry.test_delivery_short_of_reservations_by_rounding_delivers_and_gives_back_all`, `TestStockReservationEntry.test_partial_delivery_short_by_a_full_unit_keeps_the_reservation_open`

---

<a id="e-stk-plan-265"></a>

### E-STK-PLAN-265 · Whole sales units when reserving for a sales order

`calculation` · trigger `called-by:create_stock_reservation_entries_for_so_items` · applies to Stock Reservation Entry · confidence high

If the sales conversion factor (1 when empty) is 1, or the sales unit is not a whole-number unit, the stock quantity is unchanged. Otherwise the quantity is reduced to a whole number of sales units: the quotient by the factor is rounded to six decimals and floored, then multiplied back. When a maximum is given (reserving from a Purchase Receipt), the quantity is first raised to the next whole sales unit, capped at the maximum, before flooring.

**Conditions**

- A result of zero makes the creator skip the row.

**Formula**

floor(round(qty / factor, 6)) x factor

**Evidence** [stock_reservation_entry.py L1400–1408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1400-L1408) `get_whole_sales_unit_qty`; [stock_reservation_entry.py L2099–2107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2099-L2107) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntryValidation.test_partial_reservation_reserves_whole_sales_units`, `TestStockReservationEntryValidation.test_row_covered_with_a_fractional_conversion_factor_has_no_unreserved_stock`, `TestStockReservationEntryValidation.test_reserving_the_rest_of_a_row_in_sales_uom_is_not_partial`, `TestStockReservationEntryValidation.test_pick_list_reservation_is_not_rounded_up_to_a_whole_sales_unit`, `TestStockReservationEntryValidation.test_split_receipts_reserve_the_completed_sales_unit`

---

<a id="e-stk-plan-266"></a>

### E-STK-PLAN-266 · Whether a voucher still has reserved stock

`state` · trigger `called-by:onload of Sales Order and Subcontracting Order, Sales Order status change, item update and Work Order reservation` · applies to Stock Reservation Entry · confidence high

True when some submitted reservation of the voucher (optionally of one detail) has delivered plus transferred plus consumed quantity below its reserved quantity. The query ignores user permissions.

**Conditions**

- Status is not tested; only the quantities.

**Evidence** [stock_reservation_entry.py L1411–1419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1411-L1419) `has_reserved_stock`; [stock_reservation_entry.py L2298–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2298-L2334) `_get_stock_reservation_entries_for_voucher`; [sales_order.py L257–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L257-L258) `SalesOrder.onload`

**Tests cited** `TestStockReservationEntryValidation.test_fully_transferred_reservation_does_not_block_disabling`

---

<a id="e-stk-plan-267"></a>

### E-STK-PLAN-267 · Source fields used by the reservation builder

`defaulting` · trigger `called-by:StockReservation.__init__` · applies to Sales Order, Work Order, Production Plan, Subcontracting Order, Purchase Receipt · confidence high

A document given as text is read as a Work Order by name. By default rows come from `items`, quantity from `stock_qty` and warehouse from `warehouse`. Work Order uses `required_items`, `required_qty` and `source_warehouse`, and forces the WIP warehouse when transfer is skipped and material is taken from WIP. Subcontracting Order uses `supplied_items` and `required_qty`. A Production Plan takes the settings passed by the caller: sub-assembly rows use `required_qty` and `fg_warehouse`, material request rows use `required_bom_qty` and `warehouse`.

**Conditions**

- A Sales Order caller sets the packed-row table and quantity field itself ([E-STK-PLAN-293](/kb/rules/e-stk-plan-3/#e-stk-plan-293)).

**Evidence** [stock_reservation_entry.py L1423–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1423-L1450) `StockReservation.__init__`; [production_plan.py L3280–3297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3280-L3297) `reserve_stock_for_production_plan`; [stock_reservation_entry.py L1433–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1433-L1450) `StockReservation.initialize_fields`

---

<a id="e-stk-plan-268"></a>

### E-STK-PLAN-268 · Unreserving through the builder

`state` · trigger `called-by:Work Order and Production Plan reservation and unreservation` · applies to Stock Reservation Entry · confidence high

Submitted reservations of the document are cancelled one by one, bypassing permissions. A nonempty list of names (text is decoded) restricts them; without names, a builder warehouse, when set, restricts them. A message saying stock was unreserved for the work order is shown only when names were given and something matched. Work Order runs it when cancelled or Closed; Production Plan when cancelled.

**Conditions**

- Only reservations whose voucher is this document are cancelled.

**Edge cases**

- An empty list of names counts as no names and cancels every reservation in scope.
- The message wording mentions a work order for any document type.

**Evidence** [stock_reservation_entry.py L1452–1486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1452-L1486) `StockReservation.cancel_stock_reservation_entries`; [work_order.py L3366–3367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3366-L3367) `reserve_stock_for_work_order`; [production_plan.py L3302–3303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L3302-L3303) `reserve_stock_for_production_plan`

---

<a id="e-stk-plan-269"></a>

### E-STK-PLAN-269 · Quantity the builder reserves per row

`calculation` · trigger `called-by:Sales Order packed rows, Work Order, Production Plan, Subcontracting Order and Purchase Receipt reservation` · applies to Stock Reservation Entry · confidence high

Rows are those passed in, or the whole document table when none (or an empty list) were passed. The item is `item_code` or `production_item`; the warehouse is the builder override, else the configured row field, else `warehouse`, and a Production Plan row `from_warehouse` wins. A row with no quantity (configured field, else `stock_qty`) is skipped. Free quantity ([E-STK-PLAN-248](/kb/rules/e-stk-plan-3/#e-stk-plan-248)) of zero shows a message and the row is skipped. The reservation is the smaller of requirement and free quantity; if it is below the requirement and partial reservation is off, a message is shown and the row skipped.

**Conditions**

- A Work Order row without a warehouse is checked before the quantity.

**Settings**

- Stock Settings `allow_partial_reservation` permits a smaller reservation.

**Refused when**

- A Work Order row without source warehouse is refused unless transfer is skipped and material comes from WIP.

**Edge cases**

- A negative free quantity is not skipped here; the negative reservation is then refused by the submission quantity check.
- Missing stock never stops the other rows.

**Formula**

reserve = min(requirement, free quantity)

**Evidence** [stock_reservation_entry.py L1488–1545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1488-L1545) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1612–1622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1612-L1622) `StockReservation.throw_stock_not_exists_error`

---

<a id="e-stk-plan-270"></a>

### E-STK-PLAN-270 · Reservation records written by the builder

`state` · trigger `called-by:StockReservation.make_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Each accepted row becomes a reservation created without permission checks, saved and submitted, with item flags and stock unit, company, project, free and reserved quantity and origin fields from the row. Voucher type and number come from the row, else the document; the detail from the row child reference, else row name, else `voucher_detail_no`. The voucher quantity is the configured quantity of the matching document row, or the row requirement when the origin is Stock Entry or Production Plan or no row matches. Mode defaults to Qty; rows with bundles switch to Serial and Batch and get tracking rows ([E-STK-PLAN-271](/kb/rules/e-stk-plan-3/#e-stk-plan-271)). The method returns true if any reservation was made.

**Conditions**

- Runs for rows accepted by [E-STK-PLAN-269](/kb/rules/e-stk-plan-3/#e-stk-plan-269).

**Evidence** [stock_reservation_entry.py L1547–1574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1547-L1574) `StockReservation.make_stock_reservation_entries`; [stock_reservation_entry.py L1576–1582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1576-L1582) `StockReservation.get_voucher_qty`; [stock_reservation_entry.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L18-L18) `<module>`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_from_pick_list_for_product_bundle`, `TestStockReservationEntry.test_bundle_component_picked_from_two_warehouses_is_reserved`

---

<a id="e-stk-plan-271"></a>

### E-STK-PLAN-271 · Splitting supplied bundles over several reservations

`calculation` · trigger `called-by:StockReservation.make_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

The rows of the supplied bundles are read oldest first. Each takes the smaller of its absolute quantity not yet used by earlier reservations of this run and the quantity still to reserve, rounded at the reserved quantity precision; non-positive takes are skipped. Taken serial or batch rows are added with the reservation warehouse.

**Conditions**

- Usage is tracked per bundle row across the whole run.

**Edge cases**

- Bundles that do not cover the quantity raise nothing here; submission then sets the reserved quantity to the row total or refuses an empty selection ([E-STK-PLAN-235](/kb/rules/e-stk-plan-2/#e-stk-plan-235)).

**Formula**

take = round(min(abs(qty) - used, remaining))

**Evidence** [stock_reservation_entry.py L1584–1610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1584-L1610) `StockReservation.set_serial_batch`; [stock_reservation_entry.py L1567–1571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1567-L1571) `StockReservation.make_stock_reservation_entries`

**Tests cited** `TestStockReservationEntry.test_bundle_component_picked_from_two_warehouses_is_reserved`

---

<a id="e-stk-plan-272"></a>

### E-STK-PLAN-272 · Starting a transfer of reservations to a downstream order

`state` · trigger `called-by:Work Order, Subcontracting Order and Purchase Receipt reservation` · applies to Stock Reservation Entry · confidence high

A single source name is turned into a list. Destination rows still needing reservation are read; each quantity change is added to both quantity and requirement of the first row with that voucher detail. Nothing happens without destination rows or without open source reservations. Each source row offers reserved less delivered (Qty mode) or row quantity less delivered (tracked mode) to destination rows of the same item and warehouse that still need quantity.

**Conditions**

- Source and destination must match in item and warehouse.

**Edge cases**

- Transferred and consumed quantity of a source reservation is not deducted from what it offers.

**Evidence** [stock_reservation_entry.py L1650–1689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1650-L1689) `StockReservation.transfer_reservation_entries_to`; [work_order.py L3369–3381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3369-L3381) `reserve_stock_for_work_order`; [purchase_receipt.py L1095–1098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1095-L1098) `PurchaseReceipt.reserve_stock_for_production_plan`; [subcontracting_order.py L583–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L583-L586) `SubcontractingOrder.make_raw_material_reservations`

---

<a id="e-stk-plan-273"></a>

### E-STK-PLAN-273 · Allocation and grouping of transferred quantity

`calculation` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

Takes are the smaller of what the source still offers and what the destination row still needs, both being reduced. They are grouped by item, warehouse, destination detail and source mode, accumulating total, batch quantities, serial numbers and the amount per source reservation; the first source row of a group supplies the origin of the new reservation. For each group the sources are updated first and then the new reservation is created.

**Conditions**

- A source row with nothing left creates no group.

**Formula**

take = min(source remainder, destination need)

**Evidence** [stock_reservation_entry.py L1689–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1689-L1734) `StockReservation.transfer_reservation_entries_to`

---

<a id="e-stk-plan-274"></a>

### E-STK-PLAN-274 · Free-stock reservation for destination items without a source

`state` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

After transfers, destination rows whose item and warehouse appear nowhere among the source reservations are reserved from free stock: with none, an alert is shown and the row skipped; otherwise a reservation is inserted and submitted, without permission checks, for the smaller of free quantity and remaining need, with voucher quantity equal to the requirement. No origin voucher is recorded.

**Conditions**

- Reached only when the source query returned rows.

**Edge cases**

- A pair partly covered by a source is not topped up.
- The partial reservation setting is not consulted here.
- Only Work Order destination rows are given a voucher type here; for a Subcontracting Order destination such a new reservation has none, and the mandatory field check would then refuse it (read from the code, not run).

**Evidence** [stock_reservation_entry.py L1736–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1736-L1766) `StockReservation.transfer_reservation_entries_to`; [stock_reservation_entry.py L1665–1670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1665-L1670) `StockReservation.transfer_reservation_entries_to`; [stock_reservation_entry.py L1950–1951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1950-L1951) `StockReservation.get_items_to_reserve`; [stock_reservation_entry.py L353–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L353-L362) `StockReservationEntry.validate_mandatory`

---

<a id="e-stk-plan-275"></a>

### E-STK-PLAN-275 · Count transferred quantity as delivered on source reservations

`state` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

When reservations are transferred, `update_delivered_qty` runs for each transfer group before the new reservation is created. For every contributing source reservation named in `sre_names` it loads the Stock Reservation Entry with a row lock, adds that source's share to `delivered_qty` and rounds the sum at the precision of `delivered_qty`. It writes the new value with status Closed when the value is at least `reserved_qty`, otherwise Reserved, and then recalculates the reserved total on the voucher row ([E-STK-PLAN-236](/kb/rules/e-stk-plan-2/#e-stk-plan-236)). When the group carries serial numbers or batches, it also raises the delivered quantity on the source serial and batch rows, using each source's share as that reservation's limit ([E-STK-PLAN-290](/kb/rules/e-stk-plan-3/#e-stk-plan-290)).

**Conditions**

- The caller is the reservation transfer, which processes one group at a time.
- Serial and batch rows are touched only when the group has `serial_nos` or `batches`.

**Steps**

1. Lock the source reservation.
2. Set `delivered_qty` to the rounded sum of its old value and its share.
3. Write `delivered_qty` and the status Closed or Reserved.
4. Refresh the voucher row total.
5. After all sources, move serial and batch delivered quantities if the group has any.

**Edge cases**

- The status is chosen directly and not through `get_status`, so a partly used source shows Reserved rather than Partially Delivered.
- The comparison with `reserved_qty` uses the stored value without rounding it.
- The write is a direct field update; this function does not save the source document or refresh its Bin.

**Porting notes**

- The row lock on each source reservation is held until the transaction ends.

**Formula**

new delivered = flt(delivered_qty + share, precision of delivered_qty); status = Closed if new delivered &gt;= reserved_qty else Reserved

**Evidence** [stock_reservation_entry.py L1768–1781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1768-L1781) `StockReservation.update_delivered_qty`; [stock_reservation_entry.py L1731–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1731-L1734) `StockReservation.transfer_reservation_entries_to`; [stock_reservation_entry.py L2362–2383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2362-L2383) `get_status`

---

<a id="e-stk-plan-276"></a>

### E-STK-PLAN-276 · Create the transferred reservation

`state` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

For each transfer group `make_stock_reservation_entry` creates a new Stock Reservation Entry with permission checks bypassed. It copies `item_code`, `warehouse`, `voucher_type`, `voucher_no`, `voucher_detail_no`, `company` and `stock_uom` from the group, and sets `available_qty`, `reserved_qty` and `voucher_qty` all to the quantity being transferred. The origin fields `from_voucher_type`, `from_voucher_no` and `from_voucher_detail_no` are set to the voucher that the first source reservation of the group was reserved for, not to that source's own origin. The reservation mode and the serial and batch flags are also copied from that first source. The entry is then saved and submitted, so the normal submit checks and side effects apply ([E-STK-PLAN-222](/kb/rules/e-stk-plan-2/#e-stk-plan-222), [E-STK-PLAN-223](/kb/rules/e-stk-plan-2/#e-stk-plan-223)).

**Conditions**

- One entry is created for every group built by the transfer ([E-STK-PLAN-273](/kb/rules/e-stk-plan-3/#e-stk-plan-273)).

**Steps**

1. Set the destination fields.
2. Set the three quantity fields to `qty_to_reserve`.
3. Copy origin, mode and flags from `against_row`.
4. When the group has `serial_nos`, append one child row of quantity 1 per serial number in the group warehouse. Its `batch_no` is read from the Serial No record only if the group also has `batches`, otherwise it is empty.
5. Otherwise, when the group has `batches`, append one child row per batch with the accumulated quantity.
6. Save, then submit.

**Edge cases**

- When serial numbers exist, the accumulated batch quantities are not used for the child rows, so the number of serial rows can differ from the header quantity when a fraction was transferred.
- A group with neither serial numbers nor batches gets no child rows.
- `project` is not set on the new entry.

**Evidence** [stock_reservation_entry.py L1783–1830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1783-L1830) `StockReservation.make_stock_reservation_entry`

**Tests cited** `TestProductionPlan.test_stock_reservation_against_production_plan`

---

<a id="e-stk-plan-277"></a>

### E-STK-PLAN-277 · Select the source reservations for a transfer

`integration` · trigger `called-by:StockReservation.transfer_reservation_entries_to (itself called from reserve_stock_for_work_order, SubcontractingOrder.make_raw_material_reservations and PurchaseReceipt.reserve_stock_for_production_plan)` · applies to Stock Reservation Entry · confidence high

`get_reserved_entries` reads the submitted reservations made for the source vouchers whose delivered quantity is still below the reserved quantity, left joined to their serial and batch child rows. It returns one row per child row, or one row for a reservation without children, with the reservation's item, warehouse, voucher links, reserved, delivered, transferred and consumed quantities, tracking flags and mode, and the child's serial number, batch, quantity and delivered quantity. Rows are ordered by reservation creation time and then by child row position. A single voucher name passed as text is turned into a list.

**Conditions**

- `voucher_type` equals the source document type and `voucher_no` is one of the given names.
- The reservation is submitted and `delivered_qty` &lt; `reserved_qty`; transferred and consumed quantities are not part of this filter.
- When the builder was given `items`, `voucher_detail_no` must be among their `from_voucher_detail_no` values.
- When `against_fg_item` is given, `voucher_detail_no` must also be a submitted Subcontracting Inward Order Received Item whose `reference_name` is that value.

**Edge cases**

- If the builder has items but none carries `from_voucher_detail_no`, the filter is applied to a list of empty values and matches no reservation.
- Child rows that are already fully delivered are still returned; the caller skips them because their open quantity is not positive ([E-STK-PLAN-272](/kb/rules/e-stk-plan-3/#e-stk-plan-272)).

**Evidence** [stock_reservation_entry.py L1832–1886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1832-L1886) `StockReservation.get_reserved_entries`; [stock_reservation_entry.py L1668–1670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1668-L1670) `StockReservation.transfer_reservation_entries_to`

**Tests cited** `TestProductionPlan.test_stock_reservation_against_production_plan`

---

<a id="e-stk-plan-278"></a>

### E-STK-PLAN-278 · Destination demand for a reservation transfer

`calculation` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry · confidence high

`get_items_to_reserve` reads the rows of submitted destination documents that point to the source vouchers. The link field on the destination header is the source document type in its field-name form. For a Subcontracting Order it reads the supplied item rows (item `rm_item_code`); for any other destination it reads the item rows (item `item_code`). The open demand of a row must exceed its `stock_reserved_qty`; the returned quantity is that demand less the reserved quantity. For a Work Order the demand is `required_qty` less `transferred_qty` in the source warehouse, and for a Subcontracting Order it is the full `required_qty` in the row's `reserve_warehouse`.

**Conditions**

- The destination is submitted (`docstatus` 1) and its link field is one of the source names.
- A Work Order is included only when its `qty` exceeds `material_transferred_for_manufacturing` and its status is not Completed.
- When the builder was given `items`, the destination row name must be among their `voucher_detail_no` values.
- A row is returned only when its demand quantity is strictly greater than `stock_reserved_qty`.

**Steps**

1. Query destination header and child rows, grouped by child row name, with no explicit ordering.
2. Subtract `stock_reserved_qty` from the demand of each qualifying row.
3. Use the source warehouse, replaced by the work in progress warehouse when both `skip_transfer` and `from_wip_warehouse` are set on a Work Order.
4. Set `voucher_type` to Work Order for work orders; for other destinations the caller fills the destination type itself.

**Edge cases**

- Neither the comparison nor the subtraction is rounded to a field precision.
- The returned `required_qty` stays the full row requirement and becomes the voucher quantity of a reservation created from free stock ([E-STK-PLAN-274](/kb/rules/e-stk-plan-3/#e-stk-plan-274)).
- A Subcontracting Order row is not reduced by quantity already supplied.

**Formula**

open = demand - flt(stock_reserved_qty), where demand = required_qty - transferred_qty (Work Order) or required_qty (Subcontracting Order)

**Evidence** [stock_reservation_entry.py L1888–1955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1888-L1955) `StockReservation.get_items_to_reserve`

---

<a id="e-stk-plan-279"></a>

### E-STK-PLAN-279 · Gate before reserving Sales Order stock

`validation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry, Sales Order · confidence high

`create_stock_reservation_entries_for_so_items` first handles a group warehouse on submission: when no origin voucher type is given, the Sales Order is being submitted and its header warehouse (`set_warehouse`) is a group warehouse, it shows a message and stops without creating anything. Otherwise it validates the reservation settings, which refuse the operation when stock reservation is disabled or the voucher is not a Sales Order. It then reads whether partial reservation is allowed.

**Conditions**

- The group warehouse shortcut applies only without `from_voucher_type`, during the submit action, with `set_warehouse` filled and flagged `is_group`.

**Settings**

- Stock Settings `enable_stock_reservation` must be on, otherwise the call is refused.
- Stock Settings `allow_partial_reservation` decides whether a row that cannot be reserved in full is still reserved ([E-STK-PLAN-283](/kb/rules/e-stk-plan-3/#e-stk-plan-283)).

**Refused when**

- Stock reservation is not enabled in Stock Settings: the user is told to enable it.
- The voucher is not a Sales Order: the user is told that reservation can only be made against that document type.

**Edge cases**

- The group warehouse shortcut runs before the settings check, so in that case no settings error is raised.
- The shortcut returns no count of created entries.

**Evidence** [stock_reservation_entry.py L1958–1981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1958-L1981) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L895–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L895-L910) `validate_stock_reservation_settings`

**Tests cited** `TestStockReservationEntry.test_validate_stock_reservation_settings`, `TestStockReservationEntry.test_stock_reservation_against_sales_order`

---

<a id="e-stk-plan-280"></a>

### E-STK-PLAN-280 · Prepare explicitly selected Sales Order rows

`calculation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

When the caller passes `items_details`, each entry is turned into a working copy of the named Sales Order Item. The copy takes the entry's warehouse, even when it is empty, and a requested quantity `qty_to_reserve`. For an origin of Pick List or Purchase Receipt the requested quantity is already in stock units; otherwise it is multiplied by the entry's `conversion_factor`, failing that the row's, failing that 1. The origin voucher number, origin row and serial and batch bundle of the entry are carried on the copy. Only the prepared copies are then considered, not the other rows of the order.

**Conditions**

- `items_details` is a non-empty list.

**Steps**

1. Load the Sales Order Item named by `sales_order_item`.
2. Refuse it if it belongs to another order.
3. Set warehouse, requested quantity and origin fields on the copy.

**Refused when**

- A listed Sales Order Item does not belong to the Sales Order being reserved: the call is refused, naming the row and the order.

**Edge cases**

- A missing requested quantity becomes 0 and the row is later skipped with a message ([E-STK-PLAN-283](/kb/rules/e-stk-plan-3/#e-stk-plan-283)).
- All entries are checked for ownership before any reservation is created.
- An empty list given directly to this function behaves like no selection and considers every order row.

**Formula**

qty_to_reserve = flt(entry qty_to_reserve) for Pick List or Purchase Receipt; otherwise flt(entry qty_to_reserve) * (flt(entry conversion_factor) or flt(row conversion_factor) or 1)

**Evidence** [stock_reservation_entry.py L1983–2005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1983-L2005) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L2013–2013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2013-L2013) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntry.test_item_picked_from_two_warehouses_is_reserved`, `TestStockReservationEntry.test_stock_reservation_from_purchase_receipt`

---

<a id="e-stk-plan-281"></a>

### E-STK-PLAN-281 · Skip rows that cannot be reserved and protect picked stock

`validation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Before looping, the function reads once the undelivered reserved quantity per Sales Order row and, unless the origin is a Pick List, the picked but undelivered quantity per row. It then goes through the selected rows, or all order rows when nothing was selected, and skips rows without `reserve_stock`. A row with picked quantity still undelivered stops the whole call, so that its stock is reserved from the Pick List instead. A non-stock item is skipped and its `reserve_stock` flag is cleared on the stored row; a message is shown only when there is no origin voucher.

**Conditions**

- The row has `reserve_stock` set.
- The picked quantity check is made when the origin is not Pick List.

**Steps**

1. Read reserved and picked quantities once for the whole call.
2. Skip rows without `reserve_stock`.
3. Refuse when the undelivered picked quantity, rounded at `picked_qty` precision, is above 0.
4. Read the stock, serial and batch flags from the Item.
5. For a non-stock item write `reserve_stock` 0 and continue with the next row.

**Refused when**

- A row still has undelivered picked quantity and the origin is not a Pick List: the whole call is refused and the user is asked to reserve from the Pick List.

**Edge cases**

- The refusal also applies to reservation during Purchase Receipt processing and during Sales Order submission.
- The picked quantity check comes before the non-stock check.
- Picked quantities are summed from submitted Pick List rows where picked exceeds delivered ([E-STK-PLAN-253](/kb/rules/e-stk-plan-3/#e-stk-plan-253)); reserved quantities are reservations less deliveries ([E-STK-PLAN-252](/kb/rules/e-stk-plan-3/#e-stk-plan-252)).

**Evidence** [stock_reservation_entry.py L2007–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2007-L2042) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L1088–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1088-L1106) `get_undelivered_picked_qty_details`; [stock_reservation_entry.py L1066–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1085) `get_sre_reserved_qty_details_for_voucher`

**Tests cited** `TestStockReservationEntry.test_non_stock_bundle_component_is_not_reserved`, `TestStockReservationEntryValidation.test_receipt_reserves_stock_after_picked_qty_is_delivered`, `TestStockReservationEntryValidation.test_receipt_cannot_reserve_stock_while_picked_qty_is_undelivered`

---

<a id="e-stk-plan-282"></a>

### E-STK-PLAN-282 · Candidate quantity for a Sales Order row

`calculation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

A row whose warehouse is a group warehouse is skipped with a message, whatever the origin. For other rows the unreserved quantity is the ordered stock quantity, less delivered quantity converted to stock units, less the reservations not yet delivered. A packed component row has no delivered quantity of its own, so the parent row's delivered stock quantity is scaled by the component quantity divided by the parent stock quantity. A rest that rounds to zero or below counts as nothing: the row is skipped, with a message only when there is no origin voucher. Otherwise the free stock of the item in the warehouse is read ([E-STK-PLAN-248](/kb/rules/e-stk-plan-3/#e-stk-plan-248)); if it is zero or negative the row is skipped with a message, and else the candidate is the smaller of the two quantities.

**Conditions**

- The row warehouse is not a group warehouse.
- The unreserved quantity and the free stock are both positive.

**Steps**

1. Skip group warehouses.
2. Compute the unreserved quantity.
3. Read the free stock.
4. Take the smaller of the two.

**Edge cases**

- The rounding test uses `stock_qty` precision for ordinary rows and `qty` precision for packed rows; a positive result is returned unrounded.
- The not-enough-stock message is shown for every origin.

**Formula**

unreserved = stock_qty - flt(delivered_qty) * conversion_factor - reserved (ordinary row); packed row: qty - parent delivered_qty * parent conversion_factor * (qty / parent stock_qty) - reserved; candidate = min(unreserved, free stock)

**Evidence** [stock_reservation_entry.py L2044–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2044-L2084) `create_stock_reservation_entries_for_so_items`; [sales_order.py L1223–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1223-L1248) `<module>`

**Tests cited** `TestStockReservationEntryValidation.test_row_covered_with_a_fractional_conversion_factor_has_no_unreserved_stock`

---

<a id="e-stk-plan-283"></a>

### E-STK-PLAN-283 · Requested quantity, whole sales units and partial reservation

`calculation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

For a selected row the requested quantity caps the candidate; a request of zero or less skips the row with a message. The result is then cut to whole sales units ([E-STK-PLAN-265](/kb/rules/e-stk-plan-3/#e-stk-plan-265)), and only for a Purchase Receipt origin may it first be raised to complete a sales unit, up to the smaller of unreserved demand and free stock. A zero result skips the row silently. If the unreserved quantity still exceeds the result at stock quantity precision, the reservation is partial. A partial result is reported only when there is no origin voucher and either nothing was requested or the result is below the request. When partial reservation is disabled the row is then skipped.

**Conditions**

- The request cap applies only to rows that carry `qty_to_reserve`, which are the explicitly selected rows.
- Partial handling applies when flt(unreserved - result, stock quantity precision) &gt; 0.

**Steps**

1. Cap by the requested quantity.
2. Apply the whole sales unit rule.
3. Skip a zero result.
4. Warn about a shortfall if the caller is direct; the message shows the result divided by `conversion_factor` in the sales unit.
5. If partial reservation is off, skip the row, and additionally ask the user to enable it when the result equals the request.

**Settings**

- Partial coverage requires `allow_partial_reservation`.

**Edge cases**

- With partial reservation disabled, a partial row from a Pick List or Purchase Receipt is skipped; the only message then possible is the one about enabling the setting.
- On the order submit path there is no requested quantity, so no enable-setting message appears.
- The quantity shown in the shortfall message is not rounded.

**Formula**

result = min(unreserved, free stock, requested), then cut to whole sales units; a Purchase Receipt may round up to at most min(unreserved, free stock)

**Evidence** [stock_reservation_entry.py L2083–2129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2083-L2129) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L1981–1981](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1981-L1981) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L1400–1408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1400-L1408) `get_whole_sales_unit_qty`

**Tests cited** `TestStockReservationEntryValidation.test_partial_reservation_reserves_whole_sales_units`, `TestStockReservationEntryValidation.test_reserving_the_rest_of_a_row_in_sales_uom_is_not_partial`, `TestStockReservationEntryValidation.test_pick_list_reservation_is_not_rounded_up_to_a_whole_sales_unit`, `TestStockReservationEntryValidation.test_split_receipts_reserve_the_completed_sales_unit`

---

<a id="e-stk-plan-284"></a>

### E-STK-PLAN-284 · Save and submit Sales Order reservations

`state` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Each surviving row produces one Stock Reservation Entry with the item, warehouse, serial and batch flags, the order and order row, the free stock as `available_qty`, the row's full `stock_qty` as `voucher_qty`, the computed quantity as `reserved_qty`, and the order's company and project with the row's stock unit. With an origin voucher type the origin type, number and row are copied. With a serial and batch bundle the mode becomes Serial and Batch and child rows are filled ([E-STK-PLAN-285](/kb/rules/e-stk-plan-3/#e-stk-plan-285)). The entry is saved and then submitted without bypassing permissions. The function returns the number created and shows one success alert when that number is positive and `notify` is true.

**Conditions**

- The row passed [E-STK-PLAN-281](/kb/rules/e-stk-plan-3/#e-stk-plan-281) to [E-STK-PLAN-283](/kb/rules/e-stk-plan-3/#e-stk-plan-283).

**Steps**

1. Build the entry.
2. Copy the origin fields if an origin voucher type was given.
3. Fill serial and batch rows if a bundle was given.
4. Save and submit.
5. Count it.

**Edge cases**

- A refusal from the entry's own validation (for example the allowed quantity, [E-STK-PLAN-241](/kb/rules/e-stk-plan-3/#e-stk-plan-241) and [E-STK-PLAN-242](/kb/rules/e-stk-plan-3/#e-stk-plan-242)) is not caught here and aborts the whole call.
- A project on the order is carried to every entry.

**Evidence** [stock_reservation_entry.py L2131–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2131-L2166) `create_stock_reservation_entries_for_so_items`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_against_sales_order`, `TestStockReservationEntry.test_stock_reservation_from_pick_list`, `TestStockReservationEntry.test_stock_reservation_from_purchase_receipt`

---

<a id="e-stk-plan-285"></a>

### E-STK-PLAN-285 · Take tracking rows from the supplied bundle

`calculation` · trigger `called-by:create_stock_reservation_entries_for_so_items` · applies to Stock Reservation Entry · confidence high

`set_reserved_serial_batch_entries` walks the entries of the supplied Serial and Batch Bundle in their stored order until the accumulated quantity reaches the quantity to reserve. A serialised item takes 1 per entry; otherwise the entry gives the smaller of its absolute quantity and the quantity still needed. The serial number, batch and warehouse of the bundle entry are copied to the reservation row. If the bundle runs out first, the shortfall is filled from available serial numbers for a serialised item ([E-STK-PLAN-286](/kb/rules/e-stk-plan-3/#e-stk-plan-286)) and from available batches otherwise ([E-STK-PLAN-287](/kb/rules/e-stk-plan-3/#e-stk-plan-287)).

**Conditions**

- A bundle was supplied for the row.

**Steps**

1. Stop once the taken quantity is at least the target.
2. Append one child row per used bundle entry.
3. Pass the remaining quantity to the serial or batch supplement.

**Edge cases**

- No rounding is applied to the taken quantities.
- A fractional target for a serialised item takes a whole serial number, so the child total can exceed it.
- The warehouse of each child row comes from the bundle entry, not from the reservation.

**Porting notes**

- The quantity test and the dispatch use only `has_serial_no`; `has_batch_no` only affects which batch is stored for supplemented serials.

**Formula**

take = 1 if has_serial_no else min(abs(entry.qty), target - taken); shortfall = target - taken

**Evidence** [stock_reservation_entry.py L2169–2188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2169-L2188) `set_reserved_serial_batch_entries`; [stock_reservation_entry.py L2191–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2191-L2195) `add_available_serial_batch_entries`

**Tests cited** `TestStockReservationEntryValidation.test_split_batch_receipts_reserve_batches_for_the_whole_sales_unit`, `TestStockReservationEntryValidation.test_split_receipts_of_one_batch_reserve_it_once`

---

<a id="e-stk-plan-286"></a>

### E-STK-PLAN-286 · Supplement serial numbers

`defaulting` · trigger `called-by:add_available_serial_batch_entries` · applies to Stock Reservation Entry · confidence high

For a serialised item `add_available_serial_entries` asks for the serial numbers that can be reserved for the item and warehouse ([E-STK-PLAN-250](/kb/rules/e-stk-plan-3/#e-stk-plan-250)) and appends them one unit at a time to the reservation, skipping serial numbers already on it, until the needed quantity is zero or below or the candidates run out. Each row gets the reservation's warehouse and, for a batch tracked item, the batch returned with the serial number; otherwise no batch.

**Conditions**

- The item is serialised and the supplied bundle did not cover the target.

**Steps**

1. Note the serial numbers already on the entry.
2. Append each new candidate with quantity 1.
3. Reduce the need by 1 for each.

**Edge cases**

- Running out of candidates raises no error here; the total is checked when the entry is submitted ([E-STK-PLAN-235](/kb/rules/e-stk-plan-2/#e-stk-plan-235)).
- A fractional need still takes a whole serial number.

**Evidence** [stock_reservation_entry.py L2198–2210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2198-L2210) `add_available_serial_entries`; [stock_reservation_entry.py L953–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L953-L971) `get_available_serial_nos_to_reserve`

---

<a id="e-stk-plan-287"></a>

### E-STK-PLAN-287 · Supplement batches

`calculation` · trigger `called-by:add_available_serial_batch_entries` · applies to Stock Reservation Entry · confidence high

`add_available_batch_entries` first totals the quantity already on the reservation per batch. It then asks `get_auto_batch_nos` for all available batches of the item in the warehouse, and from each takes the smaller of its available quantity less the quantity already taken from it, and the quantity still needed. A batch that gives nothing is skipped. The take is added to the first existing row of that batch, or appended as a new row in the reservation's warehouse, and the loop ends when the need is covered.

**Conditions**

- The item is not serialised and the supplied bundle did not cover the target.

**Steps**

1. Sum the preselected quantity per batch.
2. Read the available batches.
3. Add each positive share to the matching row or a new row.
4. Stop when the need is zero or below.

**Edge cases**

- The lookup passes only item and warehouse, so batches are offered in batch creation order (not by expiry), disabled and expired batches are left out, and quantities held by other serial and batch reservations are deducted.
- Running out of batches raises no error here; the total is checked at submission ([E-STK-PLAN-235](/kb/rules/e-stk-plan-2/#e-stk-plan-235)).

**Open questions**

- Expiry without a posting date is taken to be judged as of today, following the description of `get_expiry_from`; the date helper it calls is framework code.

**Formula**

take = min(flt(batch.qty) - taken[batch], needed)

**Evidence** [stock_reservation_entry.py L2213–2231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2213-L2231) `add_available_batch_entries`; [serial_and_batch_bundle.py L3863–3873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3863-L3873) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4062–4065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4062-L4065) `get_available_batches`; [serial_and_batch_bundle.py L4092–4097](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4092-L4097) `get_available_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`

**Tests cited** `TestStockReservationEntryValidation.test_split_batch_receipts_reserve_batches_for_the_whole_sales_unit`, `TestStockReservationEntryValidation.test_split_receipts_of_one_batch_reserve_it_once`

---

<a id="e-stk-plan-288"></a>

### E-STK-PLAN-288 · Which reservations a cancel request removes

`state` · trigger `called-by:SalesOrder.cancel_stock_reservation_entries, PickList.cancel_stock_reservation_entries, PickList.cancel_open_stock_reservation_entries, PurchaseReceipt.before_cancel, StockEntry.cancel_stock_reservation_entries_for_subcontracting, SubcontractingOrder.cancel_stock_reservation_entries, SubcontractingInwardOrder cancellation, and the Sales Order item update in accounts_controller` · applies to Stock Reservation Entry · confidence high

`cancel_stock_reservation_entries` uses an explicit non-empty `sre_list` exactly as given; the voucher and origin arguments are then ignored. Without a list, a voucher type and number select every submitted reservation of that voucher, optionally of one row, including fully delivered ones. Failing that, an origin type and number select the submitted reservations from that origin with delivered below reserved, oldest first, optionally of one origin row. Every selected reservation is cancelled through its normal cancel, and one alert is shown when `notify` is true and something was selected. With no list and neither pair complete, nothing happens.

**Conditions**

- A lookup is made only when `sre_list` is empty or not given.
- The voucher pair takes precedence over the origin pair.

**Steps**

1. Resolve the list of names.
2. Cancel each one in turn.
3. Show the alert if requested.

**Edge cases**

- An empty list passed by a caller counts as not given, so all reservations of the named voucher are cancelled.
- Names in an explicit list are not checked against the voucher in this function.
- A refusal raised by one reservation's cancel checks ([E-STK-PLAN-224](/kb/rules/e-stk-plan-2/#e-stk-plan-224), [E-STK-PLAN-225](/kb/rules/e-stk-plan-2/#e-stk-plan-225)) stops the whole request.
- The Sales Order and origin-based callers pass different selectors: the Purchase Receipt, Pick List and Stock Entry callers select by origin, so their fully delivered reservations are kept.

**Evidence** [stock_reservation_entry.py L2234–2280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2234-L2280) `cancel_stock_reservation_entries`; [sales_order.py L1073–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1073-L1084) `SalesOrder.cancel_stock_reservation_entries`; [pick_list.py L494–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L494-L502) `PickList.cancel_open_stock_reservation_entries`; [pick_list.py L676–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L676-L686) `PickList.cancel_stock_reservation_entries`; [purchase_receipt.py L450–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L450-L457) `PurchaseReceipt.cancel_stock_reservations_made_by_receipt`; [stock_entry.py L4012–4020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4012-L4020) `StockEntry.cancel_stock_reservation_entries_for_subcontracting`

**Tests cited** `TestPickList.test_cancelling_a_pick_list_cancels_its_open_reservations`, `TestStockReservationEntryValidation.test_receipt_that_reserved_stock_can_be_cancelled`

---

<a id="e-stk-plan-289"></a>

### E-STK-PLAN-289 · Reservations of a voucher lookup

`permission` · trigger `api:erpnext.stock.doctype.stock_reservation_entry.stock_reservation_entry.get_stock_reservation_entries_for_voucher; called-by internal reservation checks through _get_stock_reservation_entries_for_voucher` · applies to Stock Reservation Entry · confidence high

The lookup returns the submitted reservations of one voucher type and number, optionally of one voucher row, ordered by creation time, oldest first. When `fields` is empty or not a list it returns `name`, `item_code`, `warehouse`, `voucher_detail_no`, `reserved_qty`, `delivered_qty`, `transferred_qty`, `consumed_qty` and `stock_uom`; otherwise the listed fields. By default every submitted reservation is returned, including fully used ones. When `ignore_status` is true, only reservations whose delivered, transferred and consumed quantities together are below the reserved quantity are returned. The externally callable method applies the caller's permissions, while the internal function skips them by default.

**Conditions**

- Only submitted reservations are returned.

**Edge cases**

- Despite its name, `ignore_status` set to true narrows the result to reservations that still hold stock.
- No rounding is applied in the open quantity test.

**Evidence** [stock_reservation_entry.py L2283–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2283-L2295) `get_stock_reservation_entries_for_voucher`; [stock_reservation_entry.py L2298–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2298-L2334) `_get_stock_reservation_entries_for_voucher`

**Tests cited** `TestStockReservationEntryValidation.test_fully_transferred_reservation_does_not_block_disabling`

---

<a id="e-stk-plan-290"></a>

### E-STK-PLAN-290 · Order and locking of serial and batch delivery moves

`state` · trigger `called-by:StockReservation.update_delivered_qty (mark delivered) and StockReservationEntry.give_back_serial_batch (release)` · applies to Stock Reservation Entry · confidence high

`move_serial_batch_delivered_qty` moves serial and batch quantity to delivered on a set of reservations, or gives it back when `release` is true; `limits` holds the most each reservation may move, and an empty map does nothing. It reads, with row locks, the child rows of those reservations: when delivering, rows with quantity above delivered, oldest reservation first; when releasing, rows with delivered quantity above zero, newest reservation first. Child rows within a reservation are taken by their position in both cases. The amounts chosen ([E-STK-PLAN-291](/kb/rules/e-stk-plan-3/#e-stk-plan-291)) are added to the delivered quantities, negated for a release ([E-STK-PLAN-292](/kb/rules/e-stk-plan-3/#e-stk-plan-292)).

**Conditions**

- `limits` is not empty.
- Only child rows whose parent type is Stock Reservation Entry and whose parent is in `limits` are considered; reservation status is not filtered.

**Steps**

1. Read and lock the open rows in the required order.
2. Allocate within the limits.
3. Apply the signed changes.

**Edge cases**

- Skip empty limits.

**Evidence** [stock_reservation_entry.py L2386–2398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2386-L2398) `move_serial_batch_delivered_qty`; [stock_reservation_entry.py L2401–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2401-L2425) `get_open_serial_batch_entries`; [stock_reservation_entry.py L281–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L281-L286) `StockReservationEntry.give_back_serial_batch`

**Tests cited** `TestStockReservationEntry.test_batch_delivery_is_counted_once_across_reservations_of_a_row`, `TestStockReservationEntry.test_cancel_gives_back_the_qty_reservation_a_later_batch_delivery_filled`, `TestStockReservationEntry.test_cancel_of_deliveries_of_two_batches_gives_back_each_reservation`

---

<a id="e-stk-plan-291"></a>

### E-STK-PLAN-291 · Allocate a serial and batch move within limits

`calculation` · trigger `called-by:move_serial_batch_delivered_qty` · applies to Stock Reservation Entry · confidence high

`allocate_serial_batch_qty` takes the locked rows in order and works on copies of the per-reservation limits, the set of serial numbers to move and the quantity to move per batch, each missing value counting as zero. A row with a serial number is moved only if that serial number is still to be moved and the row's whole open quantity fits within its reservation's remaining limit; the serial number is then used up. A row without a serial number but with a batch takes the smallest of its open quantity, the remaining batch quantity and the remaining limit, and reduces the batch quantity. Each take reduces the reservation's limit, and only positive takes are returned.

**Conditions**

- Rows are processed in the order given by [E-STK-PLAN-290](/kb/rules/e-stk-plan-3/#e-stk-plan-290).

**Steps**

1. Decide the take for the row by serial number or by batch.
2. Deduct the take from the reservation limit.
3. Record it if above zero.

**Edge cases**

- A serial row is never filled from the batch quantity, even when it carries a batch.
- Quantity that fits no row is dropped without an error.
- No rounding is applied.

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

The material request form limits item and warehouse choices. The initial item query filters by company. On load it is replaced: by default stock items of the company; Customer Provided adds the customer filter; Manufacture adds manufacturing eligibility; Purchase replaces all filters with purchase-item eligibility only and Subcontracting with stock and subcontracted-item flags only, so neither of these two keeps the company filter. Row warehouse, row source warehouse and both header warehouses are limited to non-group warehouses of the company, the bill of materials list to the row item, and price lists to enabled buying lists. A new form opened from an item page with no rows gets that item as a row.

**Conditions**

- Item filters depend on the request type at the time the list is opened.

**Steps**

1. Set up accounting dimension filters and allow adding several items at once with quantity.
2. Refresh dimensions and letter head when the company changes.
3. Color the item green when stock quantity is at most ordered quantity, otherwise orange.

**Edge cases**

- Purchase and Subcontracting item lists are not filtered by company.

**Evidence** [material_request.js L9–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L9-L58) `<module>`; [material_request.js L68–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L68-L103) `<module>`; [material_request.js L130–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L130-L143) `<module>`; [material_request.js L798–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L798-L817) `<module>`; [party.js L162–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L162-L173) `<module>`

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

Choosing a header required-by date overwrites that date on every row. Loading, validating, rendering a row form and changing a row code only fill rows whose date is blank from the header date. When a row date is entered and the header has none, it is copied into the other blank rows; rows that already have a date keep it. A new row takes the header date, or otherwise the first row date. Changing the transaction date clears the header date. The transaction date is set as the earliest date offered by the header date picker.

**Conditions**

- Copying happens only when the source date is not empty.

**Steps**

1. Overwrite all rows on a header date change.
2. Fill only blank rows in every other propagation.

**Edge cases**

- The past-date restriction is only a date picker minimum, not a validation.
- Clearing the header date leaves row dates as they are.

**Evidence** [material_request.js L60–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L60-L74) `<module>`; [material_request.js L139–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L139-L157) `<module>`; [material_request.js L758–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L758-L767) `<module>`; [material_request.js L794–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L794-L796) `<module>`; [material_request.js L819–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L819-L854) `<module>`; [utils.js L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L298-L307) `<module>`; [buying.js L712–717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L712-L717) `<module>`; [material_request.js L750–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L750-L756) `<module>`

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

Draft requests offer imports from a bill of materials and from sales orders. A submitted Stopped request offers Re-open, which asks for status Submitted. Any other submitted request offers Stop while the received or the ordered percentage is below 100 at the default float precision. Create actions appear only while the ordered percentage is below 100 and depend on type: Material Transfer offers a transfer entry, an in-transit transfer and, if some row has stock quantity above picked quantity, a pick list; Material Issue offers an issue entry; Customer Provided a receipt entry; Purchase a purchase order, request for quotation and supplier quotation; Manufacture a work order; Subcontracting a subcontracted purchase order.

**Conditions**

- A pick list action exists only for Material Transfer requests.
- A successful stop or re-open reloads the form.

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

Changing a row item code clears its rate and unit, copies the header date to blank rows and fetches item details in overwrite mode. Quantity, warehouse, source warehouse and factor changes fetch without overwrite; a quantity change also warns when it is below the minimum order quantity. A successful reply replaces stock figures, minimum quantity, item name, both units, factor and stock quantity, adds description and manufacturer fields in overwrite mode, and fills any other empty field. After that, only if the row list rate still differs from the returned one, the rate is zeroed, the list rate replaced and the rate set to it.

**Conditions**

- A row without item code is not fetched.
- Quantity sent is one when the row quantity is empty; both exchange rates are sent as one and the currency is the user default.

**Steps**

1. Send item, warehouses, document type and name, buying price list, company, request type, rate, unit, factor, stock quantity and project.
2. Write fetched values directly into the row, then refresh the table.

**Edge cases**

- When the list rate was empty the reply has already filled it, so the differ test fails and the rate is whatever the empty-field fill gave.
- Item change does not clear the old list rate, so a different new list rate replaces the rate.
- Directly written values do not fire field handlers; only the rate reassignment recomputes the amount.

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

**Edge cases**

- The no-stock-items error fires only when the reply has no value at all; an empty list adds no rows and raises nothing.
- The warehouse list in the dialogue is filtered by company only, so group warehouses can be chosen.
- Added rows receive no required-by date until a later date propagation.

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

**Edge cases**

- A non-cancelled request with an unrecognised transfer status, or a submitted one ordered above 100 percent, gets no label from this function.
- Drafts fall through to the default indicator.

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

**Edge cases**

- The material request list is filtered to a request type equal to the pick purpose, so it finds requests only when the purpose is Material Transfer. It does not filter on submission state.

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

**Edge cases**

- The over-maximum quantity remains stored in the header finished quantity field although no rows are mapped.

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

### E-STK-PLAN-313 · Pick row edits

`calculation` · trigger `client` · applies to Pick List · confidence high

Choosing a row item fetches its details and sets unit and stock unit to the item stock unit, factor to one, and the actual and company stock figures. Choosing a unit fetches its conversion factor. Changing the warehouse on a row that has an item refetches both stock figures. Changing quantity or factor writes stock quantity as their product without rounding.

**Conditions**

- Warehouse refresh needs both item and warehouse.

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

- Items without batch or serial tracking open no selector.

**Formula**

Row quantity equals the absolute selected total divided by the conversion factor (one if empty); the factor is first rounded at its field precision and the quotient is not rounded.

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

**Edge cases**

- The warehouse query for the form is configured only when a company is already set at load.
- Choosing a header warehouse overwrites the warehouse on every existing row; clearing it changes nothing.

**Evidence** [stock_reconciliation.js L7–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L7-L66) `<module>`; [stock_reconciliation.js L100–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L100-L116) `<module>`; [transaction.js L3453–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3453-L3460) `<module>`; [queries.js L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L180-L187) `<module>`

---

<a id="e-stk-plan-317"></a>

### E-STK-PLAN-317 · Count editability

`defaulting` · trigger `client` · applies to Stock Reconciliation · confidence high

For an Adjustment Entry the rows table and purpose are locked. Drafts with any other purpose offer fetching items from a warehouse. On a new form, rows without a tracking bundle get the legacy serial and batch flag when the user default is one. New draft rows get the same flag under that default and inherit the header warehouse when they have none. The row bundle selector works in the inward direction.

**Conditions**

- The fetch action needs a draft that is not an Adjustment Entry.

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

- The warehouse list in the prompt is filtered by company only, so a group warehouse can be chosen.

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

**Edge cases**

- Without perpetual inventory the account and cost center lists carry no company or leaf filter, though both fields are hidden.
- The difference account is also requested on load whenever it is blank, whatever the document state.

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

**Edge cases**

- The child link handler looks for a sales order item key and only the items table, so for work orders and production plans it fills nothing.
- Production plan sub-assembly rows are offered through a link typed as the plan item child table.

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

- The unreserved flag is cleared only in the reply handler, while the dialogue is closed at once.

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

**Edge cases**

- Every document other than a production plan is released through the work order method.
- The list covers all reservations of the voucher, not only those of the table whose button was pressed.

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

Material Request is a submittable document named from the required set-once series MAT-MR-.YYYY.-. Its title field is title, list search covers status and transaction date, quick entry is on and data import is allowed. Change tracking is not switched on.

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

The Material Request schema sets these field properties. Define `transaction_date` as Date, required, excluded on copy, default Today. Define `status` as Select, choices blank, Draft, Submitted, Stopped, Cancelled, Pending, Partially Ordered, Partially Received, Ordered, Issued, Transferred, Received, read only, excluded on copy. Define `per_ordered` as Percent, read only, excluded on copy, visible when the ordered percentage is positive. Define `per_received` as Percent, read only, excluded on copy, visible when the received percentage is positive. Define `letter_head` as Link, references Letter Head, allowed after submission. Define `select_print_heading` as Link, references Print Heading, allowed after submission. Define `terms_section_break` as Section Break, collapsible, its collapse rule depending on terms. Define `tc_name` as Link, references Terms and Conditions. Define `terms` as Text Editor.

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

**Edge cases**

- The transfer status visibility tests a transit flag that this document type does not define (it is set on stock entries), so without a custom field the control stays hidden.

**Evidence** [material_request.py L45–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L45-L100) `<module>`; [material_request.json L265–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.json#L265-L370) `<module>`; [material_request.py L1445–1448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1445-L1448) `<module>`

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

**Edge cases**

- A permission row exists for level 1, but no field of the document type is assigned to that level.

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
