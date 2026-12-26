---
title: "E-SELL-ORDER: rules 369 to 468"
description: "Rule catalogue for Sales orders, quotations and related selling documents, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Sales orders, quotations and related selling documents](/kb/trade/e-sell-order/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-sell-order-369"></a>

### E-SELL-ORDER-369 · Portal indicator of a Sales Order

`state` · trigger `client` · applies to Sales Order · confidence high

The portal shows the status with a color: red for Draft and Cancelled, orange for On Hold and the pending delivery or billing states, green for Completed and blue for anything else.

**Edge cases**

- Closed and To Pay fall under blue.

**Evidence** [sales_order.py L875–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L875-L887) `SalesOrder.set_indicator`

**Audit** round 3 (after the re-read): faithful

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

**Edge cases**

- The BOM only has to be marked active; it need not be submitted or default.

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

- A selection made only of components does not reserve any order row, and an explicitly empty selection reserves only the flagged packed rows.
- A picked serial and batch bundle on a component is handed on as a list of bundles.
- Which rows count as components is decided only by the identifier not being an order row.

**Evidence** [sales_order.py L1010–1070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1010-L1070) `SalesOrder._create_stock_reservation_entries`; [pick_list.py L666–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L666-L672) `PickList.create_stock_reservation_entries`

---

<a id="e-sell-order-377"></a>

### E-SELL-ORDER-377 · Cancelling reservations of an order

`permission` · trigger `client` · applies to Sales Order, Stock Reservation Entry · confidence high

Unreserving requires write permission on the order and cancels either the reservation entries listed by the caller or, when none are listed, all open entries of the order. Order cancellation uses the same action.

**Edge cases**

- A caller without write permission on the order is blocked even when cancelling the order is what triggered it.
- Listed entries are not checked to belong to this order; each is only subject to the cancel rules of the reservation entry itself.

**Evidence** [sales_order.py L1073–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1073-L1084) `SalesOrder.cancel_stock_reservation_entries`; [sales_order.py L654–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L654-L654) `SalesOrder.on_cancel`; [stock_reservation_entry.py L2246–2276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2246-L2276) `cancel_stock_reservation_entries`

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

With write permission on the order, the schedule lines of one of its rows are saved. The row is looked up by its identifier among the item rows of the order document that the method runs on, so item, unit, stock unit, conversion factor (1 when empty or zero) and warehouse are taken from that row and not from the separate row or schedule arguments. Each saved line holds the sent date and quantity, those row values, the order and row references, and a `stock_qty` of its `qty` times the factor. The total of the line quantities, rounded at the precision of the row's `qty`, may not exceed the row quantity rounded the same way. A sent name is reused only when it is a line of the same order and row, any other line creates a record, saving ignores permissions on the schedule record, and lines of the row that were not sent are deleted.

**Refused when**

- The row does not belong to the order.
- Scheduled quantity exceeds the item quantity.

**Edge cases**

- A total below the row quantity is accepted.
- An empty list saves nothing and deletes nothing.
- The server does not require a date or a positive quantity; the dialog does.
- When the form calls the method, the framework builds the order from the document sent by the browser after a read permission check and a modification time conflict check, so the row values are those on the form and can differ from the stored row.

**Porting notes**

- Validate dates and positive quantities on the server.
- Read the order row from the database before copying its item, unit, factor and warehouse.

**Formula**

stock_qty = qty * conversion_factor (1 when empty or zero)

**Evidence** [sales_order.py L1103–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1103-L1154) `SalesOrder.create_delivery_schedule`; [sales_order.js L697–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L697-L729) `<module>`; [handler.py L323–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L323-L331) `run_doc_method`

---

<a id="e-sell-order-381"></a>

### E-SELL-ORDER-381 · Row delivery date follows the earliest schedule line

`automation` · trigger `client` · applies to Sales Order · confidence high

After schedule lines are saved, the order row takes the earliest scheduled date and the whole order is saved, which runs its normal checks. When no sent line has a date the order itself is not saved.

**Edge cases**

- Saving applies the header date rules to the new row date; on a submitted order it also runs the update after submit checks, including credit.

**Evidence** [sales_order.py L1155–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1155-L1159) `SalesOrder.create_delivery_schedule`; [sales_order.py L1161–1168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1161-L1168) `SalesOrder.update_delivery_date_based_on_schedule`; [sales_order.py L776–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L776-L787) `SalesOrder`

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

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-384"></a>

### E-SELL-ORDER-384 · Optional delivery date cut off in bulk delivery creation

`integration` · trigger `client` · applies to Sales Order, Delivery Note · confidence high

When the setting is on, bulk Delivery Note creation from the order list first asks for a date, by default tomorrow, and passes it so only rows due up to that date are delivered.

**Settings**

- Selling Settings `enable_cutoff_date_on_bulk_delivery_note_creation`

**Edge cases**

- Rows with no delivery date are not excluded by the cut-off.

**Evidence** [sales_order.py L1268–1270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1268-L1270) `is_enable_cutoff_date_on_bulk_delivery_note_creation`; [sales_order_list.js L88–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_list.js#L88-L123) `<module>`; [sales_order.py L1550–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1550-L1552) `make_delivery_note`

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

Each Material Request line made from the order takes the remaining quantity, a `stock_qty` of that quantity times `conversion_factor`, the order project, and the actual stock of the row warehouse including its child warehouses. Its `rate` is the price looked up in the price list named in Buying Settings `buying_price_list`, asked for in the order currency and exchange rate; when no price is found the rate is 0. `amount` is quantity times rate, without explicit rounding. The required by date comes from the row delivery date. Terms are dropped unless the terms template is marked for buying. The price lookup can also write an Item Price record.

**Steps**

1. The lookup reads the price of the item, or of its template when the item is a variant without its own price.
2. It calls the Item Price maintenance routine when no price was found or Stock Settings `update_existing_price_list_rate` is on. The routine is given the line as it stands, with the `rate` carried over from the order row.
3. The routine does nothing when there is no price list or no such `rate`, when the line is for an internal supplier or customer, when the price list currency differs from the order currency, when Stock Settings `auto_insert_price_list_rate_if_missing` is off, or when the user lacks write permission on Item Price.
4. When a matching Item Price exists it is changed only if `update_existing_price_list_rate` is on and the new per stock unit figure is non-zero and different: the record is updated in place if valid on the transaction date (today when the line has none), otherwise a new record valid from that date is inserted.
5. When no matching Item Price exists one is inserted, valid from that date.
6. The figure written is the line `rate`, or with `update_price_list_based_on` set to Price List Rate the line `price_list_rate` (for a new record, `rate` when that is zero), divided by `conversion_factor` when set.

**Settings**

- Buying Settings `buying_price_list` names the price list.
- Stock Settings `auto_insert_price_list_rate_if_missing` must be on for any Item Price to be written.
- Stock Settings `update_existing_price_list_rate` allows an existing Item Price to be changed.
- Stock Settings `update_price_list_based_on` chooses which line figure is written.

**Edge cases**

- A line without a found price gets rate and amount 0, even when the same lookup has just inserted an Item Price from the sales rate.

**Porting notes**

- Creating this unsaved mapped document can change price master data as a side effect.

**Evidence** [sales_order.py L1354–1382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1354-L1382) `make_material_request.update_item`; [sales_order.py L1322–1325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1322-L1325) `make_material_request.postprocess`; [sales_order.py L1395–1402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1395-L1402) `make_material_request`; [get_item_details.py L1312–1330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1312-L1330) `get_price_list_rate`; [get_item_details.py L1347–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1347-L1352) `get_item_or_template_rate`; [get_item_details.py L1379–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1379-L1472) `insert_item_price`; [get_item_details.py L1475–1476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1475-L1476) `_get_stock_uom_rate`

**Audit** round 3 (after the re-read): incomplete, then corrected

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

- Building a bundle saves a new record while the target document is still an unsaved draft.
- Only the undelivered part of each reservation is carried; serial numbers are left empty when none are reserved.
- The bundle is created as an outward Delivery Note bundle even when the target being built is a Sales Invoice.

**Evidence** [sales_order.py L1447–1463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1447-L1463) `set_reserved_serial_batch`; [sales_order.py L1749–1753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1749-L1753) `make_sales_invoice.postprocess`; [stock_reservation_entry.py L1339–1341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1339-L1341) `get_ssb_bundle_for_voucher`

---

<a id="e-sell-order-391"></a>

### E-SELL-ORDER-391 · Reserved serials for bundle components

`integration` · trigger `other` · applies to Sales Order, Delivery Note · confidence high

For each packed row paired with an order packed row, the reservations of that order row in the same warehouse are carried to it when the first of them is serial and batch based. Otherwise the row is left unchanged.

**Evidence** [sales_order.py L1466–1474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1466-L1474) `set_serial_batch_for_bundle_reservation`; [sales_order.py L1645–1648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1645-L1648) `make_delivery_note`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-392"></a>

### E-SELL-ORDER-392 · Delivery Note from a Sales Order: rows taken and their quantity and amounts

`calculation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_delivery_note` · applies to Sales Order, Delivery Note · confidence high

When a Delivery Note is mapped from a Sales Order, an order row is taken when the sum of the absolute delivered quantity (`delivered_qty`) and the absolute quantity already in the unsaved target for that row is less than the absolute ordered quantity, and the row is not supplier delivered (`delivered_by_supplier`). The delivery quantity is ordered less delivered less already mapped, in the row's sales unit and without rounding here. `amount` is that remainder times `rate` and `base_amount` is that remainder times `base_rate`. A zero-quantity row of an order flagged `has_unit_price_items` is also taken when the target holds no row for it, and keeps quantity zero. Each mapped row is linked back through `so_detail` and `against_sales_order`, and takes the order rate.

**Conditions**

- The caller did not ask to skip item mapping (`skip_item_mapping`).
- The row passes the delivery date filter and the caller's row selection (`filtered_children`, when a non-empty list is given).

**Edge cases**

- Quantities in other draft Delivery Notes are not subtracted; only rows of the target being built count.
- The quantity already mapped is the sum of the target rows carrying the same `so_detail`, so asking for the same order twice does not duplicate fully mapped rows.
- A row with `delivered_by_supplier` equal to 1 is never taken, including a unit price row.
- The amounts use the remainder even for unit price rows, so they are zero or negative remainders times the rate rather than the order amount.

**Formula**

delivery qty = qty - delivered_qty - mapped qty; amount = delivery qty x rate; base_amount = delivery qty x base_rate

**Evidence** [sales_order.py L1495–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1495-L1495) `make_delivery_note`; [sales_order.py L1503–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1503-L1513) `make_delivery_note`; [sales_order.py L1554–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1554-L1565) `make_delivery_note`; [sales_order.py L1577–1587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1577-L1587) `make_delivery_note`; [mapper.py L8–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L26) `get_qty_already_mapped`; [sales_order.py L1510–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1510-L1513) `make_delivery_note.select_item`

**Tests cited** `TestSalesOrder.test_make_delivery_note`

---

<a id="e-sell-order-393"></a>

### E-SELL-ORDER-393 · Delivery date filters when delivering

`validation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_delivery_note` · applies to Sales Order, Delivery Note · confidence high

Two optional arguments of the mapping request limit which order rows are delivered. With a non-empty list `delivery_dates`, a row is left out unless its `delivery_date`, as text, is in the list. With `until_delivery_date`, a row is left out when its delivery date text sorts after that date, so a row dated exactly on the cut-off is included. Both filters are read from the request arguments held in `frappe.flags.args`, and they also apply when reservation rows are added.

**Conditions**

- The arguments were passed with the request (form dialog for `delivery_dates`, bulk creation for `until_delivery_date`).

**Edge cases**

- A row without a delivery date has an empty date text: it passes the cut-off filter but not the date list.
- An empty date list applies no filter.

**Evidence** [sales_order.py L1546–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1546-L1552) `make_delivery_note.condition`; [sales_order.py L1608–1609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1608-L1609) `make_delivery_note`

---

<a id="e-sell-order-394"></a>

### E-SELL-ORDER-394 · Delivering reserved stock: one delivery row per reservation

`integration` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_delivery_note` · applies to Sales Order, Delivery Note, Stock Reservation Entry · confidence high

With `for_reserved_stock`, order rows that have undelivered reservations are first excluded from the ordinary mapping, and then one delivery row is appended for each reservation of the order, oldest first by creation. A reservation is used when it is submitted and its delivered quantity is below its reserved quantity. The row quantity is the undelivered reserved quantity divided by the row `conversion_factor` (1 when absent), the warehouse is the reservation's warehouse, and the row is built from the order row with the same pending-quantity helper as ordinary rows before the quantity is overwritten. Serial and batch numbers are carried over when the reservation is based on 'Serial and Batch' and the item has serial or batch numbers (see [E-SELL-ORDER-390](/kb/rules/e-sell-order-4/#e-sell-order-390)). Reservations whose row is not an order row with a non-zero `stock_reserved_qty` are kept aside for bundle components (see [E-SELL-ORDER-391](/kb/rules/e-sell-order-4/#e-sell-order-391)), and row numbers are renumbered from 1 afterwards.

**Conditions**

- `for_reserved_stock` is set and item mapping is not skipped.
- The reservation's order row still satisfies the date filters and has delivered plus already mapped quantity below ordered quantity, and is not supplier delivered.

**Steps**

1. Read the order rows that have an open reservation and mark them to be skipped by the ordinary mapping.
2. Map the remaining rows normally.
3. For each open reservation, map the order row again with permission checks bypassed, then set quantity, warehouse and serial or batch data.
4. Renumber the target rows.

**Edge cases**

- Rows without any open reservation are still mapped with their normal pending quantity.
- The caller's row selection (`filtered_children`) is not applied to reservation rows.
- The reserved quantity is not reduced by quantity of the same order row already in the target; a partly mapped row receives the full open reservation again.
- Several reservations of one order row give several delivery rows.
- The quantity is not rounded here.

**Porting notes**

- The reservation read and the later submit of the Delivery Note are not locked together.

**Formula**

row qty = (reserved_qty - delivered_qty of the reservation) / conversion_factor

**Evidence** [sales_order.py L1491–1493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1491-L1493) `make_delivery_note`; [sales_order.py L1541–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1541-L1544) `make_delivery_note.condition`; [sales_order.py L1592–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1592-L1638) `make_delivery_note`; [stock_reservation_entry.py L1066–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1086) `get_sre_reserved_qty_details_for_voucher`; [stock_reservation_entry.py L1281–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1281-L1305) `get_sre_details_for_voucher`; [sales_order.py L1510–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1510-L1513) `make_delivery_note.select_item`; [sales_order.py L1585–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1585-L1585) `make_delivery_note`

---

<a id="e-sell-order-395"></a>

### E-SELL-ORDER-395 · Header values of a Delivery Note mapped from a Sales Order

`defaulting` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_delivery_note` · applies to Sales Order, Delivery Note · confidence high

After the rows are mapped, the packed item table of the target is emptied and the target then fills missing values, collects customer purchase order numbers, recalculates taxes and totals and ticks `use_serial_batch_fields` on rows when that stock setting is on. The company address is the order's `company_address` or, when the order has none, the default address of the company with its printable text, and the fields fetched from that address are refreshed. Bundle components are rebuilt last, and serial or batch data of reserved components is then carried onto them. Taxes of the target are cleared and copied again from the order, and the sales team is copied only when the target has none.

**Conditions**

- `ignore_pricing_rule` passed by the caller sets `ignore_pricing_rule` on the target so that pricing rules are not reapplied.

**Settings**

- Stock Settings `use_serial_batch_fields` decides whether serial and batch numbers are written in row fields.

**Edge cases**

- Components of subcontracted documents and of an update after submit are not rebuilt by the packing routine.

**Evidence** [sales_order.py L1497–1501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1497-L1501) `make_delivery_note`; [sales_order.py L1515–1539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1515-L1539) `make_delivery_note.set_missing_values`; [sales_order.py L1645–1650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1645-L1650) `make_delivery_note`; [stock_controller.py L1006–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1006-L1009) `StockController.set_use_serial_batch_fields`; [address.py L317–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L317-L324) `get_company_address`; [packed_item.py L81–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L81-L90) `make_packing_list`

---

<a id="e-sell-order-396"></a>

### E-SELL-ORDER-396 · Quantity of an order row that is still billable after returns

`calculation` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

The billable quantity of an order row is its ordered quantity reduced by returned quantity that was not already reversed by a credit note, but never below the delivered quantity and never above the ordered quantity. The returned quantity used is the row `returned_qty` less the credit-note returned quantity (see [E-SELL-ORDER-399](/kb/rules/e-sell-order-4/#e-sell-order-399)). Missing values count as zero.

**Edge cases**

- Goods returned and delivered again become billable again up to the delivered quantity.
- No rounding happens in this step (see [E-SELL-ORDER-400](/kb/rules/e-sell-order-4/#e-sell-order-400)).

**Formula**

billable = min(qty, max(qty - (returned_qty - credit note returned qty), delivered_qty))

**Evidence** [sales_order.py L1653–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1653-L1658) `get_qty_net_of_returns`; [sales_order.py L1727–1728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1727-L1728) `make_sales_invoice.get_pending_qty`

**Tests cited** `TestSalesOrder.test_make_sales_invoice_after_return_and_redelivery`

---

<a id="e-sell-order-397"></a>

### E-SELL-ORDER-397 · Sales Invoice from a Sales Order: which rows are taken

`integration` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

A zero-quantity row of an order flagged `has_unit_price_items` is taken whenever the target holds no row for it, with no check of what was billed before. Any other row is taken only when its ordered quantity is not zero and at least one of two tests holds: (a) the row `base_amount` is zero or the billed amount is within the over-billing allowance (see [E-SELL-ORDER-398](/kb/rules/e-sell-order-4/#e-sell-order-398)), and the pending quantity (see [E-SELL-ORDER-400](/kb/rules/e-sell-order-4/#e-sell-order-400)) is above zero; or (b) the quantity is fully billed but the amount is not (see [E-SELL-ORDER-401](/kb/rules/e-sell-order-4/#e-sell-order-401)). Rows are linked back through `so_detail` and `sales_order`. With `skip_item_mapping` no order row is mapped, and a non-empty `filtered_children` list limits mapping to those rows.

**Conditions**

- The source order is submitted (`docstatus` 1).

**Refused when**

- The source Sales Order is not submitted: the mapping is refused.

**Edge cases**

- The order `payment_terms_template` is not copied to the invoice.
- Taxes are cleared and copied from the order; the sales team is copied only when the target has none.
- The mapping itself does not reject Closed or On Hold orders.
- A unit price row can be invoiced any number of times.
- With no qualifying row, an invoice without order rows is still returned.

**Evidence** [sales_order.py L1678–1681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1678-L1681) `make_sales_invoice`; [sales_order.py L1803–1806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1803-L1806) `make_sales_invoice.select_item`; [sales_order.py L1848–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1848-L1890) `make_sales_invoice`

**Tests cited** `TestSalesOrder.test_make_sales_invoice`, `TestSalesOrder.test_make_sales_invoice_skips_fully_invoiced_free_item`

---

<a id="e-sell-order-398"></a>

### E-SELL-ORDER-398 · Over-billing allowance keeps a row open for invoicing

`calculation` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

A row has amount headroom when the absolute billed amount (`billed_amt`) is strictly less than the absolute row amount multiplied by (1 + allowance / 100). The allowance is the item's `over_billing_allowance` when it is not zero, otherwise the Accounts Settings `over_billing_allowance`. It is looked up once per item. Absolute values make the test work for negative rows.

**Settings**

- Item `over_billing_allowance` overrides Accounts Settings `over_billing_allowance`.

**Edge cases**

- A row with zero `amount` has no headroom; the mapper lets a zero `base_amount` row through without this test (see [E-SELL-ORDER-397](/kb/rules/e-sell-order-4/#e-sell-order-397)).
- The allowance decides only whether the row is offered; the mapped amount is still amount less billed (see [E-SELL-ORDER-402](/kb/rules/e-sell-order-4/#e-sell-order-402)).

**Formula**

abs(billed_amt) &lt; abs(amount) x (1 + allowance / 100)

**Evidence** [sales_order.py L1683–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1683-L1692) `make_sales_invoice.is_amount_billable`; [sales_order.py L1875–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1875-L1875) `make_sales_invoice`; [status_updater.py L932–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L932-L956) `get_allowance_for`

**Tests cited** `TestSalesOrder.test_make_sales_invoice_for_pending_qty_with_item_billing_allowance`, `TestSalesOrder.test_fully_billed_order_is_not_offered_within_billing_allowance`

---

<a id="e-sell-order-399"></a>

### E-SELL-ORDER-399 · Billed and credit-note returned quantity per order row

`data-model` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

The billed quantity of each row of the order is the sum, over submitted Sales Invoice rows linked through `so_detail`, of invoice quantity times invoice `conversion_factor`, divided by the order row `conversion_factor`. A second figure, the credit-note returned quantity, is the negated sum of the same product over rows of invoices that are returns (`is_return`), update stock (`update_stock`) and update the billed amount on the order (`update_billed_amount_in_sales_order`). Both are read once per mapping call for all rows of the order.

**Edge cases**

- Draft and cancelled invoices are not counted.
- Returns of every kind are inside the billed quantity, so their negative quantity lowers it, whether or not they meet the three credit-note flags.
- The division uses the order row's `conversion_factor`, so invoices in another unit are converted through the stock unit.

**Evidence** [sales_order.py L1694–1723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1694-L1723) `make_sales_invoice.get_invoiced_qty_by_item`; [sales_order.py L2634–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2634-L2640) `get_credit_note_return_criterion`

**Tests cited** `TestSalesOrder.test_make_sales_invoice_after_credit_note_in_stock_uom`

---

<a id="e-sell-order-400"></a>

### E-SELL-ORDER-400 · Pending invoice quantity of an order row

`calculation` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

The pending quantity is the billable quantity (see [E-SELL-ORDER-396](/kb/rules/e-sell-order-4/#e-sell-order-396)) less the submitted billed quantity and less the quantity of the same order row already in the unsaved invoice. The result is rounded to the precision of the row's `qty` field and raised to zero when negative. It is computed once per row.

**Edge cases**

- A row with negative ordered quantity gets pending quantity zero.

**Formula**

pending = max(round(billable qty - billed_qty - mapped qty, qty precision), 0)

**Evidence** [sales_order.py L1725–1733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1725-L1733) `make_sales_invoice.get_pending_qty`; [sales_order.py L1678–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1678-L1678) `make_sales_invoice`

**Tests cited** `TestSalesOrder.test_make_sales_invoice_after_partial_billing_return_and_redelivery`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-401"></a>

### E-SELL-ORDER-401 · Rows fully billed by quantity but short on amount stay billable

`validation` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

A row is offered for invoicing when the target holds no row for it, the ordered quantity less billed quantity, rounded to the quantity precision, is zero or less, and the absolute billed amount is below the absolute row amount. Returned quantity plays no part and no over-billing allowance applies to this test.

**Edge cases**

- The resulting invoice row carries the remaining amount, while its quantity is the pending quantity, which can be zero.

**Evidence** [sales_order.py L1735–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1735-L1741) `make_sales_invoice.is_qty_billed_below_amount`; [sales_order.py L1875–1876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1875-L1876) `make_sales_invoice`

**Tests cited** `TestSalesOrder.test_full_qty_billed_below_amount_is_offered_with_zero_qty`

---

<a id="e-sell-order-402"></a>

### E-SELL-ORDER-402 · Quantity and amounts of invoice rows made from an order

`calculation` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

Each mapped invoice row takes `amount` equal to the order row amount less its billed amount. When the order is flagged `has_unit_price_items` and the order row amount is zero, the amount is set to zero instead. `base_amount` is that amount times the order's `conversion_rate`, and `qty` is the pending quantity, except for a zero-quantity unit price row, which keeps quantity zero. None of these values is rounded here.

**Edge cases**

- The totals calculation that follows recomputes row amounts from rate and quantity (see [E-SELL-ORDER-403](/kb/rules/e-sell-order-4/#e-sell-order-403)).

**Open questions**

- How the later totals calculation treats a row with zero quantity and non-zero amount is decided outside this mapping.

**Formula**

amount = amount - billed_amt (0 for a zero-amount row of a unit price order); base_amount = amount x conversion_rate; qty = pending qty

**Evidence** [sales_order.py L1779–1788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1779-L1788) `make_sales_invoice.update_item`; [sales_order.py L1680–1681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1680-L1681) `make_sales_invoice.is_unit_price_row`

---

<a id="e-sell-order-403"></a>

### E-SELL-ORDER-403 · Header values of an invoice made from an order

`defaulting` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

After mapping, the invoice carries the caller's `ignore_permissions` flag, fills missing values, collects customer purchase order numbers, recalculates taxes and totals and ticks `use_serial_batch_fields` when that stock setting is on. The company address is the order's `company_address`, else the company's default address, and its fetched fields are refreshed. When the order has `loyalty_points` and its `order_type` is Shopping Cart, the invoice redeems exactly those points (`redeem_loyalty_points` = 1). The receivable account `debit_to` is resolved for the customer and company: the customer's account, else the customer group's, else the company default.

**Settings**

- Stock Settings `use_serial_batch_fields`.

**Edge cases**

- Resolving a party account also checks the user's permission on that account.

**Evidence** [sales_order.py L1756–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1756-L1777) `make_sales_invoice.set_missing_values`; [selling_controller.py L973–1007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L973-L1007) `SellingController`; [stock_controller.py L1006–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1006-L1009) `StockController.set_use_serial_batch_fields`; [address.py L317–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L317-L324) `get_company_address`; [sales_order.py L1889–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1889-L1889) `make_sales_invoice`; [party.py L503–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L521) `get_party_account`; [party.py L524–556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L524-L556) `get_party_account`

---

<a id="e-sell-order-404"></a>

### E-SELL-ORDER-404 · Unbilled raw materials added when invoicing a subcontracted order

`integration` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice, Subcontracting Inward Order · confidence high

For an order flagged `is_subcontracted`, the received-item rows of its submitted Subcontracting Inward Orders that are not customer provided (`is_customer_provided_item` = 0) are appended to the invoice. The quantity of each is the larger of `required_qty` and `consumed_qty` less `billed_qty`, and only a positive result is appended, with the item, its stock unit and a `scio_detail` link. Each appended row then runs the normal item selection so that item details, rate, taxes and totals are filled. The invoice is marked `has_subcontracted`, even when no material row was added.

**Edge cases**

- Quantities are not rounded.
- Rows already present in the target are not checked, so mapping the same order onto the same invoice again appends the materials again.
- This step is not limited by `skip_item_mapping` or the caller's row selection.

**Formula**

qty = max(required_qty, consumed_qty) - billed_qty, appended only when &gt; 0

**Evidence** [sales_order.py L1808–1846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1808-L1846) `make_sales_invoice.add_self_rm`; [sales_order.py L1892–1893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1892-L1893) `make_sales_invoice`; [sales_order.py L1867–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1867-L1867) `make_sales_invoice`

---

<a id="e-sell-order-405"></a>

### E-SELL-ORDER-405 · Payment schedule of a mapped invoice and the ways order invoicing is reached

`automation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_sales_invoice` · applies to Sales Order, Sales Invoice, Payment Request · confidence high

When Accounts Settings `automatically_fetch_payment_terms` is on, the mapped invoice builds its payment schedule. Besides the form action, the Sales Invoice get-items dialog, Pick List billing (with item mapping skipped) and bulk creation use the same mapping. A paid Payment Request set to make an invoice maps the order with permission checks bypassed, turns on automatic advance allocation, inserts the invoice and submits it.

**Settings**

- Accounts Settings `automatically_fetch_payment_terms`.

**Edge cases**

- Bulk creation inserts the draft with validation skipped and mandatory fields not enforced, even when no order row qualified.

**Evidence** [sales_order.py L1895–1901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1895-L1901) `make_sales_invoice`; [payment_request.py L396–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L396-L402) `PaymentRequest.make_invoice`; [pick_list.py L2069–2077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2069-L2077) `create_delivery_from_so`; [bulk_transaction.py L182–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L182-L185) `task`; [bulk_transaction.py L214–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L214-L222) `task`; [sales_invoice.js L360–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L360-L376) `<module>`; [sales_order.js L1633–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1633-L1638) `<module>`

**Tests cited** `TestSalesOrder.test_payment_terms_are_fetched_when_creating_sales_invoice`

---

<a id="e-sell-order-406"></a>

### E-SELL-ORDER-406 · Maintenance schedule offered once per order

`integration` · trigger `client` · applies to Sales Order, Maintenance Schedule · confidence high

A submitted order maps to an unsaved Maintenance Schedule only while no submitted Maintenance Schedule has an item row referring to the order. All order rows are copied with the order recorded in `sales_order`. When a submitted schedule already exists, the method ends without returning any document and raises no refusal or message.

**Edge cases**

- The create button is not hidden when a schedule already exists, so the user can trigger the action and get nothing back.
- Draft and cancelled schedules do not block.
- The requirement that the order be submitted is applied only while the draft is being mapped, so a blocked request does not check it.

**Porting notes**

- Return an explicit message when a schedule already exists.

**Evidence** [sales_order.py L1904–1927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1904-L1927) `make_maintenance_schedule`; [sales_order.js L1640–1645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1640-L1645) `<module>`

---

<a id="e-sell-order-407"></a>

### E-SELL-ORDER-407 · Maintenance visit offered until one is fully completed

`integration` · trigger `client` · applies to Sales Order, Maintenance Visit · confidence high

A submitted order maps to an unsaved Maintenance Visit, whose rows record the order in `prevdoc_docname` and its type in `prevdoc_doctype`, unless a submitted visit with `completion_status` Fully Completed already refers to the order. When such a visit exists, the method ends without returning any document and raises no refusal or message.

**Edge cases**

- Partly completed, draft and cancelled visits do not block new ones.
- The requirement that the order be submitted is applied only while the draft is being mapped, so a blocked request does not check it.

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

### E-SELL-ORDER-409 · Purchase Orders from a Sales Order: request checks and supplier grouping

`validation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_purchase_order` · applies to Sales Order, Purchase Order · confidence high

Nothing happens when `selected_items` is empty or missing; a JSON text is parsed first. The user needs read permission on the order. Each selected entry is matched to order rows by row `name` when given, otherwise by `item_code`, and must match exactly one row. The entry's `supplier` is recorded against that row, and one Purchase Order is built from the submitted order for each distinct supplier.

**Refused when**

- A selected entry matches no order row or more than one: the request is refused asking for a valid order row for that item.
- The order is not submitted: the mapping is refused.

**Edge cases**

- A row selected twice keeps the last supplier.
- An item that appears on several rows is refused unless the row name is sent.
- A text that parses to an empty list yields one unsaved Purchase Order without item rows.
- When the caller passes `target_doc`, the same target receives the rows of every supplier in turn.

**Evidence** [sales_order.py L2006–2010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2006-L2010) `make_purchase_order`; [sales_order.py L2081–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2081-L2112) `make_purchase_order`; [sales_order.py L2160–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2160-L2161) `make_purchase_order`

**Tests cited** `TestSalesOrder.test_purchase_order_rejects_ambiguous_or_foreign_rows`, `TestSalesOrder.test_purchase_order_supplier_selection_uses_sales_order_rows`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-410"></a>

### E-SELL-ORDER-410 · Which rows and quantities go to each Purchase Order

`calculation` · trigger `called-by:make_purchase_order` · applies to Sales Order, Purchase Order · confidence high

The quantity left to order on a row is its `qty` less the sum of quantity times `conversion_factor` on submitted Purchase Order rows linked through `sales_order_item`, divided by the row `conversion_factor`, rounded to the row quantity precision. An order row goes to a supplier's Purchase Order when that quantity is above zero, the item is not an enabled product bundle and the row was selected for that supplier. A packed component row goes to the supplier selected for its parent order row when its `ordered_qty` is below its `qty`.

**Edge cases**

- Draft Purchase Orders are not deducted, so repeating the request can order the same quantity twice.
- The bundle parent row itself is replaced by its components.
- Components are chosen by their stored `ordered_qty`, not by the query used for ordinary rows.

**Formula**

qty to order = round(qty - ordered stock qty / conversion_factor, qty precision)

**Evidence** [sales_order.py L2070–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2070-L2079) `make_purchase_order.filter_items`; [sales_order.py L2083–2083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2083-L2083) `make_purchase_order`; [utils.py L199–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L199-L215) `get_qty_to_order`; [sales_order.py L2189–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2189-L2190) `is_product_bundle`; [sales_order.py L2137–2159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2137-L2159) `make_purchase_order`

**Tests cited** `TestSalesOrder.test_purchase_order_for_rest_of_row_ordered_in_parts`, `TestSalesOrder.test_purchase_order_bundle_items_are_filtered_by_supplier`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-411"></a>

### E-SELL-ORDER-411 · Purchase Order line values taken from the order

`calculation` · trigger `called-by:make_purchase_order` · applies to Sales Order, Purchase Order · confidence high

A line made from an order row takes the quantity left to order, stock quantity equal to that quantity times `conversion_factor`, the order's project, and a required date equal to the later of the row delivery date (today when blank) and today. The unit, stock unit and conversion factor are copied and the line is linked through `sales_order` and `sales_order_item`. Sales `rate`, price list rate, item tax template, discounts, margin and pricing rules are not copied. A line made from a packed component takes `qty` less `ordered_qty`, links through `sales_order_packed_item` and records the bundle in `product_bundle`; it does copy the packed row `rate` but not its supplier.

**Formula**

order line: schedule_date = max(delivery_date or today, today), stock_qty = qty x conversion_factor; component line: qty = qty - ordered_qty

**Evidence** [sales_order.py L2111–2157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2111-L2157) `make_purchase_order`; [sales_order.py L2061–2065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2061-L2065) `make_purchase_order.update_item`; [sales_order.py L2067–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2067-L2068) `make_purchase_order.update_item_for_packed_item`

**Tests cited** `TestSalesOrder.test_make_purchase_order_from_overdue_sales_order`

---

<a id="e-sell-order-412"></a>

### E-SELL-ORDER-412 · Purchase Order header built for a supplier

`defaulting` · trigger `called-by:make_purchase_order` · applies to Sales Order, Purchase Order · confidence high

Party fields of the sales side are not copied from the order: tax category, tax ids, tax template, addresses, contacts, payment terms template and language. The header takes the supplier, the supplier's default currency and the buying exchange rate from that currency to the company currency, and the supplier's default price list and payment terms template when set. Additional discount, discount application, shipping rule, terms, incoterm, named place and payment schedule are blanked. When any line is supplier delivered, the shipping address is the order's shipping address, or else the customer address, and the customer contact fields are copied; otherwise the customer and customer name are blanked. Missing values are then filled and totals recalculated.

**Refused when**

- The exchange rate lookup refuses a currency that does not exist.

**Edge cases**

- The exchange rate is 1 when both currencies are equal and is not determined when either currency is empty.

**Porting notes**

- The rate lookup may use stored records, their inverse or an external provider.

**Formula**

conversion_rate = buying exchange rate(supplier default currency -&gt; company default_currency)

**Evidence** [sales_order.py L2012–2059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2012-L2059) `make_purchase_order.set_missing_values`; [sales_order.py L2108–2112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2108-L2112) `make_purchase_order`; [sales_order.py L2160–2161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2160-L2161) `make_purchase_order`; [utils.py L101–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L112) `get_exchange_rate`

**Tests cited** `TestSalesOrder.test_make_purchase_order_does_not_inherit_party_fields`, `TestSalesOrder.test_make_purchase_order_does_not_inherit_incoterm`

---

<a id="e-sell-order-413"></a>

### E-SELL-ORDER-413 · Purchase Orders with a supplier are saved as drafts at once

`automation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_purchase_order` · applies to Sales Order, Purchase Order · confidence high

After mapping and date correction, each Purchase Order that has a supplier is inserted immediately as a draft, under the normal permission and validation rules of insertion. A Purchase Order without a supplier is left unsaved. The method returns the list of all of them.

**Edge cases**

- A failure on a later supplier raises out of the request, so the earlier inserts depend on the request transaction being rolled back.

**Porting notes**

- The method writes data and returns documents in one call; a port should make the whole batch atomic.

**Evidence** [sales_order.py L2163–2170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2163-L2170) `make_purchase_order`

---

<a id="e-sell-order-414"></a>

### E-SELL-ORDER-414 · Required date of purchase lines for bundle components

`defaulting` · trigger `called-by:make_purchase_order` · applies to Purchase Order · confidence high

Every Purchase Order line that carries a `product_bundle` gets as required date the later of the delivery date of the order row whose item is that bundle (today when none) and today. The dates are looked up by item code across all rows of the order.

**Edge cases**

- When the bundle item appears on several order rows, the last row returned by the query supplies the date; the query states no ordering.
- Lines without `product_bundle` are unchanged.

**Formula**

schedule_date = max(delivery date of bundle item or today, today)

**Evidence** [sales_order.py L2173–2186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2173-L2186) `set_delivery_date`; [sales_order.py L2162–2165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2162-L2165) `make_purchase_order`

---

<a id="e-sell-order-415"></a>

### E-SELL-ORDER-415 · Product bundle test used by the order routines

`data-model` · trigger `called-by:make_purchase_order` · applies to Product Bundle, Sales Order · confidence medium

Two tests exist for whether an item is a bundle, both requiring an enabled Product Bundle (`disabled` 0). Purchase Order creation looks for a bundle whose record name equals the item code. Pick List creation uses the packed-item routine, which looks for a bundle whose `new_item_code` equals the item code; the work order item list uses the same field.

**Edge cases**

- A bundle whose record name differs from its item code is treated as a bundle by picking but not by Purchase Order creation.

**Open questions**

- Whether Product Bundle records can have a name different from `new_item_code` was not established here.

**Evidence** [sales_order.py L2189–2190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2189-L2190) `is_product_bundle`; [sales_order.py L2342–2342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2342-L2342) `create_pick_list`; [sales_order.py L2505–2509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2505-L2509) `get_work_order_items`; [packed_item.py L184–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L184-L185) `is_product_bundle`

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

With read permission on the order and create permission on Production Plan, an unsaved plan dated today is prepared for the order's company with that order listed. The order must be among those open for production: submitted, not Stopped or Closed, same company, with a row whose `delivered_qty` is below `qty` and whose `stock_qty`, less the stock already reserved from stock, exceeds `production_plan_qty`. Loading the plan items must yield at least one item to produce.

**Refused when**

- The order is not available for production.
- No producible items were found for the order.

**Edge cases**

- On Hold orders are not excluded by the open order test.

**Evidence** [sales_order.py L2227–2257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2227-L2257) `make_production_plan`; [production_plan.py L2315–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2315-L2328) `get_sales_orders`; [sales_order.js L1412–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1412-L1417) `<module>`; [sales_order.py L2233–2240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2233-L2240) `make_production_plan`

---

<a id="e-sell-order-418"></a>

### E-SELL-ORDER-418 · Status change request validation

`validation` · trigger `client` · applies to Sales Order · confidence high

The status action is a POST that accepts only Draft, On Hold or Closed. The requested status is checked first, before the order is loaded; the order is then loaded with a submit permission check, and only after that is its `docstatus` tested. An accepted request is handed to the order's own status routine ([E-SELL-ORDER-359](/kb/rules/e-sell-order-3/#e-sell-order-359)).

**Refused when**

- The requested status is not Draft, On Hold or Closed: refused, naming the status.
- The order is not submitted: only a submitted order can be put on hold, closed or re-opened.

**Evidence** [sales_order.py L2260–2269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2260-L2269) `update_status`; [sales_order.js L1878–1891](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L1878-L1891) `<module>`

---

<a id="e-sell-order-419"></a>

### E-SELL-ORDER-419 · Raw material purchase request raised from a Sales Order

`automation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_raw_material_request` · applies to Sales Order, Material Request · confidence high

The caller needs write permission on the Sales Order document type. The header choices `include_exploded_items`, `ignore_existing_ordered_qty` and `include_raw_materials_from_sales_order` are copied to each chosen finished good, and the production planning routine turns them into raw material lines. A Material Request of type Purchase, dated today, is inserted and then submitted with one line per raw material: the planning routine's quantity and unit, a required date of today plus the item's `lead_time_days`, the warehouse returned by the planning routine, the order and the given project. The description is replaced by the item name (or code) when either the planned or the item description is empty after removing markup. The submitted request is returned.

**Steps**

1. Check permission and copy the header choices to the rows.
2. Compute raw materials (see [E-SELL-ORDER-461](/kb/rules/e-sell-order-4/#e-sell-order-461)).
3. If none are returned, show a notice and create nothing.
4. Insert the request, fill missing values with permissions ignored and submit it.

**Refused when**

- The user has no write permission on Sales Order: refused as not permitted.

**Edge cases**

- The code looks up a per-parent-item warehouse chosen in the dialog by the key `main_bom_item`, but the planning routine returns that value under `main_item_code`, so the chosen warehouse is not applied and the routine's warehouse is used.
- When nothing is needed the method returns nothing.
- The permission test is not on the specific order, and insertion happens before the ignore-permissions flag is set, so create permission on Material Request is still needed.

**Formula**

schedule_date = today + lead_time_days

**Evidence** [sales_order.py L2273–2330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2273-L2330) `make_raw_material_request`; [production_plan.py L2118–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2118-L2152) `get_material_request_items`

**Tests cited** `TestSalesOrder.test_request_for_raw_materials`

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

### E-SELL-ORDER-421 · Pick List from a Sales Order: preconditions and header

`integration` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.create_pick_list` · applies to Sales Order, Pick List · confidence high

A Pick List is mapped from a submitted order only when the order has no open stock reservation at all. The mapping takes order rows and packed component rows, copies the order's `set_warehouse` to the parent warehouse, and sets the purpose to Delivery. Unless the target is flagged `pick_manually`, stock locations are filled in at once by the Pick List. The unsaved list is returned.

**Conditions**

- The order is submitted (`docstatus` 1).

**Refused when**

- Any submitted reservation of the order with delivered quantity below reserved quantity: refused, asking to unreserve the stock first.
- The order is not submitted: the mapping is refused.

**Edge cases**

- Reservations on bundle components block the whole order too.
- The server does not test for Closed or On Hold status; the form and dialog limit what is offered (see [E-SELL-ORDER-206](/kb/rules/e-sell-order-2/#e-sell-order-206)).
- Rows already in the target list are not deducted, so adding the same order twice repeats its rows until the list is validated.

**Evidence** [sales_order.py L2341–2342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2341-L2342) `create_pick_list`; [sales_order.py L2415–2453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2415-L2453) `create_pick_list`; [pick_list.py L1204–1218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1204-L1218) `validate_no_reserved_stock`; [stock_reservation_entry.py L1066–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1084) `get_sre_reserved_qty_details_for_voucher`; [pick_list.js L271–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L271-L285) `<module>`

---

<a id="e-sell-order-422"></a>

### E-SELL-ORDER-422 · Order rows offered for picking

`validation` · trigger `called-by:create_pick_list` · applies to Sales Order, Pick List · confidence high

An order row is put on the Pick List when the absolute delivered quantity is below the absolute ordered quantity, it is not supplier delivered (`delivered_by_supplier` not 1), its item is not an enabled product bundle, and its stock quantity left to pick is above zero. The line's stock quantity is that remainder and its quantity is the remainder divided by the row `conversion_factor` (1 when zero or missing). The available quantity in the row warehouse (`actual_qty`) and the company total stock are attached.

**Edge cases**

- Without a warehouse on the row the available quantity is zero.
- The line links to the order through `sales_order` and `sales_order_item`.

**Formula**

pick qty = stock qty left / (conversion_factor or 1)

**Evidence** [sales_order.py L2393–2401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2393-L2401) `create_pick_list.update_item_quantity`; [sales_order.py L2407–2413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2407-L2413) `create_pick_list.should_pick_order_item`; [sales_order.py L2427–2432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2427-L2432) `create_pick_list`; [get_item_details.py L1944–1972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1944-L1972) `_get_bin_details`

**Tests cited** `TestSalesOrder.test_pick_list_without_rejected_materials`

---

<a id="e-sell-order-423"></a>

### E-SELL-ORDER-423 · Stock quantity left to pick on an order row

`calculation` · trigger `called-by:create_pick_list` · applies to Sales Order, Pick List · confidence high

The quantity left to pick is the row stock quantity (`stock_qty`) less the picked quantity, less the delivered stock quantity that did not come from a Pick List. The latter is delivered quantity times `conversion_factor` less the quantity delivered through pick lists (see [E-SELL-ORDER-424](/kb/rules/e-sell-order-4/#e-sell-order-424)), and it counts only when positive. The result is rounded to the precision of the Pick List line's `stock_qty`.

**Edge cases**

- Deliveries made from a Pick List are not subtracted a second time because they are already inside the picked quantity.
- The computation is in stock units and only then converted to the order unit.

**Formula**

left = round(stock_qty - picked_qty - max(delivered_qty x conversion_factor - delivered by pick lists, 0), stock_qty precision)

**Evidence** [sales_order.py L2352–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2352-L2356) `create_pick_list`; [sales_order.py L2388–2391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2388-L2391) `create_pick_list.get_item_stock_qty_to_pick`; [sales_order.py L2393–2396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2393-L2396) `create_pick_list.update_item_quantity`

---

<a id="e-sell-order-424"></a>

### E-SELL-ORDER-424 · Delivery already covered by submitted pick lists

`data-model` · trigger `called-by:create_pick_list` · applies to Pick List, Sales Order · confidence high

From Pick List lines of the order that are submitted and have a delivered quantity above zero, the covered quantity is the sum of the smaller of `delivered_qty` and `picked_qty` on each line. It is grouped by the packed component link (`product_bundle_item`) when present, otherwise by the order row (`sales_order_item`).

**Edge cases**

- Delivery beyond the picked quantity, allowed by an over-delivery allowance, is not treated as picked.

**Formula**

covered = sum(min(delivered_qty, picked_qty))

**Evidence** [sales_order.py L2456–2469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2456-L2469) `get_qty_delivered_by_pick_lists`

---

<a id="e-sell-order-425"></a>

### E-SELL-ORDER-425 · Bundle components offered for picking

`validation` · trigger `called-by:create_pick_list` · applies to Sales Order, Pick List · confidence high

A packed component row is put on the Pick List when its parent order row exists and is not supplier delivered, the parent's absolute delivered quantity is below its absolute quantity, the component quantity is above zero and the component quantity left to pick (see [E-SELL-ORDER-426](/kb/rules/e-sell-order-4/#e-sell-order-426)) is above zero. The line's `qty` and `stock_qty` are both that remainder with `conversion_factor` 1. The line links to the parent order row and, through `product_bundle_item`, to the packed row, and the packed row's `picked_qty` is not copied.

**Edge cases**

- Components of a supplier delivered bundle are never picked.

**Evidence** [sales_order.py L2358–2367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2358-L2367) `create_pick_list.should_pick_packed_item`; [sales_order.py L2403–2405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2403-L2405) `create_pick_list.update_packed_item_qty`; [sales_order.py L2433–2443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2433-L2443) `create_pick_list`

---

<a id="e-sell-order-426"></a>

### E-SELL-ORDER-426 · Component quantity left to pick when a component repeats on a bundle row

`calculation` · trigger `called-by:create_pick_list` · applies to Sales Order, Pick List · confidence high

For each packed row of the same component under one order row, the balance is component quantity less picked quantity less delivery without a Pick List. Component delivery is the component quantity times the parent delivered quantity divided by the parent quantity, and delivery without a Pick List is that figure less what pick lists delivered for the packed row. Negative balances are summed into a surplus that is deducted from the other rows' positive balances in row order, any uncovered surplus carrying to the next row. The result for the wanted row is rounded to the pick line precision.

**Steps**

1. Compute each row's balance.
2. surplus = sum of the negative balances with the sign reversed.
3. For each row in order: left = max(balance, 0) - surplus; if it is the wanted row return it rounded; otherwise surplus = max(-left, 0).

**Edge cases**

- Unlike order rows, delivery without a Pick List is not clamped at zero, so it can be negative and raise a balance.
- A negative result excludes the row because only values above zero are picked.

**Formula**

balance = qty - picked_qty - (qty x parent delivered_qty / parent qty - delivered by pick lists)

**Evidence** [sales_order.py L2347–2350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2347-L2350) `create_pick_list`; [sales_order.py L2366–2366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2366-L2366) `create_pick_list.should_pick_packed_item`; [sales_order.py L2369–2378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2369-L2378) `create_pick_list.get_packed_qty_to_pick`; [sales_order.py L2380–2386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2380-L2386) `create_pick_list.get_packed_row_balance`

---

<a id="e-sell-order-427"></a>

### E-SELL-ORDER-427 · Produced quantity on an order row follows its Work Orders

`automation` · trigger `called-by:update_work_order_qty` · applies to Work Order, Sales Order · confidence high

The `produced_qty` of an order row is overwritten with the sum of `produced_qty` over submitted Work Orders that carry both that order and that row. A Work Order triggers this when it updates its transferred or produced quantities and has an order and order row and is not a sub-assembly of a Production Plan. The value is written directly to the database.

**Edge cases**

- While a data patch runs, a zero total is not written; otherwise zero is written.
- A row identifier that belongs to a packed item matches no order row, so nothing is updated.
- Over-production makes the value exceed the ordered quantity.

**Porting notes**

- The write bypasses the order's validation hooks.

**Evidence** [sales_order.py L2472–2487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2472-L2487) `update_produced_qty_in_so_item`; [work_order.py L1126–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1126-L1129) `WorkOrder.update_work_order_qty`

---

<a id="e-sell-order-428"></a>

### E-SELL-ORDER-428 · Items offered for a Work Order or a raw material request

`calculation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.get_work_order_items` · applies to Sales Order, Work Order, Material Request · confidence high

With read permission on the order, both its order rows and its packed rows are considered. A row is offered when its pending quantity is above zero, its item has a default BOM and the item is not the parent of an enabled Product Bundle. The stock quantity is `stock_qty` for order rows and `qty` for packed rows. For Work Orders the pending quantity is that stock quantity less the output already counted on submitted Work Orders of the same order, row and item (see [E-SELL-ORDER-462](/kb/rules/e-sell-order-4/#e-sell-order-462)), rounded to the Work Order quantity precision; for raw material requests it is the whole stock quantity. A pending quantity of exactly zero is replaced by stock quantity times the overproduction percentage divided by 100.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_sales_order`.

**Edge cases**

- A negative pending quantity is not replaced and the row is left out.
- Without an order name nothing is returned.
- The default BOM is the active, default, submitted BOM of the item, or of its template for a variant.
- Each result carries `required_qty` equal to the pending quantity only for raw material requests, else 0.
- For a packed row the returned `sales_order_item` is the packed row's name, not an order row.

**Formula**

pending = round(stock qty - counted Work Order output, precision); if pending == 0: pending = stock qty x overproduction % / 100

**Evidence** [sales_order.py L2495–2557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2495-L2557) `get_work_order_items`; [get_item_details.py L2129–2145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2129-L2145) `get_default_bom`

**Tests cited** `TestSalesOrder.test_work_order_items_need_sales_order_read`, `TestSalesOrder.test_make_work_order_for_duplicate_product_bundle_rows`

---

<a id="e-sell-order-430"></a>

### E-SELL-ORDER-430 · Subcontracting inward order request refused when nothing remains

`validation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_subcontracting_inward_order` · applies to Sales Order, Subcontracting Inward Order · confidence high

The request is refused for an order whose status is Closed or On Hold. It is then refused when no order row has stock quantity (`stock_qty`) greater than its `subcontracted_qty`. Otherwise the inward order is mapped.

**Refused when**

- The order status is Closed or On Hold: refused naming the order and status.
- No row has unsubcontracted quantity: refused because the order is fully subcontracted.

**Edge cases**

- An order with no rows counts as fully subcontracted.

**Evidence** [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [sales_order.py L2566–2571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2566-L2571) `make_subcontracting_inward_order`; [sales_order.py L2574–2581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2574-L2581) `is_so_fully_subcontracted`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-431"></a>

### E-SELL-ORDER-431 · Subcontracting inward order mapped from a Sales Order

`integration` · trigger `called-by:make_subcontracting_inward_order` · applies to Sales Order, Subcontracting Inward Order · confidence high

A submitted order maps to an unsaved inward order whose service lines are the rows with stock quantity above the subcontracted quantity, linked through `sales_order_item`; quantity, finished good quantity and amount are not copied, nor are the header totals. Item tables already present in a passed target are removed first. When the customer has exactly one enabled warehouse that is not a rejected warehouse, it becomes `customer_warehouse`. The inward order then builds its finished good lines.

**Refused when**

- The order is not submitted: the mapping is refused.

**Edge cases**

- With zero or several matching warehouses the customer warehouse is left empty.

**Evidence** [sales_order.py L2585–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2585-L2597) `get_mapped_subcontracting_inward_order.post_process`; [sales_order.py L2599–2631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2599-L2631) `get_mapped_subcontracting_inward_order`

---

<a id="e-sell-order-432"></a>

### E-SELL-ORDER-432 · Database criteria for pending and short-billed rows

`calculation` · trigger `called-by:get_potentially_billable_item_criterion` · applies to Sales Order, Sales Invoice · confidence high

Order lists for invoicing repeat the mapper tests inside the database query. The billed quantity is the sum of quantity times `conversion_factor` over submitted invoice rows of the order row, divided by the row `conversion_factor` (zero when none). A row has pending quantity when ordered less billed, rounded, is above zero and also either ordered less uncredited returns less billed, or delivered less billed, rounds above zero; uncredited returns are `returned_qty` less the credit-note returned quantity. It is short on amount when ordered less billed rounds to zero or less and the absolute billed amount is below the absolute row amount. All rounding uses the order row quantity precision.

**Edge cases**

- Quantity already in an unsaved invoice and the caller's row selection are unknown to these queries.
- Rounding is applied to each difference in the database, whereas the mapper rounds the final pending figure once.
- A port must keep these criteria and the mapper in step.

**Evidence** [sales_order.py L2634–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2634-L2640) `get_credit_note_return_criterion`; [sales_order.py L2643–2653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2643-L2653) `get_billed_qty_query`; [sales_order.py L2656–2682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2656-L2682) `get_pending_qty_criterion`; [sales_order.py L2685–2690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2685-L2690) `get_qty_billed_below_amount_criterion`

---

<a id="e-sell-order-433"></a>

### E-SELL-ORDER-433 · Row-level test for a potentially billable order

`validation` · trigger `called-by:has_potentially_billable_items` · applies to Sales Order, Sales Invoice · confidence high

A row qualifies when it is a zero-quantity row of an order with `has_unit_price_items`, or when its quantity is not zero and either it has amount headroom and pending quantity, or it is short on amount (see [E-SELL-ORDER-432](/kb/rules/e-sell-order-4/#e-sell-order-432)). Amount headroom means the row `base_amount` is zero or the absolute billed amount is below the absolute amount times (1 + allowance / 100), the allowance being the item's `over_billing_allowance` when not zero, else the Accounts Settings value.

**Settings**

- Accounts Settings `over_billing_allowance`; Item `over_billing_allowance`.

**Edge cases**

- A unit price row qualifies permanently, however much was billed.

**Evidence** [sales_order.py L2693–2710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2693-L2710) `get_potentially_billable_item_criterion`

**Tests cited** `TestSalesOrder.test_fully_billed_order_is_not_offered_within_billing_allowance`

---

<a id="e-sell-order-434"></a>

### E-SELL-ORDER-434 · Billable flag sent with the order form

`data-model` · trigger `called-by:SalesOrder.onload` · applies to Sales Order · confidence high

When a submitted order whose status is neither Closed nor On Hold is opened, the form receives a flag `has_potentially_billable_items` that is true when at least one of its rows passes the row test (see [E-SELL-ORDER-433](/kb/rules/e-sell-order-4/#e-sell-order-433)). The query stops at the first matching row and joins the Item for its allowance, keeping rows whose item record is missing.

**Edge cases**

- For draft, cancelled, Closed or On Hold orders the flag is not set.

**Evidence** [sales_order.py L260–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L260-L264) `SalesOrder.onload`; [sales_order.py L2713–2729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2713-L2729) `has_potentially_billable_items`

---

<a id="e-sell-order-435"></a>

### E-SELL-ORDER-435 · Search of orders that can still be invoiced

`data-model` · trigger `client` · applies to Sales Order, Sales Invoice · confidence high

The invoice dialog searches Sales Orders that still have a billable row, through a GET-only method that applies the user's permissions and the dialog filters: submitted, not Closed or On Hold, same company and, for subcontracted invoices, subcontracted orders. Typed text is matched as a substring against the order name and against those title and search fields whose field type is one of the link search types; without text there is no text filter. Each order is returned once however many of its rows qualify, with name, customer, transaction date and creation time. Results are ordered by transaction date and then creation time, oldest first, and paged with `page_len` as the limit and `start` as the offset.

**Evidence** [sales_order.py L2732–2779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2732-L2779) `get_potentially_billable_sales_orders`; [sales_invoice.js L350–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L350-L358) `<module>`

---

<a id="e-sell-order-436"></a>

### E-SELL-ORDER-436 · Linked documents shown on the Sales Order dashboard

`data-model` · trigger `client` · applies to Sales Order · confidence high

The dashboard finds linked records through a `sales_order` field by default, but Delivery Note through `against_sales_order`, Journal Entry, Payment Entry and Payment Request through `reference_name`, Auto Repeat through `reference_document`, Maintenance Visit through `prevdoc_docname` and Stock Reservation Entry through `voucher_no`. Quotation, BOM, Blanket Order and Purchase Order are read from order row links (`prevdoc_docname`, `bom_no`, `blanket_order`, `purchase_order`). The groups also list Sales Invoice, Pick List, Maintenance Schedule, Proforma Invoice, Material Request, Project, Work Order, Delivery Schedule Item and Subcontracting Inward Order.

**Evidence** [sales_order_dashboard.py L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_dashboard.py#L4-L42) `get_data`

---

<a id="e-sell-order-437"></a>

### E-SELL-ORDER-437 · Item and warehouse index on order rows

`data-model` · trigger `called-by:on_doctype_update` · applies to Sales Order · confidence high

When the order row table definition is updated, the database gets a combined index on `item_code` and `warehouse` of Sales Order Item. It affects query speed only and imposes no uniqueness rule.

**Porting notes**

- A port should index order rows by item and warehouse, since quantities per item and warehouse are queried.

**Evidence** [sales_order_item.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order_item/sales_order_item.py#L107-L108) `on_doctype_update`

---

<a id="e-sell-order-438"></a>

### E-SELL-ORDER-438 · Stock balance shortcut on a quotation row

`report` · trigger `client` · applies to Quotation, Quotation Item · confidence high

The `stock_balance` button of a quotation item row opens the Stock Balance report filtered by the row's `item_code` only. It passes no warehouse or company.

**Evidence** [quotation.js L405–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L405-L409) `<module>`

---

<a id="e-sell-order-439"></a>

### E-SELL-ORDER-439 · Copying group details saves the form as sent

`automation` · trigger `client` · applies to Customer · confidence high

The customer form offers the group copy of [E-SELL-ORDER-016](/kb/rules/e-sell-order-1/#e-sell-order-016) on a saved customer that has a `customer_group`, through `get_customer_group_details`, and reloads the form afterwards. The method runs on the document as the form sends it, after a read permission check, and its final save therefore also stores any other unsaved edits on the form.

**Edge cases**

- The save is an ordinary one, so a user without write access on the customer cannot complete the copy.

**Evidence** [customer.js L156–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L156-L202) `<module>`; [customer.js L283–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.js#L283-L292) `<module>`; [customer.py L238–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L238-L266) `Customer.get_customer_group_details`; [handler.py L324–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L324-L331) `run_doc_method`

---

<a id="e-sell-order-440"></a>

### E-SELL-ORDER-440 · Quotation mapping leaves party contact choice to the quotation

`defaulting` · trigger `api:erpnext.selling.doctype.customer.customer.make_quotation` · applies to Customer, Quotation · confidence high

Unlike the Opportunity and Payment Entry mappings ([E-SELL-ORDER-040](/kb/rules/e-sell-order-1/#e-sell-order-040)), the quotation mapping of [E-SELL-ORDER-037](/kb/rules/e-sell-order-1/#e-sell-order-037) does not copy the customer's primary address or contact itself; it relies on the quotation's own `set_missing_values`. When a `target_doc` is supplied the customer is mapped into that draft, and its price list and currency are replaced only if the customer has defaults.

**Evidence** [customer.py L582–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L582-L604) `make_quotation`

---

<a id="e-sell-order-441"></a>

### E-SELL-ORDER-441 · Installation quantities may not be negative

`validation` · trigger `on_submit, on_cancel` · applies to Installation Note · confidence high

When an Installation Note is submitted or cancelled, the quantity check of the status updater looks at every child row and refuses a negative `qty`, because the note is not a return. A zero quantity passes.

**Refused when**

- A row has a negative quantity; the item is named.

**Evidence** [installation_note.py L168–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L168-L175) `InstallationNote`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`; [status_updater.py L306–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L306-L312) `StatusUpdater.validate_qty`

---

<a id="e-sell-order-442"></a>

### E-SELL-ORDER-442 · Declaring a quotation lost: order of checks and writes

`state` · trigger `api:erpnext.selling.doctype.quotation.quotation.Quotation.declare_enquiry_lost` · applies to Quotation · confidence high

Beyond [E-SELL-ORDER-305](/kb/rules/e-sell-order-3/#e-sell-order-305): the write permission check comes first, then the submitted state, then the ordered state, and only then the presence of reasons. Once allowed, `status` and a filled `detailed_reason` (into `order_lost_reason`) are written directly to the database before the reasons are validated. Each reason row is appended to `lost_reasons` and each competitor to `competitors`, the opportunities are recomputed with the requested value Lost, the lead is refreshed and the quotation is saved.

**Refused when**

- The quotation is not submitted.
- No lost reason is given.
- A supplied lost reason is not in the Quotation Lost Reason list visible to the user.
- The quotation is partially or fully ordered.

**Evidence** [quotation.py L301–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L301-L338) `Quotation.declare_enquiry_lost`

---

<a id="e-sell-order-443"></a>

### E-SELL-ORDER-443 · Returns reduce the customer sales trend

`report` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_overview` · applies to Customer, Sales Invoice · confidence high

Beyond [E-SELL-ORDER-061](/kb/rules/e-sell-order-1/#e-sell-order-061): the invoice filter of the trend does not exclude returns (`is_return`), so the `base_net_total` of credit notes is added with its sign to the month of its posting date and a month can be zero or negative.

**Evidence** [customer_overview.py L121–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L121-L129) `invoice_filters`; [customer_overview.py L290–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L290-L304) `trend`; [customer_overview.py L405–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L405-L405) `unpaid_invoices`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-444"></a>

### E-SELL-ORDER-444 · Company list access check is on the customer only

`permission` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_companies` · applies to Customer · confidence high

Beyond [E-SELL-ORDER-073](/kb/rules/e-sell-order-1/#e-sell-order-073): the access check of the company list is made without a company, so only read permission on the customer is required and the Company user permission test of the other overview methods is not applied by it. Restriction of the listed companies relies on the permission-filtered lists.

**Refused when**

- The user may not read the customer.

**Evidence** [customer_overview.py L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L79-L85) `check_access`; [customer_overview.py L507–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L507-L523) `get_customer_companies`

---

<a id="e-sell-order-445"></a>

### E-SELL-ORDER-445 · Unreserved quantity check adds no permission test of its own

`permission` · trigger `api:has_unreserved_stock` · applies to Sales Order · confidence medium

The routine that lists rows still to be reserved is exposed as a public document action and makes no permission check of its own, unlike reserving and unreserving. When it is called through the framework's document method entry point, that entry point checks read permission on the order. The form load runs it for both item rows and packed rows. It completes rule [E-SELL-ORDER-373](/kb/rules/e-sell-order-4/#e-sell-order-373).

**Porting notes**

- Keep the read permission check on the order at whatever entry point replaces the framework one.

**Evidence** [sales_order.py L983–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L983-L997) `SalesOrder.has_unreserved_stock`; [sales_order.py L253–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L253-L255) `SalesOrder.onload`; [handler.py L323–331](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/handler.py#L323-L331) `run_doc_method`

---

<a id="e-sell-order-446"></a>

### E-SELL-ORDER-446 · Caller of the reservation action chooses the source mode

`integration` · trigger `api:create_stock_reservation_entries` · applies to Sales Order, Stock Reservation Entry · confidence high

The public reservation action passes the requested rows, the from_voucher_type and the notify flag straight to the internal routine. A caller naming Pick List or Purchase Receipt therefore gets that mode: quantities are read as stock units instead of being multiplied by the conversion factor, and the source document fields are stored. Permission is covered by rule [E-SELL-ORDER-375](/kb/rules/e-sell-order-4/#e-sell-order-375).

**Porting notes**

- Do not let an outside caller claim a source document.

**Evidence** [sales_order.py L1000–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1000-L1008) `SalesOrder.create_stock_reservation_entries`; [sales_order.py L1033–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1033-L1040) `SalesOrder._create_stock_reservation_entries`; [stock_reservation_entry.py L1992–2000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1992-L2000) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L2147–2150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2147-L2150) `create_stock_reservation_entries_for_so_items`

---

<a id="e-sell-order-447"></a>

### E-SELL-ORDER-447 · Reading a delivery schedule relies on read access to the order

`permission` · trigger `api:get_delivery_schedule` · applies to Sales Order, Delivery Schedule Item · confidence medium

The delivery schedule reader is a public document action with no permission check of its own; it returns lines filtered to this order and the row identifier it is given, so access rests on the right to read the order. The returned fields are described in rule [E-SELL-ORDER-379](/kb/rules/e-sell-order-4/#e-sell-order-379).

**Evidence** [sales_order.py L1095–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1095-L1101) `SalesOrder.get_delivery_schedule`

---

<a id="e-sell-order-449"></a>

### E-SELL-ORDER-449 · Bulk delivery cut off setting is readable by any signed in caller

`permission` · trigger `api:is_enable_cutoff_date_on_bulk_delivery_note_creation` · applies to Selling Settings, Sales Order · confidence high

The server method behind the bulk delivery cut off returns the Selling Settings value without any permission check, so users who cannot read Selling Settings can still learn it. How the list uses it is rule [E-SELL-ORDER-384](/kb/rules/e-sell-order-4/#e-sell-order-384).

**Settings**

- Selling Settings `enable_cutoff_date_on_bulk_delivery_note_creation`

**Evidence** [sales_order.py L1268–1270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1268-L1270) `is_enable_cutoff_date_on_bulk_delivery_note_creation`

---

<a id="e-sell-order-450"></a>

### E-SELL-ORDER-450 · Bulk close and re-open goes through the single order status change

`state` · trigger `api:close_or_unclose_sales_orders` · applies to Sales Order · confidence high

The bulk list action changes each eligible order through the same status routine as a single change, so closing is refused while stock is reserved and re-opening rechecks the blanket order and credit limit. Closing is attempted only while per_delivered or per_billed is below 100. It completes rule [E-SELL-ORDER-385](/kb/rules/e-sell-order-4/#e-sell-order-385).

**Refused when**

- A name that is not a text value is rejected.

**Evidence** [sales_order.py L1273–1296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1273-L1296) `close_or_unclose_sales_orders`; [sales_order.py L711–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L711-L722) `SalesOrder.update_status`

---

<a id="e-sell-order-451"></a>

### E-SELL-ORDER-451 · Quantity still to be requested from a Sales Order row

`calculation` · trigger `api:make_material_request` · applies to Sales Order, Material Request · confidence high

For an ordinary row the quantity to request is the ordered quantity, less the already requested quantity converted to the order unit, less the delivered quantity when positive. For a packed component it is the component quantity, less the requested quantity, less the delivered quantity of the parent row times components per parent unit taken from the order. Only rows with a remainder above zero are mapped, and no rounding is applied.

**Edge cases**

- A negative delivered quantity from returns does not raise the amount to request.
- Drop shipped rows are not excluded from the request.

**Formula**

row: qty - requested_qty / (conversion_factor or 1) - max(delivered_qty, 0); packed: qty - requested_qty - max(parent delivered * qty / parent qty, 0)

**Evidence** [sales_order.py L1327–1335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1327-L1335) `make_material_request.get_remaining_qty`; [sales_order.py L1337–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1337-L1352) `make_material_request.get_remaining_packed_item_qty`; [sales_order.py L1389–1408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1389-L1408) `make_material_request`; [sales_order.py L1299–1315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1299-L1315) `get_requested_item_qty`

---

<a id="e-sell-order-452"></a>

### E-SELL-ORDER-452 · Source and permission checks of the Delivery Note mapping and how its options arrive

`permission` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_delivery_note` · applies to Sales Order, Delivery Note · confidence high

A Delivery Note can be mapped only from a submitted Sales Order (`docstatus` 1); the caller needs create permission on the target and read permission on the order. When the function is called without `kwargs` (the form's create action and bulk creation), only `for_reserved_stock` and `skip_item_mapping` are taken from the request arguments. When it is called with `kwargs` (the Delivery Note's get-items dialog, or Pick List delivery), those keys, including `filtered_children` and `ignore_pricing_rule`, come from the caller. Pick List delivery passes `skip_item_mapping`, so only the header, taxes and sales team are mapped and the pick list supplies the rows.

**Refused when**

- The source Sales Order is not submitted: the mapping is refused naming the failed condition.

**Edge cases**

- The mapper itself has no check on the order status Closed or On Hold; callers filter such orders (see [E-SELL-ORDER-207](/kb/rules/e-sell-order-2/#e-sell-order-207) and the get-items dialog of the Delivery Note).

**Evidence** [sales_order.py L1483–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1483-L1489) `make_delivery_note`; [sales_order.py L1498–1498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1498-L1498) `make_delivery_note`; [sales_order.py L1577–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1577-L1577) `make_delivery_note`; [pick_list.py L2069–2072](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2069-L2072) `create_delivery_from_so`; [delivery_note.js L150–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L150-L190) `<module>`; [mapper.py L14–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L14-L35) `make_mapped_doc`; [mapper.py L39–55](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L39-L55) `map_docs`; [mapper.py L93–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L93-L101) `get_mapped_doc`; [multi_select_dialog.js L88–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/multi_select_dialog.js#L88-L102) `<module>`; [sales_order.py L1510–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1510-L1513) `make_delivery_note.select_item`

---

<a id="e-sell-order-453"></a>

### E-SELL-ORDER-453 · Cost center of delivery rows mapped from a Sales Order

`defaulting` · trigger `called-by:make_delivery_note` · applies to Delivery Note · confidence high

Each delivery row mapped from an order gets its cost center from the first non-empty of: the cost center of the order's project, the item's `buying_cost_center` for the company, and the item group's `buying_cost_center` for the company. Note that the buying cost center is used, although the document is a sale. The value is assigned even when all three are empty.

**Edge cases**

- The item defaults helper returns the item's own values merged with the company's default row, so the assignment happens for every existing item.
- The sales invoice mapping uses the selling cost center instead (see [E-SELL-ORDER-455](/kb/rules/e-sell-order-4/#e-sell-order-455)).

**Formula**

cost_center = project cost_center, else item buying_cost_center, else item group buying_cost_center

**Evidence** [sales_order.py L1567–1575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1567-L1575) `make_delivery_note.update_item`; [item.py L1720–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1729) `get_item_defaults`; [item_group.py L90–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L101) `get_item_group_defaults`

---

<a id="e-sell-order-454"></a>

### E-SELL-ORDER-454 · Bulk creation of Delivery Notes from Sales Orders

`automation` · trigger `called-by:erpnext.utilities.bulk_transaction.job` · applies to Sales Order, Delivery Note · confidence high

In bulk creation the background job first drops selected orders whose status is On Hold or Closed, then maps each remaining order inside its own savepoint. The mapping names the target rows before building bundle components so that components link to their rows. When item mapping was not skipped and no row qualified (for example because of the delivery date cut-off), no document is returned and nothing is inserted. A returned document is inserted as a draft with validation skipped and mandatory fields not enforced. A failure rolls back only that order and writes a Failed log entry.

**Conditions**

- `frappe.flags.bulk_transaction` is set by the bulk task.

**Settings**

- Selling Settings `enable_cutoff_date_on_bulk_delivery_note_creation` makes the list view ask for `until_delivery_date` (see [E-SELL-ORDER-384](/kb/rules/e-sell-order-4/#e-sell-order-384)).

**Edge cases**

- An order that produced no document is still logged as Success.
- Reserved stock mode is not requested by bulk creation.

**Evidence** [bulk_transaction.py L34–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L34-L37) `transaction_processing`; [bulk_transaction.py L136–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L136-L161) `update_log`; [bulk_transaction.py L214–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L214-L222) `task`; [sales_order.py L1534–1537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1534-L1537) `make_delivery_note.set_missing_values`; [sales_order.py L1640–1643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1640-L1643) `make_delivery_note`; [sales_order.py L1268–1270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1268-L1270) `is_enable_cutoff_date_on_bulk_delivery_note_creation`; [sales_order_list.js L88–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order_list.js#L88-L113) `<module>`

---

<a id="e-sell-order-455"></a>

### E-SELL-ORDER-455 · Cost center and deferred revenue flag of invoice rows made from an order

`defaulting` · trigger `called-by:make_sales_invoice` · applies to Sales Invoice · confidence high

When the order has a project, the invoice row's cost center is first set to the project's cost center. For a row with an item, `enable_deferred_revenue` is copied from the Item, and then the item's `selling_cost_center` for the company, or else the item group's `selling_cost_center`, replaces the cost center when one exists. An item or item group selling cost center therefore wins over the project's.

**Edge cases**

- A project without a cost center clears the mapped value before the item defaults are applied.

**Evidence** [sales_order.py L1790–1801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1790-L1801) `make_sales_invoice.update_item`; [item.py L1720–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1729) `get_item_defaults`; [item_group.py L90–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L101) `get_item_group_defaults`

---

<a id="e-sell-order-456"></a>

### E-SELL-ORDER-456 · Advances, bundle components and reserved serials on a mapped invoice

`automation` · trigger `called-by:make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence high

After the header values are set, advances are pulled onto the invoice when `allocate_advances_automatically` is on, without the Payment Entry and Journal Entry read permission test of the manual fetch action. Returns get no advance rows. Bundle components are then rebuilt, and the order's open reservations that are serial or batch based are carried to the matching component rows (see [E-SELL-ORDER-391](/kb/rules/e-sell-order-4/#e-sell-order-391)).

**Settings**

- Stock Settings `use_serial_batch_fields` decides how the reserved serial and batch numbers are written.

**Edge cases**

- Each advance is allocated up to the amount still to be allocated, in the order returned by the advance query.

**Evidence** [sales_order.py L1743–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1743-L1754) `make_sales_invoice.postprocess`; [accounts_controller.py L1906–1953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1906-L1953) `AccountsController`; [stock_reservation_entry.py L1281–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1281-L1305) `get_sre_details_for_voucher`

---

<a id="e-sell-order-457"></a>

### E-SELL-ORDER-457 · Permission handling and request arguments of the invoice mapping

`permission` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_sales_invoice` · applies to Sales Order, Sales Invoice · confidence medium

The invoice mapping is an externally callable method whose arguments include `ignore_permissions` (default false). Unless it is true, the caller needs create permission on the invoice and read permission on the order. `args` may be a JSON string or an object and is treated as empty when absent; it carries `skip_item_mapping` and `filtered_children`.

**Porting notes**

- Because `ignore_permissions` is a parameter of the public method, a port should not let a remote caller set it; only internal callers such as the payment request need it.

**Open questions**

- Whether the framework strips `ignore_permissions` from remote requests before the method runs was not established.

**Evidence** [sales_order.py L1661–1671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1661-L1671) `make_sales_invoice`; [sales_order.py L1757–1757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1757-L1757) `make_sales_invoice.set_missing_values`; [sales_order.py L1887–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1887-L1890) `make_sales_invoice`; [mapper.py L93–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L93-L101) `get_mapped_doc`; [sales_order.py L1803–1806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1803-L1806) `make_sales_invoice.select_item`; [sales_order.py L1867–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1867-L1867) `make_sales_invoice`

---

<a id="e-sell-order-459"></a>

### E-SELL-ORDER-459 · Work Order creation request: request values and checks not made

`automation` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_work_orders` · applies to Sales Order, Work Order · confidence high

This adds to [E-SELL-ORDER-416](/kb/rules/e-sell-order-4/#e-sell-order-416). The request is accepted only as POST, and its `items` text holds a list under the key `items`. The company and project of every Work Order come from the request, not from the order, and the line description and warehouse (`fg_warehouse`) come from the request lines. The quantity check refuses only an empty or zero `pending_qty`, so a negative quantity passes this step.

**Refused when**

- A line has no BOM: refused asking to select one for the item.
- A line has no quantity: refused asking to select one for the item.

**Edge cases**

- A line refused after earlier inserts raises out of the request, so the earlier Work Orders depend on the request transaction being rolled back.

**Evidence** [sales_order.py L2193–2224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2193-L2224) `make_work_orders`

---

<a id="e-sell-order-460"></a>

### E-SELL-ORDER-460 · Production Plan from a Sales Order: header values and the open-order test

`integration` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_production_plan` · applies to Sales Order, Production Plan · confidence high

This adds to [E-SELL-ORDER-417](/kb/rules/e-sell-order-4/#e-sell-order-417). The unsaved plan takes the order's company, `get_items_from` Sales Order and today's posting date, and one order line with the order date, customer and `base_grand_total`. Besides the conditions of that rule, the order counts as open only when some row has stock quantity less the stock reserved from stock greater than `production_plan_qty`, and an active BOM exists for a row item, its template or one of its packed components. Reserved quantity that comes from Work Order output already counted by the plan quantity is not subtracted.

**Refused when**

- The order is not in the open list: refused as not available for production.
- Loading the items gives no line to produce: refused with the same message.

**Formula**

open row: stock_qty - (stock_reserved_qty - reserved Work Order output) &gt; production_plan_qty and delivered_qty &lt; qty

**Evidence** [sales_order.py L2227–2257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2227-L2257) `make_production_plan`; [production_plan.py L2289–2342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2289-L2342) `get_sales_orders`; [production_plan.py L2373–2385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2373-L2385) `_required_qty_for_mr`; [production_plan.py L1516–1518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1516-L1518) `_reserved_qty_from_stock`

---

<a id="e-sell-order-461"></a>

### E-SELL-ORDER-461 · How the raw materials of an order request are determined

`calculation` · trigger `called-by:make_raw_material_request` · applies to Sales Order, Material Request · confidence medium

The planning routine requires read permission on Production Plan. It refuses when no chosen line has an item code, and when a line with a BOM has no planned quantity (the line's `required_qty` or `planned_qty`). For a line with a chosen `bom` and `required_qty`, non-stock items are included and subcontracted items are included only with `include_exploded_items`, which also selects the exploded BOM instead of its direct items. Required quantity per material is the BOM quantity less available quantity, never below zero, where availability is the positive projected quantity only when `ignore_existing_ordered_qty` is ticked and is otherwise taken as zero; safety stock counts only with `include_safety_stock`.

**Refused when**

- The user lacks read permission on Production Plan.
- No chosen line has an item code: refused because items to manufacture are required.
- A line with a BOM has no planned quantity: refused asking to enter it for that row.

**Edge cases**

- The dialog box starts unticked, so by default stock already available or on order does not reduce the request.
- Rounding to purchase units and whole-number units is done by the planning routine (see the Production Planning package).

**Formula**

required = max(0, qty - (available - safety stock)); available = max(0, projected_qty) - already consumed when ignore_existing_ordered_qty, else - already consumed

**Evidence** [production_plan.py L2512–2513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2512-L2513) `get_items_for_material_requests`; [production_plan.py L2344–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2344-L2356) `get_sales_orders`; [sales_order.py L2294–2294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2294-L2294) `make_raw_material_request`; [production_plan.py L2374–2386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2374-L2386) `_required_qty_for_mr`; [production_plan.py L2534–2546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2534-L2546) `get_items_for_material_requests`; [production_plan.py L2572–2606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2572-L2606) `get_items_for_material_requests`; [production_plan.py L2625–2640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L2625-L2640) `get_items_for_material_requests`; [sales_order.py L2275–2275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2275-L2275) `make_raw_material_request`

---

<a id="e-sell-order-462"></a>

### E-SELL-ORDER-462 · Work Order output counted against a Sales Order row

`calculation` · trigger `called-by:get_work_order_items` · applies to Work Order, Sales Order · confidence high

A Closed Work Order counts only its `produced_qty`. Any other submitted Work Order counts the larger of `produced_qty` and its planned quantity less process loss. The process loss is the larger of the recorded `process_loss_qty` and the planned quantity times the Production Plan line's `process_loss_percentage` divided by 100. The recorded loss is taken as zero when the order is completed based on Manufactured Qty (`complete_work_order_based_on`).

**Edge cases**

- Without a Production Plan line the planned loss percentage is zero.

**Formula**

counted = produced_qty if Closed else max(produced_qty, qty - max(recorded loss, qty x process_loss_percentage / 100))

**Evidence** [work_order.py L3968–3982](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3968-L3982) `qty_against_sales_order`; [sales_order.py L2526–2526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2526-L2526) `get_work_order_items`

---

<a id="e-sell-order-463"></a>

### E-SELL-ORDER-463 · Finished good lines and service quantities of a mapped inward order

`calculation` · trigger `called-by:get_mapped_subcontracting_inward_order` · applies to Subcontracting Inward Order, Sales Order · confidence high

For each service line with a finished good, the available stock quantity is the order row's `stock_qty` less `subcontracted_qty`, and lines with nothing available are skipped. The service line records it as `required_qty`. The conversion factor is order `stock_qty` divided by `fg_item_qty`, the finished good quantity is available divided by that factor (rounded to the order quantity precision), and the service quantity is available times order `qty` divided by `stock_qty`, with amount equal to quantity times rate, each rounded to field precision. A finished good line is added with that quantity, factor, the finished good's BOM, the order row delivery date and the link to the order row.

**Refused when**

- A service line without a finished good is refused, asking to select one.

**Formula**

fg_item_qty = available / (stock_qty / fg_item_qty of order); qty = available x order qty / order stock_qty; amount = qty x rate

**Evidence** [subcontracting_inward_order.py L227–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L227-L268) `SubcontractingInwardOrder.populate_items_table`; [sales_order.py L2597–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2597-L2597) `get_mapped_subcontracting_inward_order.post_process`

---

<a id="e-sell-order-464"></a>

### E-SELL-ORDER-464 · Delivery calendar: status and date boundaries

`data-model` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.get_events` · applies to Sales Order · confidence high

This adds to [E-SELL-ORDER-408](/kb/rules/e-sell-order-4/#e-sell-order-408). The calendar applies no filter on order status, so Closed and On Hold orders appear while they are not cancelled (`docstatus` below 2). Both ends of the requested range are included. The caller's `filters` are turned into extra conditions, and the user's record restrictions are appended.

**Refused when**

- The user has only select permission on Sales Order: refused as not permitted.

**Evidence** [sales_order.py L1968–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1968-L1988) `get_events`

---

<a id="e-sell-order-466"></a>

### E-SELL-ORDER-466 · Checks of the shared inter company routine for a Sales Order source

`integration` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.make_inter_company_purchase_order` · applies to Sales Order, Purchase Order · confidence high

This adds to [E-SELL-ORDER-420](/kb/rules/e-sell-order-4/#e-sell-order-420). For a Sales Order source the target is a Purchase Order, already received quantities are looked up by `sales_order_item`, the routine checks that the order was not itself made from the counterpart document, and it validates the inter company transaction before mapping. The conversion rates of the new document are reset to zero before missing values are filled, so that they are determined again.

**Evidence** [sales_order.py L2333–2337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2333-L2337) `make_inter_company_purchase_order`; [sales_invoice.py L3253–3284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3253-L3284) `make_inter_company_transaction`; [sales_invoice.py L3282–3290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3282-L3290) `make_inter_company_transaction.update_details`

---

<a id="e-sell-order-468"></a>

### E-SELL-ORDER-468 · Reservation feature flag method has no permission test of its own

`permission` · trigger `api:erpnext.selling.doctype.sales_order.sales_order.get_stock_reservation_status` · applies to Sales Order · confidence high

This adds to [E-SELL-ORDER-192](/kb/rules/e-sell-order-2/#e-sell-order-192). The externally callable method takes no arguments, checks no role or document permission of its own and returns the Stock Settings value `enable_stock_reservation` unchanged.

**Settings**

- Stock Settings `enable_stock_reservation`.

**Evidence** [sales_order.py L2560–2562](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2560-L2562) `get_stock_reservation_status`

---
