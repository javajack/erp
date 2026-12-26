---
title: "E-STK-SERIAL: rules 001 to 120"
description: "Rule catalogue for Serial numbers, batches and serial-batch bundles, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Serial numbers, batches and serial-batch bundles](/kb/inventory/e-stk-serial/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-serial-001"></a>

### E-STK-SERIAL-001 · Batch identity and stock fields

`data-model` · trigger `onload` · applies to Batch · confidence high

Batch requires a unique, noncopying `batch_id` shown on creation and an Item limited to stock items with `has_batch_no`. The item becomes read-only after creation and the disabled switch then appears, initially off. Fetch `item_name` and `stock_uom` from Item and load its image into a hidden field. Show `parent_batch` only when populated. Keep supplier, source type and dynamic name, parent, `batch_qty`, `qty_to_produce` and `produced_qty` read-only. Manufacturing and expiry dates and description are editable. Both valuation and negative stock switches default off, with `use_batchwise_valuation` read-only and set once and `allow_negative_stock_for_batch` excluded from copies.

**Conditions**

- The identifier is shown on a new record. The disabled control appears on saved records. The parent link is visible only when it has a value.

**Evidence** [batch.json L1–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L1-L93) `<module>`; [batch.json L94–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L94-L216) `<module>`; [batch.py L152–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L152-L153) `Batch.onload`

---

<a id="e-stk-serial-002"></a>

### E-STK-SERIAL-002 · Batch access and navigation

`permission` · trigger `permissions` · applies to Batch · confidence high

Item Manager can read, create, edit, delete, email, export, import, print, report and share. Accounts, Delivery, Maintenance, Manufacturing and Sales users and managers plus Purchase Master Manager, Quality Manager and Sales Master Manager have selection only. Batch supports import, quick entry and change tracking. Default search places it at index 24. The dashboard follows `batch_no` into purchase invoices and receipts, sales invoices and deliveries, stock entries, bundles and quality inspections.

**Conditions**

- The grants depend on the user's assigned roles.

**Evidence** [batch.json L217–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L217-L303) `<module>`; [batch.json L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L1-L12) `<module>`; [batch_dashboard.py L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch_dashboard.py#L4-L13) `get_data`; [hooks.py L747–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L747-L773) `<module>`

---

<a id="e-stk-serial-003"></a>

### E-STK-SERIAL-003 · Serial identity and relationships

`data-model` · trigger `schema` · applies to Serial No · confidence high

A serial is named by its required unique noncopying `serial_no`. Require `item_code` and a remembered, set-once company. Fetch the item name if empty, description and integer warranty days. Read-only links include item group, brand, warehouse, batch, customer, asset, location and employee. Employee and source type bypass user permissions. Customer, asset, source type, dynamic reference and posting date do not copy. Work order and warranty and contract expiry dates are editable.

**Conditions**

- The item name is fetched only if empty. Copying omits the source, customer, asset and posting fields listed above.

**Evidence** [serial_no.json L1–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L1-L120) `<module>`; [serial_no.py L40–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L40-L73) `<module>`; [serial_no.json L121–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L121-L232) `<module>`; [serial_no.json L233–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L233-L315) `<module>`

---

<a id="e-stk-serial-004"></a>

### E-STK-SERIAL-004 · Serial states and roles

`permission` · trigger `permissions` · applies to Serial No · confidence high

Read-only stock status allows blank, Active, Inactive, Consumed, Delivered or Expired. Asset status appears for an asset and allows blank, Issue, Receipt or Transfer. Maintenance allows blank, Under Warranty, Out of Warranty, Under AMC or Out of AMC. Incoming `purchase_rate` is read-only. Item Manager and Stock Manager can create, read, write, delete, email, print and report. Only the former has share and the latter import and export. Stock User can read, email, print and report. Delivery Manager, Delivery User, Maintenance User and Quality Manager have selection only. Default search index is 23.

**Conditions**

- Asset status is visible only with a linked asset. Role grants are independent of serial status.

**Evidence** [serial_no.json L126–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L126-L189) `<module>`; [serial_no.py L40–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L40-L73) `<module>`; [serial_no.json L252–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L252-L268) `<module>`; [serial_no.json L313–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.json#L313-L379) `<module>`; [hooks.py L747–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L747-L773) `<module>`

---

<a id="e-stk-serial-005"></a>

### E-STK-SERIAL-005 · Bundle header and references

`data-model` · trigger `schema` · applies to Serial and Batch Bundle · confidence high

Require company, `item_code`, `voucher_type`, bulk-editable entries and `type_of_transaction` from Inward, Outward, Maintenance or Asset Repair. Show warehouse with company and require it except for Maintenance. Fetch hidden item group, item name and read-only tracking flags from Item. Dynamic `voucher_no`, read-only `voucher_detail_no`, `amended_from`, totals, average, cancellation and rejection flags do not copy. Only Purchase Receipt displays rejection. Flags default off. Also store `posting_datetime`, read-only `returned_against` and `is_packed`. The set-once `naming_series` defaults to `SABB-.########` with blank also allowed.

**Conditions**

- A company controls warehouse visibility. Maintenance exempts the warehouse requirement. Purchase Receipt alone exposes the rejection control.

**Evidence** [serial_and_batch_bundle.json L1–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L1-L143) `<module>`; [serial_and_batch_bundle.py L69–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L69-L102) `<module>`; [serial_and_batch_bundle.json L144–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L144-L251) `<module>`

---

<a id="e-stk-serial-006"></a>

### E-STK-SERIAL-006 · Bundle lifecycle rights

`permission` · trigger `permissions` · applies to Serial and Batch Bundle · confidence high

The bundle is submittable. System Manager and both user and manager roles in Purchase, Stock, Delivery and Manufacturing can create, read, edit, submit, cancel, delete, email, export, print, report and share. Accounts, Maintenance and Sales users and managers plus Quality Manager have selection only. No amendment grant is listed.

**Conditions**

- Role membership determines whether the user has full operations or selection alone.

**Evidence** [serial_and_batch_bundle.json L248–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L248-L365) `<module>`; [serial_and_batch_bundle.py L69–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L69-L102) `<module>`; [serial_and_batch_bundle.json L366–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.json#L366-L421) `<module>`

---

<a id="e-stk-serial-007"></a>

### E-STK-SERIAL-007 · Entry ownership and conditional fields

`data-model` · trigger `schema` · applies to Serial and Batch Entry · confidence high

Serial and Batch Entry is an editable child table without separate roles or required fields. Show `serial_no` and `batch_no` for the respective parent tracking flags equal to one. Store warehouse and floating quantity defaulting to one. Read-only `incoming_rate` is nonnegative, `outgoing_rate` is hidden and `stock_value_difference` and `stock_queue` are read-only. Display nonnegative `delivered_qty` only for Stock Reservation Entry. Hide `reference_for_reservation` and `is_outward`. Delivery and direction and cancellation flags or quantities default to zero. Item, posting time, voucher fields, transaction type, cancellation, reservation reference, delivered quantity, rates, value change and finished good links are read-only and excluded from copies. Show each finished good link when populated and the section when either exists.

**Conditions**

- Identifier visibility follows the parent tracking flags. Delivered quantity is specific to Stock Reservation Entry. Populated finished good references control their own display.

**Evidence** [serial_and_batch_entry.json L1–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_entry/serial_and_batch_entry.json#L1-L131) `<module>`; [serial_and_batch_entry.json L132–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_entry/serial_and_batch_entry.json#L132-L249) `<module>`; [serial_and_batch_entry.py L17–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_entry/serial_and_batch_entry.py#L17-L40) `<module>`

---

<a id="e-stk-serial-008"></a>

### E-STK-SERIAL-008 · Tracking indexes

`integration` · trigger `on_doctype_update` · applies to Serial and Batch Entry, Serial No, Serial and Batch Bundle · confidence high

On schema update, index entries by warehouse, batch and posting timestamp together and separately by serial and posting timestamp. Index bundle voucher number then type together, and serial master item, warehouse and creation together.

**Conditions**

- Each index is requested during the corresponding document type's schema update.

**Evidence** [serial_and_batch_entry.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_entry/serial_and_batch_entry.py#L45-L47) `on_doctype_update`; [serial_and_batch_bundle.py L4578–4579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4578-L4579) `on_doctype_update`; [serial_no.py L328–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L328-L329) `on_doctype_update`

**Tests cited** `TestSerialandBatchBundle.test_voucher_no_and_voucher_type_are_indexed`, `TestSerialandBatchBundle.test_serial_no_is_indexed_with_posting_datetime`

---

<a id="e-stk-serial-009"></a>

### E-STK-SERIAL-009 · Check eligibility for bulk updates

`state` · trigger `called-by:SerialandBatchBundle.update_child_table` · applies to Serial and Batch Entry · confidence high

Use the pre-save snapshot keyed by row name. Return false without updating if it is missing, if distinct existing names do not cover every current row or if the two name sets differ. Otherwise apply each change group and return true.

**Conditions**

- Only an unchanged set of existing child identities qualifies.

**Evidence** [entry_update.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/entry_update.py#L13-L21) `BundleEntryUpdate.update_changed_entries`; [entry_update.py L23–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/entry_update.py#L23-L33) `BundleEntryUpdate.get_saved_entries`

**Tests cited** `TestSerialandBatchBundle.test_bundle_submit_updates_entries_in_one_query`, `TestSerialandBatchBundle.test_saving_draft_bundle_keeps_changed_and_removed_entries`

---

<a id="e-stk-serial-010"></a>

### E-STK-SERIAL-010 · Group equal entry changes

`state` · trigger `called-by:SerialandBatchBundle.update_child_table` · applies to Serial and Batch Entry · confidence high

Compare valid nonvirtual values with dates converted to strings. Sort changed field and value pairs excluding name, docstatus, modified and `modified_by`. Group row names by this tuple, including the empty tuple, and update groups in chunks of 1000 by name. Always assign parent status, modification time and modifier along with each group's differences.

**Conditions**

- The snapshot and current identities match.

**Evidence** [entry_update.py L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/entry_update.py#L35-L40) `BundleEntryUpdate.group_by_changes`; [entry_update.py L58–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/entry_update.py#L58-L68) `get_changed_values`; [entry_update.py L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/entry_update.py#L6-L6) `<module>`; [entry_update.py L42–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/entry_update.py#L42-L55) `BundleEntryUpdate.update_entries`

**Tests cited** `TestSerialandBatchBundle.test_bundle_submit_updates_entries_in_one_query`

---

<a id="e-stk-serial-011"></a>

### E-STK-SERIAL-011 · Manual batch identity

`naming` · trigger `autoname` · applies to Batch · confidence high

A supplied `batch_id` becomes the name immediately. Otherwise read cached creation policy and series from Item and refuse missing identity when automatic batch creation is off.

**Conditions**

- Only a missing identifier requires `create_new_batch`.

**Settings**

- Item `create_new_batch` permits automatic naming.

**Refused when**

- When creation is disabled and no identifier is given, require an explicit batch identifier.

**Evidence** [batch.py L124–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L124-L136) `Batch.autoname`

---

<a id="e-stk-serial-012"></a>

### E-STK-SERIAL-012 · Batch number precedence and collisions

`naming` · trigger `autoname` · applies to Batch · confidence high

Use the item series first, then the global series if its switch converts to a nonzero integer, otherwise uppercase the first seven characters of a generated hash. Generate series names with the batch as context. Retry the hash while occupied and retry any generated identifier found in Batch before assigning the name.

**Conditions**

- Automatic naming runs while `batch_id` is empty.

**Steps**

1. Check the item pattern before the stock settings switch.
2. Generate a candidate in batch context or draw a hash.
3. Repeat the existence check until the candidate is unused.

**Settings**

- Stock Settings `use_naming_series` enables the global fallback.

**Porting notes**

- Existence checks alone cannot reserve an unused name against simultaneous inserts.

**Evidence** [batch.py L138–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L138-L150) `Batch.autoname`; [batch.py L26–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L26-L37) `get_name_from_hash`; [batch.py L256–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L256-L265) `Batch.get_name_from_naming_series`; [batch.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L40-L46) `batch_uses_naming_series`

**Tests cited** `TestBatch.test_batch_name_with_naming_series`, `TestBatch.test_naming_series_prefix_with_fieldname`

---

<a id="e-stk-serial-013"></a>

### E-STK-SERIAL-013 · Build the global batch series

`naming` · trigger `called-by:Batch.autoname` · applies to Batch · confidence high

Return an empty key when series naming is disabled. Otherwise take `naming_series_prefix` or `BATCH-`. For a nonempty string split at dots, uppercase each component unless it begins with an opening brace, rejoin with dots and append `.#####`. An empty string passed directly to the key builder yields an empty key.

**Conditions**

- Stock Settings `use_naming_series` determines whether to build the key.

**Settings**

- Stock Settings `naming_series_prefix` supplies the pattern.

**Evidence** [batch.py L79–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L79-L92) `get_batch_naming_series`; [batch.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L40-L46) `batch_uses_naming_series`; [batch.py L49–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L49-L61) `_get_batch_prefix`; [batch.py L64–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L64-L76) `_make_naming_series_key`

**Tests cited** `TestBatch.test_batch_name_with_naming_series`, `TestBatch.test_naming_series_prefix_is_not_rendered_as_jinja`, `TestBatch.test_naming_series_prefix_with_fieldname`

---

<a id="e-stk-serial-014"></a>

### E-STK-SERIAL-014 · Release the final batch number

`naming` · trigger `after_delete` · applies to Batch · confidence high

After deletion try to revert the current global batch series with the deleted name and document. Strip the counter pattern, accounting for a suffix after embedded hashes. For dotted prefixes resolve the prefix length and take the actual prefix and numeric remainder from the name. Otherwise remove the prefix to obtain the integer. Lock the series and decrement once only if its current number matches.

**Conditions**

- The series row must exist and match the deleted counter.

**Edge cases**

- The hook does not explicitly select the item series.

**Evidence** [batch.py L155–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L155-L156) `Batch.after_delete`; [batch.py L79–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L79-L92) `get_batch_naming_series`; [naming.py L438–490](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L438-L490) `revert_series_if_last`

**Tests cited** `TestBatch.test_naming_series_prefix_with_fieldname_reverts_on_delete`

---

<a id="e-stk-serial-015"></a>

### E-STK-SERIAL-015 · Batch item eligibility

`validation` · trigger `validate` · applies to Batch · confidence high

First check the cached item tracking flag. Only an explicit zero blocks the batch before valuation and date checks.

**Conditions**

- Item `has_batch_no` equals zero.

**Refused when**

- When tracking is disabled, tell the user the item cannot be batched.

**Evidence** [batch.py L158–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L158-L162) `Batch.validate`; [batch.py L164–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L164-L166) `Batch.item_has_batch_enabled`

**Tests cited** `TestBatch.test_item_has_batch_enabled`

---

<a id="e-stk-serial-016"></a>

### E-STK-SERIAL-016 · Company for batch valuation

`defaulting` · trigger `called-by:Batch.set_batchwise_valuation` · applies to Batch · confidence high

Prefer the supplied company flag. Otherwise read the cached company of the named source if both reference fields exist and the source schema has company. Failing a populated value use the session user's first company default, then Global Defaults.

**Conditions**

- The source lookup needs both `reference_doctype` and `reference_name` and a company field.

**Settings**

- Global Defaults `default_company` is the last fallback.

**Evidence** [batch.py L190–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L190-L204) `Batch.get_company`; [__init__.py L13–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L13-L26) `get_default_company`

---

<a id="e-stk-serial-017"></a>

### E-STK-SERIAL-017 · Freeze batch valuation policy

`defaulting` · trigger `validate` · applies to Batch · confidence high

For new batches use the cached item `valuation_method` or, if blank, the company's method when company is supplied. Without a company the fallback is Stock Settings then FIFO. Set `use_batchwise_valuation` off only for Moving Average with the opt-out enabled. Set it on otherwise. Existing batches are unchanged.

**Conditions**

- The batch is new. Disabling requires Moving Average and `do_not_use_batchwise_valuation`.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` enables pooled moving average.
- Stock Settings `valuation_method` supplies a fallback without a company.

**Evidence** [batch.py L206–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L206-L218) `Batch.set_batchwise_valuation`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

**Tests cited** `TestBatch.test_basic_batch_wise_valuation`, `TestBatch.test_update_batch_properties`

---

<a id="e-stk-serial-018"></a>

### E-STK-SERIAL-018 · Manufacture date and date ordering

`defaulting` · trigger `validate` · applies to Batch · confidence high

Keep a supplied `manufacturing_date`. Otherwise use the source `posting_date` when both references and that field exist, falling back to today. Compare the resulting date to `expiry_date` when both are present. Equal dates pass.

**Conditions**

- Only missing manufacture dates are filled. Both dates must exist to compare.

**Refused when**

- If expiry precedes manufacture, reject the date order and identify the two dates.

**Evidence** [batch.py L158–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L158-L162) `Batch.validate`; [batch.py L223–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L223-L236) `Batch.set_manufacturing_date`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

**Tests cited** `TestBatch.test_auto_created_batch_expiry_counts_from_receipt_date`, `TestBatch.test_batch_with_only_expiry_date_cannot_expire_before_manufacturing`

---

<a id="e-stk-serial-019"></a>

### E-STK-SERIAL-019 · Derive batch expiry

`defaulting` · trigger `before_save` · applies to Batch · confidence high

For missing expiry with cached item expiry tracking and a truthy shelf life, add that many days to manufacture. Keep explicit expiry unchanged and allow missing expiry for untracked items.

**Conditions**

- The item `has_expiry_date` and the batch lacks `expiry_date`. Calculation requires `shelf_life_in_days`.

**Settings**

- Item `has_expiry_date` requires expiry and `shelf_life_in_days` supplies the duration.

**Refused when**

- If tracked expiry remains missing, request shelf life on the linked item.

**Formula**

`expiry_date` = `manufacturing_date` + `shelf_life_in_days` in days.

**Evidence** [batch.py L220–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L220-L221) `Batch.before_save`; [batch.py L238–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L238-L254) `Batch.set_expiry_date`

**Tests cited** `TestBatch.test_auto_created_batch_expiry_counts_from_receipt_date`

---

<a id="e-stk-serial-020"></a>

### E-STK-SERIAL-020 · Recount total batch stock

`calculation` · trigger `api:erpnext.stock.doctype.batch.batch.Batch.recalculate_batch_qty` · applies to Batch · confidence high

Require write permission on the batch. Request stock levels for its item and name including negative quantities and ignoring reservations. Sum all returned quantities from zero, persist `batch_qty` only on a difference and always alert the user to the resulting quantity.

**Conditions**

- The caller must have write access.

**Refused when**

- Deny a recount to users lacking write access.

**Formula**

`batch_qty` = sum of returned qty, or zero without rows.

**Evidence** [batch.py L169–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L169-L188) `Batch.recalculate_batch_qty`

**Tests cited** `TestBatch.test_warehouse_restricted_user_updates_total_batch_qty`, `TestBatch.test_total_batch_qty`

---

<a id="e-stk-serial-021"></a>

### E-STK-SERIAL-021 · Permission-filtered quantity request

`permission` · trigger `api:erpnext.stock.doctype.batch.batch.get_batch_qty` · applies to Batch · confidence high

Require Batch selection and check user restrictions on any specified warehouse. Pass batch, warehouse, item, creation, posting timestamp or date and time, ignored vouchers and stock flags to the stock quantity helper. Stock levels, negative inclusion, future-check suppression and reservation bypass all default off. Return its result directly with a warehouse or no data. Otherwise retain only rows whose warehouse appears in an unrestricted-length permission-aware list of the result warehouses.

**Conditions**

- Batch selection is mandatory. Warehouse checks depend on whether a warehouse is supplied.

**Refused when**

- Refuse without Batch selection rights.
- Deny a specified warehouse that is missing or outside user restrictions.

**Evidence** [batch.py L269–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L269-L324) `get_batch_qty`; [__init__.py L235–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L258) `require_user_permission`

**Tests cited** `TestBatch.test_batch_stock_endpoints_need_batch_access`, `TestBatch.test_batch_qty_respects_warehouse_user_permissions`, `TestBatch.test_get_batch_qty`, `TestBatch.test_ignore_reserved_qty`

---

<a id="e-stk-serial-022"></a>

### E-STK-SERIAL-022 · Oldest batches by expiry

`integration` · trigger `api:erpnext.stock.doctype.batch.batch.get_batches_by_oldest` · applies to Batch · confidence high

Require Batch selection and request item quantities for the warehouse. Pair each result row with its batch expiry, sort ascending with missing dates last and preserve ties. Return an empty list without stock.

**Conditions**

- The caller must have Batch selection and a nonempty result is needed for sorting.

**Refused when**

- Users without Batch selection cannot access the lookup.

**Evidence** [batch.py L328–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L328-L346) `get_batches_by_oldest`

**Tests cited** `TestBatch.test_batch_stock_endpoints_need_batch_access`

---

<a id="e-stk-serial-023"></a>

### E-STK-SERIAL-023 · Create the split destination

`defaulting` · trigger `called-by:split_batch` · applies to Batch · confidence high

Insert a batch for the specified item and optional new identifier with `parent_batch` set to the original. Copy manufacture, expiry, supplier and valuation switch and pass the warehouse company as a flag. New-batch validation can reset valuation under [E-STK-SERIAL-017](/kb/rules/e-stk-serial-1/#e-stk-serial-017).

**Conditions**

- The caller is splitting an existing batch.

**Evidence** [batch.py L399–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L399-L411) `make_split_batch`; [batch.py L350–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L350-L354) `split_batch`

**Tests cited** `TestBatch.test_split_batch_keeps_source_dates_and_parent`

---

<a id="e-stk-serial-024"></a>

### E-STK-SERIAL-024 · Build both sides of a split

`integration` · trigger `called-by:split_batch` · applies to Batch · confidence high

Create a draft outward Stock Entry bundle with the source batch mapped to the converted quantity and current date and time. For serialized items save an inward bundle with the same serials, one unit each in the destination batch. Otherwise create another unsubmitted bundle mapping the destination to the same quantity. Both sides share item, warehouse and company.

**Conditions**

- The cached item `has_serial_no` selects the serial path. Other items use batch quantities.

**Evidence** [batch.py L414–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L414-L440) `make_batch_bundle`; [batch.py L356–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L356-L376) `split_batch`; [batch.py L443–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L443-L461) `make_split_serial_bundle`

**Tests cited** `TestBatch.test_split_batch_moves_the_serial_nos_of_a_serial_and_batch_item`, `TestBatch.test_split_batch_of_returned_serial_nos`

---

<a id="e-stk-serial-025"></a>

### E-STK-SERIAL-025 · Post a split by repacking

`posting` · trigger `api:erpnext.stock.doctype.batch.batch.split_batch` · applies to Batch, Stock Entry · confidence high

The POST operation takes company from the warehouse, creates the destination and converts the requested quantity to float. After preparing the two bundles it creates a Repack Stock Entry with equal quantities of the same item leaving and entering that warehouse. Set its entry type, insert and submit it and return the new batch name.

**Conditions**

- A split request supplies source batch, item, warehouse and quantity.

**Steps**

1. Create the destination, then prepare outward and inward allocations.
2. Attach them in that order and submit the repack.

**Edge cases**

- For split cost and cancellation, see [E-STK-SERIAL-326](/kb/rules/e-stk-serial-3/#e-stk-serial-326) through [E-STK-SERIAL-328](/kb/rules/e-stk-serial-3/#e-stk-serial-328).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Destination batch in the same warehouse | Original batch in that warehouse | Equal item quantities through Repack. The split request specifies no monetary rate. | The Stock Entry controls reversal under E-STK-SERIAL-303. |

**Evidence** [batch.py L350–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L350-L396) `split_batch`; [batch.py L349–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L349-L350) `split_batch`

**Tests cited** `TestBatch.test_batch_split`, `TestBatch.test_split_batch_keeps_source_dates_and_parent`, `TestBatch.test_split_batch_moves_the_serial_nos_of_a_serial_and_batch_item`

---

<a id="e-stk-serial-026"></a>

### E-STK-SERIAL-026 · Diagnose missing batch on serials

`validation` · trigger `called-by:validate_serial_no_with_batch` · applies to Batch · confidence high

This failure handler compares the first serial's cached item with the requested item. If they match it still fails, listing links to every serial without a batch result.

**Conditions**

- The caller supplies a nonempty serial list for a failed batch lookup.

**Refused when**

- A mismatched first serial is identified as belonging to another item.
- Otherwise report that no batch was found for the listed serial or serials.

**Evidence** [batch.py L464–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L464-L475) `validate_serial_no_with_batch`

---

<a id="e-stk-serial-027"></a>

### E-STK-SERIAL-027 · Create a batch for a voucher

`permission` · trigger `called-by:SerialBatchCreation.create_batch` · applies to Batch · confidence high

If cached Item tracking is enabled, mark the supplied data as Batch, insert without checking batch permissions and return the name. Otherwise return no value.

**Conditions**

- The item must have `has_batch_no` enabled.

**Evidence** [batch.py L478–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L478-L482) `make_batch`

**Tests cited** `TestBatch.test_autocreation_of_batches`

---

<a id="e-stk-serial-028"></a>

### E-STK-SERIAL-028 · Direct point of sale batch total

`calculation` · trigger `api:erpnext.stock.doctype.batch.batch.get_pos_reserved_batch_qty` · applies to Batch · confidence high

Require Batch selection and parse a string filter as JSON. Join submitted POS Invoice and submitted item rows by parent and match item, warehouse and direct batch. Require a null consolidation link and status other than Consolidated. Convert the stock quantity sum to float without a separate return sign adjustment.

**Conditions**

- Both records are submitted and the invoice is unconsolidated. All three filter values must match.

**Refused when**

- Without Batch selection, refuse access to the total.

**Formula**

Reserved quantity = float of sum of `stock_qty`.

**Evidence** [batch.py L486–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L486-L516) `get_pos_reserved_batch_qty`

**Tests cited** `TestBatch.test_batch_stock_endpoints_need_batch_access`

---

<a id="e-stk-serial-029"></a>

### E-STK-SERIAL-029 · Collect automatic batch quantities

`calculation` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_outward` · applies to Batch · confidence high

If a posting date is present, combine it with posting time into `posting_datetime`. Aggregate automatic selections in first-seen order by batch, or by batch and warehouse when `based_on_warehouse` is set. Empty selections produce an empty map.

**Conditions**

- Only a supplied `posting_date` replaces the timestamp. The grouping flag selects the key.

**Formula**

Each key receives the sum of its selected quantities.

**Evidence** [batch.py L519–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L519-L541) `get_available_batches`

---

<a id="e-stk-serial-030"></a>

### E-STK-SERIAL-030 · Convert bundle batches to magnitudes

`calculation` · trigger `called-by:get_batch_no` · applies to Batch · confidence high

Read the batch map for the supplied bundle and accumulate absolute quantities by batch in a zero-default map. An empty input map produces no keys.

**Formula**

Quantity per batch = sum of absolute qty values for that key.

**Evidence** [batch.py L544–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L544-L552) `get_batch_no`

---

<a id="e-stk-serial-031"></a>

### E-STK-SERIAL-031 · Prohibit direct opening location

`validation` · trigger `validate` · applies to Serial No · confidence high

The ledger bypass `via_stock_ledger` starts false. A new serial may be created without a warehouse. Assigning one directly blocks validation unless the ledger bypass is set. Otherwise calculate maintenance status then check changes.

**Conditions**

- The serial is local, has a warehouse and lacks `via_stock_ledger`.

**Refused when**

- Reject a new direct location and direct the user to receive stock through a stock entry or purchase receipt.

**Evidence** [serial_no.py L79–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L79-L89) `SerialNo.validate`; [serial_no.py L75–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L75-L77) `SerialNo.__init__`

**Tests cited** `TestSerialNo.test_cannot_create_direct`

---

<a id="e-stk-serial-032"></a>

### E-STK-SERIAL-032 · Protect stock-controlled serial data

`validation` · trigger `validate` · applies to Serial No · confidence high

Skip new records and ledger-driven changes. Otherwise compare `item_code`, warehouse, `batch_no`, status, company, customer and `purchase_rate` in that order and stop at the first changed field.

**Conditions**

- The document is existing and `via_stock_ledger` is false.

**Refused when**

- If any managed field changes, reject the edit and identify its label.

**Evidence** [serial_no.py L91–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L91-L100) `SerialNo.validate_warehouse`; [serial_no.py L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L29-L37) `<module>`

**Tests cited** `TestSerialNo.test_stock_managed_fields_cannot_be_edited`

---

<a id="e-stk-serial-033"></a>

### E-STK-SERIAL-033 · Resolve warranty and contract status

`state` · trigger `validate` · applies to Serial No · confidence high

Clear `maintenance_status` when both dates are absent. Apply these assignments in order, with later matches winning. Expired warranty sets Out of Warranty, expired contract sets Out of AMC, current contract sets Under AMC and current warranty sets Under Warranty. Expiry strictly before today counts as expired and today still counts as covered.

**Conditions**

- Each assignment requires the corresponding `warranty_expiry_date` or `amc_expiry_date`. When both dates are absent the result is cleared.

**Evidence** [serial_no.py L102–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L102-L116) `SerialNo.set_maintenance_status`

---

<a id="e-stk-serial-034"></a>

### E-STK-SERIAL-034 · Refresh elapsed coverage

`automation` · trigger `scheduler:daily_maintenance` · applies to Serial No · confidence high

Daily maintenance loads serials where either expiry is earlier than today and `maintenance_status` is neither Out of Warranty nor Out of AMC. Recalculate each using the maintenance precedence and write the field directly. Other serials remain untouched.

**Conditions**

- At least one date has elapsed and the stored status passes the SQL exclusion.

**Edge cases**

- Null statuses do not satisfy the exclusion predicate.

**Evidence** [serial_no.py L189–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L189-L198) `update_maintenance_status`; [hooks.py L569–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L575) `<module>`

---

<a id="e-stk-serial-035"></a>

### E-STK-SERIAL-035 · Protect serials used in legacy stock

`validation` · trigger `on_trash` · applies to Serial No · confidence high

Search noncancelled stock ledger rows for this item whose serial text contains the name. Only an exact token matching the uppercased name after splitting and trimming prevents deletion. Substrings alone pass.

**Conditions**

- The legacy serial field must match both the initial pattern and the exact token test.

**Refused when**

- If stock usage is found, refuse deletion and identify the serial.

**Evidence** [serial_no.py L118–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L118-L136) `SerialNo.on_trash`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`

---

<a id="e-stk-serial-036"></a>

### E-STK-SERIAL-036 · Generate unused serial names

`naming` · trigger `called-by:WorkOrder.make_serial_nos` · applies to Serial No · confidence high

Repeat for the integer-converted quantity, generating a Serial No series name with the supplied document. If already stored, recurse for another. Return the generated list without inserting. Nonpositive counts yield no names.

**Conditions**

- Only existing names trigger retries.

**Porting notes**

- There is no explicit retry limit or reservation of generated names here.

**Evidence** [serial_no.py L139–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L139-L144) `get_available_serial_nos`; [serial_no.py L147–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L147-L151) `get_new_serial_number`

---

<a id="e-stk-serial-037"></a>

### E-STK-SERIAL-037 · Normalize serial input

`integration` · trigger `called-by:auto_fetch_serial_number` · applies to Serial No · confidence high

Keep lists unchanged in the parser. For other values trim the string, treat commas like newlines, trim each token and discard blanks. The cleaner returns an empty string for false input and otherwise joins parsed tokens with newlines.

**Conditions**

- Lists bypass parsing. Empty input bypasses cleaning.

**Evidence** [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_no.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L181-L186) `clean_serial_no_string`

---

<a id="e-stk-serial-038"></a>

### E-STK-SERIAL-038 · Map supplied bundles to serials

`integration` · trigger `called-by:process_stock_ledger_entries` · applies to Serial No · confidence high

Read parent and serial from every entry whose parent is in the requested bundles. Append to a list per encountered parent without ordering, deduplication or a status filter.

**Conditions**

- Only entries for requested parents contribute.

**Evidence** [serial_no.py L170–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L170-L178) `get_serial_nos_from_sle_list`

---

<a id="e-stk-serial-039"></a>

### E-STK-SERIAL-039 · Fetch serial names for a form

`integration` · trigger `api:erpnext.stock.doctype.serial_no.serial_no.auto_fetch_serial_number` · applies to Serial No · confidence high

Require warehouse selection. Use an empty exclusion list if absent, otherwise decode the exclusion input, join with newlines and normalize through the serial cleaner and parser. A supplied batch filter becomes the decoded list or a singleton containing the original value. Use posting date as expiry threshold. For POS Invoice extend exclusions with reserved serials. Fetch candidates and sort the selected names ascending.

**Conditions**

- Warehouse access is required. Batch and posting filters are optional and POS exclusions require `for_doctype` equal to POS Invoice.

**Refused when**

- Deny selection when the warehouse cannot be selected.

**Evidence** [serial_no.py L202–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L202-L236) `auto_fetch_serial_number`

**Tests cited** `TestSerialNo.test_serial_auto_fetch_checks_warehouse_permission`, `TestSerialNo.test_auto_fetch`

---

<a id="e-stk-serial-040"></a>

### E-STK-SERIAL-040 · Net direct POS serial reservations

`calculation` · trigger `api:erpnext.stock.doctype.serial_no.serial_no.get_pos_reserved_serial_nos` · applies to Serial No · confidence high

Decode string filters as JSON and require POS Invoice read and warehouse selection. Read nonblank serial text for matching item and warehouse on submitted invoice and submitted child. Append tokens for ordinary sales and remove one matching occurrence per return token, skipping unmatched returns. This query has no consolidation condition.

**Conditions**

- Both rows are submitted and serial text is populated. Only `is_return` equal to zero or one contributes.

**Refused when**

- Deny without POS Invoice read access.
- Deny without warehouse selection access.

**Formula**

Remaining occurrences per serial = maximum of zero and sales occurrences less return occurrences.

**Evidence** [serial_no.py L240–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L240-L278) `get_pos_reserved_serial_nos`

**Tests cited** `TestSerialNo.test_pos_screen_reservation_lookup_requires_pos_invoice_and_warehouse_permission`

---

<a id="e-stk-serial-041"></a>

### E-STK-SERIAL-041 · Select form candidates in creation order

`integration` · trigger `called-by:auto_fetch_serial_number` · applies to Serial No · confidence high

Read Serial No names for the exact item and warehouse ordered by creation ascending, limited to qty or one if falsy. Exclude supplied names and restrict to selected batches when those lists are nonempty. Only with an expiry threshold left join Batch and require expiry on or after it, treating missing expiry as `4000-12-31`. There is no historical stock test here.

**Conditions**

- Item and warehouse match. Exclusions, batches and expiry threshold apply only when truthy.

**Evidence** [serial_no.py L281–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L281-L312) `fetch_serial_numbers`

**Tests cited** `TestSerialNo.test_auto_fetch`

---

<a id="e-stk-serial-042"></a>

### E-STK-SERIAL-042 · Unwrap outward choices

`integration` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_outward` · applies to Serial No · confidence high

Pass the caller's filters to bundle serial availability. Return `serial_no` values in result order or an empty list when there are no results.

**Evidence** [serial_no.py L315–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L315-L325) `get_serial_nos_for_outward`

---

<a id="e-stk-serial-043"></a>

### E-STK-SERIAL-043 · Probe for direct batch history

`integration` · trigger `called-by:DeprecatedBatchNoValuation.get_sle_for_batches` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Return false for no batches. Otherwise request-cache whether any ledger row names a requested batch directly, stopping after one hit. Cancelled rows, unrelated items and other warehouses can trigger the more selective aggregate.

**Conditions**

- The input tuple is nonempty.

**Porting notes**

- The cached answer assumes no new direct history within a request.

**Evidence** [deprecated_serial_batch.py L16–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L16-L36) `has_legacy_batch_ledgers`; [deprecated_serial_batch.py L15–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L15-L16) `has_legacy_batch_ledgers`

**Tests cited** `TestSerialandBatchBundle.test_old_batch_valuation`

---

<a id="e-stk-serial-044"></a>

### E-STK-SERIAL-044 · Supplement serial value from old records

`calculation` · trigger `called-by:calculate_stock_value_change` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

If `old_serial_nos` is absent or empty leave `stock_value_change` untouched. Otherwise add the floating legacy incoming total unless cancelled, in which case add zero.

**Conditions**

- Old serials are present and `is_cancelled` is false for valuation.

**Formula**

New change = previous change + legacy incoming total.

**Evidence** [deprecated_serial_batch.py L46–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L46-L58) `DeprecatedSerialNoValuation.calculate_stock_value_from_deprecarated_ledgers`

**Tests cited** `TestSerialandBatchBundle.test_old_serial_no_valuation`, `TestSerialandBatchBundle.test_serial_no_valuation_for_legacy_ledgers`

---

<a id="e-stk-serial-045"></a>

### E-STK-SERIAL-045 · Prefer compatible serial purchase rates

`calculation` · trigger `called-by:DeprecatedSerialNoValuation.calculate_stock_value_from_deprecarated_ledgers` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use `posting_datetime` or combine supplied posting date and time. Index requested serial masters case-insensitively. For each serial use its nonzero `purchase_rate` when company matches and either outside reposting or the suppression setting is off. Otherwise use the last qualifying inward ledger rate if found. Increment the per-serial accumulator and add its resulting value to the total after each hit.

**Conditions**

- Master pricing requires a matching company, truthy rate and no simultaneous `through_repost_item_valuation` and suppression.

**Settings**

- Stock Reposting Settings `do_not_fetch_incoming_rate_from_serial_no` suppresses master pricing during repost.

**Formula**

Total = sum of updated `serial_no_incoming_rate` values at each hit.

**Evidence** [deprecated_serial_batch.py L66–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L66-L103) `DeprecatedSerialNoValuation.get_incoming_value_for_serial_nos`

**Tests cited** `TestSerialandBatchBundle.test_old_serial_no_valuation`, `TestSerialandBatchBundle.test_serial_no_valuation_for_legacy_ledgers`

---

<a id="e-stk-serial-046"></a>

### E-STK-SERIAL-046 · Find the latest direct receipt

`integration` · trigger `called-by:DeprecatedSerialNoValuation.get_incoming_value_for_serial_nos` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Select incoming rate, quantity and value change of the latest noncancelled positive movement for this item, company and warehouse at or before the cutoff. Require a null bundle and a serial matching both substring and complete newline-delimited token. Order descending by posting timestamp then creation and take at most one.

**Conditions**

- Only unbundled positive stock with an exact serial qualifies.

**Porting notes**

- MariaDB forces the item, warehouse, posting and creation index.

**Evidence** [deprecated_serial_batch.py L105–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L105-L130) `DeprecatedSerialNoValuation.get_last_inward_sle_for_serial_no`

**Tests cited** `TestSerialandBatchBundle.test_serial_no_valuation_for_legacy_ledgers`

---

<a id="e-stk-serial-047"></a>

### E-STK-SERIAL-047 · Aggregate earlier direct batch history

`calculation` · trigger `called-by:DeprecatedBatchNoValuation.calculate_avg_rate_from_deprecarated_ledgers` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip empty batchwise sets or a negative legacy probe. Lock and group noncancelled direct nonnull requested batches for this item and warehouse, excluding the current row when named. Apply an inclusive stock closing lower bound if supplied. With posting time include earlier rows and equal-time rows created strictly earlier, or use strictly before posting plus one millisecond if creation is missing. Without posting time omit the upper bound.

**Conditions**

- The sorted batchwise set has direct history. Name, posting, creation and `stock_closing_from_datetime` bounds apply when present.

**Formula**

Per batch, `batch_value` = sum of `stock_value_difference` and `batch_qty` = sum of `actual_qty`.

**Evidence** [deprecated_serial_batch.py L152–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L152-L202) `DeprecatedBatchNoValuation.get_sle_for_batches`

**Tests cited** `TestSerialandBatchBundle.test_old_batch_valuation`, `TestSerialandBatchBundleLogic.test_batchwise_valuation_for_same_posting_datetime_entries`

---

<a id="e-stk-serial-048"></a>

### E-STK-SERIAL-048 · Merge direct batch totals

`calculation` · trigger `called-by:BatchNoValuation.calculate_avg_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For each direct aggregate add its floating value and quantity to the corresponding batch balances. Empty results leave both maps unchanged.

**Conditions**

- A legacy aggregate exists.

**Formula**

`stock_value_differece` increases by `batch_value` and `available_qty` increases by `batch_qty`.

**Evidence** [deprecated_serial_batch.py L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L140-L144) `DeprecatedBatchNoValuation.calculate_avg_rate_from_deprecarated_ledgers`

**Tests cited** `TestSerialandBatchBundle.test_old_batch_valuation`

---

<a id="e-stk-serial-049"></a>

### E-STK-SERIAL-049 · Choose per-batch moving average pools

`state` · trigger `called-by:DeprecatedBatchNoValuation.set_balance_value_from_sl_entries` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Cache a single decision on the valuation object using item and ledger company. Only Moving Average with the global opt-out disabled uses individual pools for historically non-batchwise lots. Reuse the decision on subsequent calls.

**Conditions**

- The decision is computed only when the instance cache is absent.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` prevents separate pools when enabled.

**Evidence** [deprecated_serial_batch.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L538-L546) `DeprecatedBatchNoValuation.use_batch_pool_for_moving_average`; [deprecated_serial_batch.py L533–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L533-L536) `DeprecatedBatchNoValuation.get_valuation_method`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-050"></a>

### E-STK-SERIAL-050 · Load previous warehouse balance and queue

`integration` · trigger `called-by:DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use `prev_sle` if the attribute exists, otherwise lock the last noncancelled ledger row for item and warehouse, excluding the current name and bundle when supplied. Use posting timestamp or combined date and time. Select earlier timestamps plus equal timestamps created earlier, or strictly before posting plus one millisecond without creation. Sort by posting then creation descending, returning an empty mapping if absent. Copy a truthy queue, decoding strings as JSON with empty-list fallback, then merge direct and bundle balances.

**Conditions**

- Lookup runs only without the previous-row attribute. Queue copying requires a prior row and queue.

**Evidence** [deprecated_serial_batch.py L298–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L298-L310) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`; [deprecated_serial_batch.py L386–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L386-L432) `DeprecatedBatchNoValuation.get_last_sle_for_non_batch`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-051"></a>

### E-STK-SERIAL-051 · Recover direct non-batchwise balances

`calculation` · trigger `called-by:DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip without a direct history hit. Join Batch and lock noncancelled requested direct batches for item and warehouse excluding the named current row. Use posting timestamp or combine date and time, including earlier postings and strictly earlier creations on ties, or strictly before posting plus one millisecond without creation. Group quantities and values per batch. In separate pool mode require `use_batchwise_valuation` off and add both sums to that pool. Otherwise add the previous warehouse balances for each returned batch with nonzero accumulated availability.

**Conditions**

- Direct history exists. Separate pooling restricts eligible batches. The ordinary path requires nonzero `available_qty` for balance addition.

**Formula**

Always add sum of `actual_qty` to availability. Separate pools add that sum and sum of `stock_value_difference` to quantity and value respectively.

**Evidence** [deprecated_serial_batch.py L318–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L318-L384) `DeprecatedBatchNoValuation.set_balance_value_from_sl_entries`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`

---

<a id="e-stk-serial-052"></a>

### E-STK-SERIAL-052 · Resolve bundle pool time boundary

`integration` · trigger `called-by:DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use posting timestamp or combined posting date and time. Prefer the ledger creation, then look it up by current bundle among uncancelled ledgers. If unresolved include entries strictly before posting plus one millisecond. Otherwise include earlier postings and equal postings only when the candidate parent has an uncancelled ledger created strictly earlier.

**Conditions**

- A missing creation triggers lookup only with a bundle. Equal-time comparison uses ledger creation.

**Evidence** [deprecated_serial_batch.py L440–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L440-L481) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`

**Tests cited** `TestSerialandBatchBundleLogic.test_batchwise_valuation_for_same_posting_datetime_entries`, `TestSerialandBatchBundleLogic.test_batchwise_valuation_when_bundle_created_before_the_sle`

---

<a id="e-stk-serial-053"></a>

### E-STK-SERIAL-053 · Merge bundle pool balances

`calculation` · trigger `called-by:DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Lock submitted uncancelled Inward and Outward entries for the item, warehouse and requested nonnull batches joined to Batch under the pool time boundary. Exclude Pick List and any supplied current parent. In separate pool mode keep only batches with `use_batchwise_valuation` off and accumulate their quantity and value sums. Otherwise, with a prior ledger, overwrite balances for every available key with its warehouse balances.

**Conditions**

- Only eligible entries contribute. Warehouse replacement needs ordinary pooling and `last_sle`.

**Formula**

Add sum of qty to `available_qty` per batch. Separate pools add summed qty and `stock_value_difference`, otherwise assign `stock_value` and `qty_after_transaction` to value and quantity.

**Evidence** [deprecated_serial_batch.py L483–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L483-L531) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-054"></a>

### E-STK-SERIAL-054 · Fallback pool price

`calculation` · trigger `called-by:DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Subtract available quantities and accumulated values of batchwise lots from the last warehouse quantity and stock value. Divide residual value by residual quantity only when both are positive. Otherwise use full warehouse value divided by quantity when both are positive, else zero. Missing prior data acts as zero.

**Conditions**

- The residual pair takes precedence over the full pair and both require positive components.

**Formula**

Residual rate = (`total_value` − sum of batchwise values) / (`total_qty` − sum of batchwise quantities).

**Evidence** [deprecated_serial_batch.py L265–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L265-L290) `DeprecatedBatchNoValuation.get_pooled_fallback_rate`

**Tests cited** `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-055"></a>

### E-STK-SERIAL-055 · Guard against drained pools

`calculation` · trigger `called-by:DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use the batch balance ratio only if both floating quantity and value exceed zero. Use the caller's fallback rate for zero, negative or missing balances.

**Conditions**

- Both `balance_qty` and `balance_value` must be positive.

**Formula**

Rate = `balance_value` / `balance_qty` when eligible, else `fallback_rate`.

**Evidence** [deprecated_serial_batch.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L250-L263) `DeprecatedBatchNoValuation.get_non_batchwise_avg_rate`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-056"></a>

### E-STK-SERIAL-056 · Apply signed non-batchwise movement

`calculation` · trigger `called-by:BatchNoValuation.calculate_avg_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip without non-batchwise lots. Initialize zero balance maps, load history and calculate one fallback. For each selected lot in this set record its average and pre-movement balance value. Add the signed movement value to the combined change and pool value and add signed quantity to pool quantity.

**Conditions**

- Only requested lots in `non_batchwise_valuation_batches` participate.

**Formula**

Movement value = `batch_avg_rate` for this lot × ledger quantity.

**Evidence** [deprecated_serial_batch.py L210–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L210-L234) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-057"></a>

### E-STK-SERIAL-057 · Persist pool pricing on named entries

`state` · trigger `called-by:BatchNoValuation.calculate_avg_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Write the signed value change and absolute average as `incoming_rate` to the child identified by the ledger name. Leave direct legacy rows and unnamed allocations unwritten.

**Conditions**

- The lot is non-batchwise, the stock ledger has `serial_and_batch_bundle` and the allocation has a name.

**Formula**

`stock_value_difference` = `batch_avg_rate` × signed qty.

**Evidence** [deprecated_serial_batch.py L221–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L221-L248) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-058"></a>

### E-STK-SERIAL-058 · Classify a serial issue

`state` · trigger `called-by:get_serial_no_status` · applies to Stock Ledger Entry, Serial and Batch Bundle, Serial No · confidence high

Start Inactive. Negative quantities outside Purchase Invoice and Purchase Receipt become Delivered, except Stock Entry for Manufacture, Material Issue, Repack or Material Consumption for Manufacture becomes Consumed. Cancellation resets negative reconciliation or consumed issues to Inactive. Purchase issues remain Inactive regardless.

**Conditions**

- Only negative nonpurchase movements change the default. Cancellation requires `is_cancelled` equal to one.

**Evidence** [serial_batch_bundle.py L57–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L57-L72) `get_status_for_serial_nos`; [serial_batch_bundle.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L29-L35) `<module>`; [serial_batch_bundle.py L614–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L614-L615) `SerialBatchBundle.get_status_for_serial_nos`

**Tests cited** `TestSerialNo.test_cancelled_stock_reconciliation_marks_serials_inactive`, `TestSerialNo.test_purchase_return_marks_serial_inactive`

---

<a id="e-stk-serial-059"></a>

### E-STK-SERIAL-059 · Resolve final serial status

`state` · trigger `called-by:SerialBatchBundle.update_serial_no_status_warehouse` · applies to Stock Ledger Entry, Serial and Batch Bundle, Serial No · confidence high

A positive quantity with a warehouse gives Active. Otherwise use the issue classification, overriding negative Stock Entry for Disassemble or Material Receipt to Inactive. In the database update, a warehouse always wins. Without one, cancellation makes a serial Inactive if `reference_name` equals the voucher number and otherwise preserves the calculated status.

**Conditions**

- The cancellation override requires no assigned warehouse and a matching voucher reference.

**Evidence** [serial_batch_bundle.py L43–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L43-L54) `get_serial_no_status`; [serial_batch_bundle.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L29-L35) `<module>`; [serial_batch_bundle.py L75–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L75-L82) `get_serial_no_status_term`

**Tests cited** `TestSerialNo.test_cancelled_stock_reconciliation_marks_serials_inactive`, `TestSerialNo.test_purchase_return_marks_serial_inactive`

---

<a id="e-stk-serial-060"></a>

### E-STK-SERIAL-060 · Process tracking with each ledger movement

`automation` · trigger `on_submit` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

After checking the stock freeze date, ledger submission skips tracking for tests with `ignore_serial_batch_bundle_validation` or for `is_adjustment_entry` without a bundle. Skip the processor itself for `via_landed_cost_voucher`. Otherwise initialize from supplied attributes and cache item tracking, name, group, series and batch creation policy. Process serial tracking first even for jointly tracked items. Only without serial tracking process batch tracking. Delink on cancellation and then run post-processing.

**Conditions**

- Outside both early exits and landed cost processing the item flags select processing. Only `is_cancelled` triggers delinking.

**Steps**

1. Check whether the stock ledger skips bundle processing.
2. Load the cached item and dispatch by tracking type.
3. For cancellation remove links before processing the remaining effects.

**Evidence** [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L97–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L97-L101) `SerialBatchBundle.process_serial_and_batch_bundle`; [serial_batch_bundle.py L103–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L103-L114) `SerialBatchBundle.set_item_details`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`, `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`

---

<a id="e-stk-serial-061"></a>

### E-STK-SERIAL-061 · Decide when ledger processing creates a bundle

`automation` · trigger `on_submit` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Cancelled ledger rows skip both creation and link validation. For a live row with no bundle, the serial path requests creation whenever serial tracking equals one. The batch-only path requires batch tracking equal to one. A receipt then needs either permission to create a new lot or an available transit package. An issue needs outward automation. Live rows that do not qualify go through the link check in [E-STK-SERIAL-073](/kb/rules/e-stk-serial-1/#e-stk-serial-073).

**Conditions**

- Both creation paths require a noncancelled ledger and an empty bundle link.
- On the batch path, positive `actual_qty` requires `create_new_batch` or a transit package. Negative `actual_qty` requires `auto_create_serial_and_batch_bundle_for_outward`. Zero cannot initiate batch-only creation.

**Settings**

- Stock Settings `auto_create_serial_and_batch_bundle_for_outward` enables batch-only issue creation.
- Item `create_new_batch` permits automatic receipt batches.

**Evidence** [serial_batch_bundle.py L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L116-L124) `SerialBatchBundle.process_serial_no`; [serial_batch_bundle.py L445–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L445-L463) `SerialBatchBundle.process_batch_no`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`, `TestSerialandBatchBundle.test_auto_create_serial_and_batch_bundle_for_outward_for_batch_item`

---

<a id="e-stk-serial-062"></a>

### E-STK-SERIAL-062 · Recognize transfers and transit sources

`integration` · trigger `called-by:SerialBatchBundle.make_serial_batch_no_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

A live Stock Entry is a transfer only for Material Transfer, Send to Subcontractor or Material Transfer for Manufacture. For live Delivery Note or Sales Invoice find the newest by creation uncancelled negative ledger with a set bundle for the same voucher number, detail and item. Return no transit source for other types or cancellation.

**Conditions**

- Transfers require a listed cached purpose. Transit requires a live sales voucher and matching outward row.

**Evidence** [serial_batch_bundle.py L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L126-L138) `SerialBatchBundle.is_material_transfer`; [serial_batch_bundle.py L140–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L140-L156) `SerialBatchBundle.get_transit_package`

---

<a id="e-stk-serial-063"></a>

### E-STK-SERIAL-063 · Copy a transfer allocation

`state` · trigger `called-by:process_serial_no` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

On a positive movement use the transit source first, updating the voucher child too unless packed. Otherwise validate the item and for positive material transfer copy the Stock Entry Detail bundle, returning even if absent. With a source, copy to draft, retain company, replace warehouse and voucher, clear detail on type change and reset cancellation. Reindex rows from one, assign positive quantities and values for Inward or negative for Outward, synchronize references, recalculate rates and totals and submit with permission and validation bypass flags. Check future entries then persist the resulting bundle on the ledger.

**Conditions**

- Copy requires a source. Inward applies to positive `actual_qty`, otherwise the copy helper requests Outward.

**Steps**

1. Prefer an available transit allocation, then check the transfer detail.
2. Copy and reindex the selected source, aligning signs and references.
3. Submit, check future entries and write the new link.

**Evidence** [serial_batch_bundle.py L176–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L176-L197) `SerialBatchBundle.make_serial_batch_no_bundle`; [serial_batch_bundle.py L158–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L158-L174) `SerialBatchBundle.make_serial_batch_no_bundle_for_material_transfer`; [stock_controller.py L3404–3424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3404-L3424) `make_bundle_for_material_transfer`; [stock_controller.py L3439–3473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3439-L3473) `make_bundle_for_material_transfer`

**Tests cited** `TestSerialandBatchBundle.test_transfer_saves_entry_rates_with_one_update_per_rate`

---

<a id="e-stk-serial-064"></a>

### E-STK-SERIAL-064 · Seed an automatic allocation

`calculation` · trigger `called-by:process_serial_no` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For ordinary creation pass the item, warehouse, company, ledger posting time, voucher and detail, signed quantity and incoming rate as average. Choose Inward only for positive quantity and Outward otherwise. Include rejection and packing decisions, ledger creation flag, ledger itself and other held allocations. Create and attach the result.

**Conditions**

- The transfer branches have not returned.

**Formula**

`total_amount` = floating `actual_qty` × floating `incoming_rate`.

**Evidence** [serial_batch_bundle.py L199–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L199-L220) `SerialBatchBundle.make_serial_batch_no_bundle`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-065"></a>

### E-STK-SERIAL-065 · Protect selections on other voucher rows

`calculation` · trigger `called-by:SerialBatchBundle.make_serial_batch_no_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For positive quantities supply no exclusions. Otherwise collect nonempty bundle links from ordinary and Packed Item rows of this voucher and type. Join draft Outward bundles for the same item to entries. Ignore their populated serials and accumulate signed batch quantities keyed by batch and header warehouse for `already_picked_batches`.

**Conditions**

- Quantity is nonpositive. Only linked draft outward bundles for this item qualify.

**Formula**

Held quantity = sum of row qty per batch and warehouse starting at zero.

**Evidence** [serial_batch_bundle.py L222–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L222-L242) `SerialBatchBundle.get_entries_held_by_voucher`; [serial_batch_bundle.py L244–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L244-L258) `SerialBatchBundle.get_draft_outward_entries`; [serial_batch_bundle.py L260–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L260-L271) `SerialBatchBundle.get_bundles_on_voucher_rows`

**Tests cited** `TestSerialandBatchBundle.test_auto_picked_batch_skips_batch_held_by_a_later_row`

---

<a id="e-stk-serial-066"></a>

### E-STK-SERIAL-066 · Check movement direction

`validation` · trigger `called-by:submit_serial_and_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Require Inward for positive `actual_qty` and Outward for negative `actual_qty`. Zero bypasses the check. Unknown directions fail for nonzero quantities.

**Conditions**

- The actual quantity is nonzero and the direction test fails.

**Refused when**

- For a nonzero movement with an incompatible direction, report the bundle, direction, quantity, item and voucher. Recommend Outward for a current Inward direction and Inward for every other direction.

**Evidence** [serial_batch_bundle.py L273–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L273-L297) `SerialBatchBundle.validate_actual_qty`

---

<a id="e-stk-serial-067"></a>

### E-STK-SERIAL-067 · Reconcile ledger and bundle quantities

`validation` · trigger `called-by:submit_serial_and_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Compare the signed `total_qty` and `actual_qty` after converting both at the bundle total quantity precision. Do not compare for zero actual movement.

**Conditions**

- The ledger quantity is nonzero.

**Refused when**

- When rounded quantities differ, identify the bundle and voucher and show both values.

**Evidence** [serial_batch_bundle.py L299–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L299-L310) `SerialBatchBundle.validate_actual_qty`

---

<a id="e-stk-serial-068"></a>

### E-STK-SERIAL-068 · Require automatic selection prerequisites

`validation` · trigger `called-by:make_serial_batch_no_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For receipts collect all applicable problems, including no tracking, serial tracking without `serial_no_series` and batch tracking without either `batch_number_series` or the stock prefix. For issues require outward automation. Zero adds no problems.

**Conditions**

- Positive `actual_qty` tests tracking and applicable series. Negative `actual_qty` tests the outward switch.

**Settings**

- Stock Settings `naming_series_prefix` satisfies the receipt batch series check.
- Stock Settings `auto_create_serial_and_batch_bundle_for_outward` permits automatic issues.

**Refused when**

- If a receipt has neither tracking mode or a required series, or an issue lacks automatic allocation, report the missing allocation for the item and warehouse. Include every applicable remedy, identifying an untracked item, requesting the missing serial or batch series, or directing the user to enable outward automation.

**Evidence** [serial_batch_bundle.py L312–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L312-L350) `SerialBatchBundle.validate_item`

---

<a id="e-stk-serial-069"></a>

### E-STK-SERIAL-069 · Attach automatic bundle to ledger and voucher

`state` · trigger `on_submit` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Mark the ledger `auto_created_serial_and_batch_bundle` and persist its bundle link. For rejected stock write the rejected link on the voucher detail. Otherwise write the ordinary link there unless packed, in which case target an unlinked Packed Item matching parent detail and ledger item.

**Conditions**

- Rejection takes priority over packing. Only nonrejected packed stock changes the target.

**Evidence** [serial_batch_bundle.py L352–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L352-L367) `SerialBatchBundle.set_serial_and_batch_bundle`; [serial_batch_bundle.py L395–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L395-L409) `SerialBatchBundle.set_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-070"></a>

### E-STK-SERIAL-070 · Value an automated outward transfer

`calculation` · trigger `called-by:make_serial_batch_no_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use the floating bundle average as `basic_rate`. Read Stock Entry Detail costs and transfer quantity. Without a detail use zero additional cost. Store the augmented `valuation_rate` with the basic rate.

**Conditions**

- The bundle is not rejected, `actual_qty` is negative and the movement is a material transfer.

**Edge cases**

- The divisor has no zero guard.

**Formula**

`valuation_rate` = `basic_rate` + (`additional_cost` + `landed_cost_voucher_amount`) / `transfer_qty` for an existing detail.

**Evidence** [serial_batch_bundle.py L356–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L356-L385) `SerialBatchBundle.set_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_transfer_saves_entry_rates_with_one_update_per_rate`

---

<a id="e-stk-serial-071"></a>

### E-STK-SERIAL-071 · Mirror automatic identifiers on the voucher

`state` · trigger `called-by:make_serial_batch_no_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Unless disabled, write comma-separated serials in entry order for serialized stock. Otherwise write `batch_no` only for a batch item with exactly one allocation. Other cases leave the direct identifiers untouched.

**Conditions**

- The bundle is nonrejected and the suppression switch is off. Serial tracking wins over batch tracking.

**Settings**

- Stock Settings `do_not_update_serial_batch_on_creation_of_auto_bundle` suppresses direct identifiers.

**Evidence** [serial_batch_bundle.py L356–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L356-L367) `SerialBatchBundle.set_serial_and_batch_bundle`; [serial_batch_bundle.py L387–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L387-L409) `SerialBatchBundle.set_serial_and_batch_bundle`

---

<a id="e-stk-serial-072"></a>

### E-STK-SERIAL-072 · Locate voucher rows and classify exceptions

`integration` · trigger `called-by:SerialBatchBundle.set_serial_and_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Default to voucher type plus Item. Use Subcontracting Receipt Supplied Item for a dependent receipt ledger, Stock Entry Detail for Stock Entry, Asset Capitalization Stock Item for capitalization and Asset Repair Consumed Item for repair. For Delivery Note or Sales Invoice mark packed only if the detail item differs from the ledger item and is nonstock. Only Purchase Receipt, Purchase Invoice and Subcontracting Receipt classify as rejected by equality to the detail's `rejected_warehouse`.

**Conditions**

- Dependent receipt requires `dependant_sle_voucher_detail_no`. Packing requires a different item with `is_stock_item` zero. Rejection requires a listed type and warehouse equality.

**Evidence** [serial_batch_bundle.py L412–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L412-L427) `SerialBatchBundle.child_doctype`; [serial_batch_bundle.py L432–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L432-L443) `SerialBatchBundle.is_packed_entry`; [serial_batch_bundle.py L429–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L429-L430) `SerialBatchBundle.is_rejected_entry`; [serial_batch_bundle.py L919–925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L919-L925) `is_rejected`

---

<a id="e-stk-serial-073"></a>

### E-STK-SERIAL-073 · Check ownership of an existing allocation

`validation` · trigger `called-by:process_serial_no` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

When a bundle is supplied require one record matching its name, item, warehouse and voucher number together. An absent link passes this particular check.

**Conditions**

- The ledger carries `serial_and_batch_bundle`.

**Refused when**

- If no matching record exists, identify the conflicting bundle, item, location and voucher.

**Evidence** [serial_batch_bundle.py L465–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L465-L485) `SerialBatchBundle.validate_item_and_warehouse`

---

<a id="e-stk-serial-074"></a>

### E-STK-SERIAL-074 · Preserve shared bundles on cancellation

`state` · trigger `on_cancel` · applies to Stock Ledger Entry, Serial and Batch Bundle, Sales Invoice, Stock Entry · confidence high

Skip bundle cancellation for a linked Sales Invoice whose bundle belongs to POS Invoice or whose invoice is consolidated. Also skip a linked Stock Entry using an Asset Repair bundle. Otherwise cancel only a submitted cached bundle.

**Conditions**

- The linked bundle is submitted and neither sharing exception applies.

**Evidence** [serial_batch_bundle.py L563–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L563-L583) `SerialBatchBundle.is_pos_or_asset_repair_transaction`; [serial_batch_bundle.py L555–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L555-L561) `SerialBatchBundle.cancel_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`

---

<a id="e-stk-serial-075"></a>

### E-STK-SERIAL-075 · Delink the cancelling ledger voucher

`state` · trigger `on_cancel` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip both shared cases of [E-STK-SERIAL-074](/kb/rules/e-stk-serial-1/#e-stk-serial-074). Clear the child bundle and also the rejected link for a rejected movement. The packed-row update tests the child type itself against Delivery Note. Mark all bundles matching voucher type and number and all their children cancelled, then revalidate inventory of the cached linked bundle if present.

**Conditions**

- The ledger is being cancelled outside the POS or asset repair exception. Inventory validation needs a linked bundle.

**Porting notes**

- Check the literal child-type comparison against the normal suffixed child mapping.

**Evidence** [serial_batch_bundle.py L487–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L487-L516) `SerialBatchBundle.delink_serial_and_batch_bundle`; [serial_batch_bundle.py L563–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L563-L583) `SerialBatchBundle.is_pos_or_asset_repair_transaction`

**Tests cited** `TestSerialandBatchBundle.test_cancel_marks_bundle_entries_cancelled_by_parent`, `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`

---

<a id="e-stk-serial-076"></a>

### E-STK-SERIAL-076 · Submit drafts during ledger processing

`state` · trigger `on_submit` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip post-processing without a bundle or direct identifiers. For a linked draft align a supplied differing voucher detail, check actual quantity, set `ignore_voucher_validation` and submit. Count remaining draft children even for an already processed bundle.

**Conditions**

- At least one of the bundle, serial or batch references is populated. Only a linked draft is submitted.
- The ledger detail replaces the bundle detail only when populated and different. Draft children block the ledger only when it is not cancelled.

**Steps**

1. Align the detail and validate the quantity for a draft.
2. Submit with voucher validation bypassed.
3. Count any child rows that remain drafts.

**Refused when**

- If draft children remain on a live movement, report the bundle as unsubmitted.

**Evidence** [serial_batch_bundle.py L518–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L518-L540) `SerialBatchBundle.post_process`; [serial_batch_bundle.py L585–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L585-L593) `SerialBatchBundle.submit_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_bundle_submit_updates_entries_in_one_query`, `TestSerialandBatchBundle.test_voucher_detail_no`

---

<a id="e-stk-serial-077"></a>

### E-STK-SERIAL-077 · Dispatch serial updates after submission

`state` · trigger `on_submit` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For serialized stock skip location and status work on automatically created positive movements. Otherwise read bundle serials, falling back to parsed direct serials only without a bundle. Skip empty sets, use history for positive Stock Reconciliation and ordinary updates otherwise. Independently assign batches on positive jointly tracked movements. Finally request cancellation for a cancelled ledger with a bundle.

**Conditions**

- Serial and joint tracking flags must equal one for their respective updates. Only positive reconciliation uses historical dispatch.

**Evidence** [serial_batch_bundle.py L542–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L542-L553) `SerialBatchBundle.post_process`; [serial_batch_bundle.py L595–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L595-L612) `SerialBatchBundle.set_warehouse_and_status_in_serial_nos`

**Tests cited** `TestSerialNo.test_cancelled_stock_reconciliation_marks_serials_inactive`, `TestSerialNo.test_purchase_return_marks_serial_inactive`

---

<a id="e-stk-serial-078"></a>

### E-STK-SERIAL-078 · Move serial ownership and location

`state` · trigger `called-by:SerialBatchBundle.set_warehouse_and_status_in_serial_nos` · applies to Stock Ledger Entry, Serial and Batch Bundle, Serial No · confidence high

Update all named serials together, treating a string as one name. Set company from the ledger, warehouse only for positive movement and status through the cancellation-aware status expression. Set customer from negative Sales Invoice or Delivery Note and clear it otherwise.

**Conditions**

- The serial list identifies affected records. Only negative sales issues receive a customer.

**Evidence** [serial_batch_bundle.py L617–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L617-L638) `SerialBatchBundle.update_serial_no_status_warehouse`

**Tests cited** `TestSerialNo.test_purchase_return_marks_serial_inactive`, `TestSerialNo.test_inter_company_transfer`

---

<a id="e-stk-serial-079"></a>

### E-STK-SERIAL-079 · Update warranty on delivery

`state` · trigger `called-by:SerialBatchBundle.set_warehouse_and_status_in_serial_nos` · applies to Stock Ledger Entry, Serial and Batch Bundle, Serial No · confidence high

For calculated Delivered status with a truthy cached item warranty, store the period and set expiry from the posting date. Delivered without a period leaves warranty fields unchanged. All other calculated statuses clear expiry and reset the period to zero.

**Conditions**

- Status equals Delivered and `warranty_period` is truthy for calculation.

**Formula**

`warranty_expiry_date` = date of `posting_datetime` + integer `warranty_period` days.

**Evidence** [serial_batch_bundle.py L640–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L640-L650) `SerialBatchBundle.update_serial_no_status_warehouse`

---

<a id="e-stk-serial-080"></a>

### E-STK-SERIAL-080 · Recover serial location after reconciliation

`state` · trigger `called-by:SerialBatchBundle.set_warehouse_and_status_in_serial_nos` · applies to Stock Ledger Entry, Serial and Batch Bundle, Serial No · confidence high

For each serial join submitted entries to noncancelled ledger rows by bundle. Order by ledger posting timestamp then creation descending. Reapply ordinary status and warehouse updates using the first row. Leave the serial untouched without a hit.

**Conditions**

- Only matching serials with submitted children and live ledger rows qualify.

**Evidence** [serial_batch_bundle.py L652–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L652-L683) `SerialBatchBundle.update_serial_no_status_for_stock_reco`

---

<a id="e-stk-serial-081"></a>

### E-STK-SERIAL-081 · Move serials into received batches

`state` · trigger `called-by:SerialBatchBundle.post_process` · applies to Stock Ledger Entry, Serial and Batch Bundle, Serial No, Batch · confidence high

Group all children of the ledger bundle by batch and set `batch_no` on each group's serial masters together. Do not perform this assignment for outward quantities.

**Conditions**

- Quantity is positive and both tracking flags equal one.

**Evidence** [serial_batch_bundle.py L685–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L685-L702) `SerialBatchBundle.set_batch_no_in_serial_nos`; [serial_batch_bundle.py L545–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L545-L550) `SerialBatchBundle.post_process`

**Tests cited** `TestBatch.test_split_batch_moves_the_serial_nos_of_a_serial_and_batch_item`

---

<a id="e-stk-serial-082"></a>

### E-STK-SERIAL-082 · Read bundle serials in child order

`integration` · trigger `called-by:SerialBatchBundle.set_warehouse_and_status_in_serial_nos` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Return an empty list without input. For one parent require a populated serial. A parent list replaces this with membership alone. A supplied nonempty serial subset adds or replaces the serial restriction. Return serials ordered by idx without a status filter.

**Conditions**

- The parent input is truthy and the subset filter is optional.

**Evidence** [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_batch_bundle.py L741–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L741-L742) `get_serial_nos_from_bundle`

---

<a id="e-stk-serial-083"></a>

### E-STK-SERIAL-083 · Read a simple batch map

`integration` · trigger `called-by:SerialandBatchBundle.get_skip_serial_nos_for_stock_reconciliation` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Return an empty list without input. For one parent require a set batch, for a parent list just require membership. A nonempty batch subset overrides the batch condition. Read batch and quantity by idx into a mapping, so later repeated keys overwrite earlier ones. No rows produce an empty mapping.

**Conditions**

- Parent form and optional subset determine filters.

**Evidence** [serial_batch_bundle.py L721–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L721-L738) `get_batches_from_bundle`

---

<a id="e-stk-serial-084"></a>

### E-STK-SERIAL-084 · Expose printable tracking details

`integration` · trigger `called-by:Jinja` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

The template helper reads cached tracking flags and children by parent. Serial-only bundles produce a comma and space separated list. Batch tracking produces an HTML table with batch, optional populated serial and absolute quantity for each row.

**Conditions**

- The helper expects serial or batch tracking. Neither flag leaves the output variable unset.

**Evidence** [serial_batch_bundle.py L745–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L745-L774) `get_serial_or_batch_nos`; [hooks.py L144–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L144-L148) `<module>`

---

<a id="e-stk-serial-085"></a>

### E-STK-SERIAL-085 · Compute the serial movement value

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_outward_transaction` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Initialization computes change before warehouse valuation. Positive `actual_qty` takes the cached bundle `total_amount`. Otherwise start at zero and use supplied nonempty `serial_nos` or bundle serials. Sum each latest inward rate as stored and increment the serial's rate map. Send only missing or null rates to legacy valuation, preserving explicit zero.

**Conditions**

- Positive quantity uses the header. Nonpositive quantity uses per-serial data and only missing rates require legacy lookup.

**Steps**

1. For receipts use the stored total and stop the movement calculation.
2. For other movements price known serials individually.
3. Send only unresolved serials through the older pricing path.

**Formula**

Nonpositive movement change = sum of resolved inward rates + legacy contribution.

**Evidence** [serial_batch_bundle.py L778–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L778-L783) `SerialNoValuation.__init__`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L849–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L849-L853) `SerialNoValuation.get_serial_nos`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`, `TestSerialandBatchBundle.test_outward_serial_valued_at_latest_inward_rate_in_warehouse`, `TestSerialandBatchBundle.test_old_serial_no_valuation`

---

<a id="e-stk-serial-086"></a>

### E-STK-SERIAL-086 · Select each serial receipt rate

`integration` · trigger `called-by:calculate_stock_value_change` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Query in groups of 500 for submitted noncancelled positive Inward entries of this item and requested serials. Exclude the current voucher number if supplied and apply the prior-ledger test when `posting_datetime` exists. Order descending by child posting timestamp then child creation. Keep the first rate per serial in the current warehouse, skipping other warehouses.

**Conditions**

- Only eligible receipts in the same warehouse contribute. Voucher and time constraints are optional.

**Evidence** [serial_batch_bundle.py L809–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L809-L823) `SerialNoValuation.get_serial_no_wise_incoming_rate`; [serial_batch_bundle.py L825–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L825-L847) `SerialNoValuation.get_inward_serial_no_rates`; [serial_batch_bundle.py L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L37-L37) `<module>`

**Tests cited** `TestSerialandBatchBundle.test_outward_serial_valued_at_latest_inward_rate_in_warehouse`, `TestSerialandBatchBundle.test_outward_serial_rate_ignores_inward_of_other_warehouse`, `TestSerialandBatchBundle.test_repost_values_serial_without_later_inward_on_same_posting_datetime`, `TestSerialandBatchBundle.test_serial_issued_on_posting_datetime_of_its_receipt_takes_receipt_rate`

---

<a id="e-stk-serial-087"></a>

### E-STK-SERIAL-087 · Break equal posting times by ledger creation

`integration` · trigger `called-by:SerialNoValuation.get_serial_no_wise_incoming_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use current creation for a named ledger. For an unnamed one with a bundle look up its uncancelled ledger creation. Accept earlier child timestamps. On equality require a live ledger for the candidate parent and, if current creation is known, strictly earlier ledger creation. Later children never qualify.

**Conditions**

- Only tied posting times require a matching candidate ledger. Creation comparison needs a resolved current creation.

**Evidence** [serial_batch_bundle.py L893–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L893-L916) `get_posted_before_sle_condition`

**Tests cited** `TestSerialandBatchBundle.test_repost_values_serial_without_later_inward_on_same_posting_datetime`, `TestSerialandBatchBundle.test_serial_issued_on_posting_datetime_of_its_receipt_takes_receipt_rate`, `TestSerialandBatchBundleLogic.test_batchwise_valuation_for_same_posting_datetime_entries`, `TestSerialandBatchBundleLogic.test_batchwise_valuation_when_bundle_created_before_the_sle`

---

<a id="e-stk-serial-088"></a>

### E-STK-SERIAL-088 · Reprice the serial warehouse balance

`calculation` · trigger `called-by:SerialNoValuation.__init__` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip without warehouse data. For positive resulting quantity and nonnegative computed value replace the rate by their quotient, otherwise retain it. If the resulting rate is falsy and a nonrejected detail exists, use the stock ledger fallback in company currency unless the row allows zero. Check `allow_zero_valuation_rate` on Stock Entry Detail or the item row of Purchase Invoice, Sales Invoice, Delivery Note or Purchase Receipt, defaulting to disallowed for other types. Always add movement quantity and recompute value at the chosen rate.

**Conditions**

- Warehouse data exists. Fallback needs a falsy rate, `voucher_detail_no`, nonrejection and no zero allowance.

**Formula**

Candidate value = old quantity × old rate + `stock_value_change`. New quantity = old quantity + `actual_qty`. Final `stock_value` = new quantity × final `valuation_rate`.

**Evidence** [serial_batch_bundle.py L855–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L855-L878) `SerialNoValuation.calculate_valuation_rate`; [serial_batch_bundle.py L880–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L880-L881) `SerialNoValuation.is_rejected_entry`; [stock_ledger.py L2608–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2608-L2634) `update_entries_after.check_if_allow_zero_valuation_rate`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`

---

<a id="e-stk-serial-089"></a>

### E-STK-SERIAL-089 · Expose serial rates

`calculation` · trigger `called-by:get_serialized_values` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

A zero-quantity Stock Reconciliation gives zero. Otherwise return the absolute ratio of floating value change to floating movement quantity. Individual serial lookup defaults to zero for a missing key.

**Conditions**

- The zero guard is specific to Stock Reconciliation.

**Edge cases**

- Other zero quantities have no division guard.

**Formula**

Incoming rate = absolute value of `stock_value_change` / `actual_qty`.

**Evidence** [serial_batch_bundle.py L883–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L883-L887) `SerialNoValuation.get_incoming_rate`; [serial_batch_bundle.py L889–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L889-L890) `SerialNoValuation.get_incoming_rate_of_serial_no`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`

---

<a id="e-stk-serial-090"></a>

### E-STK-SERIAL-090 · Prepare valuation quantities by batch

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_outward_transaction` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Initialize a zero quantity map and empty queue. Prefer supplied nonempty `batch_nos`, otherwise group populated batch links on the bundle and return aggregate records keyed by batch. Missing bundle or entries yield an empty map. Classify lots, calculate movement pricing and then update warehouse valuation.

**Conditions**

- Bundle lookup runs only without supplied batch quantities.

**Formula**

Each bundle batch quantity = sum of child qty for that batch.

**Evidence** [serial_batch_bundle.py L929–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L929-L938) `BatchNoValuation.__init__`; [serial_batch_bundle.py L1106–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1106-L1110) `BatchNoValuation.get_batch_nos`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-091"></a>

### E-STK-SERIAL-091 · Partition batch pricing methods

`state` · trigger `called-by:BatchNoValuation.__init__` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use mapping keys or the supplied batch sequence. A nonempty ledger `batchwise_valuation_batches` list takes priority, with remaining keys non-batchwise. Otherwise put all in the latter group for Moving Average with the opt-out. In every other case fetch selected Batch records with `use_batchwise_valuation` equal to one and classify the remainder as non-batchwise.

**Conditions**

- The ledger override must be truthy. Otherwise use valuation method, setting and batch flags.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` pools Moving Average lots.

**Evidence** [serial_batch_bundle.py L1076–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1076-L1104) `BatchNoValuation.prepare_batches`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-092"></a>

### E-STK-SERIAL-092 · Build batch movement value

`calculation` · trigger `called-by:BatchNoValuation.__init__` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Positive movement takes cached bundle `total_amount`. Otherwise initialize change, rates, quantities and values at zero. Seed closing balances, accumulate grouped bundle history, add legacy history, price non-batchwise lots and finally price the remaining lots.

**Conditions**

- The historical calculation runs for nonpositive `actual_qty`.

**Steps**

1. Initialize from the closing balance when available.
2. Add subsequent bundled and direct movements.
3. Price the pooled lots before applying the individual batch changes.

**Formula**

Each historical group adds its `incoming_rate` aggregate to `stock_value_differece` and qty to `available_qty`.

**Evidence** [serial_batch_bundle.py L940–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L959) `BatchNoValuation.calculate_avg_rate`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`, `TestSerialandBatchBundle.test_old_batch_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-093"></a>

### E-STK-SERIAL-093 · Choose a usable stock close

`integration` · trigger `called-by:BatchNoValuation.seed_from_stock_closing_balance` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Require batchwise lots and posting date. Resolve company from the ledger or warehouse. Find the latest submitted Period Closing Voucher end, then the latest submitted Completed Stock Closing Entry ending no later than that date without warehouse, item, item group or warehouse type scope where supported. Use only if the ledger date strictly follows that close. Missing dates or closing records disable seeding.

**Conditions**

- Batchwise lots, `posting_date`, a completed unscoped close within the closed period and a later ledger date are required.

**Evidence** [serial_batch_bundle.py L977–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L977-L990) `BatchNoValuation.get_closing_entry_for_seeding`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L83–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L83-L103) `_get_completed_closing_entry`; [stock_closing_entry.py L26–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L35) `apply_unscoped_filters`

---

<a id="e-stk-serial-094"></a>

### E-STK-SERIAL-094 · Seed batch quantity and value

`calculation` · trigger `called-by:BatchNoValuation.calculate_avg_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Clear the lower bound if no eligible close exists. Otherwise use midnight on the day after closing as the inclusive history start. Add Stock Closing Balance rows matching close, item, warehouse and batchwise lots only when `inventory_dimension_key` is null or empty.

**Conditions**

- A usable close exists and the balances are dimensionless.

**Formula**

Add `actual_qty` to availability and `stock_value_difference` to batch value for each selected row.

**Evidence** [serial_batch_bundle.py L961–975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L961-L975) `BatchNoValuation.seed_from_stock_closing_balance`; [serial_batch_bundle.py L992–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L992-L1005) `BatchNoValuation.get_stock_closing_balance_entries`

---

<a id="e-stk-serial-095"></a>

### E-STK-SERIAL-095 · Sum prior batch bundle movements

`calculation` · trigger `called-by:BatchNoValuation.calculate_avg_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip empty batchwise sets. Lock and group submitted live Inward and Outward children by requested batch for the item and warehouse, excluding Pick List. Exclude the current detail when supplied, otherwise the current voucher when supplied. Apply the prior-ledger test when timestamped and the inclusive closing lower bound when present.

**Conditions**

- Only eligible movements within both optional bounds are included. Detail exclusion takes precedence.

**Formula**

The aggregate named `incoming_rate` equals the sum of `stock_value_difference`. Quantity is the sum of qty.

**Evidence** [serial_batch_bundle.py L1007–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1007-L1028) `BatchNoValuation.get_batch_stock_before_date`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`, `TestSerialandBatchBundleLogic.test_batchwise_valuation_for_same_posting_datetime_entries`, `TestSerialandBatchBundleLogic.test_batchwise_valuation_when_bundle_created_before_the_sle`

---

<a id="e-stk-serial-096"></a>

### E-STK-SERIAL-096 · Recover a depleted batch rate

`calculation` · trigger `called-by:BatchNoValuation.set_stock_value_difference` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Using the prior batch entry conditions, ignore zero quantities and left join noncancelled ledgers on parent. Order descending by posting then ledger creation or child creation if absent. Keep the first absolute floating ratio per batch. This lookup has no closing lower bound.

**Conditions**

- The batch is requested and the candidate quantity is nonzero.

**Porting notes**

- Request update locks except on PostgreSQL.

**Formula**

Rate = absolute value of `stock_value_difference` / qty.

**Evidence** [serial_batch_bundle.py L1053–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1053-L1074) `BatchNoValuation.get_last_batch_rates`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-097"></a>

### E-STK-SERIAL-097 · Price batchwise issues

`calculation` · trigger `called-by:BatchNoValuation.calculate_avg_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Fetch latest rates only for zero availability. Skip non-batchwise lots. With any nonzero availability, including negative, divide accumulated batch value by quantity. Otherwise take the latest rate or zero. Accumulate rate times the signed ledger quantity.

**Conditions**

- The selected lot is outside `non_batchwise_valuation_batches`. Zero `available_qty` uses historical rate.

**Formula**

`batch_avg_rate` = `stock_value_differece` / `available_qty` when nonzero. Add `batch_avg_rate` × qty to `stock_value_change`.

**Evidence** [serial_batch_bundle.py L1112–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1112-L1131) `BatchNoValuation.set_stock_value_difference`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-098"></a>

### E-STK-SERIAL-098 · Update warehouse value for batches

`calculation` · trigger `called-by:BatchNoValuation.__init__` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip without warehouse data. Add the movement value and convert magnitudes strictly below ten to the power negative seven to zero. Add actual quantity and divide value by the new quantity only when nonzero, otherwise keep the rate.

**Conditions**

- Warehouse data exists. Rate division requires nonzero resulting quantity.

**Formula**

`stock_value` = near-zero adjusted old value plus change, with adjustment applied to the sum. `valuation_rate` = `stock_value` / `qty_after_transaction`.

**Evidence** [serial_batch_bundle.py L1133–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1133-L1141) `BatchNoValuation.calculate_valuation_rate`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-099"></a>

### E-STK-SERIAL-099 · Derive an absolute batch unit rate

`calculation` · trigger `called-by:get_valuation_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Replace a falsy `actual_qty` on the ledger with the sum of available batch quantities. If still zero return zero, otherwise divide floating movement value by quantity and take the magnitude.

**Conditions**

- Quantity fallback requires a missing or zero movement quantity.

**Formula**

Incoming rate = absolute value of `stock_value_change` / `actual_qty` when the divisor is nonzero.

**Evidence** [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-100"></a>

### E-STK-SERIAL-100 · Compute production remaining by batch

`calculation` · trigger `called-by:set_batchwise_finished_goods` · applies to Stock Ledger Entry, Serial and Batch Bundle, Work Order · confidence high

Start from batch names and `qty_to_produce` matching work order reference name and item. Return unchanged without batches or matching finished item rows of submitted Manufacture stock entries for the order. Deduct all nonoutward quantities in their linked bundles and then deduct each populated direct batch quantity. Keep zero and negative remainders. Every deducted key must already exist in the production map.

**Conditions**

- Rows must be finished goods for the requested item. Both direct and bundle deductions can apply.

**Formula**

Remaining = `qty_to_produce` − sum of linked nonoutward qty − sum of direct qty per batch.

**Evidence** [serial_batch_bundle.py L1178–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1178-L1198) `get_empty_batches_based_work_order`; [serial_batch_bundle.py L1201–1209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1201-L1209) `get_batches_from_work_order`; [serial_batch_bundle.py L1212–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1212-L1227) `get_batches_from_stock_entries`; [serial_batch_bundle.py L1230–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1230-L1238) `set_batch_details_from_package`

---

<a id="e-stk-serial-101"></a>

### E-STK-SERIAL-101 · Initialize bundle creation data

`defaulting` · trigger `called-by:SerialBatchBundle.make_serial_batch_no_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Replace the creation object's attributes with the supplied mapping, then overwrite tracking flags, item name and group, serial and batch series, batch creation flag and description with cached Item data. Resolve other defaults last.

**Evidence** [serial_batch_bundle.py L1242–1245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1242-L1245) `SerialBatchCreation.__init__`; [serial_batch_bundle.py L1247–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1247-L1251) `SerialBatchCreation.set`; [serial_batch_bundle.py L1256–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1256-L1272) `SerialBatchCreation.set_item_details`

**Tests cited** `TestBatch.test_auto_created_batch_reads_item_values_from_cache`

---

<a id="e-stk-serial-102"></a>

### E-STK-SERIAL-102 · Default timestamp and stock quantity

`defaulting` · trigger `called-by:SerialBatchCreation.__init__` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Keep `posting_datetime` if present, else combine `posting_date` and `posting_time` when both are supplied, else use now. Replace a falsy `actual_qty` by qty or, if falsy, `total_qty`. Set `use_serial_batch_fields` to zero only when absent.

**Conditions**

- Each timestamp fallback needs a missing timestamp. A zero quantity also triggers fallback.

**Evidence** [serial_batch_bundle.py L1274–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1274-L1292) `SerialBatchCreation.set_other_details`

---

<a id="e-stk-serial-103"></a>

### E-STK-SERIAL-103 · Duplicate an allocation for reuse

`state` · trigger `called-by:move_sample_to_retention_warehouse` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Without a source return immediately. Copy the bundle respecting noncopy fields, removing entries whose serials occur in `returned_serial_nos` when supplied. Set draft state, requested warehouse, direction and `returned_against`, blank voucher number and supplied posting timestamp or now if the attribute is absent. With `do_not_save` return the copy, otherwise save it and replace the creator's bundle link.

**Conditions**

- A source bundle exists. Returned serials and unsaved mode are optional.

**Evidence** [serial_batch_bundle.py L1294–1317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1294-L1317) `SerialBatchCreation.duplicate_package`; [serial_batch_bundle.py L1319–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1319-L1326) `SerialBatchCreation.remove_returned_serial_nos`

---

<a id="e-stk-serial-104"></a>

### E-STK-SERIAL-104 · Assemble new allocation rows

`state` · trigger `called-by:SerialBatchBundle.make_serial_batch_no_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

Copy only valid header columns into a new bundle. Nonempty serial and batch arguments override creator selections. For Outward auto-select stock. For Inward prepare receipts and fill serials for a single selected batch. Forward a truthy landed cost flag and append allocations. Return an empty mapping without entries. Clear the voucher number when its cached status is cancelled.

**Conditions**

- Direction selects preparation. Only a populated voucher with status two loses its link.

**Steps**

1. Initialize valid fields and selected identifiers.
2. Prepare rows for the movement direction.
3. Append rows and check the linked voucher state.

**Evidence** [serial_batch_bundle.py L1328–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1328-L1359) `SerialBatchCreation.make_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-105"></a>

### E-STK-SERIAL-105 · Save or submit an automatic bundle

`state` · trigger `called-by:SerialBatchBundle.make_serial_batch_no_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

Set `ignore_validate_serial_batch` only for ledger-created inward bundles. Unless `do_not_submit` is truthy bypass voucher validation and submit, naming and linking the bundle to a supplied ledger before submission without touching modification time. In draft mode bypass validation only for `ignore_sabb_validation` and save. Validate quantity after persistence and return the document.

**Conditions**

- The bundle has entries. `make_bundle_from_sle` and Inward jointly control the tracking bypass. A ledger link requires sle in submit mode.

**Steps**

1. Choose the validation bypass for ledger receipts.
2. Link the ledger before submission or save a draft.
3. Compare quantities after persistence.

**Evidence** [serial_batch_bundle.py L1361–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1361-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-106"></a>

### E-STK-SERIAL-106 · Generate serials for one incoming batch

`defaulting` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

When both tracking flags are enabled, serials are missing and exactly one batch key is present, set it as `batch_no` and generate serials. Leave all other cases unchanged.

**Conditions**

- Joint tracking, no selected serials and one supplied batch are required.

**Evidence** [serial_batch_bundle.py L1382–1390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1382-L1390) `SerialBatchCreation.add_serial_nos_for_batch_item`

**Tests cited** `TestSerialandBatchBundle.test_pick_serial_nos_for_batch_item`

---

<a id="e-stk-serial-107"></a>

### E-STK-SERIAL-107 · Replace existing allocation rows

`state` · trigger `called-by:make_serial_and_batch_bundle_for_outward` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Load the linked bundle, change direction and clear entries. Override selections only for nonempty arguments, run outward selection and rebuild. Return an empty mapping without saving if no rows result, otherwise save and return the bundle.

**Conditions**

- Only a nonempty replacement is persisted.

**Evidence** [serial_batch_bundle.py L1392–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1392-L1413) `SerialBatchCreation.update_serial_and_batch_entries`

**Tests cited** `TestBatch.test_resized_material_issue_keeps_serials_of_an_expired_batch`

---

<a id="e-stk-serial-108"></a>

### E-STK-SERIAL-108 · Reject partial outward coverage

`validation` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

For Outward with both quantities truthy compare absolute values rounded separately to `total_qty` precision. Excess allocations pass this test, as do zero inputs.

**Conditions**

- Both `actual_qty` and `total_qty` are nonzero and the direction is Outward.

**Refused when**

- When rounded demand exceeds rounded allocation, report required and available quantities for the item and warehouse and request more stock.

**Evidence** [serial_batch_bundle.py L1415–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1424) `SerialBatchCreation.validate_qty`

---

<a id="e-stk-serial-109"></a>

### E-STK-SERIAL-109 · Construct outward selection filters

`defaulting` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Pass item, warehouse, company, absolute demand or zero, picking order and posting timestamp as `expiry_from`. Forward nonempty ignored serials and held batches. With held batches on POS Invoice also ignore this voucher number. Only Delivery Note, Sales Invoice and POS Invoice request reserved stock and supply reservation voucher type, number and detail.

**Conditions**

- Only populated exclusions are sent. Ignoring the current invoice requires `already_picked_batches` and POS Invoice.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` determines selection order.

**Evidence** [serial_batch_bundle.py L1426–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1426-L1450) `SerialBatchCreation.set_auto_serial_batch_entries_for_outward`; [serial_batch_bundle.py L1479–1488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1479-L1488) `SerialBatchCreation.get_reservation_kwargs`

**Tests cited** `TestSerialandBatchBundle.test_auto_picked_batch_skips_batch_held_by_a_later_row`, `TestSerialandBatchBundle.test_auto_create_serial_and_batch_bundle_for_outward_for_batch_item`

---

<a id="e-stk-serial-110"></a>

### E-STK-SERIAL-110 · Select missing outward identifiers

`automation` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

For joint tracking without serials and with one batch, constrain serials to that batch and include expired batches for Stock Entry. Otherwise fetch missing serials, explicitly excluding expired batches for joint Delivery Note, Sales Invoice and POS Invoice. For batch-only stock without selected batches request available quantities and add the posting timestamp if available. Existing selections otherwise survive.

**Conditions**

- Serial selection needs absent serials. Batch selection needs batch tracking alone and no batches.

**Evidence** [serial_batch_bundle.py L1452–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1452-L1477) `SerialBatchCreation.set_auto_serial_batch_entries_for_outward`

**Tests cited** `TestBatch.test_backdated_delivery_picks_a_batch_that_expired_after_its_posting_date`, `TestBatch.test_backdated_delivery_picks_serials_of_a_batch_that_expired_after_its_posting_date`, `TestBatch.test_auto_picked_serials_skip_a_batch_expired_before_the_posting_date`, `TestBatch.test_resized_material_issue_keeps_serials_of_an_expired_batch`, `TestSerialandBatchBundle.test_pick_serial_nos_for_batch_item`

---

<a id="e-stk-serial-111"></a>

### E-STK-SERIAL-111 · Prepare incoming identifiers

`automation` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

If the corresponding tracked batches or serials are already supplied, retain them, creating missing serial masters only with `use_serial_batch_fields` and supplied serials. Otherwise clear `batch_no`, create a batch when tracked and generate serials when tracked. Without serial tracking map the resulting batch key to absolute quantity.

**Conditions**

- Matching supplied identifiers stop automatic creation. Direct serial creation checks existence per serial.

**Evidence** [serial_batch_bundle.py L1490–1504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1490-L1504) `SerialBatchCreation.set_auto_serial_batch_entries_for_inward`; [serial_batch_bundle.py L1506–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1506-L1513) `SerialBatchCreation.make_serial_no_if_not_exists`

**Tests cited** `TestBatch.test_autocreation_of_batches`, `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-112"></a>

### E-STK-SERIAL-112 · Bulk create supplied serials

`state` · trigger `called-by:make_serial_no_if_not_exists` · applies to Stock Ledger Entry, Serial and Batch Bundle, Serial No · confidence high

For each missing serial use its identifier for name and `serial_no`, current creation and modification times, session user as owner and modifier, supplied warehouse, company and item data, Active status and first supplied batch key or null. Bulk insert the set of complete tuples only if populated.

**Conditions**

- The creation list is nonempty. A batch is assigned only when batches are provided.

**Porting notes**

- Bulk insertion bypasses ordinary serial document validation.

**Evidence** [serial_batch_bundle.py L1515–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1515-L1557) `SerialBatchCreation.make_serial_nos`

---

<a id="e-stk-serial-113"></a>

### E-STK-SERIAL-113 · Override allocation rates at standard cost

`defaulting` · trigger `called-by:SerialBatchCreation.set_serial_batch_entries` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

Resolve company explicitly or from warehouse. For Standard Cost only, use `posting_date`, else the date of `posting_datetime`, else today. Find the latest submitted Item Standard Cost for item and company effective on or before that date, descending by effective date then creation. Any returned rate including zero overrides `incoming_rate` and clears both individual price maps. Otherwise preserve them.

**Conditions**

- Company exists, valuation method is Standard Cost and an eligible `standard_rate` exists.

**Evidence** [serial_batch_bundle.py L1607–1624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1607-L1624) `SerialBatchCreation.get_standard_cost_rate`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [serial_batch_bundle.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1559-L1569) `SerialBatchCreation.set_serial_batch_entries`

---

<a id="e-stk-serial-114"></a>

### E-STK-SERIAL-114 · Append signed entries

`calculation` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

Prefer supplied serials over batches. For each serial use its master batch when batch tracked and populated, otherwise the creator batch. Without serials append a row per supplied batch, rounding quantity at child quantity precision before signing. A truthy corresponding valuation map supplies each rate by key, even if a missing key yields null. Otherwise use the common rate.

**Conditions**

- Serials take precedence. Only Outward applies a negative multiplier.

**Formula**

Signed qty = direction multiplier × one per serial or × precision-rounded `batch_qty`. The multiplier is negative one for Outward and positive one otherwise.

**Evidence** [serial_batch_bundle.py L1571–1605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1571-L1605) `SerialBatchCreation.set_serial_batch_entries`; [serial_batch_bundle.py L1766–1774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1766-L1774) `get_serial_nos_batch`

**Tests cited** `TestBatch.test_split_batch_moves_the_serial_nos_of_a_serial_and_batch_item`, `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-115"></a>

### E-STK-SERIAL-115 · Reuse accepted stock batch for rejects

`defaulting` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

For rejected stock find a submitted noncancelled nonrejected bundle for the same voucher type, number and detail and reuse a populated child batch. Otherwise create a batch referencing the voucher and item. Supply manufacture date from `posting_date` first, then `posting_datetime`, else leave it unset.

**Conditions**

- Only rejected stock attempts reuse. A missing match or batch falls through to creation.

**Evidence** [serial_batch_bundle.py L1626–1656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1626-L1656) `SerialBatchCreation.create_batch`; [serial_batch_bundle.py L1658–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1658-L1663) `SerialBatchCreation.get_posting_date_for_new_batch`

**Tests cited** `TestBatch.test_auto_created_batch_expiry_counts_from_receipt_date`, `TestBatch.test_autocreation_of_batches`

---

<a id="e-stk-serial-116"></a>

### E-STK-SERIAL-116 · Require a serial series and build its context

`naming` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

Automatic generation requires an item series. Prepare Active serial data including company, warehouse, item name, code, description, batch, source type and number defaulting to empty strings and posting date read from the voucher.

**Conditions**

- Automatic serial generation is requested.

**Refused when**

- Without `serial_no_series` ask the user to configure the item series or allocate manually.

**Evidence** [serial_batch_bundle.py L1665–1695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1665-L1695) `SerialBatchCreation.get_auto_created_serial_nos`

**Tests cited** `TestSerialNo.test_serial_no_series_with_fieldname`

---

<a id="e-stk-serial-117"></a>

### E-STK-SERIAL-117 · Allocate a contiguous serial range

`naming` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

Read the series counter using the prepared values. Increment before each expansion and format the counter zero-padded to the requested digit width. Build ordered names and bulk insert a set of complete records with current timestamps and session user as owner and modifier when nonempty. Update the series to the final counter and return names in generation order.

**Conditions**

- Bulk insertion requires generated records. A zero count generates none.

**Steps**

1. Read the contextual counter and increment before rendering each name.
2. Collect each complete record and insert the group.
3. Persist the final counter and return the names in order.

**Formula**

Count = absolute value of integer `actual_qty`. Final counter = starting counter + count.

**Evidence** [serial_batch_bundle.py L1697–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1697-L1734) `SerialBatchCreation.get_auto_created_serial_nos`; [serial_batch_bundle.py L1700–1701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1700-L1701) `SerialBatchCreation.get_auto_created_serial_nos.get_series`; [serial_batch_bundle.py L1746–1748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1746-L1748) `SerialBatchCreation.get_auto_created_serial_nos`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`, `TestSerialNo.test_serial_no_series_with_fieldname`

---

<a id="e-stk-serial-118"></a>

### E-STK-SERIAL-118 · Surface bulk naming failures

`validation` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

On a failed bulk serial insert inspect the exception arguments before advancing the counter. Translate only an exception with more than one argument and Duplicate in the second argument. Other failures propagate.

**Conditions**

- The bulk insert raised an exception.

**Refused when**

- For the recognized duplicate, report a series collision and request a different item series.
- For other exceptions, stop and propagate the original database failure.

**Evidence** [serial_batch_bundle.py L1733–1748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1733-L1748) `SerialBatchCreation.get_auto_created_serial_nos`

---

<a id="e-stk-serial-119"></a>

### E-STK-SERIAL-119 · Find tracked items in a row set

`integration` · trigger `called-by:make_serial_and_batch_bundle_for_outward` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Read Item names among the supplied row item codes with either tracking flag equal to one. Return their names, or no value if none qualify.

**Conditions**

- The item must be requested and tracked by serial or batch.

**Evidence** [serial_batch_bundle.py L1751–1763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1751-L1763) `get_serial_or_batch_items`

---

<a id="e-stk-serial-120"></a>

### E-STK-SERIAL-120 · Find voucher batch deltas

`calculation` · trigger `called-by:update_batch_qty` · applies to Stock Ledger Entry, Serial and Batch Bundle, Batch · confidence high

Select bundles for voucher type and number with status greater than zero, including cancelled bundles. Without bundles return no value. Group their populated child batch identifiers and return summed quantities or an empty mapping if there are no batch rows.

**Conditions**

- Only nondraft bundles and children with a set batch qualify.

**Formula**

Batch delta = sum of signed child qty across matching parents.

**Evidence** [serial_batch_bundle.py L1811–1831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1811-L1831) `get_batchwise_qty`

**Tests cited** `TestBatch.test_total_batch_qty`, `TestSerialandBatchBundle.test_auto_cancel_serial_and_batch`

---
