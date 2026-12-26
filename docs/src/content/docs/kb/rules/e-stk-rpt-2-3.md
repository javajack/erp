---
title: "E-STK-RPT-2: rules 241 to 312"
description: "Rule catalogue for Stock reports (part 2), part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Stock reports (part 2)](/kb/inventory/e-stk-rpt-2/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-2-241"></a>

### E-STK-RPT-2-241 · Variance report screen filters and reposting action

`automation` · trigger `client` · applies to Stock Ledger Variance report, Repost Item Valuation · confidence high

The screen requires a company, offers stock items without serial numbers and enabled non-group warehouses, colours difference cells whose absolute value exceeds 0.001, and lets the user tick rows and create reposting entries for all of them after a confirmation. It calls the invariant check reposting method with the rows.

**Refused when**

- Refused in the browser when no row is ticked.

**Evidence** [stock_ledger_variance.js L14–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.js#L14-L75) `<module>`; [stock_ledger_variance.js L77–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.js#L77-L121) `<module>`

---

<a id="e-stk-rpt-2-242"></a>

### E-STK-RPT-2-242 · Projected quantity report assembly

`report` · trigger `report:Stock Projected Qty` · applies to Stock Projected Qty report · confidence high

The report warns when a valuation reposting is queued or running, reads the bins and the eligible items and builds one row per bin. A bin whose item is not eligible is skipped, as are rows not matching the selected `brand` or the selected item group and its sub-groups.

**Evidence** [stock_projected_qty.py L18–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L18-L43) `execute`; [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`

---

<a id="e-stk-rpt-2-243"></a>

### E-STK-RPT-2-243 · POS reservations are deducted from projected quantity

`calculation` · trigger `called-by:execute` · applies to Stock Projected Qty report · confidence high

For each listed bin the quantity reserved by POS invoices for that item and warehouse is read and, when non-zero, subtracted from the bin projected quantity; it is also shown in its own column. It counts submitted `POS Invoice` item and packed item quantities whose invoice has no consolidated invoice yet.

**Formula**

projected = bin projected_qty - reserved_qty_for_pos

**Evidence** [stock_projected_qty.py L52–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L52-L54) `execute`; [pos_invoice.py L1057–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1057-L1073) `get_pos_reserved_qty_from_table`; [pos_invoice.py L1048–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L1048-L1054) `get_pos_reserved_qty_map`

---

<a id="e-stk-rpt-2-244"></a>

### E-STK-RPT-2-244 · Reorder levels and shortage quantity

`calculation` · trigger `called-by:execute` · applies to Stock Projected Qty report · confidence high

The reorder level and reorder quantity are those of the item reorder row for the bin warehouse, the last one winning, else 0. When either is non-zero and the level is above the projected quantity, the shortage is level minus projected quantity; otherwise it is 0.

**Formula**

shortage = level - projected, when (level or reorder qty) and level &gt; projected

**Evidence** [stock_projected_qty.py L45–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L45-L58) `execute`

---

<a id="e-stk-rpt-2-245"></a>

### E-STK-RPT-2-245 · Columns of a projected quantity row

`report` · trigger `report:Stock Projected Qty` · applies to Stock Projected Qty report · confidence high

Each row gives item, name, description, item group, brand, warehouse, stock unit, actual, planned, requested, ordered, reserved, production reserved, production plan reserved, subcontract reserved, POS reserved, reserved stock, projected, reorder level, reorder quantity and shortage.

**Evidence** [stock_projected_qty.py L60–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L60-L84) `execute`; [stock_projected_qty.py L93–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L93-L230) `get_columns`

---

<a id="e-stk-rpt-2-246"></a>

### E-STK-RPT-2-246 · Projected quantity in an included unit

`report` · trigger `report:Stock Projected Qty` · applies to Stock Projected Qty report · confidence high

With `include_uom` each row uses the conversion factor of its item for that unit, and every convertible quantity column gets an extra column with the quantity divided by the factor, empty when there is no factor.

**Evidence** [stock_projected_qty.py L86–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L86-L90) `execute`; [utils.py L686–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L686-L724) `update_included_uom_in_report`

---

<a id="e-stk-rpt-2-247"></a>

### E-STK-RPT-2-247 · Bins read for the projected quantity report

`report` · trigger `called-by:execute` · applies to Stock Projected Qty report · confidence high

All `Bin` records are read ordered by item and warehouse, narrowed by item, by the company of the warehouse, and by a selected warehouse including the warehouses within its tree bounds. No user permission filter is applied to this query.

**Evidence** [stock_projected_qty.py L233–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L233-L286) `get_bin_list`

---

<a id="e-stk-rpt-2-248"></a>

### E-STK-RPT-2-248 · Items eligible for the projected quantity report

`report` · trigger `called-by:execute` · applies to Stock Projected Qty report · confidence high

Eligible items are enabled stock items that have at least one bin and whose end of life is later than today, empty or the zero date. An item filter narrows them.

**Edge cases**

- An item whose end of life is today or earlier is left out together with its stock.

**Evidence** [stock_projected_qty.py L289–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L289-L318) `get_item_map`

---

<a id="e-stk-rpt-2-249"></a>

### E-STK-RPT-2-249 · Reorder rows attached to the items

`data-model` · trigger `called-by:get_item_map` · applies to Stock Projected Qty report · confidence high

All `Item Reorder` rows, or those of the filtered item, are grouped by their item and attached to each eligible item, an item without any getting an empty list.

**Evidence** [stock_projected_qty.py L320–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L320-L338) `get_item_map`

---

<a id="e-stk-rpt-2-250"></a>

### E-STK-RPT-2-250 · Batch quantity comparison entry

`report` · trigger `report:Stock Qty vs Batch Qty` · applies to Stock Qty vs Batch Qty report · confidence high

The report accepts missing filters as empty and returns its columns and the mismatched batches.

**Evidence** [stock_qty_vs_batch_qty.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.py#L13-L20) `execute`

---

<a id="e-stk-rpt-2-251"></a>

### E-STK-RPT-2-251 · Batch quantity comparison columns

`report` · trigger `report:Stock Qty vs Batch Qty` · applies to Stock Qty vs Batch Qty report · confidence high

The columns are item code, item name, batch, batch quantity, stock quantity and difference.

**Evidence** [stock_qty_vs_batch_qty.py L23–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.py#L23-L39) `get_columns`

---

<a id="e-stk-rpt-2-252"></a>

### E-STK-RPT-2-252 · Batch stored quantity compared with ledger stock

`calculation` · trigger `report:Stock Qty vs Batch Qty` · applies to Stock Qty vs Batch Qty report, Batch · confidence high

Stock per batch is summed over the batch quantities returned by `get_batch_qty_for_stock`, asked for stock levels, including negative batches and ignoring reservations. It is compared with `batch_qty` of each enabled batch, narrowed by item and batch filters and by the company restriction on items. Only batches where stock quantity minus batch quantity is not exactly zero are listed, a batch without ledger stock counting as 0.

**Formula**

difference = stock_qty - batch_qty

**Evidence** [stock_qty_vs_batch_qty.py L42–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.py#L42-L104) `get_data`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`

---

<a id="e-stk-rpt-2-253"></a>

### E-STK-RPT-2-253 · Correcting the stored batch quantity

`posting` · trigger `api:erpnext.stock.report.stock_qty_vs_batch_qty.stock_qty_vs_batch_qty.update_batch_qty` · applies to Stock Qty vs Batch Qty report, Batch · confidence high

The method requires write permission on `Batch`, not counting shares. Without selected batches it does nothing. For each row, given as JSON text, it recomputes the batch stock for the batch and item with the same options as the report and writes the sum to `batch_qty` of the batch, 0 when nothing is found, then shows a success message.

**Refused when**

- Refused when the user lacks write permission on Batch.

**Edge cases**

- The client supplied item and batch are used; there is no check that the difference still exists.

**Evidence** [stock_qty_vs_batch_qty.py L106–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.py#L106-L130) `update_batch_qty`

---

<a id="e-stk-rpt-2-254"></a>

### E-STK-RPT-2-254 · Batch quantity comparison screen action

`automation` · trigger `client` · applies to Stock Qty vs Batch Qty report · confidence high

The screen offers Update Batch Qty only to users who can write `Batch`. It sends the ticked rows whose difference is not zero and refreshes, or asks for at least one such row. Non-zero differences are shown in red.

**Evidence** [stock_qty_vs_batch_qty.js L28–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.js#L28-L74) `<module>`

---

<a id="e-stk-rpt-2-255"></a>

### E-STK-RPT-2-255 · Serial count comparison checks the warehouse and lists items

`report` · trigger `report:Stock Qty vs Serial No Count` · applies to Stock Qty vs Serial No Count report · confidence high

The report first checks that the warehouse belongs to the selected company, then returns its columns and one row per serialised item for that warehouse.

**Refused when**

- Refused when the warehouse does not belong to the company.

**Evidence** [stock_qty_vs_serial_no_count.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L16-L20) `execute`; [stock_qty_vs_serial_no_count.py L23–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L23-L27) `validate_warehouse`

---

<a id="e-stk-rpt-2-256"></a>

### E-STK-RPT-2-256 · Serial count comparison columns

`report` · trigger `report:Stock Qty vs Serial No Count` · applies to Stock Qty vs Serial No Count report · confidence high

The columns are item code, item name, serial number count, stock quantity and difference.

**Evidence** [stock_qty_vs_serial_no_count.py L30–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L30-L45) `get_columns`

---

<a id="e-stk-rpt-2-257"></a>

### E-STK-RPT-2-257 · A group warehouse stands for itself and its descendants

`report` · trigger `called-by:get_data and sync_serial_no_status_for_warehouse` · applies to Stock Qty vs Serial No Count report · confidence high

For a group warehouse all descendant warehouses and the group itself are used; otherwise only the selected warehouse.

**Evidence** [stock_qty_vs_serial_no_count.py L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L48-L54) `get_warehouses`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

---

<a id="e-stk-rpt-2-258"></a>

### E-STK-RPT-2-258 · Serial number count against bin quantity

`calculation` · trigger `report:Stock Qty vs Serial No Count` · applies to Stock Qty vs Serial No Count report · confidence high

Items with serial numbers are listed, disabled ones only with `show_disabled_items`, under the company restriction on items. For each, the count of `Serial No` records with status Active or Expired in the warehouses is compared with the summed `actual_qty` of its bins there, 0 when there is no bin. Every item gets a row, also with no difference.

**Porting notes**

- Two queries are made per serialised item.

**Formula**

difference = serial count - stock qty

**Evidence** [stock_qty_vs_serial_no_count.py L57–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L57-L111) `get_data`

---

<a id="e-stk-rpt-2-259"></a>

### E-STK-RPT-2-259 · Queuing a serial number status sync

`permission` · trigger `api:erpnext.stock.report.stock_qty_vs_serial_no_count.stock_qty_vs_serial_no_count.sync_serial_no_status` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

The method, callable only by POST, requires write permission on `Serial No`, a warehouse that exists and, when given, an item that exists. It queues the sync on the long queue and tells the user to reload later; nothing is changed during the request.

**Refused when**

- Refused when the user may not write Serial No.
- Refused when the warehouse does not exist.
- Refused when a given item does not exist.

**Evidence** [stock_qty_vs_serial_no_count.py L117–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L117-L139) `sync_serial_no_status`

---

<a id="e-stk-rpt-2-260"></a>

### E-STK-RPT-2-260 · Serial number sync runs item by item

`automation` · trigger `called-by:queued job of sync_serial_no_status` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

The job expands the warehouse and, for every item with serial numbers (or only the given item), first corrects the serial numbers counted in those warehouses and then restores serial numbers the ledger shows as received there. Disabled items are included.

**Evidence** [stock_qty_vs_serial_no_count.py L142–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L142-L150) `sync_serial_no_status_for_warehouse`

---

<a id="e-stk-rpt-2-261"></a>

### E-STK-RPT-2-261 · Restoring serial numbers that are in stock

`state` · trigger `called-by:sync_serial_no_status_for_warehouse` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

Among the candidate serial numbers, those whose last ledger movement has a positive quantity into one of the warehouses are set to that warehouse with status Active, without changing the modification time. Others are left unchanged.

**Evidence** [stock_qty_vs_serial_no_count.py L153–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L153-L167) `restore_serial_nos_in_stock`

---

<a id="e-stk-rpt-2-262"></a>

### E-STK-RPT-2-262 · Serial numbers considered for restoring

`report` · trigger `called-by:restore_serial_nos_in_stock` · applies to Stock Qty vs Serial No Count report · confidence high

Candidates are serial numbers with a submitted, uncancelled inward bundle line of the item in the warehouses whose master is not Active or Expired, or records a warehouse outside them.

**Evidence** [stock_qty_vs_serial_no_count.py L170–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L170-L191) `get_serial_nos_received_in`

---

<a id="e-stk-rpt-2-263"></a>

### E-STK-RPT-2-263 · Correcting serial numbers that left the warehouse

`state` · trigger `called-by:sync_serial_no_status_for_warehouse` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

Serial numbers of the item with status Active or Expired in the warehouses are checked against their last ledger movement. Those whose last movement is inward into the recorded warehouse are kept; all others are reset from that movement.

**Edge cases**

- An Expired serial number that is still in stock is left untouched.

**Evidence** [stock_qty_vs_serial_no_count.py L194–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L194-L217) `sync_serial_no_status_for_item`

---

<a id="e-stk-rpt-2-264"></a>

### E-STK-RPT-2-264 · State written to a serial number from its last movement

`state` · trigger `called-by:sync_serial_no_status_for_item` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

Without any movement the serial number loses its warehouse and becomes Inactive. Otherwise the standard status rule is applied to the movement: inward gives Active; an outward movement gives Delivered, Consumed for consuming stock entry purposes, or Inactive for purchase vouchers and purposes that deactivate. The warehouse is kept only when the status is Active, and the modification time is not changed.

**Evidence** [stock_qty_vs_serial_no_count.py L220–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L220-L239) `set_serial_no_state_from_ledger`; [serial_batch_bundle.py L43–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L43-L54) `get_serial_no_status`; [serial_batch_bundle.py L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L57-L72) `get_status_for_serial_nos`

---

<a id="e-stk-rpt-2-265"></a>

### E-STK-RPT-2-265 · Last movement of serial numbers from bundles, then old ledger text

`calculation` · trigger `called-by:restore_serial_nos_in_stock and sync_serial_no_status_for_item` · applies to Stock Qty vs Serial No Count report · confidence high

The last movement is taken from serial and batch bundles; only for serial numbers not found there is the older text field of the ledger consulted.

**Evidence** [stock_qty_vs_serial_no_count.py L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L242-L247) `get_last_ledger_moves`

---

<a id="e-stk-rpt-2-266"></a>

### E-STK-RPT-2-266 · Bundle movements are read in chunks

`data-model` · trigger `called-by:get_last_ledger_moves` · applies to Stock Qty vs Serial No Count report · confidence high

Serial numbers are looked up in chunks of `SYNC_CHUNK_SIZE` 1000 and each result is kept by serial number.

**Evidence** [stock_qty_vs_serial_no_count.py L250–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L250-L256) `get_last_bundle_moves`; [stock_qty_vs_serial_no_count.py L114–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L114-L114) `<module>`

---

<a id="e-stk-rpt-2-267"></a>

### E-STK-RPT-2-267 · Which bundle movement is the last one

`calculation` · trigger `called-by:get_last_bundle_moves` · applies to Stock Qty vs Serial No Count report · confidence high

Only submitted, uncancelled bundles of the item that are linked to an uncancelled ledger row count, so reservation bundles are ignored. The last movement per serial number is the latest by posting time of the line, or of the bundle when the line has none, and then by creation of the ledger row. It gives quantity, warehouse and voucher.

**Evidence** [stock_qty_vs_serial_no_count.py L259–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L259-L302) `get_last_bundle_moves_chunk`

---

<a id="e-stk-rpt-2-268"></a>

### E-STK-RPT-2-268 · Last movement of pre-bundle serial numbers

`calculation` · trigger `called-by:get_last_ledger_moves` · applies to Stock Qty vs Serial No Count report · confidence high

Uncancelled ledger rows of the item with serial text are read oldest first; each listed serial number that is still being looked for takes the row warehouse and voucher with a quantity of plus 1 for a positive row and minus 1 otherwise, so the latest row wins.

**Evidence** [stock_qty_vs_serial_no_count.py L305–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L305-L327) `set_legacy_last_moves`

---

<a id="e-stk-rpt-2-269"></a>

### E-STK-RPT-2-269 · Serial comparison screen and sync button

`automation` · trigger `client` · applies to Stock Qty vs Serial No Count report · confidence high

Company and warehouse are required filters and the warehouse list is limited to the company. The Sync Serial No Status button asks for a warehouse and a confirmation before calling the sync method. Non-zero differences are shown in red.

**Evidence** [stock_qty_vs_serial_no_count.js L4–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.js#L4-L70) `<module>`

---

<a id="e-stk-rpt-2-270"></a>

### E-STK-RPT-2-270 · Valuation comparison checks its filters

`report` · trigger `report:Stock Valuation Comparison` · applies to Stock Valuation Comparison report · confidence high

The report refuses a from date later than the to date and a missing company, checks the user permission on the company, and returns its columns and rows. It is offered to Stock Manager and Accounts Manager.

**Refused when**

- Refused when the from date is later than the to date.
- Refused when no company is selected.
- Refused when the user may not access the company.

**Evidence** [stock_valuation_comparison.py L47–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L47-L56) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [stock_ledger_entries_of_cancelled_vouchers.py L23–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L23-L29) `validate_company_permission`; [stock_valuation_comparison.json L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.json#L1-L30) `<module>`

---

<a id="e-stk-rpt-2-271"></a>

### E-STK-RPT-2-271 · Assembling the valuation comparison

`report` · trigger `report:Stock Valuation Comparison` · applies to Stock Valuation Comparison report · confidence high

The tolerance is the `tolerance` filter, or the default when it is missing or empty. For the item and warehouse pairs in scope the report finds the latest Adjustment Entry up to the to date and the pending reposts, then replays each pair's expected valuation up to the to date and keeps the rows to show. Each shown row carries the name of the pending repost of its pair.

**Evidence** [stock_valuation_comparison.py L59–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L59-L83) `get_data`

---

<a id="e-stk-rpt-2-272"></a>

### E-STK-RPT-2-272 · Rows compared and where the replay stops

`report` · trigger `called-by:get_data` · applies to Stock Valuation Comparison report · confidence high

Entries before `from_date` are replayed but not compared. The `show` filter defaults to the first difference per item and warehouse. A row is listed when all entries are requested or when it has a difference, and in first difference mode the replay of that pair stops at the first listed difference.

**Evidence** [stock_valuation_comparison.py L95–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L95-L121) `get_rows_to_show`; [stock_valuation_comparison.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L29-L31) `<module>`

---

<a id="e-stk-rpt-2-273"></a>

### E-STK-RPT-2-273 · Differences settled by an Adjustment Entry are hidden

`report` · trigger `called-by:get_rows_to_show` · applies to Stock Valuation Comparison report, Stock Reconciliation · confidence high

A differing entry posted before the latest Adjustment Entry of its item and warehouse is marked `adjusted_by` that voucher. Unless `show_adjusted_differences` is set, it no longer counts as a difference, and when all entries are shown its difference figures are set to zero.

**Evidence** [stock_valuation_comparison.py L104–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L104-L113) `get_rows_to_show`

---

<a id="e-stk-rpt-2-274"></a>

### E-STK-RPT-2-274 · Content of a comparison row

`report` · trigger `called-by:get_rows_to_show` · applies to Stock Valuation Comparison report · confidence high

A row holds the ledger entry identity, date, time, voucher, bundle, batch and quantity, the ledger balance quantity, value change, valuation rate and stock value, the expected values of the same four figures and the basis of the expectation, and then the differences.

**Evidence** [stock_valuation_comparison.py L124–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L124-L150) `make_comparison_row`

---

<a id="e-stk-rpt-2-275"></a>

### E-STK-RPT-2-275 · Difference and tolerance rule of the valuation comparison

`calculation` · trigger `called-by:make_comparison_row` · applies to Stock Valuation Comparison report · confidence high

For balance quantity, value change, valuation rate and stock value the difference is ledger minus expected. The rate is not compared when the expected balance quantity is zero. A difference whose absolute value is below the larger of the tolerance and 1e-9 is set to zero, and the row is flagged when any of the four remains non-zero.

**Formula**

difference = actual - expected; zero if abs(difference) &lt; max(tolerance, 1e-9)

**Evidence** [stock_valuation_comparison.py L153–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L153-L171) `set_differences`; [stock_valuation_comparison.py L33–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L33-L44) `<module>`

---

<a id="e-stk-rpt-2-276"></a>

### E-STK-RPT-2-276 · Item and warehouse pairs of the valuation comparison

`report` · trigger `called-by:get_data` · applies to Stock Valuation Comparison report · confidence high

Pairs are the `Bin` records of stock items in warehouses of the company, ordered by item and warehouse, narrowed by item, by item group with sub-groups, by warehouse with its descendants and by the item and warehouse user permissions that apply to the ledger.

**Evidence** [stock_valuation_comparison.py L174–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L174-L212) `get_item_warehouses`; [stock_ledger_entries_of_cancelled_vouchers.py L44–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L44-L58) `get_allowed_values`

---

<a id="e-stk-rpt-2-277"></a>

### E-STK-RPT-2-277 · Default tolerance of the valuation comparison

`defaulting` · trigger `called-by:get_data` · applies to Stock Valuation Comparison report · confidence high

The default tolerance is one unit of the stock value precision. The screen, however, presets the Ignore Differences Below filter to 0.01.

**Formula**

tolerance = 1 / 10^precision

**Evidence** [stock_valuation_comparison.py L215–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L215-L216) `get_default_tolerance`; [stock_valuation_comparison.js L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L74-L82) `<module>`

---

<a id="e-stk-rpt-2-278"></a>

### E-STK-RPT-2-278 · Columns of the valuation comparison

`report` · trigger `report:Stock Valuation Comparison` · applies to Stock Valuation Comparison report · confidence high

The columns are posting date and time, item, warehouse, voucher type and number, bundle and quantity change; then for balance quantity, change in stock value, valuation rate and balance stock value the ledger figure, the expected figure and ledger minus expected; then the basis of the expected value, the adjusting `Stock Reconciliation`, the pending `Repost Item Valuation` and the ledger entry.

**Evidence** [stock_valuation_comparison.py L219–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L219-L330) `get_columns`; [stock_valuation_comparison.py L331–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L331-L373) `get_columns`

---

<a id="e-stk-rpt-2-279"></a>

### E-STK-RPT-2-279 · Pending reposts of the compared items and warehouses

`state` · trigger `called-by:get_data and get_repost_preview` · applies to Stock Valuation Comparison report, Repost Item Valuation · confidence high

A pending repost is a submitted `Repost Item Valuation` based on Item and Warehouse whose status is Queued or In Progress. The records of the listed items are read oldest posting date and time first and the first one per item and warehouse is kept. With no pairs nothing is read.

**Edge cases**

- A pending repost based on a transaction is not detected here.

**Evidence** [stock_valuation_comparison.py L376–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L376-L395) `get_pending_reposts`; [stock_valuation_comparison.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L35-L35) `<module>`

---

<a id="e-stk-rpt-2-280"></a>

### E-STK-RPT-2-280 · Which difference of each item and warehouse is fixed

`validation` · trigger `called-by:get_repost_preview and make_adjustment_entry` · applies to Stock Valuation Comparison report, Stock Ledger Entry · confidence high

The given ledger entry names, a list or its JSON text, must not be empty. After the company permission check, the uncancelled entries of the company among those names are read, further limited to the permitted items and warehouses, oldest first by posting time then creation; the earliest per item and warehouse is where the fix starts.

**Refused when**

- Refused when no entries are given.
- Refused when the user may not access the company.

**Edge cases**

- The server does not recheck that a given entry still has a difference.
- Names of cancelled entries or of another company are ignored without a message.

**Evidence** [stock_valuation_comparison.py L398–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L398-L421) `get_differences_to_fix`; [stock_ledger_entries_of_cancelled_vouchers.py L23–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L23-L29) `validate_company_permission`; [stock_ledger_entries_of_cancelled_vouchers.py L32–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L32-L58) `get_allowed_values`

---

<a id="e-stk-rpt-2-281"></a>

### E-STK-RPT-2-281 · Unsaved repost built from a difference

`defaulting` · trigger `called-by:get_repost_blocked_reason and make_repost_entries` · applies to Stock Valuation Comparison report, Repost Item Valuation · confidence high

The repost is a new `Repost Item Valuation` based on Item and Warehouse with the company, item, warehouse and the posting date and time of the first differing entry.

**Evidence** [stock_valuation_comparison.py L424–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L424-L435) `get_repost`

---

<a id="e-stk-rpt-2-282"></a>

### E-STK-RPT-2-282 · Trial validation tells why a repost would be refused

`validation` · trigger `called-by:get_repost_preview` · applies to Stock Valuation Comparison report, Repost Item Valuation · confidence high

The unsaved repost is validated; a validation error becomes the blocked reason as text, otherwise there is none. Queued messages are cleared in both cases. Other kinds of error are not caught.

**Edge cases**

- Reasons include the checks of the repost itself, such as a closed period or frozen accounts or stock.

**Evidence** [stock_valuation_comparison.py L438–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L438-L445) `get_repost_blocked_reason`; [repost_item_valuation.py L108–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L108-L122) `RepostItemValuation.validate`

**Tests cited** `TestStockValuationComparison.test_repost_into_frozen_accounts_is_left_out`

---

<a id="e-stk-rpt-2-283"></a>

### E-STK-RPT-2-283 · Preview of the reposts for the selected differences

`report` · trigger `api:erpnext.stock.report.stock_valuation_comparison.stock_valuation_comparison.get_repost_preview` · applies to Stock Valuation Comparison report, Repost Item Valuation · confidence high

The user needs create permission on `Repost Item Valuation`. One row is returned per item and warehouse from its first selected difference, with posting date and time, fiscal year name, past fiscal year flag, any pending repost and, only when none is pending, the blocked reason.

**Refused when**

- Refused when the user may not create Repost Item Valuation.

**Evidence** [stock_valuation_comparison.py L448–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L448-L480) `get_repost_preview`

---

<a id="e-stk-rpt-2-284"></a>

### E-STK-RPT-2-284 · Flag for reposting into a past fiscal year

`calculation` · trigger `called-by:get_repost_preview` · applies to Stock Valuation Comparison report · confidence high

The fiscal years of the company containing today and containing the entry date are looked up without raising an error. The fiscal year name is empty when none contains the entry date. The past year flag is true only when a current fiscal year exists and the entry date is before its start date.

**Evidence** [stock_valuation_comparison.py L457–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L457-L472) `get_repost_preview`; [utils.py L83–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L83-L96) `get_fiscal_year`

---

<a id="e-stk-rpt-2-285"></a>

### E-STK-RPT-2-285 · Creating reposts for the selected differences

`posting` · trigger `api:erpnext.stock.report.stock_valuation_comparison.stock_valuation_comparison.make_repost_entries` · applies to Stock Valuation Comparison report, Repost Item Valuation · confidence high

Callable only by POST with create and submit permission on `Repost Item Valuation`. It rebuilds the preview; rows with a pending repost or a blocked reason are reported as not created with that reason. Every other repost is inserted and submitted; a validation error rolls back that one only and is reported, and the rest continue. The result lists the created and not created rows.

**Refused when**

- Refused when the user may not create Repost Item Valuation.
- Refused when the user may not submit Repost Item Valuation.

**Edge cases**

- Errors other than validation errors stop the whole request.

**Evidence** [stock_valuation_comparison.py L483–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L483-L515) `make_repost_entries`

---

<a id="e-stk-rpt-2-286"></a>

### E-STK-RPT-2-286 · Differences an adjustment date can settle

`validation` · trigger `api:erpnext.stock.report.stock_valuation_comparison.stock_valuation_comparison.make_adjustment_entry` · applies to Stock Valuation Comparison report, Stock Reconciliation · confidence high

Callable only by POST with create permission on `Stock Reconciliation`. The adjustment moment combines the given date and time. An item and warehouse whose first selected difference is posted at or after that moment is not adjusted and reported with the difference date; the others go on to the draft entry.

**Refused when**

- Refused when the user may not create Stock Reconciliation.

**Evidence** [stock_valuation_comparison.py L518–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L518-L547) `make_adjustment_entry`

---

<a id="e-stk-rpt-2-287"></a>

### E-STK-RPT-2-287 · Draft Adjustment Entry from the comparison

`posting` · trigger `called-by:make_adjustment_entry` · applies to Stock Valuation Comparison report, Stock Reconciliation · confidence high

The remaining pairs are passed to the adjustment entry builder. Pairs with no plan or with a plan reason are reported as not adjusted, the reason being that of the plan or that there are no stock transactions by then. The entry name is returned only when it received item rows. The builder prepares a `Stock Reconciliation` with purpose Adjustment Entry, flagged as made from the valuation comparison, with the chosen date and time as set posting time, the given difference account or else the company stock adjustment account, and the company cost centre. It adds the rows of every plan without a reason and saves it as a draft only when there are rows.

**Open questions**

- How the adjustment plans and their rows are computed belongs to the adjustment module and is not described here.

**Evidence** [stock_valuation_comparison.py L549–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L549-L564) `make_adjustment_entry`; [valuation_adjustment.py L317–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L317-L341) `make_adjustment_entry`; [valuation_adjustment.py L344–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L344-L347) `get_stock_adjustment_account`; [valuation_adjustment.py L350–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L350-L360) `make_item_row`

---

<a id="e-stk-rpt-2-288"></a>

### E-STK-RPT-2-288 · Repost and Adjustment Entry actions of the comparison screen

`automation` · trigger `client` · applies to Stock Valuation Comparison report · confidence high

Both actions use the ticked rows, or every shown row when none is ticked, keeping only those with a difference. Repost shows a preview, leaves out pending and blocked rows, warns when past fiscal years are touched, asks for confirmation and then creates the reposts. Adjustment Entry asks for a date (default today), a time (default midnight) and an optional account, then opens the draft.

**Refused when**

- Refused in the browser when there is no difference among the rows.

**Evidence** [stock_valuation_comparison.js L109–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L109-L120) `<module>`; [stock_valuation_comparison.js L134–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L134-L190) `<module>`; [stock_valuation_comparison.js L219–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L219-L269) `<module>`

---

<a id="e-stk-rpt-2-289"></a>

### E-STK-RPT-2-289 · Total Stock Summary entry and columns

`report` · trigger `report:Total Stock Summary` · applies to Total Stock Summary report · confidence high

Missing filters count as empty. The first column is Warehouse when `group_by` is Warehouse and Company otherwise, followed by item, description and current quantity.

**Evidence** [total_stock_summary.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L12-L18) `execute`; [total_stock_summary.py L21–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L21-L33) `get_columns`

---

<a id="e-stk-rpt-2-290"></a>

### E-STK-RPT-2-290 · Total stock is summed from bins per item

`calculation` · trigger `report:Total Stock Summary` · applies to Total Stock Summary report · confidence high

Quantity is the sum of `actual_qty` of bins that are not zero, joined to their item and warehouse, per item and per warehouse or company. Disabled items are not excluded, and a sum of offsetting bins can show as zero.

**Formula**

actual_qty = sum(Bin.actual_qty where actual_qty != 0)

**Evidence** [total_stock_summary.py L36–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L36-L48) `get_total_stock`; [total_stock_summary.py L61–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L61-L65) `get_total_stock`

---

<a id="e-stk-rpt-2-291"></a>

### E-STK-RPT-2-291 · Grouping and company filter of Total Stock Summary

`report` · trigger `report:Total Stock Summary` · applies to Total Stock Summary report · confidence high

Grouped by warehouse, the selected company limits the warehouses. In any other case rows are grouped by the warehouse company and the company filter is not applied.

**Evidence** [total_stock_summary.py L53–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L53-L59) `get_total_stock`

---

<a id="e-stk-rpt-2-292"></a>

### E-STK-RPT-2-292 · Warehouse user permission in Total Stock Summary

`permission` · trigger `report:Total Stock Summary` · applies to Total Stock Summary report · confidence high

When the user has warehouse user permissions applicable to `Stock Entry`, only bins of those warehouses are counted, also in company totals.

**Evidence** [total_stock_summary.py L50–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L50-L51) `get_total_stock`

**Tests cited** `TestTotalStockSummary.test_company_totals_count_only_permitted_warehouses`, `TestTotalStockSummary.test_permission_for_another_doctype_does_not_limit_company_totals`

---

<a id="e-stk-rpt-2-293"></a>

### E-STK-RPT-2-293 · Total Stock Summary screen filters

`defaulting` · trigger `client` · applies to Total Stock Summary report · confidence high

`group_by` is required and offers Warehouse (default) and Company. Company is required, defaults to the user company and is hidden when grouping by company.

**Evidence** [total_stock_summary.js L4–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.js#L4-L24) `<module>`

---

<a id="e-stk-rpt-2-294"></a>

### E-STK-RPT-2-294 · Checks before the warehouse wise balance report runs

`validation` · trigger `report:Warehouse wise Item Balance Age and Value` · applies to Warehouse wise Item Balance Age and Value report · confidence high

The from date must not be later than the to date. A reposting notice is shown when a valuation repost is queued or running. Without an item or warehouse filter the report refuses to run when more than 500000 uncancelled ledger entries exist in the whole system.

**Refused when**

- Refused when the from date is later than the to date.
- Refused when neither item nor warehouse is filtered and the ledger is larger than the limit.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L28–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L28-L34) `execute`; [warehouse_wise_item_balance_age_and_value.py L131–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L131-L138) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`

---

<a id="e-stk-rpt-2-295"></a>

### E-STK-RPT-2-295 · Permitted warehouses of the balance and age report

`permission` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

When the user has warehouse permissions applicable to `Stock Ledger Entry`, the warehouse filter is replaced by the permitted non-group warehouses, intersected with the selected warehouses and their descendants. If none remains, only the fixed columns and no rows are returned.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L97–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L97-L110) `apply_permitted_warehouses`; [warehouse_wise_item_balance_age_and_value.py L36–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L36-L38) `execute`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_only_permitted_warehouses_are_shown`, `TestWarehouseWiseItemBalanceAgeAndValue.test_hidden_descendants_of_a_permitted_group_are_not_shown`, `TestWarehouseWiseItemBalanceAgeAndValue.test_permission_for_another_doctype_does_not_limit_warehouses`

---

<a id="e-stk-rpt-2-296"></a>

### E-STK-RPT-2-296 · Warehouses shown as quantity columns

`report` · trigger `called-by:execute and apply_permitted_warehouses` · applies to Warehouse wise Item Balance Age and Value report · confidence high

Without a warehouse filter all non-group warehouses of the company are used. A filter, single or multiple, is expanded to the non-group warehouses within the trees of the selected ones; unknown names give no warehouse. The list is ordered by name.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L141–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L141-L168) `get_warehouse_list`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_group_warehouse_filter_expands_to_children`, `TestWarehouseWiseItemBalanceAgeAndValue.test_multiple_warehouse_filter`, `TestWarehouseWiseItemBalanceAgeAndValue.test_group_warehouse_gets_no_column_of_its_own`

---

<a id="e-stk-rpt-2-297"></a>

### E-STK-RPT-2-297 · Items and ledger rows read for the balance report

`report` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

An item filter is used as given; otherwise stock items are selected by item group including its sub-groups. Uncancelled ledger rows of those items up to the end of the to date are read in posting and creation order, limited by company, warehouse filter and user permissions on warehouse and company.

**Refused when**

- Refused when From Date is missing.
- Refused when To Date is missing.

**Edge cases**

- When an item group matches no item, the empty item list applies no item filter and all items are reported.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L40–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L40-L43) `execute`; [stock_analytics.py L295–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L295-L305) `get_items`; [stock_analytics.py L328–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L328-L337) `get_stock_ledger_entries`; [stock_analytics.py L344–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L344-L365) `apply_conditions`

---

<a id="e-stk-rpt-2-298"></a>

### E-STK-RPT-2-298 · Opening, inward, outward and balance per company, item and warehouse

`calculation` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

Rows are accumulated per company, item and warehouse. The quantity change is the ledger quantity, except for a `Stock Reconciliation` row without batch, where it is the balance after the row minus the running balance. Rows before the from date add to opening; rows up to the to date add to inward when the change rounded at float precision is zero or more, else to outward as absolute amounts. Balance quantity and value accumulate all rows and the last valuation rate is kept.

**Settings**

- float_precision system default, 3 when unset

**Evidence** [warehouse_wise_item_balance_age_and_value.py L179–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L179-L224) `get_item_warehouse_map`; [warehouse_wise_item_balance_age_and_value.py L231–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L231-L232) `get_group_by_key`

---

<a id="e-stk-rpt-2-299"></a>

### E-STK-RPT-2-299 · Rows without any figure are removed

`report` · trigger `called-by:get_item_warehouse_map` · applies to Warehouse wise Item Balance Age and Value report · confidence high

Every figure of a group except the valuation rate is rounded at float precision; a group whose figures are all zero is dropped. A zero balance with movements in the period remains.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L226–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L226-L228) `get_item_warehouse_map`; [stock_balance.py L976–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L976-L1002) `filter_items_with_no_transactions`

---

<a id="e-stk-rpt-2-300"></a>

### E-STK-RPT-2-300 · One row per item with value and warehouse quantities

`calculation` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

For each item and warehouse group of a known item, the balance quantity is placed in the column of its warehouse and the balance value counted only if the warehouse has a column. Values and quantities are then summed per item across warehouses. Item name, item group and brand are shown with the value.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L51–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L51-L67) `execute`; [warehouse_wise_item_balance_age_and_value.py L73–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L73-L74) `execute`; [warehouse_wise_item_balance_age_and_value.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L83-L87) `execute`; [warehouse_wise_item_balance_age_and_value.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L113-L114) `get_itemwise_brand`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_balance_qty_and_value`, `TestWarehouseWiseItemBalanceAgeAndValue.test_multiple_item_filter`, `TestWarehouseWiseItemBalanceAgeAndValue.test_quantity_columns_keep_fractions`

---

<a id="e-stk-rpt-2-301"></a>

### E-STK-RPT-2-301 · Average age of each item

`calculation` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

FIFO ageing is generated with the report filters and aggregated per item. An item without ageing data is left out entirely. The age is the quantity weighted number of days from each queue slot date to the to date, rounded to 2 decimals, and 0 when the queue is empty or its quantity is zero.

**Formula**

age = round(sum(date_diff(to_date, date of slot) * qty) / sum(qty), 2)

**Evidence** [warehouse_wise_item_balance_age_and_value.py L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L46-L46) `execute`; [warehouse_wise_item_balance_age_and_value.py L69–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L69-L81) `execute`; [stock_ageing.py L129–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L129-L135) `get_average_age`; [stock_ageing.py L323–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L323-L327) `FIFOSlots.generate`

---

<a id="e-stk-rpt-2-302"></a>

### E-STK-RPT-2-302 · Hiding items with zero total quantity

`report` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

An item whose warehouse quantities total exactly zero is left out only when `filter_total_zero_qty` is set; negative totals are always shown. The screen sets the filter by default.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L89-L92) `execute`; [warehouse_wise_item_balance_age_and_value.js L87–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.js#L87-L93) `<module>`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_negative_balances_are_not_filtered_as_zero`

---

<a id="e-stk-rpt-2-303"></a>

### E-STK-RPT-2-303 · Columns of the balance and age report

`report` · trigger `report:Warehouse wise Item Balance Age and Value` · applies to Warehouse wise Item Balance Age and Value report · confidence high

The fixed columns are item, item name, item group, brand, value and age. A total quantity column is added when more than one warehouse is listed, followed by one quantity column per warehouse.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L117–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L117-L128) `get_columns`; [warehouse_wise_item_balance_age_and_value.py L171–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L171-L176) `add_warehouse_column`; [warehouse_wise_item_balance_age_and_value.py L93–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L93-L94) `execute`

---

<a id="e-stk-rpt-2-304"></a>

### E-STK-RPT-2-304 · Balance and age screen filters

`defaulting` · trigger `client` · applies to Warehouse wise Item Balance Age and Value report · confidence high

Company, from date (default one month ago) and to date (default today) are required. Items and warehouses accept several values; the item choices are stock items of the selected item group and the warehouse choices those of the company.

**Evidence** [warehouse_wise_item_balance_age_and_value.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.js#L4-L35) `<module>`; [warehouse_wise_item_balance_age_and_value.js L44–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.js#L44-L92) `<module>`

---

<a id="e-stk-rpt-2-305"></a>

### E-STK-RPT-2-305 · Warehouse Wise Stock Balance entry

`report` · trigger `report:Warehouse Wise Stock Balance` · applies to Warehouse Wise Stock Balance report · confidence high

The report returns its columns and the warehouse tree rows. It is linked from the Stock workspace.

**Evidence** [warehouse_wise_stock_balance.py L22–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L22-L27) `execute`; [stock.json L80–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/workspace/stock/stock.json#L80-L86) `<module>`

---

<a id="e-stk-rpt-2-306"></a>

### E-STK-RPT-2-306 · Stock value per warehouse from the ledger

`calculation` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

The balance of a warehouse is the sum of `stock_value_difference` of its uncancelled ledger entries with docstatus below 2, limited to the company when given. There is no date limit, and a warehouse without entries has 0.

**Formula**

stock_balance = sum(stock_value_difference)

**Evidence** [warehouse_wise_stock_balance.py L30–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L30-L44) `get_warehouse_wise_balance`; [warehouse_wise_stock_balance.py L61–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L61-L65) `get_data`

---

<a id="e-stk-rpt-2-307"></a>

### E-STK-RPT-2-307 · Warehouses listed and company permission

`permission` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence medium

Warehouses of the selected company are read in tree order; when the user has company permissions applicable to `Warehouse`, the company must also be among them. No warehouse user permission is applied by this code.

**Open questions**

- Whether the framework list call applies further user permissions is outside this repository.

**Evidence** [warehouse_wise_stock_balance.py L47–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L47-L57) `get_warehouses`

**Tests cited** `TestWarehouseWiseStockBalance.test_company_user_permission_limits_warehouses`

---

<a id="e-stk-rpt-2-308"></a>

### E-STK-RPT-2-308 · Tree indent of warehouse rows

`report` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

Each warehouse indent is its parent indent plus one; a warehouse whose parent is not listed is at level 0. Parents come before children because of the tree order.

**Evidence** [warehouse_wise_stock_balance.py L76–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L76-L81) `update_indent`

---

<a id="e-stk-rpt-2-309"></a>

### E-STK-RPT-2-309 · Child balances roll up into parent warehouses

`calculation` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

Walking the list in reverse tree order, each warehouse balance, including what it received from its own children, is added to its parent. A group keeps its own ledger value on top.

**Evidence** [warehouse_wise_stock_balance.py L84–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L84-L90) `set_balance_in_parent`

**Tests cited** `TestWarehouseWiseStockBalance.test_nested_warehouses_roll_up_and_indent`

---

<a id="e-stk-rpt-2-310"></a>

### E-STK-RPT-2-310 · Disabled warehouses in the warehouse balance tree

`report` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

Unless `show_disabled_warehouses` is set, a disabled warehouse is hidden only when its rolled up balance is zero; its value stays in the parents either way.

**Evidence** [warehouse_wise_stock_balance.py L67–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L67-L73) `get_data`

**Tests cited** `TestWarehouseWiseStockBalance.test_disabled_warehouses_with_stock_stay_in_the_totals`, `TestWarehouseWiseStockBalance.test_empty_disabled_warehouse_shows_only_when_asked`

---

<a id="e-stk-rpt-2-311"></a>

### E-STK-RPT-2-311 · Columns of the warehouse balance tree

`report` · trigger `report:Warehouse Wise Stock Balance` · applies to Warehouse Wise Stock Balance report · confidence high

The columns are warehouse and stock balance, with a disabled check column when disabled warehouses are requested.

**Evidence** [warehouse_wise_stock_balance.py L93–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L93-L115) `get_columns`

---

<a id="e-stk-rpt-2-312"></a>

### E-STK-RPT-2-312 · Warehouse balance screen settings

`defaulting` · trigger `client` · applies to Warehouse Wise Stock Balance report · confidence high

Company is required and defaults to the user company; showing disabled warehouses is off by default. Rows form a tree on the parent warehouse with an initial depth of 3.

**Evidence** [warehouse_wise_stock_balance.js L4–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.js#L4-L25) `<module>`

---
