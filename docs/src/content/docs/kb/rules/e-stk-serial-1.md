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

`data-model` · trigger `schema, onload` · applies to Batch · confidence high

Batch requires a unique, noncopying `batch_id` shown on creation and an Item limited to stock items with `has_batch_no`. The item becomes read-only after creation and the disabled switch then appears, initially off. Fetch `item_name` and `stock_uom` from Item and load its image into a hidden field. Show `parent_batch` only when populated. Keep supplier, source type and dynamic name, parent, `batch_qty`, `qty_to_produce` and `produced_qty` read-only. Manufacturing and expiry dates and description are editable. Both valuation and negative stock switches default off, with `use_batchwise_valuation` read-only and set once and `allow_negative_stock_for_batch` excluded from copies.

**Conditions**

- The identifier is shown on a new record. The disabled control appears on saved records. The parent link is visible only when it has a value.

**Edge cases**

- Each time a saved batch is loaded, the server replaces the `image` value in the loaded record with the current image of the Item.

**Evidence** [batch.json L1–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L1-L93) `<module>`; [batch.json L94–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L94-L216) `<module>`; [batch.py L152–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L152-L153) `Batch.onload`

---

<a id="e-stk-serial-002"></a>

### E-STK-SERIAL-002 · Batch access and navigation

`permission` · trigger `permissions` · applies to Batch · confidence high

Item Manager can read, create, edit, delete, email, export, import, print, report and share. Accounts, Delivery, Maintenance, Manufacturing and Sales users and managers plus Purchase Master Manager, Quality Manager and Sales Master Manager have selection only. Batch supports import, quick entry and change tracking. Default search places it at index 24. The dashboard follows `batch_no` into purchase invoices and receipts, sales invoices and deliveries, stock entries, bundles and quality inspections.

**Conditions**

- The grants depend on the user's assigned roles.

**Edge cases**

- The definition gives the roles Stock Manager and Stock User no grant on Batch, so a user holding only those roles fails the server lookups that require Batch select permission, such as the batch quantity request of [E-STK-SERIAL-021](/kb/rules/e-stk-serial-1/#e-stk-serial-021), unless the site adds its own grants.

**Evidence** [batch.json L217–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L217-L303) `<module>`; [batch.json L1–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.json#L1-L12) `<module>`; [batch_dashboard.py L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch_dashboard.py#L4-L13) `get_data`; [hooks.py L747–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L747-L773) `<module>`; [batch.py L293–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L293-L293) `get_batch_qty`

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

Read-only stock status allows blank, Active, Inactive, Consumed, Delivered or Expired. Asset status appears for an asset and allows blank, Issue, Receipt or Transfer. Maintenance allows blank, Under Warranty, Out of Warranty, Under AMC or Out of AMC. Incoming `purchase_rate` is read-only. Item Manager and Stock Manager can create, read, write, delete, email, print and report. Only the former has share and the latter import and export. Stock User can read, email, print and report. Delivery Manager, Delivery User, Maintenance User and Quality Manager have selection only. The default global search list registers Serial No at position index 23.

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

Use the pre-save snapshot keyed by row name. Return false without updating if it is missing, if distinct existing names do not cover every current row or if the two name sets differ. Otherwise apply each change group and return true. The check runs when the bundle writes its `entries` table. A true result replaces the ordinary child table write, so no per-row save happens; a false result, or any other child table, goes to the framework default write.

**Conditions**

- Only an unchanged set of existing child identities qualifies.

**Porting notes**

- The changed values are written by direct bulk queries, so row level hooks and validations of the child table do not run on this path.

**Evidence** [entry_update.py L13–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/entry_update.py#L13-L21) `BundleEntryUpdate.update_changed_entries`; [entry_update.py L23–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/entry_update.py#L23-L33) `BundleEntryUpdate.get_saved_entries`; [serial_and_batch_bundle.py L1909–1913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1909-L1913) `SerialandBatchBundle.update_child_table`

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

**Edge cases**

- A supplied identifier is taken as it is; this method does not check whether it is already in use and relies on the unique constraint on `batch_id`.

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
- When series naming is disabled the key is empty, so the counter looked up is the one with an empty name; a deleted batch whose name is a number equal to that counter would move it back.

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

Require write permission on the batch. Request stock levels for its item and name including negative quantities and ignoring reservations. Sum all returned quantities from zero, persist `batch_qty` only on a difference and always alert the user to the resulting quantity. The stored value and the recount are compared exactly, without rounding, and `batch_qty` is not touched when they are equal. Because stock levels are requested, quantities held by POS Invoices are not deducted.

**Conditions**

- The caller must have write access.

**Refused when**

- Deny a recount to users lacking write access.

**Formula**

`batch_qty` = sum of returned qty, or zero without rows.

**Evidence** [batch.py L169–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L169-L188) `Batch.recalculate_batch_qty`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L3866–3872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3866-L3872) `get_auto_batch_nos`

**Tests cited** `TestBatch.test_warehouse_restricted_user_updates_total_batch_qty`, `TestBatch.test_total_batch_qty`

---

<a id="e-stk-serial-021"></a>

### E-STK-SERIAL-021 · Permission-filtered quantity request

`permission` · trigger `api:erpnext.stock.doctype.batch.batch.get_batch_qty, client, called-by:get_batches_by_oldest, StockEntry retention quantity and item details lookup` · applies to Batch · confidence high

Require Batch selection and check user restrictions on any specified warehouse. Pass batch, warehouse, item, creation, posting timestamp or date and time, ignored vouchers and stock flags to the stock quantity helper. Stock levels, negative inclusion, future-check suppression and reservation bypass all default off. Return its result directly with a warehouse or no data. Otherwise retain only rows whose warehouse appears in an unrestricted-length permission-aware list of the result warehouses. When both a batch number and a warehouse are given the result is one number, the sum of the quantity rows of that batch; otherwise it is a list of rows. The picking order comes from Stock Settings `pick_serial_and_batch_based_on`.

**Conditions**

- Batch selection is mandatory. Warehouse checks depend on whether a warehouse is supplied.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` supplies the picking order.

**Refused when**

- Refuse without Batch selection rights.
- Deny a specified warehouse that is missing or outside user restrictions.

**Evidence** [batch.py L269–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L269-L324) `get_batch_qty`; [__init__.py L235–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L235-L258) `require_user_permission`; [serial_and_batch_bundle.py L3829–3844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3829-L3844) `get_batch_qty_for_stock`; [get_item_details.py L1993–1993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1993-L1993) `<module>`; [stock_entry.py L6858–6858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6858-L6858) `<module>`

**Tests cited** `TestBatch.test_batch_stock_endpoints_need_batch_access`, `TestBatch.test_batch_qty_respects_warehouse_user_permissions`, `TestBatch.test_get_batch_qty`, `TestBatch.test_ignore_reserved_qty`

---

<a id="e-stk-serial-022"></a>

### E-STK-SERIAL-022 · Oldest batches by expiry

`integration` · trigger `api:erpnext.stock.doctype.batch.batch.get_batches_by_oldest` · applies to Batch · confidence high

Require Batch selection and request item quantities for the warehouse. Pair each result row with its batch expiry, sort ascending with missing dates last and preserve ties. Return an empty list without stock. The result is the whole sorted list of pairs of quantity row and expiry date, not a single batch. The quantity request is made with its default flags, and the warehouse restriction of that request also applies.

**Conditions**

- The caller must have Batch selection and a nonempty result is needed for sorting.

**Refused when**

- Users without Batch selection cannot access the lookup.
- A warehouse outside the user restrictions is refused by the underlying quantity request.

**Evidence** [batch.py L328–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L328-L346) `get_batches_by_oldest`; [batch.py L295–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L295-L296) `get_batch_qty`

**Tests cited** `TestBatch.test_batch_stock_endpoints_need_batch_access`

---

<a id="e-stk-serial-023"></a>

### E-STK-SERIAL-023 · Create the split destination

`defaulting` · trigger `called-by:split_batch` · applies to Batch · confidence high

Insert a batch for the specified item and optional new identifier with `parent_batch` set to the original. Copy manufacture, expiry, supplier and valuation switch and pass the warehouse company as a flag. New-batch validation can reset valuation under [E-STK-SERIAL-017](/kb/rules/e-stk-serial-1/#e-stk-serial-017).

**Conditions**

- The caller is splitting an existing batch.

**Refused when**

- Without `new_batch_id` for an Item whose `create_new_batch` is off, the insert is refused with a message that a batch identifier is mandatory.

**Edge cases**

- Without `new_batch_id` the destination is named automatically, which the Item allows only with `create_new_batch`; otherwise the insert is refused.
- The insert checks the caller’s create permission on Batch, and the usual new-batch checks and expiry derivation run on the copied values.

**Evidence** [batch.py L399–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L399-L411) `make_split_batch`; [batch.py L350–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L350-L354) `split_batch`; [batch.py L131–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L131-L136) `Batch.autoname`; [batch.py L220–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L220-L244) `Batch.set_expiry_date`

**Tests cited** `TestBatch.test_split_batch_keeps_source_dates_and_parent`

---

<a id="e-stk-serial-024"></a>

### E-STK-SERIAL-024 · Build both sides of a split

`integration` · trigger `called-by:split_batch` · applies to Batch · confidence high

Create a draft outward Stock Entry bundle with the source batch mapped to the converted quantity and current date and time. For serialized items save an inward bundle with the same serials, one unit each in the destination batch. Otherwise create another unsubmitted bundle mapping the destination to the same quantity. Both sides share item, warehouse and company. For a serialized item the caller supplies only the source batch and quantity, so the creation service picks that many serial numbers of the batch, in the order set by Stock Settings `pick_serial_and_batch_based_on`, and allows an expired batch because the voucher type is Stock Entry. If fewer units are available than required, the outward bundle is refused.

**Conditions**

- The cached item `has_serial_no` selects the serial path. Other items use batch quantities.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` orders the serial pick.

**Refused when**

- The split is refused for insufficient stock when the outward bundle holds less than the required quantity at `total_qty` precision.

**Evidence** [batch.py L414–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L414-L440) `make_batch_bundle`; [batch.py L356–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L356-L376) `split_batch`; [batch.py L443–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L443-L461) `make_split_serial_bundle`; [serial_batch_bundle.py L1415–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1424) `SerialBatchCreation.validate_qty`; [serial_batch_bundle.py L1435–1463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1435-L1463) `SerialBatchCreation.set_auto_serial_batch_entries_for_outward`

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
- The method itself checks neither permissions, nor that the source batch belongs to the item, nor that the quantity is positive; those depend on the inserts and submission it performs.
- The destination batch is created before the quantity is converted and before either bundle is checked, inside the same request.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Destination batch in the same warehouse | Original batch in that warehouse | Equal item quantities through Repack. The split request specifies no monetary rate. | The Stock Entry controls reversal under E-STK-SERIAL-303. |

**Evidence** [batch.py L350–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L350-L396) `split_batch`; [batch.py L349–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L349-L350) `split_batch`

**Tests cited** `TestBatch.test_batch_split`, `TestBatch.test_split_batch_keeps_source_dates_and_parent`, `TestBatch.test_split_batch_moves_the_serial_nos_of_a_serial_and_batch_item`

---

<a id="e-stk-serial-026"></a>

### E-STK-SERIAL-026 · Diagnose missing batch on serials

`validation` · trigger `called-by:validate_serial_no_with_batch (no caller of this function was found in the application)` · applies to Batch · confidence high

The function `validate_serial_no_with_batch`, which always fails, compares the first serial's cached item with the requested item. If they match it still fails, listing links to every serial without a batch result.

**Conditions**

- The caller supplies a nonempty serial list for a failed batch lookup.

**Refused when**

- A mismatched first serial is identified as belonging to another item.
- Otherwise report that no batch was found for the listed serial or serials.

**Evidence** [batch.py L464–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L464-L475) `validate_serial_no_with_batch`

---

<a id="e-stk-serial-027"></a>

### E-STK-SERIAL-027 · Create a batch for a voucher

`permission` · trigger `called-by:SerialBatchCreation.create_batch, the bundle batch creation helper and work order batch creation` · applies to Batch · confidence high

If cached Item tracking is enabled, mark the supplied data as Batch, insert without checking batch permissions and return the name. Otherwise return no value.

**Conditions**

- The item must have `has_batch_no` enabled.

**Evidence** [batch.py L478–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L478-L482) `make_batch`; [serial_batch_bundle.py L1647–1652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1647-L1652) `SerialBatchCreation.create_batch`; [work_order.py L1496–1503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L1496-L1503) `<module>`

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

**Edge cases**

- Only rows that carry the batch in their own `batch_no` field are counted, and no user restriction on the warehouse is checked. No caller of this method was found in the application.

**Formula**

Reserved quantity = float of sum of `stock_qty`.

**Evidence** [batch.py L486–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L486-L516) `get_pos_reserved_batch_qty`

**Tests cited** `TestBatch.test_batch_stock_endpoints_need_batch_access`

---

<a id="e-stk-serial-029"></a>

### E-STK-SERIAL-029 · Collect automatic batch quantities

`calculation` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_outward, Stock Reconciliation, Stock Reservation Entry and item details lookup` · applies to Batch · confidence high

If a posting date is present, combine it with posting time into `posting_datetime`. Aggregate automatic selections in first-seen order by batch, or by batch and warehouse when `based_on_warehouse` is set. Empty selections produce an empty map.

**Conditions**

- Only a supplied `posting_date` replaces the timestamp. The grouping flag selects the key.

**Formula**

Each key receives the sum of its selected quantities.

**Evidence** [batch.py L519–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L519-L541) `get_available_batches`; [get_item_details.py L420–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L420-L422) `<module>`; [stock_reconciliation.py L494–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L494-L495) `<module>`; [stock_reservation_entry.py L434–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L434-L434) `<module>`

---

<a id="e-stk-serial-030"></a>

### E-STK-SERIAL-030 · Convert bundle batches to magnitudes

`calculation` · trigger `called-by:get_batch_no of the Batch module (no caller of this function was found in the application)` · applies to Batch · confidence high

For the supplied bundle, the entry quantities are first summed with their signs per batch number, and the absolute value of each batch sum is then returned, in a map that defaults to zero. An empty bundle identifier or a bundle without batch rows gives an empty map.

**Formula**

Quantity per batch = absolute value of the signed sum of `qty` over the bundle rows of that batch.

**Evidence** [batch.py L544–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L544-L552) `get_batch_no`; [serial_batch_bundle.py L1160–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1160-L1175) `get_batch_nos`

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

**Edge cases**

- The text on the ledger row is split but not upper-cased, so a ledger token containing lowercase letters never equals the upper-cased name and does not block deletion.
- This check reads only the serial text of stock ledger rows; serials recorded only in serial and batch bundles are not searched by it.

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

`integration` · trigger `called-by:auto_fetch_serial_number, get_pos_reserved_serial_nos, StockController.clean_serial_nos, on_trash` · applies to Serial No · confidence high

Keep lists unchanged in the parser. For other values trim the string, treat commas like newlines, trim each token and discard blanks. The cleaner returns an empty string for false input and otherwise joins parsed tokens with newlines.

**Conditions**

- Lists bypass parsing. Empty input bypasses cleaning.

**Evidence** [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_no.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L181-L186) `clean_serial_no_string`; [stock_controller.py L494–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L494-L505) `StockController.clean_serial_nos`; [serial_no.py L218–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L218-L218) `auto_fetch_serial_number`; [serial_no.py L270–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L270-L272) `get_pos_reserved_serial_nos`; [serial_no.py L127–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L127-L133) `SerialNo.on_trash`

---

<a id="e-stk-serial-038"></a>

### E-STK-SERIAL-038 · Map supplied bundles to serials

`integration` · trigger `called-by:report Available Serial No, MaintenanceSchedule.get_other_amc_expiry_dates` · applies to Serial No · confidence high

Read parent and serial from every entry whose parent is in the requested bundles. Append to a list per encountered parent without ordering, deduplication or a status filter.

**Conditions**

- Only entries for requested parents contribute.

**Edge cases**

- Lines without a serial number are not filtered out, so a list can contain empty values for batch-only lines.

**Evidence** [serial_no.py L170–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L170-L178) `get_serial_nos_from_sle_list`; [available_serial_no.py L55–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/available_serial_no/available_serial_no.py#L55-L56) `process_stock_ledger_entries`; [maintenance_schedule.py L448–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/maintenance/doctype/maintenance_schedule/maintenance_schedule.py#L448-L448) `MaintenanceSchedule.get_other_amc_expiry_dates`

---

<a id="e-stk-serial-039"></a>

### E-STK-SERIAL-039 · Fetch serial names for a form

`integration` · trigger `api:erpnext.stock.doctype.serial_no.serial_no.auto_fetch_serial_number, client` · applies to Serial No · confidence high

Require warehouse selection. Use an empty exclusion list if absent, otherwise decode the exclusion input, join with newlines and normalize through the serial cleaner and parser. A supplied batch filter becomes the decoded list or a singleton containing the original value. Use posting date as expiry threshold. For POS Invoice extend exclusions with reserved serials. Fetch candidates and sort the selected names ascending.

**Conditions**

- Warehouse access is required. Batch and posting filters are optional and POS exclusions require `for_doctype` equal to POS Invoice.

**Refused when**

- Deny selection when the warehouse cannot be selected.

**Edge cases**

- Apart from the warehouse selection right, the method checks no item permission itself.
- The point of sale sends the quantity in stock units and passes the posting date as expiry threshold only for items with a batch number.

**Evidence** [serial_no.py L202–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L202-L236) `auto_fetch_serial_number`; [pos_item_details.js L464–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_item_details.js#L464-L475) `bind_auto_serial_fetch_event`

**Tests cited** `TestSerialNo.test_serial_auto_fetch_checks_warehouse_permission`, `TestSerialNo.test_auto_fetch`

---

<a id="e-stk-serial-040"></a>

### E-STK-SERIAL-040 · Net direct POS serial reservations

`calculation` · trigger `api:erpnext.stock.doctype.serial_no.serial_no.get_pos_reserved_serial_nos, client, called-by:auto_fetch_serial_number` · applies to Serial No · confidence high

Decode string filters as JSON and require POS Invoice read and warehouse selection. Read nonblank serial text for matching item and warehouse on submitted invoice and submitted child. Append tokens for ordinary sales and remove one matching occurrence per return token, skipping unmatched returns. This query has no consolidation condition.

**Conditions**

- Both rows are submitted and serial text is populated. Only `is_return` equal to zero or one contributes.

**Refused when**

- Deny without POS Invoice read access.
- Deny without warehouse selection access.

**Edge cases**

- Only the typed serial text of POS invoice rows is read; serials recorded only in a bundle are not reported by this method.
- Consolidated invoices are not left out, so a serial sold on one stays reported until a POS return of it is submitted.
- The point of sale screen calls this when a serial is chosen and refuses the serial if it is in the returned list (that browser refusal is raised by `check_serial_no_availablilty`).

**Formula**

Remaining occurrences per serial = maximum of zero and sales occurrences less return occurrences.

**Evidence** [serial_no.py L240–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L240-L278) `get_pos_reserved_serial_nos`; [pos_controller.js L921–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/page/point_of_sale/pos_controller.js#L921-L933) `check_serial_no_availablilty`

**Tests cited** `TestSerialNo.test_pos_screen_reservation_lookup_requires_pos_invoice_and_warehouse_permission`

---

<a id="e-stk-serial-041"></a>

### E-STK-SERIAL-041 · Select form candidates in creation order

`integration` · trigger `called-by:auto_fetch_serial_number` · applies to Serial No · confidence high

Read Serial No names for the exact item and warehouse ordered by creation ascending, limited to qty or one if falsy. Exclude supplied names and restrict to selected batches when those lists are nonempty. Only with an expiry threshold left join Batch and require expiry on or after it, treating missing expiry as `4000-12-31`. There is no historical stock test here.

**Conditions**

- Item and warehouse match. Exclusions, batches and expiry threshold apply only when truthy.

**Edge cases**

- Without a posting date no expiry test is made, so serials of expired batches are offered; whether the batch is disabled is never tested.
- The rows are not locked and no stock reservation is considered.

**Evidence** [serial_no.py L281–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L281-L312) `fetch_serial_numbers`

**Tests cited** `TestSerialNo.test_auto_fetch`

---

<a id="e-stk-serial-042"></a>

### E-STK-SERIAL-042 · Unwrap outward choices

`integration` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_outward, StockReservationEntry auto reservation, set_serial_nos_for_outward` · applies to Serial No · confidence high

Pass the caller's filters to bundle serial availability. Return `serial_no` values in result order or an empty list when there are no results.

**Evidence** [serial_no.py L315–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L315-L325) `get_serial_nos_for_outward`; [get_item_details.py L402–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L402-L402) `set_serial_nos_for_outward`; [serial_batch_bundle.py L1463–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1463-L1472) `SerialBatchCreation.set_auto_serial_batch_entries_for_outward`

---

<a id="e-stk-serial-043"></a>

### E-STK-SERIAL-043 · Probe for direct batch history

`integration` · trigger `called-by:DeprecatedBatchNoValuation.get_sle_for_batches, DeprecatedBatchNoValuation.set_balance_value_from_sl_entries` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Return false for no batches. Otherwise request-cache whether any ledger row names a requested batch directly, stopping after one hit. Cancelled rows, unrelated items and other warehouses can trigger the more selective aggregate. The caller passes the batch numbers sorted, so the cached answer is shared by calls for the same set. When the answer is false the locking aggregate over direct ledger rows is not run.

**Conditions**

- The input tuple is nonempty.

**Porting notes**

- The cached answer assumes no new direct history within a request.

**Evidence** [deprecated_serial_batch.py L16–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L16-L36) `has_legacy_batch_ledgers`; [deprecated_serial_batch.py L15–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L15-L16) `has_legacy_batch_ledgers`; [deprecated_serial_batch.py L155–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L155-L157) `DeprecatedBatchNoValuation.get_sle_for_batches`; [deprecated_serial_batch.py L321–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L321-L322) `DeprecatedBatchNoValuation.set_balance_value_from_sl_entries`

**Tests cited** `TestSerialandBatchBundle.test_old_batch_valuation`

---

<a id="e-stk-serial-044"></a>

### E-STK-SERIAL-044 · Supplement serial value from old records

`calculation` · trigger `called-by:SerialNoValuation.calculate_stock_value_change` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

This step supplements the valuation of a movement whose quantity is zero or outward. The serials to price (`old_serial_nos`) are those for which no submitted, uncancelled inward bundle entry gave a rate in this warehouse. If the list is absent or empty, `stock_value_change` is left untouched. Otherwise the incoming total from the legacy lookup, converted to a number, is added; for a cancelled ledger row zero is added.

**Conditions**

- The movement quantity is not greater than zero.
- At least one serial has no inward bundle rate in the warehouse and `is_cancelled` is false.

**Formula**

New change = previous change + legacy incoming total.

**Evidence** [deprecated_serial_batch.py L46–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L46-L58) `DeprecatedSerialNoValuation.calculate_stock_value_from_deprecarated_ledgers`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L820–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L820-L821) `SerialNoValuation.get_serial_no_wise_incoming_rate`; [serial_batch_bundle.py L831–835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L831-L835) `SerialNoValuation.get_inward_serial_no_rates`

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

**Edge cases**

- The master `purchase_rate` is applied as it stands now, without any posting time or warehouse condition, even when the movement is back-dated.
- A serial with neither a usable master rate nor a matching inward ledger row adds nothing, so it is valued at zero.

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

**Edge cases**

- The whole-token test splits the stored serial text on line breaks only, so a serial stored in a list separated in any other way is not matched.

**Porting notes**

- MariaDB forces the item, warehouse, posting and creation index.

**Evidence** [deprecated_serial_batch.py L105–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L105-L130) `DeprecatedSerialNoValuation.get_last_inward_sle_for_serial_no`

**Tests cited** `TestSerialandBatchBundle.test_serial_no_valuation_for_legacy_ledgers`

---

<a id="e-stk-serial-047"></a>

### E-STK-SERIAL-047 · Aggregate earlier direct batch history

`calculation` · trigger `called-by:DeprecatedBatchNoValuation.calculate_avg_rate_from_deprecarated_ledgers` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Return nothing when there are no batchwise-valued batches or the direct-history probe is false. Lock and group noncancelled direct nonnull requested batches for this item and warehouse, excluding the current row when named. Apply an inclusive stock closing lower bound if supplied. With posting time include earlier rows and equal-time rows created strictly earlier, or use strictly before posting plus one millisecond if creation is missing. Without posting time omit the upper bound.

**Conditions**

- The sorted batchwise set has direct history.
- The current row name, the posting timestamp and `stock_closing_from_datetime` restrict the rows only when present.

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

- The movement quantity is not greater than zero, and a legacy aggregate exists.

**Formula**

`stock_value_differece` increases by `batch_value` and `available_qty` increases by `batch_qty`.

**Evidence** [deprecated_serial_batch.py L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L140-L144) `DeprecatedBatchNoValuation.calculate_avg_rate_from_deprecarated_ledgers`; [serial_batch_bundle.py L940–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L957) `BatchNoValuation.calculate_avg_rate`

**Tests cited** `TestSerialandBatchBundle.test_old_batch_valuation`

---

<a id="e-stk-serial-049"></a>

### E-STK-SERIAL-049 · Choose per-batch moving average pools

`state` · trigger `called-by:DeprecatedBatchNoValuation.set_balance_value_from_sl_entries, DeprecatedBatchNoValuation.set_balance_value_from_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Cache a single decision on the valuation object using item and ledger company. Only Moving Average with the global opt-out disabled uses individual pools for historically non-batchwise lots. Reuse the decision on subsequent calls. The valuation method is the one on the Item; if it is empty, the one on the ledger company; with no company, the one in Stock Settings, falling back to FIFO. An empty company method is not replaced by a further default.

**Conditions**

- The decision is computed only when the instance cache is absent.

**Settings**

- Stock Settings `do_not_use_batchwise_valuation` prevents separate pools when enabled.

**Evidence** [deprecated_serial_batch.py L538–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L538-L546) `DeprecatedBatchNoValuation.use_batch_pool_for_moving_average`; [deprecated_serial_batch.py L533–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L533-L536) `DeprecatedBatchNoValuation.get_valuation_method`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [deprecated_serial_batch.py L512–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L512-L514) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-050"></a>

### E-STK-SERIAL-050 · Load previous warehouse balance and queue

`integration` · trigger `called-by:DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use `prev_sle` if the attribute exists, otherwise lock the last noncancelled ledger row for item and warehouse, excluding the current name and bundle when supplied. Use posting timestamp or combined date and time. Select earlier timestamps plus equal timestamps created earlier, or strictly before posting plus one millisecond without creation. Sort by posting then creation descending, returning an empty mapping if absent. Copy a truthy queue, decoding strings as JSON with empty-list fallback, then merge direct and bundle balances.

**Conditions**

- Lookup runs only without the previous-row attribute. Queue copying requires a prior row and queue.

**Edge cases**

- During a stock ledger replay the caller passes its in-memory balance as `prev_sle`; it is then used as it is, even when empty, and no ledger row is read or locked here.
- The prior row is the latest row of the whole warehouse and item, whatever its batch.

**Evidence** [deprecated_serial_batch.py L298–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L298-L310) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`; [deprecated_serial_batch.py L386–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L386-L432) `DeprecatedBatchNoValuation.get_last_sle_for_non_batch`; [stock_ledger.py L1864–1869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1864-L1869) `update_entries_after.update_serial_batch_no_valuation`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-051"></a>

### E-STK-SERIAL-051 · Recover direct non-batchwise balances

`calculation` · trigger `called-by:DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Skip without a direct history hit. Join Batch and lock noncancelled requested direct batches for item and warehouse excluding the named current row. Use posting timestamp or combine date and time, including earlier postings and strictly earlier creations on ties, or strictly before posting plus one millisecond without creation. Group quantities and values per batch. In separate pool mode require `use_batchwise_valuation` off and add both sums to that pool. Otherwise add the previous warehouse balances for each returned batch with nonzero accumulated availability.

**Conditions**

- Direct history exists. Separate pooling restricts eligible batches. The ordinary path requires nonzero `available_qty` for balance addition.

**Edge cases**

- On the ordinary path each listed batch receives the value and quantity of the whole warehouse, without netting off batches that are valued individually, so these batches are priced at the warehouse average.
- If a caller passes an explicitly missing `prev_sle` and direct history with nonzero availability exists on the ordinary path, the code reads balance fields from nothing and fails.

**Formula**

Always add sum of `actual_qty` to availability. Separate pools add that sum and sum of `stock_value_difference` to quantity and value respectively.

**Evidence** [deprecated_serial_batch.py L318–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L318-L384) `DeprecatedBatchNoValuation.set_balance_value_from_sl_entries`; [deprecated_serial_batch.py L299–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L299-L302) `DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`

---

<a id="e-stk-serial-052"></a>

### E-STK-SERIAL-052 · Resolve bundle pool time boundary

`integration` · trigger `called-by:DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Use posting timestamp or combined posting date and time. Prefer the ledger creation, then look it up by current bundle among uncancelled ledgers. If unresolved include entries strictly before posting plus one millisecond. Otherwise include earlier postings and equal postings only when the candidate parent has an uncancelled ledger created strictly earlier.

**Conditions**

- A missing creation triggers lookup only with a bundle. Equal-time comparison uses ledger creation.

**Edge cases**

- When the bundle itself asks for the valuation, the creation time passed in is that of the bundle and no lookup of the ledger row creation takes place, so ties at the same posting time are compared against the bundle creation time.

**Evidence** [deprecated_serial_batch.py L440–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L440-L481) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`; [serial_and_batch_bundle.py L964–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L964-L977) `SerialandBatchBundle.get_sle_for_outward_transaction`

**Tests cited** `TestSerialandBatchBundleLogic.test_batchwise_valuation_for_same_posting_datetime_entries`, `TestSerialandBatchBundleLogic.test_batchwise_valuation_when_bundle_created_before_the_sle`

---

<a id="e-stk-serial-053"></a>

### E-STK-SERIAL-053 · Merge bundle pool balances

`calculation` · trigger `called-by:DeprecatedBatchNoValuation.set_balance_value_for_non_batchwise_valuation_batches` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Lock submitted uncancelled Inward and Outward entries for the item, warehouse and requested nonnull batches joined to Batch under the pool time boundary. Exclude Pick List and any supplied current parent. In separate pool mode keep only batches with `use_batchwise_valuation` off and accumulate their quantity and value sums. Otherwise, with a prior ledger, overwrite balances for every available key with its warehouse balances.

**Conditions**

- Only eligible entries contribute. Warehouse replacement needs ordinary pooling and `last_sle`.

**Edge cases**

- Unlike the batchwise aggregate, this query does not leave out other bundles of the same voucher line, only the current bundle, and it excludes Pick List entries but not POS Invoice entries.
- A batch with no direct or bundled history gets no balance on either path and is priced at the fallback rate.

**Formula**

Add sum of qty to `available_qty` per batch. Separate pools add summed qty and `stock_value_difference`, otherwise assign `stock_value` and `qty_after_transaction` to value and quantity.

**Evidence** [deprecated_serial_batch.py L483–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L483-L531) `DeprecatedBatchNoValuation.set_balance_value_from_bundle`; [serial_batch_bundle.py L1043–1046](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1043-L1046) `BatchNoValuation.get_batch_entry_conditions`; [deprecated_serial_batch.py L260–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L260-L263) `DeprecatedBatchNoValuation.get_non_batchwise_avg_rate`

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
- The movement quantity is not greater than zero.

**Formula**

Movement value = `batch_avg_rate` for this lot × ledger quantity.

**Evidence** [deprecated_serial_batch.py L210–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L210-L234) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`; [serial_batch_bundle.py L940–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L940-L958) `BatchNoValuation.calculate_avg_rate`

**Tests cited** `TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation`, `TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation`

---

<a id="e-stk-serial-057"></a>

### E-STK-SERIAL-057 · Persist pool pricing on named entries

`state` · trigger `called-by:BatchNoValuation.calculate_avg_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Write the signed value change and absolute average as `incoming_rate` to the child identified by the ledger name. Leave direct legacy rows and unnamed allocations unwritten. The write happens while the rate is being computed, whether or not the caller asked to save: both the stock ledger replay and the outward bundle pricing pass batch rows that carry entry names. Those rows are keyed by batch number, so when a batch appears on several rows only the last one is used for this signed quantity and written.

**Conditions**

- The lot is non-batchwise, the stock ledger has `serial_and_batch_bundle` and the allocation has a name.

**Formula**

`stock_value_difference` = `batch_avg_rate` × signed qty.

**Evidence** [deprecated_serial_batch.py L221–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/deprecated_serial_batch.py#L221-L248) `DeprecatedBatchNoValuation.calculate_avg_rate_for_non_batchwise_valuation`; [stock_ledger.py L1862–1869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1862-L1869) `update_entries_after.update_serial_batch_no_valuation`; [stock_ledger.py L3741–3746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3741-L3746) `get_serial_from_sabb`; [serial_and_batch_bundle.py L964–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L964-L977) `SerialandBatchBundle.get_sle_for_outward_transaction`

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

`state` · trigger `called-by:SerialBatchBundle.update_serial_no_status_warehouse, report Serial No Ledger` · applies to Stock Ledger Entry, Serial and Batch Bundle, Serial No · confidence high

A positive quantity with a warehouse gives Active. Otherwise use the issue classification, overriding negative Stock Entry for Disassemble or Material Receipt to Inactive. In the database update, a warehouse always wins. Without one, cancellation makes a serial Inactive if `reference_name` equals the voucher number and otherwise preserves the calculated status.

**Conditions**

- The cancellation override requires no assigned warehouse and a matching voucher reference.

**Evidence** [serial_batch_bundle.py L43–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L43-L54) `get_serial_no_status`; [serial_batch_bundle.py L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L29-L35) `<module>`; [serial_batch_bundle.py L75–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L75-L82) `get_serial_no_status_term`; [serial_no_ledger.py L120–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/serial_no_ledger/serial_no_ledger.py#L120-L123) `get_data`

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

**Edge cases**

- Both early exits also skip the final bundle check of [E-STK-SERIAL-300](/kb/rules/e-stk-serial-3/#e-stk-serial-300), while a landed cost submission still runs it.

**Evidence** [serial_batch_bundle.py L86–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L86-L95) `SerialBatchBundle.__init__`; [stock_ledger_entry.py L298–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L298-L317) `StockLedgerEntry.on_submit`; [serial_batch_bundle.py L97–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L97-L101) `SerialBatchBundle.process_serial_and_batch_bundle`; [serial_batch_bundle.py L103–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L103-L114) `SerialBatchBundle.set_item_details`; [stock_ledger_entry.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L317-L317) `StockLedgerEntry.on_submit`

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

**Edge cases**

- The search for the outward ledger row of a sales transit matches voucher number, row and item but not the voucher type.

**Evidence** [serial_batch_bundle.py L126–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L126-L138) `SerialBatchBundle.is_material_transfer`; [serial_batch_bundle.py L140–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L140-L156) `SerialBatchBundle.get_transit_package`

---

<a id="e-stk-serial-063"></a>

### E-STK-SERIAL-063 · Copy a transfer allocation

`state` · trigger `called-by:process_serial_no, process_batch_no` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

On a positive movement use the transit source first, updating the voucher child too unless packed. Otherwise validate the item and for positive material transfer copy the Stock Entry Detail bundle, returning even if absent. With a source, copy to draft, retain company, replace warehouse and voucher, clear detail on type change and reset cancellation. Reindex rows from one, assign positive quantities and values for Inward or negative for Outward, synchronize references, recalculate rates and totals and submit with permission and validation bypass flags. Check future entries then persist the resulting bundle on the ledger.

**Conditions**

- Copy requires a source. Inward applies to positive `actual_qty`, otherwise the copy helper requests Outward.

**Steps**

1. Prefer an available transit allocation, then check the transfer detail.
2. Copy and reindex the selected source, aligning signs and references.
3. Submit, check future entries and write the new link.

**Edge cases**

- The receiving leg of a material transfer passes the item prerequisite check of [E-STK-SERIAL-068](/kb/rules/e-stk-serial-1/#e-stk-serial-068) before the copy, so it can be refused for a missing number series; the sales transit copy returns before that check.
- The copy does not set `auto_created_serial_and_batch_bundle` on the ledger, so the serial location and status update still runs for it.
- When there is no source bundle nothing is created here and the ledger stays without a link, which [E-STK-SERIAL-300](/kb/rules/e-stk-serial-3/#e-stk-serial-300) then refuses for a tracked item.

**Evidence** [serial_batch_bundle.py L176–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L176-L197) `SerialBatchBundle.make_serial_batch_no_bundle`; [serial_batch_bundle.py L158–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L158-L174) `SerialBatchBundle.make_serial_batch_no_bundle_for_material_transfer`; [stock_controller.py L3404–3424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3404-L3424) `make_bundle_for_material_transfer`; [stock_controller.py L3439–3473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3439-L3473) `make_bundle_for_material_transfer`; [serial_batch_bundle.py L312–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L312-L324) `SerialBatchBundle.validate_item`; [serial_batch_bundle.py L598–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L598-L599) `SerialBatchBundle.set_warehouse_and_status_in_serial_nos`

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

**Edge cases**

- A serial-tracked issue without a bundle reaches this check even when outward automation is off, and is refused here.
- The check also applies to the receiving leg of a material transfer, although that leg only copies the source bundle.

**Evidence** [serial_batch_bundle.py L312–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L312-L350) `SerialBatchBundle.validate_item`; [serial_batch_bundle.py L116–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L116-L122) `SerialBatchBundle.process_serial_no`; [serial_batch_bundle.py L190–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L190-L197) `SerialBatchBundle.make_serial_batch_no_bundle`

---

<a id="e-stk-serial-069"></a>

### E-STK-SERIAL-069 · Attach automatic bundle to ledger and voucher

`state` · trigger `on_submit` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Mark the ledger `auto_created_serial_and_batch_bundle` and persist its bundle link. For rejected stock write the rejected link on the voucher detail. Otherwise write the ordinary link there unless packed, in which case target an unlinked Packed Item matching parent detail and ledger item.

**Conditions**

- Rejection takes priority over packing. Only nonrejected packed stock changes the target.

**Edge cases**

- For a rejected movement only the rejected link is written; no serial text, batch or rate is mirrored on the row.

**Open questions**

- What the framework write does when no unlinked Packed Item row matches, so that the target name is empty, is not established from these lines.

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

`validation` · trigger `called-by:process_serial_no, process_batch_no` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

When a bundle is supplied require one record matching its name, item, warehouse and voucher number together. An absent link passes this particular check.

**Conditions**

- The ledger carries `serial_and_batch_bundle`.

**Refused when**

- If no matching record exists, identify the conflicting bundle, item, location and voucher.

**Edge cases**

- The voucher type is not part of the ownership test.

**Evidence** [serial_batch_bundle.py L465–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L465-L485) `SerialBatchBundle.validate_item_and_warehouse`; [serial_batch_bundle.py L462–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L462-L463) `SerialBatchBundle.process_batch_no`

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

When a ledger row is cancelled, and it is not one of the shared-bundle cases of [E-STK-SERIAL-074](/kb/rules/e-stk-serial-1/#e-stk-serial-074), the voucher row's `serial_and_batch_bundle` is set to empty text, and also `rejected_serial_and_batch_bundle` for a rejected movement. Clearing the Packed Item link is attempted only when the derived child type equals Delivery Note; the derived type is always a child row type such as Delivery Note Item, so Packed Item rows are never cleared by this step. Every bundle of the same voucher number and type, not only the one of this row, is then marked cancelled together with all its lines. Finally, if the ledger row links a bundle, the inventory checks of that bundle are run again.

**Conditions**

- The ledger is being cancelled outside the POS or asset repair exception. Inventory validation needs a linked bundle.

**Porting notes**

- The marking of bundles and lines is a direct database update without document events.

**Evidence** [serial_batch_bundle.py L487–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L487-L516) `SerialBatchBundle.delink_serial_and_batch_bundle`; [serial_batch_bundle.py L563–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L563-L583) `SerialBatchBundle.is_pos_or_asset_repair_transaction`; [serial_batch_bundle.py L412–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L412-L427) `SerialBatchBundle.child_doctype`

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

**Porting notes**

- The update is a direct query: it runs no Serial No validation, so the protected fields of [E-STK-SERIAL-032](/kb/rules/e-stk-serial-1/#e-stk-serial-032) change, and it does not set the modification timestamp.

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

**Edge cases**

- The direction, warehouse and status come from the whole ledger row found, not from the serial line alone, and the lookup does not filter by item.

**Porting notes**

- One query and one update run for each serial.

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

`integration` · trigger `called-by:SerialBatchBundle.set_warehouse_and_status_in_serial_nos, SerialNoValuation.get_serial_nos, returns, reconciliation and other bundle readers` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Return an empty list without input. For one parent require a populated serial. A parent list replaces this with membership alone. A supplied nonempty serial subset adds or replaces the serial restriction. Return serials ordered by idx without a status filter.

**Conditions**

- The parent input is truthy and the subset filter is optional.

**Edge cases**

- When a list of bundles is passed, the non-empty serial condition is dropped, so lines without a serial come back as empty values.

**Evidence** [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_batch_bundle.py L741–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L741-L742) `get_serial_nos_from_bundle`; [serial_batch_bundle.py L849–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L849-L853) `SerialNoValuation.get_serial_nos`

---

<a id="e-stk-serial-083"></a>

### E-STK-SERIAL-083 · Read a simple batch map

`integration` · trigger `called-by:reconciliation skip lists, returns, pick list, stock entry and purchase receipt` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Return an empty list without input. For one parent require a set batch, for a parent list just require membership. A nonempty batch subset overrides the batch condition. Read batch and quantity by idx into a mapping, so later repeated keys overwrite earlier ones. No rows produce an empty mapping.

**Conditions**

- Parent form and optional subset determine filters.

**Edge cases**

- A batch that appears on several lines gets the quantity of its last line, not the total.

**Evidence** [serial_batch_bundle.py L721–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L721-L738) `get_batches_from_bundle`; [serial_and_batch_bundle.py L1386–1386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1386-L1386) `SerialandBatchBundle.get_skip_serial_nos_for_stock_reconciliation`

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

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_outward_transaction, get_serialized_values, update_serial_batch_no_valuation, get_incoming_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Initialization computes change before warehouse valuation. Positive `actual_qty` takes the cached bundle `total_amount`. Otherwise start at zero and use supplied nonempty `serial_nos` or bundle serials. Sum each latest inward rate as stored and increment the serial's rate map. Send only missing or null rates to legacy valuation, preserving explicit zero.

**Conditions**

- Positive quantity uses the header. Nonpositive quantity uses per-serial data and only missing rates require legacy lookup.

**Steps**

1. For receipts use the stored total and stop the movement calculation.
2. For other movements price known serials individually.
3. Send only unresolved serials through the older pricing path.

**Edge cases**

- For an issue of serials the computed change is the positive sum of the unit rates, unlike the signed change of batch valuation.
- A receipt call without a linked bundle reads no total.

**Formula**

Nonpositive movement change = sum of resolved inward rates + legacy contribution.

**Evidence** [serial_batch_bundle.py L778–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L778-L783) `SerialNoValuation.__init__`; [serial_batch_bundle.py L785–807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L785-L807) `SerialNoValuation.calculate_stock_value_change`; [serial_batch_bundle.py L849–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L849-L853) `SerialNoValuation.get_serial_nos`; [utils.py L376–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L376-L466) `get_incoming_rate`; [stock_ledger.py L1771–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1771-L1777) `update_entries_after.get_serialized_values`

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

**Edge cases**

- No caller found in the application passes `wh_data` to this class, so this step returns at its first check there.

**Formula**

Candidate value = old quantity × old rate + `stock_value_change`. New quantity = old quantity + `actual_qty`. Final `stock_value` = new quantity × final `valuation_rate`.

**Evidence** [serial_batch_bundle.py L855–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L855-L878) `SerialNoValuation.calculate_valuation_rate`; [serial_batch_bundle.py L880–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L880-L881) `SerialNoValuation.is_rejected_entry`; [stock_ledger.py L2608–2634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2608-L2634) `update_entries_after.check_if_allow_zero_valuation_rate`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`

---

<a id="e-stk-serial-089"></a>

### E-STK-SERIAL-089 · Expose serial rates

`calculation` · trigger `called-by:get_serialized_values, get_incoming_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

A zero-quantity Stock Reconciliation gives zero. Otherwise return the absolute ratio of floating value change to floating movement quantity. Individual serial lookup defaults to zero for a missing key.

**Conditions**

- The zero guard is specific to Stock Reconciliation.

**Edge cases**

- Other zero quantities have no division guard.
- A zero quantity on any other voucher type raises a division error.

**Formula**

Incoming rate = absolute value of `stock_value_change` / `actual_qty`.

**Evidence** [serial_batch_bundle.py L883–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L883-L887) `SerialNoValuation.get_incoming_rate`; [serial_batch_bundle.py L889–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L889-L890) `SerialNoValuation.get_incoming_rate_of_serial_no`; [utils.py L376–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L376-L466) `get_incoming_rate`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_serial_valuation`

---

<a id="e-stk-serial-090"></a>

### E-STK-SERIAL-090 · Prepare valuation quantities by batch

`calculation` · trigger `called-by:SerialandBatchBundle.set_incoming_rate_for_outward_transaction, update_serial_batch_no_valuation, get_incoming_rate, get_valuation_rate` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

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

**Edge cases**

- A receipt call without a linked bundle reads no total for the movement.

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

**Edge cases**

- Bundles that have no stock ledger row yet count when their posting time is strictly earlier; on an equal posting time they never count.

**Formula**

The aggregate named `incoming_rate` equals the sum of `stock_value_difference`. Quantity is the sum of qty.

**Evidence** [serial_batch_bundle.py L1007–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1007-L1028) `BatchNoValuation.get_batch_stock_before_date`; [serial_batch_bundle.py L1030–1051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1030-L1051) `BatchNoValuation.get_batch_entry_conditions`; [serial_batch_bundle.py L903–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L903-L916) `get_posted_before_sle_condition`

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

**Edge cases**

- The zero test on the available quantity is exact, with no rounding, so a tiny floating remainder is divided into the accumulated value instead of falling back to the last rate.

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

**Edge cases**

- No caller found in the application passes `wh_data` to this class, so this step returns at its first check there.

**Formula**

`stock_value` = near-zero adjusted old value plus change, with adjustment applied to the sum. `valuation_rate` = `stock_value` / `qty_after_transaction`.

**Evidence** [serial_batch_bundle.py L1133–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1133-L1141) `BatchNoValuation.calculate_valuation_rate`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-099"></a>

### E-STK-SERIAL-099 · Derive an absolute batch unit rate

`calculation` · trigger `called-by:get_valuation_rate, get_incoming_rate, stock ledger batch fallback` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Replace a falsy `actual_qty` on the ledger with the sum of available batch quantities. If still zero return zero, otherwise divide floating movement value by quantity and take the magnitude.

**Conditions**

- Quantity fallback requires a missing or zero movement quantity.

**Edge cases**

- The method always returns a number, so the stock ledger test for a missing rate before using a fallback rate never succeeds.
- The replaced quantity is written back onto the ledger object passed in.

**Formula**

Incoming rate = absolute value of `stock_value_change` / `actual_qty` when the divisor is nonzero.

**Evidence** [serial_batch_bundle.py L1143–1150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1143-L1150) `BatchNoValuation.get_incoming_rate`; [serial_batch_bundle.py L1152–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1152-L1157) `BatchNoValuation.get_actual_qty`; [stock_ledger.py L2599–2605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2599-L2605) `update_entries_after.update_batched_values`

**Tests cited** `TestSerialandBatchBundle.test_inward_outward_batch_valuation`

---

<a id="e-stk-serial-100"></a>

### E-STK-SERIAL-100 · Collect batch targets left for a work order item

`calculation` · trigger `called-by:StockEntry.set_batchwise_finished_goods` · applies to Stock Ledger Entry, Serial and Batch Bundle, Work Order · confidence high

For a work order and finished item, the system first reads every Batch whose `reference_name` is the work order and whose `item` is the item, giving a map from batch name to its `qty_to_produce`. When that map is empty it is returned at once. Otherwise the system reads the rows of submitted (`docstatus` 1) Stock Entries of that work order with purpose Manufacture, keeping rows with `is_finished_item` set and the same item code. When there are no such rows the map is returned unchanged; otherwise the produced quantities are deducted as in [E-STK-SERIAL-338](/kb/rules/e-stk-serial-3/#e-stk-serial-338) and the remainders are returned, including zero and negative ones.

**Conditions**

- The finished-good flow calls this only for a work order item with `has_batch_no` and without `has_serial_no`, when Manufacturing Settings `make_serial_no_batch_from_work_order` is on.
- It is also called when a finished row's batch does not belong to the work order and is being re-filled, again for a batch item without serial numbers, with the same setting on and `track_semi_finished_goods` not 1.

**Steps**

1. Read the batches of the work order and item.
2. Read the finished rows of its submitted Manufacture entries.
3. Deduct the produced quantities and return the map.

**Settings**

- Manufacturing Settings `make_serial_no_batch_from_work_order`: enables the batch-wise finished good allocation that asks for this map.

**Edge cases**

- When the caller receives an empty map it adds a plain finished good row without a batch package, unless it is re-filling an existing row.
- Cancelled and draft Stock Entries are not counted. The batch query does not filter disabled or expired batches.

**Porting notes**

- The result is computed by reading committed documents without any lock, so two concurrent entries can see the same remainder.

**Evidence** [serial_batch_bundle.py L1178–1198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1178-L1198) `get_empty_batches_based_work_order`; [serial_batch_bundle.py L1201–1209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1201-L1209) `get_batches_from_work_order`; [serial_batch_bundle.py L1212–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1212-L1227) `get_batches_from_stock_entries`; [stock_entry.py L4909–4916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4909-L4916) `StockEntry.set_batchwise_finished_goods`; [stock_entry.py L4895–4907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4895-L4907) `StockEntry.load_items_from_bom`; [stock_entry.py L599–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L599-L606) `StockEntry.reset_serial_batch_on_fg_row`; [stock_entry.py L525–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L525-L536) `StockEntry.validate_finished_good_serial_batch_for_work_order`

---

<a id="e-stk-serial-101"></a>

### E-STK-SERIAL-101 · Initialize bundle creation data

`defaulting` · trigger `called-by:SerialBatchCreation.__init__` · applies to Serial and Batch Bundle · confidence high

A bundle creation object is built from a mapping of arguments: all its attributes are replaced by exactly those keys. The system then reads `has_batch_no`, `has_serial_no`, `item_name`, `item_group`, `serial_no_series`, `create_new_batch`, `batch_number_series` and `description` from the cached Item named by `item_code` and writes them over any value the caller passed under those names. The remaining defaults are filled last ([E-STK-SERIAL-102](/kb/rules/e-stk-serial-1/#e-stk-serial-102)).

**Edge cases**

- The item is required: the lookup result is iterated without a check for a missing Item.

**Evidence** [serial_batch_bundle.py L1242–1245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1242-L1245) `SerialBatchCreation.__init__`; [serial_batch_bundle.py L1247–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1247-L1251) `SerialBatchCreation.set`; [serial_batch_bundle.py L1256–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1256-L1272) `SerialBatchCreation.set_item_details`

**Tests cited** `TestBatch.test_auto_created_batch_reads_item_values_from_cache`

---

<a id="e-stk-serial-102"></a>

### E-STK-SERIAL-102 · Default timestamp and stock quantity

`defaulting` · trigger `called-by:SerialBatchCreation.__init__` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

When `posting_datetime` is empty it is combined from `posting_date` and `posting_time` if both are present and evaluate as true, and if it is still empty it is set to the current time. When `actual_qty` is empty or zero it takes `qty`, or `total_qty` when `qty` is also empty or zero. `use_serial_batch_fields` is set to 0 only when the caller did not supply it at all.

**Conditions**

- Each fallback applies only when the earlier value is empty or zero.

**Edge cases**

- A posting time that evaluates as false, such as a zero time-of-day value object, counts as missing, so the current time replaces the posting date.
- If `qty` and `total_qty` are both absent, `actual_qty` stays empty.

**Evidence** [serial_batch_bundle.py L1274–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1274-L1292) `SerialBatchCreation.set_other_details`

---

<a id="e-stk-serial-103"></a>

### E-STK-SERIAL-103 · Copy a serial and batch bundle for reuse

`state` · trigger `called-by:move_sample_to_retention_warehouse, called-by:SellingController.set_serial_and_batch_bundle_from_pick_list, called-by:StockReconciliation.get_bundle_for_specific_serial_batch, called-by:Purchase Receipt make_stock_entry mapping` · applies to Stock Entry, Delivery Note, Sales Invoice, Stock Reconciliation, Purchase Receipt · confidence high

Without a `serial_and_batch_bundle` the copy routine returns nothing. Otherwise it loads that bundle and copies it, clearing the name, ownership stamps and fields marked not to be copied. When `returned_serial_nos` is non-empty, every entry whose `serial_no` is in that list is removed. The copy gets document status 0, the caller's `warehouse` and `type_of_transaction`, an empty `voucher_no`, the object's `posting_datetime` and the caller's `returned_against` (empty when not given). With `do_not_save` the unsaved copy is returned; otherwise it is saved, the object's `serial_and_batch_bundle` is replaced by the new name and nothing is returned.

**Conditions**

- The Purchase Receipt mapping saves a copy only when the source bundle has more than one batch and no serial numbers.
- The pick list flow copies only for a row with `against_pick_list` and `pick_list_item` that has no bundle and does not use `use_serial_batch_fields`; it uses `do_not_save` and removes delivered quantities before saving.
- Stock reconciliation copies the bundle unless the row already has a current bundle and its serial and batch selection is unchanged; sample retention copies only for rows with both `sample_quantity` and `serial_and_batch_bundle`.

**Edge cases**

- The voucher type and voucher detail of the source stay on the copy; only the voucher number is blanked.
- Entry quantities are not changed by the copy itself; saving runs the bundle's normal validation.
- No caller in the repository passes `returned_serial_nos`.

**Open questions**

- Whether another application passes `returned_serial_nos`.

**Evidence** [serial_batch_bundle.py L1294–1317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1294-L1317) `SerialBatchCreation.duplicate_package`; [serial_batch_bundle.py L1319–1326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1319-L1326) `SerialBatchCreation.remove_returned_serial_nos`; [selling_controller.py L1406–1434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1406-L1434) `SellingController.set_serial_and_batch_bundle_from_pick_list`; [purchase_receipt.py L2075–2098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2075-L2098) `make_stock_entry.update_item`; [stock_reconciliation.py L583–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L583-L595) `StockReconciliation.get_bundle_for_specific_serial_batch`; [stock_entry.py L6239–6248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6239-L6248) `move_sample_to_retention_warehouse`; [document.py L4054–4081](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4054-L4081) `copy_doc`; [stock_reconciliation.py L575–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L575-L582) `StockReconciliation.get_bundle_for_specific_serial_batch`; [stock_entry.py L6236–6238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6236-L6238) `move_sample_to_retention_warehouse`

---

<a id="e-stk-serial-104"></a>

### E-STK-SERIAL-104 · Assemble a new serial and batch bundle

`state` · trigger `called-by:SerialBatchBundle.make_serial_batch_no_bundle, called-by:StockController.create_serial_batch_bundle, called-by:other voucher flows that build a bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

A new Serial and Batch Bundle receives every attribute of the creation object whose name is a real column of the bundle. Serial numbers or batches passed directly to the call replace the object's selections only when non-empty. For an Outward type the selection is picked from stock ([E-STK-SERIAL-109](/kb/rules/e-stk-serial-1/#e-stk-serial-109), [E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)); for Inward it is prepared as a receipt ([E-STK-SERIAL-111](/kb/rules/e-stk-serial-1/#e-stk-serial-111)) and serials are then generated for a single batch ([E-STK-SERIAL-106](/kb/rules/e-stk-serial-1/#e-stk-serial-106)); any other type uses only what was supplied. A truthy `via_landed_cost_voucher` is set as a flag on the bundle and the entries are appended ([E-STK-SERIAL-114](/kb/rules/e-stk-serial-1/#e-stk-serial-114)). If no entry results, nothing is saved and an empty mapping is returned without any error. A voucher number whose document is cancelled (`docstatus` 2) is blanked before saving.

**Conditions**

- The voucher check applies only when `voucher_no` is set.

**Steps**

1. Initialize valid fields and selected identifiers.
2. Prepare rows for the movement direction.
3. Append rows and check the linked voucher state.

**Edge cases**

- The callers that read the returned `name` receive no value from the empty mapping, and the shortage check of [E-STK-SERIAL-108](/kb/rules/e-stk-serial-1/#e-stk-serial-108) is not reached, so an outward request with nothing available does not fail here.

**Evidence** [serial_batch_bundle.py L1328–1359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1328-L1359) `SerialBatchCreation.make_serial_and_batch_bundle`; [stock_controller.py L937–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L937-L944) `StockController.create_serial_batch_bundle`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-105"></a>

### E-STK-SERIAL-105 · Save or submit an automatic bundle

`state` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

The bundle flag `ignore_validate_serial_batch` is set only when `make_bundle_from_sle` is truthy and the type is Inward. Unless `do_not_submit` is truthy, voucher validation is bypassed and the bundle is submitted; when a stock ledger entry `sle` was passed, the bundle is named first and written to that entry without changing its modification time. With `do_not_submit` the bundle is only saved, and full validation is skipped when `ignore_sabb_validation` is truthy. In both cases the quantity is checked after persistence ([E-STK-SERIAL-108](/kb/rules/e-stk-serial-1/#e-stk-serial-108)) and the document is returned.

**Conditions**

- The bundle has at least one entry.
- Ledger posting and the Pick List legacy-field flow pass no `do_not_submit` and therefore submit; stock reconciliation, opening stock and returns pass it and save a draft. The legacy-field flow of stock documents saves a draft except when run for a Landed Cost Voucher.

**Steps**

1. Choose the validation bypass for ledger receipts.
2. Link the ledger before submission or save a draft.
3. Compare quantities after persistence.

**Edge cases**

- The submit path without `sle` writes no link from a ledger entry; the caller stores the name itself.
- No caller outside tests sets `ignore_sabb_validation`.

**Evidence** [serial_batch_bundle.py L1361–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1361-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`; [stock_controller.py L555–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L555-L566) `StockController.make_bundle_using_old_serial_batch_fields`; [pick_list.py L453–470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L453-L470) `PickList.make_bundle_using_old_serial_batch_fields`; [serial_batch_bundle.py L199–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L199-L218) `SerialBatchBundle.make_serial_batch_no_bundle`; [stock_reconciliation.py L287–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reconciliation/stock_reconciliation.py#L287-L289) `StockReconciliation.make_bundle_for_current_qty`; [item.py L2183–2185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L2183-L2185) `set_opening_stock_serial_batch_bundle`; [sales_and_purchase_return.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1868-L1870) `make_serial_batch_bundle_for_return`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-106"></a>

### E-STK-SERIAL-106 · Generate serials for one incoming batch

`defaulting` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Only for an Inward bundle of an item with both `has_serial_no` and `has_batch_no`: when no serial numbers are present and the supplied or newly made batch map has exactly one key, that key becomes `batch_no` and serial numbers are generated ([E-STK-SERIAL-116](/kb/rules/e-stk-serial-1/#e-stk-serial-116), [E-STK-SERIAL-117](/kb/rules/e-stk-serial-1/#e-stk-serial-117)). The number generated is the whole-number absolute value of `actual_qty`, not the quantity stored in the batch map. With serial numbers already present, no batch, or several batches, nothing changes.

**Conditions**

- The type is Inward, both tracking flags are set, no serial numbers, exactly one batch key.

**Evidence** [serial_batch_bundle.py L1382–1390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1382-L1390) `SerialBatchCreation.add_serial_nos_for_batch_item`; [serial_batch_bundle.py L1347–1349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1347-L1349) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_batch_bundle.py L1703–1703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1703-L1703) `SerialBatchCreation.get_auto_created_serial_nos`

**Tests cited** `TestSerialandBatchBundle.test_pick_serial_nos_for_batch_item`

---

<a id="e-stk-serial-107"></a>

### E-STK-SERIAL-107 · Pick an existing bundle again

`state` · trigger `called-by:StockEntry.make_serial_and_batch_bundle_for_outward, called-by:SubcontractingController (supplied item whose consumed quantity changed)` · applies to Stock Entry, Subcontracting Receipt, Serial and Batch Bundle · confidence high

The existing bundle is loaded, its `type_of_transaction` is taken from the caller and all its entries are cleared. Non-empty serial or batch arguments replace the selections, outward picking runs ([E-STK-SERIAL-109](/kb/rules/e-stk-serial-1/#e-stk-serial-109), [E-STK-SERIAL-110](/kb/rules/e-stk-serial-1/#e-stk-serial-110)) and the entries are rebuilt. When nothing results an empty mapping is returned and nothing is saved, so the stored bundle keeps its old entries. Otherwise the bundle is saved and returned. The shortage check of [E-STK-SERIAL-108](/kb/rules/e-stk-serial-1/#e-stk-serial-108) is not run here.

**Conditions**

- Stock Entry calls it for an outward row whose bundle total differs in absolute value from the row `transfer_qty`.

**Edge cases**

- Neither caller passes a posting date or voucher type, so picking runs as of the current time and no reservation restrictions of sales vouchers are added.
- Header values other than the type are not refreshed from the caller.

**Evidence** [serial_batch_bundle.py L1392–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1392-L1413) `SerialBatchCreation.update_serial_and_batch_entries`; [stock_entry.py L2884–2897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2884-L2897) `StockEntry.make_serial_and_batch_bundle_for_outward`; [stock_entry.py L6160–6164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6160-L6164) `is_bundle_resized`; [subcontracting_controller.py L1588–1598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1588-L1598) `SubcontractingController.__modify_serial_and_batch_bundle`

**Tests cited** `TestBatch.test_resized_material_issue_keeps_serials_of_an_expired_batch`

---

<a id="e-stk-serial-108"></a>

### E-STK-SERIAL-108 · Reject partial outward coverage

`validation` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

After a newly made bundle is saved or submitted, an Outward bundle is checked when both the requested `actual_qty` and the bundle `total_qty` are non-zero. Both are taken as absolute values and rounded to the precision of `total_qty`; if the required quantity exceeds the bundle quantity the operation is refused, which relies on the transaction rolling back the stored bundle. A bundle holding more than required passes.

**Conditions**

- The type is Outward and both quantities are non-zero.

**Refused when**

- When rounded demand exceeds rounded allocation, report required and available quantities for the item and warehouse and request more stock.

**Edge cases**

- `total_qty` is the sum of signed entry quantities computed by bundle validation; when validation was bypassed it holds whatever was copied into the header.
- An empty selection never reaches this check, and re-picking an existing bundle does not run it.

**Evidence** [serial_batch_bundle.py L1415–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1424) `SerialBatchCreation.validate_qty`; [serial_batch_bundle.py L1365–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1365-L1378) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_and_batch_bundle.py L840–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L840-L849) `SerialandBatchBundle.calculate_total_qty`

---

<a id="e-stk-serial-109"></a>

### E-STK-SERIAL-109 · Construct outward selection filters

`defaulting` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle, called-by:SerialBatchCreation.update_serial_and_batch_entries` · applies to Stock Ledger Entry, Serial and Batch Bundle · confidence high

Outward picking passes `item_code`, `warehouse`, `company`, the absolute requested quantity (0 when there is none), the picking order from Stock Settings and `posting_datetime` as `expiry_from`. Non-empty `ignore_serial_nos` and `already_picked_batches` are forwarded; with held batches on a POS Invoice the invoice's own `voucher_no` is also ignored. Only for Delivery Note, Sales Invoice and POS Invoice are reserved items requested, with the voucher type, number and detail row as reservation context.

**Conditions**

- Only populated exclusions are sent. Ignoring the current invoice requires `already_picked_batches` and POS Invoice.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` determines selection order.

**Evidence** [serial_batch_bundle.py L1426–1450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1426-L1450) `SerialBatchCreation.set_auto_serial_batch_entries_for_outward`; [serial_batch_bundle.py L1479–1488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1479-L1488) `SerialBatchCreation.get_reservation_kwargs`; [serial_batch_bundle.py L1407–1407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1407-L1407) `SerialBatchCreation.update_serial_and_batch_entries`

**Tests cited** `TestSerialandBatchBundle.test_auto_picked_batch_skips_batch_held_by_a_later_row`, `TestSerialandBatchBundle.test_auto_create_serial_and_batch_bundle_for_outward_for_batch_item`

---

<a id="e-stk-serial-110"></a>

### E-STK-SERIAL-110 · Select missing outward identifiers

`automation` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

For an item with both tracking flags, no serial numbers and exactly one supplied batch, serial numbers are picked from that batch only, and expired batches are admitted only when `voucher_type` is Stock Entry. Otherwise a serial item without serial numbers has them picked from stock; for a dual-tracked item on Delivery Note, Sales Invoice or POS Invoice expired batches are excluded. A batch-only item without batches gets the available batches and quantities as of `posting_datetime` when that is set. An item with neither flag, or a selection already supplied, is left as it is.

**Conditions**

- Serial picking needs no supplied serial numbers. Batch picking needs `has_batch_no` without `has_serial_no` and no supplied batches.

**Edge cases**

- In the single-batch case a batch that is expired is removed from the request unless the voucher is a Stock Entry, and then nothing is picked.
- A dual-tracked item with several supplied batches is picked without restriction to them.
- When no serial number is found but batches were supplied, the entries are built from the batches with no serial numbers.
- A requested quantity of zero, or one that truncates to zero, does not limit the serial number query of the filtered path.

**Evidence** [serial_batch_bundle.py L1452–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1452-L1477) `SerialBatchCreation.set_auto_serial_batch_entries_for_outward`; [serial_and_batch_bundle.py L3279–3290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3279-L3290) `set_batch_filter`; [serial_and_batch_bundle.py L3300–3314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3300-L3314) `get_serial_nos_based_on_filters`; [serial_batch_bundle.py L1572–1593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1572-L1593) `SerialBatchCreation.set_serial_batch_entries`; [serial_no.py L320–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L320-L325) `get_serial_nos_for_outward`; [batch.py L528–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L528-L541) `get_available_batches`

**Tests cited** `TestBatch.test_backdated_delivery_picks_a_batch_that_expired_after_its_posting_date`, `TestBatch.test_backdated_delivery_picks_serials_of_a_batch_that_expired_after_its_posting_date`, `TestBatch.test_auto_picked_serials_skip_a_batch_expired_before_the_posting_date`, `TestBatch.test_resized_material_issue_keeps_serials_of_an_expired_batch`, `TestSerialandBatchBundle.test_pick_serial_nos_for_batch_item`

---

<a id="e-stk-serial-111"></a>

### E-STK-SERIAL-111 · Prepare incoming identifiers

`automation` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

For an inward bundle, when batches are supplied for a batch-tracked item or serial numbers for a serial-tracked item, the whole selection is kept and no batch or serial number is auto-created by this step; only when `use_serial_batch_fields` is set and serial numbers are present are missing Serial No records created ([E-STK-SERIAL-112](/kb/rules/e-stk-serial-1/#e-stk-serial-112)). Otherwise `batch_no` is cleared, a batch is made for a batch-tracked item ([E-STK-SERIAL-115](/kb/rules/e-stk-serial-1/#e-stk-serial-115)), and serial numbers are generated for a serial-tracked item ([E-STK-SERIAL-116](/kb/rules/e-stk-serial-1/#e-stk-serial-116)). Without serial tracking the batch (or no batch) is mapped to the absolute requested quantity.

**Conditions**

- Matching supplied identifiers stop automatic creation. Direct serial creation checks existence per serial.

**Edge cases**

- For a dual-tracked item with serial numbers supplied but no batches, no batch is created here; each entry takes the batch recorded on its Serial No.
- For a dual-tracked item with batches supplied but no serial numbers, serials may still be generated afterwards ([E-STK-SERIAL-106](/kb/rules/e-stk-serial-1/#e-stk-serial-106)).
- An item with neither tracking flag gets one entry without batch or serial number.

**Evidence** [serial_batch_bundle.py L1490–1504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1490-L1504) `SerialBatchCreation.set_auto_serial_batch_entries_for_inward`; [serial_batch_bundle.py L1506–1513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1506-L1513) `SerialBatchCreation.make_serial_no_if_not_exists`; [serial_batch_bundle.py L1574–1587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1574-L1587) `SerialBatchCreation.set_serial_batch_entries`

**Tests cited** `TestBatch.test_autocreation_of_batches`, `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-112"></a>

### E-STK-SERIAL-112 · Create Serial No records for typed numbers

`state` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Serial No · confidence high

Each supplied serial number that has no Serial No record is collected, and existing records are left unchanged whatever their status or warehouse. The new records are bulk inserted with the number as both `name` and `serial_no`, the current time, the session user, the bundle's `warehouse`, `company`, `item_code`, `item_name` and `description`, status Active and, as `batch_no`, the first key of the batch map or none.

**Conditions**

- The type is Inward, a selection was supplied and `use_serial_batch_fields` is set.

**Edge cases**

- No source document or posting date is written on these records.
- All serial numbers get the same first batch even when the batch map has several.

**Porting notes**

- Bulk insertion bypasses ordinary serial document validation.

**Evidence** [serial_batch_bundle.py L1515–1557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1515-L1557) `SerialBatchCreation.make_serial_nos`; [serial_batch_bundle.py L1491–1495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1491-L1495) `SerialBatchCreation.set_auto_serial_batch_entries_for_inward`

---

<a id="e-stk-serial-113"></a>

### E-STK-SERIAL-113 · Value bundle entries at the standard cost

`defaulting` · trigger `called-by:SerialBatchCreation.set_serial_batch_entries` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

The company is the one passed in, else the company of the warehouse. The valuation method is the Item's, else the company's. Only when it is Standard Cost is the latest submitted Item Standard Cost of the item and company with `effective_date` on or before the date read, ordered by effective date and then creation, both descending; the date is `posting_date`, else the date of `posting_datetime`, else today. A found rate, including zero, replaces `incoming_rate` for all entries and discards both per-serial and per-batch rate maps. With no company, another method or no record, the supplied rates stay.

**Conditions**

- A company is resolvable and the valuation method is Standard Cost.

**Settings**

- Item `valuation_method`, falling back to Company `valuation_method`, decides whether the standard rate applies.

**Evidence** [serial_batch_bundle.py L1607–1624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1607-L1624) `SerialBatchCreation.get_standard_cost_rate`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [serial_batch_bundle.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1559-L1569) `SerialBatchCreation.set_serial_batch_entries`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

---

<a id="e-stk-serial-114"></a>

### E-STK-SERIAL-114 · Append signed entries

`calculation` · trigger `called-by:SerialBatchCreation.make_serial_and_batch_bundle` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

Serial numbers take precedence over batches. Each serial number gives one entry of quantity 1, or -1 for Outward, with the batch recorded on its Serial No when the item has `has_batch_no`, else (or when none is recorded) the object's `batch_no`. Without serial numbers each batch of the map gives one entry whose quantity is rounded to the entry quantity precision and negated for Outward. A non-empty rate map per serial number or per batch supplies each entry's `incoming_rate`, otherwise the common rate is used.

**Conditions**

- Serials take precedence. Only Outward applies a negative multiplier.

**Edge cases**

- A key missing from a non-empty rate map gives an entry without a rate, not the common rate.
- With neither serial numbers nor batches no entry is added.
- The bundle's own validation later normalises quantity signs by the transaction type.

**Formula**

entry qty = sign x 1 per serial number, or sign x round(batch qty, precision); sign = -1 for Outward, else +1

**Evidence** [serial_batch_bundle.py L1571–1605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1571-L1605) `SerialBatchCreation.set_serial_batch_entries`; [serial_batch_bundle.py L1766–1774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1766-L1774) `get_serial_nos_batch`; [serial_and_batch_bundle.py L842–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L842-L847) `SerialandBatchBundle.calculate_total_qty`

**Tests cited** `TestBatch.test_split_batch_moves_the_serial_nos_of_a_serial_and_batch_item`, `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`

---

<a id="e-stk-serial-115"></a>

### E-STK-SERIAL-115 · Create or reuse the batch of an incoming bundle

`defaulting` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Batch, Serial and Batch Bundle · confidence high

For rejected stock the system first looks for a submitted, non-cancelled, non-rejected bundle of the same voucher type, number and detail row, and reuses the batch of one of its entries if it has one. Otherwise, only when the Item has `has_batch_no`, a Batch is inserted with `item`, `reference_doctype`, `reference_name` and `manufacturing_date`, ignoring the user's permissions, and its name is returned. The manufacturing date is the date of `posting_date`, else of `posting_datetime`, else none.

**Conditions**

- Reuse is attempted only when `is_rejected` is truthy.

**Edge cases**

- When the accepted bundle is not yet submitted, as for draft bundles, the rejected side gets its own new batch.
- The entry read for reuse is not ordered, so with several batches any of them may be taken.
- Batch naming and expiry are decided by the Batch document itself.

**Evidence** [serial_batch_bundle.py L1626–1656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1626-L1656) `SerialBatchCreation.create_batch`; [serial_batch_bundle.py L1658–1663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1658-L1663) `SerialBatchCreation.get_posting_date_for_new_batch`; [batch.py L478–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L478-L482) `make_batch`

**Tests cited** `TestBatch.test_auto_created_batch_expiry_counts_from_receipt_date`, `TestBatch.test_autocreation_of_batches`

---

<a id="e-stk-serial-116"></a>

### E-STK-SERIAL-116 · Require a serial series and prepare the new serial records

`naming` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

Automatic generation is refused when the item has no `serial_no_series`. Otherwise every new record will carry `warehouse`, `company`, `item_code`, `item_name`, `description`, status Active, the voucher type and number as `reference_doctype` and `reference_name` (empty text when absent), the voucher's `posting_date` read from that document and the object's `batch_no`.

**Conditions**

- Automatic serial generation is requested.

**Refused when**

- Without `serial_no_series` ask the user to configure the item series or allocate manually.

**Edge cases**

- An empty source reference is stored as empty text, while the later submission step that records the source fills only records whose `reference_name` is null, so such records keep the empty value.

**Evidence** [serial_batch_bundle.py L1665–1695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1665-L1695) `SerialBatchCreation.get_auto_created_serial_nos`; [serial_and_batch_bundle.py L2080–2089](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2080-L2089) `SerialandBatchBundle.set_source_document_no`

**Tests cited** `TestSerialNo.test_serial_no_series_with_fieldname`

---

<a id="e-stk-serial-117"></a>

### E-STK-SERIAL-117 · Allocate a contiguous serial range

`naming` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

The number of serial numbers is the absolute value of `actual_qty` converted to a whole number, so a fraction is dropped. Starting from the series counter, each number is obtained by adding 1 and expanding the item's series with the counter zero-padded to the placeholder width. The records are bulk inserted (bypassing document validation), then the counter is set to its final value and the names are returned in generation order.

**Conditions**

- Bulk insertion requires generated records. A zero count generates none.

**Steps**

1. Read the contextual counter and increment before rendering each name.
2. Collect each complete record and insert the group.
3. Persist the final counter and return the names in order.

**Edge cases**

- With a count of zero nothing is inserted, but the counter is still written, creating a counter row when none exists.

**Formula**

count = abs(integer part of actual_qty); final counter = starting counter + count

**Evidence** [serial_batch_bundle.py L1697–1734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1697-L1734) `SerialBatchCreation.get_auto_created_serial_nos`; [serial_batch_bundle.py L1700–1701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1700-L1701) `SerialBatchCreation.get_auto_created_serial_nos.get_series`; [serial_batch_bundle.py L1746–1748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1746-L1748) `SerialBatchCreation.get_auto_created_serial_nos`; [naming.py L128–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L128-L135) `NamingSeries.update_counter`

**Tests cited** `TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once`, `TestSerialNo.test_serial_no_series_with_fieldname`

---

<a id="e-stk-serial-118"></a>

### E-STK-SERIAL-118 · Surface bulk naming failures

`validation` · trigger `called-by:SerialBatchCreation.set_auto_serial_batch_entries_for_inward` · applies to Serial and Batch Bundle, Serial and Batch Entry · confidence high

If the bulk insert of generated serial numbers fails, the failure is turned into a business refusal only when the exception has more than one argument and the second one contains Duplicate; every other exception is raised unchanged. In both cases the series counter is not advanced.

**Conditions**

- The bulk insert raised an exception.

**Refused when**

- For the recognized duplicate, report a series collision and request a different item series.
- For other exceptions, stop and propagate the original database failure.

**Porting notes**

- The collision test depends on the database driver's exception layout; a driver that reports one argument shows the raw error instead.

**Evidence** [serial_batch_bundle.py L1733–1748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1733-L1748) `SerialBatchCreation.get_auto_created_serial_nos`

---

<a id="e-stk-serial-119"></a>

### E-STK-SERIAL-119 · Find tracked items in a row set

`integration` · trigger `called-by:StockEntry.make_serial_and_batch_bundle_for_outward` · applies to Stock Entry, Item · confidence high

From the Item records named by the rows' `item_code`, those with `has_serial_no` or `has_batch_no` set to 1 are returned as a list of item names; when none qualifies the result is no value. The Stock Entry outward bundle step uses this to stop at once when no row needs tracking.

**Conditions**

- The item must be requested and tracked by serial or batch.

**Evidence** [serial_batch_bundle.py L1751–1763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1751-L1763) `get_serial_or_batch_items`; [stock_entry.py L2861–2863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L2861-L2863) `StockEntry.make_serial_and_batch_bundle_for_outward`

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
