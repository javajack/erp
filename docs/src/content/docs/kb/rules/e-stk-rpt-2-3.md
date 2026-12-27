---
title: "E-STK-RPT-2: rules 249 to 311"
description: "Rule catalogue for Stock reports (part 2), part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Stock reports (part 2)](/kb/inventory/e-stk-rpt-2/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rpt-2-249"></a>

### E-STK-RPT-2-249 · Creating repost entries from the diagnostic reports

`automation` · trigger `api:erpnext.stock.report.stock_ledger_invariant_check.stock_ledger_invariant_check.create_reposting_entries, client` · applies to Repost Item Valuation · confidence high

`create_reposting_entries` accepts only POST requests and takes report rows as a list or JSON text. For each row it creates and submits a `Repost Item Valuation` based on Item and Warehouse, with status Queued, from the row's posting date and time, with `allow_negative_stock` set to 1. The item and warehouse arguments, when given, override those of the row. A duplicate entry error skips that row silently. When at least one entry was created, a message lists links to them; otherwise nothing is shown.

**Edge cases**

- The invariant check screen allows exactly one checked row and passes its item and warehouse filters. The variance screen allows several rows and passes none, so each row's own item and warehouse are used.
- The method has no role check of its own and does not bypass permissions, so creating and submitting relies on the user's rights on `Repost Item Valuation`.

**Porting notes**

- The method does not set the company; it relies on the validation of `Repost Item Valuation`.

**Evidence** [stock_ledger_invariant_check.py L324–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.py#L324-L353) `create_reposting_entries`; [stock_ledger_invariant_check.js L69–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_invariant_check/stock_ledger_invariant_check.js#L69-L86) `<module>`; [stock_ledger_variance.js L103–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_variance/stock_ledger_variance.js#L103-L120) `<module>`

---

<a id="e-stk-rpt-2-250"></a>

### E-STK-RPT-2-250 · Numeric noise floor and pending repost statuses

`calculation` · trigger `called-by:make_comparison_row` · applies to Stock Valuation Comparison, Repost Item Valuation · confidence high

Differences smaller than the larger of the tolerance and 1e-9 count as zero. Reposts in status Queued or In Progress count as pending.

**Evidence** [stock_valuation_comparison.py L33–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L33-L35) `<module>`; [stock_valuation_comparison.py L165–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L165-L167) `<module>`

---

<a id="e-stk-rpt-2-251"></a>

### E-STK-RPT-2-251 · Serial synchronisation chunk size and analytics opening key

`data-model` · trigger `called-by:get_last_bundle_moves` · applies to Stock Qty vs Serial No Count, Stock Analytics · confidence high

Last bundle movements of serial numbers are read in chunks of 1000. Stock Analytics keeps the balance from before the range under an internal key (`OPENING_KEY`) beside the period buckets.

**Evidence** [stock_qty_vs_serial_no_count.py L114–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L114-L114) `<module>`; [stock_qty_vs_serial_no_count.py L252–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L252-L253) `<module>`; [stock_analytics.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L20-L20) `<module>`

---

<a id="e-stk-rpt-2-252"></a>

### E-STK-RPT-2-252 · Bins read for the projected quantity report

`report` · trigger `called-by:execute` · applies to Stock Projected Qty report · confidence high

The projected quantity report reads `Bin` records ordered by item and warehouse. An `item_code` filter keeps one item, a `company` filter keeps bins whose warehouse belongs to that company, and a `warehouse` filter keeps the selected warehouse and the warehouses within its `lft` and `rgt` tree bounds. The filters combine. No user permission condition is added by this query.

**Edge cases**

- A warehouse filter naming a warehouse that does not exist is ignored, so bins of all warehouses are read.

**Evidence** [stock_projected_qty.py L233–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L233-L286) `get_bin_list`

---

<a id="e-stk-rpt-2-253"></a>

### E-STK-RPT-2-253 · Items eligible for the projected quantity report

`report` · trigger `called-by:execute` · applies to Stock Projected Qty report · confidence high

Eligible items for the projected quantity report are stock items (`is_stock_item`) that are not disabled, have at least one bin, and whose `end_of_life` is later than today, empty or the zero date. An `item_code` filter narrows them. With `include_uom`, each item also carries the `conversion_factor` of that unit from `UOM Conversion Detail`, empty when the item has no such unit.

**Edge cases**

- An item whose end of life is today or earlier is left out together with its stock.

**Evidence** [stock_projected_qty.py L289–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L289-L318) `get_item_map`; [stock_projected_qty.py L313–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L313-L316) `get_item_map`

---

<a id="e-stk-rpt-2-254"></a>

### E-STK-RPT-2-254 · Reorder rows attached to the items

`data-model` · trigger `called-by:get_item_map` · applies to Stock Projected Qty report · confidence high

All `Item Reorder` rows, or those of the filtered item, are grouped by their item and attached to each eligible item, an item without any getting an empty list.

**Evidence** [stock_projected_qty.py L320–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_projected_qty/stock_projected_qty.py#L320-L338) `get_item_map`

---

<a id="e-stk-rpt-2-255"></a>

### E-STK-RPT-2-255 · Batch quantity comparison entry

`report` · trigger `report:Stock Qty vs Batch Qty` · applies to Stock Qty vs Batch Qty report · confidence high

The report accepts missing filters as empty and returns its columns and the mismatched batches.

**Evidence** [stock_qty_vs_batch_qty.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.py#L13-L20) `execute`

---

<a id="e-stk-rpt-2-256"></a>

### E-STK-RPT-2-256 · Batch quantity comparison columns

`report` · trigger `report:Stock Qty vs Batch Qty` · applies to Stock Qty vs Batch Qty report · confidence high

The columns are item code, item name, batch, batch quantity, stock quantity and difference.

**Evidence** [stock_qty_vs_batch_qty.py L23–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.py#L23-L39) `get_columns`

---

<a id="e-stk-rpt-2-257"></a>

### E-STK-RPT-2-257 · Batch stored quantity compared with ledger stock

`calculation` · trigger `report:Stock Qty vs Batch Qty` · applies to Stock Qty vs Batch Qty report, Batch · confidence high

For the batch comparison, stock per batch is the sum of the quantities returned by `get_batch_qty_for_stock` over all warehouses, asked for stock levels (POS reservations are not deducted), including negative batches and ignoring stock reservations. Every enabled batch, narrowed by the `item` and `batch` filters and by the user's company restriction on items, is compared with its stored `batch_qty`. A batch is listed when stock quantity minus `batch_qty` is not exactly 0, without rounding; a batch with no ledger stock counts as 0 and a missing `batch_qty` as 0.

**Edge cases**

- Because nothing is rounded, a floating point residue is enough to list a batch.

**Formula**

difference = stock_qty - batch_qty

**Evidence** [stock_qty_vs_batch_qty.py L42–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.py#L42-L104) `get_data`; [company_restriction.py L83–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L83-L97) `get_allowed_masters_condition`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3866–3872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3866-L3872) `get_auto_batch_nos`

---

<a id="e-stk-rpt-2-258"></a>

### E-STK-RPT-2-258 · Serial count comparison checks the warehouse and lists items

`report` · trigger `report:Stock Qty vs Serial No Count` · applies to Stock Qty vs Serial No Count report · confidence high

The report first checks that the warehouse belongs to the selected company, then returns its columns and one row per serialised item for that warehouse.

**Refused when**

- Refused when the warehouse does not belong to the company.

**Evidence** [stock_qty_vs_serial_no_count.py L16–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L16-L20) `execute`; [stock_qty_vs_serial_no_count.py L23–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L23-L27) `validate_warehouse`

---

<a id="e-stk-rpt-2-259"></a>

### E-STK-RPT-2-259 · Serial count comparison columns

`report` · trigger `report:Stock Qty vs Serial No Count` · applies to Stock Qty vs Serial No Count report · confidence high

The columns are item code, item name, serial number count, stock quantity and difference.

**Evidence** [stock_qty_vs_serial_no_count.py L30–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L30-L45) `get_columns`

---

<a id="e-stk-rpt-2-260"></a>

### E-STK-RPT-2-260 · A group warehouse stands for itself and its descendants

`report` · trigger `called-by:get_data and sync_serial_no_status_for_warehouse` · applies to Stock Qty vs Serial No Count report · confidence high

For a group warehouse all descendant warehouses and the group itself are used; otherwise only the selected warehouse.

**Evidence** [stock_qty_vs_serial_no_count.py L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L48-L54) `get_warehouses`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

---

<a id="e-stk-rpt-2-261"></a>

### E-STK-RPT-2-261 · Serial number count against bin quantity

`calculation` · trigger `report:Stock Qty vs Serial No Count` · applies to Stock Qty vs Serial No Count report · confidence high

Items with serial numbers are listed, disabled ones only with `show_disabled_items`, under the company restriction on items. For each, the count of `Serial No` records with status Active or Expired in the warehouses is compared with the summed `actual_qty` of its bins there, 0 when there is no bin. Every item gets a row, also with no difference.

**Edge cases**

- The serial number count is not filtered by company; the warehouses alone restrict it.

**Porting notes**

- Two queries are made per serialised item.

**Formula**

difference = serial count - stock qty

**Evidence** [stock_qty_vs_serial_no_count.py L57–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L57-L111) `get_data`

---

<a id="e-stk-rpt-2-262"></a>

### E-STK-RPT-2-262 · Serial number sync runs item by item

`automation` · trigger `called-by:queued job of sync_serial_no_status` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

The job expands the warehouse and, for every item with serial numbers (or only the given item), first corrects the serial numbers counted in those warehouses and then restores serial numbers the ledger shows as received there. Disabled items are included.

**Evidence** [stock_qty_vs_serial_no_count.py L142–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L142-L150) `sync_serial_no_status_for_warehouse`

**Tests cited** `TestStockQtyVsSerialNoCount.test_sync_on_a_group_warehouse_corrects_its_warehouses`

---

<a id="e-stk-rpt-2-263"></a>

### E-STK-RPT-2-263 · Restoring serial numbers that are in stock

`state` · trigger `called-by:sync_serial_no_status_for_warehouse` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

Among the candidate serial numbers, those whose last ledger movement has a positive quantity into one of the warehouses are set to that warehouse with status Active, without changing the modification time. Others are left unchanged.

**Evidence** [stock_qty_vs_serial_no_count.py L153–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L153-L167) `restore_serial_nos_in_stock`

**Tests cited** `TestStockQtyVsSerialNoCount.test_sync_restores_serial_nos_in_stock`

---

<a id="e-stk-rpt-2-264"></a>

### E-STK-RPT-2-264 · Serial numbers considered for restoring

`report` · trigger `called-by:restore_serial_nos_in_stock` · applies to Stock Qty vs Serial No Count report · confidence high

Candidates are serial numbers with a submitted, uncancelled inward bundle line of the item in the warehouses, whose master either has a status other than Active or Expired, or has no warehouse or a warehouse outside those warehouses. An empty warehouse on the master counts as outside them.

**Evidence** [stock_qty_vs_serial_no_count.py L170–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L170-L191) `get_serial_nos_received_in`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rpt-2-265"></a>

### E-STK-RPT-2-265 · Correcting serial numbers that left the warehouse

`state` · trigger `called-by:sync_serial_no_status_for_warehouse` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

The sync takes the serial numbers of the item whose status is Active or Expired and whose warehouse is one of the synced warehouses, and reads each one's last ledger movement. A serial number is left unchanged when that movement is inward into the warehouse recorded on it. Every other one is reset from the movement (rule [E-STK-RPT-2-266](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-266)), which also covers a movement inward into a different warehouse and no movement at all.

**Edge cases**

- An Expired serial number that is still in stock is left untouched.

**Evidence** [stock_qty_vs_serial_no_count.py L194–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L194-L217) `sync_serial_no_status_for_item`

---

<a id="e-stk-rpt-2-266"></a>

### E-STK-RPT-2-266 · State written to a serial number from its last movement

`state` · trigger `called-by:sync_serial_no_status_for_item` · applies to Stock Qty vs Serial No Count report, Serial No · confidence high

Without any movement the serial number loses its warehouse and becomes Inactive. Otherwise the standard status rule is applied to the movement: inward gives Active; an outward movement gives Delivered, Consumed for consuming stock entry purposes, or Inactive for purchase vouchers and purposes that deactivate. The warehouse is kept only when the status is Active, and the modification time is not changed.

**Evidence** [stock_qty_vs_serial_no_count.py L220–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L220-L239) `set_serial_no_state_from_ledger`; [serial_batch_bundle.py L43–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L43-L54) `get_serial_no_status`; [serial_batch_bundle.py L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L57-L72) `get_status_for_serial_nos`

**Tests cited** `TestStockQtyVsSerialNoCount.test_sync_serial_no_status`, `TestStockQtyVsSerialNoCount.test_sync_on_a_group_warehouse_corrects_its_warehouses`

---

<a id="e-stk-rpt-2-267"></a>

### E-STK-RPT-2-267 · Last movement of serial numbers from bundles, then old ledger text

`calculation` · trigger `called-by:restore_serial_nos_in_stock and sync_serial_no_status_for_item` · applies to Stock Qty vs Serial No Count report · confidence high

The last movement is taken from serial and batch bundles; only for serial numbers not found there is the older text field of the ledger consulted.

**Evidence** [stock_qty_vs_serial_no_count.py L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L242-L247) `get_last_ledger_moves`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-268"></a>

### E-STK-RPT-2-268 · Bundle movements are read in chunks

`data-model` · trigger `called-by:get_last_ledger_moves` · applies to Stock Qty vs Serial No Count report · confidence high

Serial numbers are looked up in chunks of `SYNC_CHUNK_SIZE` 1000 and each result is kept by serial number.

**Evidence** [stock_qty_vs_serial_no_count.py L250–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L250-L256) `get_last_bundle_moves`; [stock_qty_vs_serial_no_count.py L114–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L114-L114) `<module>`

---

<a id="e-stk-rpt-2-269"></a>

### E-STK-RPT-2-269 · Which bundle movement is the last one

`calculation` · trigger `called-by:get_last_bundle_moves` · applies to Stock Qty vs Serial No Count report · confidence high

Only submitted, uncancelled bundles of the item that are linked to an uncancelled ledger row count, so reservation bundles are ignored. The last movement per serial number is the latest by posting time of the line, or of the bundle when the line has none, and then by creation of the ledger row. It gives quantity, warehouse and voucher.

**Evidence** [stock_qty_vs_serial_no_count.py L259–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L259-L302) `get_last_bundle_moves_chunk`

---

<a id="e-stk-rpt-2-270"></a>

### E-STK-RPT-2-270 · Last movement of pre-bundle serial numbers

`calculation` · trigger `called-by:get_last_ledger_moves` · applies to Stock Qty vs Serial No Count report · confidence high

Uncancelled ledger rows of the item with serial text are read oldest first; each listed serial number that is still being looked for takes the row warehouse and voucher with a quantity of plus 1 for a positive row and minus 1 otherwise, so the latest row wins.

**Evidence** [stock_qty_vs_serial_no_count.py L305–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L305-L327) `set_legacy_last_moves`

---

<a id="e-stk-rpt-2-271"></a>

### E-STK-RPT-2-271 · Valuation comparison checks its filters

`report` · trigger `report:Stock Valuation Comparison` · applies to Stock Valuation Comparison report · confidence high

The report refuses a from date later than the to date and a missing company, checks the user permission on the company, and returns its columns and rows. It is offered to Stock Manager and Accounts Manager.

**Refused when**

- Refused when the from date is later than the to date.
- Refused when no company is selected.
- Refused when the user may not access the company.

**Evidence** [stock_valuation_comparison.py L47–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L47-L56) `execute`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [stock_ledger_entries_of_cancelled_vouchers.py L23–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L23-L29) `validate_company_permission`; [stock_valuation_comparison.json L1–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.json#L1-L30) `<module>`

---

<a id="e-stk-rpt-2-272"></a>

### E-STK-RPT-2-272 · Assembling the valuation comparison

`report` · trigger `report:Stock Valuation Comparison` · applies to Stock Valuation Comparison report · confidence high

The tolerance is the `tolerance` filter, or the default when it is missing or empty. For the item and warehouse pairs in scope the report finds the latest Adjustment Entry up to the to date and the pending reposts, then replays each pair's expected valuation up to the to date and keeps the rows to show. Each shown row carries the name of the pending repost of its pair.

**Evidence** [stock_valuation_comparison.py L59–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L59-L83) `get_data`; [valuation_adjustment.py L1021–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L1021-L1025) `get_adjusted_until`

---

<a id="e-stk-rpt-2-273"></a>

### E-STK-RPT-2-273 · Rows compared and where the replay stops

`report` · trigger `called-by:get_data` · applies to Stock Valuation Comparison report · confidence high

Entries before `from_date` are replayed but not compared. The `show` filter defaults to the first difference per item and warehouse. A row is listed when all entries are requested or when it has a difference, and in first difference mode the replay of that pair stops at the first listed difference.

**Evidence** [stock_valuation_comparison.py L95–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L95-L121) `get_rows_to_show`; [stock_valuation_comparison.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L29-L31) `<module>`

**Tests cited** `TestStockValuationComparison.test_tampered_entry_is_reported`

---

<a id="e-stk-rpt-2-274"></a>

### E-STK-RPT-2-274 · Differences settled by an Adjustment Entry are hidden

`report` · trigger `called-by:get_rows_to_show` · applies to Stock Valuation Comparison report, Stock Reconciliation · confidence high

The latest Adjustment Entry of an item and warehouse is the last uncancelled ledger row, by posting time, of a `Stock Reconciliation` with that purpose, dated up to the to date when one is given. A differing entry posted before it is marked `adjusted_by` with that voucher. Unless `show_adjusted_differences` is set, the entry no longer counts as a difference, and when all entries are shown its difference figures are set to 0.

**Evidence** [stock_valuation_comparison.py L104–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L104-L113) `get_rows_to_show`; [valuation_adjustment.py L997–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L997-L1025) `get_adjusted_until`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-275"></a>

### E-STK-RPT-2-275 · Content of a comparison row

`report` · trigger `called-by:get_rows_to_show` · applies to Stock Valuation Comparison report · confidence high

A row holds the ledger entry identity, date, time, voucher, bundle, batch and quantity, the ledger balance quantity, value change, valuation rate and stock value, the expected values of the same four figures and the basis of the expectation, and then the differences.

**Evidence** [stock_valuation_comparison.py L124–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L124-L150) `make_comparison_row`

---

<a id="e-stk-rpt-2-276"></a>

### E-STK-RPT-2-276 · Difference and tolerance rule of the valuation comparison

`calculation` · trigger `called-by:make_comparison_row` · applies to Stock Valuation Comparison report · confidence high

For balance quantity, value change, valuation rate and stock value the difference is ledger minus expected. The rate is not compared when the expected balance quantity is zero. A difference whose absolute value is below the larger of the tolerance and 1e-9 is set to zero, and the row is flagged when any of the four remains non-zero.

**Formula**

difference = actual - expected; zero if abs(difference) &lt; max(tolerance, 1e-9)

**Evidence** [stock_valuation_comparison.py L153–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L153-L171) `set_differences`; [stock_valuation_comparison.py L33–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L33-L44) `<module>`

**Tests cited** `TestStockValuationComparison.test_zero_tolerance_shows_every_difference`

---

<a id="e-stk-rpt-2-277"></a>

### E-STK-RPT-2-277 · Item and warehouse pairs of the valuation comparison

`report` · trigger `called-by:get_data` · applies to Stock Valuation Comparison report · confidence high

Pairs are the `Bin` records of stock items in warehouses of the company, ordered by item and warehouse, narrowed by item, by item group with sub-groups, by warehouse with its descendants and by the item and warehouse user permissions that apply to the ledger.

**Edge cases**

- Disabled items and disabled warehouses are included.
- An item group or warehouse filter naming a record that does not exist raises an unhandled error.

**Evidence** [stock_valuation_comparison.py L174–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L174-L212) `get_item_warehouses`; [stock_ledger_entries_of_cancelled_vouchers.py L44–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ledger_entries_of_cancelled_vouchers/stock_ledger_entries_of_cancelled_vouchers.py#L44-L58) `get_allowed_values`

---

<a id="e-stk-rpt-2-278"></a>

### E-STK-RPT-2-278 · Default tolerance of the valuation comparison

`defaulting` · trigger `called-by:get_data` · applies to Stock Valuation Comparison report · confidence high

The default tolerance is one unit of the stock value precision. The screen, however, presets the Ignore Differences Below filter to 0.01.

**Formula**

tolerance = 1 / 10^precision

**Evidence** [stock_valuation_comparison.py L215–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L215-L216) `get_default_tolerance`; [stock_valuation_comparison.js L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.js#L74-L82) `<module>`

---

<a id="e-stk-rpt-2-279"></a>

### E-STK-RPT-2-279 · Columns of the valuation comparison

`report` · trigger `report:Stock Valuation Comparison` · applies to Stock Valuation Comparison report · confidence high

The columns are posting date and time, item, warehouse, voucher type and number, bundle and quantity change; then for balance quantity, change in stock value, valuation rate and balance stock value the ledger figure, the expected figure and ledger minus expected; then the basis of the expected value, the adjusting `Stock Reconciliation`, the pending `Repost Item Valuation` and the ledger entry.

**Evidence** [stock_valuation_comparison.py L219–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L219-L330) `get_columns`; [stock_valuation_comparison.py L331–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L331-L373) `get_columns`

---

<a id="e-stk-rpt-2-280"></a>

### E-STK-RPT-2-280 · Pending reposts of the compared items and warehouses

`state` · trigger `called-by:get_data and get_repost_preview` · applies to Stock Valuation Comparison report, Repost Item Valuation · confidence high

A pending repost is a submitted `Repost Item Valuation` based on Item and Warehouse whose status is Queued or In Progress. The records of the listed items are read oldest posting date and time first and the first one per item and warehouse is kept. With no pairs nothing is read.

**Edge cases**

- A pending repost based on a transaction is not detected here.

**Evidence** [stock_valuation_comparison.py L376–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L376-L395) `get_pending_reposts`; [stock_valuation_comparison.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L35-L35) `<module>`

---

<a id="e-stk-rpt-2-281"></a>

### E-STK-RPT-2-281 · Which difference of each item and warehouse is fixed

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

<a id="e-stk-rpt-2-282"></a>

### E-STK-RPT-2-282 · Unsaved repost built from a difference

`defaulting` · trigger `called-by:get_repost_blocked_reason and make_repost_entries` · applies to Stock Valuation Comparison report, Repost Item Valuation · confidence high

The repost is a new `Repost Item Valuation` based on Item and Warehouse with the company, item, warehouse and the posting date and time of the first differing entry.

**Evidence** [stock_valuation_comparison.py L424–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L424-L435) `get_repost`

---

<a id="e-stk-rpt-2-283"></a>

### E-STK-RPT-2-283 · Trial validation tells why a repost would be refused

`validation` · trigger `called-by:get_repost_preview` · applies to Stock Valuation Comparison report, Repost Item Valuation · confidence high

The unsaved repost is validated. A validation error becomes the blocked reason as text, otherwise there is none, and queued messages are cleared in both cases. Other kinds of error are not caught. When the reposts are then made (rule [E-STK-RPT-2-060](/kb/rules/e-stk-rpt-2-1/#e-stk-rpt-2-060)), a blocked row is reported with this reason instead of being created.

**Edge cases**

- Reasons include the checks of the repost itself, such as a closed period or frozen accounts or stock.

**Evidence** [stock_valuation_comparison.py L438–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L438-L445) `get_repost_blocked_reason`; [repost_item_valuation.py L108–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/repost_item_valuation/repost_item_valuation.py#L108-L122) `RepostItemValuation.validate`; [stock_valuation_comparison.py L483–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L483-L500) `make_repost_entries`

**Tests cited** `TestStockValuationComparison.test_repost_into_frozen_accounts_is_left_out`

---

<a id="e-stk-rpt-2-284"></a>

### E-STK-RPT-2-284 · Flag for reposting into a past fiscal year

`calculation` · trigger `called-by:get_repost_preview` · applies to Stock Valuation Comparison report · confidence high

The fiscal years of the company containing today and containing the entry date are looked up without raising an error. The fiscal year name is empty when none contains the entry date. The past year flag is true only when a current fiscal year exists and the entry date is before its start date.

**Evidence** [stock_valuation_comparison.py L457–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L457-L472) `get_repost_preview`; [utils.py L83–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L83-L96) `get_fiscal_year`

---

<a id="e-stk-rpt-2-285"></a>

### E-STK-RPT-2-285 · Draft Adjustment Entry from the comparison

`posting` · trigger `called-by:make_adjustment_entry` · applies to Stock Valuation Comparison report, Stock Reconciliation · confidence high

The remaining pairs are passed to the adjustment entry builder. Pairs with no plan or with a plan reason are reported as not adjusted, the reason being that of the plan or that there are no stock transactions by then. The entry name is returned only when it received item rows. The builder prepares a `Stock Reconciliation` with purpose Adjustment Entry, flagged as made from the valuation comparison, with the chosen date and time as set posting time and the company cost centre. The difference account is the given one, else the company `stock_adjustment_account`, else any non-group account of the company whose account type is Stock Adjustment. It adds the rows of every plan without a reason and saves it as a draft only when there are rows. Each row carries the item, warehouse, quantity, valuation rate, batch number and serial numbers (one per line). `allow_zero_valuation_rate` is 1 when the valuation rate is zero or empty and 0 otherwise, and `use_serial_batch_fields` is 1 when a batch or serial numbers are present and 0 otherwise.

**Open questions**

- How the adjustment plans and their rows are computed belongs to the adjustment module and is not described here.

**Evidence** [stock_valuation_comparison.py L549–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L549-L564) `make_adjustment_entry`; [valuation_adjustment.py L317–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L317-L341) `make_adjustment_entry`; [valuation_adjustment.py L344–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L344-L347) `get_stock_adjustment_account`; [valuation_adjustment.py L350–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L350-L360) `make_item_row`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-rpt-2-286"></a>

### E-STK-RPT-2-286 · Total Stock Summary entry and columns

`report` · trigger `report:Total Stock Summary` · applies to Total Stock Summary report · confidence high

Missing filters count as empty. The first column is Warehouse when `group_by` is Warehouse and Company otherwise, followed by item, description and current quantity.

**Evidence** [total_stock_summary.py L12–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L12-L18) `execute`; [total_stock_summary.py L21–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L21-L33) `get_columns`

---

<a id="e-stk-rpt-2-287"></a>

### E-STK-RPT-2-287 · Total stock is summed from bins per item

`calculation` · trigger `report:Total Stock Summary` · applies to Total Stock Summary report · confidence high

Quantity is the sum of `actual_qty` of bins that are not zero, joined to their item and warehouse, per item and per warehouse or company. Disabled items are not excluded, and a sum of offsetting bins can show as zero.

**Formula**

actual_qty = sum(Bin.actual_qty where actual_qty != 0)

**Evidence** [total_stock_summary.py L36–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L36-L48) `get_total_stock`; [total_stock_summary.py L61–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L61-L65) `get_total_stock`

---

<a id="e-stk-rpt-2-288"></a>

### E-STK-RPT-2-288 · Grouping and company filter of Total Stock Summary

`report` · trigger `report:Total Stock Summary` · applies to Total Stock Summary report · confidence high

Grouped by warehouse, the selected company limits the warehouses. In any other case rows are grouped by the warehouse company and the company filter is not applied.

**Evidence** [total_stock_summary.py L53–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L53-L59) `get_total_stock`

---

<a id="e-stk-rpt-2-289"></a>

### E-STK-RPT-2-289 · Warehouse user permission in Total Stock Summary

`permission` · trigger `report:Total Stock Summary` · applies to Total Stock Summary report · confidence high

When the user has warehouse user permissions applicable to `Stock Entry`, only bins of those warehouses are counted, also in company totals.

**Evidence** [total_stock_summary.py L50–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/total_stock_summary/total_stock_summary.py#L50-L51) `get_total_stock`

**Tests cited** `TestTotalStockSummary.test_company_totals_count_only_permitted_warehouses`, `TestTotalStockSummary.test_permission_for_another_doctype_does_not_limit_company_totals`

---

<a id="e-stk-rpt-2-290"></a>

### E-STK-RPT-2-290 · Checks before the warehouse wise balance report runs

`validation` · trigger `report:Warehouse wise Item Balance Age and Value` · applies to Warehouse wise Item Balance Age and Value report · confidence high

The from date must not be later than the to date. A reposting notice is shown when a valuation repost is queued or running. Without an item or warehouse filter the report refuses to run when more than 500000 uncancelled ledger entries exist in the whole system.

**Refused when**

- Refused when the from date is later than the to date.
- Refused when neither item nor warehouse is filtered and the ledger is larger than the limit.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L28–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L28-L34) `execute`; [warehouse_wise_item_balance_age_and_value.py L131–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L131-L138) `validate_filters`; [utils.py L35–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/utils.py#L35-L43) `validate_date_range`; [utils.py L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L776-L783) `is_reposting_item_valuation_in_progress`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-291"></a>

### E-STK-RPT-2-291 · Permitted warehouses of the balance and age report

`permission` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

When the user has warehouse permissions applicable to `Stock Ledger Entry`, the balance and age report reduces them to non-group warehouses, intersects them with the selected warehouses and their descendants when a warehouse filter is set, and replaces the warehouse filter with that list. If none remains, only the fixed columns and no rows are returned. Without such permissions the filter is unchanged.

**Edge cases**

- Without a warehouse selection the permitted list is not limited by company, so permitted warehouses of other companies also get quantity columns.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L97–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L97-L110) `apply_permitted_warehouses`; [warehouse_wise_item_balance_age_and_value.py L36–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L36-L38) `execute`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_only_permitted_warehouses_are_shown`, `TestWarehouseWiseItemBalanceAgeAndValue.test_hidden_descendants_of_a_permitted_group_are_not_shown`, `TestWarehouseWiseItemBalanceAgeAndValue.test_permission_for_another_doctype_does_not_limit_warehouses`

---

<a id="e-stk-rpt-2-292"></a>

### E-STK-RPT-2-292 · Items and ledger rows read for the balance report

`report` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

For the balance and age report an `item_code` filter is used as given; otherwise stock items are selected by `item_group` including its sub-groups, and by `brand`. All uncancelled ledger rows of those items with `docstatus` below 2 up to the end of the to date are read in posting and creation order, with no lower date limit. They are limited by `company`, by the user's warehouse permissions applicable to `Stock Entry`, by the user's company permissions applicable to `Stock Ledger Entry`, and by the warehouse filter with its descendants, or else by `warehouse_type`.

**Refused when**

- Refused when From Date is missing.
- Refused when To Date is missing.

**Edge cases**

- When an item group matches no item, the empty item list applies no item filter and all items are reported.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L40–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L40-L43) `execute`; [stock_analytics.py L295–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L295-L305) `get_items`; [stock_analytics.py L328–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L328-L337) `get_stock_ledger_entries`; [stock_analytics.py L344–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L344-L365) `apply_conditions`; [stock_analytics.py L364–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L364-L371) `apply_conditions`

---

<a id="e-stk-rpt-2-293"></a>

### E-STK-RPT-2-293 · One row per item with value and warehouse quantities

`calculation` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

For each item and warehouse group of a known item, the balance quantity is placed in the column of its warehouse and the balance value counted only if the warehouse has a column. Values and quantities are then summed per item across warehouses. Item name, item group and brand are shown with the value. Item rows come out in the order in which each item first appears when the groups are sorted by company, item and warehouse; no other sort is applied.

**Edge cases**

- An item the user's company restriction hides has no details and is skipped.
- Rows of the same item in different companies are added together.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L51–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L51-L67) `execute`; [warehouse_wise_item_balance_age_and_value.py L73–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L73-L74) `execute`; [warehouse_wise_item_balance_age_and_value.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L83-L87) `execute`; [warehouse_wise_item_balance_age_and_value.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L113-L114) `get_itemwise_brand`; [stock_analytics.py L396–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L396-L400) `get_item_details`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_balance_qty_and_value`, `TestWarehouseWiseItemBalanceAgeAndValue.test_multiple_item_filter`, `TestWarehouseWiseItemBalanceAgeAndValue.test_quantity_columns_keep_fractions`

---

<a id="e-stk-rpt-2-294"></a>

### E-STK-RPT-2-294 · Average age of each item

`calculation` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

The balance and age report generates FIFO ageing with the report filters and, because it does not ask for warehouse-wise figures, aggregates it per item. An item without ageing data is left out of the report entirely. The age is the quantity weighted number of days from each queue slot date to the to date, rounded to 2 decimals, and 0 when the queue is empty or its total quantity is 0. A serial number slot counts as a quantity of 1.

**Formula**

age = round(sum(date_diff(to_date, date of slot) * qty) / sum(qty), 2)

**Evidence** [warehouse_wise_item_balance_age_and_value.py L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L46-L46) `execute`; [warehouse_wise_item_balance_age_and_value.py L69–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L69-L81) `execute`; [stock_ageing.py L129–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L129-L135) `get_average_age`; [stock_ageing.py L323–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L323-L327) `FIFOSlots.generate`; [stock_ageing.py L138–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_ageing/stock_ageing.py#L138-L142) `get_slot_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-295"></a>

### E-STK-RPT-2-295 · Hiding items with zero total quantity

`report` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

An item whose warehouse quantities total exactly zero is left out only when `filter_total_zero_qty` is set; negative totals are always shown. The screen sets the filter by default.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L89–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L89-L92) `execute`; [warehouse_wise_item_balance_age_and_value.js L87–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.js#L87-L93) `<module>`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_negative_balances_are_not_filtered_as_zero`

---

<a id="e-stk-rpt-2-296"></a>

### E-STK-RPT-2-296 · Columns of the balance and age report

`report` · trigger `report:Warehouse wise Item Balance Age and Value` · applies to Warehouse wise Item Balance Age and Value report · confidence high

The fixed columns are item, item name, item group, brand, value and age. A total quantity column is added when more than one warehouse is listed, followed by one quantity column per warehouse.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L117–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L117-L128) `get_columns`; [warehouse_wise_item_balance_age_and_value.py L171–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L171-L176) `add_warehouse_column`; [warehouse_wise_item_balance_age_and_value.py L93–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L93-L94) `execute`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_group_warehouse_gets_no_column_of_its_own`

---

<a id="e-stk-rpt-2-297"></a>

### E-STK-RPT-2-297 · Overwriting the stored batch quantity from the ledger

`state` · trigger `api:erpnext.stock.report.stock_qty_vs_batch_qty.stock_qty_vs_batch_qty.update_batch_qty, client` · applies to Batch · confidence high

`update_batch_qty` first requires write permission on `Batch`, not counting access granted by sharing, and does nothing when no rows are given. The rows arrive as JSON text. For each row it recomputes the batch's stock quantity from the ledger for the row's batch and item code (all warehouses, for stock levels, negative batches included, reservations ignored, that is with `for_stock_levels`, `consider_negative_batches` and `ignore_reserved_stock` all on), sums it, and writes the sum to `batch_qty` of that batch with a direct database update; a batch with no result is set to 0. A success message is then shown.

**Refused when**

- Refused when the user has no write permission on `Batch`.

**Edge cases**

- The server does not check that the item code of a row belongs to its batch, or that the user may see that particular batch.
- The browser shows the button only to users who can write `Batch`, sends only checked rows whose difference is not 0, asks the user to select such a row otherwise, and reloads the report on success.
- The item and batch sent by the browser are used as given; the server does not check that a difference still exists.

**Porting notes**

- The value is written without loading the batch document, so no document validation runs.

**Evidence** [stock_qty_vs_batch_qty.py L106–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.py#L106-L130) `update_batch_qty`; [stock_qty_vs_batch_qty.js L27–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_batch_qty/stock_qty_vs_batch_qty.js#L27-L53) `<module>`

---

<a id="e-stk-rpt-2-298"></a>

### E-STK-RPT-2-298 · Server method that queues the serial number status sync

`permission` · trigger `api:erpnext.stock.report.stock_qty_vs_serial_no_count.stock_qty_vs_serial_no_count.sync_serial_no_status, client` · applies to Serial No · confidence high

`sync_serial_no_status` accepts only POST requests and requires write permission on `Serial No`. It takes a warehouse and an optional item code, converts both to text, and checks that the warehouse exists and, when an item is given, that the item exists. It then queues the sync (rule [E-STK-RPT-2-262](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-262)) on the long queue and tells the user to reload the report after a few minutes. Nothing is changed during the request itself.

**Refused when**

- Refused with a permission error when the user may not write `Serial No`.
- Refused when the warehouse does not exist.
- Refused when an item code is given and that item does not exist.

**Edge cases**

- The server does not check the warehouse against the company or the user's access to that warehouse.
- The report button asks for a selected warehouse and a confirmation, and sends only the warehouse, so all serialised items are synced.

**Evidence** [stock_qty_vs_serial_no_count.py L117–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.py#L117-L139) `sync_serial_no_status`; [stock_qty_vs_serial_no_count.js L6–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_qty_vs_serial_no_count/stock_qty_vs_serial_no_count.js#L6-L26) `<module>`

---

<a id="e-stk-rpt-2-299"></a>

### E-STK-RPT-2-299 · Warehouses shown as quantity columns

`report` · trigger `called-by:execute and apply_permitted_warehouses` · applies to Warehouse wise Item Balance Age and Value report · confidence high

The quantity columns of the report are chosen from the warehouse filter (`warehouse`). Without a filter value, they are all non-group warehouses whose company equals the company filter. With a filter value, a single name is first turned into a list of one; the report then takes every non-group warehouse lying inside the tree range (`lft` to `rgt`, both ends inclusive) of any selected warehouse, so a selected leaf yields itself and a selected group yields its leaf descendants. In both cases the list is ordered by warehouse name.

**Conditions**

- The company restriction applies only when no warehouse is selected. A selected warehouse is expanded without any company check.

**Steps**

1. If the warehouse filter is empty, return the non-group warehouses of the filtered company, ordered by name.
2. Turn a single warehouse name into a list.
3. Read the tree range of each selected warehouse; if none of the names exists, return an empty list.
4. Return the non-group warehouses whose range lies within any selected range, ordered by name.

**Edge cases**

- Disabled warehouses are not excluded in either case.
- A warehouse selected twice, or selected together with its parent group, appears only once.
- The lookups do not apply the user's record permissions; permitted warehouses are applied beforehand by the report entry point, which overwrites the warehouse filter with the permitted leaf warehouses (rule [E-STK-RPT-2-291](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-291)).

**Porting notes**

- The warehouse tree is stored as a nested set; descendant membership is a range comparison on `lft` and `rgt`.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L141–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L141-L168) `get_warehouse_list`; [warehouse_wise_item_balance_age_and_value.py L45–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L45-L45) `execute`; [warehouse_wise_item_balance_age_and_value.py L105–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L105-L109) `apply_permitted_warehouses`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_group_warehouse_filter_expands_to_children`, `TestWarehouseWiseItemBalanceAgeAndValue.test_multiple_warehouse_filter`, `TestWarehouseWiseItemBalanceAgeAndValue.test_group_warehouse_gets_no_column_of_its_own`

---

<a id="e-stk-rpt-2-300"></a>

### E-STK-RPT-2-300 · Grouping, opening, inward and outward figures per company, item and warehouse

`calculation` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

The Warehouse wise Item Balance Age and Value report accumulates ledger rows into one group per company, item (`item_code`) and warehouse, each starting with zero quantities and values. A row dated strictly before the from date (`from_date`) adds its quantity change and value change to opening quantity and value. A row dated from the from date to the to date (`to_date`), both inclusive, goes to inward when its quantity change rounded to the float precision is zero or more, otherwise to outward. Inward adds the signed quantity and value changes; outward adds the absolute values of both.

**Conditions**

- The ledger rows are those the report entry point has read (rule [E-STK-RPT-2-292](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-292)).

**Steps**

1. Determine the quantity change (rule [E-STK-RPT-2-301](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-301)).
2. Take the value change from `stock_value_difference`, counting a missing value as zero.
3. Add to opening, inward or outward according to the posting date and the sign of the rounded quantity change.
4. Update the running balance and valuation rate (rule [E-STK-RPT-2-302](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-302)).

**Settings**

- System default `float_precision`: decimal places used to decide the sign of a quantity change; 3 is used when the value is unset or reads as zero.

**Edge cases**

- The accumulated amounts are not rounded row by row; rounding happens after all rows (rule [E-STK-RPT-2-303](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-303)).
- A change in value only, with zero quantity, counts as inward even when the value change is negative.
- On an outward row the value change is taken as positive even if it was positive or negative in the ledger.
- A row dated after the to date would add to neither opening, inward nor outward but would still change the balance.

**Formula**

opening = sum of changes before from_date; in = sum of changes with rounded quantity &gt;= 0 in the period; out = sum of |changes| with rounded quantity &lt; 0 in the period

**Evidence** [warehouse_wise_item_balance_age_and_value.py L179–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L179-L224) `get_item_warehouse_map`; [warehouse_wise_item_balance_age_and_value.py L231–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L231-L232) `get_group_by_key`; [warehouse_wise_item_balance_age_and_value.py L41–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L41-L44) `execute`

---

<a id="e-stk-rpt-2-301"></a>

### E-STK-RPT-2-301 · Quantity change of a ledger row, with stock reconciliation rows

`calculation` · trigger `called-by:get_item_warehouse_map` · applies to Warehouse wise Item Balance Age and Value report · confidence high

For each ledger row the report normally takes the row's quantity (`actual_qty`) as the quantity change. When the row comes from a `Stock Reconciliation` and its batch field (`batch_no`) is empty, the change is instead the quantity after the transaction (`qty_after_transaction`) minus the running balance quantity accumulated so far for the same company, item and warehouse. Missing numbers count as zero.

**Edge cases**

- The result depends on processing order: rows arrive by posting date and time, then creation time.
- A reconciliation row that has a `batch_no` is treated like any other movement.
- The value change is always `stock_value_difference`, also for reconciliation rows.

**Porting notes**

- The running balance starts at zero and is built only from the rows read up to the to date, so the read must include the whole history before the from date.

**Formula**

qty_diff = qty_after_transaction - running bal_qty (reconciliation without batch_no); otherwise qty_diff = actual_qty

**Evidence** [warehouse_wise_item_balance_age_and_value.py L202–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L202-L208) `get_item_warehouse_map`; [stock_analytics.py L328–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L328-L330) `get_stock_ledger_entries`; [stock_analytics.py L347–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L347-L349) `apply_conditions`

---

<a id="e-stk-rpt-2-302"></a>

### E-STK-RPT-2-302 · Running balance quantity, value and valuation rate

`calculation` · trigger `called-by:get_item_warehouse_map` · applies to Warehouse wise Item Balance Age and Value report · confidence high

Every ledger row, whatever its posting date, adds its quantity change to the group's balance quantity (`bal_qty`) and its value change to the balance value (`bal_val`). The group's valuation rate (`val_rate`) is overwritten with the valuation rate of each row, so the rate of the last row processed remains, even if that value is empty.

**Edge cases**

- The report's rows later use only the balance quantity and balance value of a group (rule [E-STK-RPT-2-293](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-293)).

**Formula**

bal_qty = sum(qty_diff); bal_val = sum(stock_value_difference)

**Evidence** [warehouse_wise_item_balance_age_and_value.py L208–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L208-L208) `get_item_warehouse_map`; [warehouse_wise_item_balance_age_and_value.py L222–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L222-L224) `get_item_warehouse_map`; [warehouse_wise_item_balance_age_and_value.py L60–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L60-L61) `execute`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-rpt-2-303"></a>

### E-STK-RPT-2-303 · Rounding of group figures and removal of all-zero groups

`report` · trigger `called-by:get_item_warehouse_map` · applies to Warehouse wise Item Balance Age and Value report · confidence high

After all ledger rows are accumulated, the opening, inward, outward and balance quantities and values of every company, item and warehouse group are rounded to the float precision and the rounded numbers replace the accumulated ones. The valuation rate is not rounded. A group in which all of these rounded figures are zero is removed. A group with a zero balance but a non-zero opening, inward or outward figure is kept.

**Conditions**

- Runs at the end of the grouping step, for every group.

**Settings**

- System default `float_precision`: decimal places of the rounding; 3 when unset or zero.
- System setting `rounding_method`: banker's, legacy banker's or commercial rounding; legacy banker's rounding when unset.

**Refused when**

- The report fails with an unknown rounding method error if `rounding_method` holds any other value.

**Edge cases**

- Removal happens before warehouse columns are built, so a removed group contributes neither quantity nor value to the item's row.

**Evidence** [warehouse_wise_item_balance_age_and_value.py L183–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L183-L183) `get_item_warehouse_map`; [warehouse_wise_item_balance_age_and_value.py L226–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L226-L228) `get_item_warehouse_map`; [stock_balance.py L969–1002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_balance/stock_balance.py#L969-L1002) `filter_items_with_no_transactions`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

---

<a id="e-stk-rpt-2-304"></a>

### E-STK-RPT-2-304 · Total quantity and per-warehouse columns

`report` · trigger `called-by:execute` · applies to Warehouse wise Item Balance Age and Value report · confidence high

After the data rows are built, the report appends its quantity columns to the fixed columns. When the warehouse list holds more than one warehouse, a total quantity column comes first. Then one quantity column of type Float follows for each warehouse, in the order of the warehouse list, headed by the warehouse name passed through translation.

**Conditions**

- Columns are appended only when the report has not already returned early for a user with no permitted warehouse (rule [E-STK-RPT-2-291](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-291)).

**Edge cases**

- With exactly one warehouse there is no total column.
- With an empty warehouse list no quantity column is added.

**Porting notes**

- Data rows are positional lists, so the columns must stay in the same order as the values written into each row (rule [E-STK-RPT-2-293](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-293)).

**Evidence** [warehouse_wise_item_balance_age_and_value.py L171–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L171-L176) `add_warehouse_column`; [warehouse_wise_item_balance_age_and_value.py L37–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L37-L38) `execute`; [warehouse_wise_item_balance_age_and_value.py L85–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_item_balance_age_and_value/warehouse_wise_item_balance_age_and_value.py#L85-L94) `execute`

**Tests cited** `TestWarehouseWiseItemBalanceAgeAndValue.test_group_warehouse_gets_no_column_of_its_own`

---

<a id="e-stk-rpt-2-305"></a>

### E-STK-RPT-2-305 · Warehouse Wise Stock Balance entry

`report` · trigger `report:Warehouse Wise Stock Balance` · applies to Warehouse Wise Stock Balance report · confidence high

Running the Warehouse Wise Stock Balance report builds the column list first and then the warehouse rows from the same filters, and returns both. The report is a script report on `Stock Ledger Entry`, open to the roles Stock User and Accounts Manager. The Stock workspace links to it.

**Evidence** [warehouse_wise_stock_balance.py L22–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L22-L27) `execute`; [warehouse_wise_stock_balance.json L20–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.json#L20-L30) `<module>`; [stock.json L80–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/workspace/stock/stock.json#L80-L86) `<module>`

---

<a id="e-stk-rpt-2-306"></a>

### E-STK-RPT-2-306 · Stock value per warehouse from the ledger

`calculation` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

The report computes each warehouse's own balance as the sum of the value change (`stock_value_difference`) of its stock ledger entries that are not cancelled (`is_cancelled` is 0) and have `docstatus` below 2, grouped by warehouse. The entries are limited to the company filter when one is given. A warehouse with no entry, or whose sum is empty, gets 0.

**Conditions**

- The company condition is added only when the company filter has a value.

**Edge cases**

- There is no date or item filter: the balance covers all history, including future-dated entries.
- The ledger sum does not itself apply any user permission.
- The sum is not rounded.
- The figure is a stock value, not a quantity.

**Formula**

stock_balance = sum(stock_value_difference)

**Evidence** [warehouse_wise_stock_balance.py L30–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L30-L44) `get_warehouse_wise_balance`; [warehouse_wise_stock_balance.py L61–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L61-L65) `get_data`

**Tests cited** `TestWarehouseWiseStockBalance.test_nested_warehouses_roll_up_and_indent`

---

<a id="e-stk-rpt-2-307"></a>

### E-STK-RPT-2-307 · Warehouses listed and company permission

`permission` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

The report lists the warehouses, group and leaf alike, whose company equals the company filter, ordered by their tree position (`lft`). If the user has company user permissions that apply to `Warehouse` (permissions with no applicable document type, or applicable to `Warehouse`), the warehouse's company must also be one of the permitted companies. The list query ignores record permissions, so user permissions on individual warehouses are not applied.

**Conditions**

- The extra company restriction is added only when the permitted company list is not empty.

**Edge cases**

- If the filtered company is not among the permitted companies, the report returns no rows.
- Disabled warehouses are read here and filtered later (rule [E-STK-RPT-2-310](/kb/rules/e-stk-rpt-2-3/#e-stk-rpt-2-310)).
- Permitted companies include descendant companies unless the user permission hides descendants.

**Evidence** [warehouse_wise_stock_balance.py L47–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L47-L57) `get_warehouses`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`; [user_permission.py L139–143](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L139-L143) `get_user_permissions`

**Tests cited** `TestWarehouseWiseStockBalance.test_company_user_permission_limits_warehouses`

---

<a id="e-stk-rpt-2-308"></a>

### E-STK-RPT-2-308 · Tree indent of warehouse rows

`report` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

Each listed warehouse gets an indent level used to draw the tree: the indent of its parent warehouse (`parent_warehouse`) plus one. A warehouse with no parent, or whose parent is not in the list, is at level 0. The list is processed in tree order, so a parent is always levelled before its children.

**Edge cases**

- Levels are assigned before disabled warehouses are removed, so a child keeps its level even if its parent row is later hidden.

**Evidence** [warehouse_wise_stock_balance.py L76–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L76-L81) `update_indent`; [warehouse_wise_stock_balance.py L67–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L67-L73) `get_data`

**Tests cited** `TestWarehouseWiseStockBalance.test_nested_warehouses_roll_up_and_indent`

---

<a id="e-stk-rpt-2-309"></a>

### E-STK-RPT-2-309 · Child balances roll up into parent warehouses

`calculation` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

The report rolls balances up the warehouse tree by walking the list in reverse tree order and adding each warehouse's balance, which already includes what its own children added, to the balance (`stock_balance`) of its parent, if the parent is in the list. A group warehouse therefore shows its own ledger value plus that of all its listed descendants.

**Edge cases**

- A warehouse whose parent is not listed adds to nothing.
- Negative balances reduce the parent's total.

**Formula**

stock_balance(warehouse) = own ledger sum + sum of stock_balance of its listed children

**Evidence** [warehouse_wise_stock_balance.py L84–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L84-L90) `set_balance_in_parent`

**Tests cited** `TestWarehouseWiseStockBalance.test_nested_warehouses_roll_up_and_indent`

---

<a id="e-stk-rpt-2-310"></a>

### E-STK-RPT-2-310 · Disabled warehouses in the warehouse balance tree

`report` · trigger `called-by:get_data` · applies to Warehouse Wise Stock Balance report · confidence high

When the filter `show_disabled_warehouses` is set, the report returns every listed warehouse. Otherwise it removes a warehouse only if it is disabled and its balance after the roll-up is zero. Removal happens after the roll-up, so parent totals are the same either way.

**Edge cases**

- The test for zero is made on the unrounded sum, so a disabled warehouse with a tiny residue stays visible.
- A disabled warehouse with a negative balance stays visible.

**Evidence** [warehouse_wise_stock_balance.py L67–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L67-L73) `get_data`

**Tests cited** `TestWarehouseWiseStockBalance.test_disabled_warehouses_with_stock_stay_in_the_totals`, `TestWarehouseWiseStockBalance.test_empty_disabled_warehouse_shows_only_when_asked`

---

<a id="e-stk-rpt-2-311"></a>

### E-STK-RPT-2-311 · Columns of the warehouse balance tree

`report` · trigger `report:Warehouse Wise Stock Balance` · applies to Warehouse Wise Stock Balance report · confidence high

The report shows a warehouse column (field `name`, a link to `Warehouse`, width 200) and a stock balance column (field `stock_balance`, type Float, width 150). When `show_disabled_warehouses` is set it adds a check column for the warehouse's `disabled` flag, width 200.

**Edge cases**

- The stock balance is a stock value but the column is typed as a plain number, so no currency is attached.

**Evidence** [warehouse_wise_stock_balance.py L93–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/warehouse_wise_stock_balance/warehouse_wise_stock_balance.py#L93-L115) `get_columns`

---
