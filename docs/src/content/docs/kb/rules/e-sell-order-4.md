---
title: "E-SELL-ORDER: rules 361 to 437"
description: "Rule catalogue for Sales orders, quotations and related selling documents, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Sales orders, quotations and related selling documents](/kb/trade/e-sell-order/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-sell-order-361"></a>

### E-SELL-ORDER-361 · Closing an order closes its subcontracting inward orders

`automation` · trigger `client` · applies to Sales Order, Subcontracting Inward Order · confidence high

Closing a subcontracted order sets every submitted inward order of it to Closed. Holding or re-opening leaves inward orders unchanged.

**Evidence** [sales_order.py L740–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L740-L749) `SalesOrder.close_inward_orders`; [sales_order.py L724–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L724-L726) `SalesOrder.update_status`

---

<a id="e-sell-order-362"></a>

### E-SELL-ORDER-362 · Reserved quantity recomputed for affected item and warehouse pairs

`calculation` · trigger `other` · applies to Sales Order, Bin · confidence high

On submit, cancel, status change and item update the order collects the distinct stock item and warehouse pairs of its rows, using the packed rows instead of a bundle row, skips drop ship rows and stores the freshly computed reserved quantity on each bin.

**Settings**

- Selling Settings `dont_reserve_sales_order_qty_on_sales_return`

**Porting notes**

- Recompute from source documents rather than applying deltas.

**Evidence** [sales_order.py L751–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L751-L774) `SalesOrder.update_reserved_qty`; [stock_balance.py L95–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L95-L132) `get_reserved_qty`; [stock_balance.py L141–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L141-L145) `get_reserved_qty`

---

<a id="e-sell-order-363"></a>

### E-SELL-ORDER-363 · Follow up after editing a submitted order

`automation` · trigger `on_update_after_submit` · applies to Sales Order · confidence high

Updates to a submitted order first run the shared selling checks, which recompute commission and contribution unless the sales team is unchanged, then the purchase order, drop ship, supplier and delivery date checks, and afterwards the credit limit and project totals.

**Evidence** [sales_order.py L776–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L776-L780) `SalesOrder.on_update_after_submit`; [sales_order.py L782–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L782-L787) `SalesOrder.before_update_after_submit`; [selling_controller.py L85–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L85-L90) `SellingController.before_update_after_submit`

---

<a id="e-sell-order-364"></a>

### E-SELL-ORDER-364 · Supplier locked once a purchase order exists

`validation` · trigger `before_update_after_submit` · applies to Sales Order, Purchase Order · confidence high

After submit, the supplier of a row that already has ordered quantity cannot be changed. All offending rows are reported together.

**Refused when**

- Supplier cannot change because a Purchase Order already exists.

**Edge cases**

- Clearing the supplier altogether is not caught, because only rows with a supplier are examined.

**Evidence** [sales_order.py L789–804](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L789-L804) `SalesOrder.validate_supplier_after_submit`

---

<a id="e-sell-order-365"></a>

### E-SELL-ORDER-365 · Delivered quantity and percentage for drop shipments

`calculation` · trigger `other` · applies to Sales Order, Purchase Order · confidence high

For drop ship rows the delivered quantity is taken from the purchase side. The order delivery percentage is the sum over rows of delivered quantity capped at the ordered quantity, divided by total quantity, and the status is then recomputed.

**Edge cases**

- The percentage is left unchanged when the total quantity is zero.
- Over delivery on one row cannot offset another.

**Evidence** [sales_order.py L806–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L806-L818) `SalesOrder.update_delivery_status`; [purchase_order.py L682–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L682-L694) `PurchaseOrder.update_delivered_qty_in_sales_order`

---

<a id="e-sell-order-366"></a>

### E-SELL-ORDER-366 · Drop ship received quantity in the order unit

`calculation` · trigger `other` · applies to Sales Order, Purchase Order · confidence high

The delivered quantity of a drop ship row is the total received stock quantity on submitted purchase order rows linked to it, divided by the sales conversion factor and rounded.

**Evidence** [sales_order.py L820–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L820-L830) `SalesOrder.get_drop_ship_delivered_qty`

---

<a id="e-sell-order-367"></a>

### E-SELL-ORDER-367 · Picked percentage and over picking limit

`calculation` · trigger `other` · applies to Sales Order, Pick List · confidence high

Pick Lists update the order picked percentage from stock items and bundles as total picked over total stock quantity. Picking more than the ordered quantity plus the over picking allowance percentage is refused.

**Settings**

- Stock Settings `over_picking_allowance`

**Refused when**

- Picked quantity exceeds the ordered quantity plus allowance.

**Edge cases**

- The limit is on totals, so one row may be over picked while another is short.
- The stored percentage can exceed one hundred within the allowance.

**Evidence** [sales_order.py L832–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L832-L858) `SalesOrder.update_picking_status`; [pick_list.py L628–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L628-L635) `PickList.update_sales_order_picking_status`

---

<a id="e-sell-order-368"></a>

### E-SELL-ORDER-368 · Billing percentage of an order

`calculation` · trigger `other` · applies to Sales Order · confidence high

The billed percentage and billing status are derived from row billed amounts against row amounts through the shared percentage routine.

**Evidence** [sales_order.py L860–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L860-L873) `SalesOrder.update_billing_percentage`

---

<a id="e-sell-order-369"></a>

### E-SELL-ORDER-369 · Portal indicator of a Sales Order

`state` · trigger `client` · applies to Sales Order · confidence high

The portal shows the status with a color: red for Draft and Cancelled, orange for On Hold and the pending delivery or billing states, green for Completed and blue for anything else.

**Edge cases**

- Closed and To Pay fall under blue.

**Evidence** [sales_order.py L875–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L875-L887) `SalesOrder.set_indicator`

---

<a id="e-sell-order-370"></a>

### E-SELL-ORDER-370 · Delivery dates of an auto repeated order

`defaulting` · trigger `other` · applies to Sales Order · confidence high

A recurring copy moves each delivery date to the next schedule date after the reference date. If that is not after the new order date, the date is the new order date plus the original gap between order and delivery. Rows take the date of the reference row with the same item and position.

**Edge cases**

- A row with no matching reference row passes an empty date to the schedule routine.

**Open questions**

- The schedule date routine belongs to the framework and was not inspected.

**Evidence** [sales_order.py L889–920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L889-L920) `SalesOrder.on_recurring`; [sales_order.py L892–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L892-L899) `SalesOrder.on_recurring._get_delivery_date`

---

<a id="e-sell-order-371"></a>

### E-SELL-ORDER-371 · Serial number guaranteed delivery needs a serialised item with a BOM

`validation` · trigger `validate` · applies to Sales Order, Item · confidence high

A row that must be delivered by produced serial numbers needs a serialised item with an active BOM, and the same item cannot appear both with and without that option.

**Refused when**

- The same item is added both with and without the serial number guarantee, detected when the flagged row comes later.
- The item has no serial numbers.
- No active BOM exists for the item.
- The same item is added both with and without the serial number guarantee, detected when the unflagged row comes later.

**Evidence** [sales_order.py L922–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L922-L955) `SalesOrder.validate_serial_no_based_delivery`

---

<a id="e-sell-order-372"></a>

### E-SELL-ORDER-372 · Reserve flags cleared when reservation does not apply

`defaulting` · trigger `validate` · applies to Sales Order · confidence high

Reserve flags on the header and rows are cleared when reservation is disabled, and on non stock rows. With reservation disabled the serial guarantee flag is cleared too. A row with that guarantee cannot also reserve existing stock; its reserve flag is cleared with a warning, since the work order reserves the produced serials.

**Settings**

- Stock Settings `enable_stock_reservation`

**Refused when**

- Warning that the row cannot be reserved because of the serial number guarantee.

**Evidence** [sales_order.py L957–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L957-L980) `SalesOrder.validate_reserved_stock`; [stock_reservation_entry.py L889–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L889-L892) `clear_reserve_stock_if_disabled`

---

<a id="e-sell-order-373"></a>

### E-SELL-ORDER-373 · Rows with quantity still to be reserved

`calculation` · trigger `client` · applies to Sales Order · confidence high

For item rows or packed rows that have Reserve Stock set, the routine returns each row with a positive unreserved quantity.

**Edge cases**

- The result is a map of row to quantity, despite being used as a yes or no flag.

**Evidence** [sales_order.py L982–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L982-L997) `SalesOrder.has_unreserved_stock`; [sales_order.js L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L464-L472) `<module>`

---

<a id="e-sell-order-374"></a>

### E-SELL-ORDER-374 · Unreserved quantity of an order or packed row

`calculation` · trigger `other` · applies to Sales Order · confidence high

Unreserved quantity is the row quantity less what was delivered and what is already reserved, in stock units for order rows. For packed components the parent delivered quantity is converted to component units by the component to parent ratio. A residue below field precision counts as zero.

**Evidence** [sales_order.py L1223–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1223-L1248) `get_unreserved_qty`

---

<a id="e-sell-order-375"></a>

### E-SELL-ORDER-375 · Manual stock reservation requires write permission

`permission` · trigger `client` · applies to Sales Order, Stock Reservation Entry · confidence high

The public reservation action requires write permission on the order. Pick List and Purchase Receipt use an internal routine without that check.

**Porting notes**

- Authorise at the entry point of the calling document.

**Evidence** [sales_order.py L999–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L999-L1008) `SalesOrder.create_stock_reservation_entries`; [sales_order.js L425–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L425-L437) `<module>`

---

<a id="e-sell-order-376"></a>

### E-SELL-ORDER-376 · How stock reservations are created for an order

`automation` · trigger `other` · applies to Sales Order, Stock Reservation Entry · confidence high

Selected rows that are not order rows are treated as bundle components and reserved against the packed rows; a manual request uses the packed row warehouse. Order rows go to the shared reservation routine. With no selection, all order rows and all reservable packed rows are processed.

**Edge cases**

- A selection made only of components does not reserve any order row.

**Evidence** [sales_order.py L1010–1070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1010-L1070) `SalesOrder._create_stock_reservation_entries`; [pick_list.py L666–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L666-L672) `PickList.create_stock_reservation_entries`

---

<a id="e-sell-order-377"></a>

### E-SELL-ORDER-377 · Cancelling reservations of an order

`permission` · trigger `client` · applies to Sales Order, Stock Reservation Entry · confidence high

Unreserving requires write permission on the order and cancels either the listed reservation entries or all entries of the order. Order cancellation uses the same action.

**Edge cases**

- A caller without write permission on the order is blocked even when cancelling the order is what triggered it.

**Evidence** [sales_order.py L1072–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1072-L1084) `SalesOrder.cancel_stock_reservation_entries`; [sales_order.py L654–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L654-L654) `SalesOrder.on_cancel`

---

<a id="e-sell-order-378"></a>

### E-SELL-ORDER-378 · Order rows inherit the header delivery date when defaults are filled

`defaulting` · trigger `other` · applies to Sales Order · confidence high

After the shared defaulting, rows without a delivery date take the header delivery date.

**Evidence** [sales_order.py L1086–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1086-L1092) `SalesOrder.set_missing_values`

---

<a id="e-sell-order-379"></a>

### E-SELL-ORDER-379 · Reading the delivery schedule of a row

`data-model` · trigger `client` · applies to Sales Order, Delivery Schedule Item · confidence high

Returns the date, quantity and identifier of the schedule lines of one order row, earliest first. Schedule lines are separate records linked to the order and row.

**Evidence** [sales_order.py L1094–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1094-L1101) `SalesOrder.get_delivery_schedule`; [sales_order.js L652–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L652-L660) `<module>`

---

<a id="e-sell-order-380"></a>

### E-SELL-ORDER-380 · Creating a delivery schedule for an order row

`validation` · trigger `client` · applies to Sales Order, Delivery Schedule Item · confidence high

With write permission on the order, the schedule lines of one of its rows are saved. Item, unit, conversion factor and warehouse come from the stored row, not from the request. The total scheduled quantity cannot exceed the row quantity. Existing lines of that row are updated, others created, and lines of the row not sent are deleted.

**Refused when**

- The row does not belong to the order.
- Scheduled quantity exceeds the item quantity.

**Edge cases**

- A total below the row quantity is accepted.
- An empty list saves nothing and deletes nothing.
- The server does not require a date or a positive quantity; the dialog does.

**Porting notes**

- Validate dates and positive quantities on the server.

**Evidence** [sales_order.py L1103–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1103-L1154) `SalesOrder.create_delivery_schedule`; [sales_order.js L697–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L697-L729) `<module>`

---

<a id="e-sell-order-381"></a>

### E-SELL-ORDER-381 · Row delivery date follows the earliest schedule line

`automation` · trigger `client` · applies to Sales Order · confidence high

After the schedule is saved, the row takes the earliest scheduled date and the order is saved, which runs its normal checks. With no dated line nothing is saved.

**Edge cases**

- Saving the order applies the header date rules to the new row date.

**Evidence** [sales_order.py L1155–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1155-L1159) `SalesOrder.create_delivery_schedule`; [sales_order.py L1161–1168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1161-L1168) `SalesOrder.update_delivery_date_based_on_schedule`

---

<a id="e-sell-order-382"></a>

### E-SELL-ORDER-382 · Schedules rescaled when an ordered row changes

`automation` · trigger `other` · applies to Sales Order, Delivery Schedule Item · confidence high

When Update Items changes the quantity, unit or conversion factor of a row, its schedule lines are walked from the earliest and each keeps as much of the new quantity as it had. Lines left with nothing are deleted and the others take the new unit, factor, warehouse and stock quantity.

**Edge cases**

- An increased row quantity is not added to any line; the excess stays unscheduled.

**Evidence** [sales_order.py L1170–1206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1170-L1206) `SalesOrder.sync_schedule_with_item`; [accounts_controller.py L5371–5374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5371-L5374) `update_child_qty_rate`

---

<a id="e-sell-order-383"></a>

### E-SELL-ORDER-383 · Portal list settings for Sales Orders

`data-model` · trigger `client` · applies to Sales Order · confidence high

The customer portal list of orders uses the shared contact based list with sidebar and search, without breadcrumbs, using the generic list template.

**Evidence** [sales_order.py L1251–1265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1251-L1265) `get_list_context`

---

<a id="e-sell-order-384"></a>

### E-SELL-ORDER-384 · Optional delivery date cut off in bulk delivery creation

`integration` · trigger `client` · applies to Sales Order, Delivery Note · confidence high

When the setting is on, bulk Delivery Note creation from the order list first asks for a date, by default tomorrow, and passes it so only rows due up to that date are delivered.

**Settings**

- Selling Settings `enable_cutoff_date_on_bulk_delivery_note_creation`

**Evidence** [sales_order.py L1268–1270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1268-L1270) `is_enable_cutoff_date_on_bulk_delivery_note_creation`; [sales_order_list.js L88–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_list.js#L88-L123) `<module>`

---

<a id="e-sell-order-385"></a>

### E-SELL-ORDER-385 · Bulk close and re-open of orders

`permission` · trigger `client` · applies to Sales Order · confidence high

The list action accepts posted order names. It needs write permission on Sales Order and submit permission on each order. Close applies to submitted orders that are neither Cancelled nor Closed and are not fully delivered and billed; any other requested value re-opens submitted orders that are Closed. Messages raised during the run are cleared.

**Refused when**

- A name that is not a text value is rejected.

**Edge cases**

- Ineligible orders are skipped without a report.
- A refusal on one order aborts the whole request.
- Blanket orders are updated again even for skipped submitted orders.

**Porting notes**

- Report the outcome per order to the user.

**Evidence** [sales_order.py L1273–1296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1273-L1296) `close_or_unclose_sales_orders`; [sales_order_list.js L71–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_list.js#L71-L80) `<module>`

---

<a id="e-sell-order-386"></a>

### E-SELL-ORDER-386 · Already requested quantity per order row

`data-model` · trigger `other` · applies to Sales Order, Material Request · confidence high

The requested quantity is taken from each order row, or for an enabled product bundle from each of its packed rows.

**Edge cases**

- A bundle that has been disabled after ordering is read by its parent row only, so requests made for its components are not counted by this helper.

**Evidence** [sales_order.py L1299–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1299-L1315) `get_requested_item_qty`

---

<a id="e-sell-order-387"></a>

### E-SELL-ORDER-387 · Material Request from a Sales Order

`integration` · trigger `client` · applies to Sales Order, Material Request · confidence high

A submitted order can be mapped to an unsaved Material Request. Ordinary rows are taken when not an enabled product bundle and quantity remains; bundles are requested through their packed components. An empty result is refused.

**Refused when**

- A Material Request already covers the ordered quantity.

**Edge cases**

- Packed rows keep the ratio stored on the order, so later bundle edits do not change the pending quantity.
- A packed row of a disabled bundle and its parent row can both qualify.

**Porting notes**

- Freeze bundle composition on the order.

**Evidence** [sales_order.py L1318–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1318-L1416) `make_material_request`; [sales_order.py L1337–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1337-L1352) `make_material_request.get_remaining_packed_item_qty`

---

<a id="e-sell-order-388"></a>

### E-SELL-ORDER-388 · Values of Material Request lines made from an order

`calculation` · trigger `client` · applies to Material Request, Sales Order · confidence high

Each line takes the remaining quantity, the stock quantity by conversion factor, the order project, the current warehouse stock and the rate from the buying price list in Buying Settings. Amount is quantity times rate. Terms are dropped unless the terms template is marked for buying.

**Settings**

- Buying Settings `buying_price_list`

**Edge cases**

- The sales order rate is not carried over.
- With no price found the rate is zero.

**Evidence** [sales_order.py L1354–1382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1354-L1382) `make_material_request`; [sales_order.py L1322–1325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1322-L1325) `make_material_request`; [sales_order.py L1322–1325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1322-L1325) `make_material_request.postprocess`; [sales_order.py L1354–1382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1354-L1382) `make_material_request.update_item`

---

<a id="e-sell-order-389"></a>

### E-SELL-ORDER-389 · Project created from a Sales Order

`integration` · trigger `client` · applies to Sales Order, Project · confidence high

A submitted order maps to an unsaved Project named after the order, linked to it, with estimated costing from the base grand total and total sales amount from the net total. The type is External when that project type exists.

**Edge cases**

- The estimated cost is set from the sales value in company currency, while sales amount uses the net total in order currency.

**Porting notes**

- Keep revenue and cost estimates separate and in one currency.

**Evidence** [sales_order.py L1419–1444](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1419-L1444) `make_project`; [sales_order.py L1421–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1421-L1424) `make_project.postprocess`

---

<a id="e-sell-order-390"></a>

### E-SELL-ORDER-390 · Reserved serial and batch numbers carried to a delivery row

`integration` · trigger `other` · applies to Sales Order, Delivery Note · confidence high

Reserved serial and batch numbers are written into the row fields when the system uses those fields and fewer than two batches are involved. Otherwise a new serial and batch bundle is created for the row.

**Settings**

- Stock Settings `use_serial_batch_fields`

**Edge cases**

- Building a bundle saves a new record while the delivery is still an unsaved draft.

**Evidence** [sales_order.py L1447–1463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1447-L1463) `set_reserved_serial_batch`

---

<a id="e-sell-order-391"></a>

### E-SELL-ORDER-391 · Reserved serials for bundle components

`integration` · trigger `other` · applies to Sales Order, Delivery Note · confidence high

For each packed row paired with an order packed row, reservations of that row in the same warehouse that are serial or batch based are carried to it. Quantity based reservations leave the row unchanged.

**Evidence** [sales_order.py L1466–1474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1466-L1474) `set_serial_batch_for_bundle_reservation`; [sales_order.py L1645–1648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1645-L1648) `make_delivery_note`

---

<a id="e-sell-order-392"></a>

### E-SELL-ORDER-392 · Delivery Note from a Sales Order takes the pending quantity

`integration` · trigger `client` · applies to Sales Order, Delivery Note · confidence high

A submitted order maps each row that still has undelivered quantity not already in the target and is not supplier delivered. Quantity is ordered less delivered less already mapped; zero quantity unit price rows are taken once with zero quantity. The cost center comes from the project, then item defaults, then item group defaults.

**Edge cases**

- Quantities in draft Delivery Notes other than the target are not subtracted.
- The cost center is set only when item defaults exist.

**Evidence** [sales_order.py L1495–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1495-L1513) `make_delivery_note`; [sales_order.py L1553–1575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1553-L1575) `make_delivery_note`; [sales_order.py L1510–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1510-L1513) `make_delivery_note.select_item`; [sales_order.py L1562–1575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1562-L1575) `make_delivery_note.update_item`

---

<a id="e-sell-order-393"></a>

### E-SELL-ORDER-393 · Delivery date filters when delivering

`validation` · trigger `client` · applies to Sales Order, Delivery Note · confidence high

Rows can be limited to a list of delivery dates or to dates up to a cut off date. In bulk creation, when nothing qualifies, no document is returned.

**Edge cases**

- A row without a delivery date passes the cut off filter but not the date list.
- Rows with stock reservations are left out of the ordinary mapping in reserved stock mode.

**Evidence** [sales_order.py L1541–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1541-L1552) `make_delivery_note`; [sales_order.py L1640–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1640-L1643) `make_delivery_note`; [sales_order.py L1541–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1541-L1557) `make_delivery_note.condition`

---

<a id="e-sell-order-394"></a>

### E-SELL-ORDER-394 · Delivering reserved stock

`integration` · trigger `client` · applies to Sales Order, Delivery Note, Stock Reservation Entry · confidence high

In reserved stock mode, rows holding reservations are added once per reservation, oldest first, with the undelivered reserved quantity converted to the sales unit, the reserved warehouse and its serial or batch numbers. Reservations not belonging to an order row are kept for the packed components.

**Edge cases**

- Rows without any reservation are still mapped with their normal pending quantity.
- The row filter from the dialog is not applied to reservation rows.

**Evidence** [sales_order.py L1491–1493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1491-L1493) `make_delivery_note`; [sales_order.py L1592–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1592-L1638) `make_delivery_note`; [stock_reservation_entry.py L1294–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1294-L1305) `get_sre_details_for_voucher`

---

<a id="e-sell-order-395"></a>

### E-SELL-ORDER-395 · Defaults applied to a mapped Delivery Note

`defaulting` · trigger `client` · applies to Delivery Note, Sales Order · confidence high

After mapping, the note fills missing values, purchase order numbers, totals and serial settings, takes the company address of the order or the company default, and rebuilds packed items. Pricing rules can be switched off by the caller, and item mapping can be skipped entirely, as when another source supplies the rows.

**Edge cases**

- Taxes and sales team are copied with the header; taxes are reset from the source.

**Evidence** [sales_order.py L1515–1539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1515-L1539) `make_delivery_note`; [sales_order.py L1483–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1483-L1489) `make_delivery_note`; [sales_order.py L1577–1587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1577-L1587) `make_delivery_note`; [sales_order.py L1515–1539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1515-L1539) `make_delivery_note.set_missing_values`

---

<a id="e-sell-order-396"></a>

### E-SELL-ORDER-396 · Billable quantity after returns

`calculation` · trigger `other` · applies to Sales Order, Sales Invoice · confidence high

The billable quantity is the ordered quantity reduced by returns that were not already covered by credit notes, but not below what is delivered again, and never above the ordered quantity.

**Evidence** [sales_order.py L1653–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1653-L1658) `get_qty_net_of_returns`; [sales_order.py L1728–1728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1728-L1728) `make_sales_invoice`

---

<a id="e-sell-order-397"></a>

### E-SELL-ORDER-397 · Sales Invoice from a Sales Order: which rows are taken

`integration` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

A submitted order maps to an unsaved Sales Invoice. A zero quantity row of a unit price order is taken when not already in the target. Any other row needs a non zero quantity and either a pending quantity above zero with a zero base amount or amount still within the over billing allowance, or a fully billed quantity whose billed amount is still below the row amount.

**Edge cases**

- The order payment terms template is not copied.
- The mapper itself does not reject Closed or On Hold orders; the dialog filters them out.

**Porting notes**

- Track billable state by both quantity and amount.

**Evidence** [sales_order.py L1848–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1848-L1890) `make_sales_invoice`; [sales_order.py L1668–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1668-L1678) `make_sales_invoice`; [sales_invoice.js L360–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L360-L376) `<module>`

---

<a id="e-sell-order-398"></a>

### E-SELL-ORDER-398 · Amount headroom for billing uses the over billing allowance

`calculation` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

A row still has amount headroom when the absolute billed amount is below the absolute row amount raised by the over billing allowance of the item, or the Accounts Settings allowance when the item has none. Absolute values make it work for negative rows.

**Settings**

- Accounts Settings `over_billing_allowance`

**Evidence** [sales_order.py L1683–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1683-L1692) `make_sales_invoice.is_amount_billable`; [sales_order.py L1680–1681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1680-L1681) `make_sales_invoice.is_unit_price_row`; [status_updater.py L950–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L950-L966) `get_allowance_for`

---

<a id="e-sell-order-399"></a>

### E-SELL-ORDER-399 · Already invoiced and returned quantity per order row

`data-model` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

Billed quantity of each order row is the sum of submitted invoice row stock quantities converted to the order unit. A second figure, the credit note returned quantity, is the negated sum over returns that both update stock and update the billed amount on the order.

**Edge cases**

- Draft invoices are not counted.

**Evidence** [sales_order.py L1694–1723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1694-L1723) `make_sales_invoice.get_invoiced_qty_by_item`; [sales_order.py L2634–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2634-L2640) `get_credit_note_return_criterion`

---

<a id="e-sell-order-400"></a>

### E-SELL-ORDER-400 · Pending invoice quantity of an order row

`calculation` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

Pending quantity is the order quantity net of returns not already covered by credit notes, less submitted billed quantity and less quantity already in the target invoice, rounded to the quantity precision and never below zero.

**Evidence** [sales_order.py L1725–1733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1725-L1733) `make_sales_invoice.get_pending_qty`; [sales_order.py L1653–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1653-L1658) `get_qty_net_of_returns`

---

<a id="e-sell-order-401"></a>

### E-SELL-ORDER-401 · Rows billed by quantity but short on amount stay billable

`validation` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

A row not yet in the target whose quantity is fully billed, ignoring returns, is still offered when the absolute billed amount is below the absolute row amount.

**Edge cases**

- No over billing allowance applies to this test.
- The resulting invoice row has the remaining amount and a pending quantity that can be zero.

**Evidence** [sales_order.py L1735–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1735-L1741) `make_sales_invoice.is_qty_billed_below_amount`

---

<a id="e-sell-order-402"></a>

### E-SELL-ORDER-402 · Values of invoice rows made from an order

`calculation` · trigger `client` · applies to Sales Invoice, Sales Order · confidence high

Each row takes amount as order amount less billed amount, with a zero amount unit price row left at zero, base amount by the order exchange rate, and the pending quantity, or zero quantity for unit price rows. The cost center comes from the project and is then replaced by the item or item group selling cost center when one exists. The deferred revenue flag comes from the item.

**Edge cases**

- An item selling cost center wins over the project cost center.
- The later total calculation derives the final amount from rate and quantity.

**Evidence** [sales_order.py L1779–1801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1779-L1801) `make_sales_invoice.update_item`; [sales_order.py L1803–1806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1803-L1806) `make_sales_invoice.select_item`

---

<a id="e-sell-order-403"></a>

### E-SELL-ORDER-403 · Header values of an invoice made from an order

`defaulting` · trigger `client` · applies to Sales Invoice, Sales Order · confidence high

The invoice fills missing values, purchase order numbers, totals and serial settings, takes the order company address or the company default, redeems the order loyalty points for a Shopping Cart order and sets the receivable account of the customer. Advances are pulled when automatic allocation is on, packed items rebuilt and reserved serials carried to components.

**Evidence** [sales_order.py L1756–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1756-L1777) `make_sales_invoice.set_missing_values`; [sales_order.py L1743–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1743-L1754) `make_sales_invoice.postprocess`

---

<a id="e-sell-order-404"></a>

### E-SELL-ORDER-404 · Unbilled raw materials added for subcontracted orders

`integration` · trigger `client` · applies to Sales Invoice, Sales Order, Subcontracting Inward Order · confidence high

For a subcontracted order, materials of submitted inward orders that the company supplies itself are appended as invoice lines. The quantity is the larger of required and consumed less already billed, only when positive, and the invoice is marked as containing subcontracted lines.

**Evidence** [sales_order.py L1808–1846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1808-L1846) `make_sales_invoice.add_self_rm`; [sales_order.py L1892–1893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1892-L1893) `make_sales_invoice`

---

<a id="e-sell-order-405"></a>

### E-SELL-ORDER-405 · Payment schedule and callers of order invoicing

`automation` · trigger `other` · applies to Sales Invoice, Sales Order · confidence high

When Accounts Settings fetches payment terms automatically the mapped invoice builds its schedule. Besides the user action, a payment request can create, insert and submit such an invoice with permission checks bypassed and advances allocated.

**Settings**

- Accounts Settings `automatically_fetch_payment_terms`

**Open questions**

- Pick List and bulk creation also use this mapper; their rules belong to those documents.

**Evidence** [sales_order.py L1895–1901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1895-L1901) `make_sales_invoice`; [sales_order.py L1662–1667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1662-L1667) `make_sales_invoice`; [payment_request.py L396–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L396-L402) `PaymentRequest.make_invoice`

---

<a id="e-sell-order-406"></a>

### E-SELL-ORDER-406 · Maintenance schedule offered once per order

`integration` · trigger `client` · applies to Sales Order, Maintenance Schedule · confidence high

A submitted order maps to an unsaved Maintenance Schedule only while no submitted schedule refers to the order. All rows are copied.

**Edge cases**

- When a submitted schedule exists, the routine fails with an internal error because no result was assigned, not with a clear message.

**Porting notes**

- Return an explicit message when a schedule already exists.

**Evidence** [sales_order.py L1904–1927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1904-L1927) `make_maintenance_schedule`; [sales_order.js L1640–1645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1640-L1645) `<module>`

---

<a id="e-sell-order-407"></a>

### E-SELL-ORDER-407 · Maintenance visit offered until one is fully completed

`integration` · trigger `client` · applies to Sales Order, Maintenance Visit · confidence high

A submitted order maps to an unsaved Maintenance Visit, with rows linked back by previous document name and type, unless a submitted fully completed visit already refers to it.

**Edge cases**

- Partly completed visits do not block new ones.
- When blocked, the routine fails with an internal error instead of a message.

**Evidence** [sales_order.py L1930–1954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1930-L1954) `make_maintenance_visit`

---

<a id="e-sell-order-408"></a>

### E-SELL-ORDER-408 · Delivery calendar of orders

`data-model` · trigger `client` · applies to Sales Order · confidence high

The calendar lists distinct order, customer, statuses and row delivery date for rows due within the requested range, on draft and submitted orders that do not skip delivery, filtered by the user record permissions. Users with only select permission are refused.

**Refused when**

- Not permitted for users with select permission only.

**Edge cases**

- One entry appears per distinct delivery date of an order.
- Entries are not all day and are not converted to the user time zone.

**Evidence** [sales_order.py L1957–1997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1957-L1997) `get_events`

---

<a id="e-sell-order-409"></a>

### E-SELL-ORDER-409 · Purchase Orders from a Sales Order: selection and grouping

`integration` · trigger `client` · applies to Sales Order, Purchase Order · confidence high

With read permission on the order, each selected entry must match exactly one order row, by row name or else item code. The chosen supplier of each row decides the grouping, and one Purchase Order is built per supplier from the submitted order. Without a selection nothing happens.

**Refused when**

- The selection does not identify a single order row.

**Edge cases**

- A row selected twice keeps the last supplier.
- An item code on several rows is refused unless the row name is sent.

**Porting notes**

- Send row identifiers, not item codes.

**Evidence** [sales_order.py L2000–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2000-L2010) `make_purchase_order`; [sales_order.py L2081–2102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2081-L2102) `make_purchase_order`; [sales_order.js L1755–1782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1755-L1782) `<module>`

---

<a id="e-sell-order-410"></a>

### E-SELL-ORDER-410 · Which rows and quantities go to each Purchase Order

`calculation` · trigger `client` · applies to Sales Order, Purchase Order · confidence high

An order row goes to a supplier when it was selected for that supplier, still has quantity to order and is not an enabled product bundle. Quantity to order is the row quantity less the stock quantity on submitted purchase orders divided by the conversion factor. Packed components of a selected bundle row go when their ordered quantity is below their quantity.

**Edge cases**

- Draft purchase orders are not deducted, so repeating the action can create duplicates.

**Evidence** [sales_order.py L2070–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2070-L2079) `make_purchase_order.filter_items`; [sales_order.py L2137–2159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2137-L2159) `make_purchase_order`; [utils.py L199–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L199-L214) `get_qty_to_order`; [sales_order.py L2189–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2189-L2190) `is_product_bundle`

---

<a id="e-sell-order-411"></a>

### E-SELL-ORDER-411 · Purchase Order line values from the order

`calculation` · trigger `client` · applies to Purchase Order, Sales Order · confidence high

Order row lines take the quantity to order, stock quantity, project and a required date that is the row delivery date but never before today. Sales rates, discounts, margins, tax templates and pricing rules are not copied. Packed component lines take quantity less ordered quantity and do copy the packed row rate.

**Evidence** [sales_order.py L2061–2065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2061-L2065) `make_purchase_order.update_item`; [sales_order.py L2067–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2067-L2068) `make_purchase_order.update_item_for_packed_item`; [sales_order.py L2113–2133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2113-L2133) `make_purchase_order`; [sales_order.py L2137–2154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2137-L2154) `make_purchase_order`

---

<a id="e-sell-order-412"></a>

### E-SELL-ORDER-412 · Purchase Order header built for a supplier

`defaulting` · trigger `client` · applies to Purchase Order, Sales Order · confidence high

The header takes the supplier, its currency and buying exchange rate against the company currency, and the supplier price list and payment terms when set. Discounts, shipping rule, terms, incoterm and payment schedule are blanked. With any drop ship line the order shipping address, or else the customer address, and customer contacts are copied; otherwise the customer is blanked.

**Evidence** [sales_order.py L2012–2039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2012-L2039) `make_purchase_order.set_missing_values`; [sales_order.py L2041–2059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2041-L2059) `make_purchase_order.set_missing_values`; [sales_order.py L2108–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2108-L2112) `make_purchase_order`

---

<a id="e-sell-order-413"></a>

### E-SELL-ORDER-413 · Purchase Orders with a supplier are saved as drafts

`automation` · trigger `client` · applies to Purchase Order, Sales Order · confidence high

Each built Purchase Order with a supplier is inserted immediately as a draft and the list is returned; one without a supplier is returned unsaved.

**Edge cases**

- A later failure aborts the request and the earlier inserts with it.

**Evidence** [sales_order.py L2165–2170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2165-L2170) `make_purchase_order`

---

<a id="e-sell-order-414"></a>

### E-SELL-ORDER-414 · Required date of bundle component purchase lines

`defaulting` · trigger `client` · applies to Purchase Order, Sales Order · confidence high

Purchase lines belonging to a product bundle take the delivery date of the order row with the bundle item, never before today.

**Edge cases**

- When the bundle item appears on several rows, the last row read supplies the date.

**Evidence** [sales_order.py L2173–2186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2173-L2186) `set_delivery_date`

---

<a id="e-sell-order-415"></a>

### E-SELL-ORDER-415 · Product bundle test used by order routines

`data-model` · trigger `other` · applies to Sales Order · confidence high

An item counts as a product bundle only when an enabled Product Bundle exists with the item as its name.

**Evidence** [sales_order.py L2189–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2189-L2190) `is_product_bundle`

---

<a id="e-sell-order-416"></a>

### E-SELL-ORDER-416 · Creating Work Orders from a Sales Order

`automation` · trigger `client` · applies to Sales Order, Work Order · confidence high

With read permission on the order, one draft Work Order is inserted per chosen line with its BOM, quantity, warehouse and order row link, operations are filled from the BOM and it is saved again with mandatory checks off. The names are returned.

**Refused when**

- A BOM must be selected for the item.
- A quantity must be selected for the item.

**Edge cases**

- The order status and pending quantity are not rechecked here.
- Item code, warehouse and quantity come from the request.

**Porting notes**

- Validate the requested lines against the order on the server.

**Evidence** [sales_order.py L2193–2224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2193-L2224) `make_work_orders`

---

<a id="e-sell-order-417"></a>

### E-SELL-ORDER-417 · Production Plan started from a Sales Order

`integration` · trigger `client` · applies to Sales Order, Production Plan · confidence high

With read permission on the order and create permission on Production Plan, an unsaved plan is prepared for the order. The order must be among those open for production: submitted, not Stopped or Closed, same company, with a row not fully delivered and not fully planned. Loading its items must yield something to produce.

**Refused when**

- The order is not available for production.
- No producible items were found for the order.

**Edge cases**

- On Hold orders are not excluded by the open order test.

**Evidence** [sales_order.py L2227–2257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2227-L2257) `make_production_plan`; [production_plan.py L2315–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2315-L2328) `get_sales_orders`; [sales_order.js L1412–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1412-L1417) `<module>`

---

<a id="e-sell-order-418"></a>

### E-SELL-ORDER-418 · Status change request validation

`validation` · trigger `client` · applies to Sales Order · confidence high

The status action is a POST that accepts only Draft, On Hold or Closed, requires submit permission on the order and a submitted order, then runs the order status change.

**Refused when**

- The requested status is not allowed.
- Only a submitted order can be put on hold, closed or re-opened.

**Evidence** [sales_order.py L2260–2269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2260-L2269) `update_status`; [sales_order.js L1878–1891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1878-L1891) `<module>`

---

<a id="e-sell-order-419"></a>

### E-SELL-ORDER-419 · Raw material purchase request for an order

`automation` · trigger `client` · applies to Sales Order, Material Request · confidence high

With write permission on Sales Order, the chosen finished goods are exploded into raw materials by the production planning routine. A Purchase type Material Request is inserted and immediately submitted with one line per material, dated today plus the item lead time, in the warehouse chosen for its parent item or else the planned one.

**Refused when**

- Not permitted without write permission on Sales Order.
- Nothing is created when materials are already available.

**Edge cases**

- The permission test is on the document type, not on the specific order.
- The line description is replaced by the item name when either description is empty.

**Porting notes**

- Check permission on the order itself and on creating and submitting the request.

**Evidence** [sales_order.py L2272–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2272-L2295) `make_raw_material_request`; [sales_order.py L2297–2330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2297-L2330) `make_raw_material_request`; [sales_order.js L1522–1533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1522-L1533) `<module>`

---

<a id="e-sell-order-420"></a>

### E-SELL-ORDER-420 · Inter company purchase order from an order

`integration` · trigger `client` · applies to Sales Order, Purchase Order · confidence high

The internal customer action delegates to the shared inter company mapper with the Sales Order as source.

**Edge cases**

- Validation and field mapping live in the shared routine.

**Evidence** [sales_order.py L2333–2337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2333-L2337) `make_inter_company_purchase_order`; [sales_order.js L1654–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1654-L1659) `<module>`

---

<a id="e-sell-order-421"></a>

### E-SELL-ORDER-421 · Pick List from a Sales Order

`integration` · trigger `client` · applies to Sales Order, Pick List · confidence high

A submitted order without open stock reservations maps to an unsaved Pick List for delivery, carrying the set warehouse as parent warehouse. Unless picking manually, stock locations are filled straight away.

**Conditions**

- No open stock reservation exists for the order.

**Edge cases**

- Reserved stock blocks the whole action, including reservations on bundle components.

**Evidence** [sales_order.py L2340–2352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2340-L2352) `create_pick_list`; [sales_order.py L2415–2453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2415-L2453) `create_pick_list`; [sales_order.js L1283–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1283-L1288) `<module>`

---

<a id="e-sell-order-422"></a>

### E-SELL-ORDER-422 · Order rows offered for picking

`validation` · trigger `client` · applies to Sales Order, Pick List · confidence high

A row is picked when not fully delivered, not supplier delivered, not an enabled product bundle and with stock quantity left to pick. Quantity is computed in stock units and converted back, and current warehouse and company stock are attached.

**Evidence** [sales_order.py L2407–2413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2407-L2413) `create_pick_list.should_pick_order_item`; [sales_order.py L2393–2401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2393-L2401) `create_pick_list.update_item_quantity`

---

<a id="e-sell-order-423"></a>

### E-SELL-ORDER-423 · Stock quantity left to pick

`calculation` · trigger `client` · applies to Sales Order, Pick List · confidence high

Left to pick is the row stock quantity less the picked quantity and less any delivery made without a pick list, so deliveries from pick lists are not counted twice. The result is rounded to the pick line precision.

**Evidence** [sales_order.py L2354–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2354-L2356) `create_pick_list.get_qty_to_pick`; [sales_order.py L2388–2391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2388-L2391) `create_pick_list.get_item_stock_qty_to_pick`

---

<a id="e-sell-order-424"></a>

### E-SELL-ORDER-424 · Delivery already covered by pick lists

`data-model` · trigger `client` · applies to Sales Order, Pick List · confidence high

From submitted pick rows with a delivery, the covered quantity per order row or component row is the sum of the smaller of delivered and picked quantity.

**Edge cases**

- Delivery above the picked quantity is not treated as picked.

**Evidence** [sales_order.py L2456–2469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2456-L2469) `get_qty_delivered_by_pick_lists`

---

<a id="e-sell-order-425"></a>

### E-SELL-ORDER-425 · Bundle components offered for picking

`validation` · trigger `client` · applies to Sales Order, Pick List · confidence high

A component is picked only while its parent row is warehouse delivered and not fully delivered, and the component has quantity left. The pick line uses stock units with a conversion factor of one.

**Edge cases**

- Components of a supplier delivered bundle are never picked.

**Evidence** [sales_order.py L2358–2367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2358-L2367) `create_pick_list.should_pick_packed_item`; [sales_order.py L2403–2405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2403-L2405) `create_pick_list.update_packed_item_qty`

---

<a id="e-sell-order-426"></a>

### E-SELL-ORDER-426 · Surplus on a repeated component covers its other rows

`calculation` · trigger `client` · applies to Sales Order, Pick List · confidence high

When the same component appears several times under one row, each balance is quantity less picked less delivery without a pick list, with delivery apportioned by the parent delivered share. Over picked balances are totalled and absorbed by the following rows in order.

**Evidence** [sales_order.py L2369–2378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2369-L2378) `create_pick_list.get_packed_qty_to_pick`; [sales_order.py L2380–2386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2380-L2386) `create_pick_list.get_packed_row_balance`

---

<a id="e-sell-order-427"></a>

### E-SELL-ORDER-427 · Produced quantity on an order row follows its Work Orders

`automation` · trigger `other` · applies to Sales Order, Work Order · confidence high

The produced quantity of an order row is rewritten as the sum over its submitted Work Orders.

**Edge cases**

- During a data patch a zero total is not written.
- Called from Work Order processing.

**Evidence** [sales_order.py L2472–2487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2472-L2487) `update_produced_qty_in_so_item`

---

<a id="e-sell-order-428"></a>

### E-SELL-ORDER-428 · Items offered for Work Order or raw material request

`calculation` · trigger `client` · applies to Sales Order, Work Order · confidence high

With read permission, order rows and packed rows that have a default BOM and are not bundle parents are offered. Pending quantity is stock quantity less what submitted Work Orders already count against the row; for raw material requests it is the whole quantity. When nothing is pending, the overproduction percentage of the quantity is offered.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_sales_order`

**Edge cases**

- A negative pending quantity is not replaced and the row is left out.
- Without an order name nothing is returned.

**Evidence** [sales_order.py L2490–2514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2490-L2514) `get_work_order_items`; [sales_order.py L2516–2557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2516-L2557) `get_work_order_items`; [sales_order.js L1292–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1292-L1309) `<module>`

---

<a id="e-sell-order-429"></a>

### E-SELL-ORDER-429 · Reservation feature flag for the order form

`permission` · trigger `client` · applies to Sales Order · confidence high

The form asks whether stock reservation is enabled and, on a draft order that is not subcontracted, unticks and hides the reservation fields when it is not.

**Settings**

- Stock Settings `enable_stock_reservation`

**Evidence** [sales_order.py L2560–2562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2560-L2562) `get_stock_reservation_status`; [sales_order.js L150–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L150-L163) `<module>`

---

<a id="e-sell-order-430"></a>

### E-SELL-ORDER-430 · Subcontracting inward order requires remaining quantity

`validation` · trigger `client` · applies to Sales Order, Subcontracting Inward Order · confidence high

The action is refused for a Closed or On Hold order, and when no row has stock quantity above its subcontracted quantity.

**Refused when**

- The order is fully subcontracted.

**Evidence** [sales_order.py L2565–2571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2565-L2571) `make_subcontracting_inward_order`; [sales_order.py L2574–2581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2574-L2581) `is_so_fully_subcontracted`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`

---

<a id="e-sell-order-431"></a>

### E-SELL-ORDER-431 · Subcontracting inward order mapped from an order

`integration` · trigger `client` · applies to Sales Order, Subcontracting Inward Order · confidence high

A submitted order maps to an unsaved inward order whose service lines are the rows with quantity not yet subcontracted; any previously loaded item tables are discarded first. The customer warehouse is preset only when the customer has exactly one enabled, non rejected warehouse, and the item table is then generated.

**Edge cases**

- Quantities and totals are left for the target document to compute.

**Evidence** [sales_order.py L2599–2631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2599-L2631) `get_mapped_subcontracting_inward_order`; [sales_order.py L2585–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2585-L2597) `get_mapped_subcontracting_inward_order.post_process`

---

<a id="e-sell-order-432"></a>

### E-SELL-ORDER-432 · Server query criteria for billed and pending quantity

`calculation` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

Order lists for invoicing repeat the mapper test in the database. A row has pending quantity when ordered less billed is above zero and either ordered less net returns less billed, or delivered less billed, is above zero. It is short on amount when quantity is fully billed but the billed amount is below the row amount.

**Edge cases**

- Quantity already in the unsaved target is unknown to these queries.
- These criteria must be kept in step with the mapper.

**Porting notes**

- Define billable once and reuse it for listing and mapping.

**Evidence** [sales_order.py L2643–2653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2643-L2653) `get_billed_qty_query`; [sales_order.py L2656–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2656-L2682) `get_pending_qty_criterion`; [sales_order.py L2685–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2685-L2690) `get_qty_billed_below_amount_criterion`

---

<a id="e-sell-order-433"></a>

### E-SELL-ORDER-433 · Row level test for a potentially billable order

`validation` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

A row qualifies when it is a zero quantity row of a unit price order, or when it has non zero quantity and either amount headroom with pending quantity or a billed quantity short on amount. Headroom uses the item over billing allowance when not zero, else the global one, and is automatic for a zero base amount.

**Settings**

- Accounts Settings `over_billing_allowance`

**Edge cases**

- A unit price row qualifies permanently.

**Evidence** [sales_order.py L2693–2710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2693-L2710) `get_potentially_billable_item_criterion`

---

<a id="e-sell-order-434"></a>

### E-SELL-ORDER-434 · Billable flag for the order form

`data-model` · trigger `on_load` · applies to Sales Order · confidence high

An order has something to bill when at least one of its rows passes the billable row test; the answer is sent with the order form.

**Evidence** [sales_order.py L2713–2729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2713-L2729) `has_potentially_billable_items`; [sales_order.py L260–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L260-L264) `SalesOrder.onload`

---

<a id="e-sell-order-435"></a>

### E-SELL-ORDER-435 · Search of orders that can still be invoiced

`data-model` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

The invoice dialog lists distinct orders with a billable row, honouring user permissions and the dialog filters of submitted, not Closed or On Hold, same company and, for subcontracted invoices, subcontracted orders. Text matches the name, title and searchable text fields. Oldest orders come first, with paging.

**Evidence** [sales_order.py L2732–2779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2732-L2779) `get_potentially_billable_sales_orders`; [sales_invoice.js L350–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L350-L358) `<module>`

---

<a id="e-sell-order-436"></a>

### E-SELL-ORDER-436 · Dashboard links of a Sales Order

`data-model` · trigger `client` · applies to Sales Order · confidence high

The order dashboard links delivery, payment, journal, repeat, maintenance visit and reservation records through their own reference fields, the rest through sales_order, and shows source quotation, BOM, blanket order and purchase order from row links.

**Evidence** [sales_order_dashboard.py L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_dashboard.py#L4-L42) `get_data`

---

<a id="e-sell-order-437"></a>

### E-SELL-ORDER-437 · Item and warehouse index on order rows

`data-model` · trigger `other` · applies to Sales Order Item · confidence high

Order rows are indexed on item and warehouse together, which the reserved quantity and bin queries rely on.

**Evidence** [sales_order_item.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L107-L108) `on_doctype_update`

---
