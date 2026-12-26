---
title: "E-STK-SERIAL: rules 121 to 240"
description: "Rule catalogue for Serial numbers, batches and serial-batch bundles, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Serial numbers, batches and serial-batch bundles](/kb/inventory/e-stk-serial/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-serial-121"></a>

### E-STK-SERIAL-121 · Lock and change total batch quantity

`state` · trigger `called-by:StockController.make_sl_entries, called-by:AdjustmentEntry.post` · applies to Stock Ledger Entry, Serial and Batch Bundle, Batch · confidence high

For every batch moved by the voucher the current `batch_qty` is read with a row lock (0 when the batch is not found), and the voucher's signed quantity, rounded to the precision of `batch_qty`, is added, or subtracted when the voucher's `docstatus` is 2. Unless the call is made for a landed cost voucher, a result below zero refuses the operation. The result is then written to the Batch without further rounding.

**Conditions**

- The voucher has batch entries; otherwise nothing is done.

**Refused when**

- A negative resulting quantity is refused: the user is told the batch and quantity and advised to recalculate the batch quantity or to make an inward entry.

**Edge cases**

- The amount added is the total of all the voucher's bundles, not only of the ledger entries of this call.
- The comparison with zero is made on the unrounded result, so a tiny negative residue also refuses.
- The negative stock permission passed to ledger posting does not switch this check off.

**Formula**

New `batch_qty` = locked floating quantity + rounded delta × (negative one on cancellation, positive one otherwise).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Positive batch movements increase the master balance. | Negative movements decrease the master balance. | Rounded quantity in batch units, with no monetary entry. | Subtract the signed rounded voucher delta on cancellation. |

**Evidence** [serial_batch_bundle.py L1777–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1777-L1790) `update_batch_qty`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [serial_batch_bundle.py L1793–1798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1793-L1798) `get_batch_current_qty`; [serial_batch_bundle.py L1801–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1801-L1808) `throw_negative_batch_validation`; [valuation_adjustment.py L467–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L467-L472) `AdjustmentEntry.post`; [serial_batch_bundle.py L1812–1826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1812-L1826) `get_batchwise_qty`

**Tests cited** `TestBatch.test_batch_negative_stock_error`, `TestBatch.test_total_batch_qty`

---

<a id="e-stk-serial-122"></a>

### E-STK-SERIAL-122 · Extract tracking identifiers from a voucher item

`integration` · trigger `called-by:get_entered_serial_nos_and_batch, called-by:SubcontractingInwardController (serial and batch checks and reservation adjustment)` · applies to Stock Entry · confidence high

With a `serial_and_batch_bundle` on the row, the distinct non-empty serial numbers and batch numbers of its entries are returned as two lists, in the order the database returns them (no ordering is requested). Without a bundle, the row's `serial_no` text is split at commas and line breaks into trimmed non-empty values (a list is kept as it is), and `batch_no` becomes a one-element list. Missing values give empty lists.

**Conditions**

- The entered-values reader asks only for rows using `use_serial_batch_fields` and keeps only the first batch.

**Evidence** [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [stock_entry.py L6167–6173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6167-L6173) `get_entered_serial_nos_and_batch`

---

<a id="e-stk-serial-123"></a>

### E-STK-SERIAL-123 · Name the bundle

`naming` · trigger `autoname` · applies to Serial and Batch Bundle · confidence high

With series naming enabled require `naming_series` and pass the stored pattern to automatic naming. A missing hash causes a suffix to be added only to a local variable, leaving the actual argument unchanged. With series naming disabled, generate a hash of length 20 and retry recursively on duplicate-entry exceptions.

**Conditions**

- Series naming requires a pattern. Hash retry requires a duplicate exception.

**Settings**

- Stock Settings `set_serial_and_batch_bundle_naming_based_on_naming_series` selects the series path.

**Refused when**

- When enabled without a pattern, request a naming series.

**Evidence** [serial_and_batch_bundle.py L104–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L104-L120) `SerialandBatchBundle.autoname`

**Tests cited** `TestSerialandBatchBundle.test_naming_for_sabb`

---

<a id="e-stk-serial-124"></a>

### E-STK-SERIAL-124 · Sequence validation by state

`state` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

The bundle first checks activation and, for a submitted record with a detail reference, verifies the link. It resets amendment data, fills batches and checks identifiers, duplicates and the voucher before stopping for Maintenance. Other transactions check serial reuse and then run the stock checks for their document state. The bundle normalizes direction, quantities and warehouse before pricing. It finishes by calculating totals and copying information to its children.

**Conditions**

- Detail linkage requires `docstatus` equal to one and a populated `voucher_detail_no`. Maintenance exits after voucher validation.
- For `docstatus` equal to one, check duplicate receipts unless `ignore_validate_serial_batch` is enabled outside tests. Always check future entries in this state after the Maintenance exit.
- For other states, check serial location only for an Outward bundle with serial tracking, a voucher number and a voucher type other than Stock Reconciliation.
- After the Maintenance exit, skip pricing only for a Stock Entry with a voucher number and `docstatus` other than one.

**Steps**

1. Check activation, detail linkage and amendment state in that order.
2. Fill batches before checking identifiers, uniqueness and voucher validity.
3. Return for Maintenance. Otherwise check serial reuse and apply the state-specific checks.
4. Set outward flags, calculate signed quantities without saving and assign the header warehouse.
5. Run eligible pricing, compute quantity and amount totals and synchronize the child details.

**Evidence** [serial_and_batch_bundle.py L122–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L122-L158) `SerialandBatchBundle.validate`

**Tests cited** `TestSerialandBatchBundle.test_serial_no_duplicate_entry`, `TestSerialandBatchBundle.test_voucher_detail_no`

---

<a id="e-stk-serial-125"></a>

### E-STK-SERIAL-125 · Require tracking activation

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Bundle validation requires the global item tracking switch. An inactive switch prevents even the later voucher-specific checks.

**Conditions**

- The activation switch is off.

**Settings**

- Stock Settings `enable_serial_and_batch_no_for_item` enables bundle creation.

**Refused when**

- When disabled, instruct the user to activate item tracking in Stock Settings.

**Evidence** [serial_and_batch_bundle.py L160–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L160-L167) `SerialandBatchBundle.validate_allow_to_set_serial_batch`

---

<a id="e-stk-serial-126"></a>

### E-STK-SERIAL-126 · Check draft outward serial location

`validation` · trigger `validate, and called-by the voucher check of E-STK-SERIAL-314` · applies to Serial and Batch Bundle · confidence high

Collect populated serial names and query their masters for warehouse inequality. A returned mismatch blocks outward use. There is no direct status predicate.

**Conditions**

- Outside submission, the bundle is serialized and Outward with a named voucher other than Stock Reconciliation.

**Refused when**

- If any warehouse differs, list affected serials as unavailable, issued or elsewhere.

**Edge cases**

- A listed serial that has no master record is not reported by this query.

**Open questions**

- Whether the inequality filter of the framework also returns masters with an empty warehouse was not established from the query builder.

**Evidence** [serial_and_batch_bundle.py L169–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L169-L186) `SerialandBatchBundle.validate_serial_no_status`; [serial_and_batch_bundle.py L142–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L142-L148) `SerialandBatchBundle.validate`

---

<a id="e-stk-serial-127"></a>

### E-STK-SERIAL-127 · Verify submitted detail exists

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Skip directions other than Inward or Outward and skip Installation Note, Job Card, Maintenance Schedule and Pick List. For POS Invoice require an existing POS Invoice Item. Otherwise require a ledger row with the detail identifier, also accepting an existing Packed Item for Delivery Note or Sales Invoice.

**Conditions**

- Submitted with `voucher_detail_no`, stock direction and no listed exemption.

**Refused when**

- A missing POS item causes a bundle-to-voucher linkage error.
- Without a ledger match or permitted packed row, reject the bundle as unlinked to its voucher.

**Edge cases**

- The ledger lookup matches any Stock Ledger Entry with that detail identifier, including a cancelled one or one of another voucher.

**Evidence** [serial_and_batch_bundle.py L188–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L188-L215) `SerialandBatchBundle.validate_voucher_detail_no`; [serial_and_batch_bundle.py L124–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L124-L125) `SerialandBatchBundle.validate`

**Tests cited** `TestSerialandBatchBundle.test_voucher_detail_no`

---

<a id="e-stk-serial-128"></a>

### E-STK-SERIAL-128 · Restrict re-receipt of issued serials

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

For populated serials inspect submitted negative entries joined to bundles. On drafts consider only serial masters with blank or null warehouse. Remove every serial issued on the same voucher type and number, even if it also appears elsewhere. Stop at the first remaining hit.

**Conditions**

- Nonoutward serialized Purchase Receipt, Purchase Invoice or Stock Entry has serials and `allow_existing_serial_no` is off. Exempt Material Transfer, Send to Subcontractor and Material Transfer for Manufacture.

**Settings**

- Stock Settings `allow_existing_serial_no` bypasses the check.

**Refused when**

- For a prior issue outside the same-voucher exception, identify serial and bundle and explain the reuse setting.

**Edge cases**

- The search does not look at the cancellation marker of a bundle or entry, only at whether the entry has `docstatus` one.

**Evidence** [serial_and_batch_bundle.py L217–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L217-L275) `SerialandBatchBundle.allow_existing_serial_nos`

**Tests cited** `TestBatch.test_split_batch_moves_the_serial_nos_of_a_serial_and_batch_item`, `TestBatch.test_split_batch_of_returned_serial_nos`

---

<a id="e-stk-serial-129"></a>

### E-STK-SERIAL-129 · Reset amendment markers

`state` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

On a new amendment clear truthy `is_cancelled` and `is_rejected` flags to zero and remove any `voucher_detail_no`. Other records and already empty fields remain untouched.

**Conditions**

- The bundle is new and `amended_from` is populated.

**Edge cases**

- The routine preserves other references unless changed elsewhere.

**Evidence** [serial_and_batch_bundle.py L277–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L277-L284) `SerialandBatchBundle.reset_serial_batch_bundle`

---

<a id="e-stk-serial-130"></a>

### E-STK-SERIAL-130 · Fill absent batch links from serial masters

`defaulting` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

For joint tracking with any missing batch, fetch the populated serials and their batches together. Fill only blank `batch_no` fields by serial key. A missing match leaves no batch value.

**Conditions**

- Both tracking flags are set and at least one row lacks a batch.

**Evidence** [serial_and_batch_bundle.py L286–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L286-L304) `SerialandBatchBundle.set_batch_no`

**Tests cited** `TestSerialandBatchBundle.test_pick_serial_nos_for_batch_item`

---

<a id="e-stk-serial-131"></a>

### E-STK-SERIAL-131 · Verify serial availability for issue

`validation` · trigger `on_submit` · applies to Serial and Batch Bundle · confidence high

For serialized Outward use populated serials or the reconciliation validation subset. Query availability for item and warehouse in checking mode with voucher type, number and detail. POS Invoice ignores its own voucher and reconciliation passes voucher number and posting time. Map requested results to warehouses and check each serial. A missing or different warehouse prompts a reservation lookup. Except on Stock Reconciliation no posting time is passed, so availability is the present one. Serials reserved by other documents and by POS Invoices count as unavailable. The reservation lookup considers only submitted serial-and-batch based reservations for the item and warehouse that are not Delivered, Cancelled or Closed and still have undelivered quantity.

**Conditions**

- Serial tracking, Outward and a nonempty validation set are required. Only unavailable serials trigger reservation diagnosis.

**Refused when**

- If reserved, identify stock location, reserving document and reservation and suggest another serial or releasing it.
- If unavailable without reservation, report the serial missing from the warehouse.

**Evidence** [serial_and_batch_bundle.py L306–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L306-L370) `SerialandBatchBundle.validate_serial_nos_inventory`; [serial_and_batch_bundle.py L1346–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1346-L1357) `SerialandBatchBundle.get_serial_nos_for_validate`; [serial_and_batch_bundle.py L3194–3206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3194-L3206) `get_available_serial_nos`; [serial_and_batch_bundle.py L3676–3685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3676-L3685) `get_serial_no_reservation`

**Tests cited** `TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos`

---

<a id="e-stk-serial-132"></a>

### E-STK-SERIAL-132 · Prevent receiving stock already held

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Query serial availability at posting time for this item across warehouses in stock-level checking mode ignoring reservations. On submission pass the voucher and exclude the current detail. Reject a hit in the requested serials and on submission also check sibling inward bundles.

**Conditions**

- Serialized Inward with warehouse outside POS Invoice and Pick List. Stock Entry and Stock Reconciliation require submission. The submit caller runs unless `ignore_validate_serial_batch` outside tests.

**Refused when**

- If already present, identify the duplicate serial and warehouse.

**Edge cases**

- The only caller runs this check for a submitted bundle, so the branches for a draft state are not reached through it.

**Evidence** [serial_and_batch_bundle.py L372–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L372-L408) `SerialandBatchBundle.validate_serial_nos_duplicate`; [serial_and_batch_bundle.py L137–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L137-L139) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.py L463–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L463-L469) `SerialandBatchBundle.throw_duplicate_serial_no`

**Tests cited** `TestSerialandBatchBundle.test_same_new_serial_on_two_rows_of_one_receipt_is_refused`, `TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos`

---

<a id="e-stk-serial-133"></a>

### E-STK-SERIAL-133 · Refuse delivered manufacturing inputs on receipt

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

For an inward Manufacture or Repack stock entry, find the selected serial masters marked Delivered. No delivered matches pass this test.

**Conditions**

- Submitted serialized Inward Stock Entry with warehouse, purpose Manufacture or Repack and duplicate checking active.

**Refused when**

- For one delivered serial, identify it as unavailable for manufacture or repack.
- For several delivered serials, list them together and prohibit reuse.

**Evidence** [serial_and_batch_bundle.py L410–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L410-L432) `SerialandBatchBundle.validate_serial_nos_duplicate`; [serial_and_batch_bundle.py L137–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L137-L139) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.py L372–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L372-L385) `SerialandBatchBundle.validate_serial_nos_duplicate`

---

<a id="e-stk-serial-134"></a>

### E-STK-SERIAL-134 · Detect duplicates on a shared voucher row

`validation` · trigger `on_submit: called-by:SerialandBatchBundle.validate_serial_nos_duplicate` · applies to Serial and Batch Bundle · confidence high

After the stock-availability duplicate check, a submitting bundle also looks at the other bundles of the same voucher row, for example the accepted and rejected allocations, which the availability check leaves out. It selects entries of other bundles with the same `voucher_type`, `voucher_no` and `voucher_detail_no` whose direction is Inward, whose status is submitted and which are not cancelled, restricted to the requested serial numbers in any warehouse. The query is limited to one row. A hit refuses the submission and names that serial number and the warehouse of the other bundle. An empty serial list returns without querying.

**Conditions**

- The caller reaches this check only when `docstatus` equals 1.
- The parent check has already returned for `voucher_type` POS Invoice or Pick List, for a bundle without `warehouse`, and for a bundle that is not both serial tracked (`has_serial_no`) and Inward.
- The bundle itself is excluded by name.

**Refused when**

- When another submitted Inward bundle of the same voucher row holds one of the serial numbers, the operation is refused with a duplicate serial number error (`SerialNoDuplicateError`) stating that the serial is already present in that bundle's warehouse.

**Evidence** [serial_and_batch_bundle.py L434–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L434-L461) `SerialandBatchBundle.validate_serial_nos_in_same_row`; [serial_and_batch_bundle.py L463–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L463-L469) `SerialandBatchBundle.throw_duplicate_serial_no`; [serial_and_batch_bundle.py L372–386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L372-L386) `SerialandBatchBundle.validate_serial_nos_duplicate`; [serial_and_batch_bundle.py L407–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L407-L408) `SerialandBatchBundle.validate_serial_nos_duplicate`

---

<a id="e-stk-serial-135"></a>

### E-STK-SERIAL-135 · Propagate bundle validation errors

`validation` · trigger `called-by: the bundle checks that refuse through SerialandBatchBundle.throw_error_message (voucher existence, quantity match, return membership, master ownership, duplicate serial and others)` · applies to Serial and Batch Bundle · confidence high

The bundle's common refusal routine stops the operation with the message supplied by the failing check, under a generic error heading. The exception class is the one the caller passes and is the general validation error when none is passed. The duplicate serial number check passes its own class, `SerialNoDuplicateError`.

**Conditions**

- A caller has identified a failed bundle check.

**Refused when**

- Stop the operation and present the specific explanation supplied by the failing check.

**Evidence** [serial_and_batch_bundle.py L471–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L471-L472) `SerialandBatchBundle.throw_error_message`; [serial_and_batch_bundle.py L463–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L463-L469) `SerialandBatchBundle.throw_duplicate_serial_no`

---

<a id="e-stk-serial-136"></a>

### E-STK-SERIAL-136 · Dispatch rate calculation

`integration` · trigger `validate; called-by:SerialandBatchBundle.set_serial_and_batch_values; called-by:update_entries_after.calculate_valuation_for_serial_batch_bundle; called-by: StockController bundle construction for a transfer` · applies to Serial and Batch Bundle · confidence high

The bundle is priced only when its direction is Inward or Outward and its voucher type is not Installation Note, Job Card, Maintenance Schedule or Pick List; otherwise every rate is left as it is. A supplied parent marked `is_return` with a `return_against` value selects return pricing for any voucher type. Otherwise, for a named Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt, POS Invoice or Subcontracting Receipt, the voucher's stored `is_return` and `return_against` are read and both must be set. A linked return is priced from the original voucher. Any other Outward bundle uses issue pricing with the caller's negative-stock permission, and any other Inward bundle uses receipt pricing with the previous ledger state.

**Conditions**

- A priced direction and a non-exempt voucher type are required.
- During bundle validation a draft Stock Entry bundle that already names a `voucher_no` is not priced; all other validations price it.
- Validation passes no voucher row and no negative-stock permission.

**Edge cases**

- The return pricing path does not receive `allow_negative_stock` and performs no negative batch check.
- A Stock Entry is never treated as a return unless the supplied parent carries both return fields.

**Evidence** [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L989–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L989-L1014) `SerialandBatchBundle.get_return_against`; [serial_and_batch_bundle.py L154–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L154-L155) `SerialandBatchBundle.validate`

**Tests cited** `TestSerialandBatchBundle.test_return_valuation_for_legacy_batch_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_without_bundle`

---

<a id="e-stk-serial-137"></a>

### E-STK-SERIAL-137 · Choose return prices or skip updating

`state` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

For a return, the original voucher's serial and batch prices are loaded first. When none are found, an Inward bundle is priced as an ordinary receipt with the passed row and previous ledger state, and an Outward bundle is left unchanged. When prices are found, every returned identifier is validated ([E-STK-SERIAL-142](/kb/rules/e-stk-serial-2/#e-stk-serial-142)). For a serialized item whose `use_serial_no_wise_valuation` flag is off, no entry rate, value or queue is then changed. Otherwise each entry takes the original rate of its serial number when it has one and of its batch number if not.

**Conditions**

- Non-empty original pricing controls both the identifier validation and the repricing.
- The suppression applies only when the item has both `has_serial_no` set and `use_serial_no_wise_valuation` off.

**Settings**

- Item `use_serial_no_wise_valuation` controls serial-specific return updates.

**Edge cases**

- The current batch averages for an outward batch return are computed before the loop even when rate updates are suppressed, which also saves the bundle's normalized total quantity ([E-STK-SERIAL-151](/kb/rules/e-stk-serial-2/#e-stk-serial-151)).

**Evidence** [serial_and_batch_bundle.py L492–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L492-L531) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L576–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L576-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [serial_and_batch_bundle.py L494–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L494-L504) `SerialandBatchBundle.set_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_purchase_return_uses_item_valuation_method_when_disabled`, `TestSerialandBatchBundle.test_purchase_return_uses_serial_rate_when_enabled`, `TestSerialandBatchBundle.test_repost_values_purchase_return_at_moving_average_when_disabled`

---

<a id="e-stk-serial-138"></a>

### E-STK-SERIAL-138 · Reprice returned entries

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

Each returned entry without serial number whose batch has a current average ([E-STK-SERIAL-141](/kb/rules/e-stk-serial-2/#e-stk-serial-141)) takes that average, even when it is zero, in place of the original rate. During a repost only, a missing original rate is first replaced by the rate found at the entry's position (`idx` minus one) in the sorted list of original serial numbers, or of original batch numbers. The chosen rate is converted to a number, so a missing rate becomes zero, and the signed row value is quantity times rate without rounding. When saving is requested, each row's incoming rate, value difference and queue are written one row at a time; a row outside queue pricing keeps the queue value it already had. Header totals are not recomputed here.

**Conditions**

- Pricing is active. `through_repost_item_valuation` and a null `valuation_rate` trigger positional substitution. Batch override requires no serial and a mapped batch.

**Edge cases**

- The positional lookup has no range guard, so more returned entries than original keys raises an index error during a repost.
- Outside a repost a missing original rate is priced at zero.

**Formula**

`stock_value_difference` = floating qty × floating `incoming_rate`.

**Evidence** [serial_and_batch_bundle.py L528–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L528-L549) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L567–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L567-L574) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L576–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L576-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_repost_keeps_zero_rate_of_returned_serial`

---

<a id="e-stk-serial-139"></a>

### E-STK-SERIAL-139 · Maintain return queues

`state` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

A queue is maintained on return only for an item without serial numbers valued by FIFO or LIFO, and only for batches whose `use_batchwise_valuation` flag is off. The queue starts empty and is loaded from the previous ledger entry's queue when such batches exist and that entry has one; bundle validation passes no previous entry, so it starts empty there. For each eligible row, a positive quantity appends a layer of that quantity at the row rate, and a negative quantity removes its absolute value in purchase-return mode using the row rate. The cumulative queue is stored as JSON on the row; a zero quantity stores it unchanged.

**Conditions**

- FIFO or LIFO valuation and no serial tracking are required.
- The row's batch must be in the set without batchwise valuation.
- Rows are processed only when rate updates are not suppressed ([E-STK-SERIAL-137](/kb/rules/e-stk-serial-2/#e-stk-serial-137)).

**Evidence** [serial_and_batch_bundle.py L506–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L506-L519) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L551–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L551-L565) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L525–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L525-L526) `SerialandBatchBundle.set_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_non_batchwise_valuation`, `TestSerialandBatchBundle.test_lifo_purchase_return_from_non_batchwise_batch`, `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_empty_fifo_queue`

---

<a id="e-stk-serial-140"></a>

### E-STK-SERIAL-140 · Remove stock from valuation layers

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

A removal of stock from valuation layers takes the oldest layer under FIFO and the newest under LIFO. A purchase return takes the first layer whose rate matches the outgoing rate, searching oldest first under FIFO and newest first under LIFO, with both rates compared under Commercial Rounding to nine places, and falls back to the normal layer when none matches. FIFO also matches by rate whenever the supplied outgoing rate is above zero. An empty structure is first seeded with a layer of zero quantity and zero rate. Whole layers are consumed while the demand covers them, otherwise the chosen layer is reduced and removal ends. If the layers run out with demand left, a negative layer is kept at the outgoing rate, or at the last consumed rate when the outgoing rate is zero.

**Conditions**

- Removal has nonzero demand. Return mode enables matching even for zero rates.

**Steps**

1. Identify the appropriate layer, using return rate matching when applicable.
2. Drain whole layers, rounding small remainders to zero.
3. Reduce the partial layer or preserve an uncovered balance as negative stock.

**Edge cases**

- A layer that is already negative satisfies the whole-layer test, so consuming it adds its magnitude to the remaining demand and, when it was the only layer, leaves a larger negative layer.

**Formula**

After subtraction replace remainders of magnitude strictly below ten to the negative seventh by zero.

**Evidence** [serial_and_batch_bundle.py L558–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L558-L564) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L908–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L908-L918) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [valuation.py L102–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L159) `FIFOValuation.remove_stock`; [valuation.py L212–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L266) `LIFOValuation.remove_stock`; [valuation.py L269–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L281) `round_rate`

**Tests cited** `TestSerialandBatchBundle.test_lifo_purchase_return_from_non_batchwise_batch`, `TestSerialandBatchBundle.test_lifo_issue_from_non_batchwise_batch`, `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_empty_fifo_queue`

---

<a id="e-stk-serial-141"></a>

### E-STK-SERIAL-141 · Override outward return rates with current batch averages

`calculation` · trigger `called-by:SerialandBatchBundle.set_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Outward returns of batch items can be priced at each batch's current average instead of the original receipt rate. The override is empty unless the bundle is Outward, has no serial tracking and names batches; it is also empty when the item is valued by Moving Average and Stock Settings `do_not_use_batchwise_valuation` is on. Only batches flagged `use_batchwise_valuation` are selected, the outward valuation input is restricted to them, and the batch valuation is run for the bundle's warehouse and posting time ([E-STK-SERIAL-095](/kb/rules/e-stk-serial-1/#e-stk-serial-095)). For each batch with a non-zero available quantity, negative included, the override is the absolute value of its average rate, without rounding.

**Conditions**

- Outward, no serials, eligible batches, no Moving Average opt-out and nonzero availability are required.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` blocks this for Moving Average.

**Edge cases**

- A batch with zero available quantity gets no override and keeps the original rate.
- Building the input rewrites entry signs in memory and saves the bundle's total quantity ([E-STK-SERIAL-151](/kb/rules/e-stk-serial-2/#e-stk-serial-151)).

**Formula**

Override = absolute floating `batch_avg_rate` including zero.

**Evidence** [serial_and_batch_bundle.py L579–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L579-L614) `SerialandBatchBundle.get_batchwise_return_avg_rates`

---

<a id="e-stk-serial-142"></a>

### E-STK-SERIAL-142 · Require return identifiers in original pricing

`validation` · trigger `called-by:SerialandBatchBundle.set_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

When original return pricing was found, every entry's serial number and batch number are each checked against the identifiers of the original voucher line's price maps. A serial or batch that is absent refuses the operation. Both checks are skipped during a repost outside automated tests. An empty identifier is not checked. The check runs even when rate updates are suppressed for the item.

**Conditions**

- Original pricing details are non-empty.
- The `through_repost_item_valuation` flag is off, or tests are running.

**Refused when**

- The operation is refused when a returned serial number is not among the original serial numbers; the message names the serial, the voucher type and the original voucher.
- The operation is refused when a returned batch number is not among the original batches; the message names the batch, the voucher type and the original voucher.

**Evidence** [serial_and_batch_bundle.py L616–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L616-L632) `SerialandBatchBundle.validate_returned_serial_batch_no`; [serial_and_batch_bundle.py L521–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L521-L526) `SerialandBatchBundle.set_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_repost_keeps_zero_rate_of_returned_serial`

---

<a id="e-stk-serial-143"></a>

### E-STK-SERIAL-143 · Locate the original return detail

`integration` · trigger `called-by:SerialandBatchBundle.set_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Without `voucher_detail_no` return an empty map. Read `sales_invoice_item` for Sales Invoice, `purchase_invoice_item` for Purchase Invoice, `dn_detail` for Delivery Note, `purchase_receipt_item` for Purchase Receipt and `subcontracting_receipt_item` for Subcontracting Receipt. For missing sales references follow the Packed Item parent detail and retry. Missing subcontracting reference routes to supplied-item pricing.

**Conditions**

- A current detail is required. The fallback depends on type and a missing original reference.

**Edge cases**

- For the unmapped POS Invoice detail, follow [E-STK-SERIAL-324](/kb/rules/e-stk-serial-3/#e-stk-serial-324).
- For a voucher type other than Subcontracting Receipt, a reference still missing after the fallbacks does not stop the lookup: the search of original bundles continues with an empty detail filter.
- A Packed Item without `parent_detail_docname` yields no original reference.

**Open questions**

- The result of filtering original bundles on an empty detail reference depends on the database framework and was not established.

**Evidence** [serial_and_batch_bundle.py L634–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L634-L659) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L989–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L989-L1014) `SerialandBatchBundle.get_return_against`; [serial_and_batch_bundle.py L782–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L782-L790) `SerialandBatchBundle.get_return_against_packed_item`; [serial_and_batch_bundle.py L660–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L660-L666) `SerialandBatchBundle.get_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-144"></a>

### E-STK-SERIAL-144 · Read original bundle prices

`integration` · trigger `called-by:SerialandBatchBundle.set_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Original prices are read from the submitted entries of non-cancelled bundles of the original voucher that match the item and the original detail, ordered by bundle creation and then entry index. No filter is applied on the original voucher type or on the bundle's direction. For Purchase Receipt, Purchase Invoice and Subcontracting Receipt the entry warehouse must equal the current warehouse, but only when that warehouse is the accepted or rejected warehouse of the submitted original line. Rows of the delivered packed bundle that this return reverses are moved to the end without changing the order otherwise. When the query is empty, prices are rebuilt from the stock ledger ([E-STK-SERIAL-148](/kb/rules/e-stk-serial-2/#e-stk-serial-148)) with the same warehouse choice. The result is turned into serial and batch price maps ([E-STK-SERIAL-146](/kb/rules/e-stk-serial-2/#e-stk-serial-146)).

**Conditions**

- Original references match. Warehouse restriction needs a matching original warehouse. Only an empty query activates legacy lookup.

**Edge cases**

- When the current warehouse is neither of the original line's warehouses, no warehouse restriction is applied.

**Evidence** [serial_and_batch_bundle.py L660–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L660-L697) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [sales_and_purchase_return.py L1453–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1453-L1467) `get_warehouses_for_return`

**Tests cited** `TestSerialandBatchBundle.test_return_valuation_for_legacy_batch_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_and_batch_without_bundle`

---

<a id="e-stk-serial-145"></a>

### E-STK-SERIAL-145 · Recover supplied material rates

`integration` · trigger `called-by:SerialandBatchBundle.get_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

A supplied raw material row of a subcontracting receipt return is priced from what the original receipt consumed. The lookup follows the returned supplied row to its receipt item, then to the original receipt item, then to the supplied rows of the returned receipt that have the same raw material, and reads their submitted bundle entries ordered by supplied-row index and entry index. Returned items sitting in the original line's rejected warehouse are excluded, a missing rejected warehouse counting as empty. The entries form the serial and batch price maps ([E-STK-SERIAL-146](/kb/rules/e-stk-serial-2/#e-stk-serial-146)). No ledger fallback exists, so an empty result means no original pricing.

**Conditions**

- The returned detail matches, the consumed parent equals `return_against` and the return warehouse differs from the original rejection location.

**Edge cases**

- The query does not filter on cancelled entries or on the item code.

**Evidence** [serial_and_batch_bundle.py L699–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L699-L729) `SerialandBatchBundle.get_valuation_rate_for_returned_supplied_item`

---

<a id="e-stk-serial-146"></a>

### E-STK-SERIAL-146 · Build serial and batch return rate maps

`calculation` · trigger `called-by:SerialandBatchBundle.get_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Return an empty mapping without data. Later occurrences replace a serial's rate. Group batch rows by bundle and batch and use only the last encountered bundle per batch. Use the last rate for a singleton or zero sum of quantities, including legacy rows without quantity.

**Conditions**

- Only populated identifiers contribute. Weighted averaging requires multiple entries and nonzero signed total.

**Formula**

Batch rate = sum of floating qty × `incoming_rate` products divided by sum of floating qty.

**Evidence** [serial_and_batch_bundle.py L732–755](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L732-L755) `SerialandBatchBundle.get_valuation_details`; [serial_and_batch_bundle.py L4568–4575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4568-L4575) `get_average_rate`

**Tests cited** `TestSerialandBatchBundle.test_return_valuation_for_legacy_batch_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_and_batch_without_bundle`

---

<a id="e-stk-serial-147"></a>

### E-STK-SERIAL-147 · Identify the delivered packed bundle

`integration` · trigger `called-by:SerialandBatchBundle.get_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Only for Delivery Note or Sales Invoice join returned Packed Item to its `return_against_packed_item`. Match either the returned row name to the detail, or its parent detail to the detail together with this bundle link. Take the first delivered bundle, otherwise no value.

**Conditions**

- A sales delivery or invoice and one of the two packed row matches are required.

**Evidence** [serial_and_batch_bundle.py L757–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L757-L780) `SerialandBatchBundle.get_delivered_packed_item_bundle`

---

<a id="e-stk-serial-148"></a>

### E-STK-SERIAL-148 · Reconstruct direct return rates

`calculation` · trigger `called-by:SerialandBatchBundle.get_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

For tracked stock select noncancelled unbundled ledger rows matching original voucher, detail, item and optional return warehouse. Use stored incoming rate except for negative movements, which use the outgoing value magnitude per unit. Expand serial text to one record per serial retaining batch, otherwise emit a single batch record when populated. Untagged rows contribute nothing.

**Conditions**

- At least one tracking flag is set. The bundle field must be null. Negative `actual_qty` overrides the stored rate.

**Edge cases**

- The ledger query has no ordering, and these records carry no quantity, so when several records give the same batch or serial number the rate that wins is not fixed by the code.
- The query does not filter on voucher type.

**Formula**

Issue return rate = absolute value of `stock_value_difference` / `actual_qty`.

**Evidence** [serial_and_batch_bundle.py L792–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L792-L838) `SerialandBatchBundle.get_legacy_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_return_valuation_for_legacy_batch_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_and_batch_without_bundle`

---

<a id="e-stk-serial-149"></a>

### E-STK-SERIAL-149 · Normalize quantities and signed value

`calculation` · trigger `validate; called-by:SerialandBatchBundle.set_serial_and_batch_values; called-by:SerialandBatchBundle.get_sle_for_outward_transaction` · applies to Serial and Batch Bundle · confidence high

The total quantity starts at zero and each entry is normalized. A serialized entry whose magnitude exceeds one becomes one; any other non-empty quantity becomes its absolute value, fractions included, and an empty one becomes zero. The value difference becomes its absolute value, or zero when empty. For an Outward bundle both are then negated. The total is the sum of the signed quantities without rounding, and it is written to `total_qty` unless the caller turns saving off.

**Conditions**

- Capping at one applies only when `has_serial_no` is set.
- Only the Outward direction negates.

**Edge cases**

- A serialized entry with zero quantity stays at zero rather than becoming one.
- A serialized entry with no quantity value at all makes the magnitude comparison fail with a type error.

**Formula**

`total_qty` = sum of floating normalized signed qty.

**Evidence** [serial_and_batch_bundle.py L840–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L840-L852) `SerialandBatchBundle.calculate_total_qty`; [serial_and_batch_bundle.py L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L151-L151) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.py L983–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L983-L985) `SerialandBatchBundle.get_sle_for_outward_transaction`; [serial_and_batch_bundle.py L1160–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1160-L1160) `SerialandBatchBundle.set_serial_and_batch_values`

**Tests cited** `TestSerialandBatchBundleLogic.test_calculate_total_qty_normalizes_and_signs`

---

<a id="e-stk-serial-150"></a>

### E-STK-SERIAL-150 · Apply a common valuation rate

`calculation` · trigger `called-by:SerialandBatchBundle.update_valuation_rate` · applies to Serial and Batch Bundle · confidence high

Every entry's incoming rate is set to the supplied rate, which is empty by default, and its signed value difference becomes quantity times the numeric rate, so an empty rate gives a zero value. Both fields are written row by row only when saving is requested, which is not the default. The header totals are not recomputed.

**Conditions**

- Every row is updated in memory. Database writes require `save`, which defaults to false.

**Open questions**

- No caller of this bundle method was found in the searched sources; the voucher documents have methods with the same name that are unrelated.

**Formula**

`stock_value_difference` = floating qty × floating `valuation_rate`.

**Evidence** [serial_and_batch_bundle.py L857–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L857-L865) `SerialandBatchBundle.update_valuation_rate`

---

<a id="e-stk-serial-151"></a>

### E-STK-SERIAL-151 · Construct the outward valuation input

`defaulting` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_outward_transaction` · applies to Serial and Batch Bundle · confidence high

The issue valuation input carries the posting time, item, warehouse, bundle name, company, the non-empty serial numbers, the entries keyed by batch number, the voucher type and detail and the bundle creation time. The voucher number is added only for a submitted bundle. The input has no movement quantity yet, so the bundle's entries are always normalized ([E-STK-SERIAL-149](/kb/rules/e-stk-serial-2/#e-stk-serial-149)), the total quantity is saved to the database, and that total becomes the movement quantity, negative for an issue.

**Conditions**

- Only docstatus one includes `voucher_no`. A falsy quantity triggers normalization.

**Edge cases**

- The total is saved even when the caller asked for no saving of rates.
- When a batch appears on several entries, only the last one is kept under that batch key.

**Evidence** [serial_and_batch_bundle.py L964–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L964-L987) `SerialandBatchBundle.get_sle_for_outward_transaction`; [serial_and_batch_bundle.py L845–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L845-L852) `SerialandBatchBundle.calculate_total_qty`

**Tests cited** `TestSerialandBatchBundle.test_repost_values_serial_without_later_inward_on_same_posting_datetime`, `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-152"></a>

### E-STK-SERIAL-152 · Price outward serials and accumulate changes

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

Skip the entire outward update for a serialized item with serial-specific valuation disabled. Otherwise create a serial valuation for serialized stock or batch valuation for the rest. Use absolute per-serial incoming rate with zero fallback for serialized rows. For both paths compute signed row value and collect rows for bulk persistence only when requested.

**Conditions**

- The item has not disabled serial-specific valuation for serialized stock. The `has_serial_no` flag selects serial lookup. The caller must enable `save` for database persistence.

**Settings**

- Item `use_serial_no_wise_valuation` off suppresses this update for serialized items.

**Formula**

`stock_value_difference` = floating qty × floating `incoming_rate`.

**Evidence** [serial_and_batch_bundle.py L867–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L867-L901) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`; [serial_and_batch_bundle.py L934–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L934-L939) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`, `TestSerialandBatchBundle.test_serial_no_wise_valuation_uses_serial_rate_when_enabled`, `TestSerialandBatchBundle.test_outward_bundle_rate_not_set_when_serial_no_wise_valuation_disabled`

---

<a id="e-stk-serial-153"></a>

### E-STK-SERIAL-153 · Price nonserialized issues from a queue

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

For an item without serial numbers valued by FIFO or LIFO, an entry whose batch is not batchwise valued is priced through the layer queue supplied by the batch valuation, provided that queue is non-empty when the entry is reached. A negative quantity removes its magnitude from the oldest (FIFO) or newest (LIFO) layer, and the rate is the absolute change in total layer value divided by the absolute quantity. A non-negative quantity takes the batch's absolute average rate and is appended as a layer. The updated queue is stored on the entry and carried to the next entry. Every other entry takes the batch's absolute average rate.

**Conditions**

- Nonserialized FIFO or LIFO, nonempty queue and membership in `non_batchwise_valuation_batches` are needed for queue processing.

**Steps**

1. For each nonserialized row check the current queue, valuation method and batch membership.
2. For a negative quantity, measure the queue value, remove the absolute quantity and measure it again. Use the resulting absolute cost per unit.
3. For a nonnegative quantity, append a layer at the absolute batch average. Store the resulting queue for the row and carry it to the next row.

**Edge cases**

- If the queue becomes empty, the following entries are priced at the batch average and store no queue.
- Removal beyond the available layers follows [E-STK-SERIAL-140](/kb/rules/e-stk-serial-2/#e-stk-serial-140).

**Formula**

Layer value is sum of quantity × rate, zeroing magnitudes below ten to the negative seventh. Issue rate is the absolute change in layer value divided by absolute `actual_qty`.

**Evidence** [serial_and_batch_bundle.py L889–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L889-L924) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [serial_and_batch_bundle.py L867–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L867-L872) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestSerialandBatchBundle.test_lifo_issue_from_non_batchwise_batch`

---

<a id="e-stk-serial-154"></a>

### E-STK-SERIAL-154 · Check valuation-time batch deficits

`validation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

While pricing an issue of an item without serial numbers, each entry's batch availability before the posting time is rounded at the entry's quantity precision. For a submitted bundle the entry's signed quantity, rounded the same way, is added. Unless negative stock is allowed, a negative result refuses the operation. The one exception is an Outward Stock Reconciliation whose named reconciliation row has an absolute counted quantity exactly equal to the absolute negative balance.

**Conditions**

- The outward valuation path is processing a nonserialized row. Only `docstatus` equal to one adds the signed movement to the available balance.
- The check runs when `allow_negative_stock` is false. A negative result is exempt only for an Outward Stock Reconciliation with a populated detail whose absolute quantity matches the absolute deficit.

**Refused when**

- When the adjusted balance is negative and neither the negative-stock permission nor the reconciliation exception applies, a negative batch stock error names the batch, item, quantity and warehouse.

**Edge cases**

- On a draft bundle the entry's own quantity is not deducted, so a draft larger than the available batch passes this check.
- Each entry is tested alone; two entries of one batch are not added together.
- Serialized items and return pricing do not run this check.
- The reconciliation comparison applies no rounding.
- The same refusal is also used by the batch inventory check on ledger delinking ([E-STK-SERIAL-200](/kb/rules/e-stk-serial-2/#e-stk-serial-200)).

**Formula**

Adjusted availability = separately rounded available quantity plus separately rounded signed `qty` on submission, or just the rounded available quantity otherwise. Both use the row's quantity precision.

**Evidence** [serial_and_batch_bundle.py L926–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L926-L932) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [serial_and_batch_bundle.py L941–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L941-L948) `SerialandBatchBundle.validate_negative_batch`; [serial_and_batch_bundle.py L950–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L950-L962) `SerialandBatchBundle.is_stock_reco_for_valuation_adjustment`; [serial_and_batch_bundle.py L867–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L867-L901) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`

**Tests cited** `TestBatch.test_batch_negative_stock_error`

---

<a id="e-stk-serial-155"></a>

### E-STK-SERIAL-155 · Source an inward row rate

`defaulting` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

The base rate of a receipt starts as the passed voucher row's `valuation_rate`, or `incoming_rate` for Sales Invoice, Delivery Note and Quotation, or `rate` for POS Invoice, and is zero when no row is passed. A Subcontracting Receipt bundle without a detail reference is not priced at all. With a detail it looks in the supplied-item table when the detail exists there, otherwise in the receipt item table, using `rate`; a non-zero rate already read from the passed row is kept. When the rate is empty or zero and both a detail and a voucher number exist, it is read from the selected table. A sales delivery or invoice rate that is still null is then looked up on Packed Item, first by parent detail and item and then by detail name, and a hit marks the line as packed.

**Conditions**

- A database fallback needs both references and a falsy rate. Only null triggers packed lookup.

**Edge cases**

- Without a row and without both references the base rate stays zero, and the selective write ([E-STK-SERIAL-157](/kb/rules/e-stk-serial-2/#e-stk-serial-157)) then replaces a manually entered entry rate with zero.

**Evidence** [serial_and_batch_bundle.py L1016–1056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1016-L1056) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`

**Tests cited** `TestSerialandBatchBundle.test_amended_material_receipt_rate_after_batch_selection`

---

<a id="e-stk-serial-156"></a>

### E-STK-SERIAL-156 · Decide whether rejected receipts carry value

`defaulting` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

Rejected Subcontracting Receipt has no priced rejection. Purchase Receipt or Purchase Invoice with a detail having `from_warehouse` counts as transit and is valued regardless of settings. For such rejects prefer a nonzero transit rate over the base. Other rejects require valuation enabled and Purchase Invoice additionally requires billing rejected quantity.

**Conditions**

- The override applies to `is_rejected`. Transit requires a named purchase detail with a source warehouse.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` permits other rejected value.
- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` is also needed on nontransit Purchase Invoice.

**Evidence** [serial_and_batch_bundle.py L1072–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1072-L1084) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [buying_settings.py L77–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L100) `is_rejected_material_valued`

---

<a id="e-stk-serial-157"></a>

### E-STK-SERIAL-157 · Apply inward rates selectively

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

For each receipt entry the rate is the one mapped to its serial and batch pair by the transfer rates ([E-STK-SERIAL-172](/kb/rules/e-stk-serial-2/#e-stk-serial-172)) or, when those are empty, by the subcontracting return rates ([E-STK-SERIAL-174](/kb/rules/e-stk-serial-2/#e-stk-serial-174)), and the base or transit rate otherwise. A rejected entry that is not to be valued takes zero. Any other entry is skipped when its current and new rates are equal at the precision of the entry's `incoming_rate`, the queue is empty, its batch is not queue valued and both its quantity and value difference are non-zero. A packed line's existing non-zero entry rate then replaces the new rate, including a forced zero. The rate is stored as a number without rounding, the value is refreshed only for a non-zero quantity, and changed entries are bulk saved only when saving is requested.

**Conditions**

- The subcontracting map is consulted only when the transfer map is empty.
- Unvalued rejected entries bypass the equality skip.
- The packed override needs an existing non-zero entry rate.

**Edge cases**

- Unlike issue and return pricing, receipt pricing writes entry rates even for a serialized item whose serial-wise valuation is turned off; only the transfer rate map is suppressed for it.

**Formula**

`stock_value_difference` = floating qty × `incoming_rate` for nonzero qty.

**Evidence** [serial_and_batch_bundle.py L1085–1118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1085-L1118) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`

**Tests cited** `TestSerialandBatchBundle.test_transfer_saves_entry_rates_with_one_update_per_rate`, `TestSerialandBatchBundle.test_amended_material_receipt_rate_after_batch_selection`

---

<a id="e-stk-serial-158"></a>

### E-STK-SERIAL-158 · Append inward queue layers

`state` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

Only FIFO and LIFO batches flagged off for batchwise valuation participate. Start empty and adopt a nonempty parsed previous ledger queue if eligible batches exist. Append quantity and rate to the running queue for each eligible nonnull rate and store the resulting JSON on that row.

**Conditions**

- The batch is eligible, its rate is nonnull and method is FIFO or LIFO. Starting history needs `prev_sle` with a populated queue.

**Edge cases**

- One queue is shared by all eligible entries of the bundle, whatever their batch.
- Bundle validation passes no previous ledger entry, so the queue then holds only this bundle's layers.

**Evidence** [serial_and_batch_bundle.py L1058–1070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1058-L1070) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1088–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1088-L1090) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1111–1114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1111-L1114) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`

**Tests cited** `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_non_batchwise_valuation`, `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_empty_fifo_queue`

---

<a id="e-stk-serial-159"></a>

### E-STK-SERIAL-159 · Bulk save rate changes

`state` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_inward_transaction, set_incoming_rate_for_outward_transaction, update_entries_after.update_bundle_rate` · applies to Serial and Batch Bundle · confidence high

Group named entries by identical `incoming_rate`, `stock_value_difference` and `stock_queue`. Write those fields, one shared timestamp and session modifier by name in chunks of 1000. Set modification metadata in memory on every supplied entry, including unnamed entries skipped by the database.

**Conditions**

- Only named entries generate database updates.

**Edge cases**

- All three value fields are written together, so an entry without a `stock_queue` value stores an empty queue.

**Porting notes**

- The update bypasses document validation and events.

**Evidence** [serial_and_batch_bundle.py L4539–4556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4539-L4556) `save_entry_rates`; [serial_and_batch_bundle.py L4559–4565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4559-L4565) `group_by_rate`

**Tests cited** `TestSerialandBatchBundle.test_transfer_saves_entry_rates_with_one_update_per_rate`

---

<a id="e-stk-serial-160"></a>

### E-STK-SERIAL-160 · Synchronize voucher references

`state` · trigger `called-by:StockController.set_serial_and_batch_bundle` · applies to Serial and Batch Bundle · confidence high

After checking draft ownership reset cancellation, update missing or differing voucher number, type and detail, preferring `parent_detail_docname` on a packed row. Combine supplied parent posting date and time and update if different. For returns of delivery, purchase receipt or sales or purchase invoice copy a populated normalized type plus item reference, using `dn_detail` for delivery, to `returned_against`. Write changes to the bundle and all children except that return reference stays on the header. Preserve child modification times.

**Conditions**

- Both posting fields are needed to update time. Return reference requires `is_return`, a supported parent and a populated row link.

**Steps**

1. Check ownership and prepare changed references.
2. Write the parent including any return reference.
3. Remove the return-only value and synchronize the children.

**Edge cases**

- No return reference is copied for other return voucher types.
- A posting time whose value is falsy, as a zero time span would be, counts as missing and the bundle's posting time is left unchanged.

**Open questions**

- Whether a midnight `posting_time` arrives here as a falsy value depends on how the framework loads the parent and was not established.

**Evidence** [serial_and_batch_bundle.py L1120–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1120-L1158) `SerialandBatchBundle.set_serial_and_batch_values`

**Tests cited** `TestSerialandBatchBundle.test_voucher_detail_no`

---

<a id="e-stk-serial-161"></a>

### E-STK-SERIAL-161 · Recalculate a newly linked bundle

`state` · trigger `called-by:StockController.set_serial_and_batch_bundle` · applies to Serial and Batch Bundle · confidence high

Save normalized total quantity. For draft Inward refresh and save pricing using the parent and row. Resize draft entries only for a new return parent. Finally save quantity and amount totals and compare against the voucher row.

**Conditions**

- Repricing needs draft Inward. Resizing needs draft plus new parent with `is_return`.

**Edge cases**

- Draft Outward bundles are not repriced here.
- The quantity comparison runs for every voucher status, not only drafts.

**Evidence** [serial_and_batch_bundle.py L1160–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1160-L1170) `SerialandBatchBundle.set_serial_and_batch_values`

**Tests cited** `TestSerialandBatchBundle.test_amended_material_receipt_rate_after_batch_selection`

---

<a id="e-stk-serial-162"></a>

### E-STK-SERIAL-162 · Prevent draft takeover

`validation` · trigger `called-by:SerialandBatchBundle.set_serial_and_batch_values` · applies to Serial and Batch Bundle · confidence high

Allow missing prior references, the same voucher type and number or an old voucher whose status is anything except draft. A different draft owner blocks the link.

**Conditions**

- Both original references exist, the requested owner differs and original docstatus is zero.

**Refused when**

- When a different draft already owns this bundle, identify the row, bundle and existing draft and ask for another bundle.

**Evidence** [serial_and_batch_bundle.py L1172–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1172-L1192) `SerialandBatchBundle.validate_not_linked_to_another_draft`

**Tests cited** `TestSerialandBatchBundle.test_draft_cannot_take_over_bundle_of_another_draft`

---

<a id="e-stk-serial-163"></a>

### E-STK-SERIAL-163 · Check voucher existence and submission

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Skip without both type and number. At submission require an existing voucher even when ignoring voucher validation. Unless `ignore_voucher_validation` is set also require its cached status to be submitted.

**Conditions**

- Both voucher fields exist and bundle docstatus is one. Only the second check respects the bypass.

**Refused when**

- Identify a missing voucher by type and number.
- If the voucher is unsubmitted without bypass, require submission first.

**Evidence** [serial_and_batch_bundle.py L1194–1216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1194-L1216) `SerialandBatchBundle.validate_voucher_no`

**Tests cited** `TestSerialandBatchBundle.test_bundle_cannot_be_submitted_apart_from_its_voucher`

---

<a id="e-stk-serial-164"></a>

### E-STK-SERIAL-164 · Choose identifiers for later movement checks

`validation` · trigger `on_submit (validate with docstatus 1); called-by:SerialandBatchBundle.validate_serial_and_batch_inventory with cancellation; called-by: StockController bundle construction for a transfer` · applies to Serial and Batch Bundle · confidence high

Skip landed cost processing and named Stock Reconciliation with Adjustment Entry purpose. Other reconciliations use their validation difference sets with the cancellation argument. Else collect batches and add populated serials only for serial tracking without `ignore_validate_serial_batch`. Batch-only tracking with no batch exits.

**Conditions**

- No `via_landed_cost_voucher` or adjustment exemption applies. Batch-only checking requires batches.

**Edge cases**

- The cancellation path passes the cancellation argument, which changes both the reconciliation skip sets and the refusal message.

**Evidence** [serial_and_batch_bundle.py L1243–1270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1243-L1270) `SerialandBatchBundle.check_future_entries_exists`; [valuation_adjustment.py L727–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L727-L732) `is_adjustment_voucher`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`; [serial_and_batch_bundle.py L137–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L137-L141) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.py L2101–2102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2101-L2102) `SerialandBatchBundle.validate_serial_and_batch_inventory`

---

<a id="e-stk-serial-165"></a>

### E-STK-SERIAL-165 · Find conflicting future rows

`integration` · trigger `called-by:SerialandBatchBundle.validate` · applies to Serial and Batch Bundle · confidence high

Select distinct identifiers and voucher references on other submitted live Inward or Outward children for the item strictly after posting. Batch-only stock restricts to Stock Reconciliation and selected batches in this warehouse. With serials include matching serials across warehouses plus later reconciliation entries in this warehouse whose parents appear in later noncancelled reconciliation ledgers for the same item and warehouse. For serialized stock without selected serials take just that reconciliation subset. Otherwise apply available batch and warehouse filters or leave unrestricted.

**Conditions**

- The child belongs to a different parent and later timestamp. Extra reconciliation rows require linked nonnull bundles.

**Edge cases**

- The added reconciliation rows are not filtered by serial number, so any later reconciliation bundle of this item and warehouse blocks a backdated serialized movement.
- A batch-only item is not blocked by later movements other than Stock Reconciliation.
- With the `ignore_validate_serial_batch` flag, a serialized non-reconciliation bundle is checked only against later reconciliations.

**Evidence** [serial_and_batch_bundle.py L1272–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1272-L1309) `SerialandBatchBundle.check_future_entries_exists`; [serial_and_batch_bundle.py L1218–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1218-L1241) `SerialandBatchBundle.get_future_reconciliation_entries`; [serial_and_batch_bundle.py L1262–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1262-L1267) `SerialandBatchBundle.check_future_entries_exists`

**Tests cited** `TestSerialandBatchBundle.test_serial_availability_at_posting_cutoff`

---

<a id="e-stk-serial-166"></a>

### E-STK-SERIAL-166 · Explain later-stock conflicts

`validation` · trigger `called-by:SerialandBatchBundle.validate` · applies to Serial and Batch Bundle · confidence high

Any row returned by the later-movement search refuses the operation with a future-transaction error (`SerialNoExistsInFutureTransactionError`). The heading speaks of serial numbers for a serialized item and of batches otherwise. The message lists each conflicting serial number, or batch number for an unserialized item, with a link to its voucher. When every conflict is a Stock Reconciliation that explanation takes priority over the cancellation wording.

**Conditions**

- The later movement query returned rows.

**Refused when**

- When all conflicts are Stock Reconciliations, the refusal asks to cancel the future reconciliation first, on submission and cancellation alike.
- Otherwise, on cancellation, the refusal asks to cancel the later transactions that use the listed serial numbers or batches.
- Otherwise, on a backdated posting, the refusal asks to cancel those later transactions or to post after them.

**Evidence** [serial_and_batch_bundle.py L1311–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1311-L1321) `SerialandBatchBundle.check_future_entries_exists`; [serial_and_batch_bundle.py L1323–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1323-L1344) `SerialandBatchBundle.get_future_entries_message`

---

<a id="e-stk-serial-167"></a>

### E-STK-SERIAL-167 · Exclude unchanged reconciliation selections

`integration` · trigger `called-by:SerialandBatchBundle.check_future_entries_exists` · applies to Serial and Batch Bundle · confidence high

Request-cache current and replacement direct serials, bundles, batch and quantities by reconciliation detail. If only the current bundle is linked find a nondraft Inward replacement by detail and voucher type. With current direct serial text skip its intersection with replacement serials only. Otherwise with a direct batch and equal quantities skip that batch and any serials shared by both bundles under serial tracking. Subtract skip sets from populated entry identifiers, losing ordering and duplicates.

**Conditions**

- Missing detail yields no skips. Direct serial text precedes the unchanged direct batch case.

**Edge cases**

- The batch comparison looks only at quantities, so a reconciliation that keeps the quantity and changes only the rate skips that batch.
- When all batches of an unserialized batch item are skipped, no later-movement search runs.
- When all serial numbers of a serialized item are skipped, only later reconciliations are still searched.

**Evidence** [serial_and_batch_bundle.py L1346–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1346-L1357) `SerialandBatchBundle.get_serial_nos_for_validate`; [serial_and_batch_bundle.py L1359–1381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1359-L1381) `SerialandBatchBundle.get_skip_serial_nos_for_stock_reconciliation`; [serial_and_batch_bundle.py L4508–4536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4508-L4536) `get_stock_reco_details`; [serial_and_batch_bundle.py L4507–4508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4507-L4508) `get_stock_reco_details`; [serial_and_batch_bundle.py L1269–1270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1269-L1270) `SerialandBatchBundle.check_future_entries_exists`; [serial_and_batch_bundle.py L1298–1303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1298-L1303) `SerialandBatchBundle.check_future_entries_exists`

---

<a id="e-stk-serial-168"></a>

### E-STK-SERIAL-168 · Exclude overlapping reconciliation bundles

`integration` · trigger `called-by:SerialandBatchBundle.get_serial_nos_for_validate` · applies to Serial and Batch Bundle · confidence high

When the earlier direct cases did not apply and the reconciliation row has a current bundle, the current serial numbers (serialized item) or current batch numbers (otherwise) are read from it. Serial numbers also present in the replacement bundle are skipped. On cancellation every current batch is skipped as well. On submission only batches present in both bundles are skipped, and only for a batch item without serial numbers that has a replacement bundle. Without a current bundle both skip lists are empty.

**Conditions**

- Earlier direct cases did not match. Current bundle, tracking flags, replacement and `is_cancelled` determine the sets.

**Edge cases**

- For a serialized item no batch is skipped by this branch.

**Evidence** [serial_and_batch_bundle.py L1382–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1382-L1401) `SerialandBatchBundle.get_skip_serial_nos_for_stock_reconciliation`

---

<a id="e-stk-serial-169"></a>

### E-STK-SERIAL-169 · Trim allocations to a return row

`state` · trigger `called-by:SerialandBatchBundle.set_serial_and_batch_values` · applies to Serial and Batch Bundle · confidence high

Start with absolute row demand rounded at header total precision. While positive scan entries, subtracting absolute child quantities rounded at their own precision and rounding each remainder there. At the first covering row persist remaining demand positive for Inward and negative otherwise. Remove later indices and save ignoring links only if later entries exist. Zero demand leaves entries intact.

**Conditions**

- Positive demand drives the loop. Removal requires a truthy stopping index below the number of entries.
- The caller runs this only for a draft bundle whose parent voucher is new and marked `is_return`.

**Steps**

1. Resolve the stock quantity and use its magnitude as demand.
2. Walk allocations, consuming whole rows until the final required quantity fits.
3. Resize that row and remove later entries if any.

**Edge cases**

- When the required quantity exceeds what the entries hold, the scan restarts with the remainder, so the first entry large enough for the remainder is cut to it and every later entry is removed; the quantity comparison that follows then refuses the voucher.
- Removing entries saves the whole bundle, which runs its validation again; trimming the last entry only writes that quantity.

**Porting notes**

- Demand above capacity causes another scan. Empty or all-zero rows with positive demand can prevent termination.

**Evidence** [serial_and_batch_bundle.py L1403–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1403-L1430) `SerialandBatchBundle.reset_qty`; [serial_and_batch_bundle.py L1166–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1166-L1167) `SerialandBatchBundle.set_serial_and_batch_values`

---

<a id="e-stk-serial-170"></a>

### E-STK-SERIAL-170 · Convert voucher quantity to stock units

`calculation` · trigger `called-by:SerialandBatchBundle.validate_quantity` · applies to Serial and Batch Bundle · confidence high

Default to qty unless a field was requested. Force `consumed_qty` on Subcontracting Receipt Supplied Item and `transfer_qty` on Stock Entry Detail. Invoice items replace qty with `stock_qty`. For ordinary qty prefer a truthy `stock_qty`. Convert rejected quantity by the factor and otherwise return the selected floating value.

**Conditions**

- Row type overrides the caller as specified. Only `rejected_qty` is multiplied.

**Edge cases**

- A requested field such as `current_qty` or a row type not listed is used unconverted.

**Formula**

Rejected stock units = floating `rejected_qty` × floating `conversion_factor`, using one for a falsy factor.

**Evidence** [serial_and_batch_bundle.py L1586–1597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1586-L1597) `SerialandBatchBundle.get_qty_field`; [serial_and_batch_bundle.py L1432–1440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1432-L1440) `SerialandBatchBundle.get_row_qty`; [stock_controller.py L1405–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1405-L1415) `StockController.set_serial_and_batch_bundle`

---

<a id="e-stk-serial-171"></a>

### E-STK-SERIAL-171 · Compare allocated and required magnitudes

`validation` · trigger `called-by:SerialandBatchBundle.set_serial_and_batch_values` · applies to Serial and Batch Bundle · confidence high

The bundle total and the voucher row quantity are each rounded at the row field's precision, their magnitudes are compared, and a gap greater than 0.01 refuses the operation. The gap itself is not rounded before the comparison.

**Conditions**

- The absolute gap between rounded magnitudes exceeds 0.01.

**Refused when**

- Report the formatted allocated and requested quantities with item, bundle and voucher on a larger discrepancy.

**Edge cases**

- Because the gap is not rounded, binary floating point can make a gap of nominally 0.01 compare as slightly greater than 0.01, so the exact boundary is not reliably accepted.

**Porting notes**

- A decimal implementation must decide whether to reproduce the floating point behaviour at the boundary.

**Evidence** [serial_and_batch_bundle.py L1442–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1442-L1461) `SerialandBatchBundle.validate_quantity`

---

<a id="e-stk-serial-172"></a>

### E-STK-SERIAL-172 · Match transfer source rates

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_inward_transaction` · applies to Serial and Batch Bundle · confidence high

Without detail or with serial-specific pricing disabled return no overrides. Find live Outward bundles for the voucher type, detail and item, using only submitted ones if any exist. With matches and a nonnull per-unit transfer cost map every child by serial and batch pair to its augmented rate. Later duplicate keys overwrite.

**Conditions**

- A detail, enabled pricing, matching bundles and a transfer cost including zero are required.

**Settings**

- Item `use_serial_no_wise_valuation` off blocks serialized overrides.

**Edge cases**

- The outward bundles are matched on voucher type and detail reference, not on voucher number.
- The entries are read without ordering, weighting or rounding; duplicate serial and batch pairs keep whichever rate is read last.

**Formula**

Transfer rate = floating `incoming_rate` + `added_cost_per_unit`.

**Evidence** [serial_and_batch_bundle.py L1463–1499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1463-L1499) `SerialandBatchBundle.get_transfer_rates`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

**Tests cited** `TestSerialandBatchBundle.test_transfer_saves_entry_rates_with_one_update_per_rate`

---

<a id="e-stk-serial-173"></a>

### E-STK-SERIAL-173 · Allocate transfer charges

`calculation` · trigger `called-by:SerialandBatchBundle.get_transfer_rates` · applies to Serial and Batch Bundle · confidence high

Stock Entry requires a source warehouse and spreads additional cost over transfer units. Delivery Note or Sales Invoice with a target warehouse adds zero. Purchase Receipt or Purchase Invoice requires a row with `from_warehouse` and allocates landed cost only to accepted stock with nonzero quantity. Rejected or zero purchase quantities add zero. Unsupported or nontransfer rows return null.

**Conditions**

- A transfer warehouse is present for the relevant type. Only purchase rows guard the divisor.

**Formula**

Stock Entry adds `additional_cost` / `transfer_qty`. Eligible purchases add `landed_cost_voucher_amount` / `stock_qty`.

**Evidence** [serial_and_batch_bundle.py L1501–1536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1501-L1536) `SerialandBatchBundle.get_transfer_added_cost_per_unit`

**Tests cited** `TestSerialandBatchBundle.test_transfer_saves_entry_rates_with_one_update_per_rate`

---

<a id="e-stk-serial-174"></a>

### E-STK-SERIAL-174 · Restore consumed material prices

`integration` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_inward_transaction` · applies to Serial and Batch Bundle · confidence high

For a Subcontracting Receipt supplied detail load its parent. Require a return linked to its original. Skip Standard Cost and rows with `return_qty_from_rejected_warehouse` and a populated warehouse equal to the original rejected warehouse. Match the referenced original receipt item and raw material. Across the original and other submitted returns process consumption before positive movements in supplied-row and entry order. For each serial and batch pair retain the first negative movement rate, returning a rate map irrespective of remaining quantity. A missing supplied row or match yields an empty map.

**Conditions**

- A supplied detail, return, nonrejected item and nonstandard method are required.

**Evidence** [serial_and_batch_bundle.py L1538–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1538-L1565) `SerialandBatchBundle.get_subcontracting_return_rates`; [subcontracting_controller.py L230–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L230-L231) `SubcontractingController.is_subcontracting_receipt_return`; [sales_and_purchase_return.py L1444–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1444-L1450) `is_rejected_subcontracting_return`; [subcontracting_controller.py L379–438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L379-L438) `SubcontractingController.get_consumed_serial_batches`; [subcontracting_controller.py L517–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L517-L536) `SubcontractingController.get_rejected_return_rows`

---

<a id="e-stk-serial-175"></a>

### E-STK-SERIAL-175 · Convert transit rate to stock units

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_inward_transaction` · applies to Serial and Batch Bundle · confidence high

Use a supplied row with a truthy sales rate, else retrieve the rate and conversion factor for the linked detail. Return zero if either link is missing on fallback. Default an absent or zero floating conversion factor to one.

**Conditions**

- Fallback requires voucher number and detail when the row or its sales rate is absent.

**Edge cases**

- A zero result leaves the previously chosen base rate in place for rejected transit material.

**Formula**

Transit unit cost = floating `sales_incoming_rate` / (floating `conversion_factor` or one).

**Evidence** [serial_and_batch_bundle.py L1567–1584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1567-L1584) `SerialandBatchBundle.get_transit_rate`; [serial_and_batch_bundle.py L1078–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1078-L1083) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`

---

<a id="e-stk-serial-176"></a>

### E-STK-SERIAL-176 · Align row direction

`state` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Negate positive quantities for Outward and negative quantities for Inward. Other signs and directions keep their quantities. Mark `is_outward` one only for Outward and zero otherwise.

**Conditions**

- Sign correction requires a direction and an opposing quantity sign.

**Evidence** [serial_and_batch_bundle.py L1599–1606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1599-L1606) `SerialandBatchBundle.set_is_outward`

**Tests cited** `TestSerialandBatchBundleLogic.test_calculate_total_qty_normalizes_and_signs`

---

<a id="e-stk-serial-177"></a>

### E-STK-SERIAL-177 · Propagate warehouse edits

`state` · trigger `validate; api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.SerialandBatchBundle.set_warehouse; client (when the header warehouse is changed to a non-empty value)` · applies to Serial and Batch Bundle · confidence high

Every entry whose warehouse differs from the bundle header warehouse takes the header warehouse; matching entries are untouched and the method itself writes nothing to the database. It runs during bundle validation and is also exposed to the form, which calls it when a non-empty header warehouse is chosen and then refreshes the entry grid.

**Conditions**

- Child and parent warehouses differ.

**Evidence** [serial_and_batch_bundle.py L1609–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1609-L1612) `SerialandBatchBundle.set_warehouse`; [serial_and_batch_bundle.py L152–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L152-L152) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.js L28–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L28-L37) `<module>`

---

<a id="e-stk-serial-178"></a>

### E-STK-SERIAL-178 · Recompute bundle totals

`calculation` · trigger `validate; called-by:SerialandBatchBundle.set_serial_and_batch_values; called-by: stock ledger replay and bundle rate updates; called-by: Stock Reconciliation and transfer bundle construction` · applies to Serial and Batch Bundle · confidence high

Total quantity, total amount and average rate are reset to zero. Each entry's value difference is recalculated as its quantity times its numeric incoming rate, and the signed quantities and values are summed without rounding. The average rate is total amount divided by total quantity and stays zero when the total quantity is zero. With saving, only the three header fields are written, without changing the modification time; the recalculated entry values are not saved by this method.

**Conditions**

- Only nonzero `total_qty` permits division. Persistence requires save.

**Formula**

`stock_value_difference` = qty × `incoming_rate`. `total_amount` = sum of these products. `avg_rate` = `total_amount` / `total_qty` when defined.

**Evidence** [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`, `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-179"></a>

### E-STK-SERIAL-179 · Determine outgoing rate eligibility

`integration` · trigger `no caller found in the searched sources` · applies to Serial and Batch Bundle · confidence high

Without serial tracking or entries return no value and without voucher references return false. For purchase invoice or receipt return the voucher's return flag, for sales invoice or delivery its inverse. Stock Entry qualifies only for Material Receipt. Other types have no result.

**Conditions**

- Serials, entries and both voucher references are required for a type decision.

**Edge cases**

- A Stock Entry with purpose Material Receipt is reported as outgoing although it receives stock.

**Open questions**

- No caller of this method was found in the searched sources.

**Evidence** [serial_and_batch_bundle.py L1640–1654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1640-L1654) `SerialandBatchBundle.calculate_outgoing_rate`

---

<a id="e-stk-serial-180"></a>

### E-STK-SERIAL-180 · Require a tracked item

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

When `item_code` is present require at least one of `has_serial_no` and `has_batch_no`. A missing item bypasses this particular guard.

**Conditions**

- The item is populated and both flags are false.

**Refused when**

- When an item is supplied with both tracking flags off, refuse the allocation and identify the untracked item.

**Evidence** [serial_and_batch_bundle.py L1656–1659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1656-L1659) `SerialandBatchBundle.validate_serial_and_batch_no`

---

<a id="e-stk-serial-181"></a>

### E-STK-SERIAL-181 · Require batch quantity

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

An entry with a batch number, no serial number and an empty or zero quantity refuses the bundle. The one exception is an Inward Stock Reconciliation bundle, where the entry is skipped entirely: it gets no mandatory identifier check and its batch is not included in the item ownership check.

**Conditions**

- Quantity is falsy, `batch_no` present and `serial_no` absent, except inward reconciliation.

**Refused when**

- For a nonexempt empty quantity identify the row and batch and request quantity.

**Evidence** [serial_and_batch_bundle.py L1665–1674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1665-L1674) `SerialandBatchBundle.validate_serial_and_batch_no`; [serial_and_batch_bundle.py L1692–1705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1692-L1705) `SerialandBatchBundle.validate_serial_and_batch_no`

---

<a id="e-stk-serial-182"></a>

### E-STK-SERIAL-182 · Require each tracked identifier

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

For each remaining row require a serial under serial tracking and a batch under batch tracking. Joint tracking requires both in that order.

**Conditions**

- The row has passed the quantity check without being skipped under [E-STK-SERIAL-181](/kb/rules/e-stk-serial-2/#e-stk-serial-181). The `has_serial_no` flag requires a serial and the `has_batch_no` flag requires a batch.

**Refused when**

- If a required serial is missing, identify row and item and request the serial.
- If a required batch is missing, identify row and item and request the batch.

**Evidence** [serial_and_batch_bundle.py L1676–1690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1676-L1690) `SerialandBatchBundle.validate_serial_and_batch_no`

---

<a id="e-stk-serial-183"></a>

### E-STK-SERIAL-183 · Verify master item ownership

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Collect populated serials and distinct batches. For each nonempty collection query existing masters for a different item, serials first. These mismatch queries alone do not detect missing masters.

**Conditions**

- Only populated identifiers with existing mismatching masters fail.

**Refused when**

- List serials belonging to other items and identify the expected item.
- List batches belonging to other items and identify the expected item.

**Edge cases**

- An entry skipped under [E-STK-SERIAL-181](/kb/rules/e-stk-serial-2/#e-stk-serial-181) contributes nothing to these checks.
- The checks run during validation for every transaction direction.

**Evidence** [serial_and_batch_bundle.py L1692–1708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1692-L1708) `SerialandBatchBundle.validate_serial_and_batch_no`; [serial_and_batch_bundle.py L1726–1739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1726-L1739) `SerialandBatchBundle.validate_incorrect_serial_nos`; [serial_and_batch_bundle.py L1741–1752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1741-L1752) `SerialandBatchBundle.validate_incorrect_batch_nos`

**Tests cited** `TestSerialandBatchBundle.test_serial_and_batch_item_refuses_a_batch_of_another_item`

---

<a id="e-stk-serial-184"></a>

### E-STK-SERIAL-184 · Verify serial to batch membership

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

For outward pairs keep the first batch per serial. Fetch master batches and compare only populated stored batches. A missing master batch bypasses this check.

**Conditions**

- Outward, both identifiers present and stored batch truthy.

**Refused when**

- A mismatching batch is rejected with serial and batch identified.

**Evidence** [serial_and_batch_bundle.py L1698–1708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1698-L1708) `SerialandBatchBundle.validate_serial_and_batch_no`; [serial_and_batch_bundle.py L1710–1724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1710-L1724) `SerialandBatchBundle.validate_serial_batch_no`

**Tests cited** `TestSerialandBatchBundle.test_batch_not_belong_to_serial_no`

---

<a id="e-stk-serial-185"></a>

### E-STK-SERIAL-185 · Enforce within-bundle uniqueness

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Count every populated serial and separately count batches on rows without serials. Check serial counts first. The same batch can appear on different serialized rows.

**Conditions**

- An identifier occurs more than once in its respective collection.

**Refused when**

- Report the first repeated serial.
- Report the first repeated batch among nonserialized rows.

**Evidence** [serial_and_batch_bundle.py L1888–1907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1888-L1907) `SerialandBatchBundle.validate_duplicate_serial_and_batch_no`

**Tests cited** `TestSerialandBatchBundle.test_batch_duplicate_entry`, `TestSerialandBatchBundle.test_serial_no_duplicate_entry`, `TestSerialandBatchBundleLogic.test_duplicate_serial_no_in_entries_is_rejected`, `TestSerialandBatchBundleLogic.test_duplicate_batch_no_in_entries_is_rejected`

---

<a id="e-stk-serial-186"></a>

### E-STK-SERIAL-186 · Check returned serial subset

`validation` · trigger `before_submit` · applies to Serial and Batch Bundle · confidence high

Before submitting a bundle that carries a return reference (`returned_against`), a Purchase Receipt, Purchase Invoice, Sales Invoice or Delivery Note bundle of a serialized item is compared with the one original item row that the reference names. The original serial numbers are read from that row's bundle when it has one, otherwise parsed from the row's serial number text, whatever the sign of the original quantities. When that list is non-empty, every current serial number must belong to it. Items with both serial and batch tracking are checked on serial numbers only.

**Conditions**

- Supported voucher, return reference, original row, serial tracking and nonempty original serials are required.

**Refused when**

- When a current serial number is not in the original row's set, the submission is refused; the message lists the original serial numbers, not the offending one.

**Edge cases**

- An original row without serial numbers skips the check.
- The reference is filled from the returned row's link to the original row (`return_ref_field`), so a row without that link is not checked.

**Evidence** [serial_and_batch_bundle.py L1754–1779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1754-L1779) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1877–1886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1877-L1886) `SerialandBatchBundle.get_orignal_document_data`; [serial_and_batch_bundle.py L1790–1794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1790-L1794) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1141–1152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1141-L1152) `SerialandBatchBundle.set_serial_and_batch_values`

---

<a id="e-stk-serial-187"></a>

### E-STK-SERIAL-187 · Check returned batch subset against positive original quantities

`validation` · trigger `before_submit` · applies to Serial and Batch Bundle · confidence high

Before submitting a return bundle of a batch item without serial numbers, the batches of the original item row named by `returned_against` are collected. They come from the row's bundle, as one quantity per batch where a later entry of the same batch replaces an earlier one and the sign is kept, or else from the row's direct batch and stock quantity. Only batches with a quantity above zero are kept, and the current batches must be a subset of them only when something is kept. A delivered bundle holds negative quantities, so for a Delivery Note or Sales Invoice return whose original row has a bundle nothing is kept and this check does not restrict the batches. A received bundle holds positive quantities, so purchase returns are restricted.

**Conditions**

- Purchase Receipt, Purchase Invoice, Sales Invoice or Delivery Note has an original item row and batch tracking without serial tracking.

**Refused when**

- When a current batch is outside the non-empty set of original batches with positive quantity, the submission is refused and the message lists those batches.

**Edge cases**

- An original row with neither a bundle nor a batch number but a positive stock quantity yields a set holding only an empty value, so a batch return fails while the message is being built, with a type error rather than the intended refusal.
- The sales return quantity limit is enforced separately ([E-STK-SERIAL-189](/kb/rules/e-stk-serial-2/#e-stk-serial-189)).

**Porting notes**

- The skip for delivered originals follows from the sign filter; decide whether to reproduce it.

**Evidence** [serial_and_batch_bundle.py L1754–1773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1754-L1773) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1774–1775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1774-L1775) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1781–1788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1781-L1788) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1796–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1796-L1800) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1877–1886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1877-L1886) `SerialandBatchBundle.get_orignal_document_data`; [serial_batch_bundle.py L721–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L721-L738) `get_batches_from_bundle`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-188"></a>

### E-STK-SERIAL-188 · Compute remaining return allowance

`calculation` · trigger `called-by:SerialandBatchBundle.validate_returned_batch_qty` · applies to Serial and Batch Bundle · confidence high

Read the original bundle's grouped quantities or fall back to the original direct batch and stock quantity. Take magnitudes for populated keys and stop without original data or batches. Subtract summed absolute submitted entries from other details referencing the original on submitted return parents. An absent key starts at zero.

**Conditions**

- Other returns must be submitted with `is_return` equal to one. Exclude the current detail.

**Edge cases**

- Original quantities are summed per batch before the magnitude is taken.
- A return made only with direct batch fields and no bundle is not counted, because the query joins entries through the row's bundle.
- Other rows of the current return count once their entries and the voucher are submitted.
- A batch returned but never delivered gets a negative allowance.

**Formula**

Remaining per batch = absolute delivered units − sum of absolute prior return quantities.

**Evidence** [serial_and_batch_bundle.py L1837–1854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1837-L1854) `SerialandBatchBundle.get_batch_qty_left_to_return`; [serial_and_batch_bundle.py L1856–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1856-L1875) `SerialandBatchBundle.get_returned_batch_qty`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`

---

<a id="e-stk-serial-189"></a>

### E-STK-SERIAL-189 · Limit sales batch returns

`validation` · trigger `before_submit` · applies to Serial and Batch Bundle · confidence high

For Inward batch-only Delivery Note or Sales Invoice obtain the original row from `dn_detail` or `sales_invoice_item` respectively. Skip absent original or empty allowance map. Compare each populated batch's absolute quantity and remaining allowance after rounding both to header quantity precision. Missing batch allowance becomes zero.

**Conditions**

- Inward without serial tracking, batch tracking and supported original sales detail with a nonempty map.

**Refused when**

- If requested quantity exceeds allowance, identify row and batch and show the remaining allowance floored at zero.

**Edge cases**

- The check depends only on the row's link to the original row, not on the parent being flagged as a return or on `returned_against`.
- Each entry is compared on its own against the batch allowance.
- When the original row yields no batch, nothing is checked.

**Evidence** [serial_and_batch_bundle.py L1802–1835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1802-L1835) `SerialandBatchBundle.validate_returned_batch_qty`; [serial_and_batch_bundle.py L1151–1152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1151-L1152) `SerialandBatchBundle.set_serial_and_batch_values`

---

<a id="e-stk-serial-190"></a>

### E-STK-SERIAL-190 · Choose the child persistence path

`state` · trigger `called-by:Document.update_children` · applies to Serial and Batch Bundle · confidence high

For entries try the grouped snapshot update. When it succeeds stop. For any other field or failed eligibility use the inherited child-table update.

**Conditions**

- The field must be entries and the grouped updater must return true to bypass ordinary saving.

**Evidence** [serial_and_batch_bundle.py L1909–1913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1909-L1913) `SerialandBatchBundle.update_child_table`

**Tests cited** `TestSerialandBatchBundle.test_bundle_submit_updates_entries_in_one_query`, `TestSerialandBatchBundle.test_saving_draft_bundle_keeps_changed_and_removed_entries`

---

<a id="e-stk-serial-191"></a>

### E-STK-SERIAL-191 · Remove ledger references

`state` · trigger `before_cancel` · applies to Serial and Batch Bundle · confidence high

Before cancelling the bundle set the link on every Stock Ledger Entry referencing its name to null. No ledger status filter is applied.

**Conditions**

- Only ledger rows with this bundle link are modified.

**Evidence** [serial_and_batch_bundle.py L1915–1916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1915-L1916) `SerialandBatchBundle.before_cancel`; [serial_and_batch_bundle.py L1918–1922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1918-L1922) `SerialandBatchBundle.delink_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`

---

<a id="e-stk-serial-192"></a>

### E-STK-SERIAL-192 · Resolve bundle voucher table

`integration` · trigger `called-by: the return price lookup, the receipt and transfer pricing and the voucher delink routine of the bundle` · applies to Serial and Batch Bundle · confidence high

Job Card has no table here. Use Asset Capitalization Stock Item, Asset Repair Consumed Item, Packed Item and Stock Entry Detail for Asset Capitalization, Asset Repair, Quotation and Stock Entry respectively. Otherwise append Item to the voucher type.

**Conditions**

- The voucher type determines whether the resolver returns no table, a special table or the conventional item table.

**Evidence** [serial_and_batch_bundle.py L1925–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1925-L1940) `SerialandBatchBundle.child_table`

---

<a id="e-stk-serial-193"></a>

### E-STK-SERIAL-193 · Remove voucher row links

`state` · trigger `on_trash` · applies to Serial and Batch Bundle · confidence high

When a bundle is trashed, draft voucher rows that link it are found through the ordinary link, and also through the current link for Stock Reconciliation and the rejected link for Purchase Receipt. For a Subcontracting Receipt whose detail is not a regular receipt item, the supplied item table is used. On each matched row the current link is cleared when populated, otherwise the rejected link when populated, and then the ordinary link is cleared in every case. When no Delivery Note row matches, the Packed Item named by the detail is cleared, or else the packed rows of that parent detail that hold this bundle.

**Conditions**

- Ordinary matches require draft status. Delivery fallback requires no matches and has no draft filter.

**Edge cases**

- The clearing does not test which link matched: trashing the ordinary bundle of a row also clears its populated current or rejected link, and trashing the current or rejected bundle also clears the ordinary link, even though those links name other bundles.
- Rejected links of Purchase Invoice and Subcontracting Receipt rows are not searched.
- Sales Invoice has no packed-row fallback.

**Open questions**

- For a Job Card bundle the table resolver returns nothing and the effect on this query was not established.

**Evidence** [serial_and_batch_bundle.py L1942–1992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1942-L1992) `SerialandBatchBundle.delink_refernce_from_voucher`; [serial_and_batch_bundle.py L1925–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1925-L1940) `SerialandBatchBundle.child_table`

**Tests cited** `TestSerialandBatchBundle.test_auto_delete_draft_serial_and_batch_bundle`

---

<a id="e-stk-serial-194"></a>

### E-STK-SERIAL-194 · Delete bundle references in order

`state` · trigger `on_trash` · applies to Serial and Batch Bundle · confidence high

On deletion enforce voucher status first, then delink voucher children. Clear both batch source fields for batches referencing this bundle by type and name. Other sources survive.

**Conditions**

- Only matching `reference_doctype` and `reference_name` are cleared.

**Evidence** [serial_and_batch_bundle.py L1994–2002](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1994-L2002) `SerialandBatchBundle.delink_reference_from_batch`; [serial_and_batch_bundle.py L2412–2415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2412-L2415) `SerialandBatchBundle.on_trash`

**Tests cited** `TestSerialandBatchBundle.test_auto_delete_draft_serial_and_batch_bundle`

---

<a id="e-stk-serial-195"></a>

### E-STK-SERIAL-195 · Sequence submission prerequisites

`validation` · trigger `before_submit` · applies to Serial and Batch Bundle · confidence high

Check joint submission, then require `voucher_no` regardless of bypass flags. Validate returned identifiers and batch allowances before copying child details and assigning master sources.

**Conditions**

- The bundle is being submitted.

**Steps**

1. Verify submission linkage and require a voucher number.
2. Check return identifiers and allowances.
3. Copy header data to children and establish original sources.

**Refused when**

- Refuse an absent voucher number and require one.

**Evidence** [serial_and_batch_bundle.py L2008–2014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2008-L2014) `SerialandBatchBundle.before_submit`; [serial_and_batch_bundle.py L2004–2006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2004-L2006) `SerialandBatchBundle.validate_serial_and_batch_data`

**Tests cited** `TestSerialandBatchBundleLogic.test_voucher_no_is_mandatory`

---

<a id="e-stk-serial-196"></a>

### E-STK-SERIAL-196 · Require posting with the voucher

`validation` · trigger `before_submit` · applies to Serial and Batch Bundle · confidence high

For a named already submitted voucher require a noncancelled ledger linking its number and this bundle. Skip when `ignore_voucher_validation` is set, outside stock directions or for Installation Note, Job Card, Maintenance Schedule, Pick List or POS Invoice.

**Conditions**

- Inward or Outward, no bypass, named submitted nonexempt voucher.

**Refused when**

- If the ledger match is absent, explain that the named bundle must be posted by its voucher.

**Evidence** [serial_and_batch_bundle.py L2016–2040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2016-L2040) `SerialandBatchBundle.validate_submitted_with_its_voucher`

**Tests cited** `TestSerialandBatchBundle.test_bundle_cannot_be_submitted_apart_from_its_voucher`

---

<a id="e-stk-serial-197"></a>

### E-STK-SERIAL-197 · Require submitted children

`validation` · trigger `on_submit` · applies to Serial and Batch Bundle · confidence high

Check every child has submitted status before serial inventory and batch quantity checks. Only after all pass continue to those inventory checks in order.

**Conditions**

- Submission checks all rows against docstatus one.

**Refused when**

- If any status differs, identify the row and bundle and require submitted status.

**Evidence** [serial_and_batch_bundle.py L2042–2045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2042-L2045) `SerialandBatchBundle.on_submit`; [serial_and_batch_bundle.py L2047–2054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2047-L2054) `SerialandBatchBundle.validate_docstatus`

**Tests cited** `TestSerialandBatchBundleLogic.test_validate_docstatus_rejects_unsubmitted_entries`

---

<a id="e-stk-serial-198"></a>

### E-STK-SERIAL-198 · Copy child posting data

`state` · trigger `validate; before_submit` · applies to Serial and Batch Bundle · confidence high

For each entry, the warehouse, `posting_datetime`, `voucher_type`, `voucher_no`, `voucher_detail_no`, `type_of_transaction` and `item_code` are copied from the bundle header whenever the entry's value is empty or different. Equal values are left untouched. This runs at the end of every validation that is not of Maintenance type, and again before submission.

**Conditions**

- Each assignment requires a missing or different child value.

**Evidence** [serial_and_batch_bundle.py L2056–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2056-L2068) `SerialandBatchBundle.set_child_details`; [serial_and_batch_bundle.py L133–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L133-L134) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L157-L158) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.py L2008–2014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2008-L2014) `SerialandBatchBundle.before_submit`

**Tests cited** `TestSerialandBatchBundle.test_bundle_submit_updates_entries_in_one_query`

---

<a id="e-stk-serial-199"></a>

### E-STK-SERIAL-199 · Record original stock source

`state` · trigger `before_submit` · applies to Serial and Batch Bundle, Batch, Serial No · confidence high

Skip ignored tracking validation, untracked items and nonpositive total quantity. For each tracked kind write voucher type and number on the listed masters only where `reference_name` is null. Also store the date of `posting_datetime` on serials.

**Conditions**

- `ignore_validate_serial_batch` is off, `total_qty` is positive, the corresponding tracking flag is on and source name is null.

**Edge cases**

- The total is negative for an outgoing bundle, so only incoming stock establishes a master's source voucher.
- The masters are updated directly, without their modification time changing.

**Evidence** [serial_and_batch_bundle.py L2070–2099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2070-L2099) `SerialandBatchBundle.set_source_document_no`

**Tests cited** `TestSerialandBatchBundle.test_reference_voucher_on_cancel`

---

<a id="e-stk-serial-200"></a>

### E-STK-SERIAL-200 · Revalidate inventory on ledger delinking

`validation` · trigger `called-by:SerialBatchBundle.delink_serial_and_batch_bundle` · applies to Serial and Batch Bundle · confidence high

When a stock ledger entry is cancelled and its bundle links are removed, the bundle checks later movements in cancellation mode and then the current batch stock of its item and warehouse. Current stock comes from the automatic batch availability routine with negative balances kept, so expired and disabled batches can be left out and reservations are deducted ([E-STK-SERIAL-255](/kb/rules/e-stk-serial-3/#e-stk-serial-255), [E-STK-SERIAL-260](/kb/rules/e-stk-serial-3/#e-stk-serial-260)). Quantities are summed per batch across the returned rows. A negative total for one of the bundle's batches refuses the cancellation. An Inward bundle then also runs the future batch balance check.

**Conditions**

- Current inventory checks require batch tracking, at least one populated batch and nonempty availability results. Skip any requested lot absent from the result.
- The aggregate must be negative to reach the failure branch. The detailed deficit check also requires the floating value to be negative.
- Only Inward adds the final future quantity check.

**Steps**

1. Check later uses in cancellation mode.
2. Request automatic availability for the item, warehouse and selected batches with negative quantities enabled.
3. Sum by batch and check each selected batch present in the result.
4. Run future balance validation when cancelling an Inward allocation.

**Refused when**

- If the floating balance is negative, report the batch, item, deficit and warehouse unless an Outward Stock Reconciliation has a named detail whose absolute quantity equals the absolute deficit.
- If any negative total reaches the next check, including a deficit exempted above, refuse cancellation and identify the unavailable batch and warehouse.

**Edge cases**

- Neither the batch nor the Stock Settings negative-stock switches are consulted by the current-stock refusal.
- A batch of the bundle that the availability result does not list is not checked.

**Evidence** [serial_and_batch_bundle.py L2101–2107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2101-L2107) `SerialandBatchBundle.validate_serial_and_batch_inventory`; [serial_and_batch_bundle.py L2109–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2109-L2141) `SerialandBatchBundle.validate_batch_inventory`; [serial_and_batch_bundle.py L941–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L941-L948) `SerialandBatchBundle.validate_negative_batch`; [serial_and_batch_bundle.py L950–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L950-L962) `SerialandBatchBundle.is_stock_reco_for_valuation_adjustment`; [serial_and_batch_bundle.py L3132–3137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3132-L3137) `get_available_batches_qty`; [serial_batch_bundle.py L504–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L504-L516) `SerialBatchBundle.delink_serial_and_batch_bundle`; [serial_and_batch_bundle.py L4062–4065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4062-L4065) `get_available_batches`; [serial_and_batch_bundle.py L3866–3876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3866-L3876) `get_auto_batch_nos`

**Tests cited** `TestSerialandBatchBundle.test_cancelling_backdated_inward_cannot_make_future_batch_stock_negative`

---

<a id="e-stk-serial-201"></a>

### E-STK-SERIAL-201 · Route outward balance checks

`state` · trigger `on_cancel` · applies to Serial and Batch Bundle · confidence high

On cancellation the bundle validates voucher status, checks batch quantity and then releases source references. The batch quantity check runs on submission and cancellation for Outward bundles only, and replays future batch balances. It is skipped for every Stock Reconciliation bundle and for a Stock Entry bundle while it is being submitted, because the voucher checks those after posting its ledger ([E-STK-SERIAL-334](/kb/rules/e-stk-serial-3/#e-stk-serial-334)). A Stock Entry bundle being cancelled is checked here.

**Conditions**

- Outward, outside Stock Reconciliation and outside Stock Entry with docstatus one.

**Edge cases**

- The Stock Entry exemption tests submitted status only, so it does not apply on cancellation.

**Evidence** [serial_and_batch_bundle.py L2143–2146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2143-L2146) `SerialandBatchBundle.on_cancel`; [serial_and_batch_bundle.py L2148–2152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2148-L2152) `SerialandBatchBundle.validate_batch_quantity`; [serial_and_batch_bundle.py L2154–2159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2154-L2159) `SerialandBatchBundle.is_checked_by_voucher`

**Tests cited** `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`, `TestSerialandBatchBundle.test_cancelling_backdated_inward_cannot_make_future_batch_stock_negative`, `TestSerialandBatchBundle.test_backdated_repack_of_a_batch_into_itself`

---

<a id="e-stk-serial-202"></a>

### E-STK-SERIAL-202 · Release matching receipt sources

`state` · trigger `on_cancel` · applies to Serial and Batch Bundle, Batch, Serial No · confidence high

For positive total quantity clear matching master reference type and name for each tracked kind on cancellation. Serial masters must also match the posting date and lose that date. Leave unrelated or later references intact.

**Conditions**

- Positive quantity, applicable tracking, listed identifier and matching voucher type and number are required. Serial dates must match too.

**Evidence** [serial_and_batch_bundle.py L2173–2208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2173-L2208) `SerialandBatchBundle.remove_source_document_no`

**Tests cited** `TestSerialandBatchBundle.test_reference_voucher_on_cancel`

---

<a id="e-stk-serial-203"></a>

### E-STK-SERIAL-203 · Enforce batch shortage policy

`validation` · trigger `called-by:SerialandBatchBundle.validate_future_batch_quantity; called-by:SerialandBatchBundle.get_batchwise_available_qty` · applies to Serial and Batch Bundle · confidence high

For tracked batches compare each final available balance, default zero, at entry quantity precision against zero. The shortage handler allows a batch override first and otherwise the global option. It includes the offending posting timestamp when provided by the running check.

**Conditions**

- A rounded negative balance with neither local nor global permission triggers refusal.

**Settings**

- Batch `allow_negative_stock_for_batch` or Stock Settings `allow_negative_stock_for_batch` permits this shortage.

**Refused when**

- If a balance rounded at the entry quantity precision is negative and neither the batch nor Stock Settings allows negative stock for batches, a negative stock error (`NegativeStockError`) names the batch, item, warehouse, the movement time when known and the absolute rounded shortfall, and warns that allowing negative stock can distort valuation.

**Edge cases**

- The permission is tested only when a shortfall is found, and no other negative-stock setting is consulted.
- The final check over the bundle's entries uses the balance after all movements and reports no time.

**Evidence** [serial_and_batch_bundle.py L2161–2171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2161-L2171) `SerialandBatchBundle.validate_future_batch_quantity`; [serial_and_batch_bundle.py L2210–2239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2210-L2239) `SerialandBatchBundle.throw_negative_batch`; [serial_and_batch_bundle.py L2964–2974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2964-L2974) `allow_negative_stock_for_batch`; [serial_and_batch_bundle.py L2256–2261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2256-L2261) `SerialandBatchBundle.get_batchwise_available_qty`

**Tests cited** `TestSerialandBatchBundle.test_backdated_outward_cannot_make_future_batch_stock_negative`, `TestSerialandBatchBundle.test_cancelling_backdated_inward_cannot_make_future_batch_stock_negative`

---

<a id="e-stk-serial-204"></a>

### E-STK-SERIAL-204 · Replay future batch movements

`calculation` · trigger `called-by:SerialandBatchBundle.validate_future_batch_quantity` · applies to Serial and Batch Bundle · confidence high

Seed balances before the posting timestamp. Combine bundle then direct movements, sorting ascending by posting timestamp and creation. Accumulate unrounded floating quantities, checking each result rounded at entry quantity precision. Send negative results at or after the boundary to the shortage handler with the row time. With no boundary check all rows. Return final balances.

**Conditions**

- A movement is checked if there is no posting boundary or its posting timestamp is at or after that boundary. Only a negative rounded intermediate balance reaches the shortage handler in [E-STK-SERIAL-203](/kb/rules/e-stk-serial-2/#e-stk-serial-203).

**Steps**

1. Aggregate earlier stock by batch.
2. Combine both movement streams in ledger order.
3. Apply each signed movement and test the rounded balance at that instant.

**Refused when**

- When an intermediate deficit is prohibited under [E-STK-SERIAL-203](/kb/rules/e-stk-serial-2/#e-stk-serial-203), report the shortage at that movement's time even if later stock recovers.

**Edge cases**

- On submission the bundle's own submitted entries are part of the replay.
- Movements are ordered by posting time and then creation time, using the ledger entry's creation time for bundle rows ([E-STK-SERIAL-208](/kb/rules/e-stk-serial-2/#e-stk-serial-208)).

**Formula**

Running balance per batch = prior balance or zero plus floating row qty.

**Evidence** [serial_and_batch_bundle.py L2241–2263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2241-L2263) `SerialandBatchBundle.get_batchwise_available_qty`

**Tests cited** `TestSerialandBatchBundle.test_historical_negative_batch_stock_does_not_block_outward`, `TestSerialandBatchBundle.test_backdated_outward_cannot_make_future_batch_stock_negative`, `TestSerialandBatchBundle.test_cancelling_backdated_inward_cannot_make_future_batch_stock_negative`, `TestSerialandBatchBundle.test_batch_quantity_check_follows_ledger_order`

---

<a id="e-stk-serial-205"></a>

### E-STK-SERIAL-205 · Seed pre-posting balances

`calculation` · trigger `called-by:SerialandBatchBundle.get_batchwise_available_qty` · applies to Serial and Batch Bundle · confidence high

Without a timestamp start empty. Otherwise group eligible children and direct stock rows strictly before posting separately by batch and add both aggregates as floats. Request aggregate update locks only on MariaDB.

**Conditions**

- A posting timestamp exists. Database type controls aggregate locking.

**Formula**

Opening units = sum of child qty + sum of direct `actual_qty` per batch.

**Evidence** [serial_and_batch_bundle.py L2265–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2265-L2287) `SerialandBatchBundle.get_batchwise_qty_before`

**Tests cited** `TestSerialandBatchBundle.test_historical_negative_batch_stock_does_not_block_outward`, `TestSerialandBatchBundle.test_batch_quantity_check_follows_ledger_order`

---

<a id="e-stk-serial-206"></a>

### E-STK-SERIAL-206 · Select direct movements for replay

`integration` · trigger `called-by:SerialandBatchBundle.get_batchwise_available_qty` · applies to Serial and Batch Bundle · confidence high

For distinct populated bundle batches select submitted live direct ledger rows in the same item and warehouse with nonnull batch and null bundle. Return actual quantity, batch, timestamp and creation, applying an inclusive lower bound when given. Lock by default.

**Conditions**

- Only direct rows qualify. `for_update` controls locks.

**Evidence** [serial_and_batch_bundle.py L2289–2300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2289-L2300) `SerialandBatchBundle.get_available_qty_from_stock_ledger`; [serial_and_batch_bundle.py L2302–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2302-L2316) `SerialandBatchBundle.get_stock_ledger_batch_query`; [serial_and_batch_bundle.py L2368–2369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2368-L2369) `SerialandBatchBundle.get_unique_batch_nos`

**Tests cited** `TestSerialandBatchBundle.test_batch_quantity_queries_list_each_batch_once`, `TestSerialandBatchBundle.test_batch_quantity_check_follows_ledger_order`

---

<a id="e-stk-serial-207"></a>

### E-STK-SERIAL-207 · Select bundle movements for replay

`integration` · trigger `called-by:SerialandBatchBundle.get_batchwise_available_qty` · applies to Serial and Batch Bundle · confidence high

Select submitted noncancelled Inward or Outward children of the same item and warehouse and distinct requested batch set excluding Pick List. Lock by default. With a timestamp require posting at or after it. Return batch, quantity, timestamps and parent and correct creation using ledger history.

**Conditions**

- Only populated batch keys are requested. `for_update` controls locks.

**Evidence** [serial_and_batch_bundle.py L2318–2332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2318-L2332) `SerialandBatchBundle.get_available_qty_from_sabb`; [serial_and_batch_bundle.py L2352–2366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2352-L2366) `SerialandBatchBundle.get_sabb_batch_query`; [serial_and_batch_bundle.py L2368–2369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2368-L2369) `SerialandBatchBundle.get_unique_batch_nos`

**Tests cited** `TestSerialandBatchBundle.test_batch_quantity_queries_list_each_batch_once`, `TestSerialandBatchBundle.test_batch_quantity_check_follows_ledger_order`

---

<a id="e-stk-serial-208"></a>

### E-STK-SERIAL-208 · Use ledger creation for movement order

`state` · trigger `called-by:SerialandBatchBundle.get_available_qty_from_sabb` · applies to Serial and Batch Bundle · confidence high

For nonempty results lock live ledger rows for their distinct parents. Replace child creation in memory with ledger creation where found, retaining child creation otherwise.

**Conditions**

- Matching ledger rows are not cancelled. No query runs for empty entries.

**Evidence** [serial_and_batch_bundle.py L2334–2350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2334-L2350) `SerialandBatchBundle.set_ledger_creation`

**Tests cited** `TestSerialandBatchBundle.test_batch_quantity_check_follows_ledger_order`

---

<a id="e-stk-serial-209"></a>

### E-STK-SERIAL-209 · Prevent detaching an active submitted voucher

`validation` · trigger `on_cancel; on_trash` · applies to Serial and Batch Bundle · confidence high

Skip already marked cancellations and POS Invoice. Resolve the usual voucher Item table except Asset Capitalization Stock Item, Asset Repair Consumed Item and Stock Entry Detail. Missing regular Delivery Note or Sales Invoice items use Packed Item and missing regular subcontracting receipt items use the supplied table. Require the linked voucher to be cancelled first only if submitted and its named detail exists.

**Conditions**

- The bundle is not marked `is_cancelled`, voucher is submitted and non-POS and the supplied detail exists in the resolved table.

**Refused when**

- For an existing linked row on a submitted voucher, request cancellation of that voucher first.

**Edge cases**

- A bundle whose voucher is submitted but which has no detail reference, or whose detail row no longer exists, is not refused.

**Evidence** [serial_and_batch_bundle.py L2371–2410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2371-L2410) `SerialandBatchBundle.validate_voucher_no_docstatus`; [serial_and_batch_bundle.py L2412–2415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2412-L2415) `SerialandBatchBundle.on_trash`; [serial_and_batch_bundle.py L2143–2146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2143-L2146) `SerialandBatchBundle.on_cancel`

**Tests cited** `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`

---

<a id="e-stk-serial-210"></a>

### E-STK-SERIAL-210 · Replace entries from uploaded or entered data

`state` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.SerialandBatchBundle.add_serial_batch; client (the form button that creates serial or batch numbers)` · applies to Serial and Batch Bundle · confidence high

The method parses a text payload and reads identifiers from the attached file (`csv_file`) when one is given, otherwise from the typed serial numbers. When serial rows result they replace all entries; otherwise batch rows replace them; when neither results, the entries are left alone. The method does not save the bundle. Typed input can produce serial rows only, so batch rows come from a file. The form offers this only on a draft Inward bundle that has an item.

**Conditions**

- A file takes precedence over typed data.
- The form requires a file when file import is ticked, and a serial item needs either a file or typed serial numbers.

**Edge cases**

- With both serial and batch columns in a file, the serial rows, which carry their batch and quantity, are the ones used.
- Missing serial or batch records are created while the input is read, even though the bundle is not saved.

**Evidence** [serial_and_batch_bundle.py L2418–2434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2418-L2434) `SerialandBatchBundle.add_serial_batch`; [serial_and_batch_bundle.js L48–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L48-L60) `<module>`; [serial_and_batch_bundle.js L126–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.js#L126-L134) `<module>`; [serial_and_batch_bundle.py L2503–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2503-L2507) `get_serial_batch_from_csv`; [serial_and_batch_bundle.py L2559–2574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2559-L2574) `get_serial_batch_from_data`

---

<a id="e-stk-serial-211"></a>

### E-STK-SERIAL-211 · Delete bundle children directly

`state` · trigger `no caller found in the searched sources` · applies to Serial and Batch Bundle · confidence high

Delete every stored entry whose parent is this bundle and empty the in-memory entries list. The deletion has no status or direction guard.

**Conditions**

- The parent name matches.

**Open questions**

- No caller of this method was found in the searched sources.

**Evidence** [serial_and_batch_bundle.py L2436–2441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2436-L2441) `SerialandBatchBundle.delete_serial_batch_entries`

---

<a id="e-stk-serial-212"></a>

### E-STK-SERIAL-212 · Download an allocation template

`integration` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.download_blank_csv_template` · applies to Serial and Batch Bundle · confidence high

Parse string content as JSON. Send the supplied content as one CSV row followed by two empty rows with base filename `serial_and_batch_bundle`.

**Conditions**

- Only string content needs decoding.

**Evidence** [serial_and_batch_bundle.py L2445–2455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2445-L2455) `download_blank_csv_template`

---

<a id="e-stk-serial-213"></a>

### E-STK-SERIAL-213 · Upload tracking data

`permission` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.upload_csv_file` · applies to Serial and Batch Bundle · confidence high

Uploading a tracking file first requires permission to select Item. The file is then read for the requested item, which also creates any missing serial number and batch records, and the parsed serial and batch lists are returned as `serial_nos` and `batch_nos`. No bundle is changed.

**Conditions**

- The caller has Item selection access.

**Refused when**

- Without selection permission refuse the upload.

**Evidence** [serial_and_batch_bundle.py L2459–2468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2459-L2468) `upload_csv_file`; [serial_and_batch_bundle.py L2503–2509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2503-L2509) `get_serial_batch_from_csv`

---

<a id="e-stk-serial-214"></a>

### E-STK-SERIAL-214 · Resolve a downloadable CSV and create masters

`integration` · trigger `called-by:upload_csv_file; called-by:SerialandBatchBundle.add_serial_batch` · applies to Serial and Batch Bundle · confidence high

No file path yields two empty lists. Otherwise find the first downloadable File for the URL across attachments and require CSV type. Parse its content then create missing serials before missing batches for nonempty groups. Return both parsed groups.

**Conditions**

- A supplied path requires an accessible File of CSV type. Only nonempty groups trigger creation.

**Steps**

1. Find a downloadable file and verify its type.
2. Parse both collections and create missing masters in serial then batch order.
3. Return both original collections.

**Refused when**

- When no downloadable match exists, alert that the path was not found and raise a missing file error.
- For a non-CSV file, identify the file and raise a validation error.

**Evidence** [serial_and_batch_bundle.py L2471–2509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2471-L2509) `get_serial_batch_from_csv`; [utils.py L485–498](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/file/utils.py#L485-L498) `find_file_by_url`; [serial_and_batch_bundle.py L2423–2424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2423-L2424) `SerialandBatchBundle.add_serial_batch`

---

<a id="e-stk-serial-215"></a>

### E-STK-SERIAL-215 · Interpret tracking CSV columns

`integration` · trigger `called-by:get_serial_batch_from_csv` · applies to Serial and Batch Bundle · confidence high

Recognize Serial No only in the first header cell and Batch No in either of the first two. Skip the header and rows with an empty first cell. Serial-only data uses trimmed first cell and quantity one. Joint data uses trimmed serial and batch then raw third-cell quantity, emitting both serial and batch rows. Batch-only uses trimmed first cell and raw second-cell quantity. Unknown headers yield empty groups.

**Conditions**

- Exact header labels select modes. Rows require a truthy first cell.

**Edge cases**

- There is no explicit width check on data rows.

**Evidence** [serial_and_batch_bundle.py L2512–2556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2512-L2556) `parse_csv_file_to_get_serial_batch`

---

<a id="e-stk-serial-216"></a>

### E-STK-SERIAL-216 · Parse manual serial input

`integration` · trigger `called-by:SerialandBatchBundle.add_serial_batch; called-by:create_serial_nos` · applies to Serial and Batch Bundle · confidence high

Pass lists through as given. For text split at commas and newlines, trim and omit blanks. Turn nonempty tokens into unit serial rows and request creation when input was supplied. Return just serial rows in serial-only response mode, otherwise pair them with an empty batch list.

**Conditions**

- The `serial_nos` field controls creation. The internal serial-only flag controls response shape.

**Evidence** [serial_and_batch_bundle.py L2559–2574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2559-L2574) `get_serial_batch_from_data`; [serial_and_batch_bundle.py L4500–4504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4500-L4504) `parse_serial_nos`; [serial_and_batch_bundle.py L2425–2426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2425-L2426) `SerialandBatchBundle.add_serial_batch`

**Tests cited** `TestSerialandBatchBundleLogic.test_parse_serial_nos_splits_and_trims`

---

<a id="e-stk-serial-217"></a>

### E-STK-SERIAL-217 · Create serial rows by request

`permission` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.create_serial_nos` · applies to Serial and Batch Bundle · confidence high

Require Item selection, invoke manual entry processing with serial-only response enabled and return its serial list. No batch data is returned.

**Conditions**

- The requester has Item selection rights.

**Refused when**

- Deny without Item selection.

**Evidence** [serial_and_batch_bundle.py L2578–2589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2578-L2589) `create_serial_nos`

---

<a id="e-stk-serial-218"></a>

### E-STK-SERIAL-218 · Insert inactive serial masters on import

`state` · trigger `called-by:get_serial_batch_from_data; called-by:get_serial_batch_from_csv` · applies to Serial and Batch Bundle, Serial No · confidence high

Trim populated serial names, remove duplicates and existing masters, and return early when none remain. Require bundle creation rights before bulk inserting the remaining names as both identifier and name, with current timestamps, session owner and modifier, cached item code, name, description and warranty days or zero. Set Inactive and alert success. No warehouse or company is supplied here.

**Conditions**

- At least one distinct new name remains and bundle creation is permitted.

**Refused when**

- If any new serial needs creation without bundle create access, refuse.

**Edge cases**

- The new serial record gets no batch link, even when the file names a batch for it.

**Porting notes**

- Direct insertion omits the required company field of the document form.

**Evidence** [serial_and_batch_bundle.py L2592–2643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2592-L2643) `make_serial_nos`; [serial_and_batch_bundle.py L2503–2504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2503-L2504) `get_serial_batch_from_csv`

---

<a id="e-stk-serial-219"></a>

### E-STK-SERIAL-219 · Insert batch masters on import

`state` · trigger `called-by:get_serial_batch_from_csv` · applies to Serial and Batch Bundle, Batch · confidence high

Remove empty, duplicate and existing batch identifiers. Stop when none remain. Require bundle creation permission and recheck existence for each candidate. Bulk insert identifiers as both name and `batch_id`, using session ownership, current timestamps, cached item, name, description and stock unit. Force `use_batchwise_valuation` on and alert success.

**Conditions**

- At least one new batch remains and the user has bundle creation rights. Existing names are skipped again before insertion.

**Refused when**

- Deny missing bundle create permission if new batches are required.

**Porting notes**

- Direct insertion does not run normal manufacture, expiry or valuation defaults.

**Evidence** [serial_and_batch_bundle.py L2646–2700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2646-L2700) `make_batch_nos`

---

<a id="e-stk-serial-220"></a>

### E-STK-SERIAL-220 · Search eligible items

`integration` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.item_query` · applies to Serial and Batch Bundle · confidence high

Use sanitized search input and a permission-aware Item list. Select enabled items with serial or batch tracking and optionally require the name to contain the search text using a wildcard pattern. Return name and `item_name` pairs without forwarding the supplied pagination or other filters.

**Conditions**

- disabled is zero and either tracking flag equals one. A nonempty search adds a name filter.

**Evidence** [serial_and_batch_bundle.py L2705–2717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2705-L2717) `item_query`

---

<a id="e-stk-serial-221"></a>

### E-STK-SERIAL-221 · Fence ledger reading by parent and identifiers

`permission` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

Require bundle selection. Translate child parent restrictions to header name restrictions, then list permitted bundles and return empty if none. Fetch ledger rows for those names. With no user restrictions return all, else discard rows whose populated Batch or Serial No falls outside user permissions, including nonexistent targets.

**Conditions**

- Selection permission is required. Per-identifier filtering runs only if the user has restrictions.

**Steps**

1. Check selection rights and resolve visible parents.
2. Fetch entries for the allowed names.
3. Apply user restrictions to populated identifiers.

**Refused when**

- Refuse the entire request without bundle selection rights.

**Edge cases**

- The second read passes only the permitted names, so it is restricted to draft and submitted bundles; asking for cancelled status (2) therefore returns nothing.

**Evidence** [serial_and_batch_bundle.py L2721–2759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2721-L2759) `get_serial_batch_ledgers`; [__init__.py L240–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L258) `_is_within_user_permissions`; [serial_and_batch_bundle.py L2804–2810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2804-L2810) `get_filters_for_bundle`

**Tests cited** `TestSerialandBatchBundleUserPermissions.test_get_serial_batch_ledgers_hides_entries_outside_batch_fence`, `TestSerialandBatchBundleUserPermissions.test_get_serial_batch_ledgers_skips_bundles_outside_company_fence`, `TestSerialandBatchBundleUserPermissions.test_get_serial_batch_ledgers_unfenced_stock_user_sees_every_entry`

---

<a id="e-stk-serial-222"></a>

### E-STK-SERIAL-222 · Read allocation ledger columns

`integration` · trigger `called-by:get_serial_batch_ledgers; called-by: other availability helpers in the same module that read submitted bundle entries` · applies to Serial and Batch Bundle · confidence high

Use the bundle filters to fetch header item, child qty, warehouse, batch, serial and entry name aliased as `child_row`. Include the header name only when no child row argument is supplied. Order by child index.

**Conditions**

- The optional `child_row` argument suppresses header name.

**Evidence** [serial_and_batch_bundle.py L2762–2784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2762-L2784) `_get_serial_batch_ledgers`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-223"></a>

### E-STK-SERIAL-223 · Construct allocation lookup restrictions

`integration` · trigger `called-by:_get_serial_batch_ledgers; called-by:get_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

Always exclude cancelled headers. Parse string child rows. Without explicit name, a resolved child reference fixes header name and removes the voucher-number filter. Add populated item and remaining voucher filters. Falsy docstatus including numeric zero selects drafts and submitted records. Use membership for status or parent lists and equality for scalars. A truthy name restricts child parent.

**Conditions**

- Reference inference requires `child_row` without name. Supplied values determine optional filters.

**Evidence** [serial_and_batch_bundle.py L2787–2821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2787-L2821) `get_filters_for_bundle`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-224"></a>

### E-STK-SERIAL-224 · Find a returned voucher's allocation

`integration` · trigger `called-by:get_filters_for_bundle` · applies to Serial and Batch Bundle · confidence high

Only negative `rejected_qty` for rejected rows or negative qty otherwise qualifies. Read the original row via `sales_invoice_item`, `dn_detail`, `purchase_receipt_item`, `purchase_invoice_item`, `pos_invoice_item` or `subcontracting_receipt_item` on the corresponding sales invoice, delivery, purchase receipt, purchase invoice, POS or subcontract receipt item. Fetch its rejected link for `is_rejected` or `return_qty_from_rejected_warehouse` and ordinary link otherwise. Unsupported types return nothing.

**Conditions**

- Negative selected quantity and supported child type are required.

**Evidence** [serial_and_batch_bundle.py L2824–2841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2824-L2841) `get_reference_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-225"></a>

### E-STK-SERIAL-225 · Authenticate direct row edits

`permission` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.add_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

Decode child, entries and parent inputs. Under `do_not_save` convert child type and name to strings and require a table with `serial_and_batch_bundle`. Load stored owner and bundle fields including rejection when supported and require write on that persisted parent. Use stored links for routing. Otherwise use supplied row links.

**Conditions**

- Stored-row authorization runs only for `do_not_save`.

**Refused when**

- Refuse a type that is not a child table or lacks the bundle field.
- Deny an absent or unwritable stored parent.

**Edge cases**

- An empty child row name leaves no stored parent, and the write check on an empty name is refused.
- Only the bundle links are taken from the stored row; item, warehouse and the other values of a new bundle still come from the request.
- The selection dialog calls this method without `do_not_save`.

**Evidence** [serial_and_batch_bundle.py L2845–2880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2845-L2880) `add_serial_batch_ledgers`; [__init__.py L215–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L215-L233) `_is_permitted`

**Tests cited** `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_non_string_bundle_never_touches_an_existing_bundle`, `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_filter_bundle_name_rewrites_nothing_as_administrator`, `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_do_not_save_refuses_the_stored_row_and_bundle`

---

<a id="e-stk-serial-226"></a>

### E-STK-SERIAL-226 · Authorize bundle selection for writes

`permission` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.add_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

Choose rejected link when the child is rejected and ordinary otherwise. Coerce it to a string and update only if that bundle exists. Require write on the selected record using the explicit permission guard under `do_not_save` and a document permission check otherwise. Create for a missing target and return the result.

**Conditions**

- A matching existing name requires bundle write permission. The child rejection flag selects the field.

**Refused when**

- Refuse existing bundle edits without write permission in either mode.

**Edge cases**

- The creation branch adds no explicit permission test of its own here; the framework's save rules apply.

**Evidence** [serial_and_batch_bundle.py L2882–2898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2882-L2898) `add_serial_batch_ledgers`

**Tests cited** `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_refuses_bundle_outside_company_fence`, `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_non_string_bundle_never_touches_an_existing_bundle`, `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_filter_bundle_name_rewrites_nothing_as_administrator`, `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_do_not_save_refuses_the_stored_row_and_bundle`

---

<a id="e-stk-serial-227"></a>

### E-STK-SERIAL-227 · Default selector bundle header

`defaulting` · trigger `called-by:add_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

Use explicit warehouse or the rejected or ordinary child warehouse as applicable. For Stock Entry fall back to source then target. Set voucher type from child parent type, item and rejection from child, direction from transaction rules and company from parent. Combine parent posting date and time, defaulting each missing component independently to today or current time. Parse string components and convert duration to time of day.

**Conditions**

- Stock Entry alone uses source and target fallback. Missing timestamp components use current values.

**Edge cases**

- The new bundle is given no voucher number or voucher detail by this routine.

**Evidence** [serial_and_batch_bundle.py L2901–2925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2901-L2925) `create_serial_batch_no_ledgers`; [serial_and_batch_bundle.py L2958–2961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2958-L2961) `combine_datetime`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

**Tests cited** `TestSerialandBatchBundle.test_serial_and_batch_bundle_company`

---

<a id="e-stk-serial-228"></a>

### E-STK-SERIAL-228 · Save selector-created rows

`state` · trigger `called-by:add_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

When the first entry has a serial number but no batch and the item tracks batches, one new batch is created for the item, ignoring the caller's batch permissions, and is used for every entry without its own batch. Each entry is appended with the bundle's warehouse, the supplied serial number and a signed quantity. The bundle is saved, a confirmation is shown and the bundle is returned. In `do_not_save` mode it is still saved and its name is written to the child row's `serial_and_batch_bundle` field.

**Conditions**

- Default creation tests the first entry only. Direct linking requires `do_not_save`.

**Edge cases**

- An empty entry collection has no first-row guard.
- In `do_not_save` mode a rejected row is also linked through the ordinary field, not the rejected one.

**Formula**

Initial qty = (floating row quantity or one) × positive one for Inward or negative one otherwise.

**Evidence** [serial_and_batch_bundle.py L2927–2955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2927-L2955) `create_serial_batch_no_ledgers`; [serial_and_batch_bundle.py L2977–2986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2977-L2986) `get_batch`; [batch.py L478–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L478-L482) `make_batch`

**Tests cited** `TestSerialandBatchBundle.test_serial_and_batch_bundle_company`, `TestSerialandBatchBundle.test_amended_material_receipt_rate_after_batch_selection`

---

<a id="e-stk-serial-229"></a>

### E-STK-SERIAL-229 · Derive selector transaction direction

`defaulting` · trigger `called-by:create_serial_batch_no_ledgers; called-by: StockController when it builds bundles from voucher rows` · applies to Serial and Batch Bundle · confidence high

Start from child direction. Stock Entry forces Outward with source warehouse and Inward otherwise. Without a direction default to Outward except Purchase Receipt and Purchase Invoice default Inward. Subcontracting Receipt forces Inward for its receipt item and Outward otherwise. Reconciliation forces Inward. Finally non-Stock Entry returns force Inward except purchase receipts, purchase invoices and subcontract receipt items force Outward.

**Conditions**

- Stock Entry ignores `is_return`. Other return overrides run last.

**Evidence** [serial_and_batch_bundle.py L2989–3014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2989-L3014) `get_type_of_transaction`; [stock_controller.py L893–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L893-L893) `<module>`

**Tests cited** `TestSerialandBatchBundleLogic.test_get_type_of_transaction_derives_direction`

---

<a id="e-stk-serial-230"></a>

### E-STK-SERIAL-230 · Replace editable selector entries

`state` · trigger `called-by:add_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

Require bundle write and reject submitted targets. Set detail from child and combine parent posting components defaulting independently to current values. Prefer explicit warehouse over header, clear entries, append serial and batch rows with explicit warehouse or row warehouse. Save bypassing further permission checks, alert update and return the bundle.

**Conditions**

- The user has write rights and the bundle is not submitted.

**Refused when**

- Refuse missing bundle write rights.
- If docstatus is one, explain submitted entries cannot be modified.

**Edge cases**

- The direction and item of the stored bundle are kept, and no default batch is created on update.
- Validation during the save then sets every entry to the header warehouse.

**Formula**

Initial qty = (floating input qty or one) × positive one for Inward or negative one otherwise.

**Evidence** [serial_and_batch_bundle.py L3017–3051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3017-L3051) `update_serial_batch_no_ledgers`; [serial_and_batch_bundle.py L152–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L152-L152) `SerialandBatchBundle.validate`

**Tests cited** `TestSerialandBatchBundle.test_submitted_bundle_entries_cannot_be_mutated`

---

<a id="e-stk-serial-231"></a>

### E-STK-SERIAL-231 · Join incoming allocation history

`integration` · trigger `no caller found in the searched sources` · applies to Serial and Batch Bundle · confidence high

Join stock ledgers to bundle entries by parent for the specified ledger item and warehouse, requiring `is_outward` zero. Restrict populated serial and batch subsets when supplied and require positive ledger movement only for `fetch_incoming_rate`. Return serial, location, batch, quantity, incoming rate and detail. No cancellation predicate is added.

**Conditions**

- The supplied subsets and incoming flag add optional conditions.

**Open questions**

- No caller of this function was found in the searched sources.

**Evidence** [serial_and_batch_bundle.py L3054–3088](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3054-L3088) `get_serial_and_batch_ledger`

---

<a id="e-stk-serial-232"></a>

### E-STK-SERIAL-232 · Authorize automatic selection

`permission` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.get_auto_data` · applies to Serial and Batch Bundle · confidence high

Require selection of the specified Item and of a supplied warehouse. List all visible warehouses with no limit. If their count equals the database count use normal selection, else use warehouse-restricted selection.

**Conditions**

- Every request requires item access. A specified warehouse requires access too.

**Refused when**

- Reject a forbidden item.
- Reject a forbidden warehouse.

**Evidence** [serial_and_batch_bundle.py L3092–3102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3092-L3102) `get_auto_data`

**Tests cited** `TestBatchPickerPermissions.test_get_auto_data_fills_quantity_from_allowed_warehouses`, `TestBatchPickerPermissions.test_batch_pickers_check_item_permission`

---

<a id="e-stk-serial-233"></a>

### E-STK-SERIAL-233 · Dispatch selector requests

`integration` · trigger `called-by:get_auto_data; called-by:get_auto_data_rows_in_warehouses` · applies to Serial and Batch Bundle · confidence high

Integer serial tracking takes priority over batch tracking. For either use reservation-specific retrieval with `scio_detail`, otherwise use ordinary serial availability or automatic batch selection. Neither flag yields no result.

**Conditions**

- Tracking flags are integer-converted and reservation routing requires `scio_detail`.

**Evidence** [serial_and_batch_bundle.py L3105–3109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3105-L3109) `get_auto_data_rows`; [serial_and_batch_bundle.py L3120–3122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3120-L3122) `get_auto_data_rows_in_warehouses`

**Tests cited** `TestBatchPickerPermissions.test_get_auto_data_fills_quantity_from_allowed_warehouses`

---

<a id="e-stk-serial-234"></a>

### E-STK-SERIAL-234 · Allocate from permitted warehouses first

`integration` · trigger `called-by:get_auto_data` · applies to Serial and Batch Bundle · confidence high

A user who cannot see every warehouse gets nothing when no warehouse is visible. For an ordinary serial request the warehouse defaults to the whole visible list, the availability query keeps the requested quantity, and rows outside visible warehouses are removed. For other requests the requested quantity is set aside and set to zero in the query, rows are restricted to visible warehouses, and then the first whole number of serial rows or a batch allocation in row order ([E-STK-SERIAL-259](/kb/rules/e-stk-serial-3/#e-stk-serial-259)) is taken. A zero or empty quantity returns all restricted rows.

**Conditions**

- A restricted warehouse set applies. Ordinary serial mode requires no `scio_detail`. Other modes allocate after filtering.

**Evidence** [serial_and_batch_bundle.py L3112–3129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3112-L3129) `get_auto_data_rows_in_warehouses`

**Tests cited** `TestBatchPickerPermissions.test_get_auto_data_fills_quantity_from_allowed_warehouses`

---

<a id="e-stk-serial-235"></a>

### E-STK-SERIAL-235 · Aggregate availability across warehouses

`calculation` · trigger `called-by:SerialandBatchBundle.validate_serial_and_batch_inventory` · applies to Serial and Batch Bundle · confidence high

Group returned batches by `batch_no` without warehouse separation. Accumulate all quantities in a floating map defaulting to zero.

**Formula**

Available per batch = sum of matching qty.

**Evidence** [serial_and_batch_bundle.py L3132–3137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3132-L3137) `get_available_batches_qty`

**Tests cited** `TestSerialandBatchBundleLogic.test_get_available_batches_qty_aggregates_by_batch`

---

<a id="e-stk-serial-236"></a>

### E-STK-SERIAL-236 · Initialize serial availability

`defaulting` · trigger `called-by:get_auto_data_rows, get_auto_data_rows_in_warehouses, SerialandBatchBundle.validate_serial_nos_inventory, SerialandBatchBundle.validate_serial_nos_duplicate, get_serial_nos_for_outward, get_available_serial_nos_to_reserve, get_stock_balance, StockReconciliation and subcontracting auto-fill` · applies to Serial and Batch Bundle · confidence high

Before serial numbers are picked, the lookup prepares what it will read and how it will sort. It selects the serial number (`name`, returned as `serial_no`) and `warehouse`, plus `batch_no` when the caller sets `has_batch_no`. The sort field is `creation`, also for LIFO, but it is `amc_expiry_date` when `based_on` is Expiry. When the caller gives a `posting_date` without a `posting_datetime`, the two date and time values are combined into `posting_datetime`. The candidates are Serial No records of the item. Unless `ignore_warehouse` is set, a candidate must have a non-empty warehouse, narrowed to the listed warehouses or the one warehouse when the caller supplies it. With `ignore_warehouse` the master records are not filtered by warehouse at all. Stock reservations are not looked up when `ignore_reserved_stock` is set.

**Conditions**

- Warehouse restrictions apply unless ignored. Timestamp synthesis requires `posting_date` without `posting_datetime`.

**Edge cases**

- A caller that passes a `posting_date` without a `posting_time` passes an empty time to the combining helper, which does not supply a default for it.

**Evidence** [serial_and_batch_bundle.py L3140–3165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3165) `get_available_serial_nos`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

**Tests cited** `TestSerialandBatchBundle.test_expiry_picks_serials_of_the_batch_that_expires_first`

---

<a id="e-stk-serial-237"></a>

### E-STK-SERIAL-237 · Prioritize the voucher's reserved serials

`integration` · trigger `called-by:get_auto_data_rows, get_auto_data_rows_in_warehouses, SerialandBatchBundle.validate_serial_nos_inventory, SerialandBatchBundle.validate_serial_nos_duplicate, get_serial_nos_for_outward, get_available_serial_nos_to_reserve, get_stock_balance, StockReconciliation and subcontracting auto-fill` · applies to Serial and Batch Bundle · confidence high

When outstanding reservations exist for the item, the lookup first works out which of them belong to the current document. For a Delivery Note or Sales Invoice with a `sales_order_item`, that row is the only reference; otherwise the references are resolved from the voucher ([E-STK-SERIAL-245](/kb/rules/e-stk-serial-3/#e-stk-serial-245)). If the document owns reserved serials, the ones the caller has not excluded are returned first, filtered by the warehouse, item and batch filters and sorted and limited like any other pick. When they cover the integer requested quantity, the result ends there. Otherwise the lookup runs again for the shortfall, with `pick_reserved_items` turned off and with both the caller's exclusions and all own reserved serials excluded, and appends that result. When the document owns none (or priority picking is off), serials reserved by other documents are added to the exclusion list.

**Conditions**

- Reservation lookup must be enabled and return entries. Priority requires matching reserved serials. Recursion requires positive `pending_qty`.

**Steps**

1. Resolve the current voucher's reservation references.
2. Filter the priority candidates and calculate uncovered demand.
3. Fill only the positive shortfall with priority turned off.

**Edge cases**

- The priority serials are not checked against stock history at `posting_datetime` and are not reduced by serials held in POS invoices; only the caller's `ignore_serial_nos` removes them before the master filters apply.
- A requested quantity of zero or none makes the shortfall non-positive, so a document that owns reserved serials receives only those reserved serials.

**Formula**

`pending_qty` = integer requested qty − count selected.

**Evidence** [serial_and_batch_bundle.py L3165–3197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3165-L3197) `get_available_serial_nos`; [serial_and_batch_bundle.py L3267–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3267-L3276) `get_reserved_serial_nos_in_stock`; [serial_and_batch_bundle.py L3151–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3151-L3152) `get_available_serial_nos`

**Tests cited** `TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos`

---

<a id="e-stk-serial-238"></a>

### E-STK-SERIAL-238 · Resolve serial inclusion and exclusion

`integration` · trigger `called-by:get_auto_data_rows, get_auto_data_rows_in_warehouses, SerialandBatchBundle.validate_serial_nos_inventory, SerialandBatchBundle.validate_serial_nos_duplicate, get_serial_nos_for_outward, get_available_serial_nos_to_reserve, get_stock_balance, StockReconciliation and subcontracting auto-fill` · applies to Serial and Batch Bundle · confidence high

After reservations, the lookup decides which names the Serial No query may return. Unless `for_stock_levels` is set, serials held by unconsolidated POS invoices are added to the exclusions, and the caller's `ignore_serial_nos` are added and the list deduplicated. If the batch filter leaves no eligible batch, nothing is returned. With a `posting_datetime`, a non-zero integer quantity and no `serial_nos` or `serial_no` filter, the paged historical selection is used ([E-STK-SERIAL-239](/kb/rules/e-stk-serial-2/#e-stk-serial-239)). Any other request with a `posting_datetime` is limited to the serials in stock at that time, minus the exclusions, and returns nothing when there are none. Without a timestamp, a request with `check_serial_nos` and a serial list is limited to that list minus the exclusions and returns nothing if none remain. Otherwise, if there are exclusions they are the only name filter and a supplied `serial_nos` list is ignored; only with no exclusions does the list restrict the query.

**Conditions**

- `for_stock_levels` suppresses POS exclusions independently of the reservation switch. A singular or plural serial filter disables historical paging.

**Evidence** [serial_and_batch_bundle.py L3199–3236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3199-L3236) `get_available_serial_nos`; [serial_and_batch_bundle.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3239-L3240) `has_serial_no_filter`

**Tests cited** `TestSerialandBatchBundle.test_serial_availability_at_posting_cutoff`, `TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos`

---

<a id="e-stk-serial-239"></a>

### E-STK-SERIAL-239 · Page serial masters against historical stock

`integration` · trigger `called-by:get_available_serial_nos` · applies to Serial and Batch Bundle · confidence high

For a timestamped request without a serial filter, the stock ledger movements are read once, and nothing is returned if there are none. The ordered Serial No records are then read in pages starting at offset zero, with a first page size equal to the larger of the integer quantity and 500. Each page is checked against the movements to see which of its serials were in stock, and those are kept in page order. The offset advances by the page size, the page size doubles, and this repeats until enough serials are found or a page is empty. Only the first requested number is returned, so fewer are returned when stock is short.

**Conditions**

- Historical paging is used for timestamped demand without explicit serial restrictions.

**Steps**

1. Load historical movements once.
2. Check each ordered page against the movement balances.
3. Double the page size while demand remains and return the requested prefix.

**Edge cases**

- Candidates still have to pass the current master filters (warehouse unless ignored, batch), so a serial that was in stock at the posting time but has since left the warehouse is not offered unless `ignore_warehouse` is set.

**Porting notes**

- Every page is read through the query that locks its rows for update, so a long search locks all the scanned serial records and not only the returned ones.

**Evidence** [serial_and_batch_bundle.py L3243–3264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3243-L3264) `get_serial_nos_in_stock_on`; [serial_and_batch_bundle.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L50-L50) `<module>`; [serial_and_batch_bundle.py L3154–3163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3154-L3163) `get_available_serial_nos`; [serial_and_batch_bundle.py L3302–3302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3302-L3302) `get_serial_nos_based_on_filters`

**Tests cited** `TestSerialNo.test_backdated_auto_fetch_skips_serial_nos_out_of_stock_then`

---

<a id="e-stk-serial-240"></a>

### E-STK-SERIAL-240 · Limit serial selection to eligible batches

`integration` · trigger `called-by:get_available_serial_nos` · applies to Serial and Batch Bundle · confidence high

A caller may restrict serial selection to certain batches through `batches`. When none are given, no batch filter is added. Unless `include_expired_batches` is set, only those Batch records are kept whose `expiry_date` is empty or on or after the reference date, which is `expiry_from`, else the date of `posting_datetime`, else today. If none survive, the selection returns nothing. Otherwise the serials are limited to the surviving batches. This check does not look at whether a batch is disabled.

**Conditions**

- A batch filter was supplied and expiration applies unless explicitly bypassed.

**Evidence** [serial_and_batch_bundle.py L3279–3290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3279-L3290) `set_batch_filter`; [serial_and_batch_bundle.py L3372–3386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3372-L3386) `get_non_expired_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`; [data.py L119–129](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L129) `getdate`

**Tests cited** `TestBatch.test_backdated_delivery_picks_serials_of_a_batch_that_expired_after_its_posting_date`, `TestBatch.test_resized_material_issue_keeps_serials_of_an_expired_batch`

---
