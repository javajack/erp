---
title: "E-STK-SERIAL: rules 241 to 343"
description: "Rule catalogue for Serial numbers, batches and serial-batch bundles, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Serial numbers, batches and serial-batch bundles](/kb/inventory/e-stk-serial/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-serial-241"></a>

### E-STK-SERIAL-241 · Lock and order serial candidates

`integration` · trigger `called-by:get_available_serial_nos` · applies to Serial and Batch Bundle · confidence high

Apply requested offset and integer demand or 10000000, locking rows for update. LIFO orders chosen field and name descending. Expiry orders by batch expiry falling back to contract expiry then `9999-12-31`, creation and name ascending. Others order chosen field then name ascending. When `exclude_expired_batches` is set compare batch expiry alone, missing treated as that distant date, inclusively against the threshold. Apply scalar equality or tuple range, membership, exclusion and null or nonnull filters, then project requested fields and aliases.

**Conditions**

- Ordering depends on `based_on`. Expiration filtering requires the exclusion flag.

**Steps**

1. Filter ordinary values by equality. For tuple filters use inclusive bounds, inclusion, exclusion or the specified null test. Ignore unsupported tuple operations.
2. Sort and lock the selected rows. Default the offset to zero and substitute 10000000 when the integer quantity is zero.
3. Project the requested fields under their aliases where supplied and return records keyed by those names.

**Edge cases**

- The alias test ignores case, but splitting the name and alias expects a lowercase separator. Contract expiry affects ordering only. It cannot disqualify a serial through the batch expiry filter.
- Rows selected this way are locked for update until the transaction ends; a zero or missing quantity is replaced by the large limit, so all matching records are locked.

**Evidence** [serial_and_batch_bundle.py L3298–3347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3298-L3347) `get_serial_nos_based_on_filters`; [serial_and_batch_bundle.py L3293–3295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3293-L3295) `get_batch_expiry_date_column`

**Tests cited** `TestSerialandBatchBundle.test_expiry_picks_serials_of_the_batch_that_expires_first`

---

<a id="e-stk-serial-242"></a>

### E-STK-SERIAL-242 · Read serials reserved for an inward order detail

`integration` · trigger `called-by:get_auto_data_rows` · applies to Serial and Batch Bundle · confidence high

When the automatic fetch carries an inward order detail (`scio_detail`) for a serialised item, the serials come from submitted Stock Reservation Entry records whose `voucher_detail_no` equals that detail. Only reservation lines whose `qty` differs from `delivered_qty` are returned, each with its serial, batch and warehouse. They are sorted by the line's `creation`, newest first for LIFO and oldest first otherwise, and limited to the integer quantity, or 10000000 when it is zero.

**Conditions**

- Only submitted reservations on the requested detail with unequal quantities contribute.

**Edge cases**

- The query does not filter by item, warehouse, reservation status or basis, and it applies neither the caller's excluded serials nor any stock history or POS holds.

**Evidence** [serial_and_batch_bundle.py L3350–3369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3350-L3369) `get_serial_nos_from_sre`

---

<a id="e-stk-serial-243"></a>

### E-STK-SERIAL-243 · Net historical serial occurrences

`calculation` · trigger `called-by:get_serial_nos_in_stock_on, get_available_serial_nos, StockReconciliation.get_serial_nos_in_stock` · applies to Serial and Batch Bundle · confidence high

Whether a serial was in stock at a moment is decided by counting its appearances in the stock ledger movements up to that moment. For each movement the serials of its bundle are used when it has one, otherwise the serial text on the movement, and movements with neither are skipped. A movement with `actual_qty` above zero adds one per appearance and any other movement subtracts one. Counts may go negative on the way, so an outward row that sorts before its inward row still cancels it. A serial is returned only if its final count is above zero and it is not in the excluded list.

**Conditions**

- Only identified serials with positive final count and no exclusion remain.

**Formula**

Count = occurrences on positive `actual_qty` rows − occurrences on all other movements.

**Evidence** [serial_and_batch_bundle.py L3389–3390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3389-L3390) `get_serial_nos_based_on_posting_date`; [serial_and_batch_bundle.py L3393–3413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3393-L3413) `get_in_stock_serial_nos`

**Tests cited** `TestSerialandBatchBundle.test_serial_availability_at_posting_cutoff`, `TestSerialandBatchBundle.test_serial_availability_after_receiving_an_issued_serial_again`, `TestSerialandBatchBundleLogic.test_serial_availability_nets_legacy_outward_before_inward`

---

<a id="e-stk-serial-244"></a>

### E-STK-SERIAL-244 · Collect historical bundle membership

`integration` · trigger `called-by:get_in_stock_serial_nos` · applies to Serial and Batch Bundle · confidence high

Fetch submitted children for distinct referenced parents with nonempty nonnull serials. Restrict to the requested serial list only with both checking mode and a populated list. Group by populated parent or return an empty list-valued mapping without bundles.

**Conditions**

- `check_serial_nos` and `serial_nos` must both be truthy for narrowing.

**Edge cases**

- Bundle lines are not filtered by their own cancellation flag here; the stock ledger rows that reference the bundles are already limited to uncancelled ones ([E-STK-SERIAL-266](/kb/rules/e-stk-serial-3/#e-stk-serial-266)).

**Evidence** [serial_and_batch_bundle.py L3416–3439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3416-L3439) `get_bundle_wise_serial_nos`

**Tests cited** `TestSerialandBatchBundleLogic.test_get_bundle_wise_serial_nos`, `TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos`

---

<a id="e-stk-serial-245"></a>

### E-STK-SERIAL-245 · Resolve documents owning reservations

`integration` · trigger `called-by:get_available_serial_nos` · applies to Serial and Batch Bundle · confidence high

To recognise its own reservations, a voucher is translated into reference names, only when its type is mapped, its number is supplied and the referenced record has docstatus below two. A Delivery Note or Sales Invoice gives the `so_detail` of the item row identified by row name and parent; when any is found, the names of Sales Order Packed Item rows of the same item under those rows are added, because bundle components are reserved against them. A Stock Entry gives its `work_order` and `subcontracting_inward_order`. A Work Order gives its `production_plan` and `subcontracting_inward_order`. A Pick List gives its `work_order`. Any other or unnumbered voucher gives no references.

**Conditions**

- A mapped `sabb_voucher_type` and `sabb_voucher_no` are required. The referenced header or child must have docstatus below two.

**Evidence** [serial_and_batch_bundle.py L3442–3504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3442-L3504) `get_reserved_voucher_details`

---

<a id="e-stk-serial-246"></a>

### E-STK-SERIAL-246 · Count POS serial holds

`calculation` · trigger `called-by:get_available_serial_nos` · applies to Serial and Batch Bundle · confidence high

Serials sold on POS invoices that are submitted but not yet consolidated are treated as held. The invoices are the non-return ones containing the item and not named in `ignore_voucher_nos`; no warehouse or company restriction is applied. Serials are collected per invoice row from submitted, uncancelled bundles and from the row's serial text. With `check_serial_nos` and a serial list, only those serials and their invoice rows are kept. Serials returned against the kept rows ([E-STK-SERIAL-247](/kb/rules/e-stk-serial-3/#e-stk-serial-247)) are subtracted by count, and each serial with a positive remaining count is held.

**Conditions**

- Only nonempty row maps contribute. Checking mode narrows both counts and return lookup.

**Edge cases**

- If none of the selected invoice rows has a bundle, the function ends before reading serial text, so POS rows that only carry typed serial numbers then hold nothing.

**Formula**

Remaining count = bundle and direct occurrences − returned occurrences per serial.

**Evidence** [serial_and_batch_bundle.py L3507–3522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3507-L3522) `get_reserved_serial_nos_for_pos`; [serial_and_batch_bundle.py L3525–3542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3525-L3542) `get_unconsolidated_pos_invoice_items`; [serial_and_batch_bundle.py L3545–3563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3545-L3563) `get_pos_serial_nos_by_row`; [serial_and_batch_bundle.py L3566–3573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3566-L3573) `filter_rows_by_serial_nos`; [serial_and_batch_bundle.py L2762–2784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2762-L2784) `_get_serial_batch_ledgers`; [serial_and_batch_bundle.py L2787–2790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2787-L2790) `get_filters_for_bundle`

**Tests cited** `TestSerialandBatchBundleLogic.test_pos_reservations_are_limited_to_requested_serial_nos`

---

<a id="e-stk-serial-247"></a>

### E-STK-SERIAL-247 · Collect serials returned against POS rows

`integration` · trigger `called-by:get_reserved_serial_nos_for_pos` · applies to Serial and Batch Bundle · confidence high

For every retained POS invoice row, the submitted return invoices whose `return_against` is that invoice are searched for rows linked back to it. A row whose name equals `ignore_voucher_detail_no` is left out. A return row's typed serial text is used only when it has no bundle, and the serials of all returned bundles are then added.

**Conditions**

- Only linked submitted returns outside the optional ignored detail contribute.

**Porting notes**

- One query runs per retained POS invoice row, so the cost grows with the number of unconsolidated rows.

**Evidence** [serial_and_batch_bundle.py L3576–3589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3576-L3589) `get_pos_returned_serial_nos`; [sales_and_purchase_return.py L1470–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1470-L1517) `get_returned_serial_nos`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`

**Tests cited** `TestSerialandBatchBundleLogic.test_pos_reservations_are_limited_to_requested_serial_nos`

---

<a id="e-stk-serial-248"></a>

### E-STK-SERIAL-248 · Respect ownership of serial reservations

`validation` · trigger `called-by:get_available_serial_nos` · applies to Serial and Batch Bundle · confidence high

A reservation belongs to the current document when its voucher number or its detail row name is among the resolved references. Priority picking happens only when the caller sets `pick_reserved_items`. It collects the serials of the document's own reservations and, while going through the reservations in order, refuses at the first one that belongs to another document and whose serial is in the caller's `serial_nos`. Without `pick_reserved_items` no priority list is produced and nothing is refused here. The separate exclusion list holds the serials of all reservations that do not belong to the current document.

**Conditions**

- Explicit conflict refusal requires reserved picking and a supplied list containing a serial reserved for another document.
- Automatic bundle creation sets `pick_reserved_items` only for Delivery Note, Sales Invoice and POS Invoice.

**Refused when**

- If reserved picking explicitly requests a serial held for another document, identify the serial and owning voucher and prohibit use elsewhere.

**Evidence** [serial_and_batch_bundle.py L3592–3610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3592-L3610) `get_reserved_serial_nos_for_voucher`; [serial_and_batch_bundle.py L3613–3621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3613-L3621) `get_other_doc_reserved_serials`; [serial_and_batch_bundle.py L3624–3626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3624-L3626) `is_reserved_for_voucher`; [serial_batch_bundle.py L1479–1489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1479-L1489) `SerialBatchCreation.get_reservation_kwargs`

---

<a id="e-stk-serial-249"></a>

### E-STK-SERIAL-249 · Find outstanding serial reservations

`integration` · trigger `called-by:get_available_serial_nos, remove_serial_nos_reserved_for_others` · applies to Serial and Batch Bundle · confidence high

Join submitted Stock Reservation Entry to children for the requested item, excluding Closed status. Require Serial and Batch basis, delivered quantity below reserved at parent and below quantity at child. Filter warehouse by supplied list or scalar and exclude reservation names in `ignore_voucher_nos`. Return serial and owning voucher references by child index.

**Conditions**

- Outstanding balances are required at both levels. Warehouse and ignored names are optional.

**Edge cases**

- Only Closed reservations are excluded by status, and only delivered quantities decide what is outstanding; no company filter is applied.
- The pick list calls this with the item code alone, so reservations in every warehouse are returned to it.

**Evidence** [serial_and_batch_bundle.py L3629–3663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3629-L3663) `get_reserved_serial_nos_for_sre`; [pick_list.py L1621–1629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1621-L1629) `remove_serial_nos_reserved_for_others`

---

<a id="e-stk-serial-250"></a>

### E-STK-SERIAL-250 · Diagnose a single serial hold

`integration` · trigger `called-by:SerialandBatchBundle.validate_serial_nos_inventory` · applies to Serial and Batch Bundle · confidence high

Find the first submitted Serial and Batch reservation for item, warehouse and serial outside Delivered, Cancelled and Closed whose child quantity differs from delivery. Return reservation name and owning voucher type and number or no value.

**Conditions**

- The child has unequal quantities on a matching nonterminal reservation.

**Edge cases**

- Only one row is taken and no ordering is applied, so if several reservations match, which one is named is not determined.

**Evidence** [serial_and_batch_bundle.py L3666–3689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3666-L3689) `get_serial_no_reservation`

---

<a id="e-stk-serial-251"></a>

### E-STK-SERIAL-251 · Net POS batch holds exactly once

`calculation` · trigger `called-by:get_auto_batch_nos` · applies to Serial and Batch Bundle · confidence high

Select submitted POS invoices with blank or null consolidation link and matching item including returns. Apply optional company, ignored invoice names and warehouse list or scalar. Sum submitted linked allocation quantities by batch and warehouse. Only for direct batches without bundle subtract `stock_qty` instead. Apply supplied batch list or singleton to both paths.

**Conditions**

- The invoice remains unconsolidated. A bundle suppresses direct counting. No separate return sign flip applies.

**Edge cases**

- No posting-date cutoff applies: every unconsolidated submitted POS invoice counts, even one dated after the request.
- Return invoices raise availability, because their signed quantities are positive for bundles and the negated `stock_qty` of a return row is positive for typed batches.

**Porting notes**

- The bundle quantities are read only from submitted, uncancelled bundles.

**Formula**

Adjustment per key = sum of signed bundle qty − sum of unbundled `stock_qty`.

**Evidence** [serial_and_batch_bundle.py L3692–3776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3692-L3776) `get_reserved_batches_for_pos`; [serial_and_batch_bundle.py L2762–2784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2762-L2784) `_get_serial_batch_ledgers`; [serial_and_batch_bundle.py L2787–2790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2787-L2790) `get_filters_for_bundle`

**Tests cited** `TestBatch.test_batch_qty_on_pos_creation`, `TestBatch.test_pos_reserved_batch_qty_of_other_warehouse_is_ignored`, `TestBatch.test_pos_reserved_bundle_qty_of_other_batch_is_ignored`, `TestBatch.test_pos_reserved_batch_with_bundle_is_counted_once`

---

<a id="e-stk-serial-252"></a>

### E-STK-SERIAL-252 · Subtract outstanding batch reservations

`calculation` · trigger `called-by:get_auto_batch_nos` · applies to Serial and Batch Bundle · confidence high

Join submitted Serial and Batch reservations for this item with parent delivery below reserved quantity. Group children by batch and parent warehouse. Optionally match company, batch or warehouse lists or scalars and exclude ignored reservation names. Return signed adjustments or an empty map.

**Conditions**

- Outstanding parent quantity and matching basis are required. There is no child status filter.

**Edge cases**

- Unlike the serial lookup, this query has no status filter, so a Closed reservation that is not fully delivered still reduces batch availability.
- No posting-date cutoff applies to reservations.

**Formula**

Adjustment = negative sum of child qty less `delivered_qty` per key.

**Evidence** [serial_and_batch_bundle.py L3779–3826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3779-L3826) `get_reserved_batches_for_sre`

**Tests cited** `TestBatch.test_ignore_reserved_qty`

---

<a id="e-stk-serial-253"></a>

### E-STK-SERIAL-253 · Calculate internal stock quantity

`calculation` · trigger `called-by:get_batch_qty, Batch.recalculate_batch_qty, PickList.validate_stock_qty, get_available_qty_to_reserve, StockReconciliation, batch_has_not_available, get_lowest_batch_qty_after, get_available_batch_qty, report:Stock Qty vs Batch Qty` · applies to Serial and Batch Bundle · confidence high

This is the internal way to read batch quantities. It takes the caller's other options unchanged, sets `batch_no` and `warehouse` from its arguments and replaces `based_on` with the stock setting, whatever the caller passed. A `posting_date` and `posting_time` are combined only when no `posting_datetime` was given. It then runs the automatic batch calculation ([E-STK-SERIAL-255](/kb/rules/e-stk-serial-3/#e-stk-serial-255)). When both a batch and a warehouse are given, it returns one number, the sum of the quantities of the rows for that batch, which is zero when there are none. Otherwise it returns the rows themselves, across all applicable warehouses and without any user-permission restriction.

**Conditions**

- Only a truthy `batch_no` and warehouse produce a scalar.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` supplies ordering.

**Edge cases**

- Unless the caller opts out, the single figure is net of POS and stock reservation holds and, without `consider_negative_batches`, a zero or negative balance yields zero.

**Formula**

Result for one batch and warehouse = sum of matching row qty.

**Evidence** [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3866–3872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3866-L3872) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3904–3906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3904-L3906) `get_auto_batch_nos`

**Tests cited** `TestBatch.test_get_batch_qty`, `TestBatch.test_ignore_reserved_qty`, `TestBatch.test_total_batch_qty`

---

<a id="e-stk-serial-254"></a>

### E-STK-SERIAL-254 · Constrain selection to sales order reservations

`integration` · trigger `called-by:get_auto_data_rows, get_batch_qty_for_stock, batch.get_available_batches, pick list, stock entry, subcontracting, reservation and stock ledger batch lookups` · applies to Serial and Batch Bundle · confidence high

For `against_sales_order` fetch distinct batch and warehouse pairs from submitted reservations for that voucher with child delivered quantity below quantity. If present replace request filters with independent lists of batch names and warehouses. Combine date and time only if timestamp missing. Fetch both bundled and direct balances.

**Conditions**

- A supplied order with outstanding allocations replaces filters. Without hits preserve existing filters.

**Edge cases**

- Independent lists can admit combinations absent from the original pairs.
- The reservation lookup filters only on the Sales Order number and outstanding lines; it does not restrict item, voucher type or reservation status.
- After the stock, POS and reservation reads, both `batch_no` and `warehouse` are set to none, so a warehouse the caller originally passed is not restored for the later pick list read or the future-balance check.

**Evidence** [serial_and_batch_bundle.py L3847–3864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3847-L3864) `get_auto_batch_nos`; [serial_and_batch_bundle.py L3944–3960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3944-L3960) `get_batches_to_be_considered`; [serial_and_batch_bundle.py L3874–3875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3874-L3875) `get_auto_batch_nos`

---

<a id="e-stk-serial-255"></a>

### E-STK-SERIAL-255 · Merge stock sources and holds

`calculation` · trigger `called-by:get_auto_data_rows, get_batch_qty_for_stock, batch.get_available_batches, pick list, stock entry, subcontracting, reservation and stock ledger batch lookups` · applies to Serial and Batch Bundle · confidence high

Batch availability is built from several sources keyed by batch and warehouse. The bundle-based balances ([E-STK-SERIAL-260](/kb/rules/e-stk-serial-3/#e-stk-serial-260)) are the starting rows. The balances from ledger rows that carry a `batch_no` directly ([E-STK-SERIAL-261](/kb/rules/e-stk-serial-3/#e-stk-serial-261)) are added to a matching row or appended as new rows. Unless `for_stock_levels` is set, POS holds are then applied, and unless `ignore_reserved_stock` is set, stock reservation holds. Pick list holds apply only when `is_pick_list` is set, and `already_picked_batches` is applied last. Holds only adjust existing rows: a hold on a batch with no available row is dropped. Each adjusted quantity is rounded to the precision of the ledger's `actual_qty`.

**Conditions**

- `for_stock_levels` suppresses POS. The reservation bypass affects stock reservations separately. Only the direct merge permits `add_missing`.

**Steps**

1. Append or merge direct balances.
2. Apply POS holds before stock reservations.
3. Apply pick list and existing selections without creating new balance rows.

**Edge cases**

- Appended direct-ledger rows are not rounded and go to the end of the list, so for FIFO and LIFO the order is not merged by batch age across the two sources.
- No caller inside the application was found that sets `is_pick_list`; it can arrive only through request arguments.

**Porting notes**

- The merge scans available rows for each adjustment key.

**Open questions**

- Whether a ledger row can carry both a direct batch and a bundle for the same quantity, which would count it twice here, is not established from these lines.

**Formula**

Adjusted qty = old qty + signed adjustment rounded at Stock Ledger Entry `actual_qty` precision.

**Evidence** [serial_and_batch_bundle.py L3866–3890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3866-L3890) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4021–4035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4021-L4035) `update_available_batches`

**Tests cited** `TestBatch.test_ignore_reserved_qty`, `TestBatch.test_pos_reserved_batch_with_bundle_is_counted_once`, `TestBatch.test_pos_reservation_of_expired_batch_is_skipped`, `TestSerialandBatchBundle.test_auto_picked_batch_skips_batch_held_by_a_later_row`, `TestSerialandBatchBundleLogic.test_update_available_batches_nets_reservations_without_float_noise`

---

<a id="e-stk-serial-256"></a>

### E-STK-SERIAL-256 · Order and filter automatic lots

`integration` · trigger `called-by:get_auto_data_rows, get_batch_qty_for_stock, batch.get_available_batches, pick list, stock entry, subcontracting, reservation and stock ledger batch lookups` · applies to Serial and Batch Bundle · confidence high

For Expiry sort combined balances ascending with absent dates represented by `9999-12-31`. With balances and a posting timestamp cap by subsequent availability unless reading stock levels or `do_not_check_future_batches`. Unless `consider_negative_batches` retain only quantities positive at stock ledger movement precision. Falsy floating demand returns all rows, otherwise allocate in order.

**Conditions**

- Only Expiry reorders combined data. Future checking requires timestamped nonempty non-stock-level results and no bypass. Negative inclusion also keeps zero.

**Edge cases**

- A negative requested quantity counts as a demand, and the allocation then returns no rows.
- With `consider_negative_batches` and a demand, negative rows enter the allocation ([E-STK-SERIAL-259](/kb/rules/e-stk-serial-3/#e-stk-serial-259)).

**Evidence** [serial_and_batch_bundle.py L3892–3913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3892-L3913) `get_auto_batch_nos`

**Tests cited** `TestBatch.test_backdated_delivery_picks_a_batch_that_expired_after_its_posting_date`, `TestBatch.test_backdated_delivery_skips_a_batch_used_up_after_its_posting_date`, `TestBatch.test_backdated_delivery_takes_only_what_is_left_in_a_batch_after_its_posting_date`

---

<a id="e-stk-serial-257"></a>

### E-STK-SERIAL-257 · Select remaining reserved batches by detail

`calculation` · trigger `called-by:get_auto_data_rows` · applies to Serial and Batch Bundle · confidence high

For submitted reservations on `scio_detail` sum outstanding child quantities by batch and child warehouse excluding equal quantities. Order by batch ascending. Return all when demand is zero, otherwise allocate to floating demand.

**Conditions**

- The reservation detail matches and qty differs from `delivered_qty`.

**Edge cases**

- The query does not filter by item, warehouse or reservation status, and lines without a batch are grouped under an empty batch.

**Formula**

Remaining = sum of qty − `delivered_qty` across each group.

**Evidence** [serial_and_batch_bundle.py L3916–3941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3916-L3941) `get_batch_nos_from_sre`

---

<a id="e-stk-serial-258"></a>

### E-STK-SERIAL-258 · Cap historical picks at remaining stock

`calculation` · trigger `called-by:get_auto_batch_nos` · applies to Serial and Batch Bundle · confidence high

Restrict the request to candidate batches, preserve the original expiry threshold, delete the timestamp and disable future recursion. Query again with no posting date, negative balances included and zero demand. For positive historical rows with a matching batch and warehouse cap at the later quantity floored at zero. Missing later keys and nonpositive rows stay unchanged.

**Conditions**

- Only a positive candidate with matching `future_qty` is capped.

**Steps**

1. Save the expiry cutoff before removing the posting timestamp.
2. Query unrestricted dates with recursion disabled.
3. Cap each matching positive row at the available remainder.

**Edge cases**

- The cap uses the balance after all later movements, not the lowest running balance in between.
- The later lookup still subtracts reservation holds (and pick list holds when requested), so the cap reflects them.

**Porting notes**

- The request mapping is mutated.
- The caller's request object is changed: its timestamp is removed, `batch_no` is replaced with the candidate batches and `do_not_check_future_batches` is set.

**Formula**

Capped qty = maximum of zero and the minimum of original and later quantities.

**Evidence** [serial_and_batch_bundle.py L3963–3984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3963-L3984) `filter_zero_near_batches`; [serial_and_batch_bundle.py L3870–3890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3870-L3890) `get_auto_batch_nos`

**Tests cited** `TestBatch.test_backdated_delivery_skips_a_batch_used_up_after_its_posting_date`, `TestBatch.test_backdated_delivery_takes_only_what_is_left_in_a_batch_after_its_posting_date`

---

<a id="e-stk-serial-259"></a>

### E-STK-SERIAL-259 · Allocate quantities across ordered batches

`calculation` · trigger `called-by:get_auto_batch_nos, get_batch_nos_from_sre, get_auto_data_rows_in_warehouses` · applies to Serial and Batch Bundle · confidence high

Stop when remaining demand at Stock Ledger Entry `actual_qty` precision is nonpositive. For each row take the whole floating batch quantity if demand is larger and subtract it without rounding. Otherwise take the remaining demand and set it to zero. Emit batch, warehouse and amount taken. Exhaustion can yield a partial allocation.

**Conditions**

- Remaining demand must round positive. There is no separate positivity check on batch quantities.

**Edge cases**

- A row with a negative quantity is taken as it is when the demand exceeds it, which increases the remaining demand for later rows.
- Output rows carry only batch, quantity and warehouse; other fields such as the expiry date are not kept.

**Formula**

Allocated units = minimum of remaining qty and `batch_qty`.

**Evidence** [serial_and_batch_bundle.py L3987–4018](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3987-L4018) `get_qty_based_available_batches`

**Tests cited** `TestSerialandBatchBundleLogic.test_get_qty_based_available_batches_allocates_across_batches`, `TestSerialandBatchBundleLogic.test_get_qty_based_available_batches_leaves_no_float_remainder`

---

<a id="e-stk-serial-260"></a>

### E-STK-SERIAL-260 · Aggregate bundled batch availability

`calculation` · trigger `called-by:get_auto_batch_nos` · applies to Serial and Batch Bundle · confidence high

Join noncancelled ledger rows to children by bundle and to Batch by child batch. Sum child quantities by child batch and warehouse with expiry. Apply supplied ledger company, scalar or list item and warehouse, child batch restriction and excluded vouchers. Outside stock-level mode require enabled lots with expiry absent or at least the expiry threshold. Include timestamps through the cutoff, restricting ties to creation strictly earlier when supplied. Sort by Batch creation ascending, descending for LIFO, or expiry ascending for Expiry.

**Conditions**

- Only live ledgers join. `for_stock_levels` bypasses disabled and expiry filtering. Creation only refines a supplied posting cutoff.

**Edge cases**

- Quantities are signed sums of bundle lines, so outward lines reduce the balance.
- The warehouse filter tests the ledger row's warehouse while the grouping uses the bundle line's warehouse.

**Formula**

Available quantity = sum of child qty for each batch and warehouse.

**Evidence** [serial_and_batch_bundle.py L4038–4106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4038-L4106) `get_available_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`

**Tests cited** `TestBatch.test_backdated_delivery_picks_a_batch_that_expired_after_its_posting_date`, `TestBatch.test_backdated_delivery_skips_a_batch_used_up_after_its_posting_date`, `TestBatch.test_backdated_delivery_takes_only_what_is_left_in_a_batch_after_its_posting_date`

---

<a id="e-stk-serial-261"></a>

### E-STK-SERIAL-261 · Aggregate direct batch availability

`calculation` · trigger `called-by:get_auto_batch_nos` · applies to Serial and Batch Bundle · confidence high

Join noncancelled ledger rows with populated batch links to Batch. Filter optional company, scalar or list warehouse, item and batch and ignored voucher numbers. Outside stock levels require absent expiry or expiry at least the threshold. Through the posting cutoff require strictly earlier creation on ties if supplied. Sum actual movement by batch and location, order by batch creation ascending, descending for LIFO or expiry ascending for Expiry and accumulate duplicate keys.

**Conditions**

- Only nonnull batch links qualify. No explicit disabled or null-bundle predicate applies here.

**Edge cases**

- Because this source does not test whether a batch is disabled, a disabled batch with direct ledger rows is still counted and, being merged with appending allowed, can be picked even outside stock-level mode.

**Formula**

Direct balance = sum of `actual_qty` by `batch_no` and warehouse.

**Evidence** [serial_and_batch_bundle.py L4388–4454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4388-L4454) `get_stock_ledgers_batches`; [serial_and_batch_bundle.py L3881–3881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3881-L3881) `get_auto_batch_nos`

**Tests cited** `TestBatch.test_get_batch_qty`, `TestSerialandBatchBundle.test_old_batch_valuation`

---

<a id="e-stk-serial-262"></a>

### E-STK-SERIAL-262 · Calculate picked batch holds

`calculation` · trigger `called-by:get_auto_batch_nos` · applies to Serial and Batch Bundle · confidence high

Join uncancelled Outward Pick List children whose docstatus differs from two, with populated voucher number and a matching list outside Completed. Optionally constrain company, item and scalar or list warehouse. Sum by batch and warehouse and omit zero totals.

**Conditions**

- Children are not cancelled and the pick list is incomplete. Draft children can contribute.

**Edge cases**

- The read does not apply `ignore_voucher_nos`, so the holds of the pick list being edited are counted as well.
- Only reached when the caller sets `is_pick_list`; no caller inside the application was found that does.

**Formula**

Hold adjustment = sum of signed qty per batch and warehouse.

**Evidence** [serial_and_batch_bundle.py L4145–4199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4145-L4199) `get_picked_batches`; [serial_and_batch_bundle.py L3877–3879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3877-L3879) `get_auto_batch_nos`; [serial_and_batch_bundle.py L4101–4102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4101-L4102) `get_available_batches`

**Tests cited** `TestSerialandBatchBundle.test_get_picked_batches_runs`

---

<a id="e-stk-serial-263"></a>

### E-STK-SERIAL-263 · List incomplete pick serials

`integration` · trigger `called-by:none found in the application` · applies to Serial and Batch Bundle · confidence high

Join live Outward Pick List children with status other than cancelled and nonnull voucher number to lists outside Completed. Filter supplied item and scalar or list warehouse. Return populated serials without deduplication or empty list for no hits.

**Conditions**

- Child docstatus differs from two, `is_cancelled` is zero and pick list remains incomplete.

**Edge cases**

- No caller of this function was found, so it has no effect unless other code imports it.
- An empty item code removes the item filter.

**Evidence** [serial_and_batch_bundle.py L4202–4236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4202-L4236) `get_picked_serial_nos`

---

<a id="e-stk-serial-264"></a>

### E-STK-SERIAL-264 · Query voucher allocation history

`integration` · trigger `called-by:get_voucher_wise_serial_batch_from_bundle` · applies to Serial and Batch Bundle · confidence high

Join submitted uncancelled Inward or Outward headers to entries ordered by header posting timestamp. Return serial, batch, quantity, incoming rate and header item, warehouse, voucher, detail, timestamp and direction. Skip null filters, return empty on an empty list and ignore `get_subcontracted_item` as a filter. Apply name, item, warehouse, voucher, company and detail to the header, `posting_datetime` as inclusive lower bound and other fields to children. Lists use membership and scalars equality.

**Conditions**

- Only submitted live stock directions participate. Any empty list short-circuits.

**Edge cases**

- Only none values are skipped: other empty values such as zero are applied as equality filters, which is how `is_outward` set to zero selects inward lines.

**Evidence** [serial_and_batch_bundle.py L4239–4290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4239-L4290) `get_ledgers_from_serial_batch_bundle`; [subcontracting_controller.py L967–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L967-L971) `SubcontractingController.get_available_materials`

---

<a id="e-stk-serial-265"></a>

### E-STK-SERIAL-265 · Group stock history by voucher

`calculation` · trigger `called-by:StockEntry._set_serial_batch_for_disassembly_from_stock_entry, stock entry material lookup, subcontracting transferred materials` · applies to Serial and Batch Bundle · confidence high

Serial and batch history of one or more vouchers is grouped for reuse by disassembly and subcontracting. Each group is identified by item, warehouse and voucher; when `get_subcontracted_item` names a table and field, the value of that field on the row's voucher detail record (the subcontracted item) is inserted after the item. The first row of a group is kept as its representative row. Every serial is appended to the group's serial list, and the representative row's quantity is then replaced by the number of serials collected, negative when the current row is Outward. Every row with a batch adds its quantity to that batch's total. When there is no history, an empty mapping is returned.

**Conditions**

- A supplied subcontract field expands the grouping key. Only populated identifiers contribute.

**Edge cases**

- For a group without serials the representative row keeps the quantity of its first line only; the batch totals hold the full quantities.

**Formula**

Representative qty = serial count × negative one for Outward or positive one otherwise. Batch quantity accumulates row qty.

**Evidence** [serial_and_batch_bundle.py L4110–4142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4110-L4142) `get_voucher_wise_serial_batch_from_bundle`

---

<a id="e-stk-serial-266"></a>

### E-STK-SERIAL-266 · Read serial history to a cutoff

`integration` · trigger `called-by:get_serial_nos_in_stock_on, get_serial_nos_based_on_posting_date` · applies to Serial and Batch Bundle · confidence high

Select posting timestamp, movement quantity, serial text and bundle on live ledgers ascending by posting then creation. Apply optional warehouse and item lists or scalars and inclusive posting cutoff with strictly earlier creation for ties when supplied. Prefer `serial_nos` over `serial_no` and wrap scalars. Remove falsy identifiers and return empty when that empties a supplied collection. For requested serials left join children and return distinct rows matching child serial or direct text. Exclude a specified detail, otherwise exclude the supplied voucher.

**Conditions**

- Only noncancelled rows qualify. Creation refines a timestamp. Explicit detail exclusion takes precedence.

**Edge cases**

- Duplicate removal compares only the four selected values, so two direct-text movements with identical time, quantity, text and no bundle collapse into one.

**Evidence** [serial_and_batch_bundle.py L4293–4363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4293-L4363) `get_stock_ledgers_for_serial_nos`

**Tests cited** `TestSerialandBatchBundle.test_serial_availability_at_posting_cutoff`, `TestSerialandBatchBundleLogic.test_get_stock_ledgers_for_serial_nos_large_list`, `TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos`

---

<a id="e-stk-serial-267"></a>

### E-STK-SERIAL-267 · Match long direct serial lists safely

`integration` · trigger `called-by:get_stock_ledgers_for_serial_nos, StockLedgerEntry.get_last_inward_dimensions` · applies to Serial and Batch Bundle · confidence high

Wrap nonempty direct serial text with newlines and match complete newline-delimited alternatives. Escape each requested name for regular expressions. Before appending a name flush a nonempty group when its accumulated byte count plus the new escaped byte length exceeds 10000. Count one extra byte after each addition and emit the final group. Any group may match.

**Conditions**

- Only a nonempty group can be flushed early. Direct serial text must not be empty.

**Edge cases**

- The default pattern treats only line breaks as separators, so serial text separated by commas or padded with spaces does not match; the inventory dimension check passes its own pattern that allows commas and surrounding space.

**Evidence** [serial_and_batch_bundle.py L4366–4371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4366-L4371) `get_legacy_serial_no_condition`; [serial_and_batch_bundle.py L4374–4385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4374-L4385) `get_regex_batches`; [stock_ledger_entry.py L259–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L259-L263) `StockLedgerEntry.get_last_inward_dimensions`

**Tests cited** `TestSerialandBatchBundleLogic.test_get_stock_ledgers_for_serial_nos_large_list`

---

<a id="e-stk-serial-268"></a>

### E-STK-SERIAL-268 · Read a serial's batch

`integration` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_batch_no_from_serial_no, client` · applies to Serial and Batch Bundle · confidence high

Return the cached `batch_no` field of the Serial No identified by the supplied serial. This lookup adds no warehouse or transaction condition.

**Edge cases**

- The method is callable from the browser and performs no permission check of its own; a serial without a batch, or an unknown serial, gives no value.

**Evidence** [serial_and_batch_bundle.py L4458–4459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4458-L4459) `get_batch_no_from_serial_no`

---

<a id="e-stk-serial-269"></a>

### E-STK-SERIAL-269 · Check or create individual identifiers

`permission` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.is_serial_batch_no_exists, client` · applies to Serial and Batch Bundle · confidence high

Require Item selection. Process populated serial then batch, doing nothing for existing names. Only Inward can create missing names and each creation requires bundle create rights. Save a new Serial No with `serial_no` and `item_code` or Batch with `batch_id` and item, bypassing document permission checks.

**Conditions**

- The caller needs Item selection permission even for an existing identifier. A populated missing identifier requires Inward and bundle creation permission to be created.

**Refused when**

- Reject absent Item selection permission.
- For a missing serial outside Inward report that serial as unknown.
- For a missing batch outside Inward report that batch as unknown.
- Refuse a missing identifier's creation without bundle creation permission.

**Edge cases**

- For the company default on a newly inserted serial, see [E-STK-SERIAL-325](/kb/rules/e-stk-serial-3/#e-stk-serial-325).
- An existing serial or batch is accepted without checking that it belongs to `item_code`.
- A new serial and a new batch given together are created separately and this method does not link them.
- The selector dialog calls this when a code is scanned, so a new master can remain even if the dialog is then abandoned.

**Evidence** [serial_and_batch_bundle.py L4463–4478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4463-L4478) `is_serial_batch_no_exists`; [serial_and_batch_bundle.py L4481–4485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4481-L4485) `make_serial_no`; [serial_and_batch_bundle.py L4488–4492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4488-L4492) `make_batch_no`; [serial_no_batch_selector.js L583–602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L583-L602) `scan_barcode_data`

---

<a id="e-stk-serial-270"></a>

### E-STK-SERIAL-270 · Check serial existence within a parent

`integration` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.is_duplicate_serial_no` · applies to Serial and Batch Bundle · confidence high

Return the database existence result for an entry matching both the supplied bundle parent and serial. This does not filter by status or exclude a current row.

**Conditions**

- Both the parent and the serial must match the same entry.

**Edge cases**

- The method performs no permission check, and no caller of it was found; the browser scanner has its own function of the same name.

**Evidence** [serial_and_batch_bundle.py L4496–4497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4496-L4497) `is_duplicate_serial_no`

---

<a id="e-stk-serial-271"></a>

### E-STK-SERIAL-271 · Offer batch operations on saved forms

`integration` · trigger `client` · applies to Batch · confidence high

Limit item selection to stock items with batch tracking. Increment the dashboard request counter on refresh. Only saved batches get a Stock Ledger shortcut filtered by `batch_no`, the dashboard and a frozen recount action that reloads the document on completion.

**Conditions**

- Dashboard and actions require an existing batch.

**Evidence** [batch.js L4–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.js#L4-L39) `<module>`

---

<a id="e-stk-serial-272"></a>

### E-STK-SERIAL-272 · Recalculate expiry in the browser

`defaulting` · trigger `client` · applies to Batch · confidence high

On item or manufacture date change fetch item shelf life and expiry policy. When both enabled and populated overwrite even a populated expiry date. Only on item change with expiry enabled but no shelf life make expiry required. Otherwise leave existing values alone.

**Conditions**

- `has_expiry_date` and truthy `shelf_life_in_days` trigger date assignment.

**Edge cases**

- The browser does not check that `manufacturing_date` is filled before adding the shelf life, so changing the item with an empty manufacture date still passes the missing value to the date helper.
- Once the item change has made `expiry_date` required, this script never removes that requirement, and changing `manufacturing_date` never sets it.
- A manufacture date change alone assigns an expiry date only when both `has_expiry_date` and `shelf_life_in_days` are set on the Item.

**Open questions**

- Which date the framework date helper `add_days` assumes for a missing value depends on the bundled date library, whose code was not read.

**Formula**

`expiry_date` = `manufacturing_date` plus `shelf_life_in_days` days.

**Evidence** [batch.js L40–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.js#L40-L60) `<module>`; [batch.js L210–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.js#L210-L220) `<module>`; [datetime.js L93–95](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datetime.js#L93-L95) `<module>`

---

<a id="e-stk-serial-273"></a>

### E-STK-SERIAL-273 · Show current stock by warehouse

`report` · trigger `client` · applies to Batch · confidence high

For saved batches compare expiry strictly before the site date. Request quantity for batch and item including negative rows and ignoring stock reservations, using stock-level mode only for disabled or expired batches. Discard stale responses by request counter. Show an empty-stock notice without nonzero rows, otherwise list nonzero warehouse quantities with escaped warehouse names. Remove move for disabled batches and split for either disabled or expired batches. The comparison date is the current date in the system time zone, not the time zone of the user.

**Conditions**

- A current request on an existing batch is required. Expiry today does not restrict actions.

**Porting notes**

- The quantity comparator returns no value, so a sorted order is not established.

**Evidence** [batch.js L61–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.js#L61-L122) `<module>`; [datetime.js L234–252](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datetime.js#L234-L252) `<module>`

---

<a id="e-stk-serial-274"></a>

### E-STK-SERIAL-274 · Move a dashboard balance

`integration` · trigger `client` · applies to Batch, Stock Entry · confidence high

Prompt for destination and send the full displayed quantity, item, batch, source warehouse and source references. The helper requires Stock Entry creation rights, defaults to today and the source company, creates a draft outward allocation and inserts and submits a Stock Entry. With destination use Material Transfer, with source alone use Material Issue. Show the created link and refresh.

**Conditions**

- The batch is enabled and the displayed quantity is selected for movement. Destination is not marked mandatory.

**Steps**

1. The helper takes the company from the source warehouse, the cost center from that company and, for a non-opening entry, the expense account from its `stock_adjustment_account`.
2. It builds the outward bundle for the batch in draft, attaches it to the single item row, inserts the Stock Entry and submits it.

**Refused when**

- Without Stock Entry create rights refuse movement.

**Edge cases**

- The dialog passes the reference name of the batch as `source_document` together with `reference_doctype`, but the helper reads neither, so the created Stock Entry does not record them.
- The quantity arrives as text; the helper converts it to a decimal number when it contains a period and to a whole number otherwise.
- The move button is offered on every warehouse row with a nonzero quantity, including a negative one.

**Evidence** [batch.js L121–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.js#L121-L167) `<module>`; [stock_entry_utils.py L56–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L56-L119) `make_stock_entry`; [stock_entry_utils.py L126–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L126-L208) `make_stock_entry`

---

<a id="e-stk-serial-275"></a>

### E-STK-SERIAL-275 · Request a split from the dashboard

`integration` · trigger `client` · applies to Batch · confidence high

Prompt for floating quantity defaulted to the warehouse balance and optional `new_batch_id`. Submit these with warehouse, source batch and item to `split_batch`. Reload after success.

**Conditions**

- Only enabled unexpired batches retain the split action.

**Evidence** [batch.js L121–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.js#L121-L122) `<module>`; [batch.js L169–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.js#L169-L201) `<module>`

---

<a id="e-stk-serial-276"></a>

### E-STK-SERIAL-276 · Classify batch list rows

`state` · trigger `client` · applies to Batch · confidence high

Show disabled first, then expired for dates before the current day in the time zone of the user, then empty for falsy quantity, otherwise active. Disabled and empty are gray, expired red and active green. The expired filter also requires positive stock and enabled status. Active filtering requires positive stock and enabled status and empty filtering requires enabled zero stock.

**Conditions**

- The first matching state wins.

**Edge cases**

- Negative quantities can display as active while failing the active filter.
- The filter attached to the Active indicator does not exclude expired batches, and the filter attached to the Empty indicator does not either, so filtering by them can list rows that show as Expired.
- A batch without `expiry_date` never shows as Expired.

**Evidence** [batch_list.js L1–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch_list.js#L1-L21) `<module>`; [datetime.js L238–252](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datetime.js#L238-L252) `<module>`; [datetime.js L267–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/datetime.js#L267-L269) `<module>`

---

<a id="e-stk-serial-277"></a>

### E-STK-SERIAL-277 · Configure the serial master form

`integration` · trigger `client` · applies to Serial No · confidence high

Register name fetches from customer and supplier and fetch name, description, group and brand from item. Restrict items to serialized stock and work orders to submitted records. Enable item edits only on new documents. The ledger action opens Serial No Ledger for item and serial with current date and time.

**Conditions**

- Only local records permit item editing.

**Edge cases**

- The script registers fetches into `customer_name` and `supplier_name`, but the Serial No definition has neither of these fields nor a `supplier` field, so these two fetches have nothing to fill.

**Evidence** [serial_no.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.js#L4-L42) `<module>`; [serial_no.json L11–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L11-L48) `<module>`

---

<a id="e-stk-serial-278"></a>

### E-STK-SERIAL-278 · Block manual submission and offer inward creation

`validation` · trigger `client` · applies to Serial and Batch Bundle · confidence high

The bundle form refuses every manual submission. On refresh prepare the tracking prompt and toggle fields. On item or direction changes clear custom buttons and rebuild the prompt. Only draft Inward with an item gets the creation button labelled for serials, batches or both.

**Conditions**

- Manual form submission always fails. Prompt requires docstatus zero, `item_code` and Inward.

**Refused when**

- Tell the operator that direct bundle submission is unavailable.

**Evidence** [serial_and_batch_bundle.js L4–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L4-L26) `<module>`; [serial_and_batch_bundle.js L48–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L48-L69) `<module>`

---

<a id="e-stk-serial-279"></a>

### E-STK-SERIAL-279 · Validate the form import prompt

`validation` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Default to CSV import. Without batch tracking show the attachment in CSV mode and allow manual serial text when serialized and CSV off. With batch tracking replace the prompt definition with just the attachment field. On accepted input invoke `add_serial_batch` and refresh entries.

**Conditions**

- CSV mode requires a file. Serial tracking requires a file or serial text.

**Refused when**

- Reject CSV mode without an attachment.
- For serial tracking reject absence of both file and serials.

**Edge cases**

- For an item tracked by batch but not by serial number, accepting the prompt without a file passes both browser checks; the server then finds no serial or batch data and leaves the entries unchanged.
- For an item tracked by batch the prompt has no serial text box, so an item tracked by both can be filled only from a file.

**Evidence** [serial_and_batch_bundle.js L71–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L71-L134) `<module>`; [serial_and_batch_bundle.py L2418–2434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2418-L2434) `SerialandBatchBundle.add_serial_batch`

---

<a id="e-stk-serial-280"></a>

### E-STK-SERIAL-280 · Apply form editability and serial unit defaults

`state` · trigger `client` · applies to Serial and Batch Bundle · confidence high

On refresh or tracking flag changes make `naming_series` required according to the integer user default. Its final visibility is controlled by new-record status. For serialized items reset any quantity whose absolute value differs from one to positive one and make quantity read-only. Enable serial and batch columns only for the respective tracking flags.

**Conditions**

- The reset applies only for serial tracking and nonunit magnitude.

**Settings**

- The user default `set_serial_and_batch_bundle_naming_based_on_naming_series` sets the required flag.

**Evidence** [serial_and_batch_bundle.js L136–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L136-L161) `<module>`; [serial_and_batch_bundle.js L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L40-L46) `<module>`

---

<a id="e-stk-serial-281"></a>

### E-STK-SERIAL-281 · Filter form voucher links

`integration` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Use `item_query` for item links. Restrict voucher types to submittable, nonsingle, nonchild Asset Capitalization, Asset Repair, Delivery Note, Installation Note, Job Card, Maintenance Schedule, POS Invoice, Pick List, Purchase Invoice, Purchase Receipt, Quotation, Sales Invoice, Stock Entry, Stock Reconciliation and Subcontracting Receipt. Exclude cancelled voucher numbers.

**Conditions**

- Only listed types meeting all metadata filters qualify. Voucher docstatus must differ from two.

**Evidence** [serial_and_batch_bundle.js L163–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L163-L206) `<module>`

---

<a id="e-stk-serial-282"></a>

### E-STK-SERIAL-282 · Filter and default allocation links

`defaulting` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Filter header warehouses to nongroups in the company and entry warehouses to that company. Limit serials to the item. For Outward query batches by item and warehouse, otherwise show enabled batches for the item. On a populated warehouse change call `set_warehouse` and refresh rows. Default new entries to a populated header warehouse. The Outward batch query receives only the item and the header warehouse, with no posting date or inward flag, so the search applies no posting time cutoff and excludes batches that expired before today.

**Conditions**

- A populated header warehouse is required for propagation. Outward selects the stock query.

**Evidence** [serial_and_batch_bundle.js L208–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L208-L260) `<module>`; [serial_and_batch_bundle.js L28–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L28-L38) `<module>`; [queries.py L612–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L612-L656) `get_batches_from_stock_ledger_entries`

---

<a id="e-stk-serial-283"></a>

### E-STK-SERIAL-283 · Mark cancelled bundles in the list

`state` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Show a red cancellation indicator with a matching filter only when `is_cancelled` is truthy. Other records receive no custom state here.

**Conditions**

- The cancellation marker is set.

**Evidence** [serial_and_batch_bundle_list.js L4–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle_list.js#L4-L11) `<module>`

---

<a id="e-stk-serial-284"></a>

### E-STK-SERIAL-284 · Initialize the allocation dialog

`defaulting` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Use the rejected link and warehouse for rejected stock, otherwise the ordinary bundle and warehouse, falling back to source for Outward and target otherwise. Default picking order from boot settings or FIFO. Choose update for an existing link and add otherwise. Default demand to absolute stock quantity, then transfer quantity, then ordinary quantity in truthy priority. For rejected rows convert rejected quantity to stock units first. Preserve initial rows for a bundle, direct serial, direct batch or linked return.

**Conditions**

- `is_rejected` changes the link and quantity source. A linked return requires both return flags.

**Settings**

- Boot default `pick_serial_and_batch_based_on` supplies ordering.

**Formula**

Rejected demand = absolute value of `rejected_qty` × floating `conversion_factor` or unit factor, rounded at `stock_qty` precision.

**Evidence** [serial_no_batch_selector.js L1–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L1-L56) `<module>`; [serial_no_batch_selector.js L57–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L57-L58) `<module>`; [serial_no_batch_selector.js L744–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L744-L761) `<module>`

---

<a id="e-stk-serial-285"></a>

### E-STK-SERIAL-285 · Import direct fields when opening

`state` · trigger `client` · applies to Serial and Batch Bundle · confidence high

For positive demand initialize the dialog quantity. Without an ordinary bundle prefer direct serial text, appending multiple newline-separated values with the row batch or sending a single value to the serial scanner. Clear the source serial field. Otherwise scan any direct batch and clear it. Refresh the grid.

**Conditions**

- Positive demand and no `serial_and_batch_bundle` are required for direct imports.

**Edge cases**

- The row field `serial_no` or `batch_no` is cleared as soon as the dialog opens, before anything is confirmed, so closing the dialog leaves the unsaved form without the value.
- A value put into a scan field runs the normal scan handling: a single direct serial on an inward row creates a missing Serial No, a jointly tracked item takes the batch from the serial master instead of the row, and a direct batch is entered with quantity one whatever the line quantity is.
- For a serialized item that has a direct `batch_no` but no direct `serial_no`, the dialog has no batch scan field, so the batch is cleared from the row without being loaded.
- Serial text ending in a line break counts as more than one value and adds an empty serial row.

**Evidence** [serial_no_batch_selector.js L57–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L57-L79) `<module>`; [serial_no_batch_selector.js L177–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L177-L185) `<module>`; [serial_no_batch_selector.js L603–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L603-L657) `<module>`; [field_group.js L204–217](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/ui/field_group.js#L204-L217) `<module>`; [serial_and_batch_bundle.py L4463–4478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4463-L4478) `is_serial_batch_no_exists`

---

<a id="e-stk-serial-286"></a>

### E-STK-SERIAL-286 · Configure selector filters and input modes

`defaulting` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Fix item, search nongroup company warehouses with an item Bin filter and update the rejected or ordinary warehouse on change before refetching. Show read-only work order on Manufacture Stock Entry. Scan serials when serialized, otherwise scan batches for batch tracking. Filter serials by item and exact location, blank outside Outward, using ordinary then source for Outward, source then target for Stock Entry and resolved warehouse if missing on reconciliation. Offer automatic filters for Outward and attachment controls otherwise. Hide the bulk grid only in manual mode with no rows.

**Conditions**

- Document type, tracking flags, rejection and direction determine the controls. Warehouse changes trigger selection.

**Evidence** [serial_no_batch_selector.js L82–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L82-L156) `<module>`; [serial_no_batch_selector.js L162–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L162-L207) `<module>`

---

<a id="e-stk-serial-287"></a>

### E-STK-SERIAL-287 · Switch between manual and CSV selection

`defaulting` · trigger `client` · applies to Serial and Batch Bundle · confidence high

For serialized items default to manual entry and otherwise CSV. Each selected mode switches off and hides the other. CSV exposes template download and attachment. In manual mode expose serial text and show range entry only without `serial_no_series`.

**Conditions**

- Manual controls require serial tracking. Attachment controls depend on `import_using_csv_file`.

**Edge cases**

- The dialog defines no field called `serial_no_series`, so the condition hiding the range entry is never met and the range entry is shown whenever manual mode is on.

**Evidence** [serial_no_batch_selector.js L210–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L210-L310) `<module>`; [serial_no_batch_selector.js L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L100-L110) `<module>`

---

<a id="e-stk-serial-288"></a>

### E-STK-SERIAL-288 · Expand a manual serial range

`calculation` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Trim the input and split at a double colon. Interpret the end as an integer and parse the starting suffix using the width of the end text. Preserve the preceding prefix and zero-pad each generated integer to that width. Join the inclusive sequence with newlines. Missing parts or failed integer parsing leave the input alone.

**Conditions**

- A range and two parseable parts are required.

**Edge cases**

- An end number exactly one below the start number produces an empty list, which replaces the manual serial text with nothing. An end number lower than that asks for a negative array length, which raises an unhandled script error.
- Only the first two parts around the separator are used, and integer parsing ignores trailing non-digit characters, while the padding width is the full length of the end text.
- When the end text is longer than the start text, no prefix is kept and the whole start text is parsed as the first number.

**Formula**

Sequence length = `end_int` − `start_int` + one.

**Evidence** [serial_no_batch_selector.js L312–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L312-L324) `<module>`; [utils.js L1498–1531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1498-L1531) `<module>`

---

<a id="e-stk-serial-289"></a>

### E-STK-SERIAL-289 · Create from manual serial text

`integration` · trigger `client` · applies to Serial and Batch Bundle · confidence high

When the dialog is submitted with no grid rows but with manual serial text, the browser asks the server to create the serials for the item from that text. The server requires Item selection, splits the text, creates the Serial No records that do not exist yet (which needs the right to create bundles) and returns one unit row per value. The browser then clears the grid, loads the returned rows and submits the dialog again, which only then checks the warehouse.

**Conditions**

- Automatic creation needs no entries and populated `upload_serial_nos`. Reload requires a truthy response.

**Refused when**

- If creation is invoked without text require serial numbers.

**Edge cases**

- The serial records are created before the warehouse and quantity checks run, so they remain even when the second submission is refused or cancelled.
- An empty returned list still counts as a response; because the grid stays empty and the text stays filled, the code has no guard against submitting and requesting again without end.

**Open questions**

- Whether serial text made only of blank space or commas reaches the handler as a filled value depends on the form framework.

**Evidence** [serial_no_batch_selector.js L326–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L326-L347) `<module>`; [serial_no_batch_selector.js L662–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L662-L670) `<module>`; [serial_and_batch_bundle.py L2559–2589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2559-L2589) `get_serial_batch_from_data`; [serial_and_batch_bundle.py L2597–2606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2597-L2606) `make_serial_nos`; [serial_no_batch_selector.js L672–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L672-L678) `<module>`

---

<a id="e-stk-serial-290"></a>

### E-STK-SERIAL-290 · Choose CSV layout and load results

`integration` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Download the template with a serial column alone, batch and quantity for batch-only stock, or serial then batch then quantity for joint tracking. Warn when the popup is blocked. On attachment call `upload_csv_file` with item and file path. Append returned serial rows in preference to batches and leave data unchanged without results.

**Conditions**

- Batch and serial flags select the header. The first nonempty result set wins.

**Evidence** [serial_no_batch_selector.js L349–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L349-L384) `<module>`

---

<a id="e-stk-serial-291"></a>

### E-STK-SERIAL-291 · Refetch after changing selector demand

`integration` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Offer FIFO, LIFO and Expiry. Skip automatic requests while initial rows are protected and quantity, effective warehouse and order all match their initial values. Otherwise drop protection and for truthy quantity send item, tracking flags, demand, selected or initial order, posting date and time and `scio_detail`. Use rejected warehouse for rejects or ordinary then source otherwise. Replace the grid and refresh for a truthy response.

**Conditions**

- Quantity, ordering or warehouse changes can trigger selection. No fetch occurs with falsy qty.

**Evidence** [serial_no_batch_selector.js L386–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L386-L413) `<module>`; [serial_no_batch_selector.js L535–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L535-L580) `<module>`

---

<a id="e-stk-serial-292"></a>

### E-STK-SERIAL-292 · Resolve batch choices and available quantity

`defaulting` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Show serial and batch links according to tracking and quantity only for batch-only items. Preselect the item for new batches. Search by item, source then target then ordinary warehouse, posting date and time. Treat nonreturn purchase receipts and invoices or Stock Entry without source as inward. Include expired batches for reconciliation and Stock Entry Material Receipt, Material Transfer or Material Issue. On Outward batch change with falsy row quantity request availability at the same location and posting time and fill only a truthy result.

**Conditions**

- The batch link requires tracking. Automatic fill requires Outward and no current quantity.

**Edge cases**

- For an item tracked by both serial and batch, choosing a batch on an Outward row still fetches and stores the whole batch balance as the row quantity although the grid shows no quantity column; that stored value then counts in the quantity total checked at submission.

**Evidence** [serial_no_batch_selector.js L415–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L415-L433) `<module>`; [serial_no_batch_selector.js L435–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L435-L525) `<module>`; [serial_no_batch_selector.js L527–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L527-L533) `<module>`; [serial_no_batch_selector.js L684–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L684-L684) `<module>`

---

<a id="e-stk-serial-293"></a>

### E-STK-SERIAL-293 · Limit batch link results to selectable stock

`permission` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Require select permission on the item, and on the warehouse when one is specified. Otherwise return empty without visible warehouses or restrict to visible ones when access is partial. Query direct and bundled live stock separately in pages of 300 by item and enabled batch, matching search fields or name and allowed warehouses. Unless including expired stock require absent expiry or expiry at least posting day or today. Apply an inclusive posting cutoff only for noninward requests with both date and time. Merge nonzero batch and warehouse groups by batch in encounter order and keep positive totals. An inward search then appends other enabled batches of the item without any expiry or warehouse condition, so expired batches can appear; when earlier matches exist, the condition excluding them replaces the text filter on the name.

**Conditions**

- Only permitted locations and enabled batches participate. `is_inward` skips timestamp limiting and enables extra batch lookup.

**Refused when**

- Deny inaccessible items.
- Deny inaccessible specified warehouses.

**Formula**

Combined units per batch = sum of direct `actual_qty` and bundled qty across selected warehouse groups.

**Evidence** [serial_no_batch_selector.js L489–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L489-L500) `<module>`; [queries.py L548–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L548-L609) `get_batch_no`; [queries.py L612–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L612-L668) `get_batches_from_stock_ledger_entries`; [queries.py L671–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L671-L732) `get_batches_from_serial_and_batch_bundle`

**Tests cited** `TestBatchPickerPermissions.test_get_batch_no_returns_only_allowed_warehouses`, `TestBatchPickerPermissions.test_batch_pickers_check_item_permission`

---

<a id="e-stk-serial-294"></a>

### E-STK-SERIAL-294 · Validate scanned serials

`validation` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Scanning exits manual mode. With either scan field populated check or create the identifier through the server using item and direction. On success prefer a serial scan, reject an exact duplicate and append it, first retrieving the master batch when batch tracked. Clear the serial scan and refresh.

**Conditions**

- A populated scan triggers the server. Serial handling takes precedence over batch.

**Refused when**

- Reject a scanned serial already in the grid and identify it.

**Evidence** [serial_no_batch_selector.js L582–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L582-L639) `<module>`

---

<a id="e-stk-serial-295"></a>

### E-STK-SERIAL-295 · Accumulate repeated batch scans

`calculation` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Without a serial scan, find the first existing row for the scanned batch. Increment its quantity by one or append a new unit row when absent. Clear the scan and refresh the grid.

**Conditions**

- `scan_batch_no` is populated and the serial branch was not taken.

**Edge cases**

- A matching row that has no quantity yet is incremented from a missing value, which in the browser does not give a number.

**Formula**

New quantity = previous qty + one, starting at one for a new row.

**Evidence** [serial_no_batch_selector.js L640–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L640-L660) `<module>`; [serial_no_batch_selector.js L603–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L603-L606) `<module>`

---

<a id="e-stk-serial-296"></a>

### E-STK-SERIAL-296 · Validate selector submission

`validation` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Defer manual input for creation first. Otherwise require a nonempty allocation list and selected warehouse. On rejected stock compare the item's rejected and ordinary warehouses and refuse equality.

**Conditions**

- After the manual input branch the dialog requires entries and warehouse. The equality test requires `is_rejected`.

**Refused when**

- If no rows remain ask for at least one tracked identifier.
- If no warehouse is selected require one.
- If rejection uses the accepted warehouse require separate locations.

**Evidence** [serial_no_batch_selector.js L662–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L662-L682) `<module>`

---

<a id="e-stk-serial-297"></a>

### E-STK-SERIAL-297 · Confirm quantity differences and save

`calculation` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Sum floating grid quantities substituting one for each falsy value. Compare the sum and original demand at six decimal places. On mismatch warn that item quantity will change and proceed only on confirmation. Otherwise proceed immediately. Send entries, item row, parent and warehouse to `add_serial_batch_ledgers`, run the optional callback, save the parent and hide the dialog in sequence.

**Conditions**

- A discrepancy at six places requires confirmation. The callback runs only when supplied.

**Steps**

1. Confirm any difference before writing.
2. Request the bundle, notify the caller, save the form and close.

**Formula**

Dialog total = sum of each floating qty or one.

**Evidence** [serial_no_batch_selector.js L684–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L684-L723) `<module>`

---

<a id="e-stk-serial-298"></a>

### E-STK-SERIAL-298 · Open a full bundle form

`integration` · trigger `client` · applies to Serial and Batch Bundle · confidence high

Open the ordinary allocation link when present. Otherwise create a local form with item, resolved warehouse, tracking flags, direction, company and parent type. Route to the bundle and hide the selector.

**Conditions**

- Only the ordinary `serial_and_batch_bundle` is checked for this shortcut.

**Evidence** [serial_no_batch_selector.js L725–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L725-L742) `<module>`

---

<a id="e-stk-serial-299"></a>

### E-STK-SERIAL-299 · Load original allocation rows

`state` · trigger `client` · applies to Serial and Batch Bundle · confidence high

For an existing bundle or a linked return request allocation ledgers with item, bundle, saved parent number only for an existing form and child row only on return. Append returned rows using absolute quantity and `child_row` as name when populated. Refresh and disable manual mode if entries exist.

**Conditions**

- A bundle or both `is_return` and `return_against` are needed for initial loading. Only a populated grid disables manual mode.

**Evidence** [serial_no_batch_selector.js L763–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/serial_no_batch_selector.js#L763-L794) `<module>`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-300"></a>

### E-STK-SERIAL-300 · Require a ledger allocation after processing

`validation` · trigger `on_submit` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip the final check for a cancelled ledger. For other rows synchronize stored tracking flags to the cached Item. Require an existing stock item without variants. Require a bundle for either tracking mode and forbid it without both modes. Direct identifiers alone do not satisfy the linked bundle check.

**Conditions**

- The ledger is not cancelled and reaches final validation.

**Refused when**

- A missing item is reported as unavailable.
- An item template with variants cannot hold stock.
- A nonstock item must be changed to a stock item.
- A tracked item without a bundle is reported as missing tracking data.
- An untracked item with a bundle is told tracking is prohibited.

**Edge cases**

- Tracking fields are accessed before the explicit missing item guard.
- Adjustment ledger rows without a bundle leave the submit handler before this check.

**Evidence** [serial_batch_bundle.py L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L116-L124) `SerialBatchBundle.process_serial_no`; [serial_batch_bundle.py L445–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L445-L463) `SerialBatchBundle.process_batch_no`; [stock_ledger_entry.py L328–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L328-L366) `StockLedgerEntry.validate_serial_batch_no_bundle`; [stock_ledger_entry.py L305–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L305-L307) `StockLedgerEntry.on_submit`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`, `TestSerialandBatchBundle.test_auto_create_serial_and_batch_bundle_for_outward_for_batch_item`

---

<a id="e-stk-serial-301"></a>

### E-STK-SERIAL-301 · Find a fallback warehouse price

`defaulting` · trigger `called-by:SerialNoValuation.__init__, get_serialized_values, batch valuation fallback` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For the nonrejected zero-rate fallback query the last noncancelled nonnegative valuation rate for item and warehouse, excluding this voucher type and number when named. Order by descending posting then creation. Accept through the posting time, with strictly earlier creation on ties when known. Use a found zero too. Otherwise try truthy item `valuation_rate`, then `standard_rate`, then buying price per stock unit in company currency. Without a rate and without the refusal conditions the function falls through.

**Conditions**

- Fallback requires a falsy warehouse rate, a named nonrejected detail and no row zero-rate allowance. Final refusal needs perpetual inventory, `raise_error_if_no_rate` and no `allow_zero_rate`.

**Settings**

- Company `enable_perpetual_inventory` activates the missing-price check.

**Refused when**

- If no rate is available under those conditions, require a valuation for accounting and suggest a receipt, item price or an explicit zero valuation allowance.

**Edge cases**

- The serial valuation step that calls this is not reached by any application caller, because none passes `wh_data` ([E-STK-SERIAL-088](/kb/rules/e-stk-serial-1/#e-stk-serial-088)). The legacy serial path calls the same fallback when the warehouse rate is none (not merely zero) and the row has a detail that does not allow a zero rate.

**Evidence** [serial_batch_bundle.py L870–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L870-L875) `SerialNoValuation.calculate_valuation_rate`; [stock_ledger.py L2621–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2621-L2634) `update_entries_after.get_fallback_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`; [stock_ledger.py L3050–3064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3050-L3064) `get_valuation_rate`; [stock_ledger.py L3115–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3115-L3190) `get_valuation_rate`; [__init__.py L79–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L79-L91) `is_perpetual_inventory_enabled`; [stock_ledger.py L1793–1796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1793-L1796) `update_entries_after.get_serialized_values`; [serial_batch_bundle.py L855–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L855-L857) `SerialNoValuation.calculate_valuation_rate`

---

<a id="e-stk-serial-302"></a>

### E-STK-SERIAL-302 · Normalize the fallback buying price

`calculation` · trigger `called-by:get_valuation_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use one matching buying Item Price for item and currency or zero without one. Use a unit factor for missing item or matching units. Otherwise first take a conversion for the item or variant template with the same stock unit, ordered by `has_variants` ascending. If absent try a positive direct unit conversion, reciprocal of a positive reverse conversion, then two positive same-category conversions with a common source then common target, ordered by their record names. Round inverse and paired results at conversion value precision. A falsy final factor defaults to one.

**Conditions**

- Only the buying price fallback converts units. Item-level conversion takes precedence over shared conversion data.

**Edge cases**

- The buying Item Price is chosen by item, buying flag and currency only, with no validity date, supplier or price list condition and no ordering, so with several prices the one used is not determined.

**Formula**

Stock unit price = `price_list_rate` / `conversion_factor`. For a shared source divide its stock-unit factor by its price-unit factor. For a shared target divide the price-unit factor by the stock-unit factor.

**Evidence** [serial_batch_bundle.py L870–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L870-L875) `SerialNoValuation.calculate_valuation_rate`; [stock_ledger.py L2621–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2621-L2634) `update_entries_after.get_fallback_rate`; [stock_ledger.py L3144–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3144-L3152) `get_valuation_rate`; [stock_ledger.py L3193–3206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3193-L3206) `get_buying_price_per_stock_uom`; [get_item_details.py L1883–1911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1911) `get_conversion_factor`; [get_item_details.py L1915–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1915-L1915) `get_conversion_factor`; [item.py L1772–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1839) `get_uom_conv_factor`

---

<a id="e-stk-serial-303"></a>

### E-STK-SERIAL-303 · Reverse voucher stock movements

`posting` · trigger `on_cancel` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use the first input's cancellation flag for the group. On cancellation validate and mark the original voucher before negating each quantity. If the new sign's rate is missing, use the latest created row matching item and voucher type, number and detail, clearing the opposite rate. Skip zero movement except Stock Reconciliation. The controller adjusts batch totals after making the ledger entries.

**Conditions**

- A nonempty posting group is marked cancelled. Negative reversal requires `outgoing_rate`, positive reversal requires `incoming_rate`. Only a falsy applicable rate triggers recovery.

**Steps**

1. Validate cancellation and mark the voucher's stock rows.
2. Invert quantity and recover a missing applicable rate.
3. Process eligible reverse movements before adjusting batch balances.

**Refused when**

- After the ledger entries, the voucher is refused when applying its batch quantities would leave a batch total below zero, except for a landed cost voucher submission; the user is told the batch and quantity and advised to recalculate or add a receipt.

**Formula**

Reversal `actual_qty` = negative original quantity. Recovered rate = absolute `stock_value_difference` / absolute `actual_qty` of the latest match, zero if absent or zero quantity.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Stock restored for a reversed issue | Stock removed for a reversed receipt | Opposite signed units with incoming or outgoing rate recovery. No currency conversion occurs in this reversal step. | Cancellation negates the original quantity and marks the original voucher movements cancelled. |

**Evidence** [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [serial_batch_bundle.py L1777–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1777-L1790) `update_batch_qty`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L275–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L312) `make_sl_entries`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [serial_batch_bundle.py L1801–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1801-L1808) `throw_negative_batch_validation`

**Tests cited** `TestSerialandBatchBundle.test_cancel_marks_bundle_entries_cancelled_by_parent`, `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`, `TestSerialandBatchBundle.test_cancelling_backdated_inward_cannot_make_future_batch_stock_negative`

---

<a id="e-stk-serial-304"></a>

### E-STK-SERIAL-304 · Route warehouse revaluation through the bundle

`integration` · trigger `called-by:update_entries_after.process_sle` · applies to Serial and Batch Bundle · confidence high

Standard Cost takes priority. Otherwise bundle valuation requires a link and enabled serial pricing for serialized items. Skip unresolved links. Negative reconciliation, asset capitalization and ordinary nonreturn issues rebuild pricing from allocation records. Other movements refresh and save bundle pricing and totals using prior warehouse data and the negative-stock choice. Adopt the last populated child queue by descending index when present.

**Conditions**

- A linked existing bundle qualifies outside Standard Cost unless serialized item pricing is disabled. Negative quantity and either listed type or nonreturn status select rebuilding.

**Settings**

- Item `use_serial_no_wise_valuation` off sends serialized stock to item-level valuation.

**Evidence** [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [stock_ledger.py L906–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L909) `update_entries_after.set_item_settings`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [stock_ledger.py L1604–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1604-L1612) `update_entries_after.process_sle`; [stock_ledger.py L1987–1988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1987-L1988) `update_entries_after.has_bundle_valuation`; [stock_ledger.py L1797–1821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1797-L1821) `update_entries_after.calculate_valuation_for_serial_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_serial_no_wise_valuation_uses_serial_rate_when_enabled`, `TestSerialandBatchBundle.test_serial_no_wise_valuation_uses_item_valuation_method_when_disabled`, `TestSerialandBatchBundle.test_outward_bundle_rate_not_set_when_serial_no_wise_valuation_disabled`, `TestSerialandBatchBundle.test_purchase_return_uses_item_valuation_method_when_disabled`, `TestSerialandBatchBundle.test_purchase_return_uses_serial_rate_when_enabled`, `TestSerialandBatchBundle.test_repost_values_outward_entries_at_moving_average_when_disabled`

---

<a id="e-stk-serial-305"></a>

### E-STK-SERIAL-305 · Rebuild allocation amounts on ledger replay

`calculation` · trigger `called-by:update_entries_after.update_serial_batch_no_valuation` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

With no allocation data return zero totals and rate in memory. Otherwise choose serial valuation if any serial is populated, batch valuation with previous warehouse data otherwise. For serials take absolute resolved rate or zero. For batches use the queue or absolute average as in [E-STK-SERIAL-153](/kb/rules/e-stk-serial-2/#e-stk-serial-153). Accumulate signed amounts and quantities even when skipping a child write because rates match at currency precision and the queue is empty. Persist changed rates and amounts and populated queues and store totals without modifying timestamps. Remove temporary serial and batch maps from the ledger.

**Conditions**

- The negative movement follows the rebuild branch. Nonempty allocations are required for persistence. Matching rounded rates skip writes only without a queue.

**Formula**

`total_amount` = sum of qty × `incoming_rate`. `avg_rate` = `total_amount` / `total_qty` for nonzero summed quantity, else zero.

**Evidence** [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`; [stock_ledger.py L1846–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1846-L1925) `update_entries_after.update_serial_batch_no_valuation`; [stock_ledger.py L3750–3784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3750-L3784) `get_incoming_rate_for_serial_and_batch`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`, `TestSerialandBatchBundle.test_inward_outward_batch_valuation`, `TestSerialandBatchBundle.test_lifo_issue_from_non_batchwise_batch`

---

<a id="e-stk-serial-306"></a>

### E-STK-SERIAL-306 · Value an incoming transfer from its paired issue

`calculation` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Serial and Batch Bundle · confidence high

For positive `recalculate_rate` movements use this branch for Stock Entry or for Delivery Note and Sales Invoice whose linked item and target warehouse match the ledger. Look up a live negative ledger for this voucher type, number, detail and item. Without a value retain the bundle amount. Otherwise replace it with the magnitude of the issue value plus detail additional cost for Stock Entry only and derive incoming rate.

**Conditions**

- A qualifying positive transfer with `recalculate_rate` and a nonnull outward value is required for replacement.

**Formula**

`incoming_rate` = adjusted outward value / `actual_qty`.

**Evidence** [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`; [stock_ledger.py L1823–1829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1823-L1829) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L1990–2003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1990-L2003) `update_entries_after.is_inward_transfer_leg`; [stock_ledger.py L2082–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2082-L2103) `update_entries_after.get_outward_leg_value`

**Tests cited** `TestSerialandBatchBundle.test_transfer_saves_entry_rates_with_one_update_per_rate`

---

<a id="e-stk-serial-307"></a>

### E-STK-SERIAL-307 · Balance manufacturing and repack output values

`calculation` · trigger `called-by:update_entries_after.get_produced_row_rate` · applies to Serial and Batch Bundle, Stock Entry, Stock Ledger Entry · confidence high

Positive Manufacture or Repack Stock Entry takes precedence over the transfer amount. Order destination-only outputs by descending amount then ascending index. The first finished item disallowing zero absorbs the residual. Keep the ledger rate when this output or the absorber is absent, any output has manual basic pricing or the absorber lacks live consumption. Other outputs use row amount per movement unit. Rewrite differing child rates and signed values, recompute bundle totals and apply the resulting rate to ledger quantity.

**Conditions**

- Positive Stock Entry with Manufacture or Repack purpose. Residual pricing requires automatic output rates and at least one uncancelled negative movement for the voucher.

**Formula**

Residual rate = maximum of zero and (negative sum of consumed `stock_value_difference` + `total_additional_costs` + all output `landed_cost_voucher_amount` values − other output amounts), divided by `actual_qty`.

**Evidence** [serial_and_batch_bundle.py L4539–4556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4539-L4556) `save_entry_rates`; [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`; [stock_ledger.py L1830–1833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1830-L1833) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L2019–2080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2019-L2080) `update_entries_after.is_produced_row`; [stock_ledger.py L3801–3802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3801-L3802) `is_manufacture_or_repack_entry`

**Tests cited** `TestBatch.test_batch_split`

---

<a id="e-stk-serial-308"></a>

### E-STK-SERIAL-308 · Post bundle value and immutable movement quantity

`posting` · trigger `called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle` · applies to Serial and Batch Bundle, Stock Ledger Entry · confidence high

Add the selected movement amount to warehouse stock value and zero magnitudes strictly below ten to the negative seventh. Add ledger `actual_qty` at float precision regardless of recomputed bundle quantity. If resulting rounded quantity is nonzero divide float-precision value by float-precision quantity for the warehouse rate. Round stock value at currency precision, forcing zero for zero rounded stock. Clear incoming rate on negative movements. Update rates, balance, value difference, queue and modification time only for a still-live ledger row.

**Conditions**

- Bundle valuation is selected. A zero rounded adjustment difference on `is_adjustment_entry` is replaced by the currency-rounded gap between stock value and accumulated ledger differences.

**Steps**

1. Update value using the priced amount and quantity using the frozen movement.
2. Recompute the warehouse rate when possible and apply currency precision.
3. Derive the difference and write only to an uncancelled ledger.

**Settings**

- The `float_precision` default falls back to two for ledger replay. Currency precision follows the `stock_value` field and its company currency.

**Porting notes**

- The guarded partial update avoids restoring stale cancellation fields.

**Formula**

Ordinary `stock_value_difference` = new currency-rounded `stock_value` − prior stock value. Replayed quantity = old quantity + rounded `actual_qty`.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Warehouse stock for a positive value change | Warehouse stock for a negative value change | Change in stock value in company currency after currency rounding and zero-balance adjustment. | Cancellation uses E-STK-SERIAL-303. Revaluation writes only to noncancelled records. |

**Evidence** [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`; [stock_ledger.py L1835–1844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1835-L1844) `update_entries_after.calculate_valuation_for_serial_batch_bundle`; [stock_ledger.py L937–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L937-L941) `update_entries_after.set_precision`; [stock_ledger.py L1664–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1664-L1704) `update_entries_after.process_sle`; [stock_ledger.py L1731–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1731-L1749) `update_entries_after.update_sle_valuation_fields`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`; [stock_ledger_entry.json L216–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L216-L229) `<module>`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`, `TestSerialandBatchBundle.test_inward_outward_batch_valuation`, `TestSerialandBatchBundle.test_amended_material_receipt_rate_after_batch_selection`, `TestSerialandBatchBundleLogic.test_batchwise_valuation_for_same_posting_datetime_entries`

---

<a id="e-stk-serial-309"></a>

### E-STK-SERIAL-309 · Coerce server quantities and choose precision

`calculation` · trigger `called-by:flt` · applies to Serial and Batch Bundle · confidence high

Floating conversion strips commas from strings and treats null or failed conversion as zero except invalid rounding configuration. Integer conversion tries integer first, then truncates a floating conversion, falling back to zero unless another default is supplied. Round only for nonnull precision. Field precision uses an explicit field value first, currency precision then currency format for currency fields and the system floating default or three otherwise.

**Conditions**

- An explicit rounding method wins over system choice. Without either use legacy banker's rounding.

**Settings**

- System Settings `rounding_method` selects legacy banker, banker or commercial handling. `float_precision` controls ordinary float fields.

**Refused when**

- An unrecognized rounding method raises a configuration error identifying the method.

**Formula**

Rounded amount = selected rounding operation on the converted number at integer precision.

**Evidence** [serial_and_batch_bundle.py L1442–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1442-L1461) `SerialandBatchBundle.validate_quantity`; [serial_and_batch_bundle.py L3987–3992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3987-L3992) `get_qty_based_available_batches`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1166–1191](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1191) `cint`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [stock_ledger_entry.json L154–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.json#L154-L164) `<module>`

**Tests cited** `TestSerialandBatchBundleLogic.test_get_qty_based_available_batches_leaves_no_float_remainder`, `TestSerialandBatchBundleLogic.test_update_available_batches_nets_reservations_without_float_noise`

---

<a id="e-stk-serial-310"></a>

### E-STK-SERIAL-310 · Round server quantities under banker modes

`calculation` · trigger `called-by:rounded` · applies to Serial and Batch Bundle · confidence high

Legacy mode scales the signed input, rounds it to eight places, then takes the nearest integer. Exact halves use the even integer at zero precision and the upper integer otherwise. Modern mode rounds the scaled magnitude to 12 places, returning zero for zero. For epsilon below half and a fractional part strictly within epsilon of half, choose the even integer, otherwise round to nearest integer with even ties. Restore sign for modern mode and undo scaling for both.

**Conditions**

- Use the selected banker mode when a precision is specified.

**Formula**

Scale = 10 to the precision power. Modern epsilon = two raised to (base-two logarithm of scaled rounded magnitude minus 52.0).

**Evidence** [serial_and_batch_bundle.py L1442–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1442-L1461) `SerialandBatchBundle.validate_quantity`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-stk-serial-311"></a>

### E-STK-SERIAL-311 · Commercial rounding for layer matching

`calculation` · trigger `called-by:round_rate` · applies to Serial and Batch Bundle · confidence high

Queue layer matching uses commercial rounding at nine places. Return zero for zero. For finite values with floating spacing at least a quarter of the rounding step convert the binary number exactly to decimal and quantize half up. Otherwise add one floating spacing in the direction of the sign before nearest rounding at the requested places.

**Conditions**

- Commercial rounding applies to comparison rates. The exact decimal branch requires finite input and sufficiently large spacing.

**Formula**

Rounding step = 10.0 to the negative precision power.

**Evidence** [serial_and_batch_bundle.py L558–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L558-L564) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [valuation.py L269–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L271) `round_rate`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

**Tests cited** `TestSerialandBatchBundle.test_lifo_purchase_return_from_non_batchwise_batch`

---

<a id="e-stk-serial-312"></a>

### E-STK-SERIAL-312 · Protect a posted bundle from draft reuse

`validation` · trigger `validate` · applies to Serial and Batch Bundle, all transactions · confidence high

On draft voucher validation inspect items, `packed_items` and `supplied_items` separately. Collect both populated ordinary and rejected bundle links per table. Stop at the first submitted ledger using any collected name. The test concerns prior ledger use and is separate from preventing a different draft from taking ownership.

**Conditions**

- Voucher docstatus is zero, a table has links and a submitted ledger references one of them.

**Refused when**

- If a submitted ledger already uses a collected allocation, identify the bundle and the voucher that used it and refuse reuse.

**Edge cases**

- The ledger query tests only that the ledger row has submitted status, so a row flagged cancelled still blocks reuse.

**Evidence** [serial_and_batch_bundle.py L1172–1181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1172-L1181) `SerialandBatchBundle.validate_not_linked_to_another_draft`; [stock_controller.py L141–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L146) `StockController.validate`; [stock_controller.py L269–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L269-L300) `StockController.validate_duplicate_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_duplicate_serial_and_batch_bundle`

---

<a id="e-stk-serial-313"></a>

### E-STK-SERIAL-313 · Check both accepted and rejected companies

`validation` · trigger `validate` · applies to Serial and Batch Bundle, all transactions · confidence high

For each item row read the company of every populated ordinary and rejected bundle, caching the result per name. Ignore unresolved bundles in this comparison. A resolved bundle must belong to the voucher company.

**Conditions**

- A populated link resolves to a bundle and the companies differ.

**Refused when**

- On a mismatch show the row, both companies and the bundle.

**Evidence** [serial_and_batch_bundle.py L1120–1134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1120-L1134) `SerialandBatchBundle.set_serial_and_batch_values`; [stock_controller.py L141–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L152) `StockController.validate`; [stock_controller.py L165–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L165-L191) `StockController.validate_warehouse_of_sabb`

**Tests cited** `TestSerialandBatchBundle.test_serial_and_batch_bundle_company`

---

<a id="e-stk-serial-314"></a>

### E-STK-SERIAL-314 · Verify ordinary outward voucher location

`validation` · trigger `validate` · applies to Serial and Batch Bundle, all transactions · confidence high

Skip missing and nonoutward ordinary bundles and internal transfers. Internal means an internal customer on Sales Invoice, Delivery Note or Sales Order or internal supplier on Purchase Invoice, Purchase Receipt or Purchase Order, with `represents_company` equal to company. Compare ordinary warehouse or fallback `s_warehouse` with the bundle. Except on reconciliation, a serialized link changed from the first pre-save item with the same index also triggers the serial location test.

**Conditions**

- A noninternal transfer has a resolved Outward bundle. Serial checking additionally needs an earlier matching row, changed link, serial tracking and a nonreconciliation voucher.

**Refused when**

- When row and bundle warehouses differ identify the row, warehouses and bundle.
- If a changed link selects serials elsewhere, report the unavailable serials.

**Evidence** [serial_and_batch_bundle.py L169–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L169-L186) `SerialandBatchBundle.validate_serial_no_status`; [stock_controller.py L192–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L192-L214) `StockController.validate_warehouse_of_sabb`; [accounts_controller.py L3435–3448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3448) `AccountsController.is_internal_transfer`

---

<a id="e-stk-serial-315"></a>

### E-STK-SERIAL-315 · Check direct serial and batch combinations

`validation` · trigger `validate` · applies to Serial No, all transactions · confidence high

For items and packed rows whose parent detail and parent item match a current item, parse populated serial text when the batch is also supplied. Query those serials and compare stored batches only for masters with a warehouse. The cleanup routine normalizes populated serial text on item and packed tables to newline form.

**Conditions**

- Both direct fields must be populated for comparison. Only a populated master warehouse triggers a mismatch.

**Refused when**

- If stored and requested batches differ, report the voucher row, serial and requested batch.

**Edge cases**

- A typed serial that has no Serial No record, or whose record has no warehouse, passes the batch comparison.

**Evidence** [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_no.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L181-L186) `clean_serial_no_string`; [stock_controller.py L405–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L405-L428) `StockController.validate_serialized_batch`; [stock_controller.py L631–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L631-L638) `StockController.get_current_packed_rows`; [stock_controller.py L494–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L494-L505) `StockController.clean_serial_nos`

---

<a id="e-stk-serial-316"></a>

### E-STK-SERIAL-316 · Guard directly selected batches at posting

`validation` · trigger `validate` · applies to Batch, all transactions · confidence high

Skip consolidated processing and Sales Invoice or Purchase Invoice without `update_stock`. For positive quantity items and current packed rows with direct batches, a posting date and status below cancellation, check disabled first then expiry strictly earlier than posting. Stock Entry Material Issue and Material Transfer suppress only expiry. Packed rows are current when their parent detail and parent item match a current item.

**Conditions**

- No `is_consolidated` flag, stock-updating invoice or noninvoice, positive qty, populated batch and posting day, docstatus below two. Expiry requires a date and nonexempt purpose.

**Refused when**

- Refuse a disabled batch and identify row and lot.
- Refuse an expired batch and identify row and lot.

**Evidence** [batch.py L238–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L238-L245) `Batch.set_expiry_date`; [stock_controller.py L405–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L405-L414) `StockController.validate_serialized_batch`; [stock_controller.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L430-L445) `StockController.validate_serialized_batch`; [stock_controller.py L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L447-L454) `StockController.is_batch_check_needed`; [stock_controller.py L456–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L456-L468) `StockController.validate_batch_is_usable`; [stock_controller.py L631–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L631-L638) `StockController.get_current_packed_rows`

**Tests cited** `TestBatch.test_expired_batch_of_serial_item_can_be_transferred`, `TestBatch.test_invoice_of_delivery_note_with_batch_expired_after_delivery_is_submitted`, `TestBatch.test_disabled_batch_cannot_be_issued`, `TestBatch.test_expired_packed_item_batch_cannot_be_delivered`

---

<a id="e-stk-serial-317"></a>

### E-STK-SERIAL-317 · Guard bundled issues at posting

`validation` · trigger `validate` · applies to Serial and Batch Bundle, all transactions · confidence high

Skip consolidated processing, nonstock-updating sales and purchase invoices, returns, missing posting date and cancelled vouchers. Map ordinary bundle links on positive quantity rows to indices, defaulting to items plus packed rows. Join Outward bundles to children and Batch. Block disabled batches and lots expiring strictly before posting. For Stock Entry Material Issue and Material Transfer check only disabled status.

**Conditions**

- A positive row links an Outward bundle on an eligible nonreturn voucher. `check_expiry` controls date checks.

**Refused when**

- If the lot is disabled, reject that row and name the batch.
- If expiry is checked and precedes posting, reject the row for expiration.

**Evidence** [serial_and_batch_bundle.py L1692–1708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1692-L1708) `SerialandBatchBundle.validate_serial_and_batch_no`; [stock_controller.py L405–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L405-L414) `StockController.validate_serialized_batch`; [stock_controller.py L444–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L444-L454) `<module>`; [stock_controller.py L456–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L456-L468) `StockController.validate_batch_is_usable`; [stock_controller.py L470–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L470-L492) `StockController.validate_outward_bundle_batches`; [stock_controller.py L3752–3777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3752-L3777) `get_unusable_outward_bundle_batches`

**Tests cited** `TestBatch.test_expired_batch_of_serial_item_can_be_transferred`, `TestBatch.test_expired_batch_in_bundle_cannot_be_delivered`, `TestBatch.test_disabled_batch_cannot_be_delivered`, `TestBatch.test_invoice_of_delivery_note_with_batch_expired_after_delivery_is_submitted`, `TestBatch.test_resized_material_issue_keeps_serials_of_an_expired_batch`, `TestBatch.test_disabled_batch_cannot_be_issued`

---

<a id="e-stk-serial-318"></a>

### E-STK-SERIAL-318 · Bind voucher quantity roles

`integration` · trigger `called-by:StockController.set_serial_and_batch_bundle` · applies to Serial and Batch Bundle, all transactions · confidence high

For each row in the requested table, defaulting to items, synchronize each populated allocation independently. The ordinary link supplies qty, the current link `current_qty` and the rejected link `rejected_qty` for the subsequent quantity field resolver. The caller's `ignore_validate` argument does not skip these calls.

**Conditions**

- Each of the three links independently triggers the operation if present.

**Evidence** [serial_and_batch_bundle.py L1120–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1120-L1135) `SerialandBatchBundle.set_serial_and_batch_values`; [serial_and_batch_bundle.py L1160–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1160-L1170) `SerialandBatchBundle.set_serial_and_batch_values`; [stock_controller.py L1401–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1401-L1416) `StockController.set_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_voucher_detail_no`

---

<a id="e-stk-serial-319"></a>

### E-STK-SERIAL-319 · Validate tracking series before ordinary numbering

`naming` · trigger `autoname` · applies to Batch, Serial No, Serial and Batch Bundle · confidence high

For ordinary automatic naming with a series key other than the special hash key, the framework appends a dot and five hash placeholders when no hash exists. It requires a dot, allows Unicode word characters, hyphen, space, slash, dot, hash and braces and requires a dot immediately before a hash somewhere in a numbered series. Split valid patterns on dots for expansion. No template expression evaluation occurs in this validation.

**Conditions**

- The ordinary naming helper receives a series pattern with validation enabled.

**Refused when**

- A missing dot causes a series syntax error.
- Any unsupported character causes an invalid-character error.
- A numbered pattern without a dot before a numeric placeholder is rejected with guidance to separate the counter.

**Evidence** [batch.py L138–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L138-L144) `Batch.autoname`; [batch.py L256–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L256-L265) `Batch.get_name_from_naming_series`; [serial_no.py L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L147-L151) `get_new_serial_number`; [serial_and_batch_bundle.py L111–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L111-L115) `SerialandBatchBundle.autoname`; [naming.py L24–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L24-L24) `<module>`; [naming.py L51–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L51-L56) `NamingSeries.__init__`; [naming.py L58–86](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L58-L86) `NamingSeries.validate`; [naming.py L290–294](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L290-L294) `make_autoname`

**Tests cited** `TestBatch.test_batch_name_with_naming_series`, `TestBatch.test_naming_series_prefix_is_not_rendered_as_jinja`, `TestSerialandBatchBundle.test_naming_for_sabb`

---

<a id="e-stk-serial-320"></a>

### E-STK-SERIAL-320 · Expand tracking name components

`naming` · trigger `autoname` · applies to Batch, Serial No · confidence medium

Concatenate nonempty dot components. Only the first starting with a hash generates a counter, using the accumulated prefix and full component length as digit width. Otherwise try a registered component parser, then current date parts YY, YYYY, MM, DD, JJJ for day of year, WW for week, or timestamp. ISO weeks at least 52 in January become 00 and at most one in December become 53. With document context read braced fields or existing plain fields, otherwise append literal text. Preserve strings, render integral floats without a decimal suffix, strip converted numeric and date or time values and omit unsupported values.

**Conditions**

- The parser has a document for batch or contextual serial numbering. Hook resolution precedes date and field expansion.

**Open questions**

- What site-specific naming variable parsers are installed beyond the pinned application?

**Evidence** [batch.py L256–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L256-L265) `Batch.get_name_from_naming_series`; [serial_no.py L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L147-L151) `get_new_serial_number`; [serial_batch_bundle.py L1697–1707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1697-L1707) `SerialBatchCreation.get_auto_created_serial_nos`; [naming.py L29–37](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L29-L37) `<module>`; [naming.py L327–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L327-L390) `parse_naming_series`; [naming.py L393–395](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L393-L395) `has_custom_parser`; [naming.py L398–408](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L398-L408) `determine_consecutive_week_number`

**Tests cited** `TestBatch.test_naming_series_prefix_with_fieldname`, `TestSerialNo.test_serial_no_series_with_fieldname`

---

<a id="e-stk-serial-321"></a>

### E-STK-SERIAL-321 · Advance an ordinary series counter

`naming` · trigger `autoname` · applies to Batch, Serial No · confidence high

Use the expanded prefix as the series key. SQLite atomically inserts one or increments on conflict. Other databases read under an update lock and increment an existing nonnull count or insert one for a new key. Render the resulting integer left-padded with zeroes to the requested width.

**Conditions**

- Ordinary series expansion reaches its numeric component.

**Porting notes**

- Number allocation and document insertion depend on the enclosing transaction.

**Evidence** [batch.py L256–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L256-L265) `Batch.get_name_from_naming_series`; [serial_no.py L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L147-L151) `get_new_serial_number`; [naming.py L411–435](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L411-L435) `getseries`

**Tests cited** `TestBatch.test_batch_name_with_naming_series`, `TestBatch.test_naming_series_prefix_with_fieldname`

---

<a id="e-stk-serial-322"></a>

### E-STK-SERIAL-322 · Lock the serial range counter

`naming` · trigger `called-by:SerialBatchCreation.get_auto_created_serial_nos` · applies to Serial No · confidence high

Resolve the counter prefix by expanding the pattern with a substitute number generator capturing the accumulated prefix. Read the current counter under update lock with integer conversion. After generation initialize a missing counter row at zero and write the final count for that same contextual prefix.

**Conditions**

- The creator is generating a serial range from a series.

**Refused when**

- When no numeric part supplies a prefix, report an invalid series.

**Edge cases**

- A series that contains no placeholder is given a five-digit one for the purpose of the counter prefix (see [E-STK-SERIAL-341](/kb/rules/e-stk-serial-3/#e-stk-serial-341)).

**Porting notes**

- First use of a prefix depends on the database's concurrent insert behavior.

**Evidence** [serial_batch_bundle.py L1697–1707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1697-L1707) `SerialBatchCreation.get_auto_created_serial_nos`; [serial_batch_bundle.py L1746–1748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1746-L1748) `SerialBatchCreation.get_auto_created_serial_nos`; [naming.py L88–110](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L88-L110) `NamingSeries.get_prefix`; [naming.py L126–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L126-L135) `NamingSeries.update_counter`; [naming.py L137–139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L137-L139) `NamingSeries.get_current_value`; [naming.py L54–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L54-L56) `NamingSeries.__init__`

**Tests cited** `TestSerialNo.test_serial_no_series_with_fieldname`

---

<a id="e-stk-serial-323"></a>

### E-STK-SERIAL-323 · Choose amendment naming before bundle numbering

`naming` · trigger `autoname` · applies to Serial and Batch Bundle · confidence high

On an amendment prefer the per-type amendment action then the document naming default. Default Naming allows ordinary naming to continue. Otherwise suffix the original name with a hyphen and one. For an already amended source remove its last hyphen component and append its integer value plus one. A name assigned here returns before document naming rules and the bundle naming callback.

**Conditions**

- `amended_from` is present and the resolved naming action differs from Default Naming for suffix generation.

**Settings**

- Amended Document Naming Settings action overrides Document Naming Settings `default_amend_naming`.

**Evidence** [serial_and_batch_bundle.py L277–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L277-L284) `SerialandBatchBundle.reset_serial_batch_bundle`; [naming.py L178–199](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L178-L199) `set_new_name`; [naming.py L564–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L564-L581) `_set_amended_name`

---

<a id="e-stk-serial-324"></a>

### E-STK-SERIAL-324 · Resolve an unmapped point of sale return field

`integration` · trigger `called-by:SerialandBatchBundle.get_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

The bundle can recognize a POS Invoice return, but the valuation lookup has no corresponding original-detail field. It asks for a field with a null selector on the current POS Invoice Item. The database query selects the row's own `name` when the field list is empty. Consequently a matching current row supplies its own identifier as the detail filter on the original voucher. A missing row yields no value. An empty bundle result still takes the legacy price path.

**Conditions**

- The return has an original voucher and a populated detail identifier.
- The valuation path uses the default child table convention and passes the missing selector to a single-value lookup.

**Porting notes**

- This behavior differs from the explicit original POS field used in [E-STK-SERIAL-224](/kb/rules/e-stk-serial-2/#e-stk-serial-224). Reproducing the difference matters when the two row names differ.

**Open questions**

- Is the difference between the POS valuation lookup and the selector intentional? The pinned code resolves the two references differently.

**Evidence** [serial_and_batch_bundle.py L634–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L634-L659) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L989–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L989-L1014) `SerialandBatchBundle.get_return_against`; [serial_and_batch_bundle.py L1925–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1925-L1940) `SerialandBatchBundle.child_table`; [serial_and_batch_bundle.py L660–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L660-L697) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `Database.get_value`; [database.py L686–704](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L686-L704) `Database.get_values`; [database.py L731–734](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L731-L734) `Database.get_values`; [utils.py L74–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/query_builder/utils.py#L74-L77) `get_query`; [query.py L327–339](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L327-L339) `Engine.get_query`; [query.py L403–415](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L403-L415) `Engine.apply_fields`; [query.py L1237–1241](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1237-L1241) `Engine.parse_fields`

---

<a id="e-stk-serial-325"></a>

### E-STK-SERIAL-325 · Default a company for an individually created serial

`defaulting` · trigger `called-by:make_serial_no` · applies to Serial No, Serial and Batch Bundle · confidence high

The individual creation path supplies only the serial and item. The new document template can supply the required Company link. Prefer the default applicable Company permission, then a permitted company default from the merged session defaults. Assign a selected link only if that Company exists. There is no static default on this field. Bypassing document permissions does not switch off the mandatory field check.

**Conditions**

- The individual serial factory creates a new document. The bulk insertion in [E-STK-SERIAL-218](/kb/rules/e-stk-serial-2/#e-stk-serial-218) uses another path.
- The company field is a link subject to user permissions. Mandatory checking applies unless the separate `ignore_mandatory` flag is set.

**Steps**

1. Overlay the user's defaults on global defaults. Use the session user or Guest without a session.
2. Retain unrestricted Company permissions and those applicable to Serial No. The last applicable record marked as default wins. A sole permission also qualifies if applicable.
3. Without that choice, use a populated company default if the allowed list is empty or contains it. Check existence before setting the chosen link.

**Refused when**

- If company remains empty at mandatory validation, reject insertion and identify the missing company among the required fields.

**Porting notes**

- The framework caches the new document template locally and copies it for each request for a new document.

**Open questions**

- Which company is selected for a particular site and session? The effective permission and default records are runtime data.

**Evidence** [serial_and_batch_bundle.py L4481–4485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4481-L4485) `make_serial_no`; [serial_no.json L220–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L220-L231) `<module>`; [document.py L4103–4107](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4103-L4107) `new_doc`; [create_new.py L18–31](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L18-L31) `get_new_doc`; [create_new.py L34–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L34-L47) `make_new_doc`; [create_new.py L50–77](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L50-L77) `set_user_and_static_default_values`; [create_new.py L80–96](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L80-L96) `get_user_default_value`; [create_new.py L121–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L121-L132) `validate_value_via_user_permissions`; [create_new.py L160–165](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/create_new.py#L160-L165) `user_permissions_exist`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`; [defaults.py L109–122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L109-L122) `get_defaults`; [document.py L807–809](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L807-L809) `Document.save`; [document.py L820–831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L820-L831) `Document._save`; [document.py L738–742](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L738-L742) `Document.insert`; [document.py L1087–1091](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1087-L1091) `Document._validate`; [document.py L1486–1507](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1486-L1507) `Document._validate_mandatory`

---

<a id="e-stk-serial-326"></a>

### E-STK-SERIAL-326 · Measure consumed stock for a split

`calculation` · trigger `called-by:StockEntry.set_basic_rate` · applies to Batch, Stock Entry · confidence high

The split creates a source-only row and a destination-only row. During Repack validation the destination is a finished item unless it has a secondary item type or valuation type. The source is never a finished item. For each source row, request a fresh incoming rate only when outgoing rates are being reset, which is the default. Adopt a nonnegative result including zero and otherwise retain the existing rate. Round each source amount before accumulating only those rows without a target.

**Conditions**

- A split has produced the Repack of [E-STK-SERIAL-025](/kb/rules/e-stk-serial-1/#e-stk-serial-025).
- Rate refresh requires a source warehouse and `reset_outgoing_rate`. The row contributes to consumption only without a target warehouse.

**Steps**

1. Pass the item, source warehouse, posting date and time, negated transfer quantity, voucher type and name, detail, company, bundle and direct identifiers to the rate lookup. A customer-provided item or the row's own flag allows a zero rate.
2. Compute source amounts even when the rate is retained and sum the eligible costs from zero.

**Formula**

Consumption cost is the sum of each eligible `transfer_qty` times `basic_rate`, rounded per row to `basic_amount` precision.

**Evidence** [batch.py L350–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L350-L396) `split_batch`; [stock_entry.py L401–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L401-L407) `StockEntry.validate`; [stock_entry.py L3274–3295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3274-L3295) `StockEntry.mark_finished_and_secondary_items`; [stock_entry.py L2300–2306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2300-L2306) `StockEntry.set_basic_rate`; [stock_entry.py L2463–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2463-L2477) `StockEntry.set_rate_for_outgoing_items`; [stock_entry.py L2479–2498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2479-L2498) `StockEntry.get_args_for_incoming_rate`

---

<a id="e-stk-serial-327"></a>

### E-STK-SERIAL-327 · Price a split destination before ledger adjustments

`calculation` · trigger `called-by:StockEntry.set_basic_rate` · applies to Batch, Stock Entry · confidence high

For an automatically priced Repack output without a bill of materials, share the remaining consumed cost over eligible finished units. Deduct separately costed amounts and manually priced finished output value first. Clamp a negative residual to zero only during repost. A zero denominator gives zero. A derived zero with a source row does not trigger fallback pricing. Convert the unit rate to floating point without explicit rounding and round the extended amount at row precision.

**Conditions**

- The split in [E-STK-SERIAL-025](/kb/rules/e-stk-serial-1/#e-stk-serial-025) supplies a source and a target. The destination is a finished row without a source warehouse. Both the manual rate and zero-valuation switches are off.
- This calculation assumes no bill of materials. The floor on the residual requires `via_repost`.

**Steps**

1. From [E-STK-SERIAL-326](/kb/rules/e-stk-serial-3/#e-stk-serial-326) subtract the sum of basic amounts for rows valued as Valuation Rate or Manual or secondary rows without a linked secondary bill item. Also subtract the sum of transfer units times basic rate on manually rated destination-only finished rows.
2. Apply the repost floor and divide by total transfer quantity of destination-only finished rows excluding manual and zero-allowed rows. For the ordinary split the entire residual belongs to the single destination.
3. Apply the separate ledger pricing rules in [E-STK-SERIAL-307](/kb/rules/e-stk-serial-3/#e-stk-serial-307) at posting.

**Formula**

For nonzero eligible units, rate = residual cost / eligible units. Otherwise rate = zero. Round the product of `transfer_qty` and rate at `basic_amount` precision.

**Evidence** [batch.py L350–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L350-L396) `split_batch`; [stock_entry.py L2324–2362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2324-L2362) `StockEntry.set_basic_rate`; [stock_entry.py L2395–2403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2395-L2403) `StockEntry.set_basic_rate`; [stock_entry.py L2500–2511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2500-L2511) `StockEntry.get_finished_items_qty`; [stock_entry.py L2517–2527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2517-L2527) `StockEntry.get_manually_rated_finished_items`; [stock_entry.py L2543–2549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2543-L2549) `StockEntry.get_basic_rate_for_repacked_items`; [stock_entry.py L2577–2579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2577-L2579) `StockEntry.get_costed_out_items_cost`; [stock_entry.py L2581–2582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2581-L2582) `StockEntry.is_costed_out`; [stock_entry.py L2584–2591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2584-L2591) `StockEntry.is_sub_assembly_secondary_item`; [stock_entry.py L115–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L115-L124) `is_costed_out_of_finished_item`

---

<a id="e-stk-serial-328"></a>

### E-STK-SERIAL-328 · Clear tracking links after Stock Entry cancellation

`state` · trigger `on_cancel` · applies to Batch, Stock Entry · confidence high

The Stock Entry cancellation path updates stock, requests accounting cancellation and future reposting, then runs tracking cleanup. For each item, packed item and supplied item, clear populated direct batch and ordinary bundle links. Mark any linked ordinary bundle and all its entries cancelled. On item rows also mark the rejected bundle and its entries cancelled and remove that link. A current bundle link is cleared without setting a cancellation marker through that branch. This cleanup does not delete the Batch master.

**Conditions**

- Stock Entry cancellation reaches the cleanup after ledger processing.
- Skip absent tables and missing links. Only the items table takes the rejected allocation branch.

**Steps**

1. Process stock reversal under [E-STK-SERIAL-303](/kb/rules/e-stk-serial-3/#e-stk-serial-303) before clearing links.
2. Set cancellation flags on each applicable header and its children by parent, then persist link removal on the voucher row.

**Evidence** [batch.py L350–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L350-L396) `split_batch`; [stock_entry.py L867–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L867-L889) `StockEntry.on_cancel`; [stock_controller.py L1362–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1362-L1399) `StockController.delete_auto_created_batches`

**Tests cited** `TestSerialandBatchBundle.test_cancel_marks_bundle_entries_cancelled_by_parent`

---

<a id="e-stk-serial-329"></a>

### E-STK-SERIAL-329 · Batch record naming and form attributes

`data-model` · trigger `schema` · applies to Batch · confidence high

A Batch record takes its name from `batch_id`, which is also its title. The batch can be entered through quick entry, holds at most 5 attachments, is not submittable, and offers `manufacturing_date` and `expiry_date` in the import template. The fetched `item_name` and `stock_uom` are read-only. This completes [E-STK-SERIAL-001](/kb/rules/e-stk-serial-1/#e-stk-serial-001) and [E-STK-SERIAL-002](/kb/rules/e-stk-serial-1/#e-stk-serial-002).

**Conditions**

- The definition applies to every Batch; how a missing `batch_id` is generated is a separate server rule.

**Edge cases**

- The list view shows `batch_id`, `item_name` and `batch_qty`; `item` is a standard filter and a global search field.

**Evidence** [batch.json L1–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L1-L66) `<module>`; [batch.json L86–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L86-L105) `<module>`; [batch.json L153–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L153-L173) `<module>`; [batch.json L217–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L217-L229) `<module>`; [batch.json L295–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L295-L303) `<module>`; [batch.py L101–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L101-L122) `<module>`

---

<a id="e-stk-serial-330"></a>

### E-STK-SERIAL-330 · Serial No record naming, search and history

`data-model` · trigger `schema` · applies to Serial No · confidence high

A Serial No record takes its name from `serial_no`, can be imported, and records a history of changes (`track_changes`). Link searches also match on `item_code`, and the record name appears in global search. The record is not submittable, so it has no draft, submitted or cancelled states of its own.

**Edge cases**

- The list view shows `item_code`, `company`, `warehouse` and `status`; `item_code`, `company` and `status` are standard filters. `maintenance_status` and `company` are indexed.
- The import template includes `warranty_expiry_date`.

**Evidence** [serial_no.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L1-L10) `<module>`; [serial_no.json L70–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L70-L81) `<module>`; [serial_no.json L173–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L173-L206) `<module>`; [serial_no.json L221–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L221-L267) `<module>`; [serial_no.json L315–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L315-L379) `<module>`; [serial_no.py L40–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L40-L73) `<module>`

---

<a id="e-stk-serial-331"></a>

### E-STK-SERIAL-331 · Bundle schema naming and edit limits

`data-model` · trigger `schema` · applies to Serial and Batch Bundle · confidence high

The bundle definition names records randomly (`autoname` of hash) and uses `item_code` as the title; the server naming method decides when a naming series is used instead. No field of the bundle or its entries is marked as editable after submission, and neither definition turns on change history. The bundle is submittable and keeps an `amended_from` link.

**Conditions**

- A submitted bundle is changed only through server code, not through ordinary form edits.

**Refused when**

- When Stock Settings `set_serial_and_batch_bundle_naming_based_on_naming_series` is on and the bundle has no `naming_series`, naming is refused and the user is told that the naming series is mandatory.

**Edge cases**

- `is_packed` is not marked read-only, unlike `is_cancelled` and `is_rejected`.

**Evidence** [serial_and_batch_bundle.json L1–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L1-L10) `<module>`; [serial_and_batch_bundle.json L121–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L121-L137) `<module>`; [serial_and_batch_bundle.json L195–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L195-L203) `<module>`; [serial_and_batch_bundle.json L237–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L237-L248) `<module>`; [serial_and_batch_bundle.json L249–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L249-L261) `<module>`; [serial_and_batch_bundle.json L416–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L416-L421) `<module>`; [serial_and_batch_entry.json L1–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_entry/serial_and_batch_entry.json#L1-L131) `<module>`; [serial_and_batch_entry.json L132–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_entry/serial_and_batch_entry.json#L132-L249) `<module>`; [serial_and_batch_bundle.py L104–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L104-L112) `SerialandBatchBundle.autoname`

---

<a id="e-stk-serial-332"></a>

### E-STK-SERIAL-332 · Reserving bundle types are not stock movements

`data-model` · trigger `called-by:get_filter_conditions and the valuation adjustment bundle query` · applies to Serial and Batch Bundle, Pick List, POS Invoice · confidence high

The package declares Pick List and POS Invoice as the voucher types whose bundles only reserve units (`RESERVING_VOUCHER_TYPES`). The Serial and Batch Summary report leaves these bundles out unless the user filters on a voucher type, and the query that rebuilds the serial and batch position of an item in a warehouse for valuation adjustment always leaves them out.

**Conditions**

- In the report the exclusion applies only when the `voucher_type` filter is empty.
- The valuation adjustment query also requires submitted, uncancelled entries of the item and warehouse posted no later than the cutoff.

**Edge cases**

- A code comment records that older consolidated point-of-sale data can hold entries on the POS Invoice instead of the Sales Invoice; the valuation adjustment query still excludes them.

**Evidence** [serial_batch_bundle.py L39–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L39-L40) `<module>`; [serial_and_batch_summary.py L44–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_and_batch_summary/serial_and_batch_summary.py#L44-L54) `get_filter_conditions`; [valuation_adjustment.py L256–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L256-L272) `get_ledger_lots`

---

<a id="e-stk-serial-333"></a>

### E-STK-SERIAL-333 · Overwrite unlinked receipt entry rates

`calculation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Validating an Inward bundle that is not a return passes no voucher row to receipt pricing. If the bundle also lacks a voucher detail or voucher number, the base rate is zero. An entry holding a different, manually entered rate is then set to that zero, unless a transfer or subcontracting return map supplies a rate for its serial and batch pair or the line was found to be a packed line with an existing rate. Draft Stock Entry bundles that already name a voucher number escape this because validation does not price them.

**Conditions**

- The bundle is Inward, is priced during validation and is not a return.
- The voucher detail or voucher number is missing, so no rate is read from the voucher.

**Edge cases**

- For a sales delivery or invoice with a detail reference but no voucher number, a Packed Item rate can still be found.

**Porting notes**

- A re-implementation that keeps typed rates on unlinked receipts would change behaviour.

**Evidence** [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L154–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L154-L155) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.py L1028–1056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1028-L1056) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1085–1109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1085-L1109) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`

---

<a id="e-stk-serial-334"></a>

### E-STK-SERIAL-334 · Check future batch stock after the voucher posts

`validation` · trigger `on_submit of Stock Entry and Stock Reconciliation` · applies to Stock Entry, Stock Reconciliation · confidence high

The future batch balance check that bundles leave to these vouchers is run after the voucher has posted its stock ledger. A Stock Entry checks every submitted, non-cancelled Outward batch bundle of the voucher. A Stock Reconciliation checks, for each of its rows, the current bundle named by `current_serial_and_batch_bundle`. Each bundle runs the replay of [E-STK-SERIAL-204](/kb/rules/e-stk-serial-2/#e-stk-serial-204).

**Conditions**

- The voucher is being submitted and its ledger has been written.

**Steps**

1. Post the stock ledger.
2. Load the bundles named by the rule.
3. Run the future batch check on each.

**Refused when**

- The submission is refused through [E-STK-SERIAL-203](/kb/rules/e-stk-serial-2/#e-stk-serial-203) when a batch would go negative.

**Edge cases**

- A reconciliation row without a current bundle is not checked.

**Porting notes**

- The check must see the voucher's own inward and outward postings, so it cannot run when each bundle is submitted.

**Evidence** [stock_controller.py L989–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L989-L1004) `StockController.validate_future_batch_quantity`; [stock_entry.py L823–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L823-L824) `StockEntry.on_submit`; [stock_reconciliation.py L167–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L167-L173) `StockReconciliation.validate_future_batch_quantity`; [stock_reconciliation.py L162–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L162-L163) `StockReconciliation.on_submit`; [serial_and_batch_bundle.py L2154–2159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2154-L2159) `SerialandBatchBundle.is_checked_by_voucher`; [serial_and_batch_bundle.py L2161–2171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2161-L2171) `SerialandBatchBundle.validate_future_batch_quantity`

---

<a id="e-stk-serial-335"></a>

### E-STK-SERIAL-335 · Read stored serial number text into a list

`data-model` · trigger `called-by:get_in_stock_serial_nos, get_pos_serial_nos_by_row` · applies to Serial and Batch Bundle · confidence high

Serial numbers stored as free text on ledger rows and POS invoice rows are turned into a list before they are counted. The text is split at line breaks and commas, each name is trimmed of surrounding space, and blank pieces are dropped, so a missing value gives an empty list. A value that is already a list is returned unchanged, without trimming or removing blanks. Manual entry uses the same helper ([E-STK-SERIAL-216](/kb/rules/e-stk-serial-2/#e-stk-serial-216)).

**Conditions**

- The value is either a list or something that can be read as text.

**Edge cases**

- A serial number that itself contains a comma is split into two names.

**Evidence** [serial_and_batch_bundle.py L4500–4504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4500-L4504) `parse_serial_nos`; [serial_and_batch_bundle.py L3399–3400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3399-L3400) `get_in_stock_serial_nos`; [serial_and_batch_bundle.py L3559–3561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3559-L3561) `get_pos_serial_nos_by_row`

---

<a id="e-stk-serial-336"></a>

### E-STK-SERIAL-336 · Replacement bundle lookup limits for a reconciliation row

`integration` · trigger `called-by:SerialandBatchBundle.get_skip_serial_nos_for_stock_reconciliation` · applies to Serial and Batch Bundle · confidence high

The reconciliation row details used to skip unchanged selections ([E-STK-SERIAL-167](/kb/rules/e-stk-serial-2/#e-stk-serial-167)) are cached for the request. The stand-in replacement bundle is searched by voucher type, row detail, Inward direction and a docstatus other than zero, so a cancelled bundle also qualifies. The search has no separate cancellation filter and no ordering, so with several matches the one returned is not determined. An unknown row gives no data and no search.

**Conditions**

- The search runs only when the row has a `current_serial_and_batch_bundle` and no `serial_and_batch_bundle`.

**Edge cases**

- A second read in the same request returns the cached values even if the row has changed meanwhile.

**Evidence** [serial_and_batch_bundle.py L4507–4536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4507-L4536) `get_stock_reco_details`

---

<a id="e-stk-serial-337"></a>

### E-STK-SERIAL-337 · Arithmetic limits of the weighted bundle rate

`calculation` · trigger `called-by:return rate map building` · applies to Serial and Batch Bundle · confidence high

The weighted rate of a batch's lines in a bundle (used for return rate maps, [E-STK-SERIAL-146](/kb/rules/e-stk-serial-2/#e-stk-serial-146)) divides the sum of quantity times `incoming_rate` by the sum of the quantities. Quantities keep their sign, missing values count as zero, and the result is not rounded. A single line, or quantities that add to zero, gives the rate of the last line as stored.

**Conditions**

- The caller supplies at least one line.

**Edge cases**

- An empty list of lines is not handled and would fail.

**Formula**

Rate = sum of (qty × `incoming_rate`) / sum of qty, when there are several lines and the sum is not zero.

**Evidence** [serial_and_batch_bundle.py L4568–4575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4568-L4575) `get_average_rate`

---

<a id="e-stk-serial-338"></a>

### E-STK-SERIAL-338 · Deduct produced quantities from work order batch targets

`calculation` · trigger `called-by:get_empty_batches_based_work_order` · applies to Stock Entry, Work Order, Batch · confidence high

The bundle names of the finished rows that have a `serial_and_batch_bundle` are collected, and every Serial and Batch Entry of those bundles with `is_outward` 0 has its `qty` subtracted from the remainder of its `batch_no`. Then every finished row that has a direct `batch_no` has the row's own `qty` subtracted from that batch. The two steps are independent, so a row carrying both a bundle and a batch is deducted twice.

**Steps**

1. Subtract the incoming bundle entries batch by batch, without grouping or rounding.
2. Subtract the direct batch rows using the row `qty`.

**Edge cases**

- Every deducted batch must already be a target of this work order. A batch outside the map, or an incoming entry without a batch, makes the lookup fail with an unhandled error rather than a business message.
- The direct deduction uses `qty`, not a converted stock quantity, so a row entered in another unit is deducted in that unit.

**Formula**

remaining = qty_to_produce - sum of incoming bundle entry qty - sum of row qty with a direct batch_no

**Evidence** [serial_batch_bundle.py L1187–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1187-L1198) `get_empty_batches_based_work_order`; [serial_batch_bundle.py L1230–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1230-L1238) `set_batch_details_from_package`; [serial_batch_bundle.py L1219–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1219-L1227) `get_batches_from_stock_entries`; [serial_batch_bundle.py L1202–1208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1202-L1208) `get_batches_from_work_order`

---

<a id="e-stk-serial-339"></a>

### E-STK-SERIAL-339 · Batch quantities held by a bundle

`calculation` · trigger `called-by:BatchNoValuation.get_batch_nos, called-by:batch.get_batch_no, called-by:move_sample_to_retention_warehouse, called-by:SellingController.set_incoming_rate, called-by:SubcontractingInwardController and bundle return-availability helpers` · applies to Serial and Batch Bundle · confidence high

Given a bundle name, the entries with a `batch_no` are grouped by batch and their `qty` summed, ordered by entry index, and returned as a map from batch name to a record holding `batch_no` and `qty`. An empty bundle name, or a bundle without batch entries, gives an empty map. The batch valuation use of this map is in [E-STK-SERIAL-090](/kb/rules/e-stk-serial-1/#e-stk-serial-090).

**Edge cases**

- The sums keep the stored signs, so an outward bundle gives negative quantities; callers that need magnitudes take the absolute value themselves.

**Evidence** [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`; [batch.py L549–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L549-L550) `get_batch_no`

---

<a id="e-stk-serial-340"></a>

### E-STK-SERIAL-340 · Quantity used to derive a batch incoming rate

`calculation` · trigger `called-by:BatchNoValuation.get_incoming_rate` · applies to Stock Ledger Entry · confidence high

When the ledger quantity is missing or zero, [E-STK-SERIAL-099](/kb/rules/e-stk-serial-1/#e-stk-serial-099) uses the plain sum of the `available_qty` map, starting at 0.0 with no rounding. That map holds the per-batch quantities accumulated from earlier movements, and the valuation builds it only when the movement quantity is not positive.

**Formula**

total = sum over batches of available_qty

**Evidence** [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`; [serial_batch_bundle.py L941–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L941-L955) `BatchNoValuation.calculate_avg_rate`

---

<a id="e-stk-serial-341"></a>

### E-STK-SERIAL-341 · Series without a number placeholder repeats one serial name

`naming` · trigger `called-by:SerialBatchCreation.get_auto_created_serial_nos` · applies to Serial No, Item · confidence high

The counter is read and written for the series with `.#####` added when it has no `#`, but the names are expanded from the item's series exactly as stored. A series such as a plain prefix with no placeholder therefore yields the same name for every unit, and the bulk insert collides when more than one unit is generated or the name already exists. Item series validation accepts such a series when the prefix contains letters or numbers.

**Edge cases**

- The collision is reported as in [E-STK-SERIAL-118](/kb/rules/e-stk-serial-1/#e-stk-serial-118) where the database driver allows it.

**Porting notes**

- Require a number placeholder in serial series, or add the default one before expanding names.

**Open questions**

- No test was found that generates serial numbers from a series without a placeholder; the repetition is read from the code.

**Evidence** [serial_batch_bundle.py L1697–1707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1697-L1707) `SerialBatchCreation.get_auto_created_serial_nos`; [naming.py L54–56](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L54-L56) `NamingSeries.__init__`; [item_series.py L126–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item_series.py#L126-L129) `ItemSeries.check_prefix`

**Tests cited** `TestItem.test_valid_serial_and_batch_series_are_accepted`

---

<a id="e-stk-serial-342"></a>

### E-STK-SERIAL-342 · Serial series calendar and company parts

`naming` · trigger `called-by:SerialBatchCreation.get_auto_created_serial_nos` · applies to Serial No · confidence high

The general expansion of series parts is stated in [E-STK-SERIAL-320](/kb/rules/e-stk-serial-3/#e-stk-serial-320). For serial numbers the parts FY, TFY, ABBR, MM, DD, YY, YYYY, JJJ and WW are handled by the application's own registered parser against the values prepared for the new records. Fiscal year parts use the voucher's `posting_date`, else today, with the company; ABBR uses the company abbreviation; the calendar parts use the posting date only when Global Defaults `use_posting_datetime_for_naming_documents` is on, else the current time. The same expansion decides the counter prefix, so a posting-date setting also moves the counter between periods.

**Settings**

- Global Defaults `use_posting_datetime_for_naming_documents`: calendar parts follow the voucher posting date instead of the current date.

**Edge cases**

- A literal series part equal to the name of a prepared value, such as `status` or `company`, is replaced by that value.

**Evidence** [serial_batch_bundle.py L1684–1707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1684-L1707) `SerialBatchCreation.get_auto_created_serial_nos`; [hooks.py L532–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L532-L536) `<module>`; [utils.py L1735–1750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1735-L1750) `parse_naming_series_variable`; [utils.py L1753–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1753-L1766) `parse_naming_series_variable`; [naming.py L361–381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L361-L381) `parse_naming_series`

**Tests cited** `TestSerialNo.test_serial_no_series_with_fieldname`

---

<a id="e-stk-serial-343"></a>

### E-STK-SERIAL-343 · Look up the batch of each serial number

`data-model` · trigger `called-by:SerialBatchCreation.set_serial_batch_entries, called-by:Stock Reservation Entry serial and batch filling` · applies to Serial No · confidence high

For a list of serial numbers, the system reads the `name` and `batch_no` of the matching Serial No records and returns a map from serial number to batch. Serial numbers without a record are absent from the map.

**Evidence** [serial_batch_bundle.py L1766–1774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1766-L1774) `get_serial_nos_batch`; [stock_reservation_entry.py L440–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L440-L440) `StockReservationEntry.auto_reserve_serial_and_batch`

---
