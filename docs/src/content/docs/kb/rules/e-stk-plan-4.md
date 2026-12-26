---
title: "E-STK-PLAN: rules 361 to 462"
description: "Rule catalogue for Pick lists, reservation, reconciliation, material requests and putaway, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Pick lists, reservation, reconciliation, material requests and putaway](/kb/inventory/e-stk-plan/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-plan-361"></a>

### E-STK-PLAN-361 · Stock Reconciliation fields from `amended_from`

`data-model` · trigger `called-by:DocType` · applies to Stock Reconciliation · confidence high

The Stock Reconciliation schema sets these field properties. Define `amended_from` as Link, references Stock Reconciliation, read only, excluded on copy, ignores user permissions. Define `scan_barcode` as Data, references Barcode. Define `scan_mode` as Check, default 0. Define `set_warehouse` as Link, references Warehouse. Define `section_break_22` as Section Break, visible when the document is draft. Define `last_scanned_warehouse` as Data, virtual, visible when a last scanned warehouse exists.

**Conditions**

- Define `section_break_22` as Section Break, visible when the document is draft.
- Define `last_scanned_warehouse` as Data, virtual, visible when a last scanned warehouse exists.

**Evidence** [stock_reconciliation.py L44–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L44-L72) `<module>`; [stock_reconciliation.json L143–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.json#L143-L200) `<module>`

---

<a id="e-stk-plan-362"></a>

### E-STK-PLAN-362 · Stock Reconciliation Item identity

`naming` · trigger `called-by:DocType` · applies to Stock Reconciliation Item · confidence high

Stock Reconciliation Item is a child table with no independent submission lifecycle. No explicit autonaming strategy is declared. Track changes.

**Edge cases**

- No explicit autonaming strategy is declared.

**Evidence** [stock_reconciliation_item.py L8–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.py#L8-L45) `<module>`; [stock_reconciliation_item.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.json#L1-L10) `<module>`; [stock_reconciliation_item.json L264–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.json#L264-L275) `<module>`

---

<a id="e-stk-plan-363"></a>

### E-STK-PLAN-363 · Stock Reconciliation Item rights

`permission` · trigger `called-by:DocType` · applies to Stock Reconciliation Item · confidence high

Stock Reconciliation Item declares no independent role grants. It is a child table within its parent document.

**Evidence** [stock_reconciliation_item.py L8–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.py#L8-L45) `<module>`; [stock_reconciliation_item.json L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.json#L275-L282) `<module>`

---

<a id="e-stk-plan-364"></a>

### E-STK-PLAN-364 · Stock Reconciliation Item fields from barcode

`data-model` · trigger `called-by:DocType` · applies to Stock Reconciliation Item · confidence high

The Stock Reconciliation Item schema sets these field properties. Define `barcode` as Data. Define `item_code` as Link, references Item, required. Define `item_name` as Data, read only, excluded on copy, fetched from `item_code`.`item_name`. Define `warehouse` as Link, references Warehouse, required. Define `qty` as Float. Define `stock_uom` as Link, references UOM, read only, fetched from `item_code`.`stock_uom`. Define `valuation_rate` as Currency, references Company:company:`default_currency`. Define `amount` as Currency, references Company:company:`default_currency`, read only. Define `serial_no` as Long Text, excluded on copy, visible when legacy fields are on. Define `current_qty` as Float, read only, default 0. Define `current_serial_no` as Long Text, read only, excluded on copy.

**Conditions**

- Define `serial_no` as Long Text, excluded on copy, visible when legacy fields are on.

**Evidence** [stock_reconciliation_item.py L8–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.py#L8-L45) `<module>`; [stock_reconciliation_item.json L45–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.json#L45-L151) `<module>`

---

<a id="e-stk-plan-365"></a>

### E-STK-PLAN-365 · Stock Reconciliation Item fields from `current_valuation_rate`

`data-model` · trigger `called-by:DocType` · applies to Stock Reconciliation Item · confidence high

The Stock Reconciliation Item schema sets these field properties. Define `current_valuation_rate` as Currency, references Company:company:`default_currency`, read only. Define `current_amount` as Currency, references Company:company:`default_currency`, read only. Define `quantity_difference` as Read Only. Define `amount_difference` as Currency, references Company:company:`default_currency`, read only. Define `batch_no` as Link, references Batch, visible when legacy fields are on. Define `allow_zero_valuation_rate` as Check, default 0. Define `has_item_scanned` as Data, read only, visible when barcode is populated. Define `serial_and_batch_bundle` as Link, references Serial and Batch Bundle, excluded on copy, visible when legacy fields are off or row is submitted. Define `current_serial_and_batch_bundle` as Link, references Serial and Batch Bundle, read only, excluded on copy, visible when legacy fields are off or row is submitted. Define `add_serial_batch_bundle` as Button, visible when legacy fields are off or row is submitted. Define `item_group` as Link, references Item Group, fetched from `item_code`.`item_group`. Define `use_serial_batch_fields` as Check, default 0. Define `section_break_lypk` as Section Break, visible when legacy fields are on.

**Conditions**

- Define `batch_no` as Link, references Batch, visible when legacy fields are on.
- Define `has_item_scanned` as Data, read only, visible when barcode is populated.
- Define `serial_and_batch_bundle` as Link, references Serial and Batch Bundle, excluded on copy, visible when legacy fields are off or row is submitted.
- Define `current_serial_and_batch_bundle` as Link, references Serial and Batch Bundle, read only, excluded on copy, visible when legacy fields are off or row is submitted.
- Define `add_serial_batch_bundle` as Button, visible when legacy fields are off or row is submitted.
- Define `section_break_lypk` as Section Break, visible when legacy fields are on.

**Evidence** [stock_reconciliation_item.py L8–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.py#L8-L45) `<module>`; [stock_reconciliation_item.json L152–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.json#L152-L258) `<module>`

---

<a id="e-stk-plan-366"></a>

### E-STK-PLAN-366 · Stock Reconciliation Item fields from `reconcile_all_serial_batch`

`data-model` · trigger `called-by:DocType` · applies to Stock Reconciliation Item · confidence high

The Stock Reconciliation Item schema sets these field properties. Define `reconcile_all_serial_batch` as Check, default 0, visible when legacy fields are disabled.

**Conditions**

- Define `reconcile_all_serial_batch` as Check, default 0, visible when legacy fields are disabled.

**Evidence** [stock_reconciliation_item.py L8–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.py#L8-L45) `<module>`; [stock_reconciliation_item.json L259–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation_item/stock_reconciliation_item.json#L259-L265) `<module>`

---

<a id="e-stk-plan-367"></a>

### E-STK-PLAN-367 · Stock Reservation Entry identity

`naming` · trigger `called-by:DocType` · applies to Stock Reservation Entry · confidence high

Stock Reservation Entry is a submittable document named with the pattern MAT-SRE-.YYYY.-.##### and titled by voucher number, with change tracking. The definition also sets the flags that stop users creating entries from the interface (in_create), hide the toolbar (hide_toolbar) and hide the copy action (allow_copy).

**Evidence** [stock_reservation_entry.py L21–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L21-L79) `<module>`; [stock_reservation_entry.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L1-L10) `<module>`; [stock_reservation_entry.json L342–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L342-L353) `<module>`; [stock_reservation_entry.json L1–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L1-L6) `<module>`; [stock_reservation_entry.json L339–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L339-L345) `<module>`; [stock_reservation_entry.json L483–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L483-L488) `<module>`

---

<a id="e-stk-plan-368"></a>

### E-STK-PLAN-368 · Stock Reservation Entry rights

`permission` · trigger `called-by:DocType` · applies to Stock Reservation Entry · confidence high

For Stock Reservation Entry, System Manager, Sales Manager, Purchase Manager, Stock Manager, Sales User, Purchase User, Stock User, Manufacturing Manager, and Manufacturing User have cancel, create, delete, email, export, print, read, report, share, submit, and write permissions.

**Evidence** [stock_reservation_entry.py L21–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L21-L79) `<module>`; [stock_reservation_entry.json L353–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L353-L472) `<module>`; [stock_reservation_entry.json L473–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L473-L487) `<module>`

---

<a id="e-stk-plan-369"></a>

### E-STK-PLAN-369 · Stock Reservation Entry fields from `item_code`

`data-model` · trigger `called-by:DocType` · applies to Stock Reservation Entry · confidence high

The Stock Reservation Entry schema sets these field properties. Define `item_code` as Link, references Item, read only, excluded on copy. Define `warehouse` as Link, references Warehouse, read only, excluded on copy. Define `voucher_type` as Select, choices blank, Sales Order, Work Order, Subcontracting Inward Order, Production Plan, Subcontracting Order, read only, excluded on copy. Define `voucher_no` as Dynamic Link, references `voucher_type`, read only, excluded on copy. Define `voucher_detail_no` as Data, read only, excluded on copy. Define `stock_uom` as Link, references UOM, read only, excluded on copy. Define `project` as Link, references Project, read only, excluded on copy. Define `company` as Link, references Company, read only, excluded on copy.

**Evidence** [stock_reservation_entry.py L21–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L21-L79) `<module>`; [stock_reservation_entry.json L49–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L49-L155) `<module>`

---

<a id="e-stk-plan-370"></a>

### E-STK-PLAN-370 · Stock Reservation Entry fields from `reserved_qty`

`data-model` · trigger `called-by:DocType` · applies to Stock Reservation Entry · confidence high

The Stock Reservation Entry schema sets these field properties. Define `reserved_qty` as Float, read only, excluded on copy, nonnegative. Define `status` as Select, choices Draft, Partially Reserved, Reserved, Partially Delivered, Partially Used, Delivered, Cancelled, Closed, read only, excluded on copy, default Draft. Define `delivered_qty` as Float, read only, excluded on copy, nonnegative, default 0. Define `amended_from` as Link, references Stock Reservation Entry, read only, excluded on copy. Define `available_qty` as Float, read only, excluded on copy, nonnegative, default 0. Define `voucher_qty` as Float, read only, excluded on copy, nonnegative, default 0. Define `has_serial_no` as Check, read only, excluded on copy, default 0, visible when serial tracking is enabled. Define `has_batch_no` as Check, read only, excluded on copy, default 0, visible when batch tracking is enabled. Define `sb_entries` as Table, references Serial and Batch Entry, allowed after submission, visible when the item has either tracking flag and reservation mode is Serial and Batch, read only after positive delivery.

**Conditions**

- Define `has_serial_no` as Check, read only, excluded on copy, default 0, visible when serial tracking is enabled.
- Define `has_batch_no` as Check, read only, excluded on copy, default 0, visible when batch tracking is enabled.
- Define `sb_entries` as Table, references Serial and Batch Entry, allowed after submission, visible when the item has either tracking flag and reservation mode is Serial and Batch, read only after positive delivery.

**Evidence** [stock_reservation_entry.py L21–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L21-L79) `<module>`; [stock_reservation_entry.json L156–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L156-L262) `<module>`

---

<a id="e-stk-plan-371"></a>

### E-STK-PLAN-371 · Stock Reservation Entry fields from `reservation_based_on`

`data-model` · trigger `called-by:DocType` · applies to Stock Reservation Entry · confidence high

The Stock Reservation Entry schema sets these field properties. Define `reservation_based_on` as Select, choices Qty, Serial and Batch, read only, excluded on copy, default Qty, visible when the parent has either tracking flag. Define `from_voucher_type` as Select, choices blank, Pick List, Purchase Receipt, Stock Entry, Work Order, Production Plan, Subcontracting Inward Order, read only, excluded on copy. Define `from_voucher_detail_no` as Data, read only, excluded on copy. Define `from_voucher_no` as Dynamic Link, references `from_voucher_type`, read only, excluded on copy. Define `consumed_qty` as Float. Define `transferred_qty` as Float.

**Conditions**

- Define `reservation_based_on` as Select, choices Qty, Serial and Batch, read only, excluded on copy, default Qty, visible when the parent has either tracking flag.

**Edge cases**

- consumed_qty and transferred_qty carry no read-only, default or copy-exclusion flags in the definition, unlike the delivered quantity.

**Evidence** [stock_reservation_entry.py L21–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L21-L79) `<module>`; [stock_reservation_entry.json L263–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.json#L263-L338) `<module>`

---

<a id="e-stk-plan-372"></a>

### E-STK-PLAN-372 · Prior bundle use

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Collect all selected and rejected bundle names across rows. If any, search submitted stock ledger entries with those non-null bundle names, limited to one without ordering. This gate does not compare siblings to each other.

**Conditions**

- If any, search submitted stock ledger entries with those non-null bundle names, limited to one without ordering.

**Steps**

1. If any, search submitted stock ledger entries with those non-null bundle names, limited to one without ordering.
2. This gate does not compare siblings to each other.

**Refused when**

- A match identifies the existing voucher and bars bundle reuse.

**Edge cases**

- If any, search submitted stock ledger entries with those non-null bundle names, limited to one without ordering.

**Evidence** [stock_reconciliation.py L97–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L97-L97) `StockReconciliation.validate`; [stock_controller.py L269–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L269-L300) `<module>`

---

<a id="e-stk-plan-373"></a>

### E-STK-PLAN-373 · Serial cleanup and required dimensions

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Normalize nonempty serial text to one trimmed identifier per line, accepting comma delimiters and dropping empty entries. Outside cancellation evaluate configured mandatory fields per dimension on nonservice rows using row and parent context. Ignore fields missing from metadata, populated fields and failed applicability conditions.

**Conditions**

- Outside cancellation evaluate configured mandatory fields per dimension on nonservice rows using row and parent context.

**Steps**

1. Outside cancellation evaluate configured mandatory fields per dimension on nonservice rows using row and parent context.
2. Ignore fields missing from metadata, populated fields and failed applicability conditions.

**Refused when**

- An applicable missing field identifies row, field and dimension.

**Edge cases**

- Outside cancellation evaluate configured mandatory fields per dimension on nonservice rows using row and parent context.

**Evidence** [stock_reconciliation.py L106–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L106-L106) `StockReconciliation.validate`; [stock_reconciliation.py L112–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L112-L112) `StockReconciliation.validate`; [stock_controller.py L494–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L494-L505) `<module>`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `<module>`; [serial_no.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L181-L186) `<module>`; [stock_controller.py L1706–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1706-L1749) `<module>`

---

<a id="e-stk-plan-374"></a>

### E-STK-PLAN-374 · Relink bundle records

`state` · trigger `on_update` · applies to Stock Reconciliation, Pick List · confidence high

Synchronize selected and current reconciliation packages against their respective quantity fields and pick packages against locations. Clear cancellation flag and repair voucher and detail links and available timestamp on package and children, preserving child modification times. Recalculate total, apply draft inward rate and recompute quantities and amounts before comparing rounded magnitudes at applicable field precision. The reconciliation bypass argument is unused by this loop. When comparing the default quantity (`qty`), prefer a truthy stock quantity (`stock_qty`) but still use the precision of `qty`. For a current bundle compare `current_qty` directly. For a rejected bundle multiply `rejected_qty` by `conversion_factor` or unity.

**Conditions**

- A row has a selected, current or rejected bundle link.
- Only draft inward bundles receive the incoming rate refresh.
- Another voucher prevents reassignment only with both type and number set and a draft document found.

**Steps**

1. Clear cancellation flag and repair voucher and detail links and available timestamp on package and children, preserving child modification times.
2. Recalculate total, apply draft inward rate and recompute quantities and amounts before comparing rounded magnitudes at applicable field precision.
3. The reconciliation bypass argument is unused by this loop.

**Refused when**

- A bundle linked to another draft requires a different bundle.
- A magnitude discrepancy greater than 0.01 reports both quantities and voucher.

**Formula**

Compare the absolute difference of the separately rounded magnitudes against 0.01, accepting equality.

**Evidence** [stock_reconciliation.py L137–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L137-L139) `StockReconciliation.on_update`; [pick_list.py L520–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L520-L522) `PickList.on_update`; [pick_list.py L524–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L524-L529) `PickList.linked_serial_and_batch_bundle`; [stock_controller.py L1401–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1401-L1416) `<module>`; [serial_and_batch_bundle.py L1120–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1120-L1192) `<module>`; [serial_and_batch_bundle.py L1432–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1432-L1461) `<module>`; [serial_and_batch_bundle.py L1586–1597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1586-L1597) `<module>`

---

<a id="e-stk-plan-375"></a>

### E-STK-PLAN-375 · Legacy incoming tracking

`state` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

Outside submitted edits and test bypass, process coded tracked rows. Compare explicit tracking against existing package unless through landed cost. Skip empty tracking unless automatic outward selection applies with positive legacy quantity. Turn on legacy mode for explicit tracking and prepare a voucher-linked package when both bundle links are absent. For reconciliation with truthy quantity request creation using posting timestamp, row, item and company without immediate submission.

**Conditions**

- Compare explicit tracking against existing package unless through landed cost.
- Skip empty tracking unless automatic outward selection applies with positive legacy quantity.
- Turn on legacy mode for explicit tracking and prepare a voucher-linked package when both bundle links are absent.
- For reconciliation with truthy quantity request creation using posting timestamp, row, item and company without immediate submission.

**Steps**

1. Compare explicit tracking against existing package unless through landed cost.
2. Skip empty tracking unless automatic outward selection applies with positive legacy quantity.
3. Turn on legacy mode for explicit tracking and prepare a voucher-linked package when both bundle links are absent.
4. For reconciliation with truthy quantity request creation using posting timestamp, row, item and company without immediate submission.

**Refused when**

- A row that already has a bundle and also has serial or batch text is refused when the text does not match the bundle's entries, asking to remove the field values.

**Edge cases**

- Outside submitted edits and test bypass, process coded tracked rows.
- Skip empty tracking unless automatic outward selection applies with positive legacy quantity.
- The mismatch test is skipped for landed cost processing.

**Evidence** [stock_reconciliation.py L161–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L161-L161) `StockReconciliation.on_submit`; [stock_controller.py L507–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L507-L578) `<module>`; [stock_controller.py L948–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L948-L987) `StockController.validate_serial_nos_and_batches_with_bundle`

**Tests cited** `TestStockReconciliation.test_stock_reco_with_legacy_batch`, `TestStockReconciliation.test_serial_batch_fields_reconciliation_counts_reserved_serial_nos`

---

<a id="e-stk-plan-376"></a>

### E-STK-PLAN-376 · How reconciliation accounting lines are sourced

`posting` · trigger `called-by:StockReconciliation.get_gl_entries` · applies to Stock Reconciliation · confidence high

For a reconciliation the accounting rows are not read from the item table: uncancelled stock ledger entries of the voucher are grouped by voucher detail, and each detail is given the header difference account and cost center and an opening flag of Yes only when the stored purpose is Opening Stock. One debit and one opposite debit are built per ledger entry that has an inventory account. The amounts are rounded at the precision of the GL Entry field `debit_in_account_currency`.

**Conditions**

- A cost center must be set on the document.

**Refused when**

- A missing cost center stops the posting with a request to enter it.
- A detail without an expense account is refused, naming the item.
- A Profit and Loss difference account without a cost center is refused.

**Formula**

inventory debit = round(`stock_value_difference`); contra debit = -round(`stock_value_difference`)

**Evidence** [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`; [stock_controller.py L1240–1256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1240-L1256) `StockController.get_voucher_details`; [stock_controller.py L1292–1322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1292-L1322) `StockController.get_stock_ledger_details`; [stock_controller.py L1324–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1324-L1332) `StockController.check_expense_account`; [stock_controller.py L1355–1360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1355-L1360) `StockController.check_expense_account`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`

**Tests cited** `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_non_serialized`

---

<a id="e-stk-plan-377"></a>

### E-STK-PLAN-377 · Resolving the inventory account of a ledger entry

`posting` · trigger `called-by:StockReconciliation.get_gl_entries` · applies to Stock Reconciliation · confidence high

If the company uses item-wise inventory accounts, each item gets the default inventory account of its item defaults, else of its item group, else of its brand, and a missing one is refused. Otherwise the account is that of the warehouse: its own account; else, when the company map is built, the account of its parent warehouse (or, for a warehouse missing from the map, of its nearest ancestor of the same company that has one); else the company default inventory account; else the only non-group Stock account of the company when exactly one exists. A non-group warehouse with none is refused.

**Settings**

- Company `enable_item_wise_inventory_account` selects item mode.
- Company `default_inventory_account` is a fallback.

**Refused when**

- In item mode an item without any account is refused.
- A warehouse for which nothing resolves is refused, asking for a warehouse or company account.

**Porting notes**

- The warehouse map is cached for the request.

**Evidence** [stock_controller.py L327–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L327-L374) `StockController.get_inventory_account_dict`; [stock_controller.py L3644–3687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3644-L3687) `get_item_wise_inventory_account_map`; [stock_controller.py L314–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L314-L315) `StockController.use_item_inventory_account`; [__init__.py L20–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L20-L60) `get_warehouse_account_map`; [__init__.py L67–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L67-L114) `get_warehouse_account`; [stock_reconciliation.py L1336–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1336-L1336) `StockReconciliation.get_gl_entries`

---

<a id="e-stk-plan-378"></a>

### E-STK-PLAN-378 · Additional expense pair

`posting` · trigger `called-by:StockReconciliation.get_gl_entries` · applies to Stock Reconciliation · confidence high

Only with stock expense booking enabled and outside opening, sum changes per detail, round once at debit precision and skip zero, missing entries and nonstock items. Resolve both accounts together from item, replacing with group then brand while main account missing, then fill missing fields individually from company. Use row or company cost center and row or document project. Debit expenses added to stock and apply equal opposite debit to its contra account.

**Conditions**

- Only with stock expense booking enabled and outside opening, sum changes per detail, round once at debit precision and skip zero, missing entries and nonstock items.
- Resolve both accounts together from item, replacing with group then brand while main account missing, then fill missing fields individually from company.

**Steps**

1. Resolve both accounts together from item, replacing with group then brand while main account missing, then fill missing fields individually from company.
2. Use row or company cost center and row or document project.
3. Debit expenses added to stock and apply equal opposite debit to its contra account.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` activates the extra pair.

**Refused when**

- Either unresolved account requires company or item setup.
- A foreign currency account requires an exchange rate.

**Edge cases**

- Only with stock expense booking enabled and outside opening, sum changes per detail, round once at debit precision and skip zero, missing entries and nonstock items.

**Formula**

Signed amount equals rounded net stock value difference per detail.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expenses added to stock for positive change, contra for negative | Contra for positive change, expenses added to stock for negative | Net stock value change per nonopening detail rounded at debit precision in company currency. | Reverse existing voucher accounting entries on cancellation. |

**Evidence** [stock_reconciliation.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L74-L74) `<module>`; [stock_reconciliation.py L1336–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1336-L1336) `StockReconciliation.get_gl_entries`; [stock_controller.py L1146–1159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1146-L1159) `<module>`; [stock_controller.py L1161–1232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1161-L1232) `<module>`; [stock_controller.py L3691–3714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3691-L3714) `<module>`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `<module>`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `<module>`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `<module>`

---

<a id="e-stk-plan-379"></a>

### E-STK-PLAN-379 · GL currency and dimensions

`calculation` · trigger `called-by:StockReconciliation.get_gl_entries` · applies to Stock Reconciliation · confidence high

Resolve company fiscal year at posting date. Apply regional and application extensions, then scalar dimensions preferring truthy item values and finally explicit arguments. Accept company currency or explicit different document currency. For nonzero debit or credit missing its account amount copy company-currency amount unchanged or divide by conversion rate and round to two decimals for foreign currency. Transaction currency defaults to company, using account values when account matches explicit document currency and otherwise dividing base amounts by conversion rate default one without explicit precision.

**Conditions**

- For nonzero debit or credit missing its account amount copy company-currency amount unchanged or divide by conversion rate and round to two decimals for foreign currency.
- Transaction currency defaults to company, using account values when account matches explicit document currency and otherwise dividing base amounts by conversion rate default one without explicit precision.

**Steps**

1. Apply regional and application extensions, then scalar dimensions preferring truthy item values and finally explicit arguments.
2. Accept company currency or explicit different document currency.
3. For nonzero debit or credit missing its account amount copy company-currency amount unchanged or divide by conversion rate and round to two decimals for foreign currency.
4. Transaction currency defaults to company, using account values when account matches explicit document currency and otherwise dividing base amounts by conversion rate default one without explicit precision.

**Refused when**

- Overlapping fiscal years require company assignment.
- An unsupported account currency reports valid options.
- A foreign account without a rate is disallowed.

**Edge cases**

- A reconciliation carries no document currency field in what is cited here, so an inventory or difference account in a foreign currency fails the account currency check.

**Formula**

Foreign account value equals base value divided by exchange rate rounded to two places.

**Evidence** [stock_reconciliation.py L1336–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1336-L1336) `StockReconciliation.get_gl_entries`; [accounts_controller.py L1688–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1790) `<module>`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `<module>`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `<module>`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `<module>`

---

<a id="e-stk-plan-380"></a>

### E-STK-PLAN-380 · Item lifetime

`validation` · trigger `validate` · applies to Material Request, Stock Reconciliation · confidence high

Reload missing expiry or undefined disabled state. Reject actual expiration dates through today, exempting the all-zero sentinel, then reject disabled items. Reconciliation also verifies stock flag exactly one, reloading falsy flags, and disallows cancelled item masters.

**Conditions**

- Reached expiry reports the item and date.
- Disabled item is unavailable.
- Reconciliation requires stock classification.
- Cancelled items cannot be reconciled.

**Steps**

1. Reject actual expiration dates through today, exempting the all-zero sentinel, then reject disabled items.
2. Reconciliation also verifies stock flag exactly one, reloading falsy flags, and disallows cancelled item masters.

**Refused when**

- Reached expiry reports the item and date.
- Disabled item is unavailable.
- Reconciliation requires stock classification.
- Cancelled items cannot be reconciled.

**Evidence** [material_request.py L221–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L221-L221) `MaterialRequest.validate`; [stock_reconciliation.py L989–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L989-L1001) `StockReconciliation.validate_item`; [item.py L1559–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1585) `<module>`; [utils.py L54–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L62) `<module>`

---

<a id="e-stk-plan-381"></a>

### E-STK-PLAN-381 · Transfer allowance components

`calculation` · trigger `before_submit` · applies to Material Request · confidence high

For linked work order demand add process loss to target only under manufactured quantity completion. With no target change use raw requirement. Otherwise scale requirement by target over ordered output and for whole stock units round to nine places then take ceiling. Add extra percentage of original requirement after this adjustment.

**Conditions**

- For linked work order demand add process loss to target only under manufactured quantity completion.
- Otherwise scale requirement by target over ordered output and for whole stock units round to nine places then take ceiling.
- Add extra percentage of original requirement after this adjustment.

**Steps**

1. With no target change use raw requirement.
2. Otherwise scale requirement by target over ordered output and for whole stock units round to nine places then take ceiling.
3. Add extra percentage of original requirement after this adjustment.

**Settings**

- Manufacturing Settings `transfer_extra_materials_percentage` grants additional transfer.

**Edge cases**

- Otherwise scale requirement by target over ordered output and for whole stock units round to nine places then take ceiling.

**Formula**

Allowance equals adjusted requirement plus original requirement times `transfer_extra_materials_percentage` divided by 100.

**Evidence** [material_request.py L403–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L403-L413) `MaterialRequest.validate_pending_qty_in_work_order`; [work_order.py L229–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L229-L245) `<module>`; [work_order.py L3900–3908](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3900-L3908) `<module>`; [stock_entry.py L6559–6564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6559-L6564) `<module>`

---

<a id="e-stk-plan-382"></a>

### E-STK-PLAN-382 · Purchase budget routing

`validation` · trigger `on_submit` · applies to Material Request · confidence medium

When any submitted budget applies to Purchase requests, use document budget validation unless legacy mode is enabled. Legacy processing for submitted documents passes each row with document type, company and request schedule date as posting date for expense checks.

**Conditions**

- When any submitted budget applies to Purchase requests, use document budget validation unless legacy mode is enabled.
- Legacy processing for submitted documents passes each row with document type, company and request schedule date as posting date for expense checks.

**Settings**

- Accounts Settings `use_legacy_budget_controller` selects row mode.

**Open questions**

- Which fiscal and cumulative limits apply in the external budget controller?

**Evidence** [material_request.py L385–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L385-L388) `MaterialRequest.on_submit`; [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `<module>`

---

<a id="e-stk-plan-383"></a>

### E-STK-PLAN-383 · Sales picking percentage

`calculation` · trigger `called-by:PickList.update_sales_order_picking_status` · applies to Pick List · confidence high

For each locked sales order sum picked and ordered stock only for stock items or bundle parents. Compute percentage on original total if both sums are nonzero else zero. Increase permissible total by any configured percentage and persist original uncapped percentage without modifying timestamp when valid.

**Conditions**

- For each locked sales order sum picked and ordered stock only for stock items or bundle parents.
- Compute percentage on original total if both sums are nonzero else zero.
- Increase permissible total by any configured percentage and persist original uncapped percentage without modifying timestamp when valid.

**Steps**

1. Compute percentage on original total if both sums are nonzero else zero.
2. Increase permissible total by any configured percentage and persist original uncapped percentage without modifying timestamp when valid.

**Settings**

- Stock Settings `over_picking_allowance` increases aggregate ceiling.

**Refused when**

- An aggregate above allowance reports picked and maximum quantities.

**Formula**

`per_picked` equals total picked divided by total stock times 100.

**Evidence** [pick_list.py L628–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L628-L635) `PickList.update_sales_order_picking_status`; [sales_order.py L832–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L832-L858) `<module>`

**Tests cited** `TestPickList.test_over_allowance_picking`

---

<a id="e-stk-plan-384"></a>

### E-STK-PLAN-384 · Defaults of the reservation settings

`data-model` · trigger `called-by:StockReservationEntry.validate_voucher` · applies to Stock Reservation Entry · confidence high

Stock Settings `enable_stock_reservation` is off by default. `allow_partial_reservation` and `auto_reserve_serial_and_batch` are on by default and are shown only when reservation is enabled. The serial and batch picking order `pick_serial_and_batch_based_on` defaults to FIFO, with LIFO and Expiry as alternatives, and is shown and required when item serial and batch numbers and automatic outward bundle creation are both enabled.

**Settings**

- `enable_stock_reservation`, `allow_partial_reservation`, `auto_reserve_serial_and_batch` and `pick_serial_and_batch_based_on` in Stock Settings.

**Evidence** [stock_reservation_entry.py L95–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L95-L98) `StockReservationEntry.validate_voucher`; [stock_reservation_entry.py L405–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L405-L428) `StockReservationEntry.auto_reserve_serial_and_batch`; [stock_settings.json L329–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L329-L355) `<module>`; [stock_settings.json L364–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L364-L371) `<module>`

---

<a id="e-stk-plan-385"></a>

### E-STK-PLAN-385 · Stock controls at installation

`defaulting` · trigger `called-by:get_available_qty_to_reserve` · applies to Stock Reservation Entry, Stock Reconciliation, Pick List, Material Request · confidence high

Negative stock and suppression of batchwise valuation default off while legacy tracking fields default on. Transfer and picking allowance fields are nonnegative and declare no explicit initial percentage.

**Conditions**

- Negative stock and suppression of batchwise valuation default off while legacy tracking fields default on.

**Evidence** [stock_reservation_entry.py L913–926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L913-L926) `get_available_qty_to_reserve`; [stock_reconciliation.py L1125–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1125-L1131) `StockReconciliation.update_stock_ledger`; [stock_reconciliation.py L1926–1926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1926-L1926) `_get_stock_balance_for`; [stock_settings.json L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L165-L171) `<module>`; [stock_settings.json L276–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L276-L282) `<module>`; [stock_settings.json L411–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L411-L417) `<module>`; [stock_settings.json L433–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L433-L446) `<module>`

---

<a id="e-stk-plan-386"></a>

### E-STK-PLAN-386 · Check the count against the item master

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Before processing a conventional count, read the names of all Item masters matching the row codes. Compare the set of submitted codes to that result, including codes that occur on more than one line only once. An empty table skips this lookup.

**Conditions**

- The ordinary validation path calls the check before rounding and pruning.
- The table must contain rows for the lookup to run.

**Steps**

1. Compare the set of submitted codes to that result, including codes that occur on more than one line only once.
2. An empty table skips this lookup.

**Refused when**

- If any codes have no master, refuse the count and list the missing codes.

**Evidence** [stock_reconciliation.py L86–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L86-L86) `StockReconciliation.validate`; [stock_controller.py L257–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L257-L267) `<module>`

---

<a id="e-stk-plan-387"></a>

### E-STK-PLAN-387 · Set the accounting instant

`defaulting` · trigger `validate` · applies to Stock Reconciliation · confidence high

Both validation paths set the posting instant. When importing or restoring with a posting date, enable manual posting time. Unless manual time is enabled, overwrite both fields from the same current instant with microsecond time resolution. With manual time enabled, parse a supplied time and leave a missing time alone.

**Conditions**

- Import or restore enables manual time only with a supplied date.
- Automatic replacement requires a falsy `set_posting_time` flag.
- Time parsing requires manual mode and a nonempty time.

**Steps**

1. When importing or restoring with a posting date, enable manual posting time.
2. Unless manual time is enabled, overwrite both fields from the same current instant with microsecond time resolution.
3. With manual time enabled, parse a supplied time and leave a missing time alone.

**Refused when**

- If the time parser raises a value error, stop and report that the posting time is invalid.

**Evidence** [stock_reconciliation.py L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L93-L93) `StockReconciliation.validate`; [stock_reconciliation.py L130–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L130-L130) `StockReconciliation.validate_adjustment_entry`; [transaction_base.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L37-L50) `<module>`

---

<a id="e-stk-plan-388"></a>

### E-STK-PLAN-388 · Enforce enabled and indivisible units

`validation` · trigger `validate` · applies to Material Request, Pick List, Stock Reconciliation · confidence high

For each unit field collect distinct nonempty units from all children. Refuse disabled units before retrieving the cached subset marked `must_be_whole_number`. For each matching child skip falsy quantities and round each other quantity at its own field precision before testing equality with its integer conversion. Material Request checks transaction quantity and stock quantity in their respective units. Pick List checks transaction quantity and both stock and picked quantities on Pick List Item. Ordinary Stock Reconciliation checks the counted quantity in stock units.

**Conditions**

- Each invocation uses the specified unit field.
- Only enabled whole units trigger the fraction test.
- Only truthy quantities enter the numeric comparison.

**Steps**

1. Refuse disabled units before retrieving the cached subset marked `must_be_whole_number`.
2. For each matching child skip falsy quantities and round each other quantity at its own field precision before testing equality with its integer conversion.
3. Material Request checks transaction quantity and stock quantity in their respective units.
4. Pick List checks transaction quantity and both stock and picked quantities on Pick List Item.
5. Ordinary Stock Reconciliation checks the counted quantity in stock units.

**Refused when**

- A disabled unit stops validation with the names of the disabled units.
- A fractional result after rounding stops validation with row, amount and unit and explains the whole-unit restriction.

**Evidence** [stock_reconciliation.py L113–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L113-L113) `StockReconciliation.validate`; [pick_list.py L130–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L130-L131) `PickList.validate`; [material_request.py L197–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L197-L198) `MaterialRequest.validate`; [transaction_base.py L52–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L52-L53) `<module>`; [transaction_base.py L770–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L795) `<module>`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `<module>`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `<module>`

**Tests cited** `TestMaterialRequest.test_whole_number_stock_qty_must_not_be_fractional`, `TestPickList.test_whole_number_qty_must_not_be_fractional`

---

<a id="e-stk-plan-389"></a>

### E-STK-PLAN-389 · Distinguish existing and effective cost

`defaulting` · trigger `called-by:StockReconciliation.validate_rate_change_covers_stocked_warehouses` · applies to Stock Reconciliation · confidence high

Any submitted Item Standard Cost for this item and company counts as existing, even if dated in the future. For an effective rate additionally require an effective date no later than the posting date, defaulting to today when absent. Select one record by descending effective date then descending creation time. Return its numeric rate or null for no eligible record.

**Conditions**

- An existence check has no date limit.
- An effective lookup restricts the date and uses only submitted records.

**Steps**

1. For an effective rate additionally require an effective date no later than the posting date, defaulting to today when absent.
2. Select one record by descending effective date then descending creation time.
3. Return its numeric rate or null for no eligible record.

**Evidence** [stock_reconciliation.py L191–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L191-L196) `StockReconciliation.set_standard_cost_from_reconciliation`; [stock_reconciliation.py L342–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L342-L354) `StockReconciliation.validate_rate_change_covers_stocked_warehouses`; [item_standard_cost.py L345–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L377) `<module>`

---

<a id="e-stk-plan-390"></a>

### E-STK-PLAN-390 · Protect cost used elsewhere

`validation` · trigger `on_cancel` · applies to Stock Reconciliation · confidence high

While unwinding a reconciliation, leave a generated standard cost submitted if any uncancelled stock ledger entry exists for its item and company from the beginning of its effective day onward. Exclude entries with the linked revaluation voucher number if present. Check across all warehouses and stop at the first match.

**Conditions**

- The cost originated from this reconciliation and was created later.
- The cost must still be submitted and cancellation must not originate from the cost itself.
- The activity check includes the effective date.

**Steps**

1. Exclude entries with the linked revaluation voucher number if present.
2. Check across all warehouses and stop at the first match.

**Evidence** [stock_reconciliation.py L208–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L208-L233) `StockReconciliation.cancel_created_item_standard_cost`; [item_standard_cost.py L170–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L170-L194) `<module>`

---

<a id="e-stk-plan-391"></a>

### E-STK-PLAN-391 · Remove cancelled count tracking links

`state` · trigger `on_cancel` · applies to Stock Reconciliation · confidence high

For ordinary cancellations, scan available item, packed and supplied tables. Null populated batch numbers. For a selected bundle mark the bundle and all entries under that parent cancelled and clear the row link. Apply the same treatment to rejected bundles on the items table only. Clear a current bundle reference separately without applying that marking step to it.

**Conditions**

- The ordinary cancellation path reaches cleanup after reposting.
- Each update requires the corresponding link or batch number to be present.

**Steps**

1. Null populated batch numbers.
2. For a selected bundle mark the bundle and all entries under that parent cancelled and clear the row link.
3. Apply the same treatment to rejected bundles on the items table only.
4. Clear a current bundle reference separately without applying that marking step to it.

**Evidence** [stock_reconciliation.py L244–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L244-L256) `StockReconciliation.on_cancel`; [stock_controller.py L1362–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1362-L1399) `<module>`

**Tests cited** `TestStockReconciliation.test_sabb_cancel_on_stock_reco_cancellation`

---

<a id="e-stk-plan-392"></a>

### E-STK-PLAN-392 · Find the balance at count time

`integration` · trigger `called-by:StockReconciliation.get_balance_before_reconciliation` · applies to Stock Reconciliation · confidence high

Read the first uncancelled stock ledger row matching supplied item and warehouse with timestamp no later than the count. Sort descending by posting timestamp and then creation time and return an empty mapping on no match. For a missing time use midnight and for an absent date use midnight on 1900-01-01. This call supplies neither a row name to exclude nor a lock request.

**Conditions**

- Use the supplied posting timestamp when present, otherwise combine date and time.
- Only nonempty item and warehouse filters restrict the query.

**Steps**

1. Sort descending by posting timestamp and then creation time and return an empty mapping on no match.
2. For a missing time use midnight and for an absent date use midnight on 1900-01-01.
3. This call supplies neither a row name to exclude nor a lock request.

**Evidence** [stock_reconciliation.py L1139–1149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1139-L1149) `StockReconciliation.get_balance_before_reconciliation`; [stock_ledger.py L2829–2940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2940) `<module>`

---

<a id="e-stk-plan-393"></a>

### E-STK-PLAN-393 · Reconstruct future batch balances

`calculation` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

For each linked current bundle combine submitted uncancelled movements for its item, warehouse and distinct nonempty batches. Include inward and outward bundle children except Pick List, plus stock ledger rows with non-null batch and null bundle. Sum each source by batch strictly before the bundle instant, or start empty if undated. Lock subsequent rows including the instant, or all rows if undated. For bundle children prefer creation time from the locked uncancelled ledger row for that parent. Merge by ascending posting timestamp then creation and accumulate unrounded movements.

**Conditions**

- The count has a current bundle.
- A dated bundle splits history strictly before the instant from movements at or after it.
- The prior grouped sums request locks only on MariaDB.
- The adjustment branch exits before the current bundle checks.

**Steps**

1. Include inward and outward bundle children except Pick List, plus stock ledger rows with non-null batch and null bundle.
2. Sum each source by batch strictly before the bundle instant, or start empty if undated.
3. Lock subsequent rows including the instant, or all rows if undated.
4. For bundle children prefer creation time from the locked uncancelled ledger row for that parent.
5. Merge by ascending posting timestamp then creation and accumulate unrounded movements.

**Refused when**

- A negative rounded balance during replay invokes the batch restriction in [E-STK-PLAN-394](/kb/rules/e-stk-plan-4/#e-stk-plan-394).

**Porting notes**

- The timestamp used for tie breaking can differ from the creation time of a draft bundle.

**Formula**

Batch balance equals prior bundle quantity plus prior ledger movement plus the running sum of both sources from the cutoff.

**Evidence** [stock_reconciliation.py L167–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L167-L173) `StockReconciliation.validate_future_batch_quantity`; [serial_and_batch_bundle.py L2241–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2241-L2287) `<module>`; [serial_and_batch_bundle.py L2289–2369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2289-L2369) `<module>`; [stock_reconciliation.py L152–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L165) `StockReconciliation.on_submit`

**Tests cited** `TestStockReconciliation.test_backdated_reconciliation_cannot_take_batch_qty_a_later_entry_used`

---

<a id="e-stk-plan-394"></a>

### E-STK-PLAN-394 · Refuse a later batch deficit

`validation` · trigger `on_submit` · applies to Stock Reconciliation · confidence high

Only batch-tracked current bundles perform this test. Check after every replayed movement and again at the end for each entry, treating missing final balances as zero. Compare the balance rounded at Serial and Batch Entry quantity precision with zero. A batch override permits a negative result, otherwise use Stock Settings `allow_negative_stock_for_batch`, which defaults off.

**Conditions**

- A current bundle must have batch tracking.
- The replay check uses movements at or after the bundle timestamp or all movements when it is missing.
- A balance must round below zero and neither override may permit the deficit.
- The ordinary submission path has already written stock movements.

**Steps**

1. Check after every replayed movement and again at the end for each entry, treating missing final balances as zero.
2. Compare the balance rounded at Serial and Batch Entry quantity precision with zero.
3. A batch override permits a negative result, otherwise use Stock Settings `allow_negative_stock_for_batch`, which defaults off.

**Settings**

- Batch and Stock Settings `allow_negative_stock_for_batch` each independently allow a deficit.

**Refused when**

- A negative running balance identifies the batch, item, warehouse, failing time and absolute rounded shortage and asks for additional stock.
- A negative final balance likewise refuses the count with the amount needed to clear the shortage.

**Evidence** [stock_reconciliation.py L167–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L167-L173) `StockReconciliation.validate_future_batch_quantity`; [serial_and_batch_bundle.py L2161–2171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2161-L2171) `<module>`; [serial_and_batch_bundle.py L2210–2263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2210-L2263) `<module>`; [serial_and_batch_bundle.py L2964–2974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2964-L2974) `<module>`; [stock_settings.json L507–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L507-L513) `<module>`; [stock_reconciliation.py L152–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L152-L165) `StockReconciliation.on_submit`

**Tests cited** `TestStockReconciliation.test_backdated_reconciliation_cannot_take_batch_qty_a_later_entry_used`

---

<a id="e-stk-plan-395"></a>

### E-STK-PLAN-395 · Stop held or closed sales references

`validation` · trigger `validate` · applies to Material Request · confidence high

Collect the linked Sales Orders from request items, skipping blank references. With any links present, load statuses in one query for distinct names. Report each Closed or On Hold order just once, preserving first occurrence order. Missing records do not fail this particular status check.

**Conditions**

- There must be at least one linked order.
- Only Closed and On Hold contribute to the error list.

**Steps**

1. With any links present, load statuses in one query for distinct names.
2. Report each Closed or On Hold order just once, preserving first occurrence order.
3. Missing records do not fail this particular status check.

**Refused when**

- If the list is nonempty, stop validation with all offending order names and their statuses.

**Evidence** [material_request.py L195–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L195-L195) `MaterialRequest.validate`; [stock_controller.py L2859–2894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2894) `<module>`

---

<a id="e-stk-plan-396"></a>

### E-STK-PLAN-396 · Compare supplied references with master rows

`validation` · trigger `validate` · applies to Material Request, Pick List · confidence high

Inspect linked child rows, collecting each referenced name once for lookup by reference type. Compare nonblank saved values only. For both documents compare Sales Order company against the header. For Material Request also compare every linked Sales Order Item against its referencing row by item code, unit and factor. A return skips both unit and factor comparisons. The request explicitly allows the same order detail on multiple rows.

**Conditions**

- Only children with the relevant reference participate.
- The master field must be neither null nor empty and must be outside the return exclusions.

**Steps**

1. Compare nonblank saved values only.
2. For both documents compare Sales Order company against the header.
3. For Material Request also compare every linked Sales Order Item against its referencing row by item code, unit and factor.
4. A return skips both unit and factor comparisons.
5. The request explicitly allows the same order detail on multiple rows.

**Refused when**

- A reference missing from the lookup stops validation with its type and name.
- An unequal applicable value fails the corresponding field comparison.

**Evidence** [material_request.py L130–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L130-L144) `MaterialRequest.validate_with_previous_doc`; [material_request.py L196–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L196-L196) `MaterialRequest.validate`; [pick_list.py L136–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L136-L136) `PickList.validate`; [pick_list.py L288–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L288-L298) `PickList.validate_with_previous_doc`; [transaction_base.py L108–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L168) `<module>`

**Tests cited** `TestMaterialRequest.test_item_change_on_sales_order_row_is_blocked`

---

<a id="e-stk-plan-397"></a>

### E-STK-PLAN-397 · Decide which adjustment groups need a reset

`validation` · trigger `validate` · applies to Stock Reconciliation · confidence high

For report adjustments read exact item and warehouse pairs in groups of 100. Select uncancelled stock ledger entries through the cutoff date in item, warehouse, timestamp and creation order. Within each pair exclude later timestamps and this voucher before replaying the remaining entries using the first entry's company. Compare the final ledger quantity and value against the replayed quantity and carried value. Both absolute gaps must be strictly below their respective tolerances to count as already correct.

**Conditions**

- Only pairs with ledger history through the cutoff yield a plan.
- A group needs a reset when either gap reaches its tolerance.

**Steps**

1. Select uncancelled stock ledger entries through the cutoff date in item, warehouse, timestamp and creation order.
2. Within each pair exclude later timestamps and this voucher before replaying the remaining entries using the first entry's company.
3. Compare the final ledger quantity and value against the replayed quantity and carried value.
4. Both absolute gaps must be strictly below their respective tolerances to count as already correct.

**Settings**

- System Settings `float_precision` sets quantity tolerance with fallback 3.

**Refused when**

- A missing plan refuses the adjustment because the pair lacks transactions at the cutoff.
- An already correct group or a plan with another disqualifying reason stops validation with the reason.

**Formula**

Each tolerance equals ten raised to the negative precision. Quantity uses System Settings `float_precision` or 3 when falsy, and value uses the stock ledger stock value field precision.

**Evidence** [stock_reconciliation.py L132–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L132-L132) `StockReconciliation.validate_adjustment_entry`; [valuation_adjustment.py L104–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L104-L131) `<module>`; [valuation_adjustment.py L377–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L377-L401) `<module>`; [expected_valuation.py L93–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L93-L93) `<module>`; [expected_valuation.py L430–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L430-L471) `<module>`; [expected_valuation.py L654–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L654-L665) `<module>`; [expected_valuation.py L857–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L857-L885) `<module>`; [utils.py L957–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L957-L958) `<module>`

---

<a id="e-stk-plan-398"></a>

### E-STK-PLAN-398 · Convert replayed holdings to adjustment rows

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Use a single pool layer at the effective posting-date rate for Standard Cost, the stored sequence for a queue pool, or one layer at the pool rate otherwise. Keep only absolute layer quantities at least the quantity tolerance. Group individually valued serials by ascending rate and sort identifiers within each group. Then append individually valued batches in batch order for quantities at least tolerance. Append the distributed pool layers last and substitute a single zero quantity and zero rate row if nothing remains.

**Conditions**

- The group requires correction.
- The target may have neither unreceived issues of serials nor batch lots more negative than the quantity tolerance.
- No retained pool layer may be negative.

**Steps**

1. Keep only absolute layer quantities at least the quantity tolerance.
2. Group individually valued serials by ascending rate and sort identifiers within each group.
3. Then append individually valued batches in batch order for quantities at least tolerance.
4. Append the distributed pool layers last and substitute a single zero quantity and zero rate row if nothing remains.

**Refused when**

- Serials issued before receipt or batch quantities below the negative tolerance invalidate the plan as a tracking shortage.
- Any retained negative layer invalidates the plan because negative stock cannot be counted in.
- The validator refuses an invalid or missing plan for that item and warehouse.

**Formula**

A serial group uses its count at the common rate. Each qualifying batch uses its value divided by its quantity.

**Evidence** [stock_reconciliation.py L132–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L132-L132) `StockReconciliation.validate_adjustment_entry`; [valuation_adjustment.py L134–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L134-L183) `<module>`; [valuation_adjustment.py L387–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L387-L401) `<module>`

---

<a id="e-stk-plan-399"></a>

### E-STK-PLAN-399 · Recover tracked lots for a reset

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Through the posting instant read submitted uncancelled bundle children for the pair except Pick List and POS Invoice, ordered by posting time then creation. Next read uncancelled stock ledger rows with missing or blank bundle and a nonempty batch or non-null serial text, without explicit ordering. Exclude the supplied voucher from both. Accumulate quantity for each serial, and both quantity and value change for each batch. For pooled serialized stock include one unit for each positive serial balance. For batch-only stock include quantities at least tolerance when standard valuation applies or the batch is outside individual valuation.

**Conditions**

- Skip untracked items.
- Serials enter the pool when all stock is pooled or Standard Cost applies.
- Individually valued serials yield no pooled lots.

**Steps**

1. Next read uncancelled stock ledger rows with missing or blank bundle and a nonempty batch or non-null serial text, without explicit ordering.
2. Exclude the supplied voucher from both.
3. Accumulate quantity for each serial, and both quantity and value change for each batch.
4. For pooled serialized stock include one unit for each positive serial balance.
5. For batch-only stock include quantities at least tolerance when standard valuation applies or the batch is outside individual valuation.

**Formula**

For bundle rows add signed child quantities. Each legacy serial contributes one for a positive movement and negative one otherwise. Legacy batch quantity uses the actual movement.

**Evidence** [stock_reconciliation.py L132–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L132-L132) `StockReconciliation.validate_adjustment_entry`; [valuation_adjustment.py L186–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L186-L215) `<module>`; [valuation_adjustment.py L247–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L247-L304) `<module>`; [serial_batch_bundle.py L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L40-L40) `<module>`

---

<a id="e-stk-plan-400"></a>

### E-STK-PLAN-400 · Distribute pooled stock across layers

`calculation` · trigger `validate` · applies to Stock Reconciliation · confidence high

Consume eligible lots in encounter order for each layer while the remaining layer quantity is at least the tolerance. For batches emit each share at the layer rate. For serials collect the identifiers and emit one row per layer using their count at that rate. Emit a row without tracking for any remaining layer quantity at least the tolerance.

**Conditions**

- The layer has a quantity at least equal to the tolerance.
- Each allocation requires a remaining lot.
- Remove the first lot once its remaining quantity falls below the tolerance.

**Steps**

1. For batches emit each share at the layer rate.
2. For serials collect the identifiers and emit one row per layer using their count at that rate.
3. Emit a row without tracking for any remaining layer quantity at least the tolerance.

**Formula**

Each take equals the smaller of layer remainder and first lot remainder. Subtract it from both before repeating.

**Evidence** [stock_reconciliation.py L132–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L132-L132) `StockReconciliation.validate_adjustment_entry`; [valuation_adjustment.py L161–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L161-L167) `<module>`; [valuation_adjustment.py L218–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L218-L244) `<module>`

---

<a id="e-stk-plan-401"></a>

### E-STK-PLAN-401 · Resolve serial membership at a historical instant

`calculation` · trigger `called-by:StockReconciliation.get_serial_nos_in_stock` · applies to Stock Reconciliation · confidence high

Without requested serials return an empty set. Otherwise read distinct uncancelled ledger movements for the item and warehouse through posting time excluding this voucher, ordered by timestamp then creation. Match requested serials through bundle children or escaped complete lines of legacy serial text. Count submitted nonempty selected serials of each referenced bundle or parse legacy identifiers for unbundled rows. Return names with positive counts, using an empty exclusion list here.

**Conditions**

- Only populated serial identifiers are requested.
- A dated count includes entries at the same timestamp unless excluded by voucher.
- An empty list of bundle names skips child lookup.

**Steps**

1. Otherwise read distinct uncancelled ledger movements for the item and warehouse through posting time excluding this voucher, ordered by timestamp then creation.
2. Match requested serials through bundle children or escaped complete lines of legacy serial text.
3. Count submitted nonempty selected serials of each referenced bundle or parse legacy identifiers for unbundled rows.
4. Return names with positive counts, using an empty exclusion list here.

**Porting notes**

- Legacy lookups divide regular expressions into groups by encoded byte length.

**Formula**

Add one per occurrence for positive movement and subtract one per occurrence otherwise.

**Evidence** [stock_reconciliation.py L636–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L636-L655) `StockReconciliation.get_serial_nos_in_stock`; [serial_and_batch_bundle.py L3389–3439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3389-L3439) `<module>`; [serial_and_batch_bundle.py L4293–4385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4293-L4385) `<module>`

**Tests cited** `TestStockReconciliation.test_serial_nos_scoped_to_selected_batch`

---

<a id="e-stk-plan-402"></a>

### E-STK-PLAN-402 · Identify outstanding reserved serials

`integration` · trigger `called-by:get_available_serial_nos_to_reserve` · applies to Stock Reservation Entry, Pick List · confidence high

Join submitted Serial and Batch reservations for the item to their entries by parent name. Exclude Closed parents and require delivered quantity strictly below the respective reserved or child quantity at both levels. Return serial and voucher identity and detail by child index. Reservation selection passes a warehouse and an exclusion list of reservation names containing the supplied exception. Pick selection supplies only item and then removes vouchers it owns from this exclusion set.

**Conditions**

- Only tracked reservations outside Closed with unused quantity on both parent and child qualify.
- A supplied warehouse list restricts membership, while a single nonempty warehouse requires equality.
- Apply a nonempty exclusion list to reservation names.

**Steps**

1. Exclude Closed parents and require delivered quantity strictly below the respective reserved or child quantity at both levels.
2. Return serial and voucher identity and detail by child index.
3. Reservation selection passes a warehouse and an exclusion list of reservation names containing the supplied exception.
4. Pick selection supplies only item and then removes vouchers it owns from this exclusion set.

**Evidence** [stock_reservation_entry.py L953–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L953-L971) `get_available_serial_nos_to_reserve`; [pick_list.py L1622–1627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1622-L1627) `remove_serial_nos_reserved_for_others`; [serial_and_batch_bundle.py L3629–3663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3629-L3663) `<module>`

---

<a id="e-stk-plan-403"></a>

### E-STK-PLAN-403 · Order serial candidates before the second exclusion

`integration` · trigger `called-by:get_available_serial_nos_to_reserve` · applies to Stock Reservation Entry · confidence high

For the undated reservation lookup read Serial No records by item and warehouse. With no specific warehouse require a non-null warehouse. The call supplies no owning voucher context, so remove other reservations' serials and outstanding point of sale holds. Request serial, warehouse and optionally batch, ordered by creation then name ascending. Lock the result, starting at zero with a default ceiling of 10000000 before the additional exclusion in [E-STK-PLAN-250](/kb/rules/e-stk-plan-3/#e-stk-plan-250).

**Conditions**

- This lookup supplies neither a quantity nor a posting timestamp or picking order.
- It does not request inclusion of reserved stock.
- Return batch only for batch tracking.

**Steps**

1. With no specific warehouse require a non-null warehouse.
2. The call supplies no owning voucher context, so remove other reservations' serials and outstanding point of sale holds.
3. Request serial, warehouse and optionally batch, ordered by creation then name ascending.
4. Lock the result, starting at zero with a default ceiling of 10000000 before the additional exclusion in [E-STK-PLAN-250](/kb/rules/e-stk-plan-3/#e-stk-plan-250).

**Evidence** [stock_reservation_entry.py L953–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L953-L971) `get_available_serial_nos_to_reserve`; [serial_and_batch_bundle.py L3140–3176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3176) `<module>`; [serial_and_batch_bundle.py L3193–3209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3193-L3209) `<module>`; [serial_and_batch_bundle.py L3229–3236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3229-L3236) `<module>`; [serial_and_batch_bundle.py L3298–3347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3298-L3347) `<module>`; [serial_and_batch_bundle.py L3442–3454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3442-L3454) `<module>`; [serial_and_batch_bundle.py L3613–3626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3613-L3626) `<module>`

---

<a id="e-stk-plan-404"></a>

### E-STK-PLAN-404 · Subtract point of sale serial holds

`calculation` · trigger `called-by:get_available_serial_nos_to_reserve` · applies to Stock Reservation Entry · confidence high

For non-stock-level selection find submitted nonreturn POS Invoice items for this code without a consolidated invoice, excluding ignored parents. Map bundle names to child identities and collect serials from submitted bundle data. When there is no bundle link anywhere in the result, return no holds even for rows with legacy serial text. Otherwise append parsed legacy text as well. Deduct returned serial occurrences by original invoice and child and exclude identifiers with a positive remaining count.

**Conditions**

- Point of sale checks run outside stock level mode.
- Without mapped bundle names the collector returns early.
- If the caller checks specific serials, restrict the rows and identifiers before counting returns.

**Steps**

1. Map bundle names to child identities and collect serials from submitted bundle data.
2. When there is no bundle link anywhere in the result, return no holds even for rows with legacy serial text.
3. Otherwise append parsed legacy text as well.
4. Deduct returned serial occurrences by original invoice and child and exclude identifiers with a positive remaining count.

**Formula**

The hold count for each serial equals its occurrence count less its returned count, retaining only positive results.

**Evidence** [stock_reservation_entry.py L953–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L953-L971) `get_available_serial_nos_to_reserve`; [serial_and_batch_bundle.py L3199–3201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3199-L3201) `<module>`; [serial_and_batch_bundle.py L3507–3589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3507-L3589) `<module>`

---

<a id="e-stk-plan-405"></a>

### E-STK-PLAN-405 · Open the work order reservation dialogue

`integration` · trigger `client` · applies to Work Order, Stock Reservation Entry · confidence high

A submitted Work Order with `reserve_stock` offers reservation of required items only outside Closed and Completed, when some positive requirement remains after coverage and either transfer is skipped or production quantity exceeds material transferred for manufacturing. Offer release and the reserved stock view independently if any required row has positive stock reserved. No controls are added by this routine without submission and the reservation flag.

**Conditions**

- The document must be submitted with `reserve_stock`.
- Creation also requires the status, remaining requirement and transfer checks.
- Release and reporting each require positive reserved stock on some row.

**Steps**

1. Offer release and the reserved stock view independently if any required row has positive stock reserved.
2. No controls are added by this routine without submission and the reservation flag.

**Formula**

The open requirement equals required quantity less subcontracted stock less the greater of transferred stock and reserved plus consumed stock, rounded at row requirement precision.

**Evidence** [stock_reservation.js L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L4-L22) `<module>`; [stock_reservation.js L189–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L189-L199) `<module>`; [work_order.js L280–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L280-L292) `<module>`; [work_order.js L1006–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1006-L1033) `<module>`

---

<a id="e-stk-plan-406"></a>

### E-STK-PLAN-406 · Open the production plan reservation dialogue

`integration` · trigger `client` · applies to Production Plan, Stock Reservation Entry · confidence high

On submitted Production Plans with `reserve_stock`, consider subassemblies and raw materials separately. Offer reservation where some row has numeric required quantity above reserved stock, using `required_qty` on subassemblies and `required_bom_qty` on raw materials. Offer release and the corresponding report when any row in that table has positive reserved stock. Creation and reporting pass the table name, while release passes only the form.

**Conditions**

- The plan must be submitted and `reserve_stock` enabled.
- Creation tests demand above coverage separately per table.
- Release and reporting test positive reserved stock per table.

**Steps**

1. Offer reservation where some row has numeric required quantity above reserved stock, using `required_qty` on subassemblies and `required_bom_qty` on raw materials.
2. Offer release and the corresponding report when any row in that table has positive reserved stock.
3. Creation and reporting pass the table name, while release passes only the form.

**Edge cases**

- Release for sub-assemblies or raw materials passes no table, so the dialogue lists reservations from both.
- The button test compares requirement with reserved stock only, while the dialogue also deducts delivered quantity when nothing is reserved, so the dialogue can open with no rows.

**Evidence** [stock_reservation.js L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L4-L22) `<module>`; [stock_reservation.js L24–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L24-L43) `<module>`; [production_plan.js L269–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.js#L269-L333) `<module>`; [stock_reservation.js L148–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L148-L187) `<module>`; [stock_reservation.js L229–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L229-L242) `<module>`

---

<a id="e-stk-plan-407"></a>

### E-STK-PLAN-407 · Lock existing bins before stock actions

`automation` · trigger `called-by:StockController.run_before_save_methods` · applies to Stock Reconciliation, Stock Entry, Delivery Note, Sales Invoice, Purchase Receipt · confidence high

Before inherited save processing, a stock controller acting on submission or cancellation locks existing Bins for stock-updating vouchers. POS Invoice is exempt. Otherwise a missing `update_stock` field means stock updates apply, and a present field must be truthy. Pair each raw material or fallback item in item, packed, supplied and stock rows with every nonempty header and row warehouse. Deduplicate pairs, resolve names by sorted pair membership, then lock those names in ascending order. Empty inputs or no matches require no lock.

**Conditions**

- Only submission and cancellation participate.
- Only pairs with both item and warehouse participate.
- A MariaDB connection alone uses the statement-specific timeout.

**Steps**

1. Read the header fields `set_warehouse`, `set_target_warehouse`, `set_from_warehouse`, `rejected_warehouse`, `supplier_warehouse`, `from_warehouse` and `to_warehouse`.
2. Union these with warehouse, `s_warehouse`, `t_warehouse`, `rejected_warehouse`, `target_warehouse` and `from_warehouse` on each row.
3. Select existing Bin names and lock by name in a separate query.

**Settings**

- MariaDB uses the integer site setting `bin_lock_wait_timeout` or 600 when falsy.

**Porting notes**

- The initial name lookup cannot lock pairs missing at that instant.

**Evidence** [stock_reconciliation.py L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L44-L44) `<module>`; [stock_controller.py L115–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L115-L135) `<module>`; [stock_controller.py L2404–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2404-L2430) `<module>`; [utils.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L23-L23) `<module>`; [utils.py L331–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L331-L356) `<module>`

---

<a id="e-stk-plan-408"></a>

### E-STK-PLAN-408 · Refresh a reposted count under lock

`automation` · trigger `called-by:update_outgoing_rate_on_transaction` · applies to Stock Reconciliation · confidence high

For a Stock Reconciliation ledger entry, the outgoing rate dispatcher locks the reconciliation and refreshes its figures for the ledger detail under [E-STK-PLAN-197](/kb/rules/e-stk-plan-2/#e-stk-plan-197) only when the dispatcher arguments lack a truthy `sle_id`. It returns from the reconciliation branch even when it skips the refresh. Unlike the movement calculation that follows, this test does not require nonzero movement.

**Conditions**

- The ledger voucher type must be Stock Reconciliation.
- A truthy `sle_id` suppresses the refresh.

**Steps**

1. It returns from the reconciliation branch even when it skips the refresh.
2. Unlike the movement calculation that follows, this test does not require nonzero movement.

**Evidence** [stock_reconciliation.py L1437–1453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1437-L1453) `StockReconciliation.recalculate_difference_amount_from_ledger`; [stock_ledger.py L2292–2300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2292-L2300) `<module>`; [stock_ledger.py L2426–2433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2426-L2433) `<module>`; [stock_ledger.py L2302–2303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2302-L2303) `<module>`

**Tests cited** `TestStockReconciliation.test_difference_amount_synced_with_gl_after_repost_batched`

---

<a id="e-stk-plan-409"></a>

### E-STK-PLAN-409 · Refresh picks from downstream vouchers

`automation` · trigger `on_submit` · applies to Pick List, Delivery Note, Sales Invoice, Stock Entry · confidence high

On submit or cancel of a Delivery Note, or of a Sales Invoice that updates stock, collect distinct nonblank pick references from item rows. Recalculate bundle delivery, status and work order picks once for each list as in [E-STK-PLAN-112](/kb/rules/e-stk-plan-1/#e-stk-plan-112). On Stock Entry submission or cancellation use its single header link and refresh quantities before passing that list to the same routine. A missing reference leaves the list untouched.

**Conditions**

- For invoices `update_stock` must equal 1.
- Sales documents require a nonempty item reference and stock entries a nonempty header reference.

**Steps**

1. Recalculate bundle delivery, status and work order picks once for each list as in [E-STK-PLAN-112](/kb/rules/e-stk-plan-1/#e-stk-plan-112).
2. On Stock Entry submission or cancellation use its single header link and refresh quantities before passing that list to the same routine.
3. A missing reference leaves the list untouched.

**Evidence** [pick_list.py L1218–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1223) `update_pick_list_status`; [delivery_note.py L502–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L502-L502) `<module>`; [delivery_note.py L510–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L510-L513) `<module>`; [delivery_note.py L541–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L541-L541) `<module>`; [delivery_note.py L554–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L554-L558) `<module>`; [sales_invoice.py L563–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L563-L563) `<module>`; [sales_invoice.py L614–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L614-L616) `<module>`; [sales_invoice.py L732–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L732-L732) `<module>`; [sales_invoice.py L761–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L761-L764) `<module>`; [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `<module>`; [stock_entry.py L813–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L813) `<module>`; [stock_entry.py L832–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L832-L832) `<module>`; [stock_entry.py L852–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L852-L852) `<module>`; [stock_entry.py L859–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L859-L859) `<module>`; [stock_entry.py L6145–6151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6145-L6151) `<module>`

**Tests cited** `TestPickList.test_bundle_delivery_from_pick_list_keeps_the_picked_batch`

---

<a id="e-stk-plan-410"></a>

### E-STK-PLAN-410 · Copy only the tracking balance to a delivery

`calculation` · trigger `validate` · applies to Pick List, Delivery Note, Sales Invoice · confidence high

For a Delivery Note or Sales Invoice row with list and pick detail references, no legacy fields and no existing bundle, find a bundle by item, Pick List type, list and detail. A false stock update flag skips copying, with the flag defaulting true when absent. If found, duplicate outward for the target warehouse without saving yet. From earlier movements in [E-STK-PLAN-139](/kb/rules/e-stk-plan-2/#e-stk-plan-139) remove exact matching serials and deduct nonserial batch amounts in entry order. Remove zero batch rows, save the result and assign its name before packing.

**Conditions**

- A selected list and detail, stock movement, no legacy mode and an empty target bundle are required.
- Only matching source bundles trigger copying.
- Only movements with a batch and no serial contribute to the quantity pool.

**Steps**

1. A false stock update flag skips copying, with the flag defaulting true when absent.
2. If found, duplicate outward for the target warehouse without saving yet.
3. From earlier movements in [E-STK-PLAN-139](/kb/rules/e-stk-plan-2/#e-stk-plan-139) remove exact matching serials and deduct nonserial batch amounts in entry order.
4. Remove zero batch rows, save the result and assign its name before packing.

**Formula**

For each batch sum absolute moved quantities. Deduct the lesser of remaining moved amount and absolute row quantity from both, rounding the row remainder at row quantity precision.

**Evidence** [pick_list.py L2164–2201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2164-L2201) `get_moved_entries`; [delivery_note.py L327–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L327-L329) `<module>`; [sales_invoice.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L428-L431) `<module>`; [selling_controller.py L1403–1434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1403-L1434) `<module>`; [selling_controller.py L1444–1465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1444-L1465) `<module>`

**Tests cited** `TestPickList.test_next_delivery_from_pick_list_copies_only_undelivered_batch_qty_of_its_bundle`, `TestPickList.test_sales_invoice_from_pick_list_copies_serial_and_batch_bundle`

---

<a id="e-stk-plan-411"></a>

### E-STK-PLAN-411 · Persist recalculated status and history

`state` · trigger `called-by:MaterialRequest.update_status` · applies to Material Request · confidence high

Skip new records after setting amendments to Draft. For an existing request remember the old status, apply a truthy candidate in memory, then evaluate the status table in reverse declaration order. Only a computed result different from the original creates a status write. Record a label comment before the write except for Cancelled, Partially Ordered, Ordered, Issued and Transferred. With an unchanged result this routine does not restore the former in-memory value over a supplied candidate.

**Conditions**

- New documents take the early exit.
- A candidate replaces the current value only when truthy.
- The computed status must differ from the original for a history entry or database write.
- The update flag enables persistence, with timestamp changes enabled by default.

**Steps**

1. For an existing request remember the old status, apply a truthy candidate in memory, then evaluate the status table in reverse declaration order.
2. Only a computed result different from the original creates a status write.
3. Record a label comment before the write except for Cancelled, Partially Ordered, Ordered, Issued and Transferred.
4. With an unchanged result this routine does not restore the former in-memory value over a supplied candidate.

**Evidence** [material_request.py L390–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L390-L391) `MaterialRequest.before_save`; [material_request.py L393–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L393-L396) `MaterialRequest.before_submit`; [material_request.py L415–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L415-L419) `MaterialRequest.before_cancel`; [material_request.py L428–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L428-L431) `MaterialRequest.update_status`; [status_updater.py L215–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L235) `<module>`; [status_updater.py L255–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L255-L281) `<module>`

**Tests cited** `TestMaterialRequest.test_mr_changes_from_stopped_to_pending_after_reopen`, `TestMaterialRequest.test_mr_changes_from_pending_to_cancelled_after_cancel`, `TestMaterialRequest.test_stopped_mr_changes_to_pending_after_reopen`, `TestMaterialRequest.test_pending_mr_changes_to_stopped_after_stop`

---

<a id="e-stk-plan-412"></a>

### E-STK-PLAN-412 · Rebuild linked child counters from stored rows

`calculation` · trigger `called-by:update_prevdoc_status` · applies to Material Request, Pick List, Sales Order Item, Packed Item, Material Request Item · confidence high

On request or pick submission and cancellation, update quantities before checking limits. For each matching source child with a nonempty detail link recompute the target from all matching submitted rows. Additionally include the current parent during submission even if a child status is stale, and exclude it in all other states. Write directly by target name, stamping the current user and time unless modification tracking is disabled. These mappings specify neither extra rounding nor a conversion divisor nor a parent percentage field.

**Conditions**

- The child type must match the configured source and the join value must be truthy.
- Use the current parent inclusion exception only for submitted status.
- A missing aggregate becomes zero.

**Steps**

1. For each matching source child with a nonempty detail link recompute the target from all matching submitted rows.
2. Additionally include the current parent during submission even if a child status is stale, and exclude it in all other states.
3. Write directly by target name, stamping the current user and time unless modification tracking is disabled.
4. These mappings specify neither extra rounding nor a conversion divisor nor a parent percentage field.

**Formula**

Sum request `stock_qty` into `requested_qty` on the referenced sales or packed row. Sum `picked_qty` on Pick List Item into `picked_qty` on the referenced Material Request Item.

**Evidence** [material_request.py L102–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L102-L125) `MaterialRequest.__init__`; [material_request.py L384–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L384-L384) `MaterialRequest.on_submit`; [material_request.py L466–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L466-L466) `MaterialRequest.on_cancel`; [pick_list.py L95–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L95-L109) `PickList.__init__`; [pick_list.py L413–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L413-L413) `PickList.on_submit`; [pick_list.py L493–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L493-L493) `PickList.on_cancel`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `<module>`; [status_updater.py L634–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L634-L726) `<module>`; [status_updater.py L832–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L832-L839) `<module>`

**Tests cited** `TestMaterialRequest.test_subcontracting_requested_qty_from_sales_order`, `TestMaterialRequest.test_mr_pick_list_qty_validation`, `TestMaterialRequest.test_manufacture_request_from_sales_order_updates_requested_qty`

---

<a id="e-stk-plan-413"></a>

### E-STK-PLAN-413 · Check the sign of each child quantity

`validation` · trigger `called-by:update_prevdoc_status` · applies to Material Request, Pick List · confidence high

For each configured previous-document link with a reference field, inspect all children having a quantity, including rows without a linked detail. A nonreturn permits positive or zero quantities and a return permits negative or zero quantities. The Pick List exemption from overflow validation does not suppress this earlier sign check.

**Conditions**

- The mapping has a reference field.
- The child exposes a quantity field.
- The return flag selects the permitted sign.

**Steps**

1. A nonreturn permits positive or zero quantities and a return permits negative or zero quantities.
2. The Pick List exemption from overflow validation does not suppress this earlier sign check.

**Refused when**

- A negative quantity outside a return identifies the item and asks for positive quantity.
- A positive quantity on a return identifies the item and asks for negative quantity.

**Evidence** [material_request.py L102–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L102-L125) `MaterialRequest.__init__`; [material_request.py L384–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L384-L384) `MaterialRequest.on_submit`; [material_request.py L466–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L466-L466) `MaterialRequest.on_cancel`; [pick_list.py L95–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L95-L109) `PickList.__init__`; [pick_list.py L413–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L413-L413) `PickList.on_submit`; [pick_list.py L493–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L493-L493) `PickList.on_cancel`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `<module>`; [status_updater.py L283–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L313) `<module>`; [status_updater.py L332–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L332-L344) `<module>`; [status_updater.py L363–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L363-L363) `<module>`

---

<a id="e-stk-plan-414"></a>

### E-STK-PLAN-414 · Select linked order rows subject to the request ceiling

`validation` · trigger `called-by:update_prevdoc_status` · applies to Material Request, Pick List · confidence high

Requests check the updated requested stock against sales detail stock or packed quantity. Collect linked source rows, separating references carrying a subcontract Production Plan Sub Assembly Item link. Only ordinary references reach these two sales target queries, since the second lookup is reserved for a production plan target. Fetch submitted targets by name only where the reference amount is below requested and an Item join finds a stock item or active Product Bundle parent. Skip missing or zero references before the percentage test. Pick List explicitly suppresses this overflow check for request details.

**Conditions**

- The mapping must permit overflow validation and have linked rows.
- The target is submitted and requested quantity exceeds its reference.
- The item must be a stock item or an enabled bundle parent.
- Only a truthy quantity reference is passed to the allowance test.

**Steps**

1. Collect linked source rows, separating references carrying a subcontract Production Plan Sub Assembly Item link.
2. Only ordinary references reach these two sales target queries, since the second lookup is reserved for a production plan target.
3. Fetch submitted targets by name only where the reference amount is below requested and an Item join finds a stock item or active Product Bundle parent.
4. Skip missing or zero references before the percentage test.
5. Pick List explicitly suppresses this overflow check for request details.

**Evidence** [material_request.py L102–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L102-L125) `MaterialRequest.__init__`; [material_request.py L384–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L384-L384) `MaterialRequest.on_submit`; [material_request.py L466–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L466-L466) `MaterialRequest.on_cancel`; [pick_list.py L95–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L95-L109) `PickList.__init__`; [status_updater.py L332–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L332-L344) `<module>`; [status_updater.py L363–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L363-L417) `<module>`; [status_updater.py L427–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L427-L474) `<module>`

**Tests cited** `TestMaterialRequest.test_material_request_qty_over_sales_order_limit`

---

<a id="e-stk-plan-415"></a>

### E-STK-PLAN-415 · Apply the active sales demand allowance

`validation` · trigger `called-by:update_prevdoc_status` · applies to Material Request · confidence high

For the excess quantities selected in [E-STK-PLAN-414](/kb/rules/e-stk-plan-4/#e-stk-plan-414), use a truthy Item `over_delivery_receipt_allowance` or the numeric Stock Settings value otherwise. Reset the allowance cache between mappings. Compare the unrounded percentage excess less allowance to 0.01, accepting equality. The request mappings do not declare delivery or receipt overflow, so no corresponding bypass role is looked up. For a failure compute the reduction against the allowed total without applying the comparison tolerance to the reduction.

**Conditions**

- Only selected rows with a nonzero reference reach the computation.
- Use the global fallback when the item allowance is falsy.
- Refuse only if excess minus allowance is strictly above 0.01 and the bypass role is absent.

**Steps**

1. Reset the allowance cache between mappings.
2. Compare the unrounded percentage excess less allowance to 0.01, accepting equality.
3. The request mappings do not declare delivery or receipt overflow, so no corresponding bypass role is looked up.
4. For a failure compute the reduction against the allowed total without applying the comparison tolerance to the reduction.

**Settings**

- Item `over_delivery_receipt_allowance` overrides the nonnegative Stock Settings percentage when truthy. The global field has no explicit default.

**Refused when**

- An excess beyond tolerance identifies the item, reference and required reduction. For a sales detail it points to the allowance settings, while a packed target omits that guidance.

**Formula**

Excess percent equals 100 times the difference of requested and reference quantities divided by the reference quantity. Allowed total equals the reference times the sum of 100 and the allowance divided by 100.

**Evidence** [material_request.py L102–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L102-L125) `MaterialRequest.__init__`; [material_request.py L384–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L384-L384) `MaterialRequest.on_submit`; [material_request.py L466–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L466-L466) `MaterialRequest.on_cancel`; [status_updater.py L283–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L296) `<module>`; [status_updater.py L416–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L416-L417) `<module>`; [status_updater.py L476–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L476-L565) `<module>`; [status_updater.py L901–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L901-L967) `<module>`; [stock_settings.json L125–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L125-L131) `<module>`

**Tests cited** `TestMaterialRequest.test_material_request_qty_over_sales_order_limit`

---

<a id="e-stk-plan-416"></a>

### E-STK-PLAN-416 · Calculate the linked plan status

`state` · trigger `called-by:update_production_plan_status` · applies to Material Request, Production Plan · confidence high

Leave Closed unchanged. Otherwise begin with Draft, Submitted or Cancelled according to document status. Positive total production sets In Process, then Completed if every planned output has planned less produced below 0.000001 and every submitted linked work order other than Closed or Stopped is Completed. Unless completed, set Material Requested when all positive material requirements are covered and at least one exists. Any nonzero ordered quantity on a production or subassembly row then overrides that to In Process. Persist the result without requesting a Bin refresh here.

**Conditions**

- The request calls status computation with neither an explicit close decision nor the Bin refresh flag.
- The work order query runs only after all production quantities meet the strict tolerance.
- An empty relevant work order set passes the completion test.

**Steps**

1. Otherwise begin with Draft, Submitted or Cancelled according to document status.
2. Positive total production sets In Process, then Completed if every planned output has planned less produced below 0.000001 and every submitted linked work order other than Closed or Stopped is Completed.
3. Unless completed, set Material Requested when all positive material requirements are covered and at least one exists.
4. Any nonzero ordered quantity on a production or subassembly row then overrides that to In Process.
5. Persist the result without requesting a Bin refresh here.

**Evidence** [material_request.py L632–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L632-L637) `update_production_plan_status`; [production_plan.py L950–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L950-L952) `<module>`; [production_plan.py L958–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L958-L962) `<module>`; [production_plan.py L969–994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L969-L994) `<module>`; [production_plan.py L1497–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1497-L1513) `<module>`

**Tests cited** `TestMaterialRequest.test_production_plan_requested_qty_follows_the_stock_qty`, `TestMaterialRequest.test_production_plan_requested_qty_is_rebuilt_from_submitted_requests`

---

<a id="e-stk-plan-417"></a>

### E-STK-PLAN-417 · Derive request stock units in inherited validation

`calculation` · trigger `validate` · applies to Material Request · confidence high

For each request child exposing stock quantity recompute it from numeric transaction quantity and conversion factor. Round at the row's stock quantity precision only when Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` is enabled or the stock unit requires whole numbers. Otherwise retain the raw product. This occurs before the separate whole-unit checks.

**Conditions**

- The row has a stock quantity field.
- A coded item must supply a truthy factor.
- Rounding requires either the purchase editing switch or a whole-number stock unit.

**Steps**

1. Round at the row's stock quantity precision only when Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` is enabled or the stock unit requires whole numbers.
2. Otherwise retain the raw product.
3. This occurs before the separate whole-unit checks.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` defaults off.

**Refused when**

- A coded row with a missing or zero factor stops validation and identifies the row and required factor.

**Formula**

The unrounded `stock_qty` equals numeric qty multiplied by numeric `conversion_factor`.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [buying_controller.py L64–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L64-L68) `<module>`; [buying_controller.py L1337–1365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1337-L1365) `<module>`; [stock_settings.json L389–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L389-L395) `<module>`

**Tests cited** `TestMaterialRequest.test_requested_qty_multi_uom`, `TestMaterialRequest.test_multi_uom_for_purchase`, `TestMaterialRequest.test_fractional_conversion_factor_for_purchase`

---

<a id="e-stk-plan-418"></a>

### E-STK-PLAN-418 · Restrict request units to configured conversions

`validation` · trigger `validate` · applies to Material Request · confidence high

The inherited purchase-item eligibility test skips Material Request. If Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is on, collect rows having both code and unit and fetch Item stock units and templates. Read Item conversion details for these items and templates in row index order. Accept the stock unit and units with positive factors on the item or on a template with identical stock unit. Own conversions take precedence over inherited ones. This tests membership without replacing the submitted factor.

**Conditions**

- The setting is enabled.
- Only rows with both code and unit participate.
- An empty selection avoids lookup.

**Steps**

1. If Stock Settings `allow_uom_with_conversion_rate_defined_in_item` is on, collect rows having both code and unit and fetch Item stock units and templates.
2. Read Item conversion details for these items and templates in row index order.
3. Accept the stock unit and units with positive factors on the item or on a template with identical stock unit.
4. Own conversions take precedence over inherited ones.
5. This tests membership without replacing the submitted factor.

**Settings**

- Stock Settings `allow_uom_with_conversion_rate_defined_in_item` defaults off.

**Refused when**

- A unit outside the allowed set stops validation with row, unit and item and offers configuring the conversion or disabling the restriction.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [buying_controller.py L64–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L64-L66) `<module>`; [buying_controller.py L2134–2142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2134-L2142) `<module>`; [item.py L1842–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1903) `<module>`; [stock_settings.json L474–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L474-L479) `<module>`

---

<a id="e-stk-plan-419"></a>

### E-STK-PLAN-419 · Validate warehouse scope and distinct endpoints

`validation` · trigger `validate` · applies to Material Request · confidence high

Collect distinct nonempty warehouse, `target_warehouse` and `from_warehouse` values across item and packed rows. For each check cached disabled status, company if set and then group status. Also compare each populated source with its row destination. The shared check imposes a further source restriction when the subcontract flag is set.

**Conditions**

- Blank warehouses are outside this set check.
- The company check only rejects a populated different company.
- The final checks require a populated source warehouse.

**Steps**

1. For each check cached disabled status, company if set and then group status.
2. Also compare each populated source with its row destination.
3. The shared check imposes a further source restriction when the subcontract flag is set.

**Refused when**

- A disabled warehouse is identified as unavailable.
- A nonempty different company reports that the warehouse is outside the document company.
- A group warehouse requires selection of a leaf.
- A source equal to destination reports both fields on that row.
- A source on a document flagged `is_subcontracted` is refused as incompatible with supplier material supply.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [buying_controller.py L71–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L71-L72) `<module>`; [buying_controller.py L778–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L778-L794) `<module>`; [stock_controller.py L2010–2028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2010-L2028) `<module>`; [utils.py L644–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L675) `<module>`

**Tests cited** `TestMaterialRequest.test_warehouse_company_validation`

---

<a id="e-stk-plan-420"></a>

### E-STK-PLAN-420 · Refresh an unchanged part number

`defaulting` · trigger `validate` · applies to Material Request · confidence high

With a saved version match items by row name. If the manufacturer changes to a nonempty value while the part number remains unchanged, check whether that combination already exists for this item. If absent, use the part number found for the item and new manufacturer without explicit ordering, retaining the old value on a falsy result. New rows and manual number changes remain untouched.

**Conditions**

- There is an earlier saved row.
- The manufacturer changed and is nonempty.
- The part number did not change and no exact Item Manufacturer match exists.

**Steps**

1. If the manufacturer changes to a nonempty value while the part number remains unchanged, check whether that combination already exists for this item.
2. If absent, use the part number found for the item and new manufacturer without explicit ordering, retaining the old value on a falsy result.
3. New rows and manual number changes remain untouched.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [buying_controller.py L64–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L64-L66) `<module>`; [buying_controller.py L102–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L102-L128) `<module>`; [item_manufacturer.py L89–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_manufacturer/item_manufacturer.py#L89-L94) `<module>`

---

<a id="e-stk-plan-421"></a>

### E-STK-PLAN-421 · Load buying terms for display

`defaulting` · trigger `onload` · applies to Material Request · confidence high

Expose the buying backflush setting on load. On a draft with company but no terms, keep the chosen template or take the company's default buying terms. Render terms using the document fields only for an enabled buying template. Template or type failures give an alert, and a permission failure discards newly logged messages before showing a permission notice. Both leave the form usable.

**Conditions**

- Only drafts with a company and blank terms attempt rendering.
- The template must exist, be enabled and permit buying.
- Display mode disables the exception option.

**Steps**

1. On a draft with company but no terms, keep the chosen template or take the company's default buying terms.
2. Render terms using the document fields only for an enabled buying template.
3. Template or type failures give an alert, and a permission failure discards newly logged messages before showing a permission notice.
4. Both leave the form usable.

**Settings**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` supplies the on-load backflush choice.

**Refused when**

- The generic renderer refuses template or type failures only when `raise_exception` is true. The display caller explicitly passes false.

**Evidence** [material_request.py L45–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L45-L45) `<module>`; [buying_controller.py L130–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L130-L135) `<module>`; [buying_controller.py L145–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L145-L150) `<module>`; [accounts_controller.py L915–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L950) `<module>`

---

<a id="e-stk-plan-422"></a>

### E-STK-PLAN-422 · Header warehouses flow into request rows

`defaulting` · trigger `client` · applies to Material Request · confidence high

The request form inherits the buying controller. A new row with no warehouse or no source warehouse takes the matching header value. Changing the header warehouse overwrites the warehouse of every existing row, and changing the header source warehouse overwrites every row source warehouse; an empty header value changes nothing.

**Conditions**

- Overwriting needs a non-empty header value and at least one row.

**Edge cases**

- The inherited source warehouse overwrite does not test the request type; the form clears the header source for types other than Material Transfer.

**Evidence** [material_request.js L775–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L775-L777) `<module>`; [transaction.js L205–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L205-L219) `<module>`; [transaction.js L3435–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3435-L3460) `<module>`

---

<a id="e-stk-plan-423"></a>

### E-STK-PLAN-423 · Add rows from a product bundle

`integration` · trigger `client` · applies to Material Request, Product Bundle · confidence high

A draft material request offers Get Items From Product Bundle. The dialogue requires an enabled bundle and a quantity defaulting to one, and asks the server to expand it using the request company, buying price list, transaction date and pricing settings. When items come back, an empty first row is dropped and one row is appended per component with every non-null value returned, then the price list rate handler runs where the row has that field.

**Conditions**

- Draft requests only (purchase orders share the control).
- The first row counts as empty when it has no item code.

**Evidence** [material_request.js L775–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L775-L777) `<module>`; [buying.js L141–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L141-L146) `<module>`; [buying.js L336–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L336-L345) `<module>`; [buying.js L626–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L626-L673) `<module>`; [buying.js L689–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L689-L704) `<module>`

---

<a id="e-stk-plan-424"></a>

### E-STK-PLAN-424 · Request grid row display

`report` · trigger `client` · applies to Material Request · confidence high

The request item table uses its own row template. The item code indicator is green when the row quantity is at most the ordered quantity and orange otherwise. The required-by date is shown in the danger colour when it is before today and ordered quantity is still below quantity. The unit shown is the row unit, else the stock unit.

**Edge cases**

- This template compares ordered quantity with quantity in the row unit, while the form indicator formatter compares it with stock quantity, so the two can disagree when the unit is not the stock unit.

**Evidence** [material_request.py L42–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L42-L42) `<module>`; [material_request_grid.html L12–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/templates/form_grid/material_request_grid.html#L12-L49) `<module>`; [material_request.js L21–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.js#L21-L23) `<module>`

---

<a id="e-stk-plan-425"></a>

### E-STK-PLAN-425 · Hide tracking fields when serial and batch are off

`automation` · trigger `client` · applies to Pick List, Stock Reconciliation · confidence high

On refresh, pick lists and stock reconciliations hide the row bundle, legacy flag, serial and batch fields when the user default for serial and batch tracking is zero or unset, and remove them from the grid list view. Reconciliations also hide the add-bundle button and the reconcile-all option; pick lists hide the pick button.

**Settings**

- User default enable_serial_and_batch_no_for_item: zero or unset hides the tracking fields.

**Edge cases**

- Nothing is done when the default is on, or when the serial field is already hidden.

**Evidence** [pick_list.js L122–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L122-L125) `<module>`; [stock_reconciliation.js L68–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L68-L69) `<module>`; [utils.js L22–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L22-L80) `<module>`

---

<a id="e-stk-plan-426"></a>

### E-STK-PLAN-426 · Posting date and time lock on counts

`defaulting` · trigger `client` · applies to Stock Reconciliation · confidence high

Posting date and time of a reconciliation form are read-only unless the document is a draft with the set-posting-time box ticked. On refresh of a draft, a blank posting date is filled with today and a blank time with the current time.

**Conditions**

- Read-only state is re-evaluated when the box changes and on draft refresh.

**Edge cases**

- The date and time fields fire the book-value refresh of rows when a default is written to them.

**Evidence** [stock_reconciliation.js L372–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L372-L376) `<module>`; [stock_controller.js L67–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L67-L94) `<module>`

---

<a id="e-stk-plan-427"></a>

### E-STK-PLAN-427 · Shared stock form helpers on counts

`defaulting` · trigger `client` · applies to Stock Reconciliation, Batch, Serial and Batch Bundle · confidence high

The reconciliation form inherits the stock controller. With a company field, warehouse choices are non-group warehouses of the document company or of no company. Creating a batch from a row carries the row item; creating a tracking bundle carries item, warehouse and document type. A barcode entered on a row resolves to an item code and sets quantity to one. Submitted or cancelled documents offer a stock ledger view for the voucher from posting date to last modification, including cancelled entries only when cancelled.

**Steps**

1. Resolve the row barcode through the server helper, then write item code and quantity.

**Edge cases**

- Writing the resolved item fires the book-value refresh, which outside scan mode can overwrite the quantity of one with the book quantity.

**Evidence** [stock_reconciliation.js L371–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L371-L371) `<module>`; [stock_reconciliation.js L402–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.js#L402-L405) `<module>`; [stock_controller.js L11–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L11-L65) `<module>`; [stock_controller.js L97–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L97-L113) `<module>`; [queries.js L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L180-L187) `<module>`

---

<a id="e-stk-plan-428"></a>

### E-STK-PLAN-428 · Zero quantity rows are refused

`validation` · trigger `validate` · applies to Material Request · confidence high

The inherited validation refuses a Material Request row whose `qty` is zero or blank, unless the document was flagged by code to allow zero quantities. Negative quantities pass this particular test and are only refused later by the sign check at submission ([E-STK-PLAN-413](/kb/rules/e-stk-plan-4/#e-stk-plan-413)).

**Conditions**

- The `allow_zero_qty` flag is not set on the document.

**Refused when**

- The user is told the row number and item and that the quantity cannot be zero.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [accounts_controller.py L306–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L306-L307) `AccountsController.validate`; [accounts_controller.py L1845–1860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1845-L1860) `AccountsController.validate_qty_is_not_zero`

---

<a id="e-stk-plan-429"></a>

### E-STK-PLAN-429 · Fill request rows from the item master

`defaulting` · trigger `validate` · applies to Material Request · confidence high

On save and submit, but not on an update after submit, every row with an item code is completed from the standard item details lookup. A returned value fills a row field only when the field is empty, except that fields such as `item_group`, `brand`, `stock_uom` and `valuation_rate` are always overwritten. The lookup is told not to overwrite warehouses. A row still without `cost_center` receives the company's default cost center.

**Conditions**

- An action (save or submit) is in progress.
- Only values for fields that exist on the request row are applied.

**Steps**

1. Build the lookup context from the header and the row.
2. Apply each returned value by the fill or force rule.
3. Set the default cost center when still empty.

**Edge cases**

- A stock unit typed by the user is replaced by the item's own.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [accounts_controller.py L317–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L317-L318) `AccountsController.validate`; [buying_controller.py L569–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L569-L572) `BuyingController.set_missing_values`; [accounts_controller.py L1374–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1374-L1415) `AccountsController.set_missing_item_details`; [accounts_controller.py L1424–1427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1424-L1427) `AccountsController.set_missing_item_details`; [accounts_controller.py L1473–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1473-L1477) `AccountsController.set_missing_item_details`; [accounts_controller.py L110–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L110-L120) `<module>`

---

<a id="e-stk-plan-430"></a>

### E-STK-PLAN-430 · Same-unit rows use factor one

`calculation` · trigger `validate` · applies to Material Request · confidence high

If a row's `uom` equals its `stock_uom` and `conversion_factor` is not 1.0, validation resets the factor to 1.0 and shows a notice naming the item and unit. This happens before the stock quantity is recomputed.

**Formula**

`conversion_factor` = 1.0 when `uom` = `stock_uom`.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [stock_controller.py L156–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L156-L156) `StockController.validate`; [stock_controller.py L216–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L216-L228) `StockController.reset_conversion_factor`

---

<a id="e-stk-plan-431"></a>

### E-STK-PLAN-431 · Customer status and party item limits

`validation` · trigger `validate` · applies to Material Request · confidence high

Because a request has a `customer` field, the inherited controller treats that customer as the document party. A disabled customer is refused. A frozen customer is refused unless the user has the company's `role_allowed_for_frozen_entries`. When Party Specific Item rules exist for the customer or its group, every row item must match them. Requests of other purposes have the customer cleared first, so these checks apply to Customer Provided requests.

**Conditions**

- A customer is set.
- Party item rules are only tested when at least one rule applies.

**Refused when**

- A disabled customer is named as disabled.
- A frozen customer is named as frozen.
- An item outside the customer's rules is refused with its row number.

**Evidence** [material_request.py L335–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L335-L338) `MaterialRequest.validate_material_request_type`; [accounts_controller.py L2972–2994](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2994) `AccountsController.get_party`; [accounts_controller.py L2916–2918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2916-L2918) `AccountsController.validate_party`; [party.py L953–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L967) `validate_party_frozen_disabled`; [accounts_controller.py L2920–2947](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2920-L2947) `AccountsController.validate_party_specific_items`

---

<a id="e-stk-plan-432"></a>

### E-STK-PLAN-432 · Request date must fall in a fiscal year

`validation` · trigger `validate` · applies to Material Request · confidence medium

When `transaction_date` is filled, validation looks up the fiscal year of that date for the request's company, and a date outside every applicable fiscal year stops the save. The request has no fiscal year field of its own, so nothing is stored.

**Refused when**

- A date with no matching fiscal year is rejected by the fiscal year lookup.

**Open questions**

- The exact lookup and message are in the fiscal year utility, which was not read.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [accounts_controller.py L327–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L327-L327) `AccountsController.validate`; [accounts_controller.py L1050–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1050-L1073) `AccountsController.validate_date_with_fiscal_year`

---

<a id="e-stk-plan-433"></a>

### E-STK-PLAN-433 · Dimensions must belong to the company

`validation` · trigger `validate` · applies to Material Request · confidence high

Validation checks project, cost center and every Accounting Dimension whose record type has a company field, on the request and on each child row. A value that belongs to a different company than the request stops the save. Values with no company pass.

**Refused when**

- The user is told which dimension value does not belong to the company.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [accounts_controller.py L658–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L658-L673) `AccountsController.validate_company_in_accounting_dimension`; [accounts_controller.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L675-L689) `AccountsController.validate_company`

---

<a id="e-stk-plan-434"></a>

### E-STK-PLAN-434 · Mandatory inventory dimensions on stock rows

`validation` · trigger `validate` · applies to Material Request · confidence high

If Inventory Dimensions that are required, or conditionally required, are set up for Material Request Item or for all records, each request row must fill their fields. Rows for non-stock items are skipped, and a conditional field is demanded only when its condition evaluates true. Cancelled documents are not checked.

**Conditions**

- At least one mandatory dimension applies to the row type.
- The row has the field and it is empty.

**Refused when**

- The message names the row, the field and the Inventory Dimension.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [stock_controller.py L1706–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1706-L1716) `StockController.validate_inventory_dimension_mandatory`; [stock_controller.py L1718–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1718-L1749) `StockController.validate_mandatory_dimension_row`; [inventory_dimension.py L450–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L450-L458) `get_mandatory_inventory_dimensions`

---

<a id="e-stk-plan-435"></a>

### E-STK-PLAN-435 · Buying terms template on requests

`defaulting` · trigger `validate` · applies to Material Request · confidence high

A chosen `tc_name` template that is disabled or not marked for buying stops the save. A new request with neither template nor `terms` takes the company's default buying terms, when that template is enabled, marked for buying and readable. If the user can read the chosen template, changing only the template clears the old text, and empty `terms` are rendered from the template.

**Conditions**

- Rendering happens only for a user with read access to the template; otherwise the typed text is kept.

**Refused when**

- A disabled template is refused.
- A template not applicable to buying is refused.
- A template that cannot be rendered is reported.

**Evidence** [buying_controller.py L57–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L57-L57) `BuyingController.validate`; [terms_and_conditions.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L198) `validate_terms_and_conditions`; [terms_and_conditions.py L203–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L203-L213) `get_default_terms`; [terms_and_conditions.py L218–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L218-L232) `set_terms`; [terms_and_conditions.py L255–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L255-L263) `get_terms_module`; [accounts_controller.py L915–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L933) `AccountsController.set_missing_terms`; [material_request.py L188–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L192) `MaterialRequest.validate`

---

<a id="e-stk-plan-436"></a>

### E-STK-PLAN-436 · Company restrictions and running deletions

`validation` · trigger `validate` · applies to Material Request · confidence high

Two application-wide save hooks apply to requests. While a Transaction Deletion Record is deleting Material Requests, none can be saved. Any linked master, on the header or a row, that is limited to certain companies and does not allow the request's company also stops the save.

**Conditions**

- The restriction test needs a `company` link with a value.
- Only masters marked `restrict_to_companies` can block.

**Refused when**

- A running deletion job is named and the user is told to wait for it.
- Blocked masters are listed with their type and the company.

**Open questions**

- A Service Level Agreement hook also runs on save; its effect on requests was not examined.

**Evidence** [hooks.py L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L429-L436) `<module>`; [transaction_deletion_record.py L1314–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1314-L1332) `check_for_running_deletion_job`; [company_restriction.py L244–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L244-L270) `validate_transaction_company`; [company_restriction.py L293–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L293-L299) `get_blocked_masters`; [material_request.py L188–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L192) `MaterialRequest.validate`

---

<a id="e-stk-plan-437"></a>

### E-STK-PLAN-437 · Default print letter head

`defaulting` · trigger `validate` · applies to Material Request · confidence high

A request saved without a `letter_head` takes the `default_letter_head` of its company.

**Evidence** [material_request.py L191–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L191-L191) `MaterialRequest.validate`; [accounts_controller.py L499–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L499-L501) `AccountsController.set_default_letter_head`

---

<a id="e-stk-plan-438"></a>

### E-STK-PLAN-438 · Discarding a draft marks it cancelled

`state` · trigger `on_discard` · applies to Material Request · confidence high

When a draft request is discarded, the inherited handler writes the status Cancelled directly. No status computation or quantity refresh runs in this handler.

**Evidence** [status_updater.py L207–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L207-L209) `StatusUpdater.on_discard`; [material_request.py L188–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L192) `MaterialRequest.validate`

---

<a id="e-stk-plan-439"></a>

### E-STK-PLAN-439 · Deleting a cancelled request

`validation` · trigger `on_trash` · applies to Material Request · confidence high

Deleting a cancelled Material Request is refused when Accounts Settings `enable_immutable_ledger` is on. Otherwise the inherited deletion handler removes repost and unreconcile references and any serial and batch bundles before deletion.

**Settings**

- Accounts Settings `enable_immutable_ledger`.

**Refused when**

- The user is told cancelled transactions cannot be deleted with the immutable ledger on.

**Evidence** [accounts_controller.py L604–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L615) `AccountsController.on_trash`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [material_request.py L188–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L188-L192) `MaterialRequest.validate`

---

<a id="e-stk-plan-440"></a>

### E-STK-PLAN-440 · Common behaviour of document creation from a request

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_purchase_order` · applies to Material Request, Purchase Order, Request for Quotation, Supplier Quotation, Stock Entry, Pick List · confidence high

Each create action builds an unsaved target through the framework mapper. The user needs read access to the request and create access to the target. Fields with the same name are copied unless marked not to be copied, and a link field that points to the request is filled with its name, which is how pick rows get `material_request`. A declared equality condition such as `docstatus` is enforced before mapping.

**Steps**

1. Check permissions.
2. Check the header conditions.
3. Copy header fields, then each row that passes its condition.

**Refused when**

- Missing read or create permission is refused.
- A failed equality condition is refused naming the field and required value.

**Evidence** [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `<module>`; [mapper.py L172–184](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L172-L184) `<module>`; [mapper.py L205–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L205-L219) `<module>`; [material_request.py L1413–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1413-L1433) `create_pick_list`

---

<a id="e-stk-plan-441"></a>

### E-STK-PLAN-441 · Selecting the same request twice repeats rows

`integration` · trigger `api:erpnext.stock.doctype.material_request.material_request.make_stock_entry` · applies to Request for Quotation, Supplier Quotation, Stock Entry, Pick List, Material Request · confidence medium

Only the Purchase Order mapping counts quantities already placed in the target draft. The Request for Quotation, Supplier Quotation, Stock Entry and Pick List mappings judge rows only by the saved request and submitted documents. Fetching from the same request again into one draft therefore adds its pending rows a second time.

**Open questions**

- Whether any client code removes the repeated rows was not checked.

**Evidence** [material_request.py L824–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L824-L824) `make_purchase_order`; [material_request.py L1024–1049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1024-L1049) `make_request_for_quotation`; [material_request.py L1193–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1193-L1205) `make_supplier_quotation`; [material_request.py L1299–1317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1299-L1317) `make_stock_entry`; [material_request.py L1422–1436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1422-L1436) `create_pick_list`; [mapper.py L135–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L135-L139) `<module>`

---

<a id="e-stk-plan-442"></a>

### E-STK-PLAN-442 · Work order creation picks the item default BOM

`validation` · trigger `api:erpnext.stock.doctype.material_request.material_request.raise_work_orders` · applies to Material Request, Work Order · confidence medium

For each pending row the eligibility test accepts an active default BOM of the item or of its template, without checking that it is submitted. The BOM actually placed on the order comes from a second lookup that wants the item's submitted default BOM, then the template's default BOM, and raises when neither exists. That lookup needs read access to the item and returns nothing usable for a disabled or expired item, in which case reading `bom_no` from its empty result fails with a program error rather than a message. Saved orders skip validation and mandatory checks.

**Refused when**

- A missing default BOM is reported naming the item.
- A user without read access to the item is refused.

**Edge cases**

- A draft default BOM can pass the first test and fail the second.

**Open questions**

- The crash for disabled items is inferred from the code and was not run.

**Evidence** [material_request.py L1340–1368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1340-L1368) `raise_work_orders`; [work_order.py L3526–3559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3526-L3559) `get_item_details`; [work_order.py L3561–3571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3561-L3571) `get_item_details`

---

<a id="e-stk-plan-443"></a>

### E-STK-PLAN-443 · When locations are reallocated

`automation` · trigger `api:erpnext.stock.doctype.pick_list.pick_list.PickList.set_item_locations` · applies to Pick List · confidence high

Locations are reallocated on every ordinary save unless `pick_manually` is on, and when a Pick List is first built from a Sales Order, Work Order or Material Request with manual picking off. The form's item locations button also calls it without saving. On a submitted list that is not Completed, the current stock button calls it with save on. The form refuses the call and shows a message when there are no location rows.

**Conditions**

- The server method does not itself test `pick_manually`; its automatic callers do.

**Refused when**

- The form asks the user to add items when the locations table is empty.

**Evidence** [pick_list.py L185–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L185-L186) `PickList.before_save`; [sales_order.py L2450–2451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2450-L2451) `create_pick_list`; [work_order.py L4284–4285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4284-L4285) `create_pick_list`; [material_request.py L1438–1439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L1438-L1439) `create_pick_list`; [pick_list.js L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L87-L103) `<module>`; [pick_list.js L118–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L118-L121) `<module>`; [pick_list.js L127–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L127-L133) `<module>`; [pick_list.js L263–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.js#L263-L264) `<module>`

---

<a id="e-stk-plan-444"></a>

### E-STK-PLAN-444 · Rows lost on reallocation

`state` · trigger `called-by:PickList.set_item_locations` · applies to Pick List · confidence high

Every row without a picked quantity is removed before new pieces are appended, and only allocated pieces come back. A row for a non-stock item with no enabled Product Bundle is therefore deleted. A requirement for which no stock is found also disappears, and a partly filled one keeps only the filled quantity, with no remainder row.

**Conditions**

- Allocation runs on the list.

**Edge cases**

- The user sees at most the short supply warning ([E-STK-PLAN-121](/kb/rules/e-stk-plan-2/#e-stk-plan-121)); the save is not refused by this step.

**Evidence** [pick_list.py L750–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L750-L756) `PickList.set_item_locations`; [pick_list.py L787–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L787-L817) `PickList.set_item_locations`; [pick_list.py L865–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L865-L868) `PickList.aggregate_item_qty`; [pick_list.py L1296–1340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1296-L1340) `get_items_with_location_and_quantity`

---

<a id="e-stk-plan-445"></a>

### E-STK-PLAN-445 · Batch quantity offered to a pick

`calculation` · trigger `called-by:get_available_item_locations_for_batched_item` · applies to Pick List · confidence medium

The batch quantity offered to a pick is the stock ledger quantity per batch and warehouse, less batch quantities on unconsolidated POS Invoices and less the undelivered quantity of submitted Serial and Batch stock reservations. Only batches still positive after rounding to the Stock Ledger Entry `actual_qty` precision are returned. The pick passes no own vouchers to exclude, so reservations of the Pick List's own orders are deducted as well, and quantities held by Pick List bundles are not deducted here.

**Conditions**

- Ledger rows must not be cancelled and are limited to the company, item and source warehouses.
- Batches whose expiry date is before today are excluded; a batch without expiry date is allowed.
- Disabled batches are excluded from bundle-based ledger rows.

**Steps**

1. Sum bundle entry quantities of non-cancelled ledger entries per batch and warehouse.
2. Add quantities of ledger entries that carry the batch number directly, appending batches not already listed.
3. Add the negative quantities of POS Invoice reservations (same company, submitted, not consolidated) and of stock reservations (`delivered_qty` below `reserved_qty`), only to batches already listed.
4. Order: `LIFO` newest batch first; `Expiry` earliest expiry first with no expiry last; otherwise oldest batch first.
5. Keep batches with a positive rounded quantity.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on`, passed in as `based_on`, selects the order.

**Edge cases**

- The reservation query does not filter on the reservation status.
- The direct-batch ledger query filters expiry but not the disabled flag.
- With `Expiry` order the list is re-sorted after merging; otherwise batches found only in direct ledger rows follow the bundle-based ones.

**Open questions**

- Today as the expiry reference relies on the framework date parser returning today for a missing value.

**Formula**

available = ledger quantity - POS quantity - (reserved quantity - delivered quantity)

**Evidence** [serial_and_batch_bundle.py L3863–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3863-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4043–4106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4043-L4106) `get_available_batches`; [serial_and_batch_bundle.py L4388–4450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4388-L4450) `get_stock_ledgers_batches`; [serial_and_batch_bundle.py L3779–3826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3779-L3826) `get_reserved_batches_for_sre`; [serial_and_batch_bundle.py L3699–3776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3699-L3776) `get_reserved_batches_for_pos`; [serial_and_batch_bundle.py L4021–4035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4021-L4035) `update_available_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`; [pick_list.py L1735–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1735-L1744) `get_available_item_locations_for_batched_item`

---

<a id="e-stk-plan-446"></a>

### E-STK-PLAN-446 · No header compatibility check when pulling into a Delivery Note

`integration` · trigger `called-by:create_dn_for_pick_lists` · applies to Pick List, Delivery Note · confidence high

When a Pick List is pulled into a Delivery Note, all chosen Sales Orders are mapped into that one document without the grouping of [E-STK-PLAN-132](/kb/rules/e-stk-plan-2/#e-stk-plan-132). The document header is initialised from only the first order iterated. After each order is mapped, the customer is overwritten with that order's customer, so the last one iterated wins, and the company is set from the Pick List.

**Conditions**

- More than one Sales Order is selected through `create_dn_for_pick_lists`.

**Edge cases**

- Orders with different addresses, taxes or terms end up on one document; with no customer argument, orders of different customers are not separated by this code.

**Open questions**

- Whether later Delivery Note validation rejects a mix of customers is outside this code path.

**Evidence** [pick_list.py L1989–2003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1989-L2003) `create_dn_for_pick_lists`; [pick_list.py L2071–2085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2071-L2085) `create_delivery_from_so`; [pick_list.py L2137–2139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2137-L2139) `map_pl_locations`; [pick_list.py L1972–1975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1972-L1975) `create_dn_for_pick_lists`

---

<a id="e-stk-plan-447"></a>

### E-STK-PLAN-447 · Recalculate the transfer draft before returning it

`calculation` · trigger `called-by:create_stock_entry` · applies to Stock Entry · confidence high

Before a Stock Entry draft made from a Pick List is returned, its stock quantity on every row is recomputed as the row quantity times the conversion factor, rounded at the `transfer_qty` precision, replacing the unrounded pending quantity set during mapping. Actual quantities and rates and amounts are then refreshed. The draft is refused if a row has a zero quantity, no conversion factor or a zero stock quantity after rounding.

**Conditions**

- At least one row was mapped.

**Refused when**

- A row quantity is zero (unless zero quantities are allowed or a stock receipt row has a rejected quantity): refused.
- A row has no conversion factor: refused.
- A row stock quantity rounds to zero: refused.

**Edge cases**

- Because the row quantity is already rounded, the recomputed stock quantity can differ slightly from picked minus transferred.

**Formula**

`transfer_qty` = round(`qty` x `conversion_factor`, precision)

**Evidence** [pick_list.py L2277–2279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2277-L2279) `create_stock_entry`; [stock_entry.py L6153–6157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6153-L6157) `StockEntry.set_missing_values`; [stock_entry.py L1012–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L1012-L1023) `StockEntry.set_transfer_qty`; [accounts_controller.py L1845–1860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1845-L1860) `AccountsController.validate_qty_is_not_zero`

**Tests cited** `TestPickList.test_stock_entry_transfers_the_picked_qty_in_a_fractional_uom`

---

<a id="e-stk-plan-448"></a>

### E-STK-PLAN-448 · Capacity movements per voucher type

`calculation` · trigger `called-by:validate_putaway_capacity` · applies to Putaway Rule, Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice, Stock Entry, Subcontracting Receipt, Stock Reconciliation · confidence high

Each voucher type supplies the capacity check with signed stock-unit movements. Purchases add accepted quantity to the row warehouse and rejected quantity to the rejected warehouse, and subtract from `from_warehouse` when set. Sales subtract from the row warehouse and add to any target warehouse, and Stock Entry subtracts from the source and adds to the target. Subcontracting receipts consume supplied materials from the supplier warehouse and add accepted and rejected output. A reconciliation supplies `qty` less `current_qty`.

**Conditions**

- The voucher type runs the capacity check.
- A Sales Invoice runs it only with `update_stock` set and when it is not consolidated.

**Steps**

1. For purchases, round each quantity times conversion factor at `stock_qty` precision.
2. For an internal receipt whose rejected stock also leaves the source, deduct accepted plus rejected from `from_warehouse`, unless the row has an accepted bundle and no rejected bundle.
3. For selling documents, use the expanded item list, so bundle components count instead of the bundle item.
4. For Stock Entry, use `transfer_qty`.

**Edge cases**

- Subcontracting output is not rounded before netting.

**Porting notes**

- The net-positive filter and the warehouse filter are applied by the shared check, not by these lists.

**Formula**

Stock movement equals row quantity times `conversion_factor`, negative when stock leaves the warehouse.

**Evidence** [buying_controller.py L1663–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1663-L1677) `BuyingController.get_stock_movements`; [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L1421–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1421-L1423) `BuyingController.has_rejected_stock`; [selling_controller.py L852–860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L852-L860) `SellingController.get_stock_movements`; [stock_entry.py L3364–3371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3364-L3371) `StockEntry.get_stock_movements`; [subcontracting_receipt.py L241–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L241-L250) `SubcontractingReceipt.get_stock_movements`; [stock_reconciliation.py L1055–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1055-L1057) `StockReconciliation.get_stock_movements`; [sales_invoice.py L433–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L433-L434) `SalesInvoice.validate`

**Tests cited** `TestPutawayRule.test_reconciliation_counts_only_the_stock_it_adds`

---

<a id="e-stk-plan-450"></a>

### E-STK-PLAN-450 · Inventory dimensions copied onto reconciliation ledger entries

`posting` · trigger `called-by:StockReconciliation.get_sle_for_items` · applies to Stock Reconciliation · confidence high

For each inventory dimension applicable to the reconciliation row document type, the ledger entry takes the row value of the dimension source field when it is set. If the entry still has no value and the dimension names a parent source (`fetch_from_parent`), the value of that field on the reconciliation is used, or else the value of the first header field that links to that document type. On submission a value obtained this way is also written back to the row.

**Conditions**

- A dimension with a condition applies only when the condition evaluates true.
- A dimension restricted to Inward or Outward is skipped for a movement of the opposite sign, the sense being swapped when the document is not at status 1.

**Evidence** [stock_controller.py L1751–1759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1751-L1759) `StockController.update_inventory_dimensions`; [stock_controller.py L1815–1836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1815-L1836) `StockController.update_inventory_dimensions`; [inventory_dimension.py L375–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L375-L398) `get_evaluated_inventory_dimension`; [stock_reconciliation.py L1281–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1281-L1281) `StockReconciliation.get_sle_for_items`

---

<a id="e-stk-plan-451"></a>

### E-STK-PLAN-451 · Rate of an issued batch during the balance lookup

`calculation` · trigger `called-by:_get_stock_balance_for` · applies to Stock Reconciliation · confidence high

The batch rate requested by the balance lookup depends on the valuation method. Standard Cost uses the standard rate for the posting date. Otherwise a batch given by number is valued from the batch's own ledger, unless batch-wise valuation is switched off for a batch not flagged for it, or the item has serial numbers without serial-wise valuation; in those cases the running balance is used (queue for FIFO and LIFO, running rate for Moving Average). If no rate results, the general valuation-rate fallback is consulted, which by default may refuse for lack of a rate. The result is a number.

**Conditions**

- Only reached for rows using the serial and batch fields with a batch ([E-STK-PLAN-211](/kb/rules/e-stk-plan-2/#e-stk-plan-211)).

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` affects the path.

**Open questions**

- The refusal itself lives in the general valuation-rate function, which was not opened for this rule.

**Evidence** [utils.py L429–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L429-L450) `_get_incoming_rate`; [utils.py L495–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L495-L540) `_get_incoming_rate`; [stock_reconciliation.py L1981–1995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1981-L1995) `_get_stock_balance_for`

---

<a id="e-stk-plan-452"></a>

### E-STK-PLAN-452 · Serial numbers reported as in stock

`calculation` · trigger `called-by:_get_stock_balance_for` · applies to Stock Reconciliation · confidence high

The serial numbers returned as current stock are worked out from the uncancelled ledger entries of the item and warehouse up to the posting date and time: each serial is counted up for every inward and down for every outward appearance, taken from the entry bundle or else its serial text, and those with a positive count are kept. Reserved serial numbers are not removed.

**Conditions**

- The request ignores the current warehouse recorded on the serial master, so backdated lookups work.

**Evidence** [serial_and_batch_bundle.py L3210–3223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3210-L3223) `get_available_serial_nos`; [serial_and_batch_bundle.py L3393–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3393-L3413) `get_in_stock_serial_nos`; [serial_and_batch_bundle.py L4317–4336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4317-L4336) `get_stock_ledgers_for_serial_nos`; [utils.py L182–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L182-L194) `_get_stock_balance`; [stock_reconciliation.py L1937–1950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1937-L1950) `_get_stock_balance_for`

---

<a id="e-stk-plan-453"></a>

### E-STK-PLAN-453 · Accounting is posted only under certain gates and reversed on cancel

`posting` · trigger `on_submit and on_cancel` · applies to Stock Reconciliation · confidence high

On cancellation the exchange gain or loss journal is cancelled outside a repost and, only if accounting entries exist for the voucher, the accounting routine is run again, which for status 2 (cancelled) reverses them. After building the lines, a warehouse without an account that belongs to a company is refused, expense-added-to-stock lines are appended when enabled ([E-STK-PLAN-378](/kb/rules/e-stk-plan-4/#e-stk-plan-378)), and the lines go through cost center allocation, merging of similar lines and flipping of negative amounts to the other side. Which companies and documents get lines at all is stated in [E-STK-PLAN-192](/kb/rules/e-stk-plan-2/#e-stk-plan-192).

**Conditions**

- Lines are built only when the status is 1.

**Refused when**

- A company warehouse without an account is refused, asking for a warehouse or company default.

**Evidence** [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [stock_controller.py L1137–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1137-L1151) `StockController.get_gl_entries`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [stock_reconciliation.py L235–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L235-L257) `StockReconciliation.on_cancel`; [stock_reconciliation.py L1332–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1332-L1336) `StockReconciliation.get_gl_entries`

---

<a id="e-stk-plan-454"></a>

### E-STK-PLAN-454 · When customer-provided rates are zeroed

`defaulting` · trigger `validate` · applies to Stock Reconciliation · confidence high

The zeroing of customer-provided rates ([E-STK-PLAN-195](/kb/rules/e-stk-plan-2/#e-stk-plan-195)) is part of ordinary validation only, after unchanged rows have been dropped and before row amounts are computed, so such rows carry a zero amount. The row is also marked `allow_zero_valuation_rate`. An Adjustment Entry returns from validation before this step and keeps its rates.

**Conditions**

- The item has `is_customer_provided_item` set and the row has a nonzero `valuation_rate`.

**Edge cases**

- One blue information message is shown however many rows changed; it does not refuse the save.

**Evidence** [stock_reconciliation.py L1410–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L1410-L1425) `StockReconciliation.set_zero_value_for_customer_provided_items`; [stock_reconciliation.py L81–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L81-L83) `StockReconciliation.validate`; [stock_reconciliation.py L104–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L104-L107) `StockReconciliation.validate`

---

<a id="e-stk-plan-457"></a>

### E-STK-PLAN-457 · Candidates used by automatic serial and batch selection

`calculation` · trigger `called-by:StockReservationEntry.auto_reserve_serial_and_batch` · applies to Stock Reservation Entry · confidence high

Automatically selected batches are positive quantities of non-disabled, unexpired batches of the item in the warehouse, after deducting open reservations and point-of-sale holds, ordered by the picking rule and limited to the requested quantity. Quantities are summed per batch.

**Conditions**

- A nonzero requested quantity limits the selection.

**Settings**

- The picking rule orders batches by creation (FIFO), newest creation (LIFO) or expiry date.

**Evidence** [batch.py L519–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L519-L541) `get_available_batches`; [serial_and_batch_bundle.py L3870–3872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3870-L3872) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3904–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3904-L3913) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4062–4065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4062-L4065) `get_available_batches`; [serial_and_batch_bundle.py L4094–4099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4094-L4099) `get_available_batches`; [stock_reservation_entry.py L433–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L433-L435) `StockReservationEntry.auto_reserve_serial_and_batch`

---

<a id="e-stk-plan-458"></a>

### E-STK-PLAN-458 · Locked open serial and batch quantity per reservation

`calculation` · trigger `called-by:StockReservationEntry.update_delivered_qty_in_from_voucher_reservations` · applies to Stock Reservation Entry · confidence high

`get_serial_batch_open_qty` returns, per reservation name, the sum of quantity less delivered quantity over the reservation's serial and batch rows, and locks those rows. A reservation without child rows has no entry in the result, which is different from a fully delivered reservation with an entry of zero. An empty list of names returns an empty result without a query. [E-STK-PLAN-227](/kb/rules/e-stk-plan-2/#e-stk-plan-227) states how the source recount uses these figures.

**Conditions**

- Only child rows whose parent type is Stock Reservation Entry are read.

**Edge cases**

- Rows are not filtered by sign, so an over-delivered row lowers the sum.

**Formula**

open[parent] = sum of flt(qty - delivered_qty)

**Evidence** [stock_reservation_entry.py L2337–2352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2337-L2352) `get_serial_batch_open_qty`

---

<a id="e-stk-plan-459"></a>

### E-STK-PLAN-459 · When Sales Order reservation is requested and with which quantities

`integration` · trigger `on_submit of Sales Order; api create_stock_reservation_entries on Sales Order and Pick List; Purchase Receipt submission; Sales Order item update` · applies to Sales Order, Pick List, Purchase Receipt, Stock Reservation Entry · confidence high

Sales Order submission reserves automatically when the order has `reserve_stock` set and is not subcontracted. The manual Sales Order method needs write permission on the order, and the Pick List method needs write permission on the Pick List. The Pick List asks, for every location with a warehouse, order and order row, for picked quantity less already reserved quantity, against the bundle component row when there is one. A Purchase Receipt asks for each linked row's `stock_qty`. After an item update on a non-subcontracted Sales Order, its reservations are cancelled and recreated only when nothing is picked, a quantity, conversion factor or item set changed, and reserved stock exists.

**Conditions**

- Purchase Receipt: not a return, both `enable_stock_reservation` and `auto_reserve_stock_for_sales_order_on_purchase` are on, and the posting date and time are not in the future.
- Item update: `per_picked` is 0.

**Settings**

- Stock Settings `auto_reserve_stock_for_sales_order_on_purchase` switches reservation from Purchase Receipts on; it also needs `enable_stock_reservation`.

**Refused when**

- The user lacks write permission on the Sales Order or Pick List: the manual request is refused.

**Edge cases**

- A future dated Purchase Receipt only shows a message that no reservation is made.
- The split of packed component rows from ordinary rows is described in [E-STK-PLAN-293](/kb/rules/e-stk-plan-3/#e-stk-plan-293).

**Evidence** [sales_order.py L619–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L619-L620) `SalesOrder.on_submit`; [sales_order.py L1000–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1000-L1008) `SalesOrder.create_stock_reservation_entries`; [pick_list.py L644–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L644-L673) `PickList.create_stock_reservation_entries`; [purchase_receipt.py L1006–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1006-L1042) `PurchaseReceipt.reserve_stock_for_sales_order`; [accounts_controller.py L5483–5493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5483-L5493) `update_child_qty_rate`

**Tests cited** `TestStockReservationEntry.test_stock_reservation_from_purchase_receipt`

---

<a id="e-stk-plan-460"></a>

### E-STK-PLAN-460 · Repeated order rows in one request share a stale reserved figure

`calculation` · trigger `called-by:SalesOrder._create_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

The reserved quantity per order row is read once before the loop and is not updated as entries are created. When one request lists the same Sales Order Item more than once, for example from two Pick List locations or two receipt rows, each entry computes its unreserved quantity without the entries just created for that row. Free stock is read again for each entry. The limit across these entries is left to the reservation's own allowed quantity check at submission.

**Conditions**

- `items_details` contains the same order row more than once.

**Edge cases**

- A later entry that exceeds the allowed quantity of [E-STK-PLAN-242](/kb/rules/e-stk-plan-3/#e-stk-plan-242) is refused by that check rather than trimmed here.

**Evidence** [stock_reservation_entry.py L2008–2013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2008-L2013) `create_stock_reservation_entries_for_so_items`; [stock_reservation_entry.py L2055–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2055-L2084) `create_stock_reservation_entries_for_so_items`

---

<a id="e-stk-plan-461"></a>

### E-STK-PLAN-461 · Caller row lists narrow a transfer; receipt-triggered transfer matches nothing

`integration` · trigger `called-by:StockReservation.transfer_reservation_entries_to` · applies to Stock Reservation Entry, Purchase Receipt, Work Order, Subcontracting Order · confidence medium

A caller that gives the builder a list of rows narrows the transfer twice: destination rows must be named in the rows' `voucher_detail_no`, and source reservations must be for a row named in their `from_voucher_detail_no`. The Subcontracting Order passes its supplied item row as `voucher_detail_no` and the plan row as `from_voucher_detail_no`, which fits both filters. The Purchase Receipt passes the Material Request Plan Item as `voucher_detail_no` and its own row as `from_voucher_detail_no`, then asks for a transfer to Work Order. Read literally, no Work Order row matches, so that call returns without moving any reservation.

**Conditions**

- The builder has a non-empty `items` list.

**Edge cases**

- The Work Order transfer without a row list is made by `reserve_stock_for_work_order` when the work order has a production plan with reserved stock and `is_transfer` is set.

**Open questions**

- Whether the receipt path is meant to move reservations to submitted work orders cannot be told from the code; as written its filters compare row names of different document types.

**Evidence** [stock_reservation_entry.py L1937–1938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1937-L1938) `StockReservation.get_items_to_reserve`; [stock_reservation_entry.py L1872–1873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1872-L1873) `StockReservation.get_reserved_entries`; [purchase_receipt.py L1074–1098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1074-L1098) `PurchaseReceipt.reserve_stock_for_production_plan`; [subcontracting_order.py L535–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L535-L585) `SubcontractingOrder.make_raw_material_reservations`; [stock_reservation_entry.py L1665–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1665-L1666) `StockReservation.transfer_reservation_entries_to`; [work_order.py L3355–3372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3355-L3372) `reserve_stock_for_work_order`

---

<a id="e-stk-plan-462"></a>

### E-STK-PLAN-462 · Unreserve dialogues of Sales Order and Subcontracting Order

`automation` · trigger `client` · applies to Sales Order, Subcontracting Order · confidence high

Both forms load the voucher's reservations through the lookup method and let the user pick which to cancel. The Sales Order dialogue lists a reservation when its reserved quantity exceeds its delivered quantity and shows the difference. The Subcontracting Order dialogue lists a reservation when the held quantity (`get_held_qty`) is above zero and, when none qualifies, says there is nothing to unreserve instead of opening. The chosen names are sent to the voucher's own cancel method as `sre_list`.

**Conditions**

- At least one row must be selected, otherwise the user is asked to select items.

**Refused when**

- No row is selected when confirming: the user is asked to select items to unreserve.

**Evidence** [sales_order.js L552–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L552-L600) `<module>`; [subcontracting_order.js L410–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L410-L440) `<module>`; [subcontracting_order.js L386–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L386-L402) `<module>`; [stock_reservation_entry.py L2283–2295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2283-L2295) `get_stock_reservation_entries_for_voucher`

---
