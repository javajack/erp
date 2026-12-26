---
title: "E-CTL-STOCK: rules 362 to 451"
description: "Rule catalogue for Stock and subcontracting controllers, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Stock and subcontracting controllers](/kb/inventory/e-ctl-stock/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-stock-362"></a>

### E-CTL-STOCK-362 · Update existing secondary rows

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_secondary_items` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Index existing records by pair, keeping the last. On cancellation delete without permission checks if prior production minus absolute grouped change is exactly zero. Otherwise add the signed change and bulk persist without updating modification time. Ignore unmatched query combinations.

**Conditions**

- An existing secondary row's item and warehouse pair occurs in grouped production.
- The entry is linked for Manufacture and marked secondary or valuation rows produced a nonempty map.

**Edge cases**

- The stored produced quantity is not rounded before the exact zero test, so a floating point residue keeps the row.

**Evidence** [subcontracting_inward_controller.py L1036–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1036-L1069) `SubcontractingInwardController.update_inward_order_secondary_items`; [subcontracting_inward_controller.py L1004–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1004-L1034) `SubcontractingInwardController.update_inward_order_secondary_items`

---

<a id="e-ctl-stock-363"></a>

### E-CTL-STOCK-363 · Create secondary rows

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_secondary_items` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Use the last marked row for each pair and the first finished code. Create an order secondary child at count plus one with item, finished code, stock unit, target, grouped production, secondary category, zero delivered and Work Order finished link. Insert bypassing permissions and submit. Even cancellation has no separate exclusion here.

**Conditions**

- The grouped item and target pair was absent from existing results.
- The entry is linked for Manufacture and marked secondary or valuation rows produced a nonempty map.

**Edge cases**

- The first finished row is looked up whenever the grouped map is nonempty, even if no row has to be created, and its absence raises a system error.

**Open questions**

- The order row requires a secondary item type, while the stock rows are selected by secondary item type or valuation type; whether a row can carry only a valuation type, which would make the insert fail, was not established.

**Evidence** [subcontracting_inward_controller.py L1071–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1071-L1096) `SubcontractingInwardController.update_inward_order_secondary_items`; [subcontracting_inward_controller.py L1004–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1004-L1034) `SubcontractingInwardController.update_inward_order_secondary_items`; [subcontracting_inward_order_secondary_item.json L99–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_secondary_item/subcontracting_inward_order_secondary_item.json#L99-L107) `<module>`

---

<a id="e-ctl-stock-364"></a>

### E-CTL-STOCK-364 · Release cancelled customer receipts

`state` · trigger `on_cancel of Stock Entry` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Release unused Work Order reservations first and then adjust inward reservations in release mode. Other purposes do nothing here. The cancellation caller runs this before reversing stock.

**Conditions**

- The purpose is Receive from Customer.

**Edge cases**

- The inward order reservations are reduced in place and stay submitted; none is cancelled.
- Their reduction uses the adjustment of rules [E-CTL-STOCK-372](/kb/rules/e-ctl-stock-4/#e-ctl-stock-372) to [E-CTL-STOCK-376](/kb/rules/e-ctl-stock-4/#e-ctl-stock-376), which takes from any submitted reservation of the order row, not only those this receipt created.

**Evidence** [subcontracting_inward_controller.py L1098–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1098-L1101) `SubcontractingInwardController.cancel_stock_reservation_entries_for_inward`; [stock_entry.py L865–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L865-L869) `StockEntry.on_cancel`

---

<a id="e-ctl-stock-365"></a>

### E-CTL-STOCK-365 · Remove stale inward links

`state` · trigger `on_cancel` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Check for the detail across received, finished and secondary inward tables. Persist a null reference only if none exists. Preserve any reference still resolving in at least one table.

**Conditions**

- The entry links an inward order and a row has an inward detail.

**Evidence** [subcontracting_inward_controller.py L1103–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1103-L1116) `SubcontractingInwardController.remove_reference_for_additional_items`

---

<a id="e-ctl-stock-366"></a>

### E-CTL-STOCK-366 · Reserve customer receipts

`state` · trigger `on_submit` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Reload each row and create a Stock Reservation Entry for the company, inward order and detail. Set voucher, reserved and available quantity to transfer quantity. Use row item, stock unit, target or fallback source warehouse and cached tracking flags. Use Qty without a bundle, otherwise Serial and Batch and copy serial, batch, signed quantity and warehouse per child. Submit each reservation and show a green alert after the loop. Creation follows inward detail updates at submission and has no local stock reservation setting guard. The submission of each reservation applies the checks of rule [E-CTL-STOCK-451](/kb/rules/e-ctl-stock-4/#e-ctl-stock-451).

**Conditions**

- The purpose is Receive from Customer.

**Steps**

1. Reload each receipt line and prepare a reservation with its order detail.
2. Copy any bundle tracking entries before submission.
3. Submit the reservations and notify the user after processing the table.

**Edge cases**

- The reservation is submitted with the permissions of the current user.

**Evidence** [subcontracting_inward_controller.py L1118–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1118-L1147) `SubcontractingInwardController.create_stock_reservation_entries_for_inward`; [subcontracting_inward_controller.py L29–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L29-L34) `SubcontractingInwardController.on_submit_subcontracting_inward`

---

<a id="e-ctl-stock-367"></a>

### E-CTL-STOCK-367 · Prevent unsafe batch release reversal

`validation` · trigger `called-by:SubcontractingInwardController.validate_no_later_work_order_reservation` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Group by detail and check later Work Order reservations. Skip a reservation specifying a different batch. A reservation without a batch matches all listed batches for that detail. Skip the query if no eligible rows exist. When linked, read all bundle children by parent without status or ordering constraints, collecting distinct populated serials and batches separately. Otherwise split direct serial text at commas and newlines, trim and discard empty tokens and take the single populated direct batch.

**Conditions**

- The row has an inward detail, the Item is not serialized and the row contains batches.
- This check precedes restoration when cancelling Return Raw Material to Customer.

**Refused when**

- Refuse cancellation on a matching later reservation and identify the row, item and Work Order that must be cancelled first.

**Evidence** [subcontracting_inward_controller.py L1149–1173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1149-L1173) `SubcontractingInwardController.validate_no_later_work_order_reservation`; [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [subcontracting_inward_controller.py L1209–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1214) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`

---

<a id="e-ctl-stock-368"></a>

### E-CTL-STOCK-368 · Find later Work Order reservations

`data-model` · trigger `called-by: SubcontractingInwardController.validate_no_later_work_order_reservation` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Left join reservation tracking children by parent and parent type. Include all submitted reservations. Include cancelled ones only if delivered plus transferred plus consumed is positive and the child delivered quantity is positive. Return Work Order, originating detail and batch.

**Conditions**

- Work Order reservations originate from the selected details and were created strictly after the earliest stock ledger creation for this voucher type and number.

**Edge cases**

- The baseline lookup assumes at least one ledger entry.
- The search is limited by originating detail names and not by an inward order field.

**Evidence** [subcontracting_inward_controller.py L1175–1207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1175-L1207) `SubcontractingInwardController.get_later_work_order_reservations`

---

<a id="e-ctl-stock-369"></a>

### E-CTL-STOCK-369 · Adjust raw material return reservations

`state` · trigger `on_submit (before the stock ledger is posted) and on_cancel (after reposting is requested) of Stock Entry` · applies to Stock Entry, Subcontracting Inward Order · confidence high

On cancellation check later reservations, adjust inward reservations in restore mode and call Work Order restoration with grouped row quantities. Otherwise release unused Work Order reservations before reducing inward reservations. Other purposes skip both. Restoration follows [E-CTL-STOCK-403](/kb/rules/e-ctl-stock-4/#e-ctl-stock-403) and [E-CTL-STOCK-404](/kb/rules/e-ctl-stock-4/#e-ctl-stock-404).

**Conditions**

- The purpose is Return Raw Material to Customer.

**Evidence** [subcontracting_inward_controller.py L1209–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1217) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`; [stock_entry.py L818–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L818-L823) `StockEntry.on_submit`; [stock_entry.py L884–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L884-L884) `StockEntry.on_cancel`

---

<a id="e-ctl-stock-370"></a>

### E-CTL-STOCK-370 · Aggregate inward row demand

`calculation` · trigger `called-by: release_unused_work_order_reservations, adjust_stock_reservation_entries_for_return` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Group every transfer quantity under its inward detail. Start each detail at zero and retain signed values without explicit rounding.

**Conditions**

- Called for the rows of the current entry, both to find a shortage and to restore Work Order reservations.

**Formula**

Detail demand = sum of transfer quantities for that detail.

**Evidence** [subcontracting_inward_controller.py L1219–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1219-L1224) `SubcontractingInwardController.get_inward_row_qty`; [subcontracting_inward_controller.py L1228–1228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1228-L1228) `SubcontractingInwardController.release_unused_work_order_reservations`; [subcontracting_inward_controller.py L1214–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1214-L1214) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`

---

<a id="e-ctl-stock-371"></a>

### E-CTL-STOCK-371 · Release unused Work Order capacity

`calculation` · trigger `called-by:SubcontractingInwardController.release_unused_work_order_reservations` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Sum transfer units per inward detail. For this Subcontracting Inward Order select only submitted reservations where delivered is below reserved. Group by voucher detail and subtract summed deliveries from summed reservations. A missing group contributes zero. Pass only positive demand shortfalls to Work Order release, skipping an empty request. Lower voucher quantity only for Receive from Customer. Work Order allocation follows [E-CTL-STOCK-402](/kb/rules/e-ctl-stock-4/#e-ctl-stock-402) and [E-CTL-STOCK-404](/kb/rules/e-ctl-stock-4/#e-ctl-stock-404).

**Conditions**

- The caller is cancelling Receive from Customer or processing a noncancel Return Raw Material to Customer. Only strictly positive shortfalls trigger a call.

**Edge cases**

- The shortage is computed before this entry reduces the inward order reservations, and is not rounded.

**Formula**

Shortage = sum of transfer quantities − (sum of reserved quantities − sum of delivered quantities) for qualifying reservations by detail.

**Evidence** [subcontracting_inward_controller.py L1226–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1226-L1242) `SubcontractingInwardController.release_unused_work_order_reservations`; [subcontracting_inward_controller.py L1219–1224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1219-L1224) `SubcontractingInwardController.get_inward_row_qty`; [stock_reservation_entry.py L1066–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1085) `get_sre_reserved_qty_details_for_voucher`; [subcontracting_inward_controller.py L1098–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1098-L1101) `SubcontractingInwardController.cancel_stock_reservation_entries_for_inward`; [subcontracting_inward_controller.py L1209–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1217) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-stock-372"></a>

### E-CTL-STOCK-372 · Tracked adjustment order

`data-model` · trigger `called-by:SubcontractingInwardController.adjust_inward_reservations` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Join submitted reservations for the detail to tracking children. Require serial membership when serials exist and batch membership when batches exist, applying both when both exist. Process reservation creation oldest first on release and newest first on restoration. When linked, read all bundle children by parent without status or ordering constraints, collecting distinct populated serials and batches separately. Otherwise split direct serial text at commas and newlines, trim and discard empty tokens and take the single populated direct batch.

**Conditions**

- A row supplies serials or batches.

**Edge cases**

- Reservations are selected by row detail and docstatus only, without a voucher type filter.
- A row without an inward detail is not skipped; its query simply matches on an empty detail.

**Evidence** [subcontracting_inward_controller.py L1244–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1244-L1269) `SubcontractingInwardController.adjust_inward_reservations`; [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-ctl-stock-373"></a>

### E-CTL-STOCK-373 · Adjust serialized reservations

`state` · trigger `called-by:SubcontractingInwardController.adjust_inward_reservations` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Set each matched child's delivered quantity to one on release or zero on restoration. Sum each child's full quantity by parent regardless of previous delivery. Pass negative totals for release and positive totals for restoration to the parent updater. These totals change reserved quantity, leaving parent delivery unchanged, before refreshing status and bin.

**Conditions**

- The row has serials and matching reservation children.

**Edge cases**

- The match does not look at the current delivered quantity, so a serial number held by more than one submitted reservation of the row is marked and subtracted on each of them.

**Evidence** [subcontracting_inward_controller.py L1271–1279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1271-L1279) `SubcontractingInwardController.adjust_inward_reservations`; [subcontracting_inward_controller.py L1298–1299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1298-L1299) `SubcontractingInwardController.adjust_inward_reservations`; [subcontracting_inward_controller.py L1326–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1326-L1331) `SubcontractingInwardController.update_inward_reserved_qty`; [subcontracting_inward_controller.py L1244–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1244-L1269) `SubcontractingInwardController.adjust_inward_reservations`; [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-ctl-stock-374"></a>

### E-CTL-STOCK-374 · Adjust batched reservations

`calculation` · trigger `called-by:SubcontractingInwardController.adjust_inward_reservations` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Join submitted reservations by voucher detail and batch membership, oldest first on release and newest first on restoration. For each child read the absolute quantity of one bundle entry matching parent and batch without explicit ordering or summation. Take the smaller of this quantity less earlier takes for the batch on this item and the child capacity, without flooring or rounding. Release uses undelivered child capacity and increases child delivery, while restoration uses delivered capacity and reduces child delivery. Subtract the total taken per parent from its reserved quantity on release or add it on restoration, leaving parent delivery unchanged. Refresh status and bin even for zero totals under [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431) and [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432).

**Conditions**

- The row has batches but no serials and matching reservation children.
- Process only submitted matches for this detail, using release for receipt cancellation or material return and restoration for cancellation of the material return.

**Edge cases**

- A direct batch without a matching bundle child has no fallback quantity in this branch.
- If the bundle holds more than one entry for a batch, only one of those quantities is used as the amount to move.

**Formula**

Take = min(capacity, absolute bundle batch quantity − already allocated for the batch).

**Evidence** [subcontracting_inward_controller.py L1271–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1271-L1273) `SubcontractingInwardController.adjust_inward_reservations`; [subcontracting_inward_controller.py L1279–1299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1279-L1299) `SubcontractingInwardController.adjust_inward_reservations`; [subcontracting_inward_controller.py L1244–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1244-L1269) `SubcontractingInwardController.adjust_inward_reservations`; [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [subcontracting_inward_controller.py L1326–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1326-L1331) `SubcontractingInwardController.update_inward_reserved_qty`; [subcontracting_inward_controller.py L1098–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1098-L1101) `SubcontractingInwardController.cancel_stock_reservation_entries_for_inward`; [stock_entry.py L865–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L865-L869) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1209–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1217) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-stock-375"></a>

### E-CTL-STOCK-375 · Adjust untracked reservations

`calculation` · trigger `called-by:SubcontractingInwardController.adjust_inward_reservations` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Use reserved less delivered for release, voucher quantity less reserved for restoration. Visit oldest reservations first for either direction. Take at most remaining transfer quantity per reservation, reducing reserved quantity on release and increasing it on restoration. Stop when demand is nonpositive or candidates end without a shortage refusal. Check for exhaustion after applying a take, without an initial positivity test on the transfer. Each adjustment also refreshes status and bin.

**Conditions**

- The item has neither serials nor batches. The reservation is submitted, matches the detail and has positive applicable capacity.

**Edge cases**

- On restoration the capacity is voucher quantity less reserved quantity, so it can include quantity that some other action removed from that reservation, not only what this return released.

**Formula**

Take = min(capacity, remaining transfer quantity).

**Evidence** [subcontracting_inward_controller.py L1244–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1244-L1248) `SubcontractingInwardController.adjust_inward_reservations`; [subcontracting_inward_controller.py L1300–1324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1300-L1324) `SubcontractingInwardController.adjust_inward_reservations`; [subcontracting_inward_controller.py L1326–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1326-L1331) `SubcontractingInwardController.update_inward_reserved_qty`

---

<a id="e-ctl-stock-376"></a>

### E-CTL-STOCK-376 · Persist inward reservation change

`state` · trigger `called-by:SubcontractingInwardController.update_inward_reserved_qty` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Add the signed change to stored reserved quantity without explicitly changing delivered quantity on the parent. Refresh reservation status and then reserved stock in the bin. Reservation status and balance writes follow [E-CTL-STOCK-431](/kb/rules/e-ctl-stock-4/#e-ctl-stock-431) and [E-CTL-STOCK-432](/kb/rules/e-ctl-stock-4/#e-ctl-stock-432).

**Conditions**

- A tracked or untracked adjustment has produced a signed change for one reservation.

**Edge cases**

- A reservation whose reserved quantity falls to zero with no transfer is given status Delivered, because delivered plus consumed is then not below reserved.

**Porting notes**

- The reservation is read and rewritten without a row lock in this function.

**Evidence** [subcontracting_inward_controller.py L1326–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1326-L1331) `SubcontractingInwardController.update_inward_reserved_qty`; [stock_reservation_entry.py L2369–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2369-L2374) `get_status`

---

<a id="e-ctl-stock-377"></a>

### E-CTL-STOCK-377 · Refresh inward status

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_status` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Call the inward order status service with that reference. Without the link no status call occurs. The service loads the referenced document and updates its status under [E-CTL-STOCK-400](/kb/rules/e-ctl-stock-4/#e-ctl-stock-400) and [E-CTL-STOCK-401](/kb/rules/e-ctl-stock-4/#e-ctl-stock-401).

**Conditions**

- An inward order reference exists.

**Evidence** [subcontracting_inward_controller.py L1333–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1333-L1339) `SubcontractingInwardController.update_inward_order_status`; [subcontracting_inward_order.py L651–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L651-L655) `set_subcontracting_inward_order_status`

---

<a id="e-ctl-stock-378"></a>

### E-CTL-STOCK-378 · Requested batch quantity

`calculation` · trigger `called-by: SubcontractingInwardController.validate_returned_batch_qty` · applies to Stock Entry, Subcontracting Inward Order · confidence high

Prefer bundle data when a bundle is linked and take absolute quantity per returned batch. Otherwise assign the row's signed transfer quantity to its direct batch or return an empty map with no batch. The bundle query sums signed child units for populated batches grouped by batch and ordered by index before taking each absolute value. Empty results do not fall back to direct data.

**Conditions**

- A linked bundle takes priority over the direct batch field.

**Formula**

Batch request = absolute sum of signed bundle entry quantities per batch, otherwise direct transfer quantity.

**Evidence** [subcontracting_inward_controller.py L1342–1347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1342-L1347) `get_batch_qty_of_row`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`; [subcontracting_inward_controller.py L469–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L469-L473) `SubcontractingInwardController.validate_returned_batch_qty`

---

<a id="e-ctl-stock-379"></a>

### E-CTL-STOCK-379 · Search finished inward details

`permission` · trigger `client (against_fg field of a Receive from Customer entry); api:erpnext.controllers.subcontracting_inward_controller.get_fg_reference_names` · applies to Subcontracting Inward Order · confidence high

Invalid parent input returns an empty list before permission checks. Search submitted finished details of that parent for the text anywhere in name or item code. Order by row index, apply start and page length and return lists containing name, item code and delivery warehouse. The search field argument does not choose the columns.

**Conditions**

- A sanitized search has a nonempty string parent filter and the caller can read that inward order.

**Refused when**

- Without read permission on the specified order, deny the lookup.

**Evidence** [subcontracting_inward_controller.py L1352–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1352-L1370) `get_fg_reference_names`; [subcontracting_inward_controller.py L1350–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1350-L1352) `<module>`; [stock_entry.js L145–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L145-L153) `<module>`

---

<a id="e-ctl-stock-380"></a>

### E-CTL-STOCK-380 · Direction for other bundle rows

`defaulting` · trigger `called-by:StockController.update_bundle_details` · applies to Stock transactions · confidence high

Start with the row's direction. Stock Entry always uses Outward with a source warehouse and Inward otherwise. Missing directions default to Outward except Inward for Purchase Receipt and Purchase Invoice. Subcontracting Receipt forces Inward for finished receipt items and Outward for other children. Stock Reconciliation forces Inward. A non-Stock Entry return finally forces Inward except Outward for those two purchase types and Subcontracting Receipt Item.

**Conditions**

- The row is outside the packed and supplied paths.

**Evidence** [stock_controller.py L892–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L892-L893) `StockController.update_bundle_details`; [serial_and_batch_bundle.py L2989–3014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2989-L3014) `get_type_of_transaction`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-stock-381"></a>

### E-CTL-STOCK-381 · Inspection reference integrity

`validation` · trigger `called-by:StockController.validate_inspection` · applies to Stock transactions · confidence high

Check the inspection's reference type and name against the current document and then its item code against the row. Absent links and unresolved records cause no reference mismatch here.

**Conditions**

- The inspection path runs for this row and the populated inspection link resolves.

**Refused when**

- A different reference type or name blocks the row and identifies the expected document.
- A different inspection item blocks the row and identifies the expected item.

**Evidence** [stock_controller.py L2089–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2089-L2093) `StockController.validate_inspection`; [quality_inspection.py L741–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L766) `validate_qi_reference`

---

<a id="e-ctl-stock-382"></a>

### E-CTL-STOCK-382 · Ordinary billed percentage

`calculation` · trigger `called-by:StockController.update_billing_percentage` · applies to Stock transactions · confidence high

For child rows matching parent name and type, sum absolute reference amounts. For each use the smaller of absolute billed and absolute reference amounts as contribution. Return zero without a positive denominator. Round the percentage to 6 places then replace values at least 99.999999 with 100. The six-place calculation uses native rounding with ties to even, independent of the system monetary rounding choice.

**Conditions**

- No explicit billing percentage was supplied.

**Formula**

Billed percentage before completion adjustment = round(100 × sum of capped contributions / sum of absolute references, 6).

**Evidence** [stock_controller.py L2056–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2056-L2068) `StockController.update_billing_percentage`; [status_updater.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L753) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`; [status_updater.py L796–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L796-L809) `StatusUpdater._update_percent_field`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-stock-383"></a>

### E-CTL-STOCK-383 · Credit a linked Delivery Note return

`calculation` · trigger `called-by:StockController.update_billing_percentage` · applies to Stock transactions · confidence high

Use supplied settled quantities or fetch them for the original and reread return items. If all amounts are zero replace amounts with quantities and billed values with invoiced quantities. Per row add absolute billed amount and the absolute amount times settled quantity divided by absolute quantity, with zero settlement on zero quantity. Cap each result at absolute amount. Return zero on zero total. The six-place calculation uses native rounding with ties to even, independent of the system monetary rounding choice. Fetch settlements only for a null argument. Read child rows by parent and Delivery Note parent type. Missing credited or settled quantities count as zero. Apply the same completion threshold as the ordinary calculation.

**Conditions**

- The Delivery Note is a return with an original link.

**Formula**

Percentage = round(100 × sum of capped amounts / sum of absolute amounts, 6) with a nonzero denominator.

**Evidence** [stock_controller.py L2050–2055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2050-L2055) `StockController.update_billing_percentage`; [delivery_note.py L1204–1228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1204-L1228) `get_return_billing_percentage`; [stock_controller.py L2056–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2056-L2068) `StockController.update_billing_percentage`; [status_updater.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L753) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`; [status_updater.py L796–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L796-L809) `StatusUpdater._update_percent_field`

---

<a id="e-ctl-stock-384"></a>

### E-CTL-STOCK-384 · Stock reversal and balance refresh

`posting` · trigger `called-by:StockController.make_sl_entries` · applies to Stock transactions · confidence medium

Check closing restrictions, mark closing data stale, validate standard cost dates and on cancellation validate and flag the original voucher. Invalidate the future cache and query future movements. On cancellation negate each supplied movement and, if its new directional rate is falsy, fetch the cancellation rate by item and voucher detail and zero the opposite rate. Skip zero movements except Stock Reconciliation. Create entries with future dimension checking deferred, then for stocked items revalue and update their bins, warning for nonstock items. Check future dimension balances and invalidate the cache again. For each stocked movement get or create the bin and read reserved stock before revaluation. Stock Reconciliation carries forward the previous balance. For cancellation rates use the latest creation for item, type, number and detail with no warehouse or cancellation filter, taking the absolute value change per unit or zero for missing or zero quantity. See [E-CTL-STOCK-426](/kb/rules/e-ctl-stock-4/#e-ctl-stock-426) and [E-CTL-STOCK-427](/kb/rules/e-ctl-stock-4/#e-ctl-stock-427) for date and repost controls. Run the closing checks in [E-CTL-STOCK-435](/kb/rules/e-ctl-stock-4/#e-ctl-stock-435) before the standard cost check. Accumulate created movements for dimension checking under the first created voucher type and number. The stock controller uses the immediate default, removing the pending list and checking each movement after posting.

**Conditions**

- Stock posting receives a nonempty movement list. The first entry determines cancellation for the entire list.

**Steps**

1. Validate the posting and establish cancellation from the first entry.
2. Clear cached future information and look up later movements.
3. Reverse cancellation quantities, resolve missing directional rates and create eligible movements.
4. Revalue and update bins, then check future dimensions and clear the cache.

**Edge cases**

- For a cancelled movement posted by a landed cost voucher the current valuation is not recomputed, while future quantities are still updated.

**Open questions**

- How do the external valuation engines adjust queues during revaluation?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Positive actual movement | Negative actual movement | Stock units with incoming or outgoing rates | Reverse the supplied quantity once in the stock service. |

**Evidence** [stock_controller.py L1838–1845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1845) `StockController.make_sl_entries`; [stock_ledger.py L260–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L260-L335) `make_sl_entries`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L338-L345) `validate_future_dimension_balances`; [stock_ledger.py L348–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L348-L350) `run_pending_dimension_checks`; [stock_ledger.py L365–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L365-L387) `repost_current_voucher`

---

<a id="e-ctl-stock-385"></a>

### E-CTL-STOCK-385 · Reverse stock voucher accounts

`posting` · trigger `on_cancel` · applies to Stock transactions · confidence medium

Lock uncancelled voucher entries, request payment ledger cancellation and validate period, freeze and closing restrictions. With immutable accounting use cancellation day and retain active flags, otherwise flag the originals and reversing entries cancelled. Clone each entry under a new identity and exchange debit and credit separately for base, account and transaction amounts. Write a reversal only if a base or account amount is nonzero. The stock caller uses full cancellation with outstanding updates enabled and no advance adjustment. Use the first entry company and reversal date or first original date for freeze and closing checks, treating any opening row as opening. For mutable ledgers mark active originals by name when all names exist, otherwise by voucher. Replace remarks on each reversal with a cancellation reference. Immutable accounting defaults off.

**Conditions**

- A cancelled voucher has active GL entries.

**Steps**

1. Lock active original entries and choose reversal dating.
2. Request payment cancellation and run accounting period and closing checks.
3. Mark original entries where required, then write eligible opposite legs in all currencies.

**Settings**

- Accounts Settings `enable_immutable_ledger` preserves active entries and uses cancellation day.

**Open questions**

- Which payment rows and closing checks are selected by downstream accounting services?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit accounts | Original debit accounts | Original amounts swapped within each currency | The reversed entries offset the originals. |
| payment | Delegated cancellation | Delegated cancellation | Existing GL batch with outstanding updates requested | Pass the cancellation indicator and reversal date to payment processing. |

**Evidence** [stock_controller.py L376–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L379) `StockController.make_gl_entries`; [general_ledger.py L728–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L775) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L484–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L488) `<module>`

---

<a id="e-ctl-stock-386"></a>

### E-CTL-STOCK-386 · Accounting freeze on reversal

`permission` · trigger `on_cancel` · applies to Stock transactions · confidence high

Use the reversal posting date if set or the first original posting date. Require the configured exception role and exclude Administrator even if assigned that role. Later dates bypass this freeze check.

**Conditions**

- The stock reversal uses the default nonadvance path. The company has a freeze date and the validation date is on or before it.

**Settings**

- Company `accounts_frozen_till_date` sets the inclusive boundary and `role_allowed_for_frozen_entries` grants exceptions.

**Refused when**

- Deny the reversal for Administrator or a user without the required role and identify the frozen date.

**Evidence** [stock_controller.py L376–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L379) `StockController.make_gl_entries`; [general_ledger.py L728–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L735) `make_reverse_gl_entries`; [general_ledger.py L772–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L772-L774) `make_reverse_gl_entries`; [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`

---

<a id="e-ctl-stock-387"></a>

### E-CTL-STOCK-387 · Incoming rate selection for materials

`calculation` · trigger `called-by:SubcontractingController.get_supplied_item_rates` · applies to Subcontracting Receipt · confidence medium

Use the company and date standard rate for Standard Cost. Otherwise try serial bundle, batch bundle, direct serial then direct batch valuation in order, using direct values only without a bundle. Serialized items with individual valuation off bypass both identity paths. If none applies, inspect the previous ledger without a serial filter, using a nonempty queue for FIFO or LIFO or its rate for Moving Average. Only an absent rate triggers the general valuation fallback, and this includes a Standard Cost material with no submitted standard cost in force. Use the item method then company method, or when company is absent use the Stock Settings method or FIFO. Standard Cost selects one submitted cost for item and company effective by posting date or today, latest effective date then creation first. Skip batch valuation when global pooling is enabled unless any bundle batch (direct batch without a bundle) enables individual batch valuation. Identity branches return directly. For nonnegative FIFO or LIFO demand divide total queue value by units, for negative demand use only bins removed for absolute demand, returning zero on zero denominator. For the previous ledger select one uncancelled row at or before the timestamp by descending posting time then creation, applying item and warehouse when populated. An absent previous row yields an empty record. The global switch suppressing batch valuation defaults off. The two bundle paths require the item to be serialized or batch tracked respectively; the direct serial and batch paths do not test those item flags. The previous ledger lookup does not exclude the current voucher.

**Conditions**

- No nonstandard return rate or rejection override was selected.

**Settings**

- Item `use_serial_no_wise_valuation` controls individual valuation. Stock Settings `do_not_use_batchwise_valuation` suppresses batch valuation unless a referenced Batch enables `use_batchwise_valuation`.

**Open questions**

- How do the independent serial, batch and queue valuation engines calculate their returned rates?

**Formula**

Incoming rate = first applicable valuation result, with the general rate used when the nonidentity path has no rate.

**Evidence** [subcontracting_controller.py L134–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L134-L161) `SubcontractingController.get_supplied_item_rates`; [utils.py L415–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L540) `_get_incoming_rate`; [utils.py L543–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L543-L554) `has_batchwise_valued_batch`; [subcontracting_controller.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L190-L207) `SubcontractingController.get_supplied_item_rate_args`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L610–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L610-L621) `_get_fifo_lifo_rate`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [stock_ledger.py L2829–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2847) `get_previous_sle`; [stock_ledger.py L2850–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2940) `get_stock_ledger_entries`; [stock_settings.json L433–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L433-L437) `<module>`

---

<a id="e-ctl-stock-388"></a>

### E-CTL-STOCK-388 · Missing material valuation

`validation` · trigger `called-by:SubcontractingController.get_supplied_item_rates` · applies to Subcontracting Receipt · confidence high

Use the most recent nonnegative rate for this item and warehouse from uncancelled prior movements, ordering by posting time then creation descending and excluding the same voucher when numbered. Where fallback is enabled use the first truthy Item valuation rate, Item standard rate or buying price per stock unit in company currency. A ledger zero is usable. Use at most one ledger result. When posting time is supplied permit equal timestamps without a creation boundary. With creation require earlier posting or strictly earlier creation on a tie. Without company take the warehouse company for the perpetual test. The price fallback reads one buying Item Price by item and passed currency without explicit order and divides its price by the unit conversion factor. Missing price yields zero.

**Conditions**

- The incoming rate service needs a fallback and calls general valuation without batch parameters.

**Settings**

- Perpetual inventory enables missing-rate refusal when zero valuation is forbidden.

**Refused when**

- If unresolved, zero is disallowed, missing rate errors are enabled and perpetual inventory applies, reject with the item, voucher and options to provide a rate or permit zero.

**Edge cases**

- The supplied material request passes neither `allow_zero_valuation` nor a creation time, so zero valuation is not allowed by the request and ledger rows with the same timestamp qualify.
- The general valuation also applies to a Standard Cost material that has no submitted standard cost in force.

**Evidence** [subcontracting_controller.py L158–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L158-L161) `SubcontractingController.get_supplied_item_rates`; [subcontracting_controller.py L190–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L190-L207) `SubcontractingController.get_supplied_item_rate_args`; [utils.py L524–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L524-L540) `_get_incoming_rate`; [stock_ledger.py L3115–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3115-L3190) `get_valuation_rate`; [utils.py L415–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L416) `_get_incoming_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`; [stock_ledger.py L3065–3069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3065-L3069) `get_valuation_rate`; [stock_ledger.py L3193–3206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3193-L3206) `get_buying_price_per_stock_uom`; [subcontracting_controller.py L192–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L192-L206) `SubcontractingController.get_supplied_item_rate_args`

---

<a id="e-ctl-stock-389"></a>

### E-CTL-STOCK-389 · Accepted return cost source

`defaulting` · trigger `called-by:SubcontractingController.update_stock_ledger` · applies to Subcontracting Receipt · confidence high

Read the incoming rate from a matching original Stock Ledger Entry by type, original receipt and item. Include the referenced original receipt detail when supplied and in that case select the original accepted warehouse unless the row is flagged to return rejected stock and its populated warehouse matches the original rejected warehouse. Use the numeric result without a separate sales fallback. If the original receipt is unspecified, use the cached return reference. Read one value without explicit ordering or cancellation filter. Missing values become zero.

**Conditions**

- A Subcontracting Receipt return has a nonzero accepted movement. The item is either unserialized or has individual serial valuation enabled.

**Settings**

- Item `has_serial_no` together with a false `use_serial_no_wise_valuation` suppresses the outgoing override.

**Evidence** [subcontracting_controller.py L1794–1801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1794-L1801) `SubcontractingController.update_stock_ledger`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [sales_and_purchase_return.py L1208–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1208-L1235) `get_rate_for_return`; [sales_and_purchase_return.py L1262–1265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1262-L1265) `get_rate_for_return`; [sales_and_purchase_return.py L1292–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1292-L1292) `get_rate_for_return`; [sales_and_purchase_return.py L1295–1299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1295-L1299) `get_rate_for_returned_packed_item`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [sales_and_purchase_return.py L1378–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1378-L1430) `get_filters`; [sales_and_purchase_return.py L1433–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1433-L1441) `get_subcontracting_return_warehouse`; [data.py L1147–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1147-L1163) `flt`

---

<a id="e-ctl-stock-390"></a>

### E-CTL-STOCK-390 · Subcontract order status priority

`state` · trigger `called-by:SubcontractingController.set_subcontracting_order_status` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

When leaving Closed check the Purchase Order. For submitted orders choose Open first from Draft, then Completed for receipt percentage at least 100, Partially Received for a positive percentage below 100, otherwise evaluate transfer progress. Cancelled documents select Cancelled. Persist changed statuses, release reservations for Closed and update requested quantities. With bin updating enabled also refresh ordered, reserved and Work Order subcontracted quantities. An order uses default bin and modification updates. A receipt uses distinct already collected links without invoking the collector, forwards its bin choice (default on, but the receipt submit and cancel handlers pass it off) and requests Closed for a return against an already closed order. Even an omitted status differs from Closed for the Purchase Order guard. A Closed result releases unused reservations even without a status change. Select readable submitted reservations for the order with delivered plus transferred plus consumed below reserved, oldest first. If transferred or consumed is nonzero set reserved to delivered plus transferred plus consumed, reduce excess tracking child quantities to delivery and refresh status, voucher, originating release and bin. Cancel remaining matches without notification.

**Conditions**

- An order status refresh is requested. An explicit status overrides automatic selection.
- A closed order checks its Purchase Order whenever the requested status differs, including no request. Work Order updates use distinct Work Orders of linked Job Cards and require bin updates.

**Refused when**

- A Closed or On Hold Purchase Order blocks a refresh away from Closed and is identified with its status.
- Releasing reservations that have neither transfers nor consumption requires write permission on the Subcontracting Order.

**Evidence** [subcontracting_controller.py L1853–1864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1853-L1864) `SubcontractingController.set_subcontracting_order_status`; [subcontracting_order.py L423–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L423-L450) `SubcontractingOrder.update_status`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [subcontracting_order.py L625–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L625-L636) `SubcontractingOrder.release_stock_reservations`; [subcontracting_order.py L638–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L638-L653) `SubcontractingOrder.release_unused_reserved_qty`; [stock_reservation_entry.py L2284–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2284-L2295) `get_stock_reservation_entries_for_voucher`; [stock_reservation_entry.py L2298–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2298-L2334) `_get_stock_reservation_entries_for_voucher`; [subcontracting_order.py L347–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L347-L355) `SubcontractingOrder.update_subcontracted_qty_in_work_orders`; [subcontracting_order.py L656–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L656-L658) `SubcontractingOrder.cancel_stock_reservation_entries`; [subcontracting_receipt.py L294–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L294-L294) `SubcontractingReceipt.on_submit`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-stock-391"></a>

### E-CTL-STOCK-391 · Material transfer progress

`state` · trigger `called-by:SubcontractingController.set_subcontracting_order_status` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

Sum requirements and total supply by material across the order. If no supplied total is nonzero use Open. Otherwise use Partial Material Transferred if any supplied total is below requirement after rounding both at supplied quantity precision. Use Material Transferred when all meet requirements.

**Conditions**

- A submitted order is past Draft with no positive receipt percentage and automatic status selection applies.

**Evidence** [subcontracting_controller.py L1853–1864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1853-L1864) `SubcontractingController.set_subcontracting_order_status`; [subcontracting_order.py L427–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L427-L436) `SubcontractingOrder.update_status`; [subcontracting_order.py L452–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L452-L467) `SubcontractingOrder.get_transfer_status`

---

<a id="e-ctl-stock-392"></a>

### E-CTL-STOCK-392 · Subcontracting Receipt validation order

`automation` · trigger `validate` · applies to Subcontracting Receipt · confidence high

Validation of a Subcontracting Receipt first resets the supplied items and validates the posting time. A receipt that is not a return then runs inspection, shared Purchase Order terms, additional cost currency and repeated order cost checks. A future posting date is refused. The shared subcontracting validation runs next, then the integer unit check on the accepted, received and rejected quantities of primary rows only, then default values. A new document being saved or submitted outside tests then regenerates its secondary rows with recalculated rates and repeats the accounting defaults and item checks. Previous documents, return rules and the return supplier warehouse are checked, and on submission also returned raw materials, secondary items, accepted warehouse and rejected warehouse. Finally the header warehouses are reset from the rows, current stock is read, supplied item expense account, cost center and inventory dimensions are set, and mandatory inventory dimensions and putaway capacity are checked.

**Conditions**

- The validating document is Subcontracting Receipt.

**Steps**

1. Reset supplied items and validate the posting time.
2. For non-returns run the four extra checks, then refuse a future posting date.
3. Run shared validation, the integer unit check and default filling.
4. Regenerate secondary rows on a new save or submit.
5. Run previous-document and return checks, then the submission-only checks.
6. Refresh defaults, current stock and supplied item fields, then check dimensions and putaway.

**Refused when**

- A posting date later than today blocks receipt validation.

**Evidence** [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [subcontracting_controller.py L336–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L336-L346) `SubcontractingController.validate_returned_raw_materials`; [subcontracting_controller.py L538–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L538-L543) `SubcontractingController.validate_rejected_warehouse`; [subcontracting_receipt.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L184-L192) `SubcontractingReceipt.validate`; [subcontracting_receipt.py L197–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L197-L214) `SubcontractingReceipt.validate`; [subcontracting_receipt.py L220–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L220-L239) `SubcontractingReceipt.validate`; [subcontracting_receipt.py L194–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L194-L196) `SubcontractingReceipt.validate`; [subcontracting_receipt.py L216–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L216-L219) `SubcontractingReceipt.validate`; [subcontracting_receipt.py L185–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L185-L192) `SubcontractingReceipt.validate`; [subcontracting_receipt.py L220–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L220-L239) `SubcontractingReceipt.validate`

---

<a id="e-ctl-stock-393"></a>

### E-CTL-STOCK-393 · Receipt posting sequence

`automation` · trigger `on_submit` · applies to Subcontracting Receipt · confidence high

Submitting a Subcontracting Receipt runs these actions in order: refuse closed or on hold orders; check bill required quantities; update previous documents; refresh order status without bin updates; create return bundles, then bundles from direct serial and batch fields for items and supplied items; check returned serial and batch identities; apply stock reservations; post stock; recompute consumed quantities on the orders; check consumed batches; post accounting; request future reposting; update status; create a purchase receipt if configured; update Job Cards and production plan quantities. The consumed batch check reloads stored bundle links of supplied rows, does not test expiry, and looks only at rows with positive consumption on documents that are not returns.

**Conditions**

- The Subcontracting Receipt is being submitted.

**Steps**

1. Check orders and requirements, update previous documents and order status.
2. Create bundles, validate returned identities and apply reservations.
3. Post stock, refresh order consumption, check batches, post accounting and repost.
4. Update status, create the purchase receipt when enabled and update manufacturing records.

**Settings**

- Buying Settings `auto_create_purchase_receipt` requests a saved purchase receipt and notification.

**Evidence** [subcontracting_controller.py L1737–1746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1737-L1746) `SubcontractingController.update_ordered_and_reserved_qty`; [subcontracting_controller.py L1779–1786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1779-L1786) `SubcontractingController.update_stock_ledger`; [subcontracting_controller.py L1724–1735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1724-L1735) `SubcontractingController.set_consumed_qty_in_subcontract_order`; [subcontracting_receipt.py L289–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L289-L311) `SubcontractingReceipt.on_submit`; [subcontracting_receipt.py L313–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L313-L327) `SubcontractingReceipt.validate_consumed_batches`; [subcontracting_receipt.py L1814–1816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1814-L1816) `SubcontractingReceipt.auto_create_purchase_receipt`; [stock_controller.py L470–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L470-L492) `StockController.validate_outward_bundle_batches`; [buying_settings.json L208–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L208-L212) `<module>`

---

<a id="e-ctl-stock-394"></a>

### E-CTL-STOCK-394 · Receipt reversal sequence

`automation` · trigger `on_cancel` · applies to Subcontracting Receipt · confidence high

Cancelling a Subcontracting Receipt first exempts links from GL Entry, Stock Ledger Entry, Repost Item Valuation, Serial and Batch Bundle and Quality Inspection, then runs in order: refuse closed or on hold orders; update previous documents; recompute consumed quantities on the orders; refresh order status without bin updates; reverse the stock ledger; rebuild reservations; reverse accounting; request future reposting; update status; unlink batch and bundle data; update Job Cards and production plan quantities. The unlinking step clears the batch number and bundle link of item and supplied rows and marks those bundles and their entries cancelled. A return leaves a Closed order closed when its status is refreshed.

**Conditions**

- Subcontracting Receipt is being cancelled.

**Steps**

1. Exempt links, check orders and update previous documents, consumption and order status.
2. Reverse stock, reservations and accounting and request reposting.
3. Refresh status, unlink tracking data and update manufacturing records.

**Porting notes**

- The order status step names the order collection routine without calling it, so it depends on the order list filled earlier in the same request (on cancel, by the consumption refresh).

**Evidence** [subcontracting_controller.py L1724–1735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1724-L1735) `SubcontractingController.set_consumed_qty_in_subcontract_order`; [subcontracting_controller.py L1853–1864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1853-L1864) `SubcontractingController.set_subcontracting_order_status`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [subcontracting_receipt.py L334–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L334-L354) `SubcontractingReceipt.on_cancel`; [stock_controller.py L1362–1383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1362-L1383) `StockController.delete_auto_created_batches`

---

<a id="e-ctl-stock-395"></a>

### E-CTL-STOCK-395 · Receipt inventory and service split

`posting` · trigger `called-by:SubcontractingReceipt.get_gl_entries` · applies to Subcontracting Receipt · confidence high

Look up one uncancelled movement by receipt type, number, detail and warehouse without explicit ordering. Append the signed inventory debit against item expense, then the residual credit to item expense, then the service credit to service expense or item expense, both against inventory. For accepted linked returns find the original detail among all items of the referenced Subcontracting Receipt by parent and parent type. With a match and nonzero original accepted units use current accepted quantity times the original received to accepted ratio. Otherwise use accepted plus rejected plus loss. Round the unit service cost times that basis at item amount precision and subtract it from stock change without further rounding for the residual. Use item cost center and dimensions, item project or header fallback and receipt or standard stock remarks. The append helper ignores currency arguments and the builder derives actual currencies and amounts under [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423). Apply the warehouse resolution and failure conditions in [E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014) when using warehouse accounts. Company item mode uses the item inventory mapping instead.

**Conditions**

- Perpetual inventory is enabled and a receipt item has nonzero rate and accepted quantity and a resolved inventory account.

**Refused when**

- When resolution is enabled and fails for a non-group warehouse with company, require a warehouse or company inventory account.
- If the map has no usable record, require an inventory default on the item, group or brand.

**Edge cases**

- After these legs the builder adds the landed cost entries and processes the whole map with the reposting flag.
- When no active stock movement is found, the inventory debit has no amount and the residual credit is minus the service cost.

**Formula**

Service cost = round(service cost per unit × selected quantity, item amount precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Accepted inventory | Residual item expense followed by service expense or item expense | Signed stock value difference split by service cost, with no account currency amounts passed | Voucher reversal under E-CTL-STOCK-385. |

**Evidence** [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`; [subcontracting_receipt.py L1544–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1544-L1554) `SubcontractingReceipt.get_gl_entries`; [subcontracting_receipt.py L1573–1639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1573-L1639) `SubcontractingReceipt.make_item_gl_entries`; [subcontracting_receipt.py L1360–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1360-L1380) `SubcontractingReceipt.get_received_qty_ratios_for_return`; [accounts_controller.py L1717–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1766) `AccountsController.get_gl_dict`; [subcontracting_receipt.py L1556–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1556-L1559) `SubcontractingReceipt.make_item_gl_entries`; [subcontracting_controller.py L517–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L517-L536) `SubcontractingController.get_rejected_return_rows`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`; [stock_controller.py L327–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L335) `StockController.get_inventory_account_dict`; [stock_controller.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L351-L368) `StockController.get_inventory_account_dict`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`; [stock_controller.py L327–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L349) `StockController.get_inventory_account_dict`; [company.json L1014–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1014-L1018) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-stock-396"></a>

### E-CTL-STOCK-396 · Receipt value difference

`posting` · trigger `called-by:SubcontractingReceipt.get_gl_entries` · applies to Subcontracting Receipt · confidence high

When inventory resolves, compare item amount with one active stock value change for the receipt detail and warehouse. For a nonzero difference rounded at item amount precision, read the company stock adjustment account with validation suppressed. Debit adjustment and credit item expense for the signed difference using reciprocal counteraccounts, item cost center and item dimensions. Otherwise omit the loss pair. If resolution returns no account, independently collect the ordinary warehouse whenever it or the rejected warehouse is absent from the list and warn after processing costs. The builder falls back from empty item project to header project and derives currencies under [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423) because the append helper ignores the currency argument. Apply the warehouse resolution and failure conditions in [E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014) when using warehouse accounts.

**Conditions**

- Perpetual inventory is active with nonzero accepted rate and quantity. Loss requires an account and a nonzero rounded difference. Warning collection requires an unresolved account.

**Settings**

- Company `stock_adjustment_account` receives the loss.

**Refused when**

- A missing item-wise mapping stops processing and requires an inventory default.
- When resolution is enabled and fails for a non-group warehouse with company, require a warehouse or company inventory account.

**Edge cases**

- The stock adjustment account is not required when read, so an unset account is not refused at that point.
- With a resolved inventory account but no active stock movement, the difference subtracts an empty value from the item amount and fails.

**Formula**

Loss = round(item amount − stock value change, item amount precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock adjustment | Item expense | Signed rounded difference in base amounts | Voucher reversal under E-CTL-STOCK-385. |

**Evidence** [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [subcontracting_receipt.py L1544–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1544-L1554) `SubcontractingReceipt.get_gl_entries`; [subcontracting_receipt.py L1574–1589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1574-L1589) `SubcontractingReceipt.make_item_gl_entries`; [subcontracting_receipt.py L1641–1675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1641-L1675) `SubcontractingReceipt.make_item_gl_entries`; [subcontracting_receipt.py L1712–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1712-L1717) `SubcontractingReceipt.make_item_gl_entries`; [accounts_controller.py L1717–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1766) `AccountsController.get_gl_dict`; [accounts_controller.py L2779–2782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2779-L2782) `AccountsController.get_company_default`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`; [stock_controller.py L327–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L349) `StockController.get_inventory_account_dict`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [company.json L1014–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1014-L1018) `<module>`; [stock_controller.py L327–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L335) `StockController.get_inventory_account_dict`; [stock_controller.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L351-L368) `StockController.get_inventory_account_dict`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-stock-397"></a>

### E-CTL-STOCK-397 · Supplier material accounting

`posting` · trigger `called-by:SubcontractingReceipt.get_gl_entries` · applies to Subcontracting Receipt · confidence high

Group supplied rows by finished reference. Process each nonzero signed amount even without accepted output. Credit raw material inventory in company item mode, otherwise supplier warehouse inventory. Debit material expense falling back to finished expense, with reciprocal counteraccounts. Both legs use material then finished cost center, finished project with header fallback and finished item dimensions. No account amounts are passed and the currency argument is ignored. The builder derives account currency and balances under [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423) before landed costs and map processing. Apply the warehouse resolution and failure conditions in [E-CTL-STOCK-014](/kb/rules/e-ctl-stock-1/#e-ctl-stock-014) when using warehouse accounts.

**Conditions**

- Perpetual inventory applies and a supplied row for this finished detail has nonzero amount.

**Refused when**

- An absent raw material account mapping in item mode requires an inventory default and stops processing.
- When resolution is enabled and fails for a non-group warehouse with company, require a warehouse or company inventory account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Material or finished expense | Raw material inventory in item mode or supplier warehouse inventory otherwise | Signed supplied amount | Voucher reversal under E-CTL-STOCK-385. |

**Evidence** [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [subcontracting_receipt.py L1544–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1544-L1554) `SubcontractingReceipt.get_gl_entries`; [subcontracting_receipt.py L1560–1571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1560-L1571) `SubcontractingReceipt.make_item_gl_entries`; [subcontracting_receipt.py L1677–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1677-L1679) `SubcontractingReceipt.make_item_gl_entries`; [subcontracting_receipt.py L1719–1753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1719-L1753) `SubcontractingReceipt._make_supplied_items_gl_entries`; [accounts_controller.py L1717–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1766) `AccountsController.get_gl_dict`; [stock_controller.py L327–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L349) `StockController.get_inventory_account_dict`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [company.json L1014–1018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1014-L1018) `<module>`; [stock_controller.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L351-L368) `StockController.get_inventory_account_dict`; [subcontracting_receipt.py L1573–1578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1573-L1578) `SubcontractingReceipt.make_item_gl_entries`; [stock_controller.py L327–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L335) `StockController.get_inventory_account_dict`; [stock_controller.py L351–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L351-L368) `StockController.get_inventory_account_dict`; [__init__.py L67–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L104) `get_warehouse_account`; [__init__.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L107-L108) `get_company_default_inventory_account`; [__init__.py L111–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L111-L114) `get_company_stock_accounts`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-stock-398"></a>

### E-CTL-STOCK-398 · Receipt extra cost accounting

`posting` · trigger `called-by:SubcontractingReceipt.get_gl_entries` · applies to Subcontracting Receipt · confidence high

Debit item expense for received quantity times additional cost per unit. Credit each additional cost account with the base amount if it is truthy or the account currency differs from the company currency, otherwise the row amount. Both sides use the header cost center or the company default, with no counteraccount, item, project or account currency amounts passed. The builder starts with the header project and resolves account currency and balances under [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423). Remarks are the receipt remarks or the stock accounting default. No explicit rounding applies to the debit.

**Conditions**

- Perpetual inventory applies. Per-unit debit requires a nonzero extra cost while credits iterate all cost rows.

**Edge cases**

- For a foreign currency cost account the builder derives the account amount from the base amount and the conversion rate, not from the row amount.

**Formula**

Debit = received quantity × additional cost per unit.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item expense | Additional cost account | Base values with same-currency amount fallback | Voucher reversal under E-CTL-STOCK-385. |

**Evidence** [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [subcontracting_receipt.py L1544–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1544-L1554) `SubcontractingReceipt.get_gl_entries`; [subcontracting_receipt.py L1681–1710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1681-L1710) `SubcontractingReceipt.make_item_gl_entries`; [accounts_controller.py L1717–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1766) `AccountsController.get_gl_dict`; [subcontracting_receipt.py L1556–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1556-L1559) `SubcontractingReceipt.make_item_gl_entries`

---

<a id="e-ctl-stock-399"></a>

### E-CTL-STOCK-399 · Receipt landed cost reclassification

`posting` · trigger `called-by:SubcontractingReceipt.get_gl_entries` · applies to Subcontracting Receipt · confidence high

Credit allocation expense and enter negative credit on item expense against inventory. Use allocated base when nonzero or the allocation account currency differs from company currency, otherwise allocated amount. Supply the allocated amount as account credit and debit respectively. On the allocation side use dimension cost center and project with item fallback and populated custom dimensions. On the offset use item dimensions. The append helper ignores the currency argument and passes only populated project and nonzero account amounts. The builder starts with header project and resolves account currency and balances under [E-CTL-STOCK-423](/kb/rules/e-ctl-stock-4/#e-ctl-stock-423). Resolve inventory before checking individual allocation amounts. Both entries point against inventory. Absence of grouped landed costs exits immediately.

**Conditions**

- Perpetual inventory applies, a receipt item has landed cost and matching allocations, and at least one allocated amount is nonzero.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Item expense by negative credit | Landed cost expense | Selected base value with allocated account currency amounts | Voucher reversal under E-CTL-STOCK-385. |

**Evidence** [stock_controller.py L2473–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2473-L2518) `StockController.add_gl_entry`; [stock_controller.py L1673–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1673-L1704) `StockController.get_item_account_wise_lcv_entries`; [subcontracting_receipt.py L1544–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1544-L1554) `SubcontractingReceipt.get_gl_entries`; [subcontracting_receipt.py L1755–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1755-L1812) `SubcontractingReceipt.make_item_gl_entries_for_lcv`; [landed_cost_voucher.py L773–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L773-L778) `get_custom_dimension_overrides`; [accounts_controller.py L1717–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1717-L1766) `AccountsController.get_gl_dict`

---

<a id="e-ctl-stock-400"></a>

### E-CTL-STOCK-400 · Measure inward progress

`calculation` · trigger `called-by:SubcontractingInwardController.update_inward_order_status` · applies to Subcontracting Inward Order · confidence high

For customer-provided rows only sum requirement, received, returned and the sum of per-row lesser of received and required. Across finished rows sum ordered, produced, process loss, delivered and returned. Store each percentage rounded to 2 decimals. Use zero when receipt, production or delivery denominators for returns or loss are zero. Requirement and order denominators have no zero guard. Write all six percentages separately with modification updates enabled by default before choosing a new status.

**Conditions**

- A linked inward order is being refreshed.

**Refused when**

- A Closed or On Hold Sales Order blocks leaving Closed before the percentage refresh.

**Formula**

Each percentage is 100 times its ratio. Ratios are usable / required, material returned / received, produced / ordered, process loss / produced, delivered / ordered and finished returns / delivered.

**Evidence** [subcontracting_inward_controller.py L1333–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1333-L1339) `SubcontractingInwardController.update_inward_order_status`; [subcontracting_inward_order.py L651–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L651-L655) `set_subcontracting_inward_order_status`; [subcontracting_inward_order.py L102–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L102-L130) `SubcontractingInwardOrder.update_status`; [subcontracting_inward_order.py L98–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L98-L101) `SubcontractingInwardOrder.update_status`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`

---

<a id="e-ctl-stock-401"></a>

### E-CTL-STOCK-401 · Inward progress state

`state` · trigger `called-by:SubcontractingInwardController.update_inward_order_status` · applies to Subcontracting Inward Order · confidence high

Check the Sales Order before leaving Closed. On submitted status use the first matching outcome. A Draft becomes Open, then returned percentage at least 100 gives Returned, delivered at least 100 gives Delivered and produced at least 100 gives Produced. Otherwise any customer quantity received gives Ongoing and none gives Open. Cancelled status gives Cancelled. Write only a changed status.

**Conditions**

- The linked order is refreshed with no explicit status.

**Refused when**

- A Closed or On Hold Sales Order prevents moving away from Closed and the error identifies that order and its status.

**Edge cases**

- An order that is currently Closed is given the automatically computed status, which reopens it, when its Sales Order is neither Closed nor On Hold; stock entries are refused against a Closed inward order before they reach this step.

**Evidence** [subcontracting_inward_controller.py L1333–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1333-L1339) `SubcontractingInwardController.update_inward_order_status`; [subcontracting_inward_order.py L651–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L651-L655) `set_subcontracting_inward_order_status`; [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [subcontracting_inward_order.py L98–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L98-L106) `SubcontractingInwardOrder.update_status`; [subcontracting_inward_order.py L132–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L132-L150) `SubcontractingInwardOrder.update_status`; [stock_entry.py L3256–3262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3256-L3262) `StockEntry.validate_closed_subcontracting_order`

---

<a id="e-ctl-stock-402"></a>

### E-CTL-STOCK-402 · Release Work Order shares

`calculation` · trigger `called-by:SubcontractingInwardController.release_unused_work_order_reservations` · applies to Subcontracting Inward Order · confidence high

Lock joined reservations newest first. Usage is delivered plus transferred plus consumed. For each Work Order line calculate unused as reserved total less the greater of required and total used. Round the minimum of reservation unused balance, line unused and inward shortage to reserved precision. Skip nonpositive amounts and deduct actual releases from both line surplus and shortage.

**Conditions**

- The inward detail has a shortage and submitted quantity-based Work Order reservations from this order and detail.

**Edge cases**

- The Work Order line need and total are computed only from the reservations selected for the short inward rows; reservations kept by serial or batch are never released or restored here.

**Formula**

Release = round(min(reserved − used, line unused, shortage), reserved precision).

**Evidence** [subcontracting_inward_controller.py L1226–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1226-L1242) `SubcontractingInwardController.release_unused_work_order_reservations`; [work_order.py L4687–4714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4687-L4714) `get_inward_reservations`; [work_order.py L4628–4649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4628-L4649) `release_unused_inward_reservations`; [work_order.py L4673–4684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4673-L4684) `get_unused_inward_qty`

---

<a id="e-ctl-stock-403"></a>

### E-CTL-STOCK-403 · Restore Work Order shares

`calculation` · trigger `called-by:SubcontractingInwardController.adjust_stock_reservation_entries_for_return` · applies to Subcontracting Inward Order · confidence high

After restoring inward reservations obtain free quantity by inward detail. Lock submitted quantity-based Work Order reservations originating there newest first. Round the minimum of voucher less reserved quantity, free quantity and remaining return at reserved precision. Apply positive results as negative releases and reduce both available pools. Free quantity sums reserved less delivered by detail for submitted reservations of the inward order where delivered is below reserved. Missing details contribute zero.

**Conditions**

- A customer material return is being cancelled and the later reservation check passed.

**Formula**

Restoration = round(min(voucher quantity − reserved, free, remaining return), reserved precision).

**Evidence** [subcontracting_inward_controller.py L1209–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1214) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`; [work_order.py L4687–4714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4687-L4714) `get_inward_reservations`; [work_order.py L4652–4670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4652-L4670) `restore_inward_reservations`; [stock_reservation_entry.py L1066–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1085) `get_sre_reserved_qty_details_for_voucher`

---

<a id="e-ctl-stock-404"></a>

### E-CTL-STOCK-404 · Write adjusted Work Order reservation

`state` · trigger `called-by:SubcontractingInwardController.adjust_stock_reservation_entries_for_return` · applies to Subcontracting Inward Order · confidence high

Reload under lock. Set reserved quantity to the greater of old reserved less signed release and total delivered, transferred and consumed, rounded at reserved precision. When lowering voucher quantity also subtract actual release at voucher precision. Preserve modified timestamps for both writes. Refresh status, voucher quantity, delivery on originating reservations and bin reservation in order.

**Conditions**

- A release or restoration is applied to a Work Order reservation.

**Edge cases**

- The voucher quantity refresh writes the open reserved total of the Work Order item (reserved less delivered, transferred and consumed over submitted reservations) to its `stock_reserved_qty`.

**Formula**

Actual release = prior reserved − updated reserved.

**Evidence** [subcontracting_inward_controller.py L1209–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1209-L1217) `SubcontractingInwardController.adjust_stock_reservation_entries_for_return`; [subcontracting_inward_controller.py L1226–1242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1226-L1242) `SubcontractingInwardController.release_unused_work_order_reservations`; [work_order.py L4717–4734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4717-L4734) `release_inward_reservation`; [stock_reservation_entry.py L590–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L590-L630) `StockReservationEntry.update_reserved_qty_in_voucher`

---

<a id="e-ctl-stock-405"></a>

### E-CTL-STOCK-405 · Stock Entry inward lifecycle

`automation` · trigger `called-by:StockEntry.validate, StockEntry.on_submit, StockEntry.on_cancel` · applies to Stock Entry · confidence high

Validate inward activity after ordinary stock checks. On submit adjust return and usage reservations before posting stock, check future batches afterward and run inward submission after accounting and repost processing. On cancellation release customer receipt reservations before stock reversal, then reverse accounting and request repost before return and usage adjustments, tracking cleanup and inward cancellation.

**Conditions**

- Stock Entry invokes the inward controller through its validation, submission and cancellation handlers.

**Steps**

1. Validate the inward transaction during Stock Entry validation.
2. On submission apply reservations before stock and finish inward updates after accounting.
3. On cancellation release receipt reservations before stock and restore return usage after accounting.

**Evidence** [subcontracting_inward_controller.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L20-L27) `SubcontractingInwardController.validate_subcontracting_inward`; [subcontracting_inward_controller.py L29–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L29-L34) `SubcontractingInwardController.on_submit_subcontracting_inward`; [subcontracting_inward_controller.py L36–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L36-L44) `SubcontractingInwardController.on_cancel_subcontracting_inward`; [stock_entry.py L440–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L440-L461) `StockEntry.validate`; [stock_entry.py L813–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L846) `StockEntry.on_submit`; [stock_entry.py L852–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L852-L896) `StockEntry.on_cancel`; [subcontracting_inward_controller.py L1098–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1098-L1101) `SubcontractingInwardController.cancel_stock_reservation_entries_for_inward`

---

<a id="e-ctl-stock-406"></a>

### E-CTL-STOCK-406 · Return bundle history

`data-model` · trigger `called-by:StockController.make_bundle_for_sales_purchase_return` · applies to Stock transactions · confidence high

Find submitted source rows with populated ordinary or rejected links as requested. For Packed Item first extend parent detail references with submitted Delivery Note and Sales Invoice rows returning against those references, then use the resulting packed bundle list directly. For other types, only when source bundles exist, include submitted rows referring back to the selected originals. In rejected mode skip rows with neither link and take the rejected link unless the row flags an ordinary draw from rejected stock. Only Purchase Receipt Item requests that flag in this query.

**Conditions**

- The controller collected original row references for ordinary or rejected stock.

**Refused when**

- When the resulting availability map is empty, refuse because there are no tracked identities available to return.

**Evidence** [stock_controller.py L686–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L686-L697) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L739–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L739-L750) `StockController.make_bundle_for_non_rejected_qty`; [sales_and_purchase_return.py L1563–1568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1563-L1568) `available_serial_batch_for_return`; [sales_and_purchase_return.py L1571–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1571-L1577) `get_available_serial_batches`; [sales_and_purchase_return.py L1649–1713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1649-L1713) `get_serial_and_batch_bundle`; [sales_and_purchase_return.py L1716–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1716-L1729) `get_filters_for_packed_item`

---

<a id="e-ctl-stock-407"></a>

### E-CTL-STOCK-407 · Match historical bundle movements

`data-model` · trigger `called-by:StockController.make_bundle_for_sales_purchase_return` · applies to Stock transactions · confidence high

Read in bundle creation then child index order. Use voucher detail as key except on return vouchers, which resolve the source field from that detail. For packed goods with an unresolved key try parent detail and item, then packed row name. Resolve that parent through the Delivery Note or Sales Invoice original detail where applicable. Pair the resolved key with the component item for packed goods. Only a null packed key triggers either packed lookup and the subsequent sales parent resolution. A nonnull key is paired directly with the component.

**Conditions**

- Submitted tracking entries belong to the selected bundles.

**Evidence** [stock_controller.py L695–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L695-L697) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L750–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L750-L750) `StockController.make_bundle_for_non_rejected_qty`; [sales_and_purchase_return.py L1580–1621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1580-L1621) `get_serial_batches_based_on_bundle`

---

<a id="e-ctl-stock-408"></a>

### E-CTL-STOCK-408 · Return pool balances

`calculation` · trigger `called-by:StockController.make_bundle_for_sales_purchase_return` · applies to Stock transactions · confidence medium

Invert signed quantities only for Sales Invoice and Delivery Note. Add the resulting amount to total and to the serial balance when present, otherwise to the batch balance when present. Record the latest encountered incoming rate per identity. Missing serial and batch still contribute to the total. The sign is chosen by the voucher type of the historical bundle, not of the return.

**Conditions**

- Each tracking movement has been grouped under its return reference.

**Edge cases**

- Balances from bundles of POS Invoice vouchers are not inverted, so their outward quantities stay negative and batch picking ([E-CTL-STOCK-410](/kb/rules/e-ctl-stock-4/#e-ctl-stock-410)) would skip them for a customer that is not internal.

**Open questions**

- Whether batch returns against a POS Invoice rely on another path to obtain positive balances was not established.

**Formula**

Balance = sum of signed entry quantities multiplied by −1 for Sales Invoice and Delivery Note or 1 otherwise.

**Evidence** [stock_controller.py L695–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L695-L697) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L750–750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L750-L750) `StockController.make_bundle_for_non_rejected_qty`; [sales_and_purchase_return.py L1623–1646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1623-L1646) `get_serial_batches_based_on_bundle`

---

<a id="e-ctl-stock-409"></a>

### E-CTL-STOCK-409 · Pick return serials

`defaulting` · trigger `called-by:StockController.make_bundle_for_sales_purchase_return` · applies to Stock transactions · confidence high

Carry both valuation maps. Use absolute requested units, converting rejected quantity to stock units at stock quantity precision. Keep serials with nonzero balances. For Purchase Invoice, Purchase Receipt and Subcontracting Receipt restrict to serials currently in that warehouse. If more remain than requested, take the integer-length prefix before sorting it. Otherwise keep the available sequence. Batch picking is bypassed even if serial filtering leaves none.

**Conditions**

- The availability map contains serials. Use selected warehouse and quantity fields or ordinary warehouse and stock quantity, falling back to quantity if the field is absent.

**Edge cases**

- Fewer available serials than requested are all taken without any refusal at this step. The warehouse filtered list comes back in query order and is sorted only when it has to be cut.

**Evidence** [stock_controller.py L717–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L717-L720) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L762–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L762-L765) `StockController.make_bundle_for_non_rejected_qty`; [sales_and_purchase_return.py L1732–1767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1732-L1767) `filter_serial_batches`; [sales_and_purchase_return.py L1885–1888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1885-L1888) `get_available_serial_nos`; [sales_and_purchase_return.py L1875–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1875-L1882) `get_return_bundle_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

---

<a id="e-ctl-stock-410"></a>

### E-CTL-STOCK-410 · Pick return batches

`calculation` · trigger `called-by:StockController.make_bundle_for_sales_purchase_return` · applies to Stock transactions · confidence high

Use stock quantity and ordinary warehouse for ordinary picks and draws flagged to take rejected stock as ordinary. For other rejected picks use rejected warehouse and rejected units times conversion factor rounded at stock quantity precision. Fall back to ordinary quantity when the selected field is absent, then take absolute demand. In map order while demand remains invert each balance for internal customers and skip nonpositive balances. For Purchase Receipt, Purchase Invoice and Subcontracting Receipt cap by stock-level availability in that warehouse through posting time and remember the last batch rendered unavailable. Take the smaller of remaining demand and positive capped balance and subtract it from demand. A pick that covers only part of the demand is not refused at this step.

**Conditions**

- There is no serial map and batch balances exist. Process in map order while absolute demand is positive.

**Steps**

1. Combine direct and bundled uncancelled stock through the posting timestamp by batch and warehouse.
2. Stock-level mode bypasses expiry, disabled batch, point of sale and future checks. Retain only balances rounding positive at ledger actual quantity precision.
3. Apply the warehouse cap only for the specified purchasing and receipt types.

**Refused when**

- If a warehouse cap made a batch unavailable and no batch could be picked, reject and identify the last unavailable batch and warehouse.

**Porting notes**

- The stock-level availability call also reads stock reservations, but it passes no item code while the reservation query filters on `item_code`, so reservations do not reduce the cap.

**Formula**

Batch take = min(remaining absolute stock units, positive signed availability after any warehouse cap).

**Evidence** [stock_controller.py L717–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L717-L720) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L762–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L762-L765) `StockController.make_bundle_for_non_rejected_qty`; [sales_and_purchase_return.py L1742–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1742-L1744) `filter_serial_batches`; [sales_and_purchase_return.py L1754–1755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1754-L1755) `filter_serial_batches`; [sales_and_purchase_return.py L1769–1801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1769-L1801) `filter_serial_batches`; [sales_and_purchase_return.py L1815–1822](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1815-L1822) `get_available_batch_qty`; [stock_controller.py L703–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L703-L708) `StockController.make_bundle_for_rejected_qty`; [sales_and_purchase_return.py L1732–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1732-L1744) `filter_serial_batches`; [sales_and_purchase_return.py L1875–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1875-L1882) `get_return_bundle_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3863–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3863-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4040–4106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4040-L4106) `get_available_batches`; [serial_and_batch_bundle.py L4390–4454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4390-L4454) `get_stock_ledgers_batches`; [serial_and_batch_bundle.py L3782–3797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3782-L3797) `get_reserved_batches_for_sre`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-stock-411"></a>

### E-CTL-STOCK-411 · Draft the return bundle

`state` · trigger `called-by:StockController.make_bundle_for_sales_purchase_return` · applies to Stock transactions · confidence high

Use Inward for Sales Invoice, Delivery Note and POS Invoice, otherwise Outward. Use the selected warehouse field or ordinary warehouse. An internal customer overrides both with outward movement from target. Preserve the selected signed quantity, converting rejected quantity by the row factor at stock quantity precision. Create without submission using the item, selected identities and valuations, posting instant, company and voucher and row identifiers. Return the bundle name. When actual and bundle quantities are both nonzero, the outward builder compares their absolute values rounded at total quantity precision after saving. A partial pick may therefore fail here. When the builder ends with no entries, no bundle exists and the returned name is empty.

**Conditions**

- A return selection has been made. Quantity defaults to stock quantity, falling back to row quantity if the field is absent.

**Refused when**

- If the selected quantity field is empty or zero, refuse and request a return quantity for the item.
- Insufficient rounded outward quantity blocks completion and reports required and available units in the warehouse.

**Evidence** [stock_controller.py L720–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L720-L721) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L763–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L763-L765) `StockController.make_bundle_for_non_rejected_qty`; [sales_and_purchase_return.py L1875–1882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1875-L1882) `get_return_bundle_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [sales_and_purchase_return.py L1825–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1825-L1872) `make_serial_batch_bundle_for_return`; [serial_batch_bundle.py L1351–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1351-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_batch_bundle.py L1415–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1424) `SerialBatchCreation.validate_qty`; [serial_batch_bundle.py L1354–1356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1354-L1356) `SerialBatchCreation.make_serial_and_batch_bundle`

---

<a id="e-ctl-stock-412"></a>

### E-CTL-STOCK-412 · Deduct completed return picks

`state` · trigger `called-by:StockController.make_bundle_for_sales_purchase_return` · applies to Stock transactions · confidence high

Remove each picked serial from the serial map, tolerating absent keys. Reduce batch balances by picks except for internal customers where the picks are added. Round each result at Serial and Batch Entry quantity precision. The overall quantity field is not changed in this helper.

**Conditions**

- A return bundle was selected against shared availability.

**Formula**

New batch balance = round(previous balance − sign × picked quantity, entry precision), with sign negative for internal customers and positive otherwise.

**Evidence** [stock_controller.py L721–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L721-L721) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L765–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L765-L765) `StockController.make_bundle_for_non_rejected_qty`; [sales_and_purchase_return.py L1804–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1804-L1812) `remove_picked_serial_batches`

---

<a id="e-ctl-stock-413"></a>

### E-CTL-STOCK-413 · Normalize inventory account input

`defaulting` · trigger `called-by:StockController.get_inventory_account_dict` · applies to Stock vouchers · confidence high

Start with an empty account result. Wrap a dictionary as a row supporting attribute access before choosing item or warehouse resolution. Other rows pass through unchanged.

**Conditions**

- The caller supplies a row and account map.

**Evidence** [stock_controller.py L327–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L337) `StockController.get_inventory_account_dict`

---

<a id="e-ctl-stock-414"></a>

### E-CTL-STOCK-414 · Evaluate dimensions before routing

`defaulting` · trigger `called-by:StockController.update_inventory_dimensions` · applies to Stock vouchers · confidence high

For every document type, substitute the embedded item row when populated. Evaluate inventory dimensions using the selected row, movement and document. Skip each empty definition before testing direction or rejection. Select dimensions for the child type or all types. Blank or Both allows either sign. With a direction and submitted child, exclude Inward for negative movements and Outward for positive ones. For other statuses retain only Inward for negatives and Outward for positives among direction-specific definitions. Zero passes either test. Evaluate any condition on row and parent field dictionaries excluding virtual document fields and skip false results.

**Conditions**

- A stock movement and its row are supplied.

**Evidence** [stock_controller.py L1751–1759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1751-L1759) `StockController.update_inventory_dimensions`; [inventory_dimension.py L375–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L375-L398) `get_evaluated_inventory_dimension`; [inventory_dimension.py L401–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L401-L406) `get_condition_values`; [inventory_dimension.py L409–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L409-L413) `get_field_values`; [inventory_dimension.py L417–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L417-L429) `get_document_wise_inventory_dimensions`

---

<a id="e-ctl-stock-416"></a>

### E-CTL-STOCK-416 · Source the preview headers

`report` · trigger `called-by:get_stock_ledger_preview` · applies to Stock vouchers · confidence high

The stock preview takes its column definitions from the Stock Ledger report, built with the preview filters. The public preview sets the valuation field type to Currency, which makes the outgoing rate column a currency column. Report columns that are hidden or not among the ten requested fields are dropped, and the rest keep the report order, which matches the order of the row values.

**Conditions**

- Stock updating is enabled or the voucher is a Purchase Receipt, Delivery Note or Stock Entry.

**Evidence** [stock_controller.py L2992–3008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2992-L3008) `get_stock_ledger_preview`; [stock_controller.py L2964–2965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2964-L2965) `get_stock_ledger_preview`; [stock_controller.py L2913–2915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2913-L2915) `show_stock_ledger_preview`; [stock_controller.py L3042–3061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3042-L3061) `get_columns`; [stock_ledger.py L335–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger/stock_ledger.py#L335-L404) `get_columns`; [stock_controller.py L2979–2990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2979-L2990) `get_stock_ledger_preview`

---

<a id="e-ctl-stock-417"></a>

### E-CTL-STOCK-417 · Mask stock results and headers

`report` · trigger `called-by:get_stock_ledger_preview` · applies to Stock vouchers · confidence high

Read masked fields from Stock Ledger Entry metadata. Apply masks to present result keys after deriving movement quantities and before projecting rows. Leave falsy values unchanged during masking. Pass the same metadata to the column builder so masked columns use Data instead of their report type.

**Conditions**

- Stock updating is enabled or the voucher is a Purchase Receipt, Delivery Note or Stock Entry.

**Edge cases**

- The in quantity, out quantity and outgoing rate are computed before masking and are not Stock Ledger Entry fields, so masking `actual_qty` or `stock_value_difference` leaves these derived values visible.

**Evidence** [stock_controller.py L2992–3008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2992-L3008) `get_stock_ledger_preview`; [mask.py L90–104](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L90-L104) `mask_dict_results`; [mask.py L6–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/mask.py#L6-L42) `mask_field_value`; [stock_controller.py L3042–3061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3042-L3061) `get_columns`; [stock_controller.py L3024–3033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3024-L3033) `get_sl_entries_for_preview`

---

<a id="e-ctl-stock-418"></a>

### E-CTL-STOCK-418 · Select signed preview movements

`report` · trigger `called-by:get_stock_ledger_preview` · applies to Stock vouchers · confidence high

Read all Stock Ledger Entries by voucher type and number without additional filters or explicit ordering. Request item, stock unit, signed actual quantity, resulting quantity, warehouse, incoming rate, valuation rate, value and value change. Positive units become inward and negative units become absolute outward. Zero contributes neither. Only negatives receive movement rate from signed value change divided by signed units.

**Conditions**

- Stock updating is enabled or the voucher is a Purchase Receipt, Delivery Note or Stock Entry.

**Evidence** [stock_controller.py L2992–3008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2992-L3008) `get_stock_ledger_preview`; [stock_controller.py L2968–2990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2968-L2990) `get_stock_ledger_preview`; [stock_controller.py L3019–3035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3019-L3035) `get_sl_entries_for_preview`

---

<a id="e-ctl-stock-419"></a>

### E-CTL-STOCK-419 · Resolve stock preview currency

`report` · trigger `called-by:get_stock_ledger_preview` · applies to Stock vouchers · confidence high

Use the company from the preview filters independently of the voucher. Cache its Company default currency by company and pass it to the column builder. Only columns remaining Currency after masking receive this option.

**Conditions**

- Stock updating is enabled or the voucher is a Purchase Receipt, Delivery Note or Stock Entry.

**Evidence** [stock_controller.py L2992–3008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2992-L3008) `get_stock_ledger_preview`; [stock_controller.py L2913–2920](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2913-L2920) `show_stock_ledger_preview`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`; [stock_controller.py L3042–3061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3042-L3061) `get_columns`

---

<a id="e-ctl-stock-420"></a>

### E-CTL-STOCK-420 · Convert numeric fields and choose rounding

`calculation` · trigger `called-by:flt` · applies to Stock vouchers · confidence high

Null input converts to zero. Strip commas from text before floating conversion. Without precision keep the converted value. Otherwise use integer precision and the explicit method, then System Settings, then legacy banker rounding. Conversion exceptions yield zero except for an invalid rounding method. The configured default is also legacy banker rounding.

**Conditions**

- The controller uses numeric conversion.

**Settings**

- System Settings `rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- An unknown rounding method stops processing and identifies the invalid method.

**Formula**

Legacy rounding scales by ten to the precision and rounds that result to eight decimals. Take the nearest integer with exact halves going to even at zero precision and towards positive infinity otherwise. Undo scaling.

**Evidence** [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [stock_controller.py L790–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L790-L795) `StockController.get_rejected_stock_qty`; [system_settings.json L574–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L574-L580) `<module>`

---

<a id="e-ctl-stock-421"></a>

### E-CTL-STOCK-421 · Apply banker rounding

`calculation` · trigger `called-by:rounded` · applies to Stock vouchers · confidence high

Scale the absolute value by ten to the precision and round to twelve decimals. Zero stays zero. When tolerance is below half and distance from a half is strictly below tolerance, choose the even integer. Otherwise use nearest integer with ties to even. Restore sign and undo scaling.

**Conditions**

- The selected method is nonlegacy banker rounding.

**Formula**

Tolerance is two raised to the base-two logarithm of the scaled magnitude less fifty-two.

**Evidence** [data.py L1242–1254](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1254) `rounded`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [stock_controller.py L790–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L790-L795) `StockController.get_rejected_stock_qty`; [data.py L1147–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1147-L1163) `flt`

---

<a id="e-ctl-stock-422"></a>

### E-CTL-STOCK-422 · Apply commercial rounding

`calculation` · trigger `called-by:rounded` · applies to Stock vouchers · confidence high

Preserve zero. For finite input with floating spacing at least one quarter of the rounding step, quantize the exact decimal representation of the float at the requested precision with half ties away from zero. Otherwise add one floating spacing in the direction of the sign and round to the requested places.

**Conditions**

- The selected method is commercial rounding.

**Formula**

Rounding step is ten raised to the negative precision.

**Evidence** [data.py L1242–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1255) `rounded`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [stock_controller.py L790–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L790-L795) `StockController.get_rejected_stock_qty`; [data.py L1147–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1147-L1163) `flt`

---

<a id="e-ctl-stock-423"></a>

### E-CTL-STOCK-423 · Compute account and transaction balances

`calculation` · trigger `called-by:AccountsController.get_gl_dict` · applies to Stock vouchers · confidence high

Resolve a missing currency from the account. Outside Journal Entry, Period Closing Voucher, Payment Entry, Purchase Receipt, Purchase Invoice and Stock Entry validate it against company and populated voucher currencies. Outside the first three types use the explicit transaction exchange rate or voucher conversion rate for account balances. For each nonzero debit or credit retain a nonzero account amount, otherwise copy company amounts for company accounts or divide by rate and round to two decimals. Except for Purchase Invoice, Sales Invoice, Journal Entry and Payment Entry, set transaction currency from voucher or company and exchange rate from explicit rate or voucher rate (absent defaults to one). Use account amounts when the account currency equals the voucher currency, otherwise divide the base field by the voucher conversion rate (absent defaults to one) without explicit rounding. The account lookup caches the account currency or, when absent, its company default. No account gives no lookup result.

**Conditions**

- An account is populated for a stock accounting leg.

**Refused when**

- Where currency validation applies, reject an account outside the permitted currencies and identify the account and choices.
- Refuse a foreign account without an effective conversion rate and identify its currency.

**Formula**

Missing foreign account amount = round(base amount / effective rate, 2).

**Evidence** [accounts_controller.py L1742–1784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1742-L1784) `AccountsController.get_gl_dict`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `AccountsController.get_value_in_transaction_currency`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `AccountsController.validate_account_currency`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`; [stock_controller.py L2515–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2515-L2518) `StockController.add_gl_entry`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-ctl-stock-424"></a>

### E-CTL-STOCK-424 · Reprice secondary outputs after material changes

`calculation` · trigger `called-by:SubcontractingController.set_valuation_rate_for_rm` · applies to Subcontracting Receipt · confidence high

Classify secondary or valuation-marked rows first. Linked returns take the rate at which the original receipt posted the item (its ledger `incoming_rate`). Otherwise Valuation Rate rows refresh at row warehouse or header default at posting, using the first active ledger creation and preserving the rate for a falsy lookup. Manual and Valuation Rate rows use received less process loss units and contribute quantity times rate to own costs per finished reference. For other nonreturn secondary rows with nonzero net quantity, a referenced BOM output and a matching secondary BOM detail, accumulate its allocation percentage and price from that output net of own costs. On linked returns instead sum the original nonzero rows’ allocation percentages by reference excluding Manual and Valuation Rate.

**Conditions**

- A supplied rate changed at supplied rate precision.

**Formula**

Secondary percentage rate = ((unit material + extra + landed + service costs) × finished received units − own costs) × allocation percentage / 100 / net secondary units. Unit landed cost divides by received or accepted units, or is zero without either. Amount = net units × rate.

**Evidence** [subcontracting_controller.py L120–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L120-L132) `SubcontractingController.set_valuation_rate_for_rm`; [subcontracting_receipt.py L1228–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1228-L1243) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_receipt.py L1244–1278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1244-L1278) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_receipt.py L689–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L689-L707) `SubcontractingReceipt.calculate_percentage_secondary_rows`; [subcontracting_receipt.py L709–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L709-L721) `SubcontractingReceipt.get_returned_allocated_per`; [subcontracting_receipt.py L724–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L724-L736) `SubcontractingReceipt.get_cost_allocation_map`; [subcontracting_receipt.py L739–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L739-L744) `SubcontractingReceipt.get_secondary_item_valuation_rate`; [subcontracting_receipt.py L746–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L746-L756) `SubcontractingReceipt.get_valuation_rate_at_posting`; [subcontracting_receipt.py L840–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L840-L849) `SubcontractingReceipt.get_percentage_secondary_rate`; [subcontracting_receipt.py L562–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L562-L585) `SubcontractingReceipt.get_returned_receipt_rows`; [stock_controller.py L320–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L320-L325) `StockController.first_sle_creation`; [sales_and_purchase_return.py L1217–1234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1217-L1234) `get_rate_for_return`

---

<a id="e-ctl-stock-425"></a>

### E-CTL-STOCK-425 · Recompute receipt output values

`calculation` · trigger `called-by:SubcontractingController.set_valuation_rate_for_rm` · applies to Subcontracting Receipt · confidence high

For primary outputs restore linked original service cost except use zero on rejected returns. With nonzero accepted quantity use original secondary unit cost for accepted linked returns, otherwise grouped own cost divided by received or accepted units or zero without a group. Add material, service, additional and landed unit costs and subtract secondary unit cost. Landed amount divides by received or accepted units when present. For BOM rows set received units to accepted plus rejected plus loss. Apply the remaining percentage to extended cost, then divide amount by accepted or failing that rejected units for rate. Without a BOM set quantity to received less process loss and amount to quantity times rate. Sum accepted plus rejected and amounts over all rows into receipt totals.

**Conditions**

- A supplied rate changed at supplied rate precision.

**Edge cases**

- A BOM output row whose accepted and rejected quantities are both zero, for instance all process loss, leaves the rate division with a zero divisor and no guard.
- Primary-row unit costs and rate are recalculated only for rows that are not secondary or valuation-marked rows.

**Formula**

BOM amount = extended cost × (100 − allocated percentage) / 100. Extended cost = received × rate, except for accepted linked returns with nonzero original accepted units where it is accepted × original received / original accepted × (rate − unit additional cost) + received × unit additional cost.

**Evidence** [subcontracting_controller.py L120–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L120-L132) `SubcontractingController.set_valuation_rate_for_rm`; [subcontracting_receipt.py L1228–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1228-L1243) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_receipt.py L1273–1339](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1273-L1339) `SubcontractingReceipt.calculate_items_qty_and_amount`; [subcontracting_receipt.py L1341–1358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1341-L1358) `SubcontractingReceipt.get_returned_costs`; [subcontracting_receipt.py L1360–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L1360-L1380) `SubcontractingReceipt.get_received_qty_ratios_for_return`; [subcontracting_controller.py L1929–1931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1929-L1931) `SubcontractingController.get_qty_for_costing`

---

<a id="e-ctl-stock-426"></a>

### E-CTL-STOCK-426 · Protect standard cost history

`validation` · trigger `called-by:make_sl_entries` · applies to Stock vouchers · confidence high

Cache the latest submitted Item Standard Cost by descending effective date for each Standard Cost item and company. Use its effective date or the linked reconciliation posting timestamp and creation. Skip absent boundaries and the revaluation voucher itself. At equal posting time only a cancellation with known boundary creation tests the original active ledger creation by voucher type, number and detail.

**Conditions**

- A nonempty movement list is being posted and the movement has item, company and posting date.

**Refused when**

- Reject earlier postings and cancellations tied in posting time with earlier original creation, identifying the item and latest effective cost date.

**Evidence** [stock_ledger.py L275–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L281) `make_sl_entries`; [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`

---

<a id="e-ctl-stock-427"></a>

### E-CTL-STOCK-427 · Handle pending valuation before cancellation

`state` · trigger `called-by:make_sl_entries` · applies to Stock vouchers · confidence high

Read a submitted Repost Item Valuation by the first movement’s voucher type and number with stock ledger recreation off. Mark a Queued request Skipped and cancel it ignoring permissions. Other nonblocking states and absent requests require no change. Mark active ledger rows for this type and number cancelled with current modification time and session user.

**Conditions**

- The first movement marks the batch cancelled.

**Refused when**

- An In Progress request blocks cancellation until valuation finishes.

**Evidence** [stock_ledger.py L279–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L287) `make_sl_entries`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`

---

<a id="e-ctl-stock-428"></a>

### E-CTL-STOCK-428 · Validate movement before inward dispatch

`validation` · trigger `validate` · applies to Stock Entry · confidence high

With warehouse validation enabled, compare source and target as strings. For identical warehouses inspect inventory dimensions in creation order. Require at least one populated source and destination pair with different values. Prefix the destination once. Separately, Manufacture, Repack and Disassemble require at least one row with a source warehouse unless separate material consumption is enabled.

**Conditions**

- The same-warehouse check applies to Material Transfer only. Both settings default off.

**Settings**

- Stock Settings `validate_material_transfer_warehouses` activates warehouse comparison.
- Manufacturing Settings `material_consumption` exempts missing inputs.

**Refused when**

- With identical warehouses and no dimensions require different warehouses.
- With identical warehouses but no populated differing pair require a dimension change.
- Without an input warehouse require at least one material on the relevant production purpose.

**Evidence** [stock_entry.py L456–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L456-L461) `StockEntry.validate`; [stock_entry.py L2195–2242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2195-L2242) `StockEntry.validate_same_source_target_warehouse_during_material_transfer`; [stock_entry.py L622–640](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L622-L640) `StockEntry.validate_raw_materials_exists`; [inventory_dimension.py L484–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L484-L496) `get_inventory_dimensions`; [stock_settings.json L500–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L500-L504) `<module>`; [manufacturing_settings.json L115–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L115-L119) `<module>`; [subcontracting_inward_controller.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L20-L27) `SubcontractingInwardController.validate_subcontracting_inward`

---

<a id="e-ctl-stock-429"></a>

### E-CTL-STOCK-429 · Check dispatch against bill allowance

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Group current transfers by original item or item code. Sum mapped order requirements for that material. If zero, read the finished BOM without using the result and, when alternatives are allowed, retry requirements using the first Item Alternative original for this alternative. Add the percentage allowance. Sum submitted Send to Subcontractor transfers matching original or fallback material and order, also matching purchase detail on Purchase Order. Only for Subcontracting Order subtract submitted Material Transfer returns for that order and material. Compare historical net plus running quantity against allowance at integer float precision or three places. On success fill a missing material detail in storage from a submitted order supplied row by order, original or current material and finished code.

**Conditions**

- Before inward dispatch the purpose is Send to Subcontractor with mapped order link and BOM backflushing.

**Settings**

- Buying Settings `over_transfer_allowance` adds a percentage to required units.

**Refused when**

- Reject an absent or zero material requirement and identify the material and order.
- Reject rounded excess and identify row, material, allowed units and order.
- When no detail resolves and alternatives are disabled, reject the unlisted material.

**Evidence** [stock_entry.py L456–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L456-L461) `StockEntry.validate`; [stock_entry.py L3035–3180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3035-L3180) `StockEntry.validate_subcontract_order`; [subcontracting_inward_controller.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L20-L27) `SubcontractingInwardController.validate_subcontracting_inward`

---

<a id="e-ctl-stock-430"></a>

### E-CTL-STOCK-430 · Repair transfer-based dispatch references

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Collect finished item codes and supplied detail to finished code mappings by parent order without status filters. When the linked supplied detail maps to a different output or is missing, look up a submitted supplied detail by parent, original or current raw material and finished code. Persist a different result even if this clears the link.

**Conditions**

- Before inward dispatch a Send to Subcontractor entry links a mapped order and uses Material Transferred for Subcontract.

**Refused when**

- Require a subcontracted output for each material row.
- Reject a finished code missing from the order and identify the row and order.

**Evidence** [stock_entry.py L456–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L456-L461) `StockEntry.validate`; [stock_entry.py L3035–3045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3035-L3045) `StockEntry.validate_subcontract_order`; [stock_entry.py L3181–3215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3181-L3215) `StockEntry.validate_subcontract_order`; [stock_entry.py L3217–3224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3217-L3224) `StockEntry.get_order_finished_goods`; [stock_entry.py L3226–3235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3226-L3235) `StockEntry.get_finished_good_of_order_rows`; [subcontracting_inward_controller.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L20-L27) `SubcontractingInwardController.validate_subcontracting_inward`

---

<a id="e-ctl-stock-431"></a>

### E-CTL-STOCK-431 · Recompute reservation status

`state` · trigger `called-by:StockController.update_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

Cancelled status takes priority, then Draft for any other nonsubmitted document. With a nonzero transfer compare transferred plus consumed with reserved, both rounded at reserved precision. Choose Partially Used below reserved and Closed otherwise. Without transfers, choose Delivered if unrounded numeric delivered plus consumed reaches reserved, then Partially Delivered for nonzero rounded delivery, then Partially Used for nonzero consumption. Finally select Reserved when rounded reserved reaches rounded voucher quantity and Partially Reserved otherwise. Persist the status.

**Conditions**

- A reservation refresh requests automatic status.

**Evidence** [stock_controller.py L2691–2694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2691-L2694) `StockController.update_stock_reservation_entries`; [subcontracting_inward_controller.py L1326–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1326-L1331) `SubcontractingInwardController.update_inward_reserved_qty`; [stock_reservation_entry.py L658–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L658-L662) `StockReservationEntry.update_status`; [stock_reservation_entry.py L2362–2383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2362-L2383) `get_status`

---

<a id="e-ctl-stock-432"></a>

### E-CTL-STOCK-432 · Refresh reservation totals on voucher and bin

`state` · trigger `called-by:StockController.update_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

For Subcontracting Order write remaining stock to the supplied detail across submitted reservations matching type, number and detail. The same update targets Sales Order Item, Work Order Item or Production Plan Sub Assembly Item for their respective parents. A Production Plan uses Material Request Plan Item instead when that detail exists. The default field is `stock_reserved_qty` with modification updates enabled. The voucher updater has no inward order mapping. For the bin get or create the item and warehouse record. Sum submitted balances for this item with delivery below reserved, filtered by warehouse if populated and grouped by item and warehouse. Use the first group or zero. Write numeric reserved stock and update modification time.

**Conditions**

- Reservation usage was applied or replayed. Direct inward adjustments only request status and bin.

**Formula**

Remaining stock = sum of reserved less delivered, transferred and consumed, defaulting to zero.

**Evidence** [stock_controller.py L2691–2694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2691-L2694) `StockController.update_stock_reservation_entries`; [stock_controller.py L2716–2722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2716-L2722) `StockController.rebuild_reservation_usage`; [subcontracting_inward_controller.py L1326–1331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1326-L1331) `SubcontractingInwardController.update_inward_reserved_qty`; [stock_reservation_entry.py L587–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L587-L623) `StockReservationEntry.update_reserved_qty_in_voucher`; [stock_reservation_entry.py L651–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L651-L656) `StockReservationEntry.update_reserved_stock_in_bin`; [stock_reservation_entry.py L1008–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1008-L1028) `get_sre_reserved_qty_for_item_and_warehouse`; [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`

---

<a id="e-ctl-stock-433"></a>

### E-CTL-STOCK-433 · Rebuild ordered stock by item and destination

`calculation` · trigger `called-by:update_ordered_qty_for_subcontracting` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

For each distinct stocked item and populated warehouse in the selected details, take submitted Purchase Order and Subcontracting Order rows for the pair with ordered units above received. Exclude Closed orders, Delivered purchase orders, supplier-delivered purchase lines and Completed subcontracting orders. A null supplier delivery flag counts as off. Only for whole stock units round each converted difference in the database at Bin ordered quantity precision. Sum each source with empty totals as zero and combine. Only on numeric change update ordered and projected quantities and modification time together and clear the bin cache. Use the projection in [E-CTL-STOCK-434](/kb/rules/e-ctl-stock-4/#e-ctl-stock-434) with the new amount and null fields as zero.

**Conditions**

- The receipt refreshes linked orders after checking status. An empty detail selection on the order includes all rows.

**Refused when**

- A cancelled order always blocks processing and a closed order blocks nonreturns. Identify the unavailable order and status problem.

**Formula**

Each pending stock quantity is ordered less received units, multiplied by the conversion factor.

**Evidence** [subcontracting_controller.py L1737–1756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1737-L1756) `SubcontractingController.update_ordered_and_reserved_qty`; [subcontracting_order.py L325–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L325-L336) `SubcontractingOrder.update_ordered_qty_for_subcontracting`; [stock_balance.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L192) `get_ordered_qty`; [stock_balance.py L195–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L195-L198) `get_whole_number_qty_precision`; [stock_balance.py L201–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L201-L227) `get_purchase_order_qty`; [stock_balance.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L230-L255) `get_subcontracting_order_qty`; [stock_balance.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L279-L289) `update_bin_qty`; [bin.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L12-L18) `<module>`; [bin.py L241–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L241-L249) `update_bin_columns`; [bin.py L252–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L252-L263) `get_projected_qty_term`

---

<a id="e-ctl-stock-434"></a>

### E-CTL-STOCK-434 · Rebuild material reservations by order

`calculation` · trigger `called-by:update_reserved_qty_for_subcontracting` · applies to Subcontracting Order, Subcontracting Receipt · confidence high

For each selected supplied material use its reserve warehouse bin. Group all matching material and reserve warehouse rows by submitted Subcontracting Order excluding Closed orders and requiring receipt progress below 100 percent. Subtract supplied from required totals per order, treating nulls as zero. Sum only positive balances. Write the subcontracting reservation and then projected quantity with modification updates.

**Conditions**

- The receipt refreshes linked orders after checking status. Include supplied rows with material codes referencing selected details or all with codes for an empty selection.

**Refused when**

- A cancelled order always blocks processing and a closed order blocks nonreturns. Identify the unavailable order and status problem.

**Formula**

Projected units equal actual plus ordered, indented and planned quantities less ordinary reservations and those for production, subcontracting and production plans.

**Evidence** [subcontracting_controller.py L1737–1756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1737-L1756) `SubcontractingController.update_ordered_and_reserved_qty`; [subcontracting_order.py L338–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L338-L345) `SubcontractingOrder.update_reserved_qty_for_subcontracting`; [bin.py L164–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L164-L205) `Bin.update_reserved_qty_for_sub_contracting`; [bin.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L100-L110) `Bin.set_projected_qty`

---

<a id="e-ctl-stock-435"></a>

### E-CTL-STOCK-435 · Protect closed periods and invalidate later stock snapshots

`validation` · trigger `called-by:make_sl_entries` · applies to Stock Ledger Entry · confidence high

Use the first movement company or its cached warehouse company. Find the latest submitted Period Closing Voucher end date for that company. If present, cache for the request the latest submitted Completed Stock Closing Entry ending by that date with warehouse, item, item group and warehouse type unset where those fields exist. Without a match there is no freeze here. After the check take the earliest populated movement date. If any submitted company closing ending then or later is Queued, In Progress or Completed, lock the company. Lock all submitted Completed company closings ending then or later, skipping locked rows, and mark each Outdated without filtering scope.

**Conditions**

- The stock controller sends a nonempty movement list including on cancellation. Without movement dates skip invalidation.

**Refused when**

- If any populated movement date is on or before the selected stock closing end date, refuse posting, identify the closing and date and require cancellation of the period closing voucher first.

**Evidence** [stock_controller.py L1838–1842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1842) `StockController.make_sl_entries`; [stock_ledger.py L275–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L281) `make_sl_entries`; [stock_ledger.py L128–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L128-L151) `validate_stock_frozen_by_closing_entry`; [stock_ledger.py L154–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L154-L172) `mark_stock_closing_outdated`; [stock_closing_entry.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L26) `<module>`; [stock_closing_entry.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L29-L35) `apply_unscoped_filters`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`; [stock_closing_entry.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L66-L75) `has_closing_entry_to_coordinate`; [stock_closing_entry.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L78-L79) `lock_company_for_closing`; [stock_closing_entry.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L82-L84) `<module>`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`

---

<a id="e-ctl-stock-436"></a>

### E-CTL-STOCK-436 · Recognize serial or batch tracked items

`validation` · trigger `called-by:StockController.is_serial_batch_item` · applies to Delivery Note, Sales Invoice, POS Invoice, Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Stock Entry, Stock Reconciliation, Asset Capitalization · confidence high

Before serial or batch bundle work on a row, the controller checks that the item code names an existing Item and then reads its serial and batch flags. The item is tracked when `has_serial_no` or `has_batch_no` is set, and only tracked items take part in bundle conversion and in collecting return references. The answer is remembered per item for the rest of the request.

**Conditions**

- A caller passes an item code.

**Refused when**

- When no Item has that code, processing stops and the message names the missing item.

**Edge cases**

- An item with neither flag is silently skipped by the callers.

**Porting notes**

- The result is cached for the request, so a flag changed during the same request is not seen.

**Evidence** [stock_controller.py L863–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L863-L873) `StockController.is_serial_batch_item`; [stock_controller.py L533–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L533-L534) `StockController.make_bundle_using_old_serial_batch_fields`; [stock_controller.py L823–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L823-L824) `StockController.get_reference_ids`

---

<a id="e-ctl-stock-437"></a>

### E-CTL-STOCK-437 · Accounting ledger preview request

`permission` · trigger `api:erpnext.controllers.stock_controller.show_accounting_ledger_preview` · applies to Stock transactions, Ledger previews · confidence high

A user may preview the accounting entries of a saved document without submitting it. The request names a company, a document type and a document name. The user must have read permission on that document and read permission on GL Entry. The document then receives its `before_gl_preview` hook, the preview is built with dimensions included, the database transaction is rolled back, and the columns and rows are returned as `gl_columns` and `gl_data`. The company only supplies the preview filters and is not compared with the company of the document.

**Steps**

1. Load the document and check read permission on it and on GL Entry.
2. Run the preview hook and build the preview.
3. Roll back every change and return the table.

**Refused when**

- The request is refused when the user may not read the document.
- The request is refused when the user may not read GL Entry.

**Porting notes**

- The preview runs the real posting code and relies on a transaction rollback to discard everything, so posting code must not commit or cause effects outside the transaction.

**Evidence** [stock_controller.py L2897–2909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2897-L2909) `show_accounting_ledger_preview`

---

<a id="e-ctl-stock-438"></a>

### E-CTL-STOCK-438 · Stock ledger preview request

`permission` · trigger `api:erpnext.controllers.stock_controller.show_stock_ledger_preview` · applies to Stock transactions, Ledger previews · confidence high

A user may preview the stock movements of a saved document without submitting it. The user must have read permission on the document and on Stock Ledger Entry. The document receives its `before_sl_preview` hook, the preview is built with `valuation_field_type` set to Currency and the supplied company, the database transaction is rolled back, and the result is returned as `sl_columns` and `sl_data`.

**Refused when**

- The request is refused when the user may not read the document.
- The request is refused when the user may not read Stock Ledger Entry.

**Porting notes**

- Nothing the preview writes may survive; the rollback happens after the table has been built.

**Evidence** [stock_controller.py L2912–2927](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2912-L2927) `show_stock_ledger_preview`

---

<a id="e-ctl-stock-439"></a>

### E-CTL-STOCK-439 · Preview buttons on draft forms

`permission` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Payment Entry, Delivery Note, Purchase Receipt, Stock Entry · confidence high

The browser offers an Accounting Ledger preview button only on a saved draft when the user can read GL Entry, and a Stock Ledger preview button only on a saved draft when the user can read Stock Ledger Entry. The request sends the company, document type and name of the open form. When the accounting preview returns no rows the user is told there is no accounting impact instead of being shown a table; an empty stock preview still opens the table dialog. Currency columns are formatted with the currency sent with the column.

**Conditions**

- The document is not new and its docstatus is 0.

**Evidence** [ledger_preview.js L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/ledger_preview.js#L4-L16) `<module>`; [ledger_preview.js L33–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/ledger_preview.js#L33-L45) `<module>`; [ledger_preview.js L62–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/ledger_preview.js#L62-L93) `<module>`; [stock_controller.py L2897–2898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2897-L2898) `show_accounting_ledger_preview`; [stock_controller.py L2912–2913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2912-L2913) `show_stock_ledger_preview`

---

<a id="e-ctl-stock-440"></a>

### E-CTL-STOCK-440 · Work order reservation released during Stock Entry preview

`automation` · trigger `api preview hooks before_gl_preview and before_sl_preview` · applies to Stock Entry, Work Order · confidence high

Before either preview of a Stock Entry, the entry releases the reservation held by its own work order, as submission would, so that reserved stock does not block the simulated consumption. It marks the entry submitted in the database without changing its modification time and then updates the required items of the work order. The preview rollback undoes both.

**Conditions**

- The entry has a `work_order`, its purpose is Material Transfer for Manufacture or Manufacture, and the Work Order has `reserve_stock` set.

**Settings**

- Work Order `reserve_stock` enables the release.

**Evidence** [stock_entry.py L4031–4038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4031-L4038) `StockEntry.is_stock_reserve_for_work_order`; [stock_entry.py L4040–4052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4040-L4052) `StockEntry.release_work_order_reservation_for_preview`; [stock_controller.py L2903–2903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2903-L2903) `show_accounting_ledger_preview`; [stock_controller.py L2918–2918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2918-L2918) `show_stock_ledger_preview`

---

<a id="e-ctl-stock-441"></a>

### E-CTL-STOCK-441 · Choose rows eligible for quality inspection

`validation` · trigger `api:erpnext.controllers.stock_controller.check_item_quality_inspection` · applies to Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Sales Invoice, Delivery Note, Stock Entry, Quality Inspection · confidence high

The server narrows the rows offered for quality inspection. Purchase Receipt, Purchase Invoice and Subcontracting Receipt require the item flag `inspection_required_before_purchase`; Sales Invoice and Delivery Note require `inspection_required_before_delivery`. A Stock Entry gets all its rows back unchanged, and any other document type gets an empty list. For the five mapped types, a submitted document (docstatus 1) returns all rows without testing the item flag when the Stock Settings option allowing inspection after purchase or delivery is on. Otherwise only rows whose item has the mapped flag equal to 1 are returned, in their original order.

**Conditions**

- Items may be sent as a list or as JSON text.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery`: for submitted documents it returns every row without the item flag test.

**Edge cases**

- The function has no permission check of its own.

**Evidence** [stock_controller.py L3105–3141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3105-L3141) `check_item_quality_inspection`

---

<a id="e-ctl-stock-442"></a>

### E-CTL-STOCK-442 · Quality inspection creation dialog

`automation` · trigger `client` · applies to Purchase Receipt, Purchase Invoice, Subcontracting Receipt, Sales Invoice, Delivery Note, Stock Entry · confidence high

On Delivery Note, Sales Invoice, Purchase Receipt, Purchase Invoice and Subcontracting Receipt forms, a button to create Quality Inspections is shown on a saved document that is a draft, or submitted when the form says inspection after submission is allowed, provided the user can create Quality Inspection. Sales and purchase invoices also need `update_stock`. The dialog first asks the server for eligible rows and, when none come back, tells the user to enable the item inspection flag. It then leaves out rows that already have a `quality_inspection` (Stock Entry rows must also pass the purpose based row test), pre-fills the sample size from the row `sample_quantity`, and sends only the ticked rows with inspection type Incoming or Outgoing.

**Conditions**

- Incoming applies to Purchase Receipt, Purchase Invoice, Subcontracting Receipt and to Stock Entry with an incoming inspection purpose; every other case is Outgoing.

**Edge cases**

- When every eligible row already has an inspection the user is told so and no dialog opens.
- One created inspection opens its form; several open the filtered list.

**Evidence** [transaction.js L426–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L426-L458) `<module>`; [transaction.js L3124–3150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3124-L3150) `<module>`; [transaction.js L3156–3207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3156-L3207) `<module>`; [transaction.js L3212–3229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3212-L3229) `<module>`; [stock_controller.py L3106–3106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3106-L3106) `check_item_quality_inspection`; [stock_controller.py L3144–3147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3144-L3147) `make_quality_inspections`

---

<a id="e-ctl-stock-443"></a>

### E-CTL-STOCK-443 · Stock Entry inspection button and row test

`validation` · trigger `client` · applies to Stock Entry, Quality Inspection · confidence high

A Stock Entry offers the inspection button only when `inspection_required` is set and the entry is a saved draft. A row needs inspection according to the entry purpose. For Manufacture, Repack and Disassemble a row marked as a secondary item never needs one. Manufacture needs one only on finished item rows; incoming inspection purposes need a target warehouse; outgoing inspection purposes need a source warehouse different from the target warehouse; every other purpose needs none.

**Evidence** [stock_entry.js L169–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L169-L188) `<module>`; [transaction.js L21–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L21-L35) `<module>`; [stock_controller.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L64-L76) `<module>`

---

<a id="e-ctl-stock-444"></a>

### E-CTL-STOCK-444 · Accounts for expenses added to stock

`defaulting` · trigger `called-by:StockController.append_expenses_added_to_stock_pair` · applies to Stock transactions · confidence high

The expense account `expenses_added_to_stock_account` and its contra account `expenses_added_to_stock_contra_account` are resolved per item and company. The item defaults are taken when they name the main account. Otherwise the item group defaults replace them as a whole, and if those also lack the main account the brand defaults replace them. After one level has been chosen, each of the two accounts that is still blank is filled from the Company on its own. The level is chosen by the main account alone, so a contra account set at a skipped level is lost. The result is cached for the request.

**Steps**

1. Read both fields from the item defaults of the company.
2. If the main account is blank use the item group row, and if still blank use the brand row.
3. Fill each blank field from the Company.

**Refused when**

- The caller refuses the posting when either `expenses_added_to_stock_account` or `expenses_added_to_stock_contra_account` is still blank; the user is told to set the named field in the Company or in the Item Defaults of the item.

**Edge cases**

- The function itself raises nothing. Its caller books nothing for a zero amount or a non-stock item and refuses posting when either account stays blank.

**Evidence** [stock_controller.py L3690–3714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3690-L3714) `get_expenses_added_to_stock_accounts`; [stock_controller.py L1187–1199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1187-L1199) `StockController.append_expenses_added_to_stock_pair`

**Tests cited** `TestBrand.test_same_named_item_group_does_not_use_unrelated_brand_defaults`

---

<a id="e-ctl-stock-445"></a>

### E-CTL-STOCK-445 · Reset the raw materials table

`automation` · trigger `client and api: SubcontractingReceipt.reset_raw_materials` · applies to Subcontracting Receipt · confidence high

The user can rebuild the raw materials of a Subcontracting Receipt. The form clears the supplied items, sets the posting time to now unless the posting time is fixed by the user, calls the server, and saves the document if the call succeeds. The server empties the table, sets the `reset_raw_materials` flag and regenerates it. While the flag is set and direct serial and batch fields are on, the rows are not given batches from the supplier balance during the add step.

**Settings**

- Stock Settings `use_serial_batch_fields` decides whether the skipped direct batch allocation would have applied.

**Evidence** [subcontracting_receipt.js L381–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L381-L397) `<module>`; [subcontracting_receipt.py L357–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L357-L360) `SubcontractingReceipt.reset_raw_materials`; [subcontracting_controller.py L1261–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1261-L1264) `SubcontractingController.__add_supplied_or_received_item`

---

<a id="e-ctl-stock-446"></a>

### E-CTL-STOCK-446 · Hand-off of stock movements to the ledger

`posting` · trigger `called-by: SubcontractingController.update_stock_ledger` · applies to Subcontracting Receipt · confidence high

Each movement row carries the posting date and time, fiscal year, voucher type, number and row, stock unit, company, project (row, else header) and a cancelled marker for a cancelled document. For a nonempty set the ledger service checks closed stock periods, marks closing balances outdated and checks Standard Cost posting dates. When the first row is marked cancelled it also validates cancellation and marks the voucher's active entries cancelled, then negates every quantity; a missing rate for the new direction is taken from the most recently created entry of the same item, voucher and row (absolute value change over quantity, zero when there is none) and the opposite rate is set to zero. Zero quantity rows are skipped except for Stock Reconciliation; each other row is written, revalued and reflected in the Bin. Afterwards batch balances are updated by the voucher's batch quantities, negated on cancellation.

**Conditions**

- The ledger checks and writes run only when at least one row was built.

**Refused when**

- Cancellation is refused while a submitted valuation repost for the voucher, without ledger recreation, is in progress.
- A batch balance that would become negative is refused, unless the posting comes from a Landed Cost Voucher.

**Edge cases**

- A submitted repost of the voucher that is still queued is set to Skipped and cancelled, ignoring permissions.
- A non-stock item reaching the ledger service only raises a notice for that row.
- The closed-period and Standard Cost date checks can also refuse the posting through their own helpers.

**Porting notes**

- Batch balance rows are read with a row lock before being rewritten.

**Evidence** [stock_controller.py L1567–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1592) `StockController.get_sl_entries`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L275–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L353) `make_sl_entries`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [serial_batch_bundle.py L1777–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1777-L1790) `update_batch_qty`; [serial_batch_bundle.py L1793–1798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1793-L1798) `get_batch_current_qty`

---

<a id="e-ctl-stock-447"></a>

### E-CTL-STOCK-447 · Show current supplier stock on supplied rows

`defaulting` · trigger `validate of Subcontracting Receipt and Purchase Receipt; api:get_current_stock (form button)` · applies to Subcontracting Receipt, Purchase Receipt · confidence high

For a Purchase Receipt or Subcontracting Receipt, each supplied material row gets `current_stock` set to the `actual_qty` of the Bin for its raw material in the header `supplier_warehouse`, or zero when there is no such Bin. This is the present balance, not the balance at the posting date and time. Other document types are left unchanged.

**Conditions**

- The document is a Purchase Receipt or a Subcontracting Receipt.
- Rows are written only when `supplier_warehouse` is set; otherwise their previous value stays.

**Refused when**

- When there are supplied rows and the supplier warehouse belongs to a company other than the document company, the operation is refused.

**Evidence** [subcontracting_controller.py L1933–1946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1933-L1946) `SubcontractingController.get_current_stock`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`; [subcontracting_receipt.py L228–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L228-L228) `SubcontractingReceipt.validate`; [purchase_receipt.py L310–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L310-L310) `PurchaseReceipt.validate`

---

<a id="e-ctl-stock-448"></a>

### E-CTL-STOCK-448 · When the order forms offer a material transfer

`state` · trigger `client` · applies to Subcontracting Order, Purchase Order · confidence high

A submitted Subcontracting Order that is not `Closed` offers a transfer to the supplier while `per_received` is below 100 plus the over-delivery receipt allowance and some supplied row has `required_qty` plus the over-transfer allowance percentage greater than `supplied_qty` less `returned_qty`. An old-flow subcontracted Purchase Order offers it, alongside the receipt button (order neither `Closed` nor `On Hold`, with a row still to receive and receipts allowed), while some supplied row has `required_qty` greater than `supplied_qty`. Both call `make_rm_stock_entry` with the order name and type.

**Conditions**

- These are browser-side display rules; the server method does not repeat them.

**Settings**

- The over-transfer allowance widens the Subcontracting Order test only.

**Edge cases**

- Because the server default quantity ignores the allowance (rule [E-CTL-STOCK-306](/kb/rules/e-ctl-stock-3/#e-ctl-stock-306)), a button shown only through the allowance produces an entry without lines.

**Formula**

Offer on Subcontracting Order when required_qty × (1 + over_transfer_allowance / 100) &gt; supplied_qty − returned_qty for some row.

**Evidence** [subcontracting_order.js L646–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L646-L662) `SubcontractingOrderController.refresh`; [subcontracting_order.js L692–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L692-L697) `SubcontractingOrderController.has_unsupplied_items`; [subcontracting_order.js L710–717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L710-L717) `SubcontractingOrderController.make_stock_entry`; [purchase_order.js L365–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L365-L398) `PurchaseOrderController.refresh`; [purchase_order.js L471–486](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L471-L486) `PurchaseOrderController.has_unsupplied_items`; [subcontracting_controller.py L2049–2052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2049-L2052) `make_rm_stock_entry`

---

<a id="e-ctl-stock-449"></a>

### E-CTL-STOCK-449 · When the order forms offer a return of components

`state` · trigger `client` · applies to Subcontracting Order, Purchase Order · confidence medium

A Subcontracting Order form whose status is not `Closed` offers Return of Components for the supplied rows with `total_supplied_qty` above zero and different from `consumed_qty`, and passes those row names as `rm_details`. An old-flow Purchase Order form offers it only when `per_received` equals 100 or the status is `Closed`, for rows with a nonzero `total_supplied_qty` different from `consumed_qty`. With no qualifying row no button appears.

**Conditions**

- The Purchase Order form runs this only for `is_old_subcontracting_flow`.

**Edge cases**

- The Purchase Order button calls the server method with `subcontract_order`, `rm_details` and `order_doctype` as ordinary arguments, while the method requires `source_name` and reads the other three only from the mapper arguments; from the code that call appears unable to succeed. The Subcontracting Order button goes through the mapped-document call and does supply them.

**Open questions**

- Whether the Purchase Order button fails at run time was not executed; it is read from the method signature and the framework argument handling.

**Evidence** [subcontracting_order.js L593–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L593-L620) `get_materials_from_supplier`; [purchase_order.js L69–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L69-L73) `refresh`; [purchase_order.js L89–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L89-L120) `get_materials_from_supplier`; [subcontracting_controller.py L2282–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2282-L2287) `get_materials_from_supplier`; [mapper.py L30–35](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L30-L35) `make_mapped_doc`

---

<a id="e-ctl-stock-450"></a>

### E-CTL-STOCK-450 · Fill a stock entry from the chosen subcontract order

`automation` · trigger `client; api:erpnext.stock.doctype.stock_entry.stock_entry.get_items_from_subcontract_order` · applies to Stock Entry · confidence high

Choosing a `purchase_order` on a Stock Entry form clears `subcontracting_order`, and choosing a `subcontracting_order` clears `purchase_order`; either then maps the chosen order into the open entry. The server method takes the order type to be Purchase Order when the entry has a `purchase_order` and Subcontracting Order otherwise, and builds the material lines with `make_rm_stock_entry`, which replaces any existing lines (rule [E-CTL-STOCK-304](/kb/rules/e-ctl-stock-3/#e-ctl-stock-304)). A target entry sent as text is decoded first.

**Conditions**

- The chosen order field is not empty.

**Evidence** [stock_entry.js L1132–1142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1132-L1142) `purchase_order`; [stock_entry.js L1144–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1144-L1154) `subcontracting_order`; [stock_entry.py L6937–6948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6937-L6948) `get_items_from_subcontract_order`; [subcontracting_controller.py L2073–2074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2073-L2074) `make_rm_stock_entry`

---

<a id="e-ctl-stock-451"></a>

### E-CTL-STOCK-451 · Checks and effects when a customer receipt is reserved

`validation` · trigger `called-by: SubcontractingInwardController.create_stock_reservation_entries_for_inward` · applies to Stock Entry, Stock Reservation Entry · confidence high

Submitting a reservation against a Subcontracting Inward Order validates that the order is submitted, the warehouse is a non-group, enabled warehouse of the company, the reserved quantity is whole where the stock unit requires it, and the mandatory fields, including the quantities, are filled and nonzero. The Stock Settings switch for stock reservation is not required, and a quantity-based reservation is not checked against available stock. A serial or batch item with no bundle is picked automatically when `auto_reserve_serial_and_batch` is on. A serial and batch reservation checks each selected number for availability and then replaces `reserved_qty` with the sum of the entry quantities. Delivered, consumed and transferred quantities start at zero, and submission sets the status and refreshes the Bin reserved stock.

**Conditions**

- The purpose is Receive from Customer and the entry is being submitted.

**Settings**

- Stock Settings `auto_reserve_serial_and_batch` picks serial or batch numbers when none are given; `pick_serial_and_batch_based_on` sets the picking order.
- Stock Settings `allow_partial_reservation` cuts a batch quantity down to what is available instead of refusing.

**Refused when**

- The inward order is not submitted.
- The warehouse is a group warehouse.
- The warehouse is disabled or belongs to another company.
- A whole-number stock unit has a fractional reserved quantity.
- A mandatory value is missing or zero.
- The reservation is marked as amended.
- A serial item has no serial number available to reserve in the warehouse.
- A listed serial number is not available or is already reserved.
- A serial number is selected twice.
- A selected batch is disabled.
- A batch has nothing available to reserve.
- A batch quantity exceeds what is available and partial reservation is off.
- A batch is selected twice.
- No serial or batch quantity remains to reserve.

**Edge cases**

- A failure here aborts the submission of the receipt.

**Evidence** [stock_reservation_entry.py L81–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L81-L95) `StockReservationEntry.validate`; [stock_reservation_entry.py L97–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L97-L115) `StockReservationEntry.validate_voucher`; [stock_reservation_entry.py L123–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L123-L127) `StockReservationEntry.before_submit`; [stock_reservation_entry.py L129–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L129-L133) `StockReservationEntry.on_submit`; [stock_reservation_entry.py L341–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L341-L348) `StockReservationEntry.validate_amended_doc`; [stock_reservation_entry.py L350–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L350-L375) `StockReservationEntry.validate_mandatory`; [stock_reservation_entry.py L377–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L377-L389) `StockReservationEntry.validate_uom_is_integer`; [stock_reservation_entry.py L399–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L399-L403) `StockReservationEntry.validate_reservation_based_on_qty`; [stock_reservation_entry.py L405–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L405-L433) `StockReservationEntry.auto_reserve_serial_and_batch`; [stock_reservation_entry.py L475–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L475-L586) `StockReservationEntry.validate_reservation_based_on_serial_and_batch`; [subcontracting_inward_controller.py L1118–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_inward_controller.py#L1118-L1146) `SubcontractingInwardController.create_stock_reservation_entries_for_inward`

---
