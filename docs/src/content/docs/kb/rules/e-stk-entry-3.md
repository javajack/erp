---
title: "E-STK-ENTRY: rules 241 to 360"
description: "Rule catalogue for Stock entry, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Stock entry](/kb/inventory/e-stk-entry/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-entry-241"></a>

### E-STK-ENTRY-241 · Remaining operating balance

`calculation` · trigger `called-by:add_operations_cost` · applies to Stock Entry · confidence high

Outside [E-STK-ENTRY-240](/kb/rules/e-stk-entry-2/#e-stk-entry-240) use the order bill if none supplied. For each operation with nonzero completion add actual cost less summed prior component costs under [E-STK-ENTRY-239](/kb/rules/e-stk-entry-2/#e-stk-entry-239). Otherwise add planned cost divided by order quantity when nonzero. If the resulting balance is falsy and a bill exists, use bill base operating cost divided by nonzero bill quantity. Return zero without any basis. The operation cost builder adds costs only when this value is truthy, and in one branch multiplies it by the completion quantity as a unit cost.

**Conditions**

- The nested route did not return a value.

**Edge cases**

- The sum mixes whole remaining costs of completed operations with per-unit planned costs of the others, can be negative and is not rounded.
- A negative nonzero sum suppresses the bill fallback.

**Formula**

Remaining = sum of completed residuals and uncompleted planned unit costs, with bill unit fallback.

**Evidence** [stock_entry.py L6483–6509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6483-L6509) `get_remaining_operating_cost`; [bom.py L2272–2292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/bom/bom.py#L2272-L2292) `add_operations_cost`

---

<a id="e-stk-entry-242"></a>

### E-STK-ENTRY-242 · Last observed substitute

`integration` · trigger `called-by:external` · applies to Stock Entry · confidence high

Prefer Send to Subcontractor by supplied order field, default `subcontracting_order`, over Material Transfer for Manufacture by work order. With neither return an empty map. Join submitted entries to details where original differs from actual and keep code, name, description, units and factor keyed by original. Last returned match wins without explicit ordering or return exclusion.

**Conditions**

- A subcontract or work order is supplied.

**Porting notes**

- Use bound values and restrict dynamic field names when porting.

**Evidence** [stock_entry.py L6512–6540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6512-L6540) `get_used_alternative_items`

---

<a id="e-stk-entry-243"></a>

### E-STK-ENTRY-243 · Transferred alternative pool

`calculation` · trigger `called-by:split_alternative_items,get_unconsumed_raw_materials` · applies to Stock Entry · confidence high

Return empty without order or requested codes. Join submitted nonreturn manufacturing transfers to details with nonnull targets where actual or original is requested. Group by actual and original, taking maximum name, description and stock unit and summing stock quantity. Keep requested effective originals only and discard entire groups without a different substitute. For the original itself clear the substitute attribution.

**Conditions**

- An order and requested materials exist.

**Edge cases**

- A row with no original item and a row recording the item itself as original form separate groups for one pair; consumption is then deducted from only one of them.

**Formula**

Initial available and transferred quantities both equal summed transferred stock.

**Evidence** [stock_entry.py L6567–6627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6567-L6627) `get_alternative_items_for_work_order`

---

<a id="e-stk-entry-244"></a>

### E-STK-ENTRY-244 · Deplete alternative pool

`calculation` · trigger `called-by:split_alternative_items,get_unconsumed_raw_materials` · applies to Stock Entry · confidence high

For the same order join submitted entries with nonnull detail source for Manufacture, manufacturing consumption or returned manufacturing transfers. Restrict actual codes to the transferred pool and omit the optional excluded entry. Sum stock quantities by actual and original. Deduct only from the exact actual and effective-original pair without clamping.

**Conditions**

- [E-STK-ENTRY-243](/kb/rules/e-stk-entry-3/#e-stk-entry-243) has qualifying materials.
- Both callers pass the current entry name as the excluded entry unless the document is new; the transfer query does not apply the exclusion.

**Formula**

Available = initial stock − matching consumption and returns.

**Evidence** [stock_entry.py L6629–6656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6629-L6656) `get_alternative_items_for_work_order`; [stock_entry.py L4997–5001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4997-L5001) `StockEntry.split_alternative_items`; [stock_entry.py L5235–5239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5235-L5239) `StockEntry.get_unconsumed_raw_materials`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-245"></a>

### E-STK-ENTRY-245 · Distribute substitute demand

`calculation` · trigger `called-by:split_alternative_items,get_unconsumed_raw_materials` · applies to Stock Entry · confidence high

Use nonnegative availability weights, falling back to nonnegative transferred quantities when the first sum is zero. Return no split if both sums vanish. In supplied order skip zero weights. Round each proportional share to detail entered precision and cap at pending demand, except the last weighted material takes the remainder. Reduce pending before retaining only positive rounded shares at the same precision, including the last share.

**Conditions**

- A material list and requested quantity are supplied.

**Porting notes**

- The transfer aggregation supplies no explicit order for residual assignment.

**Formula**

Ordinary share = minimum of remaining quantity and rounded request × weight / total weight, rounding the quotient.

**Evidence** [stock_entry.py L6659–6688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6659-L6688) `split_qty_by_alternative_items`

---

<a id="e-stk-entry-246"></a>

### E-STK-ENTRY-246 · Transfer-derived finished valuation

`calculation` · trigger `called-by:external` · applies to Stock Entry · confidence high

Read cached work order transferred coverage. Divide the sum of outgoing values for all submitted Material Transfer for Manufacture entries of that order by this quantity in the database, without excluding returns. Return the first result rate if present.

**Conditions**

- A work order is supplied.

**Porting notes**

- There is no explicit zero-divisor guard.

**Formula**

Rate = summed outgoing value / transferred production coverage.

**Evidence** [stock_entry.py L6691–6709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6691-L6709) `get_valuation_rate_for_finished_good_entry`

---

<a id="e-stk-entry-247"></a>

### E-STK-ENTRY-247 · Unit details

`calculation` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.get_uom_details` · applies to Stock Entry · confidence high

Use factor one for missing item, missing code or matching stock unit. Otherwise join unit details to item and any template with the same stock unit, filter by requested unit, order by variant-parent flag ascending and take one. If no row exists use general unit conversion. This call defaults an unavailable factor to one, though the wrapper would warn and return blank unit for a falsy result. Return factor and stock quantity without precision rounding. The form calls this when the row unit changes and writes the response onto the row, and the item detail lookup merges it into its result.

**Conditions**

- An item, unit and quantity are supplied.

**Refused when**

- The helper can reject a missing factor for stock items only in strict mode, which this wrapper does not request.

**Formula**

Stock quantity = numeric quantity × numeric factor.

**Evidence** [stock_entry.py L6713–6726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6713-L6726) `get_uom_details`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [stock_entry.js L1273–1288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1273-L1288) `<module>`; [stock_entry.py L4176–4176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4176-L4176) `StockEntry.get_item_details`

**Tests cited** `TestStockEntry.test_conversion_factor_change`

---

<a id="e-stk-entry-248"></a>

### E-STK-ENTRY-248 · Expired batch inventory

`permission` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.get_expired_batch_items` · applies to Stock Entry · confidence high

Require Batch read and list accessible enabled batches with a set expiry strictly before today, without a page length limit. Return empty when none. Fetch automatic batch stock levels for those names, overlay item, batch and stock unit on each result, and retain only warehouses returned by a permission-filtered list of the matching names. The form offers this on a draft Material Issue without an inward subcontract order; it replaces all rows with the results, using the batch quantity as entered and stock quantity, stock unit as entered unit and factor one.

**Conditions**

- The expired inventory endpoint is invoked.

**Refused when**

- Deny callers without Batch read permission.

**Evidence** [stock_entry.py L6730–6757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6730-L6757) `get_expired_batch_items`; [stock_entry.py L6792–6807](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6792-L6807) `get_expired_batches`; [stock_entry.js L504–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L504-L531) `<module>`

**Tests cited** `TestStockEntry.test_expired_batch_items_need_batch_read_and_leave_out_batches_expiring_today`

---

<a id="e-stk-entry-249"></a>

### E-STK-ENTRY-249 · Warehouse lookup authorization

`permission` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.get_warehouse_details, client, called-by:StockEntry.get_item_details` · applies to Stock Entry · confidence high

The warehouse lookup accepts a JSON text or a map and first authorises the caller: select right on Item, then read right on Stock Entry. When a warehouse is supplied, both the warehouse and the company that owns it are compared with the caller’s user permissions that apply to Stock Entry documents (permissions with no restriction scope or scoped to Stock Entry); each comparison is made only when that allowed list is not empty. A supplied company is separately checked against the caller’s company restrictions for Item, and a missing company skips that check. Only when both a warehouse and an item code are present does it return `actual_qty` (the `qty_after_transaction` of the previous stock ledger record at the posting instant, or zero) and `basic_rate` (the incoming rate, see [E-STK-ENTRY-078](/kb/rules/e-stk-entry-1/#e-stk-entry-078) and [E-STK-ENTRY-096](/kb/rules/e-stk-entry-1/#e-stk-entry-096)); otherwise it returns an empty map after the checks.

**Conditions**

- The endpoint is invoked, even with incomplete arguments. The same function, including all its permission checks, is run by the server when a detail row is filled and a warehouse is present.

**Refused when**

- Refused when the caller lacks Item select rights.
- Refused when the caller lacks Stock Entry read rights.
- Refused when the warehouse or its owning company is outside a non-empty permitted list; the message names the inaccessible value.
- Refused when the supplied company is outside the caller’s company restrictions for Item.
- The rate lookup can refuse when no valuation rate can be found: this happens only if every fallback is empty, zero valuation was not allowed by the caller and perpetual inventory is enabled for the company, because the raise-on-missing-rate option is left on.

**Edge cases**

- The supplied company is not compared with the company that owns the warehouse.
- A missing or zero previous balance is reported as zero.

**Evidence** [stock_entry.py L6811–6835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6811-L6835) `get_warehouse_details`; [stock_entry.py L6838–6844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6838-L6844) `check_stock_entry_warehouse_permission`; [utils.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L99-L108) `check_company`; [stock_entry.py L4199–4201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4199-L4201) `StockEntry.get_item_details`; [utils.py L524–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L524-L539) `_get_incoming_rate`; [stock_ledger.py L3153–3158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3153-L3158) `get_valuation_rate`

**Tests cited** `TestStockEntry.test_get_warehouse_details_needs_stock_entry_read`, `TestStockEntry.test_get_warehouse_details_applies_warehouse_user_permission`, `TestStockEntry.test_get_warehouse_details_applies_warehouse_user_permission_for_stock_entry`, `TestStockEntry.test_get_warehouse_details_needs_item_select`, `TestStockEntry.test_get_warehouse_details_combines_warehouse_user_permissions_for_stock_entry`, `TestStockEntry.test_get_warehouse_details_applies_company_user_permission`

---

<a id="e-stk-entry-250"></a>

### E-STK-ENTRY-250 · Sample allowance

`calculation` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.validate_sample_quantity, client, called-by:move_sample_to_retention_warehouse` · applies to Stock Entry · confidence high

The check first refuses when the integer part of the received quantity is smaller than the integer part of the requested sample quantity. It then resolves the retention warehouse ([E-STK-ENTRY-251](/kb/rules/e-stk-entry-3/#e-stk-entry-251)). The retained quantity is zero without a batch; with a batch it is the current batch quantity in the retention warehouse. The limit is the Item field `sample_quantity`. If the retained quantity is at or above the limit, the user is warned and the request is set to zero. Next, the remaining capacity (limit minus retained) is computed; if the integer request exceeds the integer capacity, the user is warned and the request is replaced by the capacity. Otherwise the request is returned unchanged. Because the second test also runs after the reset to zero, a batch that already holds more than the limit returns a negative number, not zero; a batch holding exactly the limit returns zero.

**Conditions**

- A sample quantity check supplies item, company and receipt quantity, optionally a batch.
- Reading a batch quantity needs select right on Batch and user permission for the retention warehouse.

**Steps**

1. Compare integer received quantity with integer request.
2. Resolve the retention warehouse.
3. Read the retained batch quantity, or use zero without a batch.
4. Reset to zero when retained is at or above the limit.
5. Replace the request with limit minus retained when the request exceeds it.
6. Return the resulting number.

**Refused when**

- Refused when the integer received quantity is below the integer sample request; both quantities are shown.
- The batch quantity read refuses a caller without Batch select right.
- The batch quantity read refuses a caller who has no user permission for the retention warehouse.

**Edge cases**

- Without a batch nothing already retained is counted, so only the request itself is capped at the Item limit.
- The returned value is not rounded or converted to an integer.
- The batch quantity passes no posting date or time; disabled and expired batches are filtered out of the stock query, so they count as zero retained.
- A maximum of zero on the Item resets any request to zero.
- The purchase receipt and stock entry forms call this with the row quantity and stock quantity respectively (see [E-STK-ENTRY-325](/kb/rules/e-stk-entry-3/#e-stk-entry-325)).

**Formula**

Remaining capacity = Item `sample_quantity` − retained quantity.

**Evidence** [stock_entry.py L6848–6880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6848-L6880) `validate_sample_quantity`; [batch.py L293–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.py#L293-L315) `get_batch_qty`; [serial_and_batch_bundle.py L3839–3843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L3839-L3843) `get_batch_qty_for_stock`; [serial_and_batch_bundle.py L4062–4065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4062-L4065) `get_available_batches`; [stock_entry.py L6252–6258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6252-L6258) `move_sample_to_retention_warehouse`; [purchase_receipt.js L466–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L466-L482) `<module>`

**Tests cited** `TestStockEntry.test_sample_retention_stock_entry`, `TestStockEntry.test_validate_sample_quantity_raises_when_company_has_no_retention_warehouse`, `TestStockEntry.test_sample_retention_warehouse_denied_for_other_company`

---

<a id="e-stk-entry-251"></a>

### E-STK-ENTRY-251 · Retention warehouse authorization

`permission` · trigger `called-by:move_sample_to_retention_warehouse,validate_sample_quantity` · applies to Stock Entry · confidence high

Require read permission for the specific company before retrieving its cached sample warehouse. Use that configured warehouse for sample validation and movement.

**Conditions**

- A caller requests retention for a company.

**Settings**

- Company `sample_retention_warehouse` determines the storage location.

**Refused when**

- Deny access to a company the caller cannot read.
- Reject missing configuration and request a retention warehouse on that company.

**Evidence** [stock_entry.py L6883–6895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6883-L6895) `get_sample_retention_warehouse`

**Tests cited** `TestStockEntry.test_validate_sample_quantity_raises_when_company_has_no_retention_warehouse`, `TestStockEntry.test_sample_retention_warehouse_denied_for_other_company`

---

<a id="e-stk-entry-252"></a>

### E-STK-ENTRY-252 · Map supplier dispatch

`integration` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.get_items_from_subcontract_order, client` · applies to Stock Entry · confidence high

Deserialize a textual target to a document. Choose Purchase Order when its purchase link exists, otherwise Subcontracting Order. For a supplied source load its supplied materials, group by distinct main or item code and clear existing target items. Map the submitted header without children, copying supplier, supplier name and address and mapping `to_warehouse` to `supplier_warehouse`, excluding the other order link. Set dispatch purpose, corresponding order and standard type. Return the populated target.

**Conditions**

- A source name and usable target are supplied.
- The source order is read with a read permission check on it. Unless strict user permissions are enabled system-wide, the target entry also needs a create permission check.

**Refused when**

- Refuse a source without supplied items and explain there is nothing to transfer.
- Refuse an empty finished selection and request transfer items.
- Mapping requires a submitted source order.
- Refused when the caller has no read permission on the source order.
- Refused when the caller may not create the target entry (checked only while strict user permissions are off).

**Porting notes**

- Despite the optional signature, a null target is dereferenced before mapping.

**Evidence** [stock_entry.py L6937–6948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6937-L6948) `get_items_from_subcontract_order`; [subcontracting_controller.py L2049–2085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2049-L2085) `make_rm_stock_entry`; [subcontracting_controller.py L2143–2171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2143-L2171) `make_rm_stock_entry`; [stock_entry.js L1132–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1132-L1155) `<module>`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`

---

<a id="e-stk-entry-253"></a>

### E-STK-ENTRY-253 · Supplier dispatch quantities

`calculation` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.get_items_from_subcontract_order` · applies to Stock Entry · confidence high

Pool required less net supplied by raw item and finished code, dropping the finished distinction only for bill-based Subcontracting Order. Iterate finished codes and matching supply rows. Prefer a truthy explicit quantity otherwise round the smaller of individual and pooled remainder at target entered precision. Skip nonpositive amounts and decrement the pool. Append supply link, item metadata, unit, source warehouse or reserve fallback, supplier destination, main code, substitution permission and bundle, including direct tracking only in direct mode.

**Conditions**

- [E-STK-ENTRY-252](/kb/rules/e-stk-entry-3/#e-stk-entry-252) mapped a submitted order.

**Settings**

- Buying Settings `backflush_raw_materials_of_subcontract_based_on` equal to BOM enables raw-only pooling for Subcontracting Order.
- Buying Settings `backflush_raw_materials_of_subcontract_based_on` defaults to BOM.

**Formula**

Pending pool = sum of required quantity − total supplied quantity.

**Evidence** [stock_entry.py L6937–6948](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6937-L6948) `get_items_from_subcontract_order`; [subcontracting_controller.py L2086–2141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2086-L2141) `make_rm_stock_entry`; [subcontracting_controller.py L2174–2181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L2174-L2181) `get_pending_qty_by_material`; [buying_settings.json L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L108-L114) `<module>`

---

<a id="e-stk-entry-254"></a>

### E-STK-ENTRY-254 · Availability history

`integration` · trigger `called-by:get_available_materials` · applies to Stock Entry · confidence high

Join submitted entries for the order to details using converted quantity, retaining item, warehouse, original, accounting, tracking and completion data. Order by entry creation, entry name, item code and detail index. For Disassemble use Manufacture and Disassemble excluding the current entry. Otherwise take Manufacture, manufacturing consumption and manufacturing transfer only with nonnull sources. Apply an optional job card filter. Overlay bundle data by item, voucher and target for forward transfers, source otherwise, or source then target for disassembly.

**Conditions**

- An order availability pool is requested. Empty history yields no rows.

**Steps**

1. Group the posted tracking history as specified in [E-STK-ENTRY-357](/kb/rules/e-stk-entry-3/#e-stk-entry-357).

**Edge cases**

- The tracking overlay is grouped per item, warehouse and entry, not per detail row. When one entry has two or more rows with the same item and warehouse key, every one of those rows receives the whole group’s batches and serials, so the callers that add or deduct them count them once per row.
- Rows with no matching bundle keep only their direct batch and serial fields.
- Work orders with no submitted matching rows give an empty list. The work order return action calls the pool directly and does nothing when it is empty.

**Evidence** [stock_entry.py L7086–7170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7086-L7170) `get_stock_entry_data`; [work_order.py L4555–4558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4555-L4558) `make_stock_return_entry`

**Tests cited** `TestStockEntry.test_tracked_consumption_deducts_matching_attribution_bucket`, `TestStockEntry.test_consumption_prefers_exact_attribution_bucket`, `TestStockEntry.test_disassembly_after_material_transfer_returns_consumed_batches`

---

<a id="e-stk-entry-255"></a>

### E-STK-ENTRY-255 · Accumulate availability

`calculation` · trigger `called-by:add_transfered_raw_materials_in_items,_set_serial_batch_for_disassembly_from_available_materials` · applies to Stock Entry · confidence high

Group the history rows of [E-STK-ENTRY-254](/kb/rules/e-stk-entry-3/#e-stk-entry-254) into pools keyed by item code, warehouse and original-item code (`original_item`, or null). Outside disassembly the warehouse is the target warehouse for a forward Material Transfer for Manufacture and the source warehouse for every other row. In disassembly the original-item part is null for every row, finished and secondary rows as well as components. A component is a row with a source on a Manufacture entry, or without a source on any other entry. Its warehouse part is also blank, while any other row uses its source warehouse and otherwise its target. A new pool starts with zero balance, the first row's details and empty batches, serials and consumption map. Forward transfer rows are added to their pool, and in disassembly Manufacture rows are added too. A direct batch adds the row quantity and otherwise absolute bundle batch quantities are added. Direct serials are preferred over bundle serials, and the accumulated names are sorted.

**Conditions**

- Each additive history row feeds its selected pool.

**Formula**

Pool stock = sum of converted quantities before deductions.

**Evidence** [stock_entry.py L6951–6984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6951-L6984) `get_available_materials`; [stock_entry.py L7000–7010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7000-L7010) `_get_disassembly_material_key`; [stock_entry.py L7013–7025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7013-L7025) `_get_available_material`

**Tests cited** `TestStockEntry.test_tracked_consumption_deducts_matching_attribution_bucket`, `TestStockEntry.test_consumption_prefers_exact_attribution_bucket`, `TestStockEntry.test_disassembly_after_material_transfer_returns_consumed_batches`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-entry-256"></a>

### E-STK-ENTRY-256 · Attribute consumption

`state` · trigger `called-by:add_transfered_raw_materials_in_items,_set_serial_batch_for_disassembly_from_available_materials` · applies to Stock Entry · confidence high

For subtractive rows use only the exact bucket if an original is specified and the key exists. Otherwise prefer the exact key then other buckets for the same item and warehouse in map order. Initialize an empty exact bucket when none qualify. For each changed quantity record the consuming entry’s completion keyed by entry name, except manufacturing transfers.

**Conditions**

- A history movement is neither forward supply nor disassembly-mode production.

**Evidence** [stock_entry.py L6985–6997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6985-L6997) `get_available_materials`; [stock_entry.py L7028–7038](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7028-L7038) `_get_consumption_buckets`

**Tests cited** `TestStockEntry.test_tracked_consumption_deducts_matching_attribution_bucket`, `TestStockEntry.test_consumption_prefers_exact_attribution_bucket`

---

<a id="e-stk-entry-257"></a>

### E-STK-ENTRY-257 · Deplete tracking balances

`calculation` · trigger `called-by:get_available_materials` · applies to Stock Entry · confidence high

Deduct direct batch quantity or absolute bundle batch shares first. Use matching batch holders or the final bucket when no holder exists. For all but the last take at most positive batch balance and reduce both stock and batch, charging all residue to the last. Remove parsed direct or fallback bundled serials from their first holder and deduct one each only without batches. Apply remaining demand across buckets in order using positive stock caps except on the last.

**Conditions**

- Subtractive material has at least one candidate bucket.

**Edge cases**

- The last holder can become negative, and serial numbers found in no bucket are not removed and do not by themselves move quantity between buckets.
- If the batch quantities exceed the row quantity, the residual is negative: the first bucket then takes that negative amount, which raises its balance. No rounding is applied to any step.

**Formula**

Residual demand = numeric stock demand − batch deductions − matched serial count when no batches.

**Evidence** [stock_entry.py L7041–7062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7041-L7062) `_deduct_consumed_material`; [stock_entry.py L7065–7071](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7065-L7071) `_deduct_consumed_qty`; [stock_entry.py L7074–7083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7074-L7083) `_deduct_consumed_batch_qty`

**Tests cited** `TestStockEntry.test_tracked_consumption_deducts_matching_attribution_bucket`, `TestStockEntry.test_consumption_prefers_exact_attribution_bucket`

---

<a id="e-stk-entry-258"></a>

### E-STK-ENTRY-258 · Insert explicit tracking bundle

`state` · trigger `called-by:add_batchwise_finished_good,update_item_in_stock_entry_detail,set_serial_no_batch_for_finished_good` · applies to Stock Entry · confidence high

The helper builds a Serial and Batch Bundle only when the item is serialised or batch tracked; otherwise it returns nothing. The bundle carries voucher type Stock Entry, the entry’s company, posting date and time, the item and warehouse of the given child, and the transaction direction, which defaults to Inward. With both serial numbers and batches, one entry is added per unit: for each batch, while the quantity rounded at the detail `qty` precision is above zero, one is subtracted and the next serial number of that batch is taken (serial numbers are looked up by item, batch and membership of the given names, then sorted). With serial numbers only, every supplied name gets an entry. With batches only, each batch whose quantity rounded at the `Serial and Batch Entry` `qty` precision is above zero gets one entry. A bundle with no entries is not saved; otherwise it is inserted ignoring permissions and its name is returned. On insert the bundle’s own validation overrides what the helper set: signs follow the direction (positive for Inward, negative for Outward), serialised quantities become 1 and every entry takes the bundle’s warehouse.

**Conditions**

- The item has `has_serial_no` or `has_batch_no`.
- Callers: finished goods by batch when batches were found, the work-order serial number assignment for finished rows without a bundle, and consumption rows built from transferred material only when Stock Settings `use_serial_batch_fields` is off (there the direction is Outward; the other two callers use the Inward default).

**Settings**

- Stock Settings `use_serial_batch_fields` decides whether consumption rows use this helper.
- Stock Settings `enable_serial_and_batch_no_for_item` must be on for the bundle to be saved.

**Refused when**

- Inserting is refused when serial and batch numbers are not activated in Stock Settings (`enable_serial_and_batch_no_for_item`), and by the bundle’s other validations.
- A batch with no matching serial number, or fewer serial numbers than its quantity, raises a programming error because the helper has no fallback.

**Porting notes**

- The helper writes negative quantities and the row’s warehouse on entries, both of which the insert validation replaces; a port should produce the normalised values directly.
- A fractional quantity in the combined case takes one serial number for the fraction.

**Evidence** [stock_entry.py L7173–7231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7173-L7231) `create_serial_and_batch_bundle`; [stock_entry.py L7234–7246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7234-L7246) `get_batchwise_serial_nos`; [stock_entry.py L5484–5492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5484-L5492) `StockEntry.update_item_in_stock_entry_detail`; [stock_entry.py L4919–4938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L4919-L4938) `StockEntry.add_batchwise_finished_good`; [stock_entry.py L6102–6114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6102-L6114) `StockEntry.set_serial_no_batch_for_finished_good`; [serial_and_batch_bundle.py L150–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L150-L152) `SerialandBatchBundle.validate`; [serial_and_batch_bundle.py L841–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L841-L847) `SerialandBatchBundle.calculate_total_qty`; [serial_and_batch_bundle.py L1599–1606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1599-L1606) `SerialandBatchBundle.set_is_outward`; [serial_and_batch_bundle.py L1609–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1609-L1612) `SerialandBatchBundle.set_warehouse`; [serial_and_batch_bundle.py L160–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L160-L167) `SerialandBatchBundle.validate_allow_to_set_serial_batch`

---

<a id="e-stk-entry-259"></a>

### E-STK-ENTRY-259 · Earlier operation tracking pool

`calculation` · trigger `called-by:set_previous_operation_serial_batch` · applies to Stock Entry · confidence high

The pool of earlier-operation output is empty unless a work order, item code and warehouse are all given, a Work Order Operation row of that order names the item as `finished_good`, and the item is serialised or batch tracked. Production is read from bundles on finished rows of submitted Manufacture entries of the order whose target is the warehouse. Consumption is read from bundles on every submitted row of the order, of any purpose, whose source is the warehouse. Non-cancelled tracking entries of those bundles are read ordered by bundle name then entry index: serial numbers are listed and batch quantities are summed as absolute values. Available serial numbers are the produced ones not in the consumed list, in that order; available batches are those where produced minus consumed is above zero.

**Conditions**

- A tracked operation output is requested.

**Edge cases**

- Rows that carry only direct batch or serial fields and no bundle are invisible on both sides.
- Consumption by entries without this work order is not subtracted, so the pool can name stock that has already left.
- A serial number consumed once stays excluded even if it was later returned to the warehouse.
- The order of serial numbers and batches follows bundle names, not posting time or expiry, and expiry is not checked here.
- Because nothing is rounded, a tiny floating remainder can leave a batch listed as available.

**Formula**

Available batch quantity = sum of absolute produced quantities − sum of absolute consumed quantities, without rounding.

**Evidence** [stock_entry.py L7270–7298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7270-L7298) `get_previous_operation_output_sn_batch`; [stock_entry.py L7301–7322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7301-L7322) `_get_operation_sn_batch`; [stock_entry.py L7325–7346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7325-L7346) `_get_operation_bundles`

---

<a id="e-stk-entry-260"></a>

### E-STK-ENTRY-260 · Select earlier operation output

`defaulting` · trigger `called-by:ManufactureEntry.add_raw_materials, called-by:erpnext.manufacturing.doctype.job_card.job_card.make_stock_entry` · applies to Stock Entry · confidence high

For a consumption or transfer-out row, the warehouse is `s_warehouse`, else `from_warehouse`, and the demand is `qty` times `conversion_factor` (one if empty). Nothing happens without a work order, a warehouse, a positive demand, or when the row already has a bundle, serial number or batch number. From the earlier-operation pool ([E-STK-ENTRY-259](/kb/rules/e-stk-entry-3/#e-stk-entry-259)), if serial numbers exist the first integer-part-of-demand names are taken and batches are ignored; otherwise batches are taken in pool order, each up to the remaining demand, without rounding. If nothing is picked the row is left as it is. Otherwise an unsubmitted outward bundle is saved for the full demand with the picked names, and the row gets the bundle and `use_serial_batch_fields` set to off. Although the pool is meant to fill only what is available, the bundle builder refuses an outward bundle whose total is below the demand, so a short pool stops the operation with an insufficient stock error instead of leaving a partial selection.

**Conditions**

- A work order, source warehouse and positive demand exist and the row has no tracking yet.
- In the job card production path this runs only for rows of a card that skips material transfer; in the job card material transfer mapping it runs for every mapped row.

**Refused when**

- Refused with an insufficient stock message when the picked serial numbers or batches add up to less than the demand, compared after rounding both at the bundle total precision.

**Edge cases**

- A serialised item with a fractional demand takes only the integer part and is therefore refused as short.
- A serialised pool with a demand below one picks nothing and leaves the row untouched.
- An empty pool leaves the row untouched without any message.

**Formula**

Demand = entered quantity × conversion factor defaulting to one.

**Evidence** [stock_entry.py L7349–7362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7349-L7362) `_cap_pool_to_qty`; [stock_entry.py L7365–7400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7365-L7400) `set_previous_operation_serial_batch`; [serial_batch_bundle.py L1286–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1286-L1292) `SerialBatchCreation.set_other_details`; [serial_batch_bundle.py L1361–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1361-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_batch_bundle.py L1415–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1426) `SerialBatchCreation.validate_qty`; [job_card.py L2821–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2821-L2831) `make_stock_entry`

**Tests cited** `TestJobCard.test_semi_fg_auto_pull_with_uom_conversion`

---

<a id="e-stk-entry-261"></a>

### E-STK-ENTRY-261 · Read finished traceability

`permission` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.get_fg_mapping` · applies to Stock Entry · confidence high

Load the requested entry, check read permission and return the ordered finished targets and raw tracking entries under [E-STK-ENTRY-262](/kb/rules/e-stk-entry-3/#e-stk-entry-262) and [E-STK-ENTRY-263](/kb/rules/e-stk-entry-3/#e-stk-entry-263). The shared gate also checks write permission for edits and submit permission for edits to a submitted document.

**Conditions**

- The operation is a mapping read or write.

**Refused when**

- Deny missing document permission or missing submit permission for submitted edits.
- Reject a purpose other than Manufacture or Repack and state the allowed purposes.
- Reject cancelled entries even on reads.

**Evidence** [stock_entry.py L7404–7410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7404-L7410) `get_fg_mapping`; [stock_entry.py L7581–7595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7581-L7595) `get_stock_entry_for_fg_mapping`

---

<a id="e-stk-entry-262"></a>

### E-STK-ENTRY-262 · Finished tracking identities

`calculation` · trigger `called-by:get_fg_mapping,set_fg_mapping,set_fg_mapping_on_submit` · applies to Stock Entry · confidence high

Join finished details with nonblank targets to bundles of type Stock Entry whose voucher name is blank, null or this entry, then to tracking children. Order by detail index and tracking index. When any serial exists on a detail use only serial targets for that detail, otherwise batches. Skip empty identifiers. Group by field and value retaining first item and order and sum absolute quantities.

**Conditions**

- A mapping lookup or submission needs finished targets.

**Edge cases**

- Only rows that already point to a bundle are seen; a draft row that carries only direct serial or batch fields contributes no target.
- The bundle’s own document status and cancellation flag are not filtered.

**Formula**

Target quantity = sum of absolute child quantities by typed target.

**Evidence** [stock_entry.py L7598–7641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7598-L7641) `get_fg_values`; [stock_entry.py L7685–7687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7685-L7687) `get_own_bundle_condition`

---

<a id="e-stk-entry-263"></a>

### E-STK-ENTRY-263 · Editable raw tracking set

`integration` · trigger `called-by:get_fg_mapping,set_fg_mapping,set_fg_mapping_on_submit` · applies to Stock Entry · confidence high

Join nonfinished source-only details of this entry to their bundles and tracking children. Require Stock Entry bundle type and blank, null or matching voucher name. Return child name, item identity, serial, batch, quantity and both finished links ordered by detail then tracking index. Draft-only mode requires both bundle and child draft. Locking mode selects for update.

**Conditions**

- The caller requests raw mapping rows. Both optional modes default off.

**Evidence** [stock_entry.py L7644–7682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7644-L7682) `get_raw_material_entries`; [stock_entry.py L7685–7687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7685-L7687) `get_own_bundle_condition`

---

<a id="e-stk-entry-264"></a>

### E-STK-ENTRY-264 · Authorize mapping edits

`permission` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.set_fg_mapping` · applies to Stock Entry · confidence high

Apply [E-STK-ENTRY-261](/kb/rules/e-stk-entry-3/#e-stk-entry-261) with write access. Decode mapping and replace falsy input with an empty dictionary. Collect typed finished targets. For submitted entries lock raw rows, otherwise restrict to draft bundle and draft child rows.

**Conditions**

- The mapping API has a valid entry and required permissions.

**Refused when**

- Reject a truthy nondictionary input and request a map keyed by raw entries.
- Reject an entry lacking tracked finished targets and identify it.

**Evidence** [stock_entry.py L7414–7437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7414-L7437) `set_fg_mapping`

---

<a id="e-stk-entry-265"></a>

### E-STK-ENTRY-265 · Resolve target or clear

`validation` · trigger `called-by:set_fg_mapping` · applies to Stock Entry · confidence high

Accept a scalar or an object containing value and optional `fg_field`. A falsy value means clear both links. Otherwise match target value exactly with the supplied field if nonnull and accept one match.

**Conditions**

- A raw mapping value must be resolved.

**Refused when**

- Reject no match and identify the value as foreign to this entry.
- Reject multiple matches and request explicit choice of serial or batch for an ambiguous name.

**Evidence** [stock_entry.py L7553–7578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7553-L7578) `get_fg_target`

---

<a id="e-stk-entry-266"></a>

### E-STK-ENTRY-266 · Persist traceability edits

`state` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry.set_fg_mapping` · applies to Stock Entry · confidence high

For each supplied raw child resolve [E-STK-ENTRY-265](/kb/rules/e-stk-entry-3/#e-stk-entry-265) after membership checking. On submitted documents skip clears for unmapped rows. Group changes by target, setting the chosen finished field and nulling the other, or clearing both on draft. Submitted updates additionally require both stored links still blank or null. Leave unspecified rows unchanged.

**Conditions**

- [E-STK-ENTRY-264](/kb/rules/e-stk-entry-3/#e-stk-entry-264) passed and raw entries are eligible.

**Refused when**

- Reject any unknown or ineligible raw tracking identifier and identify its entry.
- On submitted documents reject an existing mapping even if the requested value is identical or empty.

**Edge cases**

- All entries in the map are checked before anything is written, so one bad entry leaves every link unchanged.
- The links are written by direct update statements: no document hooks, version record or modified stamp change.

**Porting notes**

- The row lock and repeated empty-link predicate protect against concurrent edits.

**Evidence** [stock_entry.py L7414–7414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7414-L7414) `set_fg_mapping`; [stock_entry.py L7438–7476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7438-L7476) `set_fg_mapping`

---

<a id="e-stk-entry-267"></a>

### E-STK-ENTRY-267 · Check saved traceability

`validation` · trigger `on_submit` · applies to Stock Entry · confidence high

Only Manufacture and Repack with both finished targets and raw tracking rows check draft mappings. Prefer existing finished serial over finished batch and require every populated typed target to occur among current outputs. Group raw rows by item. Validation precedes the automatic mapping setting, so disabling automation preserves the check.

**Conditions**

- Stock posting has produced tracking data on both sides.

**Refused when**

- If a saved target is absent reject and identify the raw tracking value and invalid finished target.

**Evidence** [stock_entry.py L7479–7512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7479-L7512) `set_fg_mapping_on_submit`

---

<a id="e-stk-entry-268"></a>

### E-STK-ENTRY-268 · Largest-remainder mapping quotas

`calculation` · trigger `on_submit` · applies to Stock Entry · confidence high

Compute quotas per raw item using row counts including already mapped rows and batch rows. Use each target’s stock quantity or one if falsy. Round shares to 6 decimals and floor them. Give one extra to each of the largest fractional remainders until the difference from the count is exhausted, preserving earlier targets on ties.

**Conditions**

- Automatic mapping is enabled and eligible raw and finished rows exist.

**Formula**

Share = raw row count × target quantity / total target quantity.

**Evidence** [stock_entry.py L7495–7496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7495-L7496) `set_fg_mapping_on_submit`; [stock_entry.py L7514–7521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7514-L7521) `set_fg_mapping_on_submit`; [stock_entry.py L7536–7550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7536-L7550) `get_fg_quotas`

---

<a id="e-stk-entry-269"></a>

### E-STK-ENTRY-269 · Fill empty raw mappings

`state` · trigger `on_submit` · applies to Stock Entry · confidence high

Count existing assignments per target within each item group. Scan rows in order, skipping mapped rows and nonserialized rows when multiple targets exist. Assign the first target below its [E-STK-ENTRY-268](/kb/rules/e-stk-entry-3/#e-stk-entry-268) quota and increment its count. Leave unmatched rows untouched and bulk write only the selected field for each group.

**Conditions**

- [E-STK-ENTRY-267](/kb/rules/e-stk-entry-3/#e-stk-entry-267) passes and automatic mapping is enabled.

**Settings**

- Stock Settings `auto_map_raw_materials_to_finished_goods` enables filling blank mappings.
- Stock Settings `auto_map_raw_materials_to_finished_goods` defaults to off.

**Evidence** [stock_entry.py L7511–7533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7511-L7533) `set_fg_mapping_on_submit`; [stock_settings.json L586–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L586-L592) `<module>`

---

<a id="e-stk-entry-270"></a>

### E-STK-ENTRY-270 · Standard type names

`validation` · trigger `validate` · applies to Stock Entry Type · confidence high

Check standard designation first. Only names in the purpose vocabulary of [E-STK-ENTRY-034](/kb/rules/e-stk-entry-1/#e-stk-entry-034) may carry the standard flag. The test is on name and does not enforce equality to the selected purpose. Custom types bypass the name test.

**Conditions**

- The record is marked standard.

**Refused when**

- Reject a standard name outside the allowed vocabulary and identify the type.

**Evidence** [stock_entry_type.py L45–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L45-L46) `StockEntryType.validate`; [stock_entry_type.py L63–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L63-L79) `StockEntryType.validate_standard_type`

**Tests cited** `TestStockEntryType.test_stock_entry_type_non_standard`, `TestStockEntryType.test_stock_entry_type_is_standard`

---

<a id="e-stk-entry-271"></a>

### E-STK-ENTRY-271 · Transit defaults on types

`validation` · trigger `validate` · applies to Stock Entry Type · confidence high

After the standard-name check disallow transit on any standard type. For a nonstandard type clear an enabled transit flag if purpose differs from Material Transfer. Otherwise preserve the choice.

**Conditions**

- The type has `add_to_transit` enabled.

**Refused when**

- Reject a standard transit type and direct creation of a separate type.

**Evidence** [stock_entry_type.py L45–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L45-L49) `StockEntryType.validate`; [stock_entry_type.py L55–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L55-L61) `StockEntryType.validate_add_to_transit`

**Tests cited** `TestStockEntryType.test_add_to_transit_not_allowed_on_standard_type`

---

<a id="e-stk-entry-272"></a>

### E-STK-ENTRY-272 · Protect standard type deletion

`validation` · trigger `on_trash` · applies to Stock Entry Type · confidence high

Check the standard flag on deletion. Custom types are allowed through this check.

**Conditions**

- The type is being deleted.

**Refused when**

- Reject deletion of a standard type and identify it.

**Evidence** [stock_entry_type.py L51–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L51-L53) `StockEntryType.on_trash`

**Tests cited** `TestStockEntryType.test_standard_type_cannot_be_deleted`

---

<a id="e-stk-entry-273"></a>

### E-STK-ENTRY-273 · Construct card production

`defaulting` · trigger `called-by:make_stock_entry_for_semi_fg_item` · applies to Stock Entry · confidence high

Copy caller attributes to the builder and construct a new Stock Entry with purpose and company. When a bill exists enable bill mode and multilevel explosion and set its name. Copy completion, loss, project and job card, choose standard type, then assign order. Prepare sources, add raw materials, then append the finished item. This routine does not save the entry.

**Conditions**

- The card production builder is invoked.

**Evidence** [stock_entry_type.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L83-L85) `ManufactureEntry.__init__`; [stock_entry_type.py L87–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L87-L106) `ManufactureEntry.make_stock_entry`

**Tests cited** `TestStockEntryType.test_job_card_record_output_picks_transferred_serial_nos`, `TestStockEntryType.test_job_card_record_output_picks_transferred_batches`

---

<a id="e-stk-entry-274"></a>

### E-STK-ENTRY-274 · Card requirements and warehouse defaults

`defaulting` · trigger `called-by:ManufactureEntry.make_stock_entry` · applies to Stock Entry · confidence high

Only when transfer is skipped without backflushing work in progress, index source warehouses by item from this card’s children. Load Job Card Item rows by parent with child reference, code, source, requirement, transferred and consumed quantities, name, units, group and description. Group by code adding only requirements to the first record. The builder then replaces the expense account, cost center and default warehouse of each material when the value is missing or belongs to another company. Because the card material query selects none of these three fields, each is always missing, so every material always receives the company stock adjustment account and the company cost center, and its default warehouse is set to nothing.

**Conditions**

- A card is linked for material retrieval.

**Porting notes**

- No explicit order resolves duplicate child metadata or source maps.

**Evidence** [stock_entry_type.py L108–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L108-L119) `ManufactureEntry.prepare_source_warehouse`; [stock_entry_type.py L306–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L306-L346) `ManufactureEntry.get_items_from_job_card`

---

<a id="e-stk-entry-275"></a>

### E-STK-ENTRY-275 · Issue actual card transfers

`calculation` · trigger `called-by:ManufactureEntry.make_stock_entry` · applies to Stock Entry · confidence high

Only with a job card load its grouped requirements. Use Manufacturing Settings `backflush_raw_materials_based_on` overridden by a populated cached bill basis. For non-BOM backflush prepare transferred tracking. Set sources from the prepared map or work in progress, with blank targets. When transfer is required and basis differs from BOM, consume the entire transferred remainder and attach available tracking before appending details.

**Conditions**

- A card exists, transfer is required and the basis differs from BOM.

**Settings**

- Manufacturing Settings `backflush_raw_materials_based_on` defaults to BOM.

**Refused when**

- Reject a negative remainder and identify the overconsumed item.

**Edge cases**

- The remainder and the negative test use unrounded numbers, so a floating residue below zero is refused.
- The whole unconsumed remainder is taken whatever quantity is being produced. A row with a zero remainder stays in the material map and is dropped only when detail rows are created ([E-STK-ENTRY-210](/kb/rules/e-stk-entry-2/#e-stk-entry-210)).
- Without a job card no raw material is added at all.
- A shortfall of serial numbers or batches against the remainder is refused when the bundle is saved ([E-STK-ENTRY-278](/kb/rules/e-stk-entry-3/#e-stk-entry-278)).

**Formula**

Quantity = numeric transferred − consumed.

**Evidence** [stock_entry_type.py L121–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L121-L155) `ManufactureEntry.add_raw_materials`; [stock_entry_type.py L166–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L166-L169) `ManufactureEntry.add_raw_materials`; [manufacturing_settings.json L107–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L107-L113) `<module>`

**Tests cited** `TestStockEntryType.test_job_card_record_output_picks_transferred_serial_nos`, `TestStockEntryType.test_job_card_record_output_picks_transferred_batches`, `TestStockEntryType.test_job_card_record_output_picks_replacement_batch_after_return`, `TestStockEntryType.test_job_card_material_consumption_picks_remaining_serial_nos`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-276"></a>

### E-STK-ENTRY-276 · Partial card consumption

`calculation` · trigger `called-by:ManufactureEntry.make_stock_entry` · applies to Stock Entry · confidence high

For bill backflush or skipped transfers divide requested production by card planned quantity including pending, cap at one and use one for zero plan. Limit proportional requirement to the nonnegative unconsumed balance. Remove zero results before appending and when transfer is skipped select prior operation tracking under [E-STK-ENTRY-260](/kb/rules/e-stk-entry-3/#e-stk-entry-260).

**Conditions**

- The card path uses BOM or skips material transfer.

**Edge cases**

- Neither the share nor the resulting quantity is rounded here.
- The required quantity used is the sum over all card rows of the item, but transferred and consumed quantities come from the first such row only ([E-STK-ENTRY-274](/kb/rules/e-stk-entry-3/#e-stk-entry-274)).

**Formula**

Quantity = minimum of required × production share and maximum of zero and required less consumed.

**Evidence** [stock_entry_type.py L141–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L141-L147) `ManufactureEntry.add_raw_materials`; [stock_entry_type.py L156–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L156-L169) `ManufactureEntry.add_raw_materials`; [stock_entry_type.py L171–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L171-L179) `ManufactureEntry.get_production_share`

---

<a id="e-stk-entry-277"></a>

### E-STK-ENTRY-277 · Draw card tracking

`calculation` · trigger `called-by:ManufactureEntry.update_available_serial_batches` · applies to Stock Entry · confidence high

Match item and source warehouse. From a nonempty serial map take positive-balance names up to integer entered quantity in map order and delete selected names. Only without that map use batches in map order until demand is met. Round the lesser of balance and demand at tracking quantity precision, retain positive shares, round remaining demand at that precision and deduct selected quantities from the shared map deleting exhausted batches. Missing keys return empty selections.

**Conditions**

- The transferred card path requests a selection.

**Formula**

Batch share = rounded minimum of remaining quantity and batch balance.

**Evidence** [stock_entry_type.py L181–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L181-L213) `ManufactureEntry.parse_available_serial_batches`

**Tests cited** `TestStockEntryType.test_transferred_batch_picking_ignores_float_residue`, `TestStockEntryType.test_job_card_record_output_picks_replacement_batch_after_return`, `TestStockEntryType.test_job_card_material_consumption_picks_remaining_serial_nos`

---

<a id="e-stk-entry-278"></a>

### E-STK-ENTRY-278 · Card outward package

`state` · trigger `called-by:ManufactureEntry.add_raw_materials` · applies to Stock Entry · confidence high

If tracking was selected create an unsubmitted outward bundle for material, source, combined posting instant, voucher type, company, full quantity and selected serials and batches. Assign its name to the input material. Leave empty selections alone.

**Conditions**

- [E-STK-ENTRY-277](/kb/rules/e-stk-entry-3/#e-stk-entry-277) returns serials or batches.

**Refused when**

- Refused with an insufficient stock message when the selected serial numbers or batches total less than the material quantity, compared after rounding both at the bundle total precision.

**Edge cases**

- No selection at all leaves the row without a bundle and raises nothing here.

**Evidence** [stock_entry_type.py L215–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L215-L235) `ManufactureEntry.update_available_serial_batches`; [serial_batch_bundle.py L1286–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1286-L1292) `SerialBatchCreation.set_other_details`; [serial_batch_bundle.py L1361–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1361-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_batch_bundle.py L1415–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1426) `SerialBatchCreation.validate_qty`

**Tests cited** `TestStockEntryType.test_job_card_record_output_picks_transferred_serial_nos`, `TestStockEntryType.test_job_card_record_output_picks_transferred_batches`

---

<a id="e-stk-entry-279"></a>

### E-STK-ENTRY-279 · Signed card tracking history

`calculation` · trigger `called-by:ManufactureEntry.add_raw_materials` · applies to Stock Entry · confidence high

Join submitted manufacturing transfer, Manufacture and manufacturing consumption entries for this card to details with nonnull bundles. Order by posting date and time. For forward transfers group by item and destination and negate bundle quantities. Otherwise group by item and source and preserve signs. Read each bundle’s children by index and accumulate serial and batch totals independently, retaining zero and negative balances.

**Conditions**

- Nonbill card backflush requests transferred selections.

**Formula**

Available tracking quantity = signed sum of tracking child quantities by tracking name within each item and warehouse.

**Evidence** [stock_entry_type.py L237–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L237-L269) `ManufactureEntry.get_stock_entry_data`; [stock_entry_type.py L271–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L271-L304) `ManufactureEntry.get_transferred_serial_batches`

**Tests cited** `TestStockEntryType.test_job_card_counts_same_time_transfers`, `TestStockEntryType.test_job_card_record_output_picks_replacement_batch_after_return`, `TestStockEntryType.test_job_card_material_consumption_picks_remaining_serial_nos`

---

<a id="e-stk-entry-280"></a>

### E-STK-ENTRY-280 · Card output receipt

`calculation` · trigger `called-by:ManufactureEntry.make_stock_entry` · applies to Stock Entry · confidence high

The job card production builder appends the finished good after the raw materials. It reads the produced item (`production_item`) with the company’s Item Default values laid over the item’s own, and builds one finished row: destination is the card’s finished goods warehouse, source is an explicit blank, quantity is the requested completion minus the process loss, name, description and stock unit come from the item, the expense account is the company Item Default `expense_account` and the cost center its `buying_cost_center`. The row is flagged `is_finished_item` and receives the builder’s bill of materials, and is appended through [E-STK-ENTRY-210](/kb/rules/e-stk-entry-2/#e-stk-entry-210) and [E-STK-ENTRY-211](/kb/rules/e-stk-entry-2/#e-stk-entry-211).

**Conditions**

- The card production builder has already prepared the raw material rows.
- The quantity and process loss are the values the job card passed in (see [E-STK-ENTRY-358](/kb/rules/e-stk-entry-3/#e-stk-entry-358)).

**Edge cases**

- A finished quantity that rounds to zero or below adds no finished row, because the entry’s purpose is Manufacture and it is not a return.
- Without an Item Default row for the company the account and cost center are passed empty: the cost center then comes from the default cost center lookup and the expense account is left unset by this step.
- The blank source is kept, so a header source warehouse is not copied onto the finished row.
- The row’s unit is the stock unit with a conversion factor of 1.
- No serial number, batch or bundle is assigned to the finished row by this step.

**Formula**

Finished quantity = `for_quantity` − `process_loss_qty`; it is not rounded here and is rounded at the detail `qty` precision when the row is created.

**Evidence** [stock_entry_type.py L348–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L348-L365) `ManufactureEntry.add_finished_good`; [item.py L1720–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1729) `get_item_defaults`; [stock_entry.py L5678–5705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5678-L5705) `StockEntry.add_to_stock_entry_detail`; [stock_entry.py L5735–5746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L5735-L5746) `StockEntry.add_to_stock_entry_detail`; [stock_entry_type.py L89–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L89-L89) `ManufactureEntry.make_stock_entry`

**Tests cited** `TestStockEntryType.test_job_card_record_output_picks_transferred_serial_nos`, `TestStockEntryType.test_job_card_record_output_picks_transferred_batches`

---

<a id="e-stk-entry-281"></a>

### E-STK-ENTRY-281 · Single item entry access and inputs

`permission` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry_utils.make_stock_entry, client` · applies to Stock Entry · confidence high

The convenience creator first requires create right on Stock Entry, even when nothing will be saved. Supplying either `posting_date` or `posting_time` sets `set_posting_time` and copies the supplied values. The posting date becomes today whenever no date was supplied. Truthy `inspection_required` and `apply_putaway_rule` values are copied. Non-empty `from_warehouse`, `to_warehouse` and `item_code` override the arguments `source`, `target` and `item`. A quantity given as text is converted to a float when it contains a decimal point and to an integer otherwise.

**Conditions**

- The convenience creation endpoint is called.
- The batch screen’s move button calls it with item, batch, quantity, source and target warehouse, so that entry is inserted and submitted at once.

**Refused when**

- Reject callers without Stock Entry creation rights.

**Evidence** [stock_entry_utils.py L39–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L39-L58) `make_stock_entry`; [stock_entry_utils.py L69–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L69-L99) `make_stock_entry`; [batch.js L137–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/batch/batch.js#L137-L149) `<module>`

**Tests cited** `TestStockEntry.test_make_stock_entry_needs_stock_entry_permission`

---

<a id="e-stk-entry-282"></a>

### E-STK-ENTRY-282 · Single item header defaults

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry_utils.make_stock_entry` · applies to Stock Entry · confidence high

Prefer supplied purpose. Otherwise choose Material Transfer for both warehouses, Material Issue for source alone and Material Receipt otherwise. Infer missing company from source or only without source from target, then use application default. Test mode supplies test company and item when absent. Copy receipt, delivery and invoice references, default transit off and opening to No. Fill missing cost center from company and absent expense from company stock adjustment only for opening No.

**Conditions**

- The creation helper has normalized input.

**Evidence** [stock_entry_utils.py L101–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L101-L136) `make_stock_entry`

---

<a id="e-stk-entry-283"></a>

### E-STK-ENTRY-283 · Optional single item bundle

`defaulting` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry_utils.make_stock_entry` · applies to Stock Entry · confidence high

Outside direct-field mode with serial, batch or batch map, prefer a single batch covering entered quantity over the map. Create an unsubmitted bundle with item, company, serials, source or fallback target, combined posting instant only if both fields exist and supplied rate or basic rate. Mark outward for source and inward otherwise. Clear direct serial and batch fields after creation. Otherwise retain direct fields.

**Conditions**

- Tracking input exists and `use_serial_batch_fields` is false.

**Refused when**

- An outward bundle is refused with an insufficient stock message when its serial numbers or batches total less than the entered quantity.

**Edge cases**

- The bundle is saved as a draft at this point even when the caller asked not to save the entry, leaving an unlinked draft bundle.
- For an inward bundle of an item with both serial numbers and batches, given exactly one batch and no serial numbers, new serial numbers are generated.
- A transfer with both warehouses gets one outward bundle on the source warehouse.

**Formula**

Bundle total = negative entered quantity with source, positive otherwise.

**Evidence** [stock_entry_utils.py L138–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L138-L177) `make_stock_entry`; [serial_batch_bundle.py L1286–1292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1286-L1292) `SerialBatchCreation.set_other_details`; [serial_batch_bundle.py L1361–1380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1361-L1380) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_batch_bundle.py L1415–1426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1415-L1426) `SerialBatchCreation.validate_qty`; [serial_batch_bundle.py L1382–1390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1382-L1390) `SerialBatchCreation.add_serial_nos_for_batch_item`

**Tests cited** `TestStockEntry.test_use_serial_and_batch_fields`, `TestStockEntry.test_serial_batch_bundle_type_of_transaction`

---

<a id="e-stk-entry-284"></a>

### E-STK-ENTRY-284 · Persist convenience entry

`state` · trigger `api:erpnext.stock.doctype.stock_entry.stock_entry_utils.make_stock_entry` · applies to Stock Entry · confidence high

Append one row with normalized item, warehouses, entered quantity, bundle, direct tracking and mode, cost center and expense. Choose rate or fallback basic rate, factor default one and Item sample quantity default zero. Set standard type. Unless `do_not_save`, insert, submit unless `do_not_submit`, then reload. Return the entry in all paths.

**Conditions**

- The caller controls persistence through the two opt-out flags.

**Formula**

Initial stock quantity = numeric quantity × numeric factor defaulting to one without rounding.

**Evidence** [stock_entry_utils.py L179–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L179-L208) `make_stock_entry`

**Tests cited** `TestStockEntry.test_make_stock_entry_needs_stock_entry_permission`

---

<a id="e-stk-entry-285"></a>

### E-STK-ENTRY-285 · Unused serial normalization

`integration` · trigger `called-by:make_stock_entry` · applies to Stock Entry · confidence high

The local helper joins populated serial fields with newlines, splits on newlines, removes duplicates through a set and joins again without guaranteed ordering. The creation path does not call this helper.

**Conditions**

- Only an explicit call of this nested function would normalize input.

**Evidence** [stock_entry_utils.py L60–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L60-L67) `make_stock_entry`; [stock_entry_utils.py L60–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_utils.py#L60-L67) `make_stock_entry.process_serial_numbers`

---

<a id="e-stk-entry-286"></a>

### E-STK-ENTRY-286 · Reservation dashboard link

`integration` · trigger `onload` · applies to Stock Entry · confidence high

The Stock Entry dashboard exposes Stock Reservation Entry transactions using `from_voucher_no` as their nonstandard relationship. Its default relationship field is `stock_entry`.

**Evidence** [stock_entry_dashboard.py L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_dashboard.py#L5-L14) `get_data`

---

<a id="e-stk-entry-287"></a>

### E-STK-ENTRY-287 · User-named entry types

`naming` · trigger `before_insert` · applies to Stock Entry Type · confidence high

A user creates a Stock Entry Type by typing its name (naming rule: set by the user; quick entry is enabled). Each type requires a `purpose`, which can be set only once, defaults to Material Issue and is one of: Material Issue, Material Receipt, Material Transfer, Material Transfer for Manufacture, Material Consumption for Manufacture, Manufacture, Repack, Send to Subcontractor, Disassemble, Receive from Customer, Return Raw Material to Customer, Subcontracting Delivery, Subcontracting Return. The flag `add_to_transit` defaults off and is shown only when the purpose is Material Transfer; the flag `is_standard` defaults off and is read-only. Changes are tracked, type names are marked as translatable, and the client script of the type registers no active handler.

**Evidence** [stock_entry_type.json L1–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.json#L1-L47) `<module>`; [stock_entry_type.json L86–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.json#L86-L97) `<module>`; [stock_entry_type.js L4–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.js#L4-L7) `<module>`

---

<a id="e-stk-entry-288"></a>

### E-STK-ENTRY-288 · Type maintenance roles

`permission` · trigger `called-by:has_permission` · applies to Stock Entry Type · confidence high

The role permissions of Stock Entry Type give System Manager, Manufacturing Manager and Stock Manager the rights to create, read, write, delete, email, export, print, report and share. Stock User can only read. The type has no submit, cancel or amend rights because it is not a submittable document.

**Evidence** [stock_entry_type.json L49–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.json#L49-L89) `<module>`; [stock_entry_type.py L17–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L17-L27) `StockEntryType`

---

<a id="e-stk-entry-289"></a>

### E-STK-ENTRY-289 · Voucher identity

`naming` · trigger `before_insert` · applies to Stock Entry, Stock Entry Detail · confidence high

Name submittable Stock Entry documents by mandatory `naming_series` using the MAT-STE-.YYYY.- pattern. The series is set once and excluded on copy. Require company, Stock Entry Type and a bulk-editable Stock Entry Detail table. Remember last company, fetch the hidden read-only purpose from the type, which replaces its value on each new or draft save ([E-STK-ENTRY-115](/kb/rules/e-stk-entry-1/#e-stk-entry-115)), and use type as title. Track changes, sort newest creation first and search by posting date, warehouse defaults, purpose and remarks. Data import is allowed for Stock Entry, and its name appears in global search.

**Evidence** [stock_entry.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L3-L4) `<module>`; [stock_entry.json L102–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L102-L121) `<module>`; [stock_entry.json L141–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L141-L164) `<module>`; [stock_entry.json L386–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L386-L394) `<module>`; [stock_entry.json L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L775-L781) `<module>`; [stock_entry.json L843–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L843-L850) `<module>`; [stock_entry.py L177–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L177-L193) `<module>`; [stock_entry.py L211–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L211-L212) `<module>`; [stock_entry.py L246–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L246-L246) `<module>`; [stock_entry.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L1-L8) `<module>`; [stock_entry.json L843–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L843-L850) `<module>`

---

<a id="e-stk-entry-290"></a>

### E-STK-ENTRY-290 · Voucher roles

`permission` · trigger `called-by:has_permission` · applies to Stock Entry · confidence high

Stock User, Manufacturing User, Manufacturing Manager and Stock Manager each have create, read, write, delete, submit, cancel, amend, print, report, email and share rights. Only Stock Manager also has import and export in this permission table.

**Evidence** [stock_entry.json L783–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L783-L841) `<module>`; [stock_entry.py L177–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L177-L193) `<module>`

---

<a id="e-stk-entry-291"></a>

### E-STK-ENTRY-291 · Header defaults and amendment references

`data-model` · trigger `called-by:new_doc` · applies to Stock Entry · confidence high

Default posting date and time to today and now without copying them. Editing posting time and requiring inspection default off, with the edit switch visible on drafts. Opening offers No and Yes. Print heading remains editable after submission. Job card, pick list and transfer percentage are read-only. The prior voucher link `amended_from` is read-only, excluded on copy and ignores user permissions. Return and additional transfer flags are hidden read-only and default off.

**Evidence** [stock_entry.json L235–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L235-L269) `<module>`; [stock_entry.json L508–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L508-L549) `<module>`; [stock_entry.json L558–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L558-L615) `<module>`; [stock_entry.json L639–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L639-L648) `<module>`; [stock_entry.json L728–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L728-L733) `<module>`; [stock_entry.py L194–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L194-L212) `<module>`; [stock_entry.py L216–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L216-L220) `<module>`; [stock_entry.py L240–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L240-L245) `<module>`

---

<a id="e-stk-entry-292"></a>

### E-STK-ENTRY-292 · Production controls

`data-model` · trigger `client` · applies to Stock Entry · confidence high

Show work order for Manufacture, manufacturing transfer, manufacturing consumption and Disassemble. Show bill mode for those purposes plus Repack, Material Issue and Send to Subcontractor. Default bill mode off and multilevel on. Bill number, stock-unit completion, multilevel and item generation depend on bill mode. Show loss section and quantity for positive completion on Manufacture or Repack, and percentage with bill mode and truthy completion. Show source entry only on Disassemble and read-only outgoing link on Material Transfer.

**Evidence** [stock_entry.json L124–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L124-L138) `<module>`; [stock_entry.json L166–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L166-L189) `<module>`; [stock_entry.json L271–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L271-L314) `<module>`; [stock_entry.json L650–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L650-L655) `<module>`; [stock_entry.json L680–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L680-L700) `<module>`; [stock_entry.py L197–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L197-L205) `<module>`; [stock_entry.py L217–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L217-L220) `<module>`; [stock_entry.py L244–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L244-L244) `<module>`; [stock_entry.py L259–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L259-L261) `<module>`

---

<a id="e-stk-entry-293"></a>

### E-STK-ENTRY-293 · Conditional reference fields

`data-model` · trigger `client` · applies to Stock Entry · confidence high

Show purchase and read-only subcontract links and supplier section for Send to Subcontractor or a Material Transfer return. Delivery and invoice references depend on Sales Return and purchase receipt on Purchase Return, legacy purposes outside [E-STK-ENTRY-034](/kb/rules/e-stk-entry-1/#e-stk-entry-034). Each address link depends on its warehouse and both displays are read-only. Show repair, inward order and virtual last scanned warehouse only when populated. Repair and inward links are read-only. The delivery note, sales invoice, purchase receipt and supplier name fields are also read-only.

**Evidence** [stock_entry.json L177–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L177-L225) `<module>`; [stock_entry.json L317–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L317-L373) `<module>`; [stock_entry.json L458–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L458-L500) `<module>`; [stock_entry.json L707–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L707-L712) `<module>`; [stock_entry.json L721–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L721-L725) `<module>`; [stock_entry.json L736–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L736-L741) `<module>`; [stock_controller.js L6–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L6-L8) `<module>`; [stock_entry.py L193–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L193-L201) `<module>`; [stock_entry.py L221–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L221-L222) `<module>`; [stock_entry.py L240–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L240-L254) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-stk-entry-294"></a>

### E-STK-ENTRY-294 · Movement totals and switches

`data-model` · trigger `client` · applies to Stock Entry · confidence high

Display read-only company-currency incoming, outgoing, difference, additional total and a total amount when truthy. Additional rows use Landed Cost Taxes and Charges and the collapsible area depends on total charges. Putaway defaults off for transfer and receipt. Transit (`add_to_transit`) defaults off and is shown for Material Transfer without outgoing entry. It is fetched from the type whenever it is empty, and an unticked box counts as empty. On each new or draft save an unticked box therefore takes the type's value, so it cannot stay off under a type that has transit on, while a ticked box is kept. Transit, return and progress are excluded on copy.

**Evidence** [stock_entry.json L409–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L409-L455) `<module>`; [stock_entry.json L558–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L558-L573) `<module>`; [stock_entry.json L622–648](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L622-L648) `<module>`; [stock_entry.py L191–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L191-L192) `<module>`; [stock_entry.py L208–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L208-L209) `<module>`; [stock_entry.py L214–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L214-L214) `<module>`; [stock_entry.py L255–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L255-L260) `<module>`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`; [document.py L3207–3211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3207-L3211) `Document._get_link_values_to_fetch`

---

<a id="e-stk-entry-295"></a>

### E-STK-ENTRY-295 · Detail identity and units

`data-model` · trigger `called-by:new_doc` · applies to Stock Entry Detail · confidence high

Stock Entry Detail is an editable bulk child table with random hash names and no separate role list. Require item, quantity, entered unit, stock unit and conversion factor. Fetch the read-only stock unit from Item; the fetch replaces any supplied value on each new or draft save. Show it, the factor with precision 9 and read-only converted quantity when units differ. Basic rate is a nonnegative company currency value per stock unit. Fetch read-only sample retention from Item in the same replacing way, defaulting off, and display integer sample quantity only for retention.

**Evidence** [stock_entry_detail.json L3–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L3-L9) `<module>`; [stock_entry_detail.json L101–149](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L101-L149) `<module>`; [stock_entry_detail.json L184–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L184-L204) `<module>`; [stock_entry_detail.json L243–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L243-L297) `<module>`; [stock_entry_detail.json L695–707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L695-L707) `<module>`; [stock_entry_detail.py L8–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.py#L8-L78) `<module>`; [document.py L3207–3211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3207-L3211) `Document._get_link_values_to_fetch`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`

---

<a id="e-stk-entry-296"></a>

### E-STK-ENTRY-296 · Detail edit constraints

`data-model` · trigger `client` · applies to Stock Entry Detail · confidence high

Lock source for Subcontracting Delivery or Return Raw Material to Customer and target for Receive from Customer. On that receipt display nonnegative read-only customer item cost and require a once-only `against_fg` inward order item link when `scio_detail` is absent. Show inspection on header demand, difference account and center for perpetual companies, the `subcontracted_item` link when the purpose is Send to Subcontractor and putaway on transfer or receipt. Zero valuation defaults off and locks with a source. Actual quantity is read-only but allowed on submit. Alternative permission (`allow_alternative_item`) defaults off, is read-only and is shown only when the row has a source. Manual rate defaults off and shows on Repack targets.

**Evidence** [stock_entry_detail.json L101–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L101-L122) `<module>`; [stock_entry_detail.json L330–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L330-L356) `<module>`; [stock_entry_detail.json L365–401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L365-L401) `<module>`; [stock_entry_detail.json L451–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L451-L455) `<module>`; [stock_entry_detail.json L544–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L544-L558) `<module>`; [stock_entry_detail.json L639–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L639-L666) `<module>`; [stock_entry_detail.py L8–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.py#L8-L77) `<module>`

---

<a id="e-stk-entry-297"></a>

### E-STK-ENTRY-297 · Output options

`data-model` · trigger `client` · applies to Stock Entry Detail · confidence high

Show the default-off finished flag only without secondary or valuation type, locking it on Subcontracting Delivery and Subcontracting Return. Show secondary type on nonfinished Manufacture targets with blank, Co-Product, By-Product, Scrap and Additional Finished Good choices. Valuation appears with a type and offers blank, Valuation Rate, % of Component Cost and Manual. Lock both selectors with a bill secondary link and valuation also without a type. The row also keeps a hidden, read-only `bom_secondary_item` reference to the bill secondary row, which is what locks the two selectors.

**Evidence** [stock_entry_detail.json L575–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L575-L580) `<module>`; [stock_entry_detail.json L669–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L669-L689) `<module>`; [stock_entry_detail.py L33–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.py#L33-L77) `<module>`; [stock_entry_detail.json L668–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L668-L689) `<module>`

---

<a id="e-stk-entry-298"></a>

### E-STK-ENTRY-298 · Tracking and copy boundaries

`data-model` · trigger `client` · applies to Stock Entry Detail · confidence high

Default direct tracking off. Show serial text and batch for direct mode, selection button for bundle mode and bundle link for bundle mode or submitted status. Do not copy serials, batch, bundle, inspection, material request pair, pick detail, original item, source entry pair, transferred quantity, purchase or subcontract supply links, job card detail or landed and customer costs. Fetch item group from the item, replacing any supplied value on each new or draft save, and show the read-only scanned flag only with a barcode.

**Evidence** [stock_entry_detail.json L306–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L306-L335) `<module>`; [stock_entry_detail.json L408–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L408-L448) `<module>`; [stock_entry_detail.json L464–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L464-L492) `<module>`; [stock_entry_detail.json L505–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L505-L541) `<module>`; [stock_entry_detail.json L583–647](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L583-L647) `<module>`; [stock_entry_detail.py L15–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.py#L15-L77) `<module>`; [document.py L3207–3211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3207-L3211) `Document._get_link_values_to_fetch`; [document.py L3173–3175](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3173-L3175) `Document.get_invalid_links`

---

<a id="e-stk-entry-299"></a>

### E-STK-ENTRY-299 · List state precedence

`state` · trigger `client` · applies to Stock Entry · confidence high

First mark manufacturing transfer returns orange even before checking status, with click filter excluding cancelled rows. Next show drafts red, then submitted Material Transfer dispatches with transit on and progress below 100 yellow. Legacy Send to Warehouse shows grey below 100 or green at 100 before checking cancellation. Remaining cancelled rows are red and others blue. Expose each populated warehouse as a separate filter in the source column.

**Evidence** [stock_entry_list.js L1–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry_list.js#L1-L70) `<module>`

---

<a id="e-stk-entry-300"></a>

### E-STK-ENTRY-300 · Setup and source filters

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

When the form is set up it: install landed charge triggers, exclude bundles from cancel-all and enable stock quantity editing according to the returned setting. Color item codes blue without source, otherwise green when stock quantity rounded at its precision fits actual balance and orange when it exceeds it. Search pending orders by company and purpose, outgoing entries by submitted status and progress below 100, and sources by submitted Manufacture optionally restricted to selected work order. Configure dimension filters. Hide generation and lock completion for card Manufacture. Any entry with a `pick_list` hides generation, and also locks completed quantity when it has no `job_card`.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_stock_entry` controls stock quantity editing.
- Boot `disable_serial_no_and_batch_selector` hides automatic tracking selection.
- Stock Settings `disable_serial_no_and_batch_selector` defaults to off.
- Stock Settings `allow_to_edit_stock_uom_qty_for_stock_entry` defaults to off.

**Evidence** [stock_entry.js L6–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L6-L51) `<module>`; [stock_entry.js L134–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L134-L165) `<module>`; [stock_entry.js L256–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L256-L269) `<module>`; [stock_settings.json L241–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L241-L247) `<module>`; [stock_settings.json L396–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L396-L402) `<module>`; [stock_settings.py L344–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.py#L344-L353) `get_enable_stock_uom_editing`; [boot.py L53–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L53-L55) `boot_session`

---

<a id="e-stk-entry-301"></a>

### E-STK-ENTRY-301 · Address and project lookups

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

Filter address searches by respective header warehouse and refresh each address display on selection. Restrict header and row project searches to company. On Receive from Customer query finished references for the inward order. Fetch supplier from purchase order when present at setup, otherwise from subcontracting order and customer from inward order. Bind supplier address lookup to supplier and request party details when supplier changes.

**Evidence** [stock_entry.js L53–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L53-L69) `<module>`; [stock_entry.js L116–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L116-L132) `<module>`; [stock_entry.js L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L145-L154) `<module>`; [stock_entry.js L1084–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1084-L1090) `<module>`; [stock_entry.js L1552–1560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1552-L1560) `<module>`; [stock_entry.js L1907–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1907-L1909) `<module>`

---

<a id="e-stk-entry-302"></a>

### E-STK-ENTRY-302 · Tracking filters

`permission` · trigger `client` · applies to Stock Entry Detail · confidence high

For batch selection send item and posting instant with current date and time fallbacks. Omit warehouse on Material Receipt and otherwise use source then target. Mark target-only movement inward and include expired batches for Material Receipt, Material Transfer and Material Issue. Restrict bundle selection to the item and document type, this voucher name or blank and uncancelled bundles.

**Conditions**

- The user opens a tracking lookup.

**Refused when**

- Block batch search before an item code is provided and request it.

**Evidence** [stock_entry.js L71–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L71-L114) `<module>`

---

<a id="e-stk-entry-303"></a>

### E-STK-ENTRY-303 · Inspection controls

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

Show row inspection links only for header inspection demand and the purpose and row criteria of [E-STK-ENTRY-216](/kb/rules/e-stk-entry-2/#e-stk-entry-216). For inspection-required saved drafts add the creation action. New forms return empty route options, otherwise prefill document, detail, item, description, first newline-delimited serial or null and batch. Use incoming direction for Manufacture, Material Receipt, Repack, Receive from Customer and Subcontracting Return and outgoing otherwise. Filter lookup by item, document name and child reference.

**Conditions**

- The inspection controls are refreshed and the header requires inspection.

**Evidence** [stock_entry.js L169–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L169-L219) `<module>`; [transaction.js L7–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L7-L35) `<module>`

---

<a id="e-stk-entry-304"></a>

### E-STK-ENTRY-304 · Generate recovery or receipt

`state` · trigger `client` · applies to Stock Entry · confidence high

On submitted Manufacture prompt for disassembly quantity defaulting to available output, displaying that maximum. With order request a disassembly from the order using quantity and source then open the returned form. Otherwise create a local Disassemble entry with company, source, bill mode, bill and quantity and mark generation via source. On populated source change in Disassemble fetch items directly and reset that flag if set, otherwise set completion to available quantity. Outgoing reference changes invoke [E-STK-ENTRY-168](/kb/rules/e-stk-entry-2/#e-stk-entry-168).

**Conditions**

- Recovery creation requires submitted Manufacture. Source handling requires a populated disassembly source.

**Evidence** [stock_entry.js L221–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L221-L254) `<module>`; [stock_entry.js L342–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L342-L425) `<module>`

---

<a id="e-stk-entry-305"></a>

### E-STK-ENTRY-305 · Draft material requests and substitutions

`integration` · trigger `client` · applies to Stock Entry · confidence high

On refresh limit editable secondary valuation choices to Valuation Rate and Manual and refresh tracking and warehouse controls. On drafts without inward order check consumption availability and offer request creation from selected rows or all rows when none selected. Copy work order, item identity, units, factor, group, description, image and quantity, using source as warehouse and today as required date. On any draft containing alternative permission equal to one offer substitutes only for permitted source rows, preserving `original_item`. The alternate-item dialog itself is described in [E-STK-ENTRY-437](/kb/rules/e-stk-entry-4/#e-stk-entry-437).

**Conditions**

- Draft actions depend on status and the stated order and row restrictions.

**Evidence** [stock_entry.js L271–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L271-L340) `<module>`

---

<a id="e-stk-entry-306"></a>

### E-STK-ENTRY-306 · Transit actions

`integration` · trigger `client` · applies to Stock Entry · confidence high

On submitted Material Transfer adding to transit below 100 percent offer end transit through [E-STK-ENTRY-232](/kb/rules/e-stk-entry-2/#e-stk-entry-232). For any submitted entry with positive progress offer noncancelled receipts by outgoing reference. On drafts without inward order offer mapping from submitted transit transfers below 100 using posting date with locked Material Transfer type and purpose and transit enabled.

**Conditions**

- The form refreshes with applicable draft or submitted status.

**Evidence** [stock_entry.js L342–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L342-L369) `<module>`; [stock_entry.js L577–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L577-L604) `<module>`

---

<a id="e-stk-entry-307"></a>

### E-STK-ENTRY-307 · Draft source mapping dialogs

`integration` · trigger `client` · applies to Stock Entry · confidence high

On drafts without inward order offer submitted Purchase Invoices by posting date with current supplier when populated. Offer submitted Material Requests by schedule date excluding Transferred, Issued, Cancelled and Stopped. Require request type Material Transfer by default, Material Issue or Customer Provided. The last choice reveals, focuses and requires customer. Map selections into the current document.

**Conditions**

- The form is draft and has no inward order.

**Evidence** [stock_entry.js L436–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L436-L502) `<module>`

---

<a id="e-stk-entry-308"></a>

### E-STK-ENTRY-308 · Expired issue selection

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

On draft Material Issue without an inward order offer [E-STK-ENTRY-248](/kb/rules/e-stk-entry-3/#e-stk-entry-248). A successful truthy response clears the entire grid. Append each result with item, source, both quantities equal to result quantity, entered unit set to stock unit, factor one and the batch number written into `batch_no`. The action sets neither the direct-tracking flag `use_serial_batch_fields` nor a target warehouse. Failed requests leave rows intact.

**Conditions**

- Purpose is Material Issue, status is draft and there is no inward order.

**Evidence** [stock_entry.js L504–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L504-L536) `<module>`; [stock_entry_detail.json L616–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_detail/stock_entry_detail.json#L616-L621) `<module>`

---

<a id="e-stk-entry-309"></a>

### E-STK-ENTRY-309 · Sample and inward controls

`integration` · trigger `client` · applies to Stock Entry · confidence high

For submitted Material Receipt or Manufacture with nonzero sample sum send company and all items to [E-STK-ENTRY-230](/kb/rules/e-stk-entry-2/#e-stk-entry-230) and open the returned entry if present. Prevent row addition for inward-linked Return Raw Material to Customer, Subcontracting Return and Subcontracting Delivery. On Receive from Customer initialize a new target from the first row with an inward detail if available.

**Conditions**

- The sample action requires a qualifying submitted entry. The addition restriction requires an inward order.

**Evidence** [stock_entry.js L544–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L544-L575) `<module>`; [stock_entry.js L839–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L839-L853) `<module>`; [stock_entry.js L1177–1186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1177-L1186) `<module>`

---

<a id="e-stk-entry-310"></a>

### E-STK-ENTRY-310 · Purpose-driven form state

`state` · trigger `client` · applies to Stock Entry · confidence high

Before save default missing entered units to stock units. A type change rebuilds bill actions, runs transit handling, refreshes warehouse visibility and makes the grid basic rate editable only for Material Receipt. Hide grid source on Material Receipt or Receive from Customer and target on Material Issue. Disable header source on Material Receipt and header target on Material Issue. Show sample columns only on Material Receipt and clear its bill mode. Hide additional costs on Material Issue and show accounting columns only for perpetual inventory.

**Refused when**

- When the asynchronous consumption check returns integer zero for Material Consumption for Manufacture, change purpose to Manufacture and report the disabled setting.

**Evidence** [stock_entry.js L606–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L606-L623) `<module>`; [stock_entry.js L802–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L802-L837) `<module>`; [stock_entry.js L855–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L855-L858) `<module>`; [stock_entry.js L1854–1867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1854-L1867) `<module>`; [stock_entry.js L1891–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1891-L1905) `<module>`

---

<a id="e-stk-entry-311"></a>

### E-STK-ENTRY-311 · Traceability dialog eligibility

`integration` · trigger `client` · applies to Stock Entry · confidence high

Offer mapping only on saved Manufacture and Repack before cancellation. Save dirty drafts first and fetch [E-STK-ENTRY-261](/kb/rules/e-stk-entry-3/#e-stk-entry-261). Submitted entries show only inputs lacking both finished links. Distinguish shared serial and batch names using a type suffix then integers starting at 2 until neither another label nor any real value collides. Stop with an advisory when all are mapped or either side lacks tracking, suggesting bundles for drafts.

**Conditions**

- A saved production or repack entry has status below 2.

**Evidence** [stock_entry.js L427–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L427-L434) `<module>`; [stock_entry.js L625–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L625-L680) `<module>`

---

<a id="e-stk-entry-312"></a>

### E-STK-ENTRY-312 · Traceability dialog writes

`state` · trigger `client` · applies to Stock Entry · confidence high

Keep a fixed table of raw tracking identifiers with read-only item, serial, batch and absolute quantity. Preselect existing serial target before batch using the unique label map. On save send each raw entry identifier to [E-STK-ENTRY-264](/kb/rules/e-stk-entry-3/#e-stk-entry-264) with the typed target or null for blank, then close and confirm success.

**Conditions**

- The mapping dialog contains eligible raw and finished rows.

**Evidence** [stock_entry.js L682–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L682-L766) `<module>`

---

<a id="e-stk-entry-313"></a>

### E-STK-ENTRY-313 · Dialog auto assignment

`calculation` · trigger `client` · applies to Stock Entry · confidence high

With exactly one target overwrite every displayed choice with that target. Otherwise group only serialized rows by item and overwrite choices only for groups whose row count divides evenly among targets. Assign equal contiguous blocks in display order, preserving batch-only rows and indivisible groups. Refresh without saving.

**Conditions**

- The user invokes automatic assignment in the mapping dialog.

**Formula**

Rows per target = serialized item row count / target count when divisible.

**Evidence** [stock_entry.js L767–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L767-L799) `<module>`

---

<a id="e-stk-entry-314"></a>

### E-STK-ENTRY-314 · Basic rate request

`calculation` · trigger `client` · applies to Stock Entry · confidence high

Recompute stock quantity without rounding. For manual rates or a nonzero Material Receipt rate recompute amount only. Otherwise when item or serial exists request incoming valuation for item, posting fields, source or target, direct tracking, company, voucher type and child name with zero permitted. Use negative stock quantity for source, positive otherwise and negative absolute quantity for a batched receipt. Ignore responses after item or effective warehouse changes. Cache returned rate, set missing rate to zero and refresh amounts.

**Conditions**

- The client requests a row rate.

**Formula**

Stock quantity = numeric quantity × numeric conversion factor.

**Evidence** [stock_entry.js L860–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L860-L909) `<module>`

---

<a id="e-stk-entry-315"></a>

### E-STK-ENTRY-315 · Protect entered receipt rates

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

Either warehouse change queries [E-STK-ENTRY-249](/kb/rules/e-stk-entry-3/#e-stk-entry-249) only without a row bill, using source before target, signed stock demand, bundle, posting fields, company, detail as voucher name and zero permission. Selecting source clears zero permission. Discard stale item or warehouse responses. Successful responses set actual balance and rate defaulting to zero except Material Receipt retains a nonzero rate differing from the cached fetched rate. A user change away from that cache resets it to zero and recalculates amount.

**Conditions**

- The warehouse or basic rate changes on a detail.

**Evidence** [stock_entry.js L911–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L911-L958) `<module>`; [stock_entry.js L1250–1271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1250-L1271) `<module>`; [stock_entry.js L1389–1391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1389-L1391) `<module>`

---

<a id="e-stk-entry-316"></a>

### E-STK-ENTRY-316 · Append from bill dialog

`integration` · trigger `client` · applies to Stock Entry · confidence high

Offer the dialog on drafts without inward order for Material Issue, Material Receipt, Material Transfer or Send to Subcontractor. Require active submitted bill and quantity default one, with explosion initially on. Omit destination for issue and source for receipt. Fetch by company, remove an empty first row and append results with identity, group, selected warehouses, both `uom` and `stock_uom` set to the stock unit, `conversion_factor` taken from the returned row (one when empty), quantity, expense and project. Request each row rate and refresh.

**Conditions**

- The user submits the bill dialog with required fields.

**Refused when**

- Block an absent company and require it.
- A falsy response is refused as a bill without stock materials.

**Evidence** [stock_entry.js L960–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L960-L1061) `<module>`

---

<a id="e-stk-entry-317"></a>

### E-STK-ENTRY-317 · Browser totals

`calculation` · trigger `client` · applies to Stock Entry · confidence high

After basic amount calculation recompute total charges. On Stock Entry only repeat that total for base amount changes, addition including duplication, removal and bulk deletion. Charge amount changes trigger base calculation and account changes trigger currency refresh.

**Conditions**

- A basic amount or landed charge edit occurs.

**Formula**

Basic amount = stock quantity × basic rate rounded at row basic amount precision. Total additional costs = sum of numeric base amounts or zero for empty table, rounded at header total precision.

**Evidence** [stock_entry.js L1063–1082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1063-L1082) `<module>`; [stock_entry.js L1413–1435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1413-L1435) `<module>`

---

<a id="e-stk-entry-318"></a>

### E-STK-ENTRY-318 · Transit and warehouse defaults

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

Enabling transit on Material Transfer clears header target and every populated row target. With transit enabled, source present and target absent, prefer source warehouse default transit then company default. Source changes retry transit selection. For either populated header warehouse overwrite that side on every row, while clearing a header alone does not propagate. Enabling putaway invokes allocation for current purpose. The client part of putaway allocation is described in [E-STK-ENTRY-438](/kb/rules/e-stk-entry-4/#e-stk-entry-438).

**Conditions**

- The appropriate header field changes.

**Settings**

- Warehouse and Company `default_in_transit_warehouse` are consulted in that order.

**Evidence** [stock_entry.js L1092–1130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1092-L1130) `<module>`; [stock_entry.js L1836–1848](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1836-L1848) `<module>`; [transaction.js L3453–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3453-L3460) `<module>`

---

<a id="e-stk-entry-319"></a>

### E-STK-ENTRY-319 · Mutually exclusive supplier orders

`integration` · trigger `client` · applies to Stock Entry · confidence high

On selecting a populated purchase order clear the subcontract order, and conversely clear purchase order on selecting a populated subcontract order. Invoke [E-STK-ENTRY-252](/kb/rules/e-stk-entry-3/#e-stk-entry-252) for the selected name against the current form with editing frozen. Clearing a link alone does not remap.

**Evidence** [stock_entry.js L1132–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1132-L1154) `<module>`

---

<a id="e-stk-entry-320"></a>

### E-STK-ENTRY-320 · Browser loss arithmetic

`calculation` · trigger `client` · applies to Stock Entry · confidence high

On a truthy loss quantity compute the percentage, and on a truthy percentage compute the quantity. Both use loss quantity precision, including the percentage result. Clearing or entering zero does not resynchronize the counterpart here.

**Conditions**

- The changed loss field is truthy.

**Porting notes**

- The percentage calculation lacks a zero divisor check.

**Formula**

Percentage = loss quantity / completed quantity × 100. Quantity = completion × percentage / 100.

**Evidence** [stock_entry.js L1156–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1156-L1174) `<module>`

---

<a id="e-stk-entry-321"></a>

### E-STK-ENTRY-321 · Secondary selector interaction

`defaulting` · trigger `client` · applies to Stock Entry Detail · confidence high

Ignore bill-linked changes. Clearing a secondary type with an existing valuation mode clears mode and manual flag. Setting a type without mode selects Valuation Rate. Mode changes for typed unlinked rows enable manual pricing only for Manual. Manual flag changes toggle the grid basic rate property for the entire column.

**Conditions**

- The corresponding secondary selector or manual flag changes.

**Evidence** [stock_entry.js L1187–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1187-L1217) `<module>`

---

<a id="e-stk-entry-322"></a>

### E-STK-ENTRY-322 · Browser quantity edits

`calculation` · trigger `client` · applies to Stock Entry Detail · confidence high

On source quantity or factor edits run [E-STK-ENTRY-314](/kb/rules/e-stk-entry-3/#e-stk-entry-314). For nonsource quantity changes multiply by factor and refresh amounts only. On stock quantity edit derive a new factor and refresh rate only on strict factor change. When unit and item are supplied, a unit edit applies the returned [E-STK-ENTRY-247](/kb/rules/e-stk-entry-3/#e-stk-entry-247) values.

**Conditions**

- The user edits quantity, conversion factor, converted quantity or unit.

**Formula**

Factor = stock quantity / entered quantity when both numeric values are nonzero, otherwise one.

**Evidence** [stock_entry.js L1219–1248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1219-L1248) `<module>`; [stock_entry.js L1273–1291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1273-L1291) `<module>`

---

<a id="e-stk-entry-323"></a>

### E-STK-ENTRY-323 · Item selection response

`defaulting` · trigger `client` · applies to Stock Entry Detail · confidence high

On code change clear image and rate and recalculate amount even if the new code is empty. For a populated code request details with source or target, stock and entered quantities, direct tracking, bill, account, center, company, voucher type and row name permitting zero valuation. Cache the fetched rate and apply only truthy returned fields. Assign barcode directly to avoid quantity triggers. For tracked items open selection unless hidden and set the dialog flag, otherwise clear that flag.

**Conditions**

- The item code changes.

**Porting notes**

- Unlike warehouse refresh this response has no stale item check.

**Evidence** [stock_entry.js L1293–1355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1293-L1355) `<module>`

---

<a id="e-stk-entry-324"></a>

### E-STK-ENTRY-324 · Copy accounting blanks

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

On header or row cost center or row expense account changes propagate a populated changed value to rows missing that field and refresh the table. Existing row values survive this propagation. Clearing a value does not clear other rows.

**Evidence** [stock_entry.js L823–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L823-L825) `<module>`; [stock_entry.js L1357–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1357-L1363) `<module>`; [utils.js L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L298-L307) `<module>`

---

<a id="e-stk-entry-325"></a>

### E-STK-ENTRY-325 · Batch and sample edits

`defaulting` · trigger `client` · applies to Stock Entry Detail · confidence high

A populated direct batch switches to direct mode and clears the bundle. Every batch edit requests a rate and sample validation, and sample edits also request validation. Only Material Receipt rows with truthy sample and stock quantity call [E-STK-ENTRY-250](/kb/rules/e-stk-entry-3/#e-stk-entry-250) with batch, item, sample, stock quantity and company and apply the response. The bundle button opens tracking selection.

**Conditions**

- The corresponding detail field changes.

**Evidence** [stock_entry.js L1365–1386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1365-L1386) `<module>`; [stock_entry.js L1393–1411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1393-L1411) `<module>`

---

<a id="e-stk-entry-326"></a>

### E-STK-ENTRY-326 · Warehouse dropdowns

`permission` · trigger `client` · applies to Stock Entry · confidence high

Filter header and detail targets by company and nongroup status, requiring Transit for Material Transfer adding to transit. When company exists fetch its retention warehouse, discard a response for a changed company and exclude that warehouse from both standard source lookups when configured. The standard source lookup offers only non-group warehouses whose company is the voucher company or is blank.

**Conditions**

- The form initializes warehouse filters or changes company.

**Settings**

- Company `sample_retention_warehouse` excludes that location from source selection.

**Evidence** [stock_entry.js L1437–1479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1437-L1479) `<module>`; [queries.js L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/queries.js#L180-L187) `<module>`

---

<a id="e-stk-entry-327"></a>

### E-STK-ENTRY-327 · Item and order selectors

`permission` · trigger `client` · applies to Stock Entry · confidence high

Use the target for Material Receipt barcode scans and source otherwise, clearing the dialog flag at scan start. Initialize posting time controls. Restrict bills to active submitted, items to stock items in company, purchase orders to submitted legacy flows in company and subcontract orders to submitted company records excluding Completed and Closed. Filter units by populated item and expense accounts by company and nongroup only for perpetual inventory.

**Evidence** [stock_entry.js L1481–1550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1481-L1550) `<module>`; [stock_entry.js L1651–1654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1651-L1654) `<module>`

---

<a id="e-stk-entry-328"></a>

### E-STK-ENTRY-328 · Inward type selection

`permission` · trigger `client` · applies to Stock Entry · confidence high

At setup restrict type choices to Receive from Customer, Return Raw Material to Customer, Subcontracting Delivery and Subcontracting Return when an inward order exists. Without one exclude all four purposes from choices.

**Conditions**

- The inward link at setup determines which filter operator is retained.

**Evidence** [stock_entry.js L1562–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1562-L1577) `<module>`

---

<a id="e-stk-entry-329"></a>

### E-STK-ENTRY-329 · Company refresh and amendment

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

After rendering a local entry with company invoke company defaults unless amended. Enable multiple item and quantity entry. On populated company changes apply its default letterhead if present, refresh account visibility, source restrictions and dimensions. Unless loaded after mapping and only with Company read access, fetch company cost center and overwrite that field on every existing row on success. Refresh offers stock ledger and both preview integrations, and the general ledger action for submitted perpetual entries.

**Conditions**

- Company initialization skips amendments and center replacement skips mapped or unreadable companies.

**Evidence** [stock_entry.js L1580–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1580-L1604) `<module>`; [stock_entry.js L1671–1707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1671-L1707) `<module>`

---

<a id="e-stk-entry-330"></a>

### E-STK-ENTRY-330 · Added rows and serial count

`defaulting` · trigger `client` · applies to Stock Entry Detail · confidence high

On row addition copy first-row expense and center unless both already exist. Apply populated warehouse defaults only when item name is absent. Enable direct mode on added rows for a truthy integer user default, and on new-document refresh for unbundled rows when the default equals 1. Populated serial input switches to direct mode and clears bundle. Replace commas with newlines, default missing factor to one and count nonempty lines without trimming or deduplication.

**Conditions**

- A row is added, a new document refreshed or populated serial text entered.

**Settings**

- User default `use_serial_batch_fields` enables direct mode.

**Formula**

Entered quantity = nonempty serial line count / conversion factor.

**Evidence** [stock_entry.js L1606–1649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1606-L1649) `<module>`; [stock_entry.js L1818–1834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1818-L1834) `<module>`

---

<a id="e-stk-entry-331"></a>

### E-STK-ENTRY-331 · Clear cached references

`state` · trigger `client` · applies to Stock Entry · confidence high

After submit or cancel evict a linked work order for Manufacture, manufacturing transfer or manufacturing consumption. Evict any linked pick list. Submission also installs an after-submit route hook to reload the document and display updated bundles.

**Conditions**

- Submission or cancellation has completed.

**Evidence** [stock_entry.js L1656–1669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1656-L1669) `<module>`; [stock_entry.js L1709–1725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1709-L1725) `<module>`

---

<a id="e-stk-entry-332"></a>

### E-STK-ENTRY-332 · Production selection sequence

`defaulting` · trigger `client` · applies to Stock Entry · confidence high

Lock bill whenever an order exists. On populated work order change without a card fetch [E-STK-ENTRY-237](/kb/rules/e-stk-entry-2/#e-stk-entry-237) with company and purpose and set bill mode, number, completion and multilevel flag. Default absent destination to work in progress for manufacturing transfer or finished warehouse for Manufacture and absent source to work in progress for Manufacture or consumption. Request rows afterward. Completion changes independently request rows only without a card or pick list. Actual requests require order, bill or a disassembly source, refresh items on success and refresh bill cache and dimensions for linked bills.

**Conditions**

- The order, completion or generation control triggers this path.

**Porting notes**

- Writing the completed quantity from the work order details goes through the form's value setter, which may also fire the completion handler; an implementer should make sure generated rows are not requested twice concurrently.

**Evidence** [stock_entry.js L1727–1802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1727-L1802) `<module>`

---

<a id="e-stk-entry-333"></a>

### E-STK-ENTRY-333 · India excise shortcut

`integration` · trigger `client` · applies to Stock Entry · India-specific · confidence high

When this helper is invoked and the boot country equals India, offer creation of a local Journal Entry with voucher type Excise Entry and navigate to it. Other countries receive no action. This helper does not submit or post anything.

**Conditions**

- The helper must be invoked and system country must be India.

**Porting notes**

- No invocation was found in the package form or list scripts.

**Evidence** [stock_entry.js L1804–1816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1804-L1816) `<module>`

---

<a id="e-stk-entry-334"></a>

### E-STK-ENTRY-334 · Party cleanup

`state` · trigger `client` · applies to Stock Entry · confidence high

On related-field refresh for Send to Subcontractor or Material Transfer return clear customer, customer name and address, delivery and sales invoice links. For Receive from Customer clear supplier, supplier name and address and purchase receipt. Otherwise clear both groups and displayed address. Opening a row in the grid calls a serial and batch setup helper that is deprecated and does nothing.

**Conditions**

- Purpose or form refresh determines the party group to retain.

**Evidence** [stock_entry.js L1850–1852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1850-L1852) `<module>`; [stock_entry.js L1869–1893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1869-L1893) `<module>`; [stock_controller.js L6–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/stock_controller.js#L6-L8) `<module>`; [utils.js L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L148-L150) `<module>`

---

<a id="e-stk-entry-335"></a>

### E-STK-ENTRY-335 · Bundle selector response

`calculation` · trigger `client` · applies to Stock Entry Detail · confidence high

Read current Item tracking flags. For a tracked item copy flags and set direction outward with source, inward otherwise. A successful selector response sets bundle name, disables direct mode, copies average rate and derives entered quantity from absolute bundle quantity. A missing response leaves the selection unchanged.

**Conditions**

- The selector is requested and tracking is supported.

**Formula**

Entered quantity = absolute bundle total / factor rounded at factor precision after defaulting to one.

**Evidence** [stock_entry.js L1912–1935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1912-L1935) `<module>`

---

<a id="e-stk-entry-336"></a>

### E-STK-ENTRY-336 · Bill cache and dimensions

`state` · trigger `client` · applies to Stock Entry · confidence high

At setup and refresh avoid loading an absent bill or one matching the cached name. Otherwise asynchronously store bill name and rows keyed by item code, replacing earlier duplicates. Skip the accompanying dimension update for an undefined bill or matching cached name. Empty but defined values can still trigger dimensions.

**Conditions**

- Setup, refresh or generated item callbacks request bill attachment.

**Porting notes**

- The shared bill cache has no stale response guard.
- In the stock entry client script the cached bill rows are written but not read back; no other reader was found in the package scripts.

**Evidence** [stock_entry.js L134–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L134-L143) `<module>`; [stock_entry.js L558–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L558-L563) `<module>`; [stock_entry.js L1937–1956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1937-L1956) `<module>`

---

<a id="e-stk-entry-337"></a>

### E-STK-ENTRY-337 · Posting instant enforcement

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

With an existing posting date enable explicit time during import or restoration. Otherwise when explicit posting is off replace both fields from one current instant with microseconds. With editing enabled parse a supplied time, leaving an empty time alone.

**Conditions**

- Validation reaches the posting time step.

**Refused when**

- Refuse a time that raises a value parsing error and report invalid time.

**Evidence** [stock_entry.py L376–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L376-L376) `StockEntry.validate`; [transaction_base.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L37-L50) `TransactionBase.validate_posting_time`

**Tests cited** `TestStockEntry.test_submit_locks_bins_before_validate`

---

<a id="e-stk-entry-338"></a>

### E-STK-ENTRY-338 · Prevent ledger bundle reuse

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Gather populated regular and rejected bundle links from all details. Query at most one submitted stock ledger row with a nonnull matching link without a cancellation flag or same-voucher exclusion. No links means no lookup.

**Conditions**

- A populated bundle occurs on a row.

**Refused when**

- Reject a matching ledger record and identify its voucher and bundle.

**Evidence** [stock_entry.py L375–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L375-L375) `StockEntry.validate`; [stock_controller.py L269–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L269-L300) `StockController.validate_duplicate_serial_and_batch_bundle`

**Tests cited** `TestStockEntry.test_prevent_reuse_delivered_serial_no_in_repack`

---

<a id="e-stk-entry-339"></a>

### E-STK-ENTRY-339 · Enabled integer units

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Check all child entered units against entered quantity and stock units against converted quantity separately. Query distinct populated units disabled by enabled equal to zero. Cache integer-required units by sorted distinct set. For each such child ignore falsy quantities, round at corresponding child field precision and compare with integer conversion.

**Conditions**

- A unit occurs on a child. Fraction checking requires its whole-number flag.

**Refused when**

- Reject any disabled units and list them.
- Reject a rounded quantity differing from its integer conversion and identify row, value and restrictive unit.

**Evidence** [stock_entry.py L426–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L426-L427) `StockEntry.validate`; [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

**Tests cited** `TestStockEntry.test_material_transfer_for_manufacture_qty_precision`

---

<a id="e-stk-entry-340"></a>

### E-STK-ENTRY-340 · Clean direct serials

`defaulting` · trigger `validate` · applies to Stock Entry · confidence high

For populated serial fields on items and packed rows turn commas into line breaks, trim each name, discard blank names and store one per line in input order. An already parsed list passes through parsing unchanged. There is no deduplication here.

**Conditions**

- Direct serial text exists.

**Evidence** [stock_entry.py L434–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L434-L434) `StockEntry.validate`; [stock_controller.py L494–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L494-L505) `StockController.clean_serial_nos`; [serial_no.py L163–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L163-L167) `get_serial_nos`; [serial_no.py L181–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_no/serial_no.py#L181-L186) `clean_serial_no_string`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-341"></a>

### E-STK-ENTRY-341 · Shared batch safeguards

`validation` · trigger `validate` · applies to Stock Entry · confidence high

For direct serial and batch selections fetch Serial No records by parsed names and check stocked serial membership. Unless consolidated, check positive quantity direct batches with posting date before cancelled status and also outward bundle batches on nonreturns with posting date and positive row quantities outside cancellation. Material Issue and Material Transfer suppress expiry checks only. Other purposes compare strictly against posting date.

**Conditions**

- Serial membership requires both direct fields. Batch checks require the status, date, quantity and tracking conditions above.

**Refused when**

- Reject a serial currently in a warehouse but belonging to another batch and identify the row.
- Reject disabled batches and identify row and batch.
- When expiry checking applies reject a date earlier than posting and identify row and batch.

**Evidence** [stock_entry.py L441–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L441-L441) `StockEntry.validate`; [stock_controller.py L405–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L405-L445) `StockController.validate_serialized_batch`; [stock_controller.py L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L447-L454) `StockController.is_batch_check_needed`; [stock_controller.py L456–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L456-L468) `StockController.validate_batch_is_usable`; [stock_controller.py L470–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L470-L492) `StockController.validate_outward_bundle_batches`; [stock_controller.py L3752–3770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3752-L3770) `get_unusable_outward_bundle_batches`

**Tests cited** `TestStockEntry.test_batch_expiry`, `TestStockEntry.test_negative_batch`

---

<a id="e-stk-entry-342"></a>

### E-STK-ENTRY-342 · Net warehouse capacity

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Whenever any enabled putaway rule exists, independent of automatic allocation, sum [E-STK-ENTRY-133](/kb/rules/e-stk-entry-2/#e-stk-entry-133) movements by populated warehouse and item. Keep only net receipts rounding positive at stock capacity precision. For each matching enabled rule compare against free capacity rounded at that precision.

**Conditions**

- A matching enabled rule exists for a positive rounded receipt.

**Refused when**

- Reject receipt above free capacity and report the overage.

**Formula**

Free capacity = maximum of zero and stock capacity less current-date stock balance.

**Evidence** [stock_entry.py L443–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L443-L443) `StockEntry.validate`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`; [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`; [putaway_rule.py L554–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L554-L565) `get_enabled_putaway_rules`

---

<a id="e-stk-entry-343"></a>

### E-STK-ENTRY-343 · Mandatory inventory dimensions

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Before cancelled status check nonservice rows. Cache dimensions applying to the child type or all types with required flag or nonblank backend condition. For Stock Entry Detail require a mandatory source dimension when source exists or apply its backend condition for conditional dimensions. Require the corresponding to_ field when a target exists and any applicable backend condition passes. Evaluate conditions with row and parent, skipping absent metadata fields and populated values.

**Conditions**

- Document status is below 2 and the applicable dimension is mandatory or conditionally mandatory.

**Refused when**

- Reject a missing applicable field and identify row, field and dimension.

**Evidence** [stock_entry.py L448–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L448-L448) `StockEntry.validate`; [stock_controller.py L1706–1716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1706-L1716) `StockController.validate_inventory_dimension_mandatory`; [stock_controller.py L1718–1729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1718-L1729) `StockController.validate_mandatory_dimensions_in_table`; [stock_controller.py L1735–1749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1735-L1749) `StockController.validate_mandatory_dimension_row`; [inventory_dimension.py L433–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L433-L446) `<module>`; [inventory_dimension.py L449–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L449-L458) `get_mandatory_inventory_dimensions`; [inventory_dimension.py L461–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/inventory_dimension/inventory_dimension.py#L461-L475) `get_mandatory_dimension_fields`

---

<a id="e-stk-entry-344"></a>

### E-STK-ENTRY-344 · Reconcile changed header warehouses

`state` · trigger `validate` · applies to Stock Entry · confidence high

Outside Manufacture process source and target independently. For a changed populated header with saved predecessor, copy to matching saved detail names only when none of those rows changed that warehouse in the same edit. Recheck write permission after copying. Then clear the header if current rows contain more than one distinct value including blanks, even if the copy was skipped.

**Conditions**

- Purpose differs from Manufacture. Copying requires a prior document, changed populated default and unchanged saved child values.

**Refused when**

- Deny the propagated update if the resulting document fails write permission.

**Evidence** [stock_entry.py L450–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L450-L454) `StockEntry.validate`; [transaction_base.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L254-L276) `TransactionBase.reset_default_field_value`; [transaction_base.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L278-L300) `TransactionBase.copy_changed_default_field`

---

<a id="e-stk-entry-345"></a>

### E-STK-ENTRY-345 · Synchronize bundle ownership

`state` · trigger `on_update` · applies to Stock Entry · confidence high

For each referenced bundle clear cancellation and correct voucher type, parent name, detail and posting instant when both posting fields exist. Persist these changes to bundle and children without modifying child timestamps. Recalculate total quantity, refresh inward draft pricing and reset quantity for draft bundles on new returns. Recalculate quantity and amount then compare absolute total and stock quantity rounded at `transfer_qty` precision.

**Conditions**

- Entry update has a populated bundle link.

**Refused when**

- Reject reassignment from another named draft voucher and identify the existing owner.
- Reject absolute magnitude difference strictly above 0.01 and identify bundle, item and quantities.

**Evidence** [stock_entry.py L898–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L898-L900) `StockEntry.on_update`; [stock_controller.py L1401–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1401-L1416) `StockController.set_serial_and_batch_bundle`; [serial_and_batch_bundle.py L1120–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1120-L1170) `SerialandBatchBundle.set_serial_and_batch_values`; [serial_and_batch_bundle.py L1172–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1172-L1192) `SerialandBatchBundle.validate_not_linked_to_another_draft`; [serial_and_batch_bundle.py L1432–1440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1432-L1440) `SerialandBatchBundle.get_row_qty`; [serial_and_batch_bundle.py L1442–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1442-L1461) `SerialandBatchBundle.validate_quantity`; [serial_and_batch_bundle.py L1586–1597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1586-L1597) `SerialandBatchBundle.get_qty_field`

**Tests cited** `TestStockEntry.test_serial_no_qty_less`, `TestStockEntry.test_serial_batch_bundle_type_of_transaction`

---

<a id="e-stk-entry-346"></a>

### E-STK-ENTRY-346 · Future batch balances

`validation` · trigger `on_submit` · applies to Stock Entry · confidence high

After stock posting fetch all submitted uncancelled outward batch bundles for this voucher. Starting from pre-posting batch balances combine bundle and ledger movements ordered by posting instant then creation and accumulate quantities by batch. Check running balances from the posting instant onward and final balances for all selected batches at tracking quantity precision, missing final balances defaulting to zero.

**Conditions**

- Submitted outward batch tracking exists.

**Refused when**

- Reject a running balance rounding negative at or after the boundary and identify batch and instant.
- Reject a negative rounded final balance and identify its batch.

**Evidence** [stock_entry.py L824–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L824-L824) `StockEntry.on_submit`; [stock_controller.py L989–1004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L989-L1004) `StockController.validate_future_batch_quantity`; [serial_and_batch_bundle.py L2161–2171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2161-L2171) `SerialandBatchBundle.validate_future_batch_quantity`; [serial_and_batch_bundle.py L2241–2263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2241-L2263) `SerialandBatchBundle.get_batchwise_available_qty`

**Tests cited** `TestStockEntry.test_future_negative_sle_batch`

---

<a id="e-stk-entry-347"></a>

### E-STK-ENTRY-347 · Request valuation reposting

`automation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For cancellation stop if the voucher has no stock ledger history and otherwise force reposting. For ordinary submission request work if forced, a future ledger check for update succeeds or uncancelled negative voucher movements repeat an item and warehouse and any consuming queue differs from empty array text. Request skipping unchanged entries. Use item-specific work when configured, falling back to accounting-only work for a forced submitted voucher yielding no item jobs. Otherwise create a voucher valuation request with posting instant, company, voucher identity and landed-cost flag.

**Conditions**

- Force and landed-cost arguments default false. A repost condition must hold.

**Settings**

- Stock Reposting Settings `item_based_reposting` selects per-item requests.
- Stock Reposting Settings `item_based_reposting` defaults to on.

**Evidence** [stock_entry.py L836–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L836-L836) `StockEntry.on_submit`; [stock_entry.py L880–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L880-L880) `StockEntry.on_cancel`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3076–3102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3076-L3102) `repost_required_for_queue`; [stock_reposting_settings.json L62–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L62-L68) `<module>`

**Tests cited** `TestStockEntry.test_reposting_for_depedent_warehouse`, `TestStockEntry.test_half_cent_transfer_moves_no_value_after_target_warehouse_repost`, `TestStockEntry.test_repost_restores_flattened_transfer_batch_rates`

---

<a id="e-stk-entry-348"></a>

### E-STK-ENTRY-348 · Project cost and margin

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

Lock each distinct nonblank project from header and details. Combine negative stock value differences for readable uncancelled project ledger rows from Stock Entry, Delivery Note and Sales Invoice excluding Material Receipt, with detail additional and landed costs for submitted nonreceipt stock entries linked to that project. Persist material cost, gross margin and percentage without changing modification timestamp.

**Conditions**

- A project is present on header or row.

**Porting notes**

- The project set has no explicit lock order.

**Formula**

Margin = billed amount − costing − purchases − consumed material cost. Percentage = margin / billed amount × 100 or zero without billing.

**Evidence** [stock_entry.py L837–837](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L837-L837) `StockEntry.on_submit`; [stock_entry.py L881–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L881-L881) `StockEntry.on_cancel`; [stock_controller.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2467-L2471) `StockController.update_project_consumed_material_cost`; [project.py L1063–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L1063-L1067) `update_consumed_material_cost`; [project.py L213–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L213-L214) `Project.set_consumed_material_cost`; [project.py L393–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L393-L404) `Project.calculate_gross_margin`; [project.py L406–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/project.py#L406-L415) `Project.db_set_cost`; [queries.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L12-L12) `<module>`; [queries.py L59–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L59-L61) `ProjectCostQueries.material_cost`; [queries.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L154-L157) `ProjectCostQueries.stock_value_consumed`; [queries.py L159–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L159-L174) `ProjectCostQueries.stock_consumption_entries`; [queries.py L176–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/queries.py#L176-L190) `ProjectCostQueries.stock_entry_capitalised_cost`

---

<a id="e-stk-entry-349"></a>

### E-STK-ENTRY-349 · External request event

`integration` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

The application calls the Material Request handler on Stock Entry submission and cancellation. Group directly linked detail references by request and load each request. Refresh completed quantities then requested quantities. For distinct selected item and populated warehouse pairs with stock items refresh bin indented quantity. No linked requests means no action.

**Conditions**

- A detail has `material_request` populated.

**Refused when**

- Reject a linked request in Stopped or Cancelled state and identify it.

**Evidence** [stock_entry.py L813–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L816) `StockEntry.on_submit`; [stock_entry.py L852–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L852-L856) `StockEntry.on_cancel`; [hooks.py L447–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L447-L450) `<module>`; [material_request.py L707–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L707-L726) `update_completed_and_requested_qty`; [material_request.py L590–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L590-L621) `MaterialRequest.update_requested_qty`

---

<a id="e-stk-entry-350"></a>

### E-STK-ENTRY-350 · Request completion by source

`calculation` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

For [E-STK-ENTRY-349](/kb/rules/e-stk-entry-3/#e-stk-entry-349) skip completion on Purchase requests. For Material Issue, Material Transfer and Customer Provided sum converted quantities of submitted details by matching request and selected child. For Manufacture aggregate submitted order quantities instead, using produced quantity for underproduced Closed orders and applying order validation. Persist selected ordered quantities then refresh percentage and work order requested quantities.

**Conditions**

- A nonpurchase request is being refreshed. The transfer ceiling checks truthy ordered amounts at child ordered precision.

**Settings**

- Stock Settings `mr_qty_allowance` increases request limits when truthy.
- Stock Settings `mr_qty_allowance` has no explicit metadata default.

**Refused when**

- When allowance applies reject rounded total above adjusted limit with request, item and threshold.
- Without allowance reject rounded total above requested stock and report the requested amount.

**Formula**

Allowed = round(requested stock quantity + requested stock quantity × (allowance / 100), ordered quantity precision).

**Evidence** [stock_entry.py L813–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L816) `StockEntry.on_submit`; [stock_entry.py L852–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L852-L856) `StockEntry.on_cancel`; [hooks.py L447–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L447-L450) `<module>`; [material_request.py L468–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L468-L500) `MaterialRequest.get_mr_items_ordered_qty`; [material_request.py L502–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L502-L546) `MaterialRequest.update_completed_qty`; [stock_settings.json L275–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L275-L281) `<module>`

---

<a id="e-stk-entry-351"></a>

### E-STK-ENTRY-351 · Lock existing bins

`state` · trigger `called-by:run_before_save_methods` · applies to Stock Entry · confidence high

Before the normal save callbacks for submit and cancel, pair each populated raw or ordinary item code with every populated header warehouse and that row’s warehouse fields. Use distinct pairs from the item, packed, supplied and stock tables where present. Look up existing Bin names for the sorted pairs and acquire update locks ordered by bin name. No pairs or no existing bins means no lock.

**Conditions**

- The action is submit or cancel and the document has no `update_stock` field or it is truthy.

**Settings**

- On MariaDB the site `bin_lock_wait_timeout` as an integer or 600 applies only to this lock statement. Other engines receive no override.

**Evidence** [stock_entry.py L367–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L367-L367) `StockEntry.validate`; [stock_entry.py L813–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L813) `StockEntry.on_submit`; [stock_entry.py L852–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L852-L852) `StockEntry.on_cancel`; [stock_controller.py L115–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L115-L132) `<module>`; [stock_controller.py L2404–2410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2404-L2410) `StockController.run_before_save_methods`; [stock_controller.py L2412–2417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2412-L2417) `StockController.has_stock_update`; [stock_controller.py L2419–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2419-L2430) `StockController.get_item_warehouses`; [utils.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L23-L23) `<module>`; [utils.py L331–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L331-L348) `lock_bins`; [utils.py L351–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L351-L356) `get_bin_lock_wait_clause`

**Tests cited** `TestStockEntry.test_submit_locks_bins_before_validate`

---

<a id="e-stk-entry-352"></a>

### E-STK-ENTRY-352 · Accounting dimension ownership

`validation` · trigger `validate` · applies to Stock Entry · confidence high

Start with Project and Cost Center. Add document types from Accounting Dimension joined to field definitions whose parent is that type and whose field is company. Check the header then all children by normalized dimension field name. Skip missing dimension values and dimensions without an owning company.

**Conditions**

- A populated accounting dimension has a cached company.

**Refused when**

- Refuse a company differing from the header and identify the dimension type, value and expected company.

**Evidence** [stock_entry.py L399–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L399-L399) `StockEntry.validate`; [accounts_controller.py L658–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L658-L673) `AccountsController.validate_company_in_accounting_dimension`; [accounts_controller.py L675–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L675-L689) `AccountsController.validate_company`

---

<a id="e-stk-entry-353"></a>

### E-STK-ENTRY-353 · Compare direct tracking with an existing bundle

`validation` · trigger `on_submit` · applies to Stock Entry · confidence high

For tracked items with direct serials and an existing bundle read and sort every bundle child serial as text. Check count and membership against the parsed direct list. Only without direct serials compare the sorted distinct bundle batch values to the single direct batch. Without an existing bundle skip the comparison.

**Conditions**

- The call is outside `update_after_submit` and outside tests using the serial and batch fields flag. Comparison requires populated direct tracking and a bundle outside landed cost processing.

**Refused when**

- Refuse unequal serial counts, any bundle serial missing from the direct list or a different batch list and ask for removal of conflicting direct fields.

**Evidence** [stock_entry.py L813–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L816) `StockEntry.on_submit`; [stock_controller.py L507–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L507-L550) `StockController.make_bundle_using_old_serial_batch_fields`; [stock_controller.py L659–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L659-L665) `StockController.auto_picks_outward_serial_batch`; [stock_controller.py L948–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L948-L987) `StockController.validate_serial_nos_and_batches_with_bundle`

---

<a id="e-stk-entry-354"></a>

### E-STK-ENTRY-354 · Persist direct tracking before posting

`state` · trigger `on_submit` · applies to Stock Entry · confidence high

For Stock Entry the inherited automatic pick branch is inactive. Skip rows without direct tracking. Turn on direct mode if needed. Without a regular or rejected bundle, create an unsubmitted tracking bundle carrying voucher and detail identity, company, posting instant, item, converted quantity, parsed serials and a single batch for the entire converted quantity when supplied. Use Outward and the source if present, otherwise Inward and the destination. Set the bundle name in memory and storage.

**Conditions**

- [E-STK-ENTRY-353](/kb/rules/e-stk-entry-3/#e-stk-entry-353) permits processing. The tracked row has item, direct tracking and a truthy quantity. The ordinary submission call uses the item table and no landed cost flag.

**Evidence** [stock_entry.py L813–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L813-L816) `StockEntry.on_submit`; [stock_controller.py L507–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L507-L541) `StockController.make_bundle_using_old_serial_batch_fields`; [stock_controller.py L543–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L543-L578) `StockController.make_bundle_using_old_serial_batch_fields`; [stock_controller.py L640–643](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L640-L643) `StockController.create_auto_picked_bundle`; [stock_controller.py L659–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L659-L665) `StockController.auto_picks_outward_serial_batch`; [stock_controller.py L875–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L875-L902) `StockController.update_bundle_details`; [stock_controller.py L922–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L922-L932) `StockController.update_bundle_details`; [stock_controller.py L934–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L934-L946) `StockController.create_serial_batch_bundle`; [serial_and_batch_bundle.py L2989–2992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L2989-L2992) `get_type_of_transaction`

**Tests cited** `TestStockEntry.test_use_serial_and_batch_fields`, `TestStockEntry.test_serial_batch_item_stock_entry`

---

<a id="e-stk-entry-355"></a>

### E-STK-ENTRY-355 · Regional cancellation extension

`integration` · trigger `before_cancel` · applies to Stock Entry · confidence high

Before the onward reservation check, the inherited cancellation callback invokes the regional electronic invoice extension. The base implementation performs no work.

**Conditions**

- The voucher enters cancellation.

**Porting notes**

- Installed regional overrides could supply additional checks.

**Evidence** [stock_entry.py L848–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L848-L850) `StockEntry.before_cancel`; [accounts_controller.py L513–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L513-L514) `AccountsController.before_cancel`; [accounts_controller.py L5556–5558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5556-L5558) `validate_einvoice_fields`

---

<a id="e-stk-entry-356"></a>

### E-STK-ENTRY-356 · Clear tracking links after reversal

`state` · trigger `on_cancel` · applies to Stock Entry · confidence high

For each present item, packed or supplied row clear any direct batch and regular bundle link. Mark each linked bundle and its children cancelled by database writes. On item rows do the same for a rejected bundle and clear its link. Clear any current bundle link on all processed rows. This routine does not clear direct serial text or delete batch records.

**Conditions**

- Cancellation reaches tracking cleanup and a corresponding value is populated.

**Evidence** [stock_entry.py L888–890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L888-L890) `StockEntry.on_cancel`; [stock_controller.py L1362–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1362-L1399) `StockController.delete_auto_created_batches`

**Tests cited** `TestStockEntry.test_serial_cancel`

---

<a id="e-stk-entry-357"></a>

### E-STK-ENTRY-357 · Read tracking history by voucher

`calculation` · trigger `called-by:get_stock_entry_data,_set_serial_batch_for_disassembly_from_stock_entry` · applies to Stock Entry · confidence high

Join submitted uncancelled inward and outward bundles for the requested voucher names to their children, ordering by bundle posting instant. Do not restrict voucher type here. Group by item, warehouse and voucher retaining the first result row. Append serials in order and replace that first row’s quantity with the accumulated serial count signed negative for the current outward result and positive otherwise. Independently sum signed quantities per batch.

**Conditions**

- The history lookup supplies voucher names. An empty list or no matches gives an empty map.

**Formula**

Batch balance = sum of signed tracking quantities for the group and batch.

**Evidence** [stock_entry.py L651–658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L651-L658) `StockEntry._set_serial_batch_for_disassembly_from_stock_entry`; [stock_entry.py L7148–7170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L7148-L7170) `get_stock_entry_data`; [serial_and_batch_bundle.py L4110–4142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4110-L4142) `get_voucher_wise_serial_batch_from_bundle`; [serial_and_batch_bundle.py L4239–4290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L4239-L4290) `get_ledgers_from_serial_batch_bundle`

**Tests cited** `TestStockEntry.test_disassembly_returns_each_consumed_batch_once`, `TestStockEntry.test_disassembly_after_material_transfer_returns_consumed_batches`

---

<a id="e-stk-entry-358"></a>

### E-STK-ENTRY-358 · Record job card output

`calculation` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.JobCard.make_stock_entry_for_semi_fg_item, client, called-by:JobCard.complete_job_card` · applies to Stock Entry · confidence high

The Job Card caller requests Manufacture of its finished good with its semi-finished bill, transfer switches, work order, company, work in progress and target warehouse and the order project. Subtract pending from planned quantity and round at card total completed precision before subtracting manufactured quantity and loss already consumed on submitted Manufacture entries for this card. Use remaining process loss clamped at zero.

**Conditions**

- The caller is recording semi-finished output on a submitted card.
- Reached from the job card form (save and submit, or save as draft), or from job card completion with `auto_submit`, which first submits the card and then builds the entry only when the card has a `finished_good`. The workstation screen reaches completion after a write permission check on the card.

**Refused when**

- Deny missing card write rights.
- Deny missing Stock Entry creation rights.
- Reject an unsubmitted card and request submission first.

**Edge cases**

- The difference after subtracting manufactured quantity and consumed loss is not clamped at zero or rounded again.

**Formula**

Builder completion = rounded planned less pending − manufactured − consumed loss. Builder loss = maximum of zero and card loss less consumed loss.

**Evidence** [stock_entry_type.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L83-L85) `ManufactureEntry.__init__`; [stock_entry_type.py L87–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L87-L106) `ManufactureEntry.make_stock_entry`; [job_card.py L2463–2490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2463-L2490) `JobCard.make_stock_entry_for_semi_fg_item`; [job_card.py L1801–1803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1801-L1803) `JobCard.get_qty_to_produce`; [job_card.py L2454–2461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2454-L2461) `JobCard.get_consumed_process_loss`; [job_card.py L2657–2663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2657-L2663) `validate_job_card_submitted_for_manufacture`; [workstation.py L547–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L547-L567) `update_job_card`; [job_card.js L152–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L152-L156) `<module>`; [job_card.py L2289–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2289-L2298) `JobCard.complete_job_card`; [job_card.py L2381–2386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2381-L2386) `JobCard.validate_complete_job_card_qty`

**Tests cited** `TestStockEntryType.test_job_card_record_output_picks_transferred_serial_nos`, `TestStockEntryType.test_job_card_record_output_picks_transferred_batches`

---

<a id="e-stk-entry-359"></a>

### E-STK-ENTRY-359 · Save job card production

`state` · trigger `api:erpnext.manufacturing.doctype.job_card.job_card.JobCard.make_stock_entry_for_semi_fg_item, client, called-by:JobCard.complete_job_card` · applies to Stock Entry · confidence high

After building the voucher set the mandatory-field bypass, reload the work order and recalculate its operating cost before adding charges. Reload production context and append card secondary rows. Give secondary or valuation rows without a destination the card target. Submit only if `auto_submit` is enabled, otherwise save a draft. Notify with the voucher link and return the entry as a dictionary.

**Conditions**

- Card output generation succeeded. The automatic submission argument defaults false.
- When completion calls it, the completion’s `auto_submit` value is passed on, so the entry is submitted.

**Evidence** [stock_entry_type.py L95–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry_type/stock_entry_type.py#L95-L106) `ManufactureEntry.make_stock_entry`; [job_card.py L2490–2512](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2490-L2512) `JobCard.make_stock_entry_for_semi_fg_item`; [job_card.py L2463–2464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2463-L2464) `JobCard.make_stock_entry_for_semi_fg_item`; [job_card.py L2289–2298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2289-L2298) `JobCard.complete_job_card`; [job_card.py L2381–2386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2381-L2386) `JobCard.validate_complete_job_card_qty`

**Tests cited** `TestStockEntryType.test_job_card_record_output_picks_transferred_serial_nos`, `TestStockEntryType.test_job_card_record_output_picks_transferred_batches`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-stk-entry-360"></a>

### E-STK-ENTRY-360 · Additional order requirements

`state` · trigger `on_submit, on_cancel` · applies to Stock Entry · confidence high

On submission consider only Material Transfer for Manufacture with strict bill component validation disabled and no corrective job card. Group rows by original or actual code absent from the initial order requirements. Insert a submitted additional requirement per such row with its source, name, stock unit, converted requirement, basic rate, amount, description and detail reference. Reload the entry. On reversal delete requirements matching both effective code and reference without applying the insertion gates.

**Conditions**

- The order mutation path has a work order and truthy completion.

**Settings**

- Manufacturing Settings `validate_components_quantities_per_bom` prevents adding requirements.

**Edge cases**

- The added requirement is flagged as an additional item (`is_additional_item`).
- Return transfers are not excluded from this insertion.

**Evidence** [stock_entry.py L3871–3886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3871-L3886) `StockEntry.update_work_order`; [work_order.py L3292–3298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3292-L3298) `WorkOrder.remove_additional_items`; [work_order.py L3300–3341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L3300-L3341) `WorkOrder.add_additional_items`

---
