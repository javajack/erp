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

### E-STK-SERIAL-121 · Lock and change total batch stock

`state` · trigger `called-by:StockController.make_sl_entries` · applies to Stock Ledger Entry, Serial and Batch Bundle, Batch · confidence high

After ledger creation and before reservation checks skip empty voucher totals. For each batch read `batch_qty` under update lock or use zero if absent. Add the delta rounded at Batch quantity precision, reversing its sign for cancellation. Unless `via_landed_cost_voucher` stop before writing a negative result. Otherwise persist the new balance.

**Conditions**

- Deltas exist. docstatus equal to two reverses the sign. Negative validation is skipped for landed cost processing.

**Refused when**

- A prohibited negative result identifies batch and balance and suggests recounting then receiving more stock if necessary.

**Formula**

New `batch_qty` = locked floating quantity + rounded delta × (negative one on cancellation, positive one otherwise).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| other | Positive batch movements increase the master balance. | Negative movements decrease the master balance. | Rounded quantity in batch units, with no monetary entry. | Subtract the signed rounded voucher delta on cancellation. |

**Evidence** [serial_batch_bundle.py L1777–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1777-L1790) `update_batch_qty`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [serial_batch_bundle.py L1793–1798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1793-L1798) `get_batch_current_qty`; [serial_batch_bundle.py L1801–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1801-L1808) `throw_negative_batch_validation`

**Tests cited** `TestBatch.test_batch_negative_stock_error`, `TestBatch.test_total_batch_qty`

---

<a id="e-stk-serial-122"></a>

### E-STK-SERIAL-122 · Extract tracking identifiers from a voucher item

`integration` · trigger `called-by:get_entered_serial_nos_and_batch` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

With a bundle, collect distinct nonempty serials and batches separately in encountered order. Without one parse direct serial text when present and wrap the direct batch in a singleton list when present. Missing values yield empty lists.

**Conditions**

- A bundle takes precedence even if it has no rows.

**Evidence** [serial_batch_bundle.py L1834–1856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1834-L1856) `get_serial_batch_list_from_item`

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

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Collect populated serial names and query their masters for warehouse inequality. A returned mismatch blocks outward use. There is no direct status predicate.

**Conditions**

- Outside submission, the bundle is serialized and Outward with a named voucher other than Stock Reconciliation.

**Refused when**

- If any warehouse differs, list affected serials as unavailable, issued or elsewhere.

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

For serialized Outward use populated serials or the reconciliation validation subset. Query availability for item and warehouse in checking mode with voucher type, number and detail. POS Invoice ignores its own voucher and reconciliation passes voucher number and posting time. Map requested results to warehouses and check each serial. A missing or different warehouse prompts a reservation lookup.

**Conditions**

- Serial tracking, Outward and a nonempty validation set are required. Only unavailable serials trigger reservation diagnosis.

**Refused when**

- If reserved, identify stock location, reserving document and reservation and suggest another serial or releasing it.
- If unavailable without reservation, report the serial missing from the warehouse.

**Evidence** [serial_and_batch_bundle.py L306–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L306-L370) `SerialandBatchBundle.validate_serial_nos_inventory`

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

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Check other submitted uncancelled Inward bundles with the same voucher type, number and detail. Look for any requested serial on their children, stopping at one hit. Skip empty serial sets.

**Conditions**

- The caller is submitting with selected serials and a different matching bundle exists.

**Refused when**

- A repeated serial on a sibling allocation is reported as present in its warehouse.

**Evidence** [serial_and_batch_bundle.py L434–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L434-L461) `SerialandBatchBundle.validate_serial_nos_in_same_row`; [serial_and_batch_bundle.py L463–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L463-L469) `SerialandBatchBundle.throw_duplicate_serial_no`; [serial_and_batch_bundle.py L407–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L407-L408) `SerialandBatchBundle.validate_serial_nos_duplicate`

---

<a id="e-stk-serial-135"></a>

### E-STK-SERIAL-135 · Propagate bundle validation errors

`validation` · trigger `called-by:validate_voucher_no` · applies to Serial and Batch Bundle · confidence high

When a bundle check invokes this common failure routine, raise the supplied exception with the caller's explanation and a generic error heading. Default to a validation exception.

**Conditions**

- A caller has identified a failed bundle check.

**Refused when**

- Stop the operation and present the specific explanation supplied by the failing check.

**Evidence** [serial_and_batch_bundle.py L471–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L471-L472) `SerialandBatchBundle.throw_error_message`

---

<a id="e-stk-serial-136"></a>

### E-STK-SERIAL-136 · Dispatch rate calculation

`integration` · trigger `called-by:SerialandBatchBundle.validate` · applies to Serial and Batch Bundle · confidence high

Price only Inward and Outward excluding Installation Note, Job Card, Maintenance Schedule and Pick List. Prefer a parent marked as return with a `return_against` link. Otherwise look up those flags on a named Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt, POS Invoice or Subcontracting Receipt. A linked return uses return valuation. Otherwise dispatch by direction, forwarding negative permission outward and previous ledger inward.

**Conditions**

- A stock direction and nonexempt type are required. Return routing needs both `is_return` and `return_against`.

**Evidence** [serial_and_batch_bundle.py L474–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L474-L490) `SerialandBatchBundle.set_incoming_rate`; [serial_and_batch_bundle.py L989–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L989-L1014) `SerialandBatchBundle.get_return_against`

**Tests cited** `TestSerialandBatchBundle.test_return_valuation_for_legacy_batch_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_without_bundle`

---

<a id="e-stk-serial-137"></a>

### E-STK-SERIAL-137 · Choose return prices or skip updating

`state` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

If original valuation details exist validate each returned identifier first. Skip all rate updates when the cached serialized item has `use_serial_no_wise_valuation` off. Otherwise look up original rate by serial when present and batch otherwise. If no details exist run ordinary inward pricing for Inward only. Leave Outward unchanged.

**Conditions**

- Original details control validation. Suppression requires a serialized item with the valuation flag off.

**Settings**

- Item `use_serial_no_wise_valuation` controls serial-specific return updates.

**Evidence** [serial_and_batch_bundle.py L492–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L492-L531) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L576–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L576-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [utils.py L571–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L571-L576) `is_serial_no_wise_valuation_disabled`

**Tests cited** `TestSerialandBatchBundle.test_purchase_return_uses_item_valuation_method_when_disabled`, `TestSerialandBatchBundle.test_purchase_return_uses_serial_rate_when_enabled`, `TestSerialandBatchBundle.test_repost_values_purchase_return_at_moving_average_when_disabled`

---

<a id="e-stk-serial-138"></a>

### E-STK-SERIAL-138 · Reprice returned entries

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

During repost only, replace a missing original rate using the entry's one-based index into sorted original keys of the same kind. Zero is retained. For a row without serial, a current batch average in the override map takes precedence even at zero. Convert the chosen rate to float and compute signed value. When save is set write rate, change and queue per row.

**Conditions**

- Pricing is active. `through_repost_item_valuation` and a null `valuation_rate` trigger positional substitution. Batch override requires no serial and a mapped batch.

**Edge cases**

- The positional lookup has no explicit out-of-range guard.

**Formula**

`stock_value_difference` = floating qty × floating `incoming_rate`.

**Evidence** [serial_and_batch_bundle.py L528–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L528-L549) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L567–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L567-L574) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L576–577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L576-L577) `SerialandBatchBundle.set_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_repost_keeps_zero_rate_of_returned_serial`

---

<a id="e-stk-serial-139"></a>

### E-STK-SERIAL-139 · Maintain return queues

`state` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

For nonserialized FIFO or LIFO look up selected batches without batchwise pricing. Start with an empty queue or parse the previous queue when those batches exist. For each such batch with a nonnull rate append positive quantity and rate, or remove absolute negative quantity using that rate in purchase-return mode. Store the cumulative JSON queue, unchanged for zero quantity.

**Conditions**

- FIFO or LIFO applies without serials. The row belongs to the non-batchwise set and has a rate.

**Evidence** [serial_and_batch_bundle.py L506–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L506-L519) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L551–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L551-L565) `SerialandBatchBundle.set_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_non_batchwise_valuation`, `TestSerialandBatchBundle.test_lifo_purchase_return_from_non_batchwise_batch`, `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_empty_fifo_queue`

---

<a id="e-stk-serial-140"></a>

### E-STK-SERIAL-140 · Remove stock from valuation layers

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

For normal removal take the oldest FIFO or newest LIFO layer. On purchase returns prefer the first rate match in that traversal using Commercial Rounding to nine places, falling back to normal order. Seed an empty structure with zero quantity and rate here. Consume whole layers while demand covers them, otherwise reduce the selected layer and finish. If exhausted with demand remaining, keep a negative layer at the outgoing rate or the last consumed rate if falsy.

**Conditions**

- Removal has nonzero demand. Return mode enables matching even for zero rates.

**Steps**

1. Identify the appropriate layer, using return rate matching when applicable.
2. Drain whole layers, rounding small remainders to zero.
3. Reduce the partial layer or preserve an uncovered balance as negative stock.

**Formula**

After subtraction replace remainders of magnitude strictly below ten to the negative seventh by zero.

**Evidence** [serial_and_batch_bundle.py L558–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L558-L564) `SerialandBatchBundle.set_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L908–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L908-L918) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [valuation.py L102–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L159) `FIFOValuation.remove_stock`; [valuation.py L212–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L266) `LIFOValuation.remove_stock`; [valuation.py L269–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L269-L281) `round_rate`

**Tests cited** `TestSerialandBatchBundle.test_lifo_purchase_return_from_non_batchwise_batch`, `TestSerialandBatchBundle.test_lifo_issue_from_non_batchwise_batch`, `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_empty_fifo_queue`

---

<a id="e-stk-serial-141"></a>

### E-STK-SERIAL-141 · Override outward return rates with current batch averages

`calculation` · trigger `called-by:SerialandBatchBundle.set_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Return an empty map unless Outward without serial tracking and with batch identifiers. Skip pooled Moving Average. Select only `use_batchwise_valuation` lots, restrict the outward valuation input to those lots and explicitly classify them as batchwise. Return absolute average rates only where floating availability is nonzero.

**Conditions**

- Outward, no serials, eligible batches, no Moving Average opt-out and nonzero availability are required.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` blocks this for Moving Average.

**Formula**

Override = absolute floating `batch_avg_rate` including zero.

**Evidence** [serial_and_batch_bundle.py L579–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L579-L614) `SerialandBatchBundle.get_batchwise_return_avg_rates`

---

<a id="e-stk-serial-142"></a>

### E-STK-SERIAL-142 · Require return identifiers in original pricing

`validation` · trigger `called-by:SerialandBatchBundle.set_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Check the serial and batch independently against original maps. Skip both checks during repost outside tests. Empty identifiers need no match.

**Conditions**

- Unless `through_repost_item_valuation` outside tests, each populated identifier must occur in its map.

**Refused when**

- Reject a serial absent from the original voucher and identify both.
- Reject a batch absent from the original voucher and identify both.

**Evidence** [serial_and_batch_bundle.py L616–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L616-L632) `SerialandBatchBundle.validate_returned_serial_batch_no`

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

**Evidence** [serial_and_batch_bundle.py L634–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L634-L659) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [serial_and_batch_bundle.py L989–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L989-L1014) `SerialandBatchBundle.get_return_against`; [serial_and_batch_bundle.py L782–790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L782-L790) `SerialandBatchBundle.get_return_against_packed_item`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-144"></a>

### E-STK-SERIAL-144 · Read original bundle prices

`integration` · trigger `called-by:SerialandBatchBundle.set_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Read submitted children of noncancelled bundles for original voucher, original detail and item ordered by bundle creation then child index. For Purchase Receipt, Purchase Invoice and Subcontracting Receipt restrict child warehouse to the current warehouse only if it matches the submitted original item's ordinary or rejected location. Stably move delivered packed bundle rows last. When empty use direct ledger data under the same warehouse choice, then build valuation maps.

**Conditions**

- Original references match. Warehouse restriction needs a matching original warehouse. Only an empty query activates legacy lookup.

**Evidence** [serial_and_batch_bundle.py L660–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L660-L697) `SerialandBatchBundle.get_valuation_rate_for_return_entry`; [sales_and_purchase_return.py L1453–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1453-L1467) `get_warehouses_for_return`

**Tests cited** `TestSerialandBatchBundle.test_return_valuation_for_legacy_batch_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_and_batch_without_bundle`

---

<a id="e-stk-serial-145"></a>

### E-STK-SERIAL-145 · Recover supplied material rates

`integration` · trigger `called-by:SerialandBatchBundle.get_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Follow the returned supplied row to its receipt item then original item and the original voucher's consumed rows matching raw material. Join submitted allocation entries and order by consumed index then child index before forming rate maps. Exclude returns to the original rejected warehouse, treating a missing rejected location as empty.

**Conditions**

- The returned detail matches, the consumed parent equals `return_against` and the return warehouse differs from the original rejection location.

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

**Formula**

Issue return rate = absolute value of `stock_value_difference` / `actual_qty`.

**Evidence** [serial_and_batch_bundle.py L792–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L792-L838) `SerialandBatchBundle.get_legacy_valuation_rate_for_return_entry`

**Tests cited** `TestSerialandBatchBundle.test_return_valuation_for_legacy_batch_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_without_bundle`, `TestSerialandBatchBundle.test_return_valuation_for_legacy_serial_and_batch_without_bundle`

---

<a id="e-stk-serial-149"></a>

### E-STK-SERIAL-149 · Normalize quantities and signed value

`calculation` · trigger `called-by:SerialandBatchBundle.validate` · applies to Serial and Batch Bundle · confidence high

Start the total at zero. Use absolute quantities and value changes with falsy values zero. Cap serialized magnitudes above one at one and keep fractional magnitudes. Negate both fields only for Outward. Save `total_qty` by default unless disabled.

**Conditions**

- Serial capping requires `has_serial_no` and magnitude above one. Only Outward negates. Persistence requires save.

**Formula**

`total_qty` = sum of floating normalized signed qty.

**Evidence** [serial_and_batch_bundle.py L840–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L840-L852) `SerialandBatchBundle.calculate_total_qty`

**Tests cited** `TestSerialandBatchBundleLogic.test_calculate_total_qty_normalizes_and_signs`

---

<a id="e-stk-serial-150"></a>

### E-STK-SERIAL-150 · Apply a common valuation rate

`calculation` · trigger `called-by:SerialandBatchBundle.update_valuation_rate` · applies to Serial and Batch Bundle · confidence high

Set every entry's `incoming_rate` to the supplied rate, default null, and recalculate its signed value. Write both fields per child only when save is true.

**Conditions**

- Every row is updated in memory. Database writes require `save`, which defaults to false.

**Formula**

`stock_value_difference` = floating qty × floating `valuation_rate`.

**Evidence** [serial_and_batch_bundle.py L857–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L857-L865) `SerialandBatchBundle.update_valuation_rate`

---

<a id="e-stk-serial-151"></a>

### E-STK-SERIAL-151 · Construct the outward valuation input

`defaulting` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_outward_transaction` · applies to Serial and Batch Bundle · confidence high

Pass posting timestamp, item, warehouse, bundle name, company, populated serials, rows keyed by populated batch, voucher type and detail and bundle creation. Only on submission add voucher number. As `actual_qty` starts absent, recalculate and save the total and use it as the movement quantity.

**Conditions**

- Only docstatus one includes `voucher_no`. A falsy quantity triggers normalization.

**Evidence** [serial_and_batch_bundle.py L964–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L964-L987) `SerialandBatchBundle.get_sle_for_outward_transaction`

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

For a populated valuation queue with FIFO or LIFO on a non-batchwise lot, remove negative demand by magnitude and compare total layer values before and after. For nonnegative quantity append the quantity at the absolute batch average. Serialize each updated queue. Without all queue conditions use the absolute floating batch average alone.

**Conditions**

- Nonserialized FIFO or LIFO, nonempty queue and membership in `non_batchwise_valuation_batches` are needed for queue processing.

**Steps**

1. For each nonserialized row check the current queue, valuation method and batch membership.
2. For a negative quantity, measure the queue value, remove the absolute quantity and measure it again. Use the resulting absolute cost per unit.
3. For a nonnegative quantity, append a layer at the absolute batch average. Store the resulting queue for the row and carry it to the next row.

**Formula**

Layer value is sum of quantity × rate, zeroing magnitudes below ten to the negative seventh. Issue rate is the absolute change in layer value divided by absolute `actual_qty`.

**Evidence** [serial_and_batch_bundle.py L889–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L889-L924) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [serial_and_batch_bundle.py L867–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L867-L872) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestSerialandBatchBundle.test_lifo_issue_from_non_batchwise_batch`

---

<a id="e-stk-serial-154"></a>

### E-STK-SERIAL-154 · Check valuation-time batch deficits

`validation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

Round available batch quantity at child quantity precision and on submission add signed row quantity separately rounded there. Unless negative stock is allowed refuse a negative result except for Outward Stock Reconciliation with a named detail whose absolute quantity equals the absolute deficit.

**Conditions**

- The outward valuation path is processing a nonserialized row. Only `docstatus` equal to one adds the signed movement to the available balance.
- The check runs when `allow_negative_stock` is false. A negative result is exempt only for an Outward Stock Reconciliation with a populated detail whose absolute quantity matches the absolute deficit.

**Refused when**

- When the adjusted balance is negative and neither permission nor the reconciliation exception applies, reject valuation and identify the batch, item, negative quantity and warehouse.

**Formula**

Adjusted availability = separately rounded available quantity plus separately rounded signed `qty` on submission, or just the rounded available quantity otherwise. Both use the row's quantity precision.

**Evidence** [serial_and_batch_bundle.py L926–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L926-L932) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`; [serial_and_batch_bundle.py L941–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L941-L948) `SerialandBatchBundle.validate_negative_batch`; [serial_and_batch_bundle.py L950–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L950-L962) `SerialandBatchBundle.is_stock_reco_for_valuation_adjustment`; [serial_and_batch_bundle.py L867–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L867-L901) `SerialandBatchBundle.set_incoming_rate_for_outward_transaction`

**Tests cited** `TestBatch.test_batch_negative_stock_error`

---

<a id="e-stk-serial-155"></a>

### E-STK-SERIAL-155 · Source an inward row rate

`defaulting` · trigger `called-by:SerialandBatchBundle.set_incoming_rate` · applies to Serial and Batch Bundle · confidence high

Start with the passed row's `valuation_rate` or zero without a row. Use `incoming_rate` instead for Sales Invoice, Delivery Note or Quotation and rate for POS Invoice. For Subcontracting Receipt stop without detail, otherwise choose rate on the supplied table if that detail exists there or the regular receipt item otherwise. For a falsy rate with both voucher and detail fetch from the selected table. A null sales or delivery item rate tries Packed Item by parent detail and item then by detail name and marks success as packed.

**Conditions**

- A database fallback needs both references and a falsy rate. Only null triggers packed lookup.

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

Prefer a nonempty transfer rate map, else subcontract return rates. Look up each serial and batch pair with base rate fallback. Force zero for an unvalued reject. Otherwise skip when old and new rates match at entry `incoming_rate` precision, queue empty, row outside queue pricing and both quantity and value change truthy. A packed item's truthy existing rate then wins. Set the floating rate and refresh value only for nonzero quantity. Submit changed rows for bulk saving only when requested.

**Conditions**

- Map fallback requires no transfer rates. Unvalued rejects bypass the equality skip. Packed override requires an existing truthy rate.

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

**Evidence** [serial_and_batch_bundle.py L1058–1070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1058-L1070) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1088–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1088-L1090) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`; [serial_and_batch_bundle.py L1111–1114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1111-L1114) `SerialandBatchBundle.set_incoming_rate_for_inward_transaction`

**Tests cited** `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_non_batchwise_valuation`, `TestSerialandBatchBundle.test_stock_queue_for_return_entry_with_empty_fifo_queue`

---

<a id="e-stk-serial-159"></a>

### E-STK-SERIAL-159 · Bulk save rate changes

`state` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_inward_transaction` · applies to Serial and Batch Bundle · confidence high

Group named entries by identical `incoming_rate`, `stock_value_difference` and `stock_queue`. Write those fields, one shared timestamp and session modifier by name in chunks of 1000. Set modification metadata in memory on every supplied entry, including unnamed entries skipped by the database.

**Conditions**

- Only named entries generate database updates.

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

**Evidence** [serial_and_batch_bundle.py L1120–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1120-L1158) `SerialandBatchBundle.set_serial_and_batch_values`

**Tests cited** `TestSerialandBatchBundle.test_voucher_detail_no`

---

<a id="e-stk-serial-161"></a>

### E-STK-SERIAL-161 · Recalculate a newly linked bundle

`state` · trigger `called-by:StockController.set_serial_and_batch_bundle` · applies to Serial and Batch Bundle · confidence high

Save normalized total quantity. For draft Inward refresh and save pricing using the parent and row. Resize draft entries only for a new return parent. Finally save quantity and amount totals and compare against the voucher row.

**Conditions**

- Repricing needs draft Inward. Resizing needs draft plus new parent with `is_return`.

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

`validation` · trigger `validate` · applies to Serial and Batch Bundle · confidence high

Skip landed cost processing and named Stock Reconciliation with Adjustment Entry purpose. Other reconciliations use their validation difference sets with the cancellation argument. Else collect batches and add populated serials only for serial tracking without `ignore_validate_serial_batch`. Batch-only tracking with no batch exits.

**Conditions**

- No `via_landed_cost_voucher` or adjustment exemption applies. Batch-only checking requires batches.

**Evidence** [serial_and_batch_bundle.py L1243–1270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1243-L1270) `SerialandBatchBundle.check_future_entries_exists`; [valuation_adjustment.py L727–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation_adjustment.py#L727-L732) `is_adjustment_voucher`; [expected_valuation.py L87–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/expected_valuation.py#L87-L87) `<module>`

---

<a id="e-stk-serial-165"></a>

### E-STK-SERIAL-165 · Find conflicting future rows

`integration` · trigger `called-by:SerialandBatchBundle.validate` · applies to Serial and Batch Bundle · confidence high

Select distinct identifiers and voucher references on other submitted live Inward or Outward children for the item strictly after posting. Batch-only stock restricts to Stock Reconciliation and selected batches in this warehouse. With serials include matching serials across warehouses plus later reconciliation entries in this warehouse whose parents appear in later noncancelled reconciliation ledgers for the same item and warehouse. For serialized stock without selected serials take just that reconciliation subset. Otherwise apply available batch and warehouse filters or leave unrestricted.

**Conditions**

- The child belongs to a different parent and later timestamp. Extra reconciliation rows require linked nonnull bundles.

**Evidence** [serial_and_batch_bundle.py L1272–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1272-L1309) `SerialandBatchBundle.check_future_entries_exists`; [serial_and_batch_bundle.py L1218–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1218-L1241) `SerialandBatchBundle.get_future_reconciliation_entries`

**Tests cited** `TestSerialandBatchBundle.test_serial_availability_at_posting_cutoff`

---

<a id="e-stk-serial-166"></a>

### E-STK-SERIAL-166 · Explain later-stock conflicts

`validation` · trigger `called-by:SerialandBatchBundle.validate` · applies to Serial and Batch Bundle · confidence high

Block any nonempty future result and list each serial or batch with its linked voucher. If all conflicts are reconciliations prioritize that explanation over the cancellation branch.

**Conditions**

- The later movement query returned rows.

**Refused when**

- Require later reconciliations to be cancelled first when all hits are reconciliations. For other cancellations require cancelling subsequent uses first. For backdated posts offer cancelling later uses or posting after them.

**Evidence** [serial_and_batch_bundle.py L1311–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1311-L1321) `SerialandBatchBundle.check_future_entries_exists`; [serial_and_batch_bundle.py L1323–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1323-L1344) `SerialandBatchBundle.get_future_entries_message`

---

<a id="e-stk-serial-167"></a>

### E-STK-SERIAL-167 · Exclude unchanged reconciliation selections

`integration` · trigger `called-by:SerialandBatchBundle.check_future_entries_exists` · applies to Serial and Batch Bundle · confidence high

Request-cache current and replacement direct serials, bundles, batch and quantities by reconciliation detail. If only the current bundle is linked find a nondraft Inward replacement by detail and voucher type. With current direct serial text skip its intersection with replacement serials only. Otherwise with a direct batch and equal quantities skip that batch and any serials shared by both bundles under serial tracking. Subtract skip sets from populated entry identifiers, losing ordering and duplicates.

**Conditions**

- Missing detail yields no skips. Direct serial text precedes the unchanged direct batch case.

**Evidence** [serial_and_batch_bundle.py L1346–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1346-L1357) `SerialandBatchBundle.get_serial_nos_for_validate`; [serial_and_batch_bundle.py L1359–1381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1359-L1381) `SerialandBatchBundle.get_skip_serial_nos_for_stock_reconciliation`; [serial_and_batch_bundle.py L4508–4536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4508-L4536) `get_stock_reco_details`; [serial_and_batch_bundle.py L4507–4508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4507-L4508) `get_stock_reco_details`

---

<a id="e-stk-serial-168"></a>

### E-STK-SERIAL-168 · Exclude overlapping reconciliation bundles

`integration` · trigger `called-by:SerialandBatchBundle.get_serial_nos_for_validate` · applies to Serial and Batch Bundle · confidence high

With a current bundle use its serial set for serial tracking or its batch keys otherwise. Skip serials shared with the replacement if present. On cancellation skip all current batch keys. Otherwise skip only shared batches for batch-only tracking with a replacement. Without current bundle return empty skip lists.

**Conditions**

- Earlier direct cases did not match. Current bundle, tracking flags, replacement and `is_cancelled` determine the sets.

**Evidence** [serial_and_batch_bundle.py L1382–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1382-L1401) `SerialandBatchBundle.get_skip_serial_nos_for_stock_reconciliation`

---

<a id="e-stk-serial-169"></a>

### E-STK-SERIAL-169 · Trim allocations to a return row

`state` · trigger `called-by:SerialandBatchBundle.set_serial_and_batch_values` · applies to Serial and Batch Bundle · confidence high

Start with absolute row demand rounded at header total precision. While positive scan entries, subtracting absolute child quantities rounded at their own precision and rounding each remainder there. At the first covering row persist remaining demand positive for Inward and negative otherwise. Remove later indices and save ignoring links only if later entries exist. Zero demand leaves entries intact.

**Conditions**

- Positive demand drives the loop. Removal requires a truthy stopping index below the number of entries.

**Steps**

1. Resolve the stock quantity and use its magnitude as demand.
2. Walk allocations, consuming whole rows until the final required quantity fits.
3. Resize that row and remove later entries if any.

**Porting notes**

- Demand above capacity causes another scan. Empty or all-zero rows with positive demand can prevent termination.

**Evidence** [serial_and_batch_bundle.py L1403–1430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1403-L1430) `SerialandBatchBundle.reset_qty`

---

<a id="e-stk-serial-170"></a>

### E-STK-SERIAL-170 · Convert voucher quantity to stock units

`calculation` · trigger `called-by:SerialandBatchBundle.validate_quantity` · applies to Serial and Batch Bundle · confidence high

Default to qty unless a field was requested. Force `consumed_qty` on Subcontracting Receipt Supplied Item and `transfer_qty` on Stock Entry Detail. Invoice items replace qty with `stock_qty`. For ordinary qty prefer a truthy `stock_qty`. Convert rejected quantity by the factor and otherwise return the selected floating value.

**Conditions**

- Row type overrides the caller as specified. Only `rejected_qty` is multiplied.

**Formula**

Rejected stock units = floating `rejected_qty` × floating `conversion_factor`, using one for a falsy factor.

**Evidence** [serial_and_batch_bundle.py L1586–1597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1586-L1597) `SerialandBatchBundle.get_qty_field`; [serial_and_batch_bundle.py L1432–1440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1432-L1440) `SerialandBatchBundle.get_row_qty`

---

<a id="e-stk-serial-171"></a>

### E-STK-SERIAL-171 · Compare allocated and required magnitudes

`validation` · trigger `called-by:SerialandBatchBundle.set_serial_and_batch_values` · applies to Serial and Batch Bundle · confidence high

Round `total_qty` and selected row quantity independently at the row field precision. Compare absolute magnitudes, accepting differences up to and including 0.01 regardless of direction.

**Conditions**

- The absolute gap between rounded magnitudes exceeds 0.01.

**Refused when**

- Report the formatted allocated and requested quantities with item, bundle and voucher on a larger discrepancy.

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

**Formula**

Transit unit cost = floating `sales_incoming_rate` / (floating `conversion_factor` or one).

**Evidence** [serial_and_batch_bundle.py L1567–1584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1567-L1584) `SerialandBatchBundle.get_transit_rate`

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

`state` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.SerialandBatchBundle.set_warehouse` · applies to Serial and Batch Bundle · confidence high

For every entry whose warehouse differs from the header replace it with the header warehouse. Matching entries remain unchanged and this method performs no database write.

**Conditions**

- Child and parent warehouses differ.

**Evidence** [serial_and_batch_bundle.py L1609–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1609-L1612) `SerialandBatchBundle.set_warehouse`

---

<a id="e-stk-serial-178"></a>

### E-STK-SERIAL-178 · Recompute bundle totals

`calculation` · trigger `called-by:SerialandBatchBundle.validate` · applies to Serial and Batch Bundle · confidence high

Reset all totals and average to zero. Recalculate each signed value at its floating rate and sum signed amounts and quantities. Divide only for nonzero total quantity. With save persist all three header fields without changing modification time.

**Conditions**

- Only nonzero `total_qty` permits division. Persistence requires save.

**Formula**

`stock_value_difference` = qty × `incoming_rate`. `total_amount` = sum of these products. `avg_rate` = `total_amount` / `total_qty` when defined.

**Evidence** [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`, `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-179"></a>

### E-STK-SERIAL-179 · Determine outgoing rate eligibility

`integration` · trigger `called-by:SerialandBatchBundle.calculate_outgoing_rate` · applies to Serial and Batch Bundle · confidence high

Without serial tracking or entries return no value and without voucher references return false. For purchase invoice or receipt return the voucher's return flag, for sales invoice or delivery its inverse. Stock Entry qualifies only for Material Receipt. Other types have no result.

**Conditions**

- Serials, entries and both voucher references are required for a type decision.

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

A batch row without a serial cannot have a falsy quantity. Inward Stock Reconciliation instead skips the rest of that row's identifier checks.

**Conditions**

- Quantity is falsy, `batch_no` present and `serial_no` absent, except inward reconciliation.

**Refused when**

- For a nonexempt empty quantity identify the row and batch and request quantity.

**Evidence** [serial_and_batch_bundle.py L1665–1674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1665-L1674) `SerialandBatchBundle.validate_serial_and_batch_no`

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

For Purchase Receipt, Purchase Invoice, Sales Invoice and Delivery Note load the item row named by `returned_against`. Under serial tracking use the original bundle or parsed direct serials. Only a populated original serial list triggers the subset check. Missing reference or original row skips it.

**Conditions**

- Supported voucher, return reference, original row, serial tracking and nonempty original serials are required.

**Refused when**

- If current serials are outside the original set, report nonmembership, displaying the original serial list.

**Evidence** [serial_and_batch_bundle.py L1754–1779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1754-L1779) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1877–1886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1877-L1886) `SerialandBatchBundle.get_orignal_document_data`; [serial_and_batch_bundle.py L1790–1794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1790-L1794) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`

---

<a id="e-stk-serial-187"></a>

### E-STK-SERIAL-187 · Check returned batch subset

`validation` · trigger `before_submit` · applies to Serial and Batch Bundle · confidence high

For a Purchase Receipt, Purchase Invoice, Sales Invoice or Delivery Note return with `returned_against`, use original bundle batches or direct batch and stock quantity. Keep only positive quantities and check the current batch set only if that list is nonempty.

**Conditions**

- Purchase Receipt, Purchase Invoice, Sales Invoice or Delivery Note has an original item row and batch tracking without serial tracking.

**Refused when**

- If any current batch lies outside a nonempty eligible set, report nonmembership with the original eligible batches.

**Evidence** [serial_and_batch_bundle.py L1754–1773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1754-L1773) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1774–1775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1774-L1775) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1781–1788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1781-L1788) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1796–1800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1796-L1800) `SerialandBatchBundle.validate_serial_and_batch_no_for_returned`; [serial_and_batch_bundle.py L1877–1886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1877-L1886) `SerialandBatchBundle.get_orignal_document_data`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-188"></a>

### E-STK-SERIAL-188 · Compute remaining return allowance

`calculation` · trigger `called-by:SerialandBatchBundle.validate_returned_batch_qty` · applies to Serial and Batch Bundle · confidence high

Read the original bundle's grouped quantities or fall back to the original direct batch and stock quantity. Take magnitudes for populated keys and stop without original data or batches. Subtract summed absolute submitted entries from other details referencing the original on submitted return parents. An absent key starts at zero.

**Conditions**

- Other returns must be submitted with `is_return` equal to one. Exclude the current detail.

**Formula**

Remaining per batch = absolute delivered units − sum of absolute prior return quantities.

**Evidence** [serial_and_batch_bundle.py L1837–1854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1837-L1854) `SerialandBatchBundle.get_batch_qty_left_to_return`; [serial_and_batch_bundle.py L1856–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1856-L1875) `SerialandBatchBundle.get_returned_batch_qty`

---

<a id="e-stk-serial-189"></a>

### E-STK-SERIAL-189 · Limit sales batch returns

`validation` · trigger `before_submit` · applies to Serial and Batch Bundle · confidence high

For Inward batch-only Delivery Note or Sales Invoice obtain the original row from `dn_detail` or `sales_invoice_item` respectively. Skip absent original or empty allowance map. Compare each populated batch's absolute quantity and remaining allowance after rounding both to header quantity precision. Missing batch allowance becomes zero.

**Conditions**

- Inward without serial tracking, batch tracking and supported original sales detail with a nonempty map.

**Refused when**

- If requested quantity exceeds allowance, identify row and batch and show the remaining allowance floored at zero.

**Evidence** [serial_and_batch_bundle.py L1802–1835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1802-L1835) `SerialandBatchBundle.validate_returned_batch_qty`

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

`integration` · trigger `called-by:SerialandBatchBundle.get_valuation_rate_for_return_entry` · applies to Serial and Batch Bundle · confidence high

Job Card has no table here. Use Asset Capitalization Stock Item, Asset Repair Consumed Item, Packed Item and Stock Entry Detail for Asset Capitalization, Asset Repair, Quotation and Stock Entry respectively. Otherwise append Item to the voucher type.

**Conditions**

- The voucher type determines whether the resolver returns no table, a special table or the conventional item table.

**Evidence** [serial_and_batch_bundle.py L1925–1940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1925-L1940) `SerialandBatchBundle.child_table`

---

<a id="e-stk-serial-193"></a>

### E-STK-SERIAL-193 · Remove voucher row links

`state` · trigger `on_trash` · applies to Serial and Batch Bundle · confidence high

Find drafts linking this bundle normally or through the reconciliation current field or Purchase Receipt rejected field. For a named subcontracting detail missing from regular receipt items switch voucher type to Subcontracting Receipt Supplied. Clear a populated current link or else rejected link and always the ordinary link on matched rows. If no delivery rows match, clear the Packed Item named by detail if present, else matching packed children by parent detail and bundle.

**Conditions**

- Ordinary matches require draft status. Delivery fallback requires no matches and has no draft filter.

**Edge cases**

- A matched alternate link can cause the ordinary link to be cleared too.

**Evidence** [serial_and_batch_bundle.py L1942–1992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1942-L1992) `SerialandBatchBundle.delink_refernce_from_voucher`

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

`state` · trigger `before_submit` · applies to Serial and Batch Bundle · confidence high

For each child assign warehouse, `posting_datetime`, `voucher_type`, `voucher_no`, `voucher_detail_no`, `type_of_transaction` and `item_code` from the header when missing or unequal. Equal populated fields remain untouched.

**Conditions**

- Each assignment requires a missing or different child value.

**Evidence** [serial_and_batch_bundle.py L2056–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2056-L2068) `SerialandBatchBundle.set_child_details`

**Tests cited** `TestSerialandBatchBundle.test_bundle_submit_updates_entries_in_one_query`

---

<a id="e-stk-serial-199"></a>

### E-STK-SERIAL-199 · Record original stock source

`state` · trigger `before_submit` · applies to Serial and Batch Bundle, Batch, Serial No · confidence high

Skip ignored tracking validation, untracked items and nonpositive total quantity. For each tracked kind write voucher type and number on the listed masters only where `reference_name` is null. Also store the date of `posting_datetime` on serials.

**Conditions**

- `ignore_validate_serial_batch` is off, `total_qty` is positive, the corresponding tracking flag is on and source name is null.

**Evidence** [serial_and_batch_bundle.py L2070–2099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2070-L2099) `SerialandBatchBundle.set_source_document_no`

**Tests cited** `TestSerialandBatchBundle.test_reference_voucher_on_cancel`

---

<a id="e-stk-serial-200"></a>

### E-STK-SERIAL-200 · Revalidate inventory on ledger delinking

`validation` · trigger `called-by:SerialBatchBundle.delink_serial_and_batch_bundle` · applies to Serial and Batch Bundle · confidence high

When ledger processing removes bundle links, check future entries in cancellation mode and recheck current batch inventory. Sum the returned quantities by lot, including negative balances. A negative total always prevents completion, even if the reconciliation exception suppresses the first error. When current checks succeed, an Inward cancellation also runs the future batch balance check.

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

**Evidence** [serial_and_batch_bundle.py L2101–2107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2101-L2107) `SerialandBatchBundle.validate_serial_and_batch_inventory`; [serial_and_batch_bundle.py L2109–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2109-L2141) `SerialandBatchBundle.validate_batch_inventory`; [serial_and_batch_bundle.py L941–948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L941-L948) `SerialandBatchBundle.validate_negative_batch`; [serial_and_batch_bundle.py L950–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L950-L962) `SerialandBatchBundle.is_stock_reco_for_valuation_adjustment`; [serial_and_batch_bundle.py L3132–3137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3132-L3137) `get_available_batches_qty`

**Tests cited** `TestSerialandBatchBundle.test_cancelling_backdated_inward_cannot_make_future_batch_stock_negative`

---

<a id="e-stk-serial-201"></a>

### E-STK-SERIAL-201 · Route outward balance checks

`state` · trigger `on_cancel` · applies to Serial and Batch Bundle · confidence high

At cancellation validate voucher status, check batch quantity and then clear eligible source references. The quantity check used on submission and cancellation runs future balances only for Outward. Skip Stock Reconciliation and submitted Stock Entry because voucher processing handles them.

**Conditions**

- Outward, outside Stock Reconciliation and outside Stock Entry with docstatus one.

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

`validation` · trigger `called-by:SerialandBatchBundle.on_cancel` · applies to Serial and Batch Bundle · confidence high

For tracked batches compare each final available balance, default zero, at entry quantity precision against zero. The shortage handler allows a batch override first and otherwise the global option. It includes the offending posting timestamp when provided by the running check.

**Conditions**

- A rounded negative balance with neither local nor global permission triggers refusal.

**Settings**

- Batch `allow_negative_stock_for_batch` or Stock Settings `allow_negative_stock_for_batch` permits this shortage.

**Refused when**

- If a rounded balance is negative with neither override enabled, identify the batch, item, warehouse, optional time and absolute rounded deficit. Suggest replenishing stock or permitting the deficit and warn about its effect on valuation.

**Evidence** [serial_and_batch_bundle.py L2161–2171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2161-L2171) `SerialandBatchBundle.validate_future_batch_quantity`; [serial_and_batch_bundle.py L2210–2239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2210-L2239) `SerialandBatchBundle.throw_negative_batch`; [serial_and_batch_bundle.py L2964–2974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2964-L2974) `allow_negative_stock_for_batch`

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

`validation` · trigger `on_cancel` · applies to Serial and Batch Bundle · confidence high

Skip already marked cancellations and POS Invoice. Resolve the usual voucher Item table except Asset Capitalization Stock Item, Asset Repair Consumed Item and Stock Entry Detail. Missing regular Delivery Note or Sales Invoice items use Packed Item and missing regular subcontracting receipt items use the supplied table. Require the linked voucher to be cancelled first only if submitted and its named detail exists.

**Conditions**

- The bundle is not marked `is_cancelled`, voucher is submitted and non-POS and the supplied detail exists in the resolved table.

**Refused when**

- For an existing linked row on a submitted voucher, request cancellation of that voucher first.

**Evidence** [serial_and_batch_bundle.py L2371–2410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2371-L2410) `SerialandBatchBundle.validate_voucher_no_docstatus`

**Tests cited** `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`

---

<a id="e-stk-serial-210"></a>

### E-STK-SERIAL-210 · Replace entries from uploaded or entered data

`state` · trigger `api:erpnext.stock.doctype.serial_and_batch_bundle.serial_and_batch_bundle.SerialandBatchBundle.add_serial_batch` · applies to Serial and Batch Bundle · confidence high

Parse a string payload. Prefer `csv_file` when supplied, otherwise process manual data. Replace entries with serial rows if any, else batch rows if any. With neither leave existing rows alone. This method does not save the bundle itself.

**Conditions**

- A file takes precedence over manual data. Only a populated result replaces rows.

**Evidence** [serial_and_batch_bundle.py L2418–2434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2418-L2434) `SerialandBatchBundle.add_serial_batch`

---

<a id="e-stk-serial-211"></a>

### E-STK-SERIAL-211 · Delete bundle children directly

`state` · trigger `called-by:SerialandBatchBundle.delete_serial_batch_entries` · applies to Serial and Batch Bundle · confidence high

Delete every stored entry whose parent is this bundle and empty the in-memory entries list. The deletion has no status or direction guard.

**Conditions**

- The parent name matches.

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

Require Item selection before parsing the file for the requested item. Return the two resulting collections as `serial_nos` and `batch_nos`.

**Conditions**

- The caller has Item selection access.

**Refused when**

- Without selection permission refuse the upload.

**Evidence** [serial_and_batch_bundle.py L2459–2468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2459-L2468) `upload_csv_file`

---

<a id="e-stk-serial-214"></a>

### E-STK-SERIAL-214 · Resolve a downloadable CSV and create masters

`integration` · trigger `called-by:upload_csv_file` · applies to Serial and Batch Bundle · confidence high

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

**Evidence** [serial_and_batch_bundle.py L2471–2509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2471-L2509) `get_serial_batch_from_csv`; [utils.py L485–498](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/file/utils.py#L485-L498) `find_file_by_url`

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

`integration` · trigger `called-by:create_serial_nos` · applies to Serial and Batch Bundle · confidence high

Pass lists through as given. For text split at commas and newlines, trim and omit blanks. Turn nonempty tokens into unit serial rows and request creation when input was supplied. Return just serial rows in serial-only response mode, otherwise pair them with an empty batch list.

**Conditions**

- The `serial_nos` field controls creation. The internal serial-only flag controls response shape.

**Evidence** [serial_and_batch_bundle.py L2559–2574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2559-L2574) `get_serial_batch_from_data`; [serial_and_batch_bundle.py L4500–4504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4500-L4504) `parse_serial_nos`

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

`state` · trigger `called-by:get_serial_batch_from_data` · applies to Serial and Batch Bundle, Serial No · confidence high

Trim populated serial names, remove duplicates and existing masters, and return early when none remain. Require bundle creation rights before bulk inserting the remaining names as both identifier and name, with current timestamps, session owner and modifier, cached item code, name, description and warranty days or zero. Set Inactive and alert success. No warehouse or company is supplied here.

**Conditions**

- At least one distinct new name remains and bundle creation is permitted.

**Refused when**

- If any new serial needs creation without bundle create access, refuse.

**Porting notes**

- Direct insertion omits the required company field of the document form.

**Evidence** [serial_and_batch_bundle.py L2592–2643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2592-L2643) `make_serial_nos`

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

**Evidence** [serial_and_batch_bundle.py L2721–2759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2721-L2759) `get_serial_batch_ledgers`; [__init__.py L240–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L240-L258) `_is_within_user_permissions`

**Tests cited** `TestSerialandBatchBundleUserPermissions.test_get_serial_batch_ledgers_hides_entries_outside_batch_fence`, `TestSerialandBatchBundleUserPermissions.test_get_serial_batch_ledgers_skips_bundles_outside_company_fence`, `TestSerialandBatchBundleUserPermissions.test_get_serial_batch_ledgers_unfenced_stock_user_sees_every_entry`

---

<a id="e-stk-serial-222"></a>

### E-STK-SERIAL-222 · Read allocation ledger columns

`integration` · trigger `called-by:get_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

Use the bundle filters to fetch header item, child qty, warehouse, batch, serial and entry name aliased as `child_row`. Include the header name only when no child row argument is supplied. Order by child index.

**Conditions**

- The optional `child_row` argument suppresses header name.

**Evidence** [serial_and_batch_bundle.py L2762–2784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2762-L2784) `_get_serial_batch_ledgers`

**Tests cited** `TestSerialandBatchBundle.test_return_row_loads_the_returned_voucher_batches`

---

<a id="e-stk-serial-223"></a>

### E-STK-SERIAL-223 · Construct allocation lookup restrictions

`integration` · trigger `called-by:get_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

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

**Evidence** [serial_and_batch_bundle.py L2882–2898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2882-L2898) `add_serial_batch_ledgers`

**Tests cited** `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_refuses_bundle_outside_company_fence`, `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_non_string_bundle_never_touches_an_existing_bundle`, `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_filter_bundle_name_rewrites_nothing_as_administrator`, `TestSerialandBatchBundleUserPermissions.test_add_serial_batch_ledgers_do_not_save_refuses_the_stored_row_and_bundle`

---

<a id="e-stk-serial-227"></a>

### E-STK-SERIAL-227 · Default selector bundle header

`defaulting` · trigger `called-by:add_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

Use explicit warehouse or the rejected or ordinary child warehouse as applicable. For Stock Entry fall back to source then target. Set voucher type from child parent type, item and rejection from child, direction from transaction rules and company from parent. Combine parent posting date and time, defaulting each missing component independently to today or current time. Parse string components and convert duration to time of day.

**Conditions**

- Stock Entry alone uses source and target fallback. Missing timestamp components use current values.

**Evidence** [serial_and_batch_bundle.py L2901–2925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2901-L2925) `create_serial_batch_no_ledgers`; [serial_and_batch_bundle.py L2958–2961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2958-L2961) `combine_datetime`; [utils.py L919–931](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L919-L931) `get_combine_datetime`

**Tests cited** `TestSerialandBatchBundle.test_serial_and_batch_bundle_company`

---

<a id="e-stk-serial-228"></a>

### E-STK-SERIAL-228 · Save selector-created rows

`state` · trigger `called-by:add_serial_batch_ledgers` · applies to Serial and Batch Bundle · confidence high

If the first entry has a serial but no batch and Item tracks batches, create a default batch using only the item. Append each allocation using selected warehouse, supplied serial and row batch or default batch. Save, alert creation and return the bundle. Even in `do_not_save` mode it saves and in that mode directly writes the ordinary child link.

**Conditions**

- Default creation tests the first entry only. Direct linking requires `do_not_save`.

**Edge cases**

- An empty entry collection has no first-row guard.

**Formula**

Initial qty = (floating row quantity or one) × positive one for Inward or negative one otherwise.

**Evidence** [serial_and_batch_bundle.py L2927–2955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2927-L2955) `create_serial_batch_no_ledgers`; [serial_and_batch_bundle.py L2977–2986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2977-L2986) `get_batch`

**Tests cited** `TestSerialandBatchBundle.test_serial_and_batch_bundle_company`, `TestSerialandBatchBundle.test_amended_material_receipt_rate_after_batch_selection`

---

<a id="e-stk-serial-229"></a>

### E-STK-SERIAL-229 · Derive selector transaction direction

`defaulting` · trigger `called-by:create_serial_batch_no_ledgers` · applies to Serial and Batch Bundle · confidence high

Start from child direction. Stock Entry forces Outward with source warehouse and Inward otherwise. Without a direction default to Outward except Purchase Receipt and Purchase Invoice default Inward. Subcontracting Receipt forces Inward for its receipt item and Outward otherwise. Reconciliation forces Inward. Finally non-Stock Entry returns force Inward except purchase receipts, purchase invoices and subcontract receipt items force Outward.

**Conditions**

- Stock Entry ignores `is_return`. Other return overrides run last.

**Evidence** [serial_and_batch_bundle.py L2989–3014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2989-L3014) `get_type_of_transaction`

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

**Formula**

Initial qty = (floating input qty or one) × positive one for Inward or negative one otherwise.

**Evidence** [serial_and_batch_bundle.py L3017–3051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3017-L3051) `update_serial_batch_no_ledgers`

**Tests cited** `TestSerialandBatchBundle.test_submitted_bundle_entries_cannot_be_mutated`

---

<a id="e-stk-serial-231"></a>

### E-STK-SERIAL-231 · Join incoming allocation history

`integration` · trigger `called-by:get_serial_and_batch_ledger` · applies to Serial and Batch Bundle · confidence high

Join stock ledgers to bundle entries by parent for the specified ledger item and warehouse, requiring `is_outward` zero. Restrict populated serial and batch subsets when supplied and require positive ledger movement only for `fetch_incoming_rate`. Return serial, location, batch, quantity, incoming rate and detail. No cancellation predicate is added.

**Conditions**

- The supplied subsets and incoming flag add optional conditions.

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

`integration` · trigger `called-by:get_auto_data` · applies to Serial and Batch Bundle · confidence high

Integer serial tracking takes priority over batch tracking. For either use reservation-specific retrieval with `scio_detail`, otherwise use ordinary serial availability or automatic batch selection. Neither flag yields no result.

**Conditions**

- Tracking flags are integer-converted and reservation routing requires `scio_detail`.

**Evidence** [serial_and_batch_bundle.py L3105–3109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3105-L3109) `get_auto_data_rows`

**Tests cited** `TestBatchPickerPermissions.test_get_auto_data_fills_quantity_from_allowed_warehouses`

---

<a id="e-stk-serial-234"></a>

### E-STK-SERIAL-234 · Allocate from permitted warehouses first

`integration` · trigger `called-by:get_auto_data` · applies to Serial and Batch Bundle · confidence high

Return empty with no allowed locations. For ordinary serial requests default missing warehouse to the allowed list and filter returned rows again. Otherwise remember floating demand, remove the quantity limit and filter by allowed warehouses before taking the first integer demand serials or allocating batches in order. Falsy demand returns all filtered rows.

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

`defaulting` · trigger `called-by:get_auto_data_rows` · applies to Serial and Batch Bundle · confidence high

Select serial name and warehouse and include batch for `has_batch_no`. Default sorting field to creation including LIFO, using contract expiry for Expiry. Combine posting date and time when no timestamp exists. Filter by item and unless `ignore_warehouse` require a nonnull warehouse, replacing that with supplied list membership or exact warehouse. Skip reservation entry lookup only for `ignore_reserved_stock`.

**Conditions**

- Warehouse restrictions apply unless ignored. Timestamp synthesis requires `posting_date` without `posting_datetime`.

**Evidence** [serial_and_batch_bundle.py L3140–3165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3140-L3165) `get_available_serial_nos`

**Tests cited** `TestSerialandBatchBundle.test_expiry_picks_serials_of_the_batch_that_expires_first`

---

<a id="e-stk-serial-237"></a>

### E-STK-SERIAL-237 · Prioritize the voucher's reserved serials

`integration` · trigger `called-by:get_auto_data_rows` · applies to Serial and Batch Bundle · confidence high

When reservations exist prefer `sales_order_item` for Delivery Note or Sales Invoice if supplied, otherwise resolve voucher references. For own reserved serials remove caller exclusions, apply batch restrictions and select by master filters. Return immediately when integer demand is covered. Otherwise recurse for the shortfall with reserved picking disabled and all own reserved names excluded. Without priority names exclude other documents' reservations.

**Conditions**

- Reservation lookup must be enabled and return entries. Priority requires matching reserved serials. Recursion requires positive `pending_qty`.

**Steps**

1. Resolve the current voucher's reservation references.
2. Filter the priority candidates and calculate uncovered demand.
3. Fill only the positive shortfall with priority turned off.

**Formula**

`pending_qty` = integer requested qty − count selected.

**Evidence** [serial_and_batch_bundle.py L3165–3197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3165-L3197) `get_available_serial_nos`; [serial_and_batch_bundle.py L3267–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3267-L3276) `get_reserved_serial_nos_in_stock`

**Tests cited** `TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos`

---

<a id="e-stk-serial-238"></a>

### E-STK-SERIAL-238 · Resolve serial inclusion and exclusion

`integration` · trigger `called-by:get_auto_data_rows` · applies to Serial and Batch Bundle · confidence high

Outside stock-level mode also exclude POS reservations. Merge explicit exclusions and deduplicate, then stop if batch filtering fails. With posting timestamp and nonzero integer demand but neither serial filter use paged historical selection. Other timestamped requests restrict to nonexcluded historical positives. Without timestamp, checking mode with an explicit list subtracts exclusions and stops if empty. Otherwise apply exclusions alone if any, else the serial list when present.

**Conditions**

- `for_stock_levels` suppresses POS exclusions independently of the reservation switch. A singular or plural serial filter disables historical paging.

**Evidence** [serial_and_batch_bundle.py L3199–3236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3199-L3236) `get_available_serial_nos`; [serial_and_batch_bundle.py L3239–3240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3239-L3240) `has_serial_no_filter`

**Tests cited** `TestSerialandBatchBundle.test_serial_availability_at_posting_cutoff`, `TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos`

---

<a id="e-stk-serial-239"></a>

### E-STK-SERIAL-239 · Page serial masters against historical stock

`integration` · trigger `called-by:get_available_serial_nos` · applies to Serial and Batch Bundle · confidence high

Load ledgers once and return empty without them. Scan ordered master pages from offset zero starting with the larger of integer demand and 500. For each page calculate historic positives for those names in checking mode, keeping page order. Advance by page size and double it until filled or no rows. Return only the requested prefix.

**Conditions**

- Historical paging is used for timestamped demand without explicit serial restrictions.

**Steps**

1. Load historical movements once.
2. Check each ordered page against the movement balances.
3. Double the page size while demand remains and return the requested prefix.

**Evidence** [serial_and_batch_bundle.py L3243–3264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3243-L3264) `get_serial_nos_in_stock_on`; [serial_and_batch_bundle.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L50-L50) `<module>`

**Tests cited** `TestSerialNo.test_backdated_auto_fetch_skips_serial_nos_out_of_stock_then`

---

<a id="e-stk-serial-240"></a>

### E-STK-SERIAL-240 · Limit serial selection to eligible batches

`integration` · trigger `called-by:get_available_serial_nos` · applies to Serial and Batch Bundle · confidence high

No supplied batches leaves filters alone. Unless `include_expired_batches` is set, retain requested names with missing expiry or expiry on or after the date derived from `expiry_from` then `posting_datetime`, default today. Fail selection if none survive. Apply membership in the remaining names.

**Conditions**

- A batch filter was supplied and expiration applies unless explicitly bypassed.

**Evidence** [serial_and_batch_bundle.py L3279–3290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3279-L3290) `set_batch_filter`; [serial_and_batch_bundle.py L3372–3386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3372-L3386) `get_non_expired_batches`; [serial_and_batch_bundle.py L4582–4584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4582-L4584) `get_expiry_from`; [data.py L119–129](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L129) `getdate`

**Tests cited** `TestBatch.test_backdated_delivery_picks_serials_of_a_batch_that_expired_after_its_posting_date`, `TestBatch.test_resized_material_issue_keeps_serials_of_an_expired_batch`

---
