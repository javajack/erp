---
title: "E-STK-RCPT-DLV: rules 353 to 472"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 4 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-353"></a>

### E-STK-RCPT-DLV-353 · Accepted returns

`calculation` · trigger `called-by:get_invoiced_qty_based_on_po` · applies to Purchase Receipt · confidence high

For requested originals join submitted return items to original detail excluding rejected-warehouse returns. Group by original detail and factor. Divide summed absolute accepted quantities times return factors by original factor. Empty input yields empty mapping.

**Conditions**

- For requested originals join submitted return items to original detail excluding rejected-warehouse returns.

**Steps**

1. For requested originals join submitted return items to original detail excluding rejected-warehouse returns.
2. Group by original detail and factor.
3. Divide summed absolute accepted quantities times return factors by original factor.
4. Empty input yields empty mapping.

**Edge cases**

- Empty input yields empty mapping.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_invoiced_qty_based_on_po`, `get_item_wise_returned_qty`, `get_returned_qty_left_for_invoice_debit_notes`, `set_qty_and_amount_net_of_returns`.

**Formula**

returned = sum of absolute return qty × `conversion_factor` divided by original factor

**Evidence** [purchase_receipt.py L1831–1858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1831-L1858) `get_returned_qty_of_rows`

**Tests cited** `TestPurchaseReceipt.test_returned_qty_is_counted_in_the_receipt_row_uom`, `TestPurchaseReceipt.test_invoice_after_return_subtracts_only_accepted_returns`

---

<a id="e-stk-rcpt-dlv-354"></a>

### E-STK-RCPT-DLV-354 · Purchase invoice source

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Purchase Receipt · confidence high

Default omitted arguments to empty and parse strings. Load receipt, accepted returns and submitted invoice map. Add numeric quantities already on optional draft by populated `pr_detail`, parsing string targets.

**Steps**

1. Default omitted arguments to empty and parse strings.
2. Load receipt, accepted returns and submitted invoice map.
3. Add numeric quantities already on optional draft by populated `pr_detail`, parsing string targets.

**Refused when**

- Closed receipts cannot be invoiced.

**Edge cases**

- Default omitted arguments to empty and parse strings.

**Evidence** [purchase_receipt.py L1862–1879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1862-L1879) `make_purchase_invoice`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `get_qty_already_mapped`

**Tests cited** `TestPurchaseReceipt.test_closed_receipt_cannot_be_invoiced`

---

<a id="e-stk-rcpt-dlv-355"></a>

### E-STK-RCPT-DLV-355 · Purchase invoice defaults

`defaulting` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Purchase Receipt · confidence high

After checking for items set internal invoice links. Choose payment terms from supplier then supplier group then company. Run invoice load and defaults, optionally merge taxes then calculate taxes and totals and set payment schedule.

**Conditions**

- After checking for items set internal invoice links.

**Steps**

1. After checking for items set internal invoice links.
2. Choose payment terms from supplier then supplier group then company.
3. Run invoice load and defaults, optionally merge taxes then calculate taxes and totals and set payment schedule.

**Refused when**

- Empty target reports all items billed or returned.

**Evidence** [purchase_receipt.py L1881–1895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1881-L1895) `make_purchase_invoice.set_missing_values`; [party.py L927–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L927-L950) `get_payment_terms_template`

**Tests cited** `TestPurchaseReceipt.test_payment_terms_are_fetched_when_creating_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-356"></a>

### E-STK-RCPT-DLV-356 · Pending receipt quantity

`calculation` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Purchase Receipt · confidence high

Start with accepted or, when billing rejects, received quantity less invoiced. In rejected mode ignore returns. Otherwise if a nonzero return covers pending set pending to zero and subtract that zero from returns. For smaller returns reduce pending and clear returns. Save remaining return balance and old source name. Set target quantity, clear rejection and multiply by factor rounded at conversion precision to set stock quantity.

**Conditions**

- Start with accepted or, when billing rejects, received quantity less invoiced.
- In rejected mode ignore returns.
- Otherwise if a nonzero return covers pending set pending to zero and subtract that zero from returns.
- For smaller returns reduce pending and clear returns.

**Steps**

1. Start with accepted or, when billing rejects, received quantity less invoiced.
2. In rejected mode ignore returns.
3. Otherwise if a nonzero return covers pending set pending to zero and subtract that zero from returns.
4. For smaller returns reduce pending and clear returns.
5. Save remaining return balance and old source name.
6. Set target quantity, clear rejection and multiply by factor rounded at conversion precision to set stock quantity.

**Settings**

- Buying Settings `bill_for_rejected_quantity_in_purchase_invoice` switches basis. The schema defaults `bill_for_rejected_quantity_in_purchase_invoice` to enabled.

**Edge cases**

- Otherwise if a nonzero return covers pending set pending to zero and subtract that zero from returns.

**Formula**

`stock_qty` = `pending_qty` × rounded `conversion_factor`

**Evidence** [purchase_receipt.py L1897–1904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1897-L1904) `make_purchase_invoice.update_item`; [purchase_receipt.py L1906–1925](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1906-L1925) `make_purchase_invoice.get_pending_qty`; [buying_settings.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L140-L146) `<module>`

**Tests cited** `TestPurchaseReceipt.test_make_purchase_invoice_from_pr_for_returned_qty`, `TestPurchaseReceipt.test_make_purchase_invoice_from_pr_with_returned_qty_duplicate_items`, `TestPurchaseReceipt.test_purchase_receipt_bill_for_rejected_quantity_in_purchase_invoice`, `TestPurchaseReceipt.test_invoice_after_return_subtracts_only_accepted_returns`

---

<a id="e-stk-rcpt-dlv-357"></a>

### E-STK-RCPT-DLV-357 · Invoice mapping fields

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_invoice` · applies to Purchase Receipt · confidence high

Only map submitted receipts, all rows unless `filtered_children` supplied and nonempty. Keep positive pending for ordinary rows and negative for returns. Map supplier warehouse, return flag, bill date, receipt and order references, accepted quantity to received quantity, asset flag, location, category and composite asset. Reset purchase taxes unless merging, when direct tax mapping is suppressed.

**Conditions**

- Only map submitted receipts, all rows unless `filtered_children` supplied and nonempty.
- Keep positive pending for ordinary rows and negative for returns.
- Reset purchase taxes unless merging, when direct tax mapping is suppressed.

**Steps**

1. Only map submitted receipts, all rows unless `filtered_children` supplied and nonempty.
2. Keep positive pending for ordinary rows and negative for returns.
3. Map supplier warehouse, return flag, bill date, receipt and order references, accepted quantity to received quantity, asset flag, location, category and composite asset.
4. Reset purchase taxes unless merging, when direct tax mapping is suppressed.

**Refused when**

- Nonsubmitted sources fail invoice mapping.

**Edge cases**

- Keep positive pending for ordinary rows and negative for returns.

**Evidence** [purchase_receipt.py L1927–1930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1927-L1930) `make_purchase_invoice.select_item`; [purchase_receipt.py L1932–1976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1932-L1976) `make_purchase_invoice`

**Tests cited** `TestPurchaseReceipt.test_make_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-358"></a>

### E-STK-RCPT-DLV-358 · Internal invoice link

`state` · trigger `called-by:make_purchase_invoice.set_missing_values` · applies to Purchase Receipt · confidence high

Skip returns and external receipts. Match purchase invoice rows via receipt detail to delivery detail and its unambiguous sales invoice row. Write matching detail names. Combine matched parents and existing header reference and set header to sole unique invoice, otherwise clear. Unmatched invoice lines retain their previous row link.

**Conditions**

- Skip returns and external receipts.
- Combine matched parents and existing header reference and set header to sole unique invoice, otherwise clear.

**Steps**

1. Skip returns and external receipts.
2. Match purchase invoice rows via receipt detail to delivery detail and its unambiguous sales invoice row.
3. Write matching detail names.
4. Combine matched parents and existing header reference and set header to sole unique invoice, otherwise clear.
5. Unmatched invoice lines retain their previous row link.

**Edge cases**

- Skip returns and external receipts.
- Combine matched parents and existing header reference and set header to sole unique invoice, otherwise clear.

**Evidence** [purchase_receipt.py L1979–1997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1979-L1997) `set_internal_sales_invoice_references`

**Tests cited** `TestPurchaseReceipt.test_purchase_invoice_from_internal_receipt_links_its_sales_invoice`

---

<a id="e-stk-rcpt-dlv-359"></a>

### E-STK-RCPT-DLV-359 · Unique sales invoice row

`integration` · trigger `called-by:set_internal_sales_invoice_references` · applies to Purchase Receipt · confidence high

Read explicit invoice links on requested delivery rows. Fetch submitted positive invoice children referencing those deliveries or named by those links. Prefer each invoice child’s direct delivery detail else expand its reverse links. Return only unique candidates per detail or empty without input.

**Conditions**

- Return only unique candidates per detail or empty without input.

**Steps**

1. Read explicit invoice links on requested delivery rows.
2. Fetch submitted positive invoice children referencing those deliveries or named by those links.
3. Prefer each invoice child’s direct delivery detail else expand its reverse links.
4. Return only unique candidates per detail or empty without input.

**Edge cases**

- Return only unique candidates per detail or empty without input.

**Evidence** [purchase_receipt.py L2000–2024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2000-L2024) `get_sales_invoice_items`

**Tests cited** `TestPurchaseReceipt.test_purchase_invoice_from_internal_receipt_links_its_sales_invoice`

---

<a id="e-stk-rcpt-dlv-360"></a>

### E-STK-RCPT-DLV-360 · Invoice quantity lookup

`calculation` · trigger `called-by:make_purchase_invoice` · applies to Purchase Receipt · confidence high

For submitted invoice items referencing this receipt sum transaction quantity by receipt detail. Exclude parent returns unless receipt billing updates are enabled. No unit conversion applies.

**Conditions**

- For submitted invoice items referencing this receipt sum transaction quantity by receipt detail.
- Exclude parent returns unless receipt billing updates are enabled.

**Steps**

1. For submitted invoice items referencing this receipt sum transaction quantity by receipt detail.
2. Exclude parent returns unless receipt billing updates are enabled.
3. No unit conversion applies.

**Edge cases**

- No unit conversion applies.

**Formula**

invoiced = sum of qty by `pr_detail`

**Evidence** [purchase_receipt.py L2027–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2027-L2042) `get_invoiced_qty_map`

**Tests cited** `TestPurchaseReceipt.test_non_updating_debit_note_kept_out_of_qty_billing`, `TestPurchaseReceipt.test_receipt_neutral_debit_note_stays_out_of_later_billing`

---

<a id="e-stk-rcpt-dlv-361"></a>

### E-STK-RCPT-DLV-361 · Return rejected warehouse

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_return_against_rejected_warehouse` · applies to Purchase Receipt · confidence high

Require submitted receipt and select only rows with rejected quantity. Map remaining rejected stock as negative ordinary quantity, clear rejection and rejected warehouse, use original rejected location as warehouse and copy quantity to received. Mark `return_qty_from_rejected_warehouse`. Drop rows rounding to zero at quantity precision.

**Conditions**

- Require submitted receipt and select only rows with rejected quantity.

**Steps**

1. Require submitted receipt and select only rows with rejected quantity.
2. Map remaining rejected stock as negative ordinary quantity, clear rejection and rejected warehouse, use original rejected location as warehouse and copy quantity to received.
3. Mark `return_qty_from_rejected_warehouse`.
4. Drop rows rounding to zero at quantity precision.

**Refused when**

- Nonsubmitted sources fail mapping.
- An empty remainder reports rejected stock already returned.

**Edge cases**

- Map remaining rejected stock as negative ordinary quantity, clear rejection and rejected warehouse, use original rejected location as warehouse and copy quantity to received.
- Drop rows rounding to zero at quantity precision.

**Evidence** [purchase_receipt.py L2046–2049](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2046-L2049) `make_purchase_return_against_rejected_warehouse`; [sales_and_purchase_return.py L990–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L990-L996) `make_return_doc`; [sales_and_purchase_return.py L1155–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1155-L1169) `make_return_doc`; [sales_and_purchase_return.py L1195–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1195-L1205) `make_return_doc`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_for_rejected_qty`, `TestPurchaseReceipt.test_return_from_rejected_warehouse_bought_in_another_uom`, `TestPurchaseReceipt.test_purchase_return_from_rejected_warehouse`

---

<a id="e-stk-rcpt-dlv-362"></a>

### E-STK-RCPT-DLV-362 · Ordinary purchase return

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_return` · applies to Purchase Receipt · confidence high

Map submitted receipt rows with accepted or rejected quantities to a return referencing source. Disable and clear pricing rules and header warehouse. Negate Actual taxes and populated discount then recompute totals. Return remaining accepted and rejected stock in representable units and separately negate original stock less returned stock. Carry order, original row, rejected warehouse and delivery references.

**Conditions**

- Map submitted receipt rows with accepted or rejected quantities to a return referencing source.

**Steps**

1. Map submitted receipt rows with accepted or rejected quantities to a return referencing source.
2. Disable and clear pricing rules and header warehouse.
3. Negate Actual taxes and populated discount then recompute totals.
4. Return remaining accepted and rejected stock in representable units and separately negate original stock less returned stock.
5. Carry order, original row, rejected warehouse and delivery references.

**Refused when**

- Nonsubmitted receipts fail return mapping.

**Evidence** [purchase_receipt.py L2053–2056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2053-L2056) `make_purchase_return`; [sales_and_purchase_return.py L846–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L846-L852) `make_return_doc`; [sales_and_purchase_return.py L878–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L878-L880) `make_return_doc`; [sales_and_purchase_return.py L919–929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L919-L929) `make_return_doc`; [sales_and_purchase_return.py L942–968](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L942-L968) `make_return_doc`; [sales_and_purchase_return.py L982–988](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L982-L988) `make_return_doc`; [sales_and_purchase_return.py L1155–1181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1155-L1181) `make_return_doc`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_partial`, `TestPurchaseReceipt.test_purchase_return_full`, `TestPurchaseReceipt.test_purchase_return_from_accepted_and_rejected_warehouse`

---

<a id="e-stk-rcpt-dlv-363"></a>

### E-STK-RCPT-DLV-363 · Warehouse return balance

`calculation` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_purchase_return` · applies to Purchase Receipt · confidence high

Read submitted returns for original, supplier and row. Per warehouse accumulate absolute quantities, absolute stored stock for accepted and absolute converted stock for rejected, plus absolute transaction quantities times conversion for both. Subtract converted totals from corresponding original converted quantities. If either remainder fails whole-unit or rounded stock roundtrip at row precisions switch both to stock units and divide prices, discount and amount margin by factor at field precisions. Negate each remainder divided by effective factor or one rounded at field precision.

**Conditions**

- Read submitted returns for original, supplier and row.
- Per warehouse accumulate absolute quantities, absolute stored stock for accepted and absolute converted stock for rejected, plus absolute transaction quantities times conversion for both.
- If either remainder fails whole-unit or rounded stock roundtrip at row precisions switch both to stock units and divide prices, discount and amount margin by factor at field precisions.

**Steps**

1. Read submitted returns for original, supplier and row.
2. Per warehouse accumulate absolute quantities, absolute stored stock for accepted and absolute converted stock for rejected, plus absolute transaction quantities times conversion for both.
3. Subtract converted totals from corresponding original converted quantities.
4. If either remainder fails whole-unit or rounded stock roundtrip at row precisions switch both to stock units and divide prices, discount and amount margin by factor at field precisions.
5. Negate each remainder divided by effective factor or one rounded at field precision.

**Formula**

remaining stock = original quantity × factor − returned converted quantity

**Evidence** [purchase_receipt.py L2053–2056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2053-L2056) `make_purchase_return`; [sales_and_purchase_return.py L669–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L669-L729) `get_returned_qty_map_for_purchase_flow`; [sales_and_purchase_return.py L784–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L784-L825) `get_stock_qty_left_to_return`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_for_multi_uom`, `TestPurchaseReceipt.test_purchase_return_with_and_without_return_against_rejected_qty`, `TestPurchaseReceipt.test_rejected_warehouse_return_after_accepted_return`, `TestPurchaseReceipt.test_accepted_return_after_rejected_warehouse_return`

---

<a id="e-stk-rcpt-dlv-364"></a>

### E-STK-RCPT-DLV-364 · Receipt status access

`permission` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.update_purchase_receipt_status` · applies to Purchase Receipt · confidence high

Load named receipt requiring submit permission. Apply requested status only to submitted receipts.

**Conditions**

- Apply requested status only to submitted receipts.

**Refused when**

- Submit permission denial prevents the change.
- Draft and cancelled receipts cannot close or reopen.

**Evidence** [purchase_receipt.py L2060–2065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2060-L2065) `update_purchase_receipt_status`

**Tests cited** `TestPurchaseReceipt.test_closed_purchase_receipt`

---

<a id="e-stk-rcpt-dlv-365"></a>

### E-STK-RCPT-DLV-365 · Material transfer

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_stock_entry` · applies to Purchase Receipt · confidence high

Map receipt to Stock Entry with warehouse as source, receipt parent as reference and batch carried through. Set both entry type and purpose to Material Transfer then run defaults. This mapping specifies no status restriction.

**Conditions**

- Map receipt to Stock Entry with warehouse as source, receipt parent as reference and batch carried through.

**Steps**

1. Map receipt to Stock Entry with warehouse as source, receipt parent as reference and batch carried through.
2. Set both entry type and purpose to Material Transfer then run defaults.
3. This mapping specifies no status restriction.

**Edge cases**

- This mapping specifies no status restriction.

**Evidence** [purchase_receipt.py L2069–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2069-L2125) `make_stock_entry`; [purchase_receipt.py L2070–2073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2070-L2073) `make_stock_entry.set_missing_values`

**Tests cited** `TestPurchaseReceipt.test_stock_transfer_from_purchase_receipt`

---

<a id="e-stk-rcpt-dlv-366"></a>

### E-STK-RCPT-DLV-366 · Transfer tracking

`defaulting` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_stock_entry` · applies to Purchase Receipt · confidence high

For a source bundle read nonblank serial and batch entries by index. One distinct batch enables legacy mode and fills batch. Multiple batches without serials duplicate an outward package for source item and warehouse. Serial results enable legacy mode and populate newline-separated numbers.

**Conditions**

- For a source bundle read nonblank serial and batch entries by index.
- Multiple batches without serials duplicate an outward package for source item and warehouse.

**Steps**

1. For a source bundle read nonblank serial and batch entries by index.
2. One distinct batch enables legacy mode and fills batch.
3. Multiple batches without serials duplicate an outward package for source item and warehouse.
4. Serial results enable legacy mode and populate newline-separated numbers.

**Evidence** [purchase_receipt.py L2075–2102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2075-L2102) `make_stock_entry.update_item`; [serial_batch_bundle.py L705–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L705-L718) `get_serial_nos`; [serial_batch_bundle.py L721–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L721-L738) `get_batches_from_bundle`

**Tests cited** `TestPurchaseReceipt.test_stock_transfer_from_purchase_receipt`

---

<a id="e-stk-rcpt-dlv-367"></a>

### E-STK-RCPT-DLV-367 · Internal delivery request

`integration` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_inter_company_delivery_note` · applies to Purchase Receipt · confidence high

Use the shared cross-company mapping from receipt to delivery with optional target. Map source warehouse to target warehouse and require positive quantity after accepted returns.

**Conditions**

- Use the shared cross-company mapping from receipt to delivery with optional target.
- Map source warehouse to target warehouse and require positive quantity after accepted returns.

**Steps**

1. Use the shared cross-company mapping from receipt to delivery with optional target.
2. Map source warehouse to target warehouse and require positive quantity after accepted returns.

**Evidence** [purchase_receipt.py L2129–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2129-L2130) `make_inter_company_delivery_note`; [delivery_note.py L1925–1933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L1925-L1933) `make_inter_company_transaction`; [delivery_note.py L2099–2103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L2099-L2103) `has_pending_inter_company_qty`

**Tests cited** `TestPurchaseReceipt.test_inter_company_delivery_note_maps_the_kept_qty_of_a_submitted_receipt`

---

<a id="e-stk-rcpt-dlv-368"></a>

### E-STK-RCPT-DLV-368 · Regional accounting extension

`integration` · trigger `called-by:get_gl_entries` · applies to Purchase Receipt · confidence high

The default regional receipt accounting hook leaves the supplied ledger list unchanged.

**Edge cases**

- The default regional receipt accounting hook leaves the supplied ledger list unchanged.

**Evidence** [purchase_receipt.py L2134–2135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2134-L2135) `update_regional_gl_entries`

---

<a id="e-stk-rcpt-dlv-369"></a>

### E-STK-RCPT-DLV-369 · Start landed voucher

`permission` · trigger `api:erpnext.stock.doctype.purchase_receipt.purchase_receipt.make_lcv` · applies to Purchase Receipt · confidence high

Accept only Purchase Receipt or Purchase Invoice and require access to the source without checking a voucher creation grant here. Create an unsaved voucher with source company and one receipt reference carrying type, name, supplier and base grand total. Fetch items then return dictionary.

**Conditions**

- Accept only Purchase Receipt or Purchase Invoice and require access to the source without checking a voucher creation grant here.
- Create an unsaved voucher with source company and one receipt reference carrying type, name, supplier and base grand total.

**Refused when**

- Other types are denied as invalid.
- Source access denial prevents creation.

**Evidence** [purchase_receipt.py L2139–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2139-L2166) `make_lcv`

**Tests cited** `TestLandedCostVoucher.test_stock_manager_gets_items_from_purchase_invoice`

---

<a id="e-stk-rcpt-dlv-370"></a>

### E-STK-RCPT-DLV-370 · Provision pair

`posting` · trigger `called-by:PurchaseReceipt.add_provisional_gl_entry` · applies to Purchase Receipt · confidence high

Normally credit provisional and debit item expense at base amount. In reverse negate supplied amount and resolve expense from explicit receipt detail or invoice row reference, retaining currencies looked up before replacement. Direct invoice reversal uses the lesser invoice and receipt quantity times receipt rate and exchange rate only with existing provision. Order reversals use allocated quantity times receipt rate and exchange. Carry supplied posting date, item name, center, project and remarks or service fallback.

**Conditions**

- In reverse negate supplied amount and resolve expense from explicit receipt detail or invoice row reference, retaining currencies looked up before replacement.
- Direct invoice reversal uses the lesser invoice and receipt quantity times receipt rate and exchange rate only with existing provision.

**Steps**

1. Normally credit provisional and debit item expense at base amount.
2. In reverse negate supplied amount and resolve expense from explicit receipt detail or invoice row reference, retaining currencies looked up before replacement.
3. Direct invoice reversal uses the lesser invoice and receipt quantity times receipt rate and exchange rate only with existing provision.
4. Order reversals use allocated quantity times receipt rate and exchange.
5. Carry supplied posting date, item name, center, project and remarks or service fallback.

**Edge cases**

- Carry supplied posting date, item name, center, project and remarks or service fallback.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Expense | Provisional | Company base amount or negative supplied reversal | Reverse both sides with originating voucher |

**Evidence** [purchase_receipt.py L2169–2215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2169-L2215) `post_provisional_gl_entry`; [purchase_invoice.py L1573–1604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1573-L1604) `PurchaseInvoice.make_provisional_gl_entry`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_provisional_accounting`, `TestPurchaseReceipt.test_invoice_repost_replaces_legacy_receipt_owned_provisional_reversal`, `TestPurchaseReceipt.test_receipt_repost_keeps_invoice_provisional_reversal`

---

<a id="e-stk-rcpt-dlv-371"></a>

### E-STK-RCPT-DLV-371 · Order-only reversals

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

Consider invoice items with order detail and no receipt detail. Exit empty without such items or eligible receipts. Compute replay balances, posted totals and factors once. Skip missing order groups. For negative quantity release in reverse with restore factor, otherwise allocate forward with open factor. Return row and scaled quantity pairs per invoice item excluding products rounding to zero at nine places.

**Conditions**

- Consider invoice items with order detail and no receipt detail.
- Exit empty without such items or eligible receipts.
- Skip missing order groups.
- For negative quantity release in reverse with restore factor, otherwise allocate forward with open factor.

**Steps**

1. Consider invoice items with order detail and no receipt detail.
2. Exit empty without such items or eligible receipts.
3. Compute replay balances, posted totals and factors once.
4. Skip missing order groups.
5. For negative quantity release in reverse with restore factor, otherwise allocate forward with open factor.
6. Return row and scaled quantity pairs per invoice item excluding products rounding to zero at nine places.

**Edge cases**

- Consider invoice items with order detail and no receipt detail.
- Exit empty without such items or eligible receipts.
- Skip missing order groups.
- For negative quantity release in reverse with restore factor, otherwise allocate forward with open factor.
- Return row and scaled quantity pairs per invoice item excluding products rounding to zero at nine places.

**Formula**

scaled quantity = allocated quantity × factor

**Evidence** [purchase_receipt.py L2218–2245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2218-L2245) `get_order_billing_provisional_reversals`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`, `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`

---

<a id="e-stk-rcpt-dlv-372"></a>

### E-STK-RCPT-DLV-372 · Reconcile provision history

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

For each order detail value positive open quantities at receipt rate times exchange rate. Value kept less open separately as replayed reversal. Divide posted booked less reversed by replayed open for open factor, and posted reversed by replayed reversal for reversed factor using protected ratios.

**Conditions**

- For each order detail value positive open quantities at receipt rate times exchange rate.
- Divide posted booked less reversed by replayed open for open factor, and posted reversed by replayed reversal for reversed factor using protected ratios.

**Steps**

1. For each order detail value positive open quantities at receipt rate times exchange rate.
2. Value kept less open separately as replayed reversal.
3. Divide posted booked less reversed by replayed open for open factor, and posted reversed by replayed reversal for reversed factor using protected ratios.

**Formula**

unit amount = rate × `conversion_rate`

**Evidence** [purchase_receipt.py L2248–2261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2248-L2261) `get_posted_to_replayed_factors`; [purchase_receipt.py L2280–2281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2280-L2281) `get_unit_amount`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`, `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_clears_the_whole_open_provision`, `TestPurchaseReceipt.test_order_invoices_submitted_out_of_order_clear_the_provision`

---

<a id="e-stk-rcpt-dlv-373"></a>

### E-STK-RCPT-DLV-373 · Credit restore factor

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

When original invoice row is absent or quantity zero use aggregate reversed factor. Otherwise take negative current quantity divided by original quantity capped above at one. Divide original reversed value times this share by negative summed allocation value at receipt rate and exchange using protected ratio.

**Conditions**

- When original invoice row is absent or quantity zero use aggregate reversed factor.
- Otherwise take negative current quantity divided by original quantity capped above at one.

**Steps**

1. When original invoice row is absent or quantity zero use aggregate reversed factor.
2. Otherwise take negative current quantity divided by original quantity capped above at one.
3. Divide original reversed value times this share by negative summed allocation value at receipt rate and exchange using protected ratio.

**Edge cases**

- When original invoice row is absent or quantity zero use aggregate reversed factor.
- Otherwise take negative current quantity divided by original quantity capped above at one.
- Divide original reversed value times this share by negative summed allocation value at receipt rate and exchange using protected ratio.

**Formula**

restore factor = proportional original reversal / negative replayed release value

**Evidence** [purchase_receipt.py L2264–2270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2264-L2270) `get_restore_factor`; [purchase_receipt.py L2284–2285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2284-L2285) `get_reversal_amount`; [purchase_receipt.py L2280–2281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2280-L2281) `get_unit_amount`

**Tests cited** `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`

---

<a id="e-stk-rcpt-dlv-374"></a>

### E-STK-RCPT-DLV-374 · Protected provision ratio

`calculation` · trigger `called-by:get_posted_to_replayed_factors` · applies to Purchase Receipt · confidence high

Return zero if either posted or replayed value rounds to nonpositive at nine places. Otherwise divide unrounded inputs and round ratio to nine places.

**Conditions**

- Return zero if either posted or replayed value rounds to nonpositive at nine places.
- Otherwise divide unrounded inputs and round ratio to nine places.

**Steps**

1. Return zero if either posted or replayed value rounds to nonpositive at nine places.
2. Otherwise divide unrounded inputs and round ratio to nine places.

**Edge cases**

- Return zero if either posted or replayed value rounds to nonpositive at nine places.
- Otherwise divide unrounded inputs and round ratio to nine places.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_posted_to_replayed_factors`, `get_restore_factor`.

**Formula**

ratio = rounded `posted_amount` / `replayed_amount`

**Evidence** [purchase_receipt.py L2273–2277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2273-L2277) `get_ratio`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_clears_the_whole_open_provision`

---

<a id="e-stk-rcpt-dlv-375"></a>

### E-STK-RCPT-DLV-375 · Provision accounting population

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

Map eligible receipts to order details, extending through submitted receipt children referencing them and other invoice rows with receipt detail. Sum provisional balances of this set by order less own direct reversals. For other invoice rows without receipt link negate balances and sum separately by order, retaining individual reversal amounts.

**Conditions**

- Map eligible receipts to order details, extending through submitted receipt children referencing them and other invoice rows with receipt detail.
- For other invoice rows without receipt link negate balances and sum separately by order, retaining individual reversal amounts.

**Steps**

1. Map eligible receipts to order details, extending through submitted receipt children referencing them and other invoice rows with receipt detail.
2. Sum provisional balances of this set by order less own direct reversals.
3. For other invoice rows without receipt link negate balances and sum separately by order, retaining individual reversal amounts.

**Formula**

posted open = booked less reversed

**Evidence** [purchase_receipt.py L2288–2308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2288-L2308) `get_posted_provision`; [purchase_receipt.py L2328–2334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2328-L2334) `get_receipt_return_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_with_a_receipt_row_reverses_the_provision_once`, `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`

---

<a id="e-stk-rcpt-dlv-376"></a>

### E-STK-RCPT-DLV-376 · Current direct reversal

`calculation` · trigger `called-by:get_posted_provision` · applies to Purchase Receipt · confidence high

For submitted invoice only sum per order the lesser invoice quantity and matched provision receipt quantity times receipt rate and exchange. Ignore unrelated details.

**Conditions**

- For submitted invoice only sum per order the lesser invoice quantity and matched provision receipt quantity times receipt rate and exchange.
- Ignore unrelated details.

**Steps**

1. For submitted invoice only sum per order the lesser invoice quantity and matched provision receipt quantity times receipt rate and exchange.
2. Ignore unrelated details.

**Formula**

amount = minimum quantity × rate × `conversion_rate`

**Evidence** [purchase_receipt.py L2311–2325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2311-L2325) `get_own_receipt_row_reversals`; [purchase_receipt.py L2280–2281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2280-L2281) `get_unit_amount`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_with_a_receipt_row_reverses_the_provision_once`

---

<a id="e-stk-rcpt-dlv-377"></a>

### E-STK-RCPT-DLV-377 · Other invoice history

`integration` · trigger `called-by:get_posted_provision` · applies to Purchase Receipt · confidence high

Read rows on submitted invoices excluding current where receipt detail belongs to booking set or order detail belongs to its values. Key by row name and prefer order detail resolved through receipt link.

**Conditions**

- Read rows on submitted invoices excluding current where receipt detail belongs to booking set or order detail belongs to its values.

**Steps**

1. Read rows on submitted invoices excluding current where receipt detail belongs to booking set or order detail belongs to its values.
2. Key by row name and prefer order detail resolved through receipt link.

**Evidence** [purchase_receipt.py L2337–2358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2337-L2358) `get_other_invoice_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_submitted_out_of_order_clear_the_provision`

---

<a id="e-stk-rcpt-dlv-378"></a>

### E-STK-RCPT-DLV-378 · Provisional ledger balances

`calculation` · trigger `called-by:get_posted_provision` · applies to Purchase Receipt · confidence high

Sum credit less debit by voucher detail for supplied names and provisional accounts excluding cancelled entries and current invoice voucher number.

**Conditions**

- Sum credit less debit by voucher detail for supplied names and provisional accounts excluding cancelled entries and current invoice voucher number.

**Formula**

balance = sum of credit − debit

**Evidence** [purchase_receipt.py L2361–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2361-L2374) `get_provisional_balances`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_after_a_cancelled_one_reverses_only_the_open_provision`

---

<a id="e-stk-rcpt-dlv-379"></a>

### E-STK-RCPT-DLV-379 · Provision receipt order

`integration` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

Join submitted nonreturn receipts by requested order details and order by posting date, time then creation. Read name, quantity, rate, provisional account and exchange. Fill absent account from cached company default before grouping. The company supplies a fallback account but does not filter this query.

**Conditions**

- Fill absent account from cached company default before grouping.

**Steps**

1. Join submitted nonreturn receipts by requested order details and order by posting date, time then creation.
2. Read name, quantity, rate, provisional account and exchange.
3. Fill absent account from cached company default before grouping.
4. The company supplies a fallback account but does not filter this query.

**Edge cases**

- Fill absent account from cached company default before grouping.
- The company supplies a fallback account but does not filter this query.

**Evidence** [purchase_receipt.py L2377–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2377-L2402) `get_provisional_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`

---

<a id="e-stk-rcpt-dlv-380"></a>

### E-STK-RCPT-DLV-380 · Provision evidence

`integration` · trigger `called-by:get_provisional_receipt_rows` · applies to Purchase Receipt · confidence high

Keep only rows whose detail name occurs on uncancelled receipt ledger entries using any candidate provisional account. Group by order detail retaining incoming order. Empty input yields empty result.

**Conditions**

- Keep only rows whose detail name occurs on uncancelled receipt ledger entries using any candidate provisional account.

**Steps**

1. Keep only rows whose detail name occurs on uncancelled receipt ledger entries using any candidate provisional account.
2. Group by order detail retaining incoming order.
3. Empty input yields empty result.

**Edge cases**

- Empty input yields empty result.

**Evidence** [purchase_receipt.py L2405–2429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2405-L2429) `group_rows_with_provisional_entries`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`

---

<a id="e-stk-rcpt-dlv-381"></a>

### E-STK-RCPT-DLV-381 · Replay open units

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

Set kept quantity to receipt quantity plus signed returns less direct billed units. Initialize open balances from kept then consume other order-only invoicing in receipt order. The direct receipt query includes the current submitted invoice. Only the order-only pass excludes it.

**Conditions**

- Initialize open balances from kept then consume other order-only invoicing in receipt order.
- Only the order-only pass excludes it.

**Steps**

1. Set kept quantity to receipt quantity plus signed returns less direct billed units.
2. Initialize open balances from kept then consume other order-only invoicing in receipt order.
3. The direct receipt query includes the current submitted invoice.
4. Only the order-only pass excludes it.

**Formula**

`kept_qty` = qty + returned quantity − direct billed quantity

**Evidence** [purchase_receipt.py L2432–2445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2432-L2445) `get_unreversed_receipt_qty`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_skips_receipt_qty_billed_directly`, `TestPurchaseReceipt.test_order_invoice_clears_the_provision_of_returned_receipts`

---

<a id="e-stk-rcpt-dlv-382"></a>

### E-STK-RCPT-DLV-382 · Signed provision returns

`calculation` · trigger `called-by:get_unreversed_receipt_qty` · applies to Purchase Receipt · confidence high

Sum signed item quantities on submitted receipt returns by requested original row. No rejected-warehouse exclusion applies here.

**Steps**

1. Sum signed item quantities on submitted receipt returns by requested original row.
2. No rejected-warehouse exclusion applies here.

**Edge cases**

- No rejected-warehouse exclusion applies here.

**Formula**

returns = sum of qty

**Evidence** [purchase_receipt.py L2448–2459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2448-L2459) `get_returned_receipt_qty`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_clears_the_provision_of_returned_receipts`

---

<a id="e-stk-rcpt-dlv-383"></a>

### E-STK-RCPT-DLV-383 · Replay invoice totals

`calculation` · trigger `called-by:get_unreversed_receipt_qty` · applies to Purchase Receipt · confidence high

Sum submitted invoice quantities grouped by chosen reference among supplied names. With invoice argument additionally require null or blank receipt link and exclude that invoice by name.

**Conditions**

- With invoice argument additionally require null or blank receipt link and exclude that invoice by name.

**Steps**

1. Sum submitted invoice quantities grouped by chosen reference among supplied names.
2. With invoice argument additionally require null or blank receipt link and exclude that invoice by name.

**Edge cases**

- With invoice argument additionally require null or blank receipt link and exclude that invoice by name.

**Formula**

invoiced = sum of qty

**Evidence** [purchase_receipt.py L2462–2477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2462-L2477) `get_invoiced_qty`

**Tests cited** `TestPurchaseReceipt.test_order_invoice_skips_receipt_qty_billed_directly`

---

<a id="e-stk-rcpt-dlv-384"></a>

### E-STK-RCPT-DLV-384 · Consume open provisions

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

In input order while demand positive take lesser of demand and open quantity. Record positive allocations only and reduce both balances. Unfilled demand produces no extra allocation.

**Conditions**

- Record positive allocations only and reduce both balances.

**Steps**

1. In input order while demand positive take lesser of demand and open quantity.
2. Record positive allocations only and reduce both balances.
3. Unfilled demand produces no extra allocation.

**Edge cases**

- Unfilled demand produces no extra allocation.

**Porting notes**

- Keep the shared behavior consistent across these local callers. They include `get_order_billing_provisional_reversals`, `get_unreversed_receipt_qty`.

**Formula**

`allocated_qty` = minimum of qty and row open quantity

**Evidence** [purchase_receipt.py L2480–2492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2480-L2492) `allocate_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_invoices_reverse_receipt_provisional_entries`

---

<a id="e-stk-rcpt-dlv-385"></a>

### E-STK-RCPT-DLV-385 · Release provisions

`calculation` · trigger `called-by:get_order_billing_provisional_reversals` · applies to Purchase Receipt · confidence high

In reverse order while request positive take lesser of requested quantity and kept less open. Record only positive releases as negative allocations, raising open quantity and reducing request.

**Conditions**

- Record only positive releases as negative allocations, raising open quantity and reducing request.

**Steps**

1. In reverse order while request positive take lesser of requested quantity and kept less open.
2. Record only positive releases as negative allocations, raising open quantity and reducing request.

**Edge cases**

- Record only positive releases as negative allocations, raising open quantity and reducing request.

**Formula**

`released_qty` = minimum of qty and `kept_qty` less open quantity

**Evidence** [purchase_receipt.py L2495–2507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L2495-L2507) `release_receipt_rows`

**Tests cited** `TestPurchaseReceipt.test_order_credit_note_restores_the_provision`

---

<a id="e-stk-rcpt-dlv-386"></a>

### E-STK-RCPT-DLV-386 · Receipt selectors

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

Initialize buying taxes, warehouse, posting and dimension controls. Offer draft composite assets, company tax templates, enabled company expense accounts, projects outside Completed and Cancelled, noncancelled headings and submitted active item BOMs. Show cost centers for perpetual inventory and refresh dimensions on company change. Legacy subcontracting requires supplier warehouse and requests default BOM on subcontracting change.

**Conditions**

- Show cost centers for perpetual inventory and refresh dimensions on company change.
- Legacy subcontracting requires supplier warehouse and requests default BOM on subcontracting change.

**Steps**

1. Initialize buying taxes, warehouse, posting and dimension controls.
2. Offer draft composite assets, company tax templates, enabled company expense accounts, projects outside Completed and Cancelled, noncancelled headings and submitted active item BOMs.
3. Show cost centers for perpetual inventory and refresh dimensions on company change.
4. Legacy subcontracting requires supplier warehouse and requests default BOM on subcontracting change.

**Evidence** [purchase_receipt.js L6–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L6-L42) `<module>`; [purchase_receipt.js L150–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L150-L178) `<module>`; [purchase_receipt.js L400–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L400-L431) `<module>`

---

<a id="e-stk-rcpt-dlv-387"></a>

### E-STK-RCPT-DLV-387 · Receipt mapping actions

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

Submitted returns not exactly 100 percent billed offer debit notes. Submitted internal suppliers without cross reference offer delivery. All submitted receipts offer landed voucher fetch, synchronization and navigation. In nonreturn drafts with `maintain_same_rate` set grid rate read-only per row with both order links, so successive rows overwrite the property.

**Conditions**

- Submitted internal suppliers without cross reference offer delivery.
- In nonreturn drafts with `maintain_same_rate` set grid rate read-only per row with both order links, so successive rows overwrite the property.

**Steps**

1. Submitted returns not exactly 100 percent billed offer debit notes.
2. Submitted internal suppliers without cross reference offer delivery.
3. All submitted receipts offer landed voucher fetch, synchronization and navigation.
4. In nonreturn drafts with `maintain_same_rate` set grid rate read-only per row with both order links, so successive rows overwrite the property.

**Settings**

- Buying Settings `maintain_same_rate` controls draft rate editing. The schema defaults `maintain_same_rate` to disabled.

**Evidence** [purchase_receipt.js L43–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L43-L114) `<module>`; [buying_settings.json L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L90-L96) `<module>`

---

<a id="e-stk-rcpt-dlv-388"></a>

### E-STK-RCPT-DLV-388 · Import receipt rows

`integration` · trigger `client` · applies to Purchase Receipt · confidence high

Draft invoice import filters submitted same-company nonstock-updating invoices below 100 percent received. Nonclosed nonreturn drafts also import submitted company orders outside Closed and On Hold below 99.99 percent received. Both require supplier and permit individual row selection.

**Conditions**

- Both require supplier and permit individual row selection.

**Steps**

1. Draft invoice import filters submitted same-company nonstock-updating invoices below 100 percent received.
2. Nonclosed nonreturn drafts also import submitted company orders outside Closed and On Hold below 99.99 percent received.
3. Both require supplier and permit individual row selection.

**Refused when**

- Missing supplier blocks invoice import.
- Missing supplier blocks order import.

**Evidence** [purchase_receipt.js L116–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L116-L148) `<module>`; [purchase_receipt.js L215–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L215-L247) `<module>`

---

<a id="e-stk-rcpt-dlv-389"></a>

### E-STK-RCPT-DLV-389 · Receipt actions

`automation` · trigger `client` · applies to Purchase Receipt · confidence high

Request both previews and above draft expose both ledgers plus receipt-filtered assets and reference-filtered movements. Open submitted nonreturns offer purchase return, transfer, retention and below 100 billed invoice. Submit rights permit closing these or reopening submitted closed receipts via Submitted. Reload on success. Retention sends company and items and opens returned entry.

**Steps**

1. Request both previews and above draft expose both ledgers plus receipt-filtered assets and reference-filtered movements.
2. Open submitted nonreturns offer purchase return, transfer, retention and below 100 billed invoice.
3. Submit rights permit closing these or reopening submitted closed receipts via Submitted.
4. Reload on success.
5. Retention sends company and items and opens returned entry.

**Refused when**

- No retention result reports absence of sample-enabled items.

**Evidence** [purchase_receipt.js L180–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L180-L215) `<module>`; [purchase_receipt.js L249–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L249-L284) `<module>`; [purchase_receipt.js L339–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L339-L365) `<module>`; [purchase_receipt.js L386–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L386-L398) `<module>`

---

<a id="e-stk-rcpt-dlv-390"></a>

### E-STK-RCPT-DLV-390 · Return choice

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When any rejected quantity is positive prompt with rejected warehouse selected by default. If confirmed with that option synchronize and open the rejected return. Otherwise map ordinary return, also used directly without rejects.

**Conditions**

- When any rejected quantity is positive prompt with rejected warehouse selected by default.
- If confirmed with that option synchronize and open the rejected return.
- Otherwise map ordinary return, also used directly without rejects.

**Steps**

1. When any rejected quantity is positive prompt with rejected warehouse selected by default.
2. If confirmed with that option synchronize and open the rejected return.
3. Otherwise map ordinary return, also used directly without rejects.

**Edge cases**

- Otherwise map ordinary return, also used directly without rejects.

**Evidence** [purchase_receipt.js L293–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L293-L337) `<module>`; [purchase_receipt.js L452–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L452-L464) `<module>`

---

<a id="e-stk-rcpt-dlv-391"></a>

### E-STK-RCPT-DLV-391 · New receipt row

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

Apply putaway when switched on. New items copy first-row expense account and center, using header project or copying first-row project when absent.

**Conditions**

- Apply putaway when switched on.
- New items copy first-row expense account and center, using header project or copying first-row project when absent.

**Steps**

1. Apply putaway when switched on.
2. New items copy first-row expense account and center, using header project or copying first-row project when absent.

**Edge cases**

- New items copy first-row expense account and center, using header project or copying first-row project when absent.

**Evidence** [purchase_receipt.js L367–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L367-L380) `<module>`

---

<a id="e-stk-rcpt-dlv-392"></a>

### E-STK-RCPT-DLV-392 · Retained sample cap

`validation` · trigger `client` · applies to Purchase Receipt · confidence high

On item selection fetch `sample_quantity`. Recheck after that fetch and on quantity, sample or batch changes only with truthy sample and quantity. Compare as integers then require readable company and configured retention warehouse. Subtract batch balance there or zero from item maximum. At or above maximum warn and zero first, then if integer sample exceeds integer difference warn and assign difference even if negative. Store returned value.

**Conditions**

- Recheck after that fetch and on quantity, sample or batch changes only with truthy sample and quantity.
- Compare as integers then require readable company and configured retention warehouse.
- At or above maximum warn and zero first, then if integer sample exceeds integer difference warn and assign difference even if negative.

**Settings**

- Company `sample_retention_warehouse` determines retained stock. The schema declares no explicit default for `sample_retention_warehouse`.

**Refused when**

- A larger integer sample than received is refused.
- Company read denial prevents validation.
- Missing retention location requires company setup.

**Edge cases**

- Subtract batch balance there or zero from item maximum.
- At or above maximum warn and zero first, then if integer sample exceeds integer difference warn and assign difference even if negative.

**Evidence** [purchase_receipt.js L433–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L433-L450) `<module>`; [purchase_receipt.js L466–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L466-L484) `<module>`; [stock_entry.py L6848–6880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6848-L6880) `validate_sample_quantity`; [stock_entry.py L6883–6895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L6883-L6895) `get_sample_retention_warehouse`; [company.json L751–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L751-L758) `<module>`

---

<a id="e-stk-rcpt-dlv-393"></a>

### E-STK-RCPT-DLV-393 · Receipt list status

`state` · trigger `client` · applies to Purchase Receipt · confidence high

Prioritize flagged Return gray, Closed green and two-place returned percentage exactly 100 gray. Then use two-place billed percentage. Show orange at zero with nonzero grand or fallback base total, yellow strictly between zero and 100 then green for zero grand total or at least 100 billed. Offer bulk purchase invoicing.

**Conditions**

- Show orange at zero with nonzero grand or fallback base total, yellow strictly between zero and 100 then green for zero grand total or at least 100 billed.

**Steps**

1. Prioritize flagged Return gray, Closed green and two-place returned percentage exactly 100 gray.
2. Then use two-place billed percentage.
3. Show orange at zero with nonzero grand or fallback base total, yellow strictly between zero and 100 then green for zero grand total or at least 100 billed.
4. Offer bulk purchase invoicing.

**Edge cases**

- Show orange at zero with nonzero grand or fallback base total, yellow strictly between zero and 100 then green for zero grand total or at least 100 billed.

**Evidence** [purchase_receipt_list.js L1–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt_list.js#L1-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-394"></a>

### E-STK-RCPT-DLV-394 · Field decimal places

`calculation` · trigger `called-by:get_field_precision` · applies to all transactions · confidence high

For the charge comparison use the company default currency. A truthy field precision takes precedence and is coerced to an integer. Otherwise currency fields take an explicit `currency_precision` including zero, falling back to the precision of the number format for the supplied or inferred currency. Use the system format unless `use_number_format_from_currency` is enabled and a cached currency format exists. Other fields take the integer `float_precision` or three if falsy.

**Conditions**

- For the charge comparison use the company default currency.
- Otherwise currency fields take an explicit `currency_precision` including zero, falling back to the precision of the number format for the supplied or inferred currency.
- Use the system format unless `use_number_format_from_currency` is enabled and a cached currency format exists.
- Other fields take the integer `float_precision` or three if falsy.

**Steps**

1. For the charge comparison use the company default currency.
2. A truthy field precision takes precedence and is coerced to an integer.
3. Otherwise currency fields take an explicit `currency_precision` including zero, falling back to the precision of the number format for the supplied or inferred currency.
4. Use the system format unless `use_number_format_from_currency` is enabled and a cached currency format exists.
5. Other fields take the integer `float_precision` or three if falsy.

**Settings**

- System Settings `currency_precision` and `use_number_format_from_currency` control monetary decimal places. The `float_precision` default governs other numeric fields. The schema declares no explicit default for `currency_precision`. The schema defaults `use_number_format_from_currency` to disabled. The schema declares no explicit default for `float_precision`.

**Edge cases**

- Otherwise currency fields take an explicit `currency_precision` including zero, falling back to the precision of the number format for the supplied or inferred currency.

**Evidence** [landed_cost_voucher.py L386–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L386-L394) `LandedCostVoucher.validate_applicable_charges_for_item`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `get_currency_precision`; [system_settings.json L217–223](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L217-L223) `<module>`; [system_settings.json L730–735](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L730-L735) `<module>`; [system_settings.json L211–216](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L211-L216) `<module>`

---

<a id="e-stk-rcpt-dlv-395"></a>

### E-STK-RCPT-DLV-395 · Numeric coercion and rounding selection

`calculation` · trigger `called-by:flt` · applies to all transactions · confidence high

When reading a numeric basis through the floating converter, treat null as zero and strip every comma from text before floating conversion. Only round when precision is supplied. Coerce the precision to an integer by truncating directly or via a floating conversion, defaulting to zero on missing or invalid input. Use the supplied rounding method, otherwise the system `rounding_method`, otherwise Banker's Rounding (legacy). Accept Banker's Rounding and Commercial Rounding too. Failures other than an invalid rounding method give zero.

**Conditions**

- When reading a numeric basis through the floating converter, treat null as zero and strip every comma from text before floating conversion.
- Only round when precision is supplied.
- Use the supplied rounding method, otherwise the system `rounding_method`, otherwise Banker's Rounding (legacy).

**Steps**

1. When reading a numeric basis through the floating converter, treat null as zero and strip every comma from text before floating conversion.
2. Only round when precision is supplied.
3. Coerce the precision to an integer by truncating directly or via a floating conversion, defaulting to zero on missing or invalid input.
4. Use the supplied rounding method, otherwise the system `rounding_method`, otherwise Banker's Rounding (legacy).
5. Accept Banker's Rounding and Commercial Rounding too.
6. Failures other than an invalid rounding method give zero.

**Settings**

- System Settings `rounding_method` selects the algorithm when no override is passed. The schema defaults `rounding_method` to Banker's Rounding (legacy).

**Refused when**

- An unknown rounding choice stops conversion and identifies the unsupported method.

**Edge cases**

- When reading a numeric basis through the floating converter, treat null as zero and strip every comma from text before floating conversion.
- Coerce the precision to an integer by truncating directly or via a floating conversion, defaulting to zero on missing or invalid input.
- Use the supplied rounding method, otherwise the system `rounding_method`, otherwise Banker's Rounding (legacy).
- Failures other than an invalid rounding method give zero.

**Evidence** [landed_cost_voucher.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L344) `LandedCostVoucher.set_applicable_charges_on_item`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [system_settings.json L574–580](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/system_settings/system_settings.json#L574-L580) `<module>`

---

<a id="e-stk-rcpt-dlv-396"></a>

### E-STK-RCPT-DLV-396 · Legacy ties

`calculation` · trigger `called-by:flt` · applies to all transactions · confidence high

For legacy rounding, scale the signed number by ten raised to the requested precision and round to eight decimal places. At exactly half above the floor, choose the even neighbour for zero precision and the higher neighbour otherwise, including for negative values. Otherwise round to nearest integer. Undo scaling before returning.

**Conditions**

- For legacy rounding, scale the signed number by ten raised to the requested precision and round to eight decimal places.
- At exactly half above the floor, choose the even neighbour for zero precision and the higher neighbour otherwise, including for negative values.
- Otherwise round to nearest integer.
- Undo scaling before returning.

**Steps**

1. For legacy rounding, scale the signed number by ten raised to the requested precision and round to eight decimal places.
2. At exactly half above the floor, choose the even neighbour for zero precision and the higher neighbour otherwise, including for negative values.
3. Otherwise round to nearest integer.
4. Undo scaling before returning.

**Edge cases**

- At exactly half above the floor, choose the even neighbour for zero precision and the higher neighbour otherwise, including for negative values.
- Otherwise round to nearest integer.

**Formula**

The result is the chosen integer divided by 10 raised to the precision.

**Evidence** [landed_cost_voucher.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L344) `LandedCostVoucher.set_applicable_charges_on_item`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`

---

<a id="e-stk-rcpt-dlv-397"></a>

### E-STK-RCPT-DLV-397 · Even ties

`calculation` · trigger `called-by:flt` · applies to all transactions · confidence high

For modern banker's rounding, multiply the absolute magnitude by ten raised to the precision and round to twelve places. Return zero for zero input or a zero scaled result. If the tolerance is below half and the distance of the fractional part from half is strictly below that tolerance, choose the even adjacent integer. Otherwise use nearest integer rounding with ties to even. Restore the sign and divide by the scale.

**Conditions**

- For modern banker's rounding, multiply the absolute magnitude by ten raised to the precision and round to twelve places.
- Return zero for zero input or a zero scaled result.
- If the tolerance is below half and the distance of the fractional part from half is strictly below that tolerance, choose the even adjacent integer.
- Otherwise use nearest integer rounding with ties to even.

**Steps**

1. For modern banker's rounding, multiply the absolute magnitude by ten raised to the precision and round to twelve places.
2. Return zero for zero input or a zero scaled result.
3. If the tolerance is below half and the distance of the fractional part from half is strictly below that tolerance, choose the even adjacent integer.
4. Otherwise use nearest integer rounding with ties to even.
5. Restore the sign and divide by the scale.

**Edge cases**

- Return zero for zero input or a zero scaled result.
- Otherwise use nearest integer rounding with ties to even.

**Formula**

Tolerance is 2 raised to (base two logarithm of scaled magnitude minus 52).

**Evidence** [landed_cost_voucher.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L344) `LandedCostVoucher.set_applicable_charges_on_item`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-stk-rcpt-dlv-398"></a>

### E-STK-RCPT-DLV-398 · Commercial ties

`calculation` · trigger `called-by:flt` · applies to all transactions · confidence high

Commercial rounding preserves zero. For finite input whose floating spacing at the absolute value reaches at least a quarter of the rounding step, quantize the exact floating value in decimal at the requested precision with half ties away from zero and convert back to floating point. Otherwise add one spacing with the input sign and round to the specified places with ties to even.

**Conditions**

- For finite input whose floating spacing at the absolute value reaches at least a quarter of the rounding step, quantize the exact floating value in decimal at the requested precision with half ties away from zero and convert back to floating point.
- Otherwise add one spacing with the input sign and round to the specified places with ties to even.

**Steps**

1. Commercial rounding preserves zero.
2. For finite input whose floating spacing at the absolute value reaches at least a quarter of the rounding step, quantize the exact floating value in decimal at the requested precision with half ties away from zero and convert back to floating point.
3. Otherwise add one spacing with the input sign and round to the specified places with ties to even.

**Edge cases**

- Commercial rounding preserves zero.
- For finite input whose floating spacing at the absolute value reaches at least a quarter of the rounding step, quantize the exact floating value in decimal at the requested precision with half ties away from zero and convert back to floating point.
- Otherwise add one spacing with the input sign and round to the specified places with ties to even.

**Formula**

The step is 10.0 raised to the negative precision.

**Evidence** [landed_cost_voucher.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L337-L344) `LandedCostVoucher.set_applicable_charges_on_item`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`

---

<a id="e-stk-rcpt-dlv-399"></a>

### E-STK-RCPT-DLV-399 · Delivery billing reference

`calculation` · trigger `called-by:StockController.update_billing_percentage` · applies to Delivery Note · confidence high

Sum the delivery amounts. For each row divide `returned_qty` by `conversion_factor` or one, round at quantity precision and multiply by the row rate. Only if the sum of these products is strictly below the amount total does the database reference subtract returns per row. This subtraction uses the stored factor directly without the earlier fallback or intermediate rounding. A linked return instead requests its own settlement percentage for `per_billed`.

**Conditions**

- For each row divide `returned_qty` by `conversion_factor` or one, round at quantity precision and multiply by the row rate.
- Only if the sum of these products is strictly below the amount total does the database reference subtract returns per row.
- This subtraction uses the stored factor directly without the earlier fallback or intermediate rounding.
- A linked return instead requests its own settlement percentage for `per_billed`.

**Steps**

1. Sum the delivery amounts.
2. For each row divide `returned_qty` by `conversion_factor` or one, round at quantity precision and multiply by the row rate.
3. Only if the sum of these products is strictly below the amount total does the database reference subtract returns per row.
4. This subtraction uses the stored factor directly without the earlier fallback or intermediate rounding.
5. A linked return instead requests its own settlement percentage for `per_billed`.

**Edge cases**

- This subtraction uses the stored factor directly without the earlier fallback or intermediate rounding.
- A linked return instead requests its own settlement percentage for `per_billed`.

**Formula**

Adjusted reference is amount minus `returned_qty` divided by `conversion_factor` times rate.

**Evidence** [delivery_note.py L678–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L678-L685) `DeliveryNote.update_billing_status`; [stock_controller.py L2030–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2030-L2068) `StockController.update_billing_percentage`

**Tests cited** `TestDeliveryNote.test_return_settled_when_sales_order_is_also_billed_with_update_stock`, `TestDeliveryNote.test_return_settled_again_when_sibling_delivery_is_submitted`

---

<a id="e-stk-rcpt-dlv-400"></a>

### E-STK-RCPT-DLV-400 · Capped parent progress

`calculation` · trigger `called-by:StockController.update_billing_percentage` · applies to Delivery Note · confidence high

If no explicit billing percentage is provided, fetch all child references and billed amounts filtered by parent name and type. Use zero for zero absolute reference total. Otherwise cap each absolute billed amount at its own absolute reference and compute the weighted percentage with native nearest-even rounding to six places. Raise any result at least 99.999999 to 100. Apply values in memory before deriving status and merge the status fields if a status exists. Reuse only the requested fresh target, otherwise fetch lazily. Skip an unchanged write only when `update_modified` is false, otherwise persist with notification and the caller's modification flag.

**Conditions**

- If no explicit billing percentage is provided, fetch all child references and billed amounts filtered by parent name and type.
- Use zero for zero absolute reference total.
- Otherwise cap each absolute billed amount at its own absolute reference and compute the weighted percentage with native nearest-even rounding to six places.
- Apply values in memory before deriving status and merge the status fields if a status exists.
- Reuse only the requested fresh target, otherwise fetch lazily.
- Skip an unchanged write only when `update_modified` is false, otherwise persist with notification and the caller's modification flag.

**Steps**

1. If no explicit billing percentage is provided, fetch all child references and billed amounts filtered by parent name and type.
2. Use zero for zero absolute reference total.
3. Otherwise cap each absolute billed amount at its own absolute reference and compute the weighted percentage with native nearest-even rounding to six places.
4. Raise any result at least 99.999999 to 100.
5. Apply values in memory before deriving status and merge the status fields if a status exists.
6. Reuse only the requested fresh target, otherwise fetch lazily.
7. Skip an unchanged write only when `update_modified` is false, otherwise persist with notification and the caller's modification flag.

**Edge cases**

- If no explicit billing percentage is provided, fetch all child references and billed amounts filtered by parent name and type.
- Use zero for zero absolute reference total.
- Otherwise cap each absolute billed amount at its own absolute reference and compute the weighted percentage with native nearest-even rounding to six places.
- Reuse only the requested fresh target, otherwise fetch lazily.
- Skip an unchanged write only when `update_modified` is false, otherwise persist with notification and the caller's modification flag.

**Formula**

Percentage equals 100 times the sum of capped amounts divided by the sum of absolute references.

**Evidence** [delivery_note.py L678–685](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L678-L685) `DeliveryNote.update_billing_status`; [stock_controller.py L2056–2068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2056-L2068) `StockController.update_billing_percentage`; [status_updater.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L753) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `StatusUpdater.snap_full_percentage`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`; [status_updater.py L787–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L787-L830) `StatusUpdater._update_percent_field`

**Tests cited** `TestDeliveryNote.test_return_settled_when_sales_order_is_also_billed_with_update_stock`, `TestDeliveryNote.test_return_settled_again_when_sibling_delivery_is_submitted`

---

<a id="e-stk-rcpt-dlv-401"></a>

### E-STK-RCPT-DLV-401 · Expand delivery stock rows

`data-model` · trigger `on_submit` · applies to Delivery Note · confidence high

Cache membership in enabled Product Bundles by `new_item_code` for all uncached lines plus the requested code. Replace each matching parent by packed lines matching both `parent_detail_docname` and `parent_item`. Use component quantity directly, its warehouse or the parent warehouse, component unit, bundle, target and incoming rate, and parent identity, references, project and zero valuation allowance. Ordinary rows use their `stock_qty` and own fields. Only cancellation carries direct serial and batch values.

**Conditions**

- Cache membership in enabled Product Bundles by `new_item_code` for all uncached lines plus the requested code.
- Only cancellation carries direct serial and batch values.

**Edge cases**

- Use component quantity directly, its warehouse or the parent warehouse, component unit, bundle, target and incoming rate, and parent identity, references, project and zero valuation allowance.

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L525–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L525-L582) `SellingController.get_item_list`; [selling_controller.py L584–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L584-L610) `SellingController.has_product_bundle`

**Tests cited** `TestDeliveryNote.test_delivery_note_gl_entry_packing_item`, `TestDeliveryNote.test_delivery_of_bundled_items_to_target_warehouse`, `TestDeliveryNote.test_stock_ledger_preview_uses_serial_nos_of_packed_rows`

---

<a id="e-stk-rcpt-dlv-402"></a>

### E-STK-RCPT-DLV-402 · Delivery movement sequence

`posting` · trigger `on_submit` · applies to Delivery Note · confidence high

Refresh reservations and prepare packed bundles before processing the expanded rows. Skip rows unless the cached stock flag equals one and the numeric stock quantity is nonzero. Replace zero conversion with the item and unit conversion or one. With a source, process it before any target for ordinary submission or return cancellation, and after any target for ordinary cancellation or return submission. Pass the entire batch and the negative stock permission, false by default, to posting.

**Conditions**

- Refresh reservations and prepare packed bundles before processing the expanded rows.
- Skip rows unless the cached stock flag equals one and the numeric stock quantity is nonzero.
- Replace zero conversion with the item and unit conversion or one.
- With a source, process it before any target for ordinary submission or return cancellation, and after any target for ordinary cancellation or return submission.

**Steps**

1. Refresh reservations and prepare packed bundles before processing the expanded rows.
2. Skip rows unless the cached stock flag equals one and the numeric stock quantity is nonzero.
3. Replace zero conversion with the item and unit conversion or one.
4. With a source, process it before any target for ordinary submission or return cancellation, and after any target for ordinary cancellation or return submission.
5. Pass the entire batch and the negative stock permission, false by default, to posting.

**Edge cases**

- Skip rows unless the cached stock flag equals one and the numeric stock quantity is nonzero.
- Replace zero conversion with the item and unit conversion or one.
- Pass the entire batch and the negative stock permission, false by default, to posting.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Target warehouse | Source warehouse | Signed stock quantity | Reverse the warehouse order and movements. |

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L862–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L897) `SellingController.update_stock_ledger`

**Tests cited** `TestDeliveryNote.test_delivery_of_bundled_items_to_target_warehouse`, `TestDeliveryNote.test_internal_transfer_carries_the_batch_into_transit`, `TestDeliveryNote.test_internal_transfer_return_carries_the_batch_back`

---

<a id="e-stk-rcpt-dlv-403"></a>

### E-STK-RCPT-DLV-403 · Delivery source leg

`posting` · trigger `on_submit` · applies to Delivery Note · confidence high

Negate the stock quantity rounded at Stock Ledger Entry `actual_qty` precision except for returns without a tracking bundle, target or Packed Item origin, which use the capped return quantity. Carry `incoming_rate` and request rate recalculation for returns. Set the dependency to this detail for ordinary rows with a target. Use the input bundle except on internal cancellation. For internal movements make an inward source package for a submitted return with a bundle, or look up a missing bundle by ledger detail and source warehouse.

**Conditions**

- Negate the stock quantity rounded at Stock Ledger Entry `actual_qty` precision except for returns without a tracking bundle, target or Packed Item origin, which use the capped return quantity.
- Carry `incoming_rate` and request rate recalculation for returns.
- Set the dependency to this detail for ordinary rows with a target.
- Use the input bundle except on internal cancellation.
- For internal movements make an inward source package for a submitted return with a bundle, or look up a missing bundle by ledger detail and source warehouse.

**Steps**

1. Negate the stock quantity rounded at Stock Ledger Entry `actual_qty` precision except for returns without a tracking bundle, target or Packed Item origin, which use the capped return quantity.
2. Carry `incoming_rate` and request rate recalculation for returns.
3. Set the dependency to this detail for ordinary rows with a target.
4. Use the input bundle except on internal cancellation.
5. For internal movements make an inward source package for a submitted return with a bundle, or look up a missing bundle by ledger detail and source warehouse.

**Edge cases**

- For internal movements make an inward source package for a submitted return with a bundle, or look up a missing bundle by ledger detail and source warehouse.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Return source warehouse | Dispatch source warehouse | Negated signed ledger quantity | Use the original source movement for an unbundled simple return. |

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L899–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L899-L945) `SellingController.get_sle_for_source_warehouse`; [selling_controller.py L1712–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1712-L1714) `get_ledger_qty`

**Tests cited** `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_stock_qty`, `TestDeliveryNote.test_returns_of_parts_of_a_delivery_to_another_warehouse_put_back_only_its_stock_qty`, `TestDeliveryNote.test_row_of_a_return_whose_stock_qty_rounds_to_nothing_puts_back_nothing`, `TestDeliveryNote.test_internal_transfer_return_carries_the_batch_back`, `TestDeliveryNote.test_cancel_reverses_a_qty_posted_below_ledger_precision`

---

<a id="e-stk-rcpt-dlv-404"></a>

### E-STK-RCPT-DLV-404 · Delivery target leg

`posting` · trigger `on_submit` · applies to Delivery Note · confidence high

For a target warehouse use the signed quantity rounded at ledger `actual_qty` precision. Only on submission, ordinary movements set `incoming_rate` with recalculation and create an inward transfer package if a bundle exists. A submitted return uses that rate as `outgoing_rate` and depends on the detail when a source exists. Cancellation omits these overrides.

**Conditions**

- For a target warehouse use the signed quantity rounded at ledger `actual_qty` precision.
- Only on submission, ordinary movements set `incoming_rate` with recalculation and create an inward transfer package if a bundle exists.
- A submitted return uses that rate as `outgoing_rate` and depends on the detail when a source exists.

**Steps**

1. For a target warehouse use the signed quantity rounded at ledger `actual_qty` precision.
2. Only on submission, ordinary movements set `incoming_rate` with recalculation and create an inward transfer package if a bundle exists.
3. A submitted return uses that rate as `outgoing_rate` and depends on the detail when a source exists.
4. Cancellation omits these overrides.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Transit warehouse | Return from transit | Signed ledger quantity | Process target in reverse relative order. |

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L947–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L947-L971) `SellingController.get_sle_for_target_warehouse`; [selling_controller.py L1712–1714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1712-L1714) `get_ledger_qty`

**Tests cited** `TestDeliveryNote.test_delivery_of_bundled_items_to_target_warehouse`, `TestDeliveryNote.test_internal_transfer_carries_the_batch_into_transit`, `TestDeliveryNote.test_internal_transfer_return_carries_the_batch_back`

---

<a id="e-stk-rcpt-dlv-405"></a>

### E-STK-RCPT-DLV-405 · Shared accounting gate

`posting` · trigger `called-by:StockController.make_gl_entries` · applies to Delivery Note, Purchase Receipt · confidence high

Reverse by voucher type and name for cancelled documents. The cancellation wrapper cancels exchange journals unless invoked from reposting and only invokes accounting when a matching ledger entry exists. Build an inventory account map only with stock or packed rows and perpetual inventory enabled. Only a submitted document with that map requirement, enabled provisional accounting or a fixed asset row posts new entries. Use supplied entries if nonempty, otherwise derive them, passing the landed cost flag specifically for Purchase Receipt. Forward the repost flag to posting.

**Conditions**

- Reverse by voucher type and name for cancelled documents.
- The cancellation wrapper cancels exchange journals unless invoked from reposting and only invokes accounting when a matching ledger entry exists.
- Build an inventory account map only with stock or packed rows and perpetual inventory enabled.
- Only a submitted document with that map requirement, enabled provisional accounting or a fixed asset row posts new entries.
- Use supplied entries if nonempty, otherwise derive them, passing the landed cost flag specifically for Purchase Receipt.

**Steps**

1. Reverse by voucher type and name for cancelled documents.
2. The cancellation wrapper cancels exchange journals unless invoked from reposting and only invokes accounting when a matching ledger entry exists.
3. Build an inventory account map only with stock or packed rows and perpetual inventory enabled.
4. Only a submitted document with that map requirement, enabled provisional accounting or a fixed asset row posts new entries.
5. Use supplied entries if nonempty, otherwise derive them, passing the landed cost flag specifically for Purchase Receipt.
6. Forward the repost flag to posting.

**Settings**

- Company `enable_provisional_accounting_for_non_stock_items` allows accounting even without a stock map. The schema defaults `enable_provisional_accounting_for_non_stock_items` to disabled.

**Edge cases**

- Use supplied entries if nonempty, otherwise derive them, passing the landed cost flag specifically for Purchase Receipt.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Derived debit accounts | Derived credit accounts | Voucher ledger values | Reverse entries matched by voucher type and name. |

**Evidence** [delivery_note.py L537–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L537-L537) `DeliveryNote.on_submit`; [purchase_receipt.py L417–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L417-L417) `PurchaseReceipt.on_submit`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`; [company.json L795–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L795-L800) `<module>`

**Tests cited** `TestDeliveryNote.test_delivery_note_gl_entry_packing_item`, `TestPurchaseReceipt.test_non_stock_receipt_in_closed_period_can_be_cancelled`

---

<a id="e-stk-rcpt-dlv-406"></a>

### E-STK-RCPT-DLV-406 · Delivery value pair

`posting` · trigger `called-by:StockController.make_gl_entries` · applies to Delivery Note · confidence high

For each voucher detail and corresponding stock movement with an inventory account, require an expense account classified as Profit and Loss even if the target warehouse inventory account replaces it as offset. Debit inventory by the signed stock value change rounded to the cached GL Entry `debit_in_account_currency` precision and debit the offset by its negative. Pass inventory account currency for the first entry. Use row cost center, project from movement then row then document, document remarks or a stock accounting description and opening flag from row then header then No. Accumulate the unrounded change and collect unmapped warehouses once.

**Conditions**

- For each voucher detail and corresponding stock movement with an inventory account, require an expense account classified as Profit and Loss even if the target warehouse inventory account replaces it as offset.
- Pass inventory account currency for the first entry.

**Steps**

1. For each voucher detail and corresponding stock movement with an inventory account, require an expense account classified as Profit and Loss even if the target warehouse inventory account replaces it as offset.
2. Debit inventory by the signed stock value change rounded to the cached GL Entry `debit_in_account_currency` precision and debit the offset by its negative.
3. Pass inventory account currency for the first entry.
4. Use row cost center, project from movement then row then document, document remarks or a stock accounting description and opening flag from row then header then No.
5. Accumulate the unrounded change and collect unmapped warehouses once.

**Refused when**

- Stop for a missing expense account and identify the item row.
- Stop for an expense account outside Profit and Loss and identify the invalid account.

**Edge cases**

- Debit inventory by the signed stock value change rounded to the cached GL Entry `debit_in_account_currency` precision and debit the offset by its negative.
- Use row cost center, project from movement then row then document, document remarks or a stock accounting description and opening flag from row then header then No.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Inventory for increases | Expense or target inventory for increases | Signed rounded stock value difference in company currency | Reverse the voucher pair. |

**Evidence** [delivery_note.py L537–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L537-L537) `DeliveryNote.on_submit`; [stock_controller.py L1011–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1011-L1083) `StockController.get_gl_entries`; [stock_controller.py L1234–1238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1234-L1238) `StockController.get_debit_field_precision`; [stock_controller.py L1324–1354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1324-L1354) `StockController.check_expense_account`

**Tests cited** `TestDeliveryNote.test_delivery_note_gl_entry_packing_item`, `TestDeliveryNote.test_delivery_note_with_cost_center`, `TestDeliveryNote.test_delivery_note_cost_center_with_balance_sheet_account`

---

<a id="e-stk-rcpt-dlv-407"></a>

### E-STK-RCPT-DLV-407 · Internal delivery difference

`posting` · trigger `called-by:StockController.make_gl_entries` · applies to Delivery Note · confidence high

Only for internal movements whose absolute per-detail sum of accounted stock value changes exceeds one unit at the accounting precision, debit the company default expense and credit inventory by the signed sum. Use target inventory for an internal customer or row inventory for an internal supplier, row cost center and row project falling back to the header. After all rows reject unmapped warehouses that have a company. Append additional stock expense entries only when `book_expenses_added_to_stock` is enabled and process the map with its precision and repost context.

**Conditions**

- Only for internal movements whose absolute per-detail sum of accounted stock value changes exceeds one unit at the accounting precision, debit the company default expense and credit inventory by the signed sum.
- Use target inventory for an internal customer or row inventory for an internal supplier, row cost center and row project falling back to the header.
- After all rows reject unmapped warehouses that have a company.
- Append additional stock expense entries only when `book_expenses_added_to_stock` is enabled and process the map with its precision and repost context.

**Steps**

1. Only for internal movements whose absolute per-detail sum of accounted stock value changes exceeds one unit at the accounting precision, debit the company default expense and credit inventory by the signed sum.
2. Use target inventory for an internal customer or row inventory for an internal supplier, row cost center and row project falling back to the header.
3. After all rows reject unmapped warehouses that have a company.
4. Append additional stock expense entries only when `book_expenses_added_to_stock` is enabled and process the map with its precision and repost context.

**Settings**

- Company `default_expense_account` absorbs internal transfer rounding differences. The schema declares no explicit default for `default_expense_account`.

**Refused when**

- If the transfer needs a difference entry and the company lacks its default expense, require configuration of the cost of goods sold account.
- For an unmapped company warehouse require an inventory account on the warehouse or company.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Company expense | Transfer inventory | Signed sum in company currency when absolute value exceeds ten to the negative precision | Reverse with voucher. |

**Evidence** [delivery_note.py L537–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L537-L537) `DeliveryNote.on_submit`; [stock_controller.py L1030–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1030-L1033) `StockController.get_gl_entries`; [stock_controller.py L1085–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1085-L1151) `StockController.get_gl_entries`; [company.json L428–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L428-L436) `<module>`

**Tests cited** `TestDeliveryNote.test_internal_transfer_precision_gle`

---

<a id="e-stk-rcpt-dlv-408"></a>

### E-STK-RCPT-DLV-408 · Repost selection

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Delivery Note, Purchase Receipt · confidence high

For cancellation skip if no stock ledger row exists for voucher type and name, otherwise force a repost. Else proceed only if forced, a locking future movement check succeeds or the queue requires reposting. Carry voucher identity, posting date and time, company, landed cost context and a request to skip unchanged entries for voucher reposting. When `item_based_reposting` applies, create item requests using the voucher identity and the last two flags instead. A forced submitted voucher yielding no item requests creates an accounting request.

**Conditions**

- For cancellation skip if no stock ledger row exists for voucher type and name, otherwise force a repost.
- Else proceed only if forced, a locking future movement check succeeds or the queue requires reposting.
- Carry voucher identity, posting date and time, company, landed cost context and a request to skip unchanged entries for voucher reposting.
- When `item_based_reposting` applies, create item requests using the voucher identity and the last two flags instead.

**Steps**

1. For cancellation skip if no stock ledger row exists for voucher type and name, otherwise force a repost.
2. Else proceed only if forced, a locking future movement check succeeds or the queue requires reposting.
3. Carry voucher identity, posting date and time, company, landed cost context and a request to skip unchanged entries for voucher reposting.
4. When `item_based_reposting` applies, create item requests using the voucher identity and the last two flags instead.
5. A forced submitted voucher yielding no item requests creates an accounting request.

**Settings**

- Stock Reposting Settings `item_based_reposting` switches from voucher to item scheduling. The schema defaults `item_based_reposting` to enabled.

**Edge cases**

- For cancellation skip if no stock ledger row exists for voucher type and name, otherwise force a repost.
- Carry voucher identity, posting date and time, company, landed cost context and a request to skip unchanged entries for voucher reposting.
- When `item_based_reposting` applies, create item requests using the voucher identity and the last two flags instead.
- A forced submitted voucher yielding no item requests creates an accounting request.

**Evidence** [purchase_receipt.py L418–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L418-L418) `PurchaseReceipt.on_submit`; [delivery_note.py L538–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L538-L538) `DeliveryNote.on_submit`; [stock_controller.py L2432–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2432-L2465) `StockController.repost_future_sle_and_gle`; [stock_reposting_settings.json L63–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reposting_settings/stock_reposting_settings.json#L63-L68) `<module>`

**Tests cited** `TestPurchaseReceipt.test_non_stock_receipt_in_closed_period_can_be_cancelled`, `TestPurchaseReceipt.test_stock_receipt_cancel_still_queues_voucher_repost`

---

<a id="e-stk-rcpt-dlv-409"></a>

### E-STK-RCPT-DLV-409 · Delivery project set

`automation` · trigger `on_submit` · applies to Delivery Note · confidence high

The consumption refresh receives the distinct union of header and row projects after excluding null and empty strings. A project appearing on several rows enters only once.

**Conditions**

- The consumption refresh receives the distinct union of header and row projects after excluding null and empty strings.
- A project appearing on several rows enters only once.

**Steps**

1. The consumption refresh receives the distinct union of header and row projects after excluding null and empty strings.
2. A project appearing on several rows enters only once.

**Edge cases**

- The consumption refresh receives the distinct union of header and row projects after excluding null and empty strings.

**Evidence** [delivery_note.py L539–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L539-L539) `DeliveryNote.on_submit`; [stock_controller.py L2467–2471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2467-L2471) `StockController.update_project_consumed_material_cost`

---

<a id="e-stk-rcpt-dlv-410"></a>

### E-STK-RCPT-DLV-410 · Accepted stock and return reversal

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Delivery Note, Purchase Receipt · confidence high

Ordinary receipts and receipts with an accepted bundle use converted accepted quantity rounded to `stock_qty` precision. Unbundled receipt returns and simple delivery returns without target, bundle or packed row use the remaining balance if available, otherwise the same rounded conversion. On cancellation of such returns instead use the active ledger `actual_qty` for this detail and warehouse with negative movement for a receipt or positive for a delivery. Multiply it by one for a receipt or negative one for a delivery. A missing movement gives zero.

**Conditions**

- Ordinary receipts and receipts with an accepted bundle use converted accepted quantity rounded to `stock_qty` precision.
- Unbundled receipt returns and simple delivery returns without target, bundle or packed row use the remaining balance if available, otherwise the same rounded conversion.
- On cancellation of such returns instead use the active ledger `actual_qty` for this detail and warehouse with negative movement for a receipt or positive for a delivery.
- Multiply it by one for a receipt or negative one for a delivery.

**Steps**

1. Ordinary receipts and receipts with an accepted bundle use converted accepted quantity rounded to `stock_qty` precision.
2. Unbundled receipt returns and simple delivery returns without target, bundle or packed row use the remaining balance if available, otherwise the same rounded conversion.
3. On cancellation of such returns instead use the active ledger `actual_qty` for this detail and warehouse with negative movement for a receipt or positive for a delivery.
4. Multiply it by one for a receipt or negative one for a delivery.
5. A missing movement gives zero.

**Edge cases**

- Unbundled receipt returns and simple delivery returns without target, bundle or packed row use the remaining balance if available, otherwise the same rounded conversion.
- On cancellation of such returns instead use the active ledger `actual_qty` for this detail and warehouse with negative movement for a receipt or positive for a delivery.
- Multiply it by one for a receipt or negative one for a delivery.
- A missing movement gives zero.

**Formula**

Converted quantity equals qty times `conversion_factor` rounded at `stock_qty` precision.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1425–1432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1425-L1432) `BuyingController.get_accepted_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L932–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L932-L945) `SellingController.get_source_warehouse_ledger_qty`; [stock_controller.py L1449–1462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1449-L1462) `StockController.get_return_stock_qty`; [stock_controller.py L1544–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1544-L1565) `StockController.get_posted_return_qty`

**Tests cited** `TestDeliveryNote.test_cancel_reverses_a_qty_posted_below_ledger_precision`, `TestPurchaseReceipt.test_last_return_of_parts_of_a_receipt_takes_back_what_is_left`, `TestPurchaseReceipt.test_rows_of_one_return_of_parts_of_a_receipt_take_back_only_its_stock_qty`

---

<a id="e-stk-rcpt-dlv-411"></a>

### E-STK-RCPT-DLV-411 · Remaining stock for partial returns

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Delivery Note, Purchase Receipt · confidence high

For a linked original row, fetch the submitted original and submitted children referring to it outside this parent. Include the parent stock switch where supported. For receipts consider only this warehouse, for sales all warehouses on these rows and earlier same-reference rows of this return. Group active ledger quantities by detail across those warehouses. Absent original reference or original movement disables the cap. Sum the postings with receipt sign positive and delivery sign reversed, round at `stock_qty` precision and floor at zero. Separately sum unrounded converted signed accepted and rejected quantities where their respective warehouses qualify, skipping parents that do not move stock.

**Conditions**

- For a linked original row, fetch the submitted original and submitted children referring to it outside this parent.
- Include the parent stock switch where supported.
- For receipts consider only this warehouse, for sales all warehouses on these rows and earlier same-reference rows of this return.
- Sum the postings with receipt sign positive and delivery sign reversed, round at `stock_qty` precision and floor at zero.
- Separately sum unrounded converted signed accepted and rejected quantities where their respective warehouses qualify, skipping parents that do not move stock.

**Steps**

1. For a linked original row, fetch the submitted original and submitted children referring to it outside this parent.
2. Include the parent stock switch where supported.
3. For receipts consider only this warehouse, for sales all warehouses on these rows and earlier same-reference rows of this return.
4. Group active ledger quantities by detail across those warehouses.
5. Absent original reference or original movement disables the cap.
6. Sum the postings with receipt sign positive and delivery sign reversed, round at `stock_qty` precision and floor at zero.
7. Separately sum unrounded converted signed accepted and rejected quantities where their respective warehouses qualify, skipping parents that do not move stock.

**Edge cases**

- Absent original reference or original movement disables the cap.
- Sum the postings with receipt sign positive and delivery sign reversed, round at `stock_qty` precision and floor at zero.

**Formula**

Unrounded balance sums applicable signed quantities times each row's `conversion_factor`.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [stock_controller.py L1479–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1479-L1542) `StockController.get_row_left_to_return`; [stock_controller.py L1559–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1559-L1565) `StockController.posts_stock_ledger_entry`; [buying_controller.py L2262–2273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2262-L2273) `get_posted_stock_qty_by_row`; [selling_controller.py L895–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L895-L897) `SellingController.posts_stock_ledger_entry`

**Tests cited** `TestDeliveryNote.test_returns_of_parts_of_a_delivery_add_up_to_its_stock_qty`, `TestDeliveryNote.test_returns_of_parts_of_a_delivery_to_another_warehouse_put_back_only_its_stock_qty`, `TestPurchaseReceipt.test_last_return_of_parts_of_a_receipt_takes_back_what_is_left`, `TestPurchaseReceipt.test_return_takes_back_nothing_once_returns_took_all_its_receipt_row_put_in`

---

<a id="e-stk-rcpt-dlv-412"></a>

### E-STK-RCPT-DLV-412 · Consume the last stock fraction

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Delivery Note, Purchase Receipt · confidence high

Replay earlier rows with smaller index against the same original and an included warehouse before the current row. Earlier nonposting rows only add signed converted demand to the unrounded balance. For each posting row add its signed unrounded conversion, then test that balance at `stock_qty` precision. If nonpositive take the negative of the entire remaining posted balance. Otherwise take the larger of the signed rounded conversion and the negative posted balance. Add that result to the posted balance and round it at the row precision before the next row.

**Conditions**

- Replay earlier rows with smaller index against the same original and an included warehouse before the current row.
- Earlier nonposting rows only add signed converted demand to the unrounded balance.
- For each posting row add its signed unrounded conversion, then test that balance at `stock_qty` precision.
- If nonpositive take the negative of the entire remaining posted balance.
- Otherwise take the larger of the signed rounded conversion and the negative posted balance.
- Add that result to the posted balance and round it at the row precision before the next row.

**Steps**

1. Replay earlier rows with smaller index against the same original and an included warehouse before the current row.
2. Earlier nonposting rows only add signed converted demand to the unrounded balance.
3. For each posting row add its signed unrounded conversion, then test that balance at `stock_qty` precision.
4. If nonpositive take the negative of the entire remaining posted balance.
5. Otherwise take the larger of the signed rounded conversion and the negative posted balance.
6. Add that result to the posted balance and round it at the row precision before the next row.

**Edge cases**

- If nonpositive take the negative of the entire remaining posted balance.
- Otherwise take the larger of the signed rounded conversion and the negative posted balance.

**Formula**

Taken quantity is negative remaining stock at exhaustion, otherwise the maximum of rounded demand and negative remaining stock.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [stock_controller.py L1464–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1464-L1477) `StockController.take_from_row_left_to_return`; [stock_controller.py L1511–1542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1511-L1542) `StockController.get_row_left_to_return`; [stock_controller.py L1559–1561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1559-L1561) `StockController.posts_stock_ledger_entry`; [selling_controller.py L895–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L895-L897) `SellingController.posts_stock_ledger_entry`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Tests cited** `TestDeliveryNote.test_row_of_a_return_whose_stock_qty_rounds_to_nothing_puts_back_nothing`, `TestPurchaseReceipt.test_rows_of_one_return_of_parts_of_a_receipt_take_back_only_its_stock_qty`, `TestPurchaseReceipt.test_rows_of_one_return_of_parts_of_a_receipt_take_what_is_left_in_turn`, `TestPurchaseReceipt.test_return_takes_back_nothing_once_returns_took_all_its_receipt_row_put_in`

---

<a id="e-stk-rcpt-dlv-413"></a>

### E-STK-RCPT-DLV-413 · Source warehouse quantity

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

Start from accepted stock. For an internal receipt whose rejected conversion rounds to nonzero stock, round the combined accepted and rejected conversion instead unless only the accepted bundle exists. Apply a transit cap only to internal receipts with neither bundle and a delivery row link, or a receipt row link for returns. On cancellation negate the earliest active `actual_qty` by creation for this detail and source warehouse, outward for normal receipts and inward for returns, falling back to the computed quantity. When reposting prefer the negative of the earliest such cancelled movement if nonzero. Otherwise only positive remaining capacity limits the quantity.

**Conditions**

- For an internal receipt whose rejected conversion rounds to nonzero stock, round the combined accepted and rejected conversion instead unless only the accepted bundle exists.
- Apply a transit cap only to internal receipts with neither bundle and a delivery row link, or a receipt row link for returns.
- On cancellation negate the earliest active `actual_qty` by creation for this detail and source warehouse, outward for normal receipts and inward for returns, falling back to the computed quantity.
- When reposting prefer the negative of the earliest such cancelled movement if nonzero.
- Otherwise only positive remaining capacity limits the quantity.

**Steps**

1. Start from accepted stock.
2. For an internal receipt whose rejected conversion rounds to nonzero stock, round the combined accepted and rejected conversion instead unless only the accepted bundle exists.
3. Apply a transit cap only to internal receipts with neither bundle and a delivery row link, or a receipt row link for returns.
4. On cancellation negate the earliest active `actual_qty` by creation for this detail and source warehouse, outward for normal receipts and inward for returns, falling back to the computed quantity.
5. When reposting prefer the negative of the earliest such cancelled movement if nonzero.
6. Otherwise only positive remaining capacity limits the quantity.

**Edge cases**

- For an internal receipt whose rejected conversion rounds to nonzero stock, round the combined accepted and rejected conversion instead unless only the accepted bundle exists.
- When reposting prefer the negative of the earliest such cancelled movement if nonzero.
- Otherwise only positive remaining capacity limits the quantity.

**Formula**

For positive capacity take the smaller of demand and capacity for receipts and the larger of signed demand and negative capacity for returns.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1414–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1414-L1423) `BuyingController.is_internal_receipt`; [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L1434–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1434-L1467) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1556–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1556-L1569) `BuyingController.get_posted_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_rejected_qty_leaves_in_transit_warehouse`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_landed_cost_keeps_what_internal_pr_took_out_of_transit`

---

<a id="e-stk-rcpt-dlv-414"></a>

### E-STK-RCPT-DLV-414 · Transit return ceiling

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

For a capped internal receipt return, select other rows referring to its original receipt item outside the current parent. In the source warehouse sum active negative movements of the original and active positive movements for those other rows. Negate the sum rounded to `stock_qty` precision. A nonpositive result leaves the requested quantity unchanged.

**Conditions**

- For a capped internal receipt return, select other rows referring to its original receipt item outside the current parent.
- In the source warehouse sum active negative movements of the original and active positive movements for those other rows.

**Steps**

1. For a capped internal receipt return, select other rows referring to its original receipt item outside the current parent.
2. In the source warehouse sum active negative movements of the original and active positive movements for those other rows.
3. Negate the sum rounded to `stock_qty` precision.
4. A nonpositive result leaves the requested quantity unchanged.

**Edge cases**

- In the source warehouse sum active negative movements of the original and active positive movements for those other rows.
- A nonpositive result leaves the requested quantity unchanged.

**Formula**

Return quantity is at least the negative of the positive ceiling.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1451–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1451-L1456) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1469–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1469-L1496) `BuyingController.get_qty_left_to_return`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_returns_put_back_only_what_the_receipts_took`

---

<a id="e-stk-rcpt-dlv-415"></a>

### E-STK-RCPT-DLV-415 · Transit receipt ceiling

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

Use the earliest positive active ledger quantity by creation for the delivery detail at the source. Without it leave demand unchanged. Select other receipt rows by delivery detail outside this parent and take submitted rows among them and their submitted returns. Add their unrounded combined accepted and rejected conversions to this row's corresponding conversion. If that sum rounded to `stock_qty` precision exceeds the delivery, allow the full demand. Otherwise add the other rows' active signed source movements to the delivery and round at that precision. Only a positive result caps demand.

**Conditions**

- Use the earliest positive active ledger quantity by creation for the delivery detail at the source.
- Without it leave demand unchanged.
- If that sum rounded to `stock_qty` precision exceeds the delivery, allow the full demand.
- Otherwise add the other rows' active signed source movements to the delivery and round at that precision.
- Only a positive result caps demand.

**Steps**

1. Use the earliest positive active ledger quantity by creation for the delivery detail at the source.
2. Without it leave demand unchanged.
3. Select other receipt rows by delivery detail outside this parent and take submitted rows among them and their submitted returns.
4. Add their unrounded combined accepted and rejected conversions to this row's corresponding conversion.
5. If that sum rounded to `stock_qty` precision exceeds the delivery, allow the full demand.
6. Otherwise add the other rows' active signed source movements to the delivery and round at that precision.
7. Only a positive result caps demand.

**Edge cases**

- Without it leave demand unchanged.
- Otherwise add the other rows' active signed source movements to the delivery and round at that precision.

**Formula**

Capacity equals `delivered_qty` plus `taken_qty` rounded at stock precision.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1455–1456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1455-L1456) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1498–1554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1498-L1554) `BuyingController.get_qty_left_in_transit`; [buying_controller.py L1556–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1556-L1569) `BuyingController.get_posted_qty`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_partial_receipts_take_only_the_delivered_stock_qty_out_of_transit`, `TestPurchaseReceipt.test_internal_transfer_receipt_after_a_return_takes_what_the_return_put_back`, `TestPurchaseReceipt.test_internal_transfer_over_receipt_takes_its_own_stock_qty_out_of_transit`

---

<a id="e-stk-rcpt-dlv-416"></a>

### E-STK-RCPT-DLV-416 · Transit stock sequence

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

Update ordered and reserved quantities first and process only stock items. Require nonzero source quantity and either an accepted warehouse or zero accepted stock for the source and accepted movements. With `from_warehouse`, post its negated source quantity first on ordinary submission or return cancellation, using row rate as outgoing rate, recalculation and a dependency on this detail. Internal return cancellation looks up the source bundle by detail and warehouse. For ordinary cancellation or return submission defer the source leg until after rejections, request recalculation and use the return rate as incoming rate for internal returns. For internal cancellation recover the submitted package from the source if a rejected bundle exists and the accepted warehouse otherwise.

**Conditions**

- Update ordered and reserved quantities first and process only stock items.
- Require nonzero source quantity and either an accepted warehouse or zero accepted stock for the source and accepted movements.
- With `from_warehouse`, post its negated source quantity first on ordinary submission or return cancellation, using row rate as outgoing rate, recalculation and a dependency on this detail.
- For ordinary cancellation or return submission defer the source leg until after rejections, request recalculation and use the return rate as incoming rate for internal returns.
- For internal cancellation recover the submitted package from the source if a rejected bundle exists and the accepted warehouse otherwise.

**Steps**

1. Update ordered and reserved quantities first and process only stock items.
2. Require nonzero source quantity and either an accepted warehouse or zero accepted stock for the source and accepted movements.
3. With `from_warehouse`, post its negated source quantity first on ordinary submission or return cancellation, using row rate as outgoing rate, recalculation and a dependency on this detail.
4. Internal return cancellation looks up the source bundle by detail and warehouse.
5. For ordinary cancellation or return submission defer the source leg until after rejections, request recalculation and use the return rate as incoming rate for internal returns.
6. For internal cancellation recover the submitted package from the source if a rejected bundle exists and the accepted warehouse otherwise.

**Edge cases**

- Require nonzero source quantity and either an accepted warehouse or zero accepted stock for the source and accepted movements.
- For internal cancellation recover the submitted package from the source if a rejected bundle exists and the accepted warehouse otherwise.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Receiving warehouse | Transit warehouse | Signed source quantity, with rate recalculation | Reverse order and retrieve submitted tracking data. |

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1679–1736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1679-L1736) `BuyingController.update_stock_ledger`; [buying_controller.py L1764–1792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1764-L1792) `BuyingController.update_stock_ledger`; [buying_controller.py L1810–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1810-L1820) `BuyingController.update_stock_ledger`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_rejected_qty_leaves_in_transit_warehouse`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_internal_transfer_returns_put_back_only_what_the_receipts_took`

---

<a id="e-stk-rcpt-dlv-417"></a>

### E-STK-RCPT-DLV-417 · Accepted movement rate

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

For a stock row with nonzero source demand and an accepted warehouse or zero accepted demand, create a signed accepted movement. Request an inward package except on cancellation, which requests outward. Ordinary receipts use `valuation_rate` as incoming rate and recalculate for a source warehouse or subcontracting with a bill of materials or `fg_item`. Returns override the bundle with the row bundle, recalculate and use zero outgoing rate when serial-specific valuation is disabled, otherwise request the rate for the returned item against its original. Set the return dependency when there is a source warehouse.

**Conditions**

- For a stock row with nonzero source demand and an accepted warehouse or zero accepted demand, create a signed accepted movement.
- Request an inward package except on cancellation, which requests outward.
- Ordinary receipts use `valuation_rate` as incoming rate and recalculate for a source warehouse or subcontracting with a bill of materials or `fg_item`.
- Returns override the bundle with the row bundle, recalculate and use zero outgoing rate when serial-specific valuation is disabled, otherwise request the rate for the returned item against its original.
- Set the return dependency when there is a source warehouse.

**Steps**

1. For a stock row with nonzero source demand and an accepted warehouse or zero accepted demand, create a signed accepted movement.
2. Request an inward package except on cancellation, which requests outward.
3. Ordinary receipts use `valuation_rate` as incoming rate and recalculate for a source warehouse or subcontracting with a bill of materials or `fg_item`.
4. Returns override the bundle with the row bundle, recalculate and use zero outgoing rate when serial-specific valuation is disabled, otherwise request the rate for the returned item against its original.
5. Set the return dependency when there is a source warehouse.

**Edge cases**

- For a stock row with nonzero source demand and an accepted warehouse or zero accepted demand, create a signed accepted movement.
- Returns override the bundle with the row bundle, recalculate and use zero outgoing rate when serial-specific valuation is disabled, otherwise request the rate for the returned item against its original.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Accepted stock | Accepted returns | Accepted stock units at the applicable rate | Use outward package context on cancellation. |

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1683–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1694) `BuyingController.update_stock_ledger`; [buying_controller.py L1723–1762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1723-L1762) `BuyingController.update_stock_ledger`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_last_return_of_parts_of_a_receipt_takes_back_what_is_left`

---

<a id="e-stk-rcpt-dlv-418"></a>

### E-STK-RCPT-DLV-418 · Rejected stock price

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

For Purchase Receipt value rejected material when the cached detail has a source warehouse or `set_valuation_rate_for_rejected_materials` is enabled. Otherwise use zero. If valued, use `valuation_rate` for internal transfers or zero accepted quantity. Use the base net rate per stock unit for other valued rejections. The additional rejected billing switch applies only to Purchase Invoice outside the transit exception.

**Conditions**

- For Purchase Receipt value rejected material when the cached detail has a source warehouse or `set_valuation_rate_for_rejected_materials` is enabled.
- Otherwise use zero.
- If valued, use `valuation_rate` for internal transfers or zero accepted quantity.
- Use the base net rate per stock unit for other valued rejections.
- The additional rejected billing switch applies only to Purchase Invoice outside the transit exception.

**Steps**

1. For Purchase Receipt value rejected material when the cached detail has a source warehouse or `set_valuation_rate_for_rejected_materials` is enabled.
2. Otherwise use zero.
3. If valued, use `valuation_rate` for internal transfers or zero accepted quantity.
4. Use the base net rate per stock unit for other valued rejections.
5. The additional rejected billing switch applies only to Purchase Invoice outside the transit exception.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` enables value outside transit. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled.

**Edge cases**

- Otherwise use zero.
- If valued, use `valuation_rate` for internal transfers or zero accepted quantity.

**Formula**

Ordinary mixed receipt rate equals `base_net_rate` divided by `conversion_factor` or by one when the factor is zero.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1017–1024](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1017-L1024) `BuyingController.get_rejected_valuation_rate`; [buying_settings.py L77–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L100) `is_rejected_material_valued`; [buying_settings.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L247-L254) `<module>`

**Tests cited** `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`

---

<a id="e-stk-rcpt-dlv-419"></a>

### E-STK-RCPT-DLV-419 · Separate rejection movement

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

For every stock row with nonzero numeric `rejected_qty` append a movement against `rejected_warehouse` with its rejected bundle even when accepted posting was skipped. Use the rejected price on the incoming side for receipts and outgoing side for returns, leaving the opposite rate zero. Append any deferred source movement next. After all rows add supplier warehouse entries for the old subcontracting flow only, then submit the batch with the negative stock and landed cost flags.

**Conditions**

- For every stock row with nonzero numeric `rejected_qty` append a movement against `rejected_warehouse` with its rejected bundle even when accepted posting was skipped.
- Use the rejected price on the incoming side for receipts and outgoing side for returns, leaving the opposite rate zero.
- After all rows add supplier warehouse entries for the old subcontracting flow only, then submit the batch with the negative stock and landed cost flags.

**Steps**

1. For every stock row with nonzero numeric `rejected_qty` append a movement against `rejected_warehouse` with its rejected bundle even when accepted posting was skipped.
2. Use the rejected price on the incoming side for receipts and outgoing side for returns, leaving the opposite rate zero.
3. Append any deferred source movement next.
4. After all rows add supplier warehouse entries for the old subcontracting flow only, then submit the batch with the negative stock and landed cost flags.

**Edge cases**

- Use the rejected price on the incoming side for receipts and outgoing side for returns, leaving the opposite rate zero.
- After all rows add supplier warehouse entries for the old subcontracting flow only, then submit the batch with the negative stock and landed cost flags.

**Formula**

Rejected movement equals `rejected_qty` times `conversion_factor` rounded at `stock_qty` precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Rejected warehouse | Return from rejected warehouse | Converted rejected quantity at rejected price | Reverse along with the receipt. |

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1683–1688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1688) `BuyingController.update_stock_ledger`; [buying_controller.py L1794–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1794-L1820) `BuyingController.update_stock_ledger`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`

**Tests cited** `TestPurchaseReceipt.test_internal_transfer_pr_rejected_qty_leaves_in_transit_warehouse`, `TestPurchaseReceipt.test_internal_transfer_pr_with_every_unit_rejected`, `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`

---

<a id="e-stk-rcpt-dlv-420"></a>

### E-STK-RCPT-DLV-420 · Aggregate landed costs by detail

`calculation` · trigger `called-by:LandedCostVoucher.update_landed_cost` · applies to Landed Cost Voucher · confidence high

Sum `applicable_charges` and take the maximum cost center for submitted Landed Cost Item rows matching the receipt name. Group by `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise. Assign each receipt line its group sum or zero. Only when its cost center is empty and the aggregate supplies one, write that center directly. The query does not separately restrict receipt type.

**Conditions**

- Sum `applicable_charges` and take the maximum cost center for submitted Landed Cost Item rows matching the receipt name.
- Group by `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.
- Only when its cost center is empty and the aggregate supplies one, write that center directly.

**Steps**

1. Sum `applicable_charges` and take the maximum cost center for submitted Landed Cost Item rows matching the receipt name.
2. Group by `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.
3. Assign each receipt line its group sum or zero.
4. Only when its cost center is empty and the aggregate supplies one, write that center directly.
5. The query does not separately restrict receipt type.

**Edge cases**

- Group by `stock_entry_item` for Stock Entry and `purchase_receipt_item` otherwise.
- Assign each receipt line its group sum or zero.
- Only when its cost center is empty and the aggregate supplies one, write that center directly.

**Formula**

Each `landed_cost_voucher_amount` is the sum for that detail across submitted cost rows.

**Evidence** [landed_cost_voucher.py L515–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L515-L525) `LandedCostVoucher.update_landed_cost`; [stock_controller.py L1604–1625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1604-L1625) `StockController.set_landed_cost_voucher_amount`

**Tests cited** `TestPurchaseReceipt.test_landed_cost_keeps_what_internal_pr_took_out_of_transit`

---

<a id="e-stk-rcpt-dlv-421"></a>

### E-STK-RCPT-DLV-421 · Net valuation taxes

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to Purchase Receipt · confidence high

Only Valuation and Valuation and Total taxes participate. Deduct reverses the sign of the discounted base charge. Pool On Net Total charges and retain each account and sign. For a coded row with accepted or rejected quantity before the position corresponding to the maximum row index, parse its tax rate map, default missing rates to zero and ignore `NOT_APPLICABLE_TAX`. Subtract the row result from the pool even for services. At the last position take the remainder instead.

**Conditions**

- Only Valuation and Valuation and Total taxes participate.
- For a coded row with accepted or rejected quantity before the position corresponding to the maximum row index, parse its tax rate map, default missing rates to zero and ignore `NOT_APPLICABLE_TAX`.
- Subtract the row result from the pool even for services.

**Steps**

1. Only Valuation and Valuation and Total taxes participate.
2. Deduct reverses the sign of the discounted base charge.
3. Pool On Net Total charges and retain each account and sign.
4. For a coded row with accepted or rejected quantity before the position corresponding to the maximum row index, parse its tax rate map, default missing rates to zero and ignore `NOT_APPLICABLE_TAX`.
5. Subtract the row result from the pool even for services.
6. At the last position take the remainder instead.

**Edge cases**

- For a coded row with accepted or rejected quantity before the position corresponding to the maximum row index, parse its tax rate map, default missing rates to zero and ignore `NOT_APPLICABLE_TAX`.
- At the last position take the remainder instead.

**Formula**

Sum each signed rate times `base_net_amount` divided by 100, substituting qty times `sales_incoming_rate` for the base amount when that rate is present.

**Evidence** [purchase_receipt.py L1815–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1819) `adjust_incoming_rate_for_pr`; [buying_controller.py L1043–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1043-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1061-L1076) `BuyingController.get_item_tax_amount`; [buying_controller.py L924–938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L924-L938) `BuyingController.update_valuation_rate`

**Tests cited** `TestPurchaseReceipt.test_deduct_valuation_tax_on_net_total_for_multiple_items`

---

<a id="e-stk-rcpt-dlv-422"></a>

### E-STK-RCPT-DLV-422 · Tax allocation populations

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to Purchase Receipt · confidence high

Among valuation charges outside the net pool, spread each Actual charge marked `allocate_full_amount_to_stock_items` only over coded stock and asset rows. On Item Quantity uses the signed row tax amounts, as do previous-row charges with `allocate_by_item_wise_tax` enabled and nonzero discounted base tax. Prefer live tax details by tax index and item index, otherwise map saved tax and item row names back to item indices. Add these amounts by index to the spreads. Spread remaining charges individually across all coded items.

**Conditions**

- Among valuation charges outside the net pool, spread each Actual charge marked `allocate_full_amount_to_stock_items` only over coded stock and asset rows.
- On Item Quantity uses the signed row tax amounts, as do previous-row charges with `allocate_by_item_wise_tax` enabled and nonzero discounted base tax.
- Prefer live tax details by tax index and item index, otherwise map saved tax and item row names back to item indices.

**Steps**

1. Among valuation charges outside the net pool, spread each Actual charge marked `allocate_full_amount_to_stock_items` only over coded stock and asset rows.
2. On Item Quantity uses the signed row tax amounts, as do previous-row charges with `allocate_by_item_wise_tax` enabled and nonzero discounted base tax.
3. Prefer live tax details by tax index and item index, otherwise map saved tax and item row names back to item indices.
4. Add these amounts by index to the spreads.
5. Spread remaining charges individually across all coded items.

**Edge cases**

- Prefer live tax details by tax index and item index, otherwise map saved tax and item row names back to item indices.

**Formula**

The allocated charge for each index is the sum of separate spreads and matching item tax amounts.

**Evidence** [purchase_receipt.py L1815–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1819) `adjust_incoming_rate_for_pr`; [buying_controller.py L1043–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1043-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1078–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1102) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L1104–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1104-L1119) `BuyingController.get_item_wise_tax_amounts`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `is_valued_by_item_wise_tax`

**Tests cited** `TestPurchaseReceipt.test_valuation_tax_distribution_with_non_stock_item`, `TestPurchaseReceipt.test_full_actual_charge_capitalized_on_stock_items_only`, `TestPurchaseReceipt.test_actual_charge_distribution_with_both_allocation_modes`, `TestPurchaseReceipt.test_multiple_actual_charges_per_item_matches_gl_per_account`

---

<a id="e-stk-rcpt-dlv-423"></a>

### E-STK-RCPT-DLV-423 · Valuation charge residual

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to Purchase Receipt · confidence high

Skip empty populations and zero charges. Weight by `base_net_amount` unless its sum is zero, then by quantity. Only for external Purchase Receipts with rejected valuation enabled, substitute `rejected_qty` on zero accepted rows except returns linked to originals with accepted quantity or zero item tax. Resolve those exceptions by original detail name. Skip a zero total basis and ignore zero weights. Round each share at its `item_tax_amount` precision, subtract it from the remainder and give the last weighted row the remainder rounded at its precision.

**Conditions**

- Skip empty populations and zero charges.
- Weight by `base_net_amount` unless its sum is zero, then by quantity.
- Only for external Purchase Receipts with rejected valuation enabled, substitute `rejected_qty` on zero accepted rows except returns linked to originals with accepted quantity or zero item tax.
- Skip a zero total basis and ignore zero weights.

**Steps**

1. Skip empty populations and zero charges.
2. Weight by `base_net_amount` unless its sum is zero, then by quantity.
3. Only for external Purchase Receipts with rejected valuation enabled, substitute `rejected_qty` on zero accepted rows except returns linked to originals with accepted quantity or zero item tax.
4. Resolve those exceptions by original detail name.
5. Skip a zero total basis and ignore zero weights.
6. Round each share at its `item_tax_amount` precision, subtract it from the remainder and give the last weighted row the remainder rounded at its precision.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` can enable rejected quantity as the fallback weight. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled.

**Edge cases**

- Skip empty populations and zero charges.
- Weight by `base_net_amount` unless its sum is zero, then by quantity.
- Only for external Purchase Receipts with rejected valuation enabled, substitute `rejected_qty` on zero accepted rows except returns linked to originals with accepted quantity or zero item tax.
- Skip a zero total basis and ignore zero weights.

**Formula**

Before the last row, share equals row basis divided by total basis times signed charge.

**Evidence** [purchase_receipt.py L1815–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1819) `adjust_incoming_rate_for_pr`; [buying_controller.py L1121–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1147) `BuyingController._spread_charge_over_items`; [buying_controller.py L1149–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1149-L1165) `BuyingController.get_chargeable_qty`; [buying_controller.py L1167–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1167-L1174) `BuyingController.get_uncharged_receipt_rows`; [buying_settings.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L247-L254) `<module>`

**Tests cited** `TestPurchaseReceipt.test_return_reverses_only_the_actual_valuation_charge_it_carried`, `TestPurchaseReceipt.test_valuation_charge_on_receipt_with_only_rejected_qty`, `TestPurchaseReceipt.test_return_of_rejected_qty_leaves_out_the_accepted_valuation_charge`, `TestPurchaseReceipt.test_return_of_rejected_only_row_leaves_out_the_charge_of_other_rows`, `TestPurchaseReceipt.test_valuation_charge_remainder_skips_rows_without_a_share`

---

<a id="e-stk-rcpt-dlv-424"></a>

### E-STK-RCPT-DLV-424 · Receipt valuation rate

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to Purchase Receipt · confidence high

Reset valuation to zero for missing item code, no accepted or rejected quantity, or a service. For stock or assets round the net tax share plus the other allocated charges at `item_tax_amount` precision, round row floats except `conversion_factor` and replace a zero factor from the item unit lookup or one. Start from `base_net_amount`, replacing it when `sales_incoming_rate` exists by rounded converted accepted stock times that rate divided by the factor, using rejects for an internal receipt with zero accepted units. If still zero and rejected valuation is enabled use `rejected_qty` times `base_net_rate`. Divide the adjusted value by rounded converted accepted quantity, falling back to rounded converted rejects then unrounded converted accepted quantity. Run the regional adjustment after all rows and persist each item in these repricing paths.

**Conditions**

- Reset valuation to zero for missing item code, no accepted or rejected quantity, or a service.
- For stock or assets round the net tax share plus the other allocated charges at `item_tax_amount` precision, round row floats except `conversion_factor` and replace a zero factor from the item unit lookup or one.
- Start from `base_net_amount`, replacing it when `sales_incoming_rate` exists by rounded converted accepted stock times that rate divided by the factor, using rejects for an internal receipt with zero accepted units.
- If still zero and rejected valuation is enabled use `rejected_qty` times `base_net_rate`.
- Run the regional adjustment after all rows and persist each item in these repricing paths.

**Steps**

1. Reset valuation to zero for missing item code, no accepted or rejected quantity, or a service.
2. For stock or assets round the net tax share plus the other allocated charges at `item_tax_amount` precision, round row floats except `conversion_factor` and replace a zero factor from the item unit lookup or one.
3. Start from `base_net_amount`, replacing it when `sales_incoming_rate` exists by rounded converted accepted stock times that rate divided by the factor, using rejects for an internal receipt with zero accepted units.
4. If still zero and rejected valuation is enabled use `rejected_qty` times `base_net_rate`.
5. Divide the adjusted value by rounded converted accepted quantity, falling back to rounded converted rejects then unrounded converted accepted quantity.
6. Run the regional adjustment after all rows and persist each item in these repricing paths.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` controls the rejected base fallback. The schema defaults `set_valuation_rate_for_rejected_materials` to disabled.

**Edge cases**

- Reset valuation to zero for missing item code, no accepted or rejected quantity, or a service.
- For stock or assets round the net tax share plus the other allocated charges at `item_tax_amount` precision, round row floats except `conversion_factor` and replace a zero factor from the item unit lookup or one.
- Start from `base_net_amount`, replacing it when `sales_incoming_rate` exists by rounded converted accepted stock times that rate divided by the factor, using rejects for an internal receipt with zero accepted units.
- If still zero and rejected valuation is enabled use `rejected_qty` times `base_net_rate`.

**Porting notes**

- A zero final denominator has no additional protection in this division.

**Formula**

The numerator is the starting value plus `item_tax_amount` plus `landed_cost_voucher_amount` plus `amount_difference_with_purchase_invoice`, replacing the difference with refreshed `rm_supp_cost` under the old subcontracting flow.

**Evidence** [purchase_receipt.py L1815–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1815-L1819) `adjust_incoming_rate_for_pr`; [landed_cost_voucher.py L515–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L515-L525) `LandedCostVoucher.update_landed_cost`; [buying_controller.py L902–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L950) `BuyingController.update_valuation_rate`; [buying_controller.py L952–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L952-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L1408–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1415) `BuyingController.get_internal_transfer_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`; [buying_settings.json L247–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L247-L254) `<module>`

**Tests cited** `TestPurchaseReceipt.test_landed_cost_keeps_what_internal_pr_took_out_of_transit`, `TestPurchaseReceipt.test_valuation_rate_for_rejected_materials`

---

<a id="e-stk-rcpt-dlv-425"></a>

### E-STK-RCPT-DLV-425 · Inspection timing at stock validation

`validation` · trigger `validate` · applies to Quality Inspection, Delivery Note, Purchase Receipt, Purchase Invoice, Sales Invoice, Subcontracting Receipt · confidence high

For nonreturns check each inspection reference before considering exemptions. Purchase Receipt, stock-updating Purchase Invoice and Subcontracting Receipt use the item's incoming requirement. Delivery Note and stock-updating Sales Invoice use its delivery requirement. Secondary item markers cannot exempt delivery or purchase receipt rows. When `allow_to_make_quality_inspection_after_purchase_or_delivery` is enabled these transactions skip presence and status checks, while the reference check still applies. Otherwise required rows must have an inspection and submission also checks its submission and acceptance.

**Conditions**

- For nonreturns check each inspection reference before considering exemptions.
- When `allow_to_make_quality_inspection_after_purchase_or_delivery` is enabled these transactions skip presence and status checks, while the reference check still applies.
- Otherwise required rows must have an inspection and submission also checks its submission and acceptance.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` permits later inspection. The schema defaults `allow_to_make_quality_inspection_after_purchase_or_delivery` to disabled.

**Edge cases**

- When `allow_to_make_quality_inspection_after_purchase_or_delivery` is enabled these transactions skip presence and status checks, while the reference check still applies.
- Otherwise required rows must have an inspection and submission also checks its submission and acceptance.

**Evidence** [quality_inspection.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L753) `validate_qi_reference`; [stock_controller.py L141–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L150) `StockController.validate`; [stock_controller.py L91–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L91-L99) `is_inspection_exempt_secondary_row`; [stock_controller.py L2070–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2070-L2119) `StockController.validate_inspection`; [stock_settings.json L485–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L485-L490) `<module>`

**Tests cited** `TestQualityInspection.test_qa_for_delivery`, `TestQualityInspection.test_secondary_keys_do_not_skip_purchase_receipt_qi`, `TestQualityInspection.test_qi_link_of_every_row_is_checked_when_qi_after_delivery_is_allowed`

---

<a id="e-stk-rcpt-dlv-426"></a>

### E-STK-RCPT-DLV-426 · Missing inspection

`validation` · trigger `validate` · applies to Quality Inspection, Delivery Note, Purchase Receipt, Purchase Invoice, Sales Invoice, Subcontracting Receipt · confidence high

For an inspection-required row without a timing exemption, a missing inspection produces a blue warning naming the item and row before submission. At submission it blocks the transaction. A linked inspection passes this presence check.

**Conditions**

- For an inspection-required row without a timing exemption, a missing inspection produces a blue warning naming the item and row before submission.

**Refused when**

- Submission stops when the required inspection is missing and identifies the affected row and item.

**Edge cases**

- For an inspection-required row without a timing exemption, a missing inspection produces a blue warning naming the item and row before submission.

**Evidence** [quality_inspection.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L753) `validate_qi_reference`; [stock_controller.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2104-L2119) `StockController.validate_inspection`; [stock_controller.py L2121–2130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2121-L2130) `StockController.validate_qi_presence`

**Tests cited** `TestQualityInspection.test_qa_for_delivery`, `TestQualityInspection.test_secondary_keys_do_not_skip_purchase_receipt_qi`

---

<a id="e-stk-rcpt-dlv-427"></a>

### E-STK-RCPT-DLV-427 · Unsubmitted inspection

`validation` · trigger `validate` · applies to Quality Inspection, Delivery Note, Purchase Receipt, Purchase Invoice, Sales Invoice, Subcontracting Receipt · confidence high

At submission for a required inspection without an exemption read its stored document status. Any value other than submitted invokes `action_if_quality_inspection_is_not_submitted`. Stop blocks the transaction, any other action raises an orange alert and continues. A submitted inspection bypasses this alert.

**Conditions**

- At submission for a required inspection without an exemption read its stored document status.

**Settings**

- Stock Settings `action_if_quality_inspection_is_not_submitted` chooses blocking or warning. The schema defaults `action_if_quality_inspection_is_not_submitted` to Stop.

**Refused when**

- When Stop is configured and the inspection is unsubmitted, identify the item and link to the inspection needing submission.

**Evidence** [quality_inspection.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L753) `validate_qi_reference`; [stock_controller.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2104-L2119) `StockController.validate_inspection`; [stock_controller.py L2132–2146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2132-L2146) `StockController.validate_qi_submission`; [stock_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L132-L138) `<module>`

**Tests cited** `TestQualityInspection.test_qa_not_submit`

---

<a id="e-stk-rcpt-dlv-428"></a>

### E-STK-RCPT-DLV-428 · Unaccepted inspection

`validation` · trigger `validate` · applies to Quality Inspection, Delivery Note, Purchase Receipt, Purchase Invoice, Sales Invoice, Subcontracting Receipt · confidence high

At submission for a required inspection without an exemption, after the submission check read the inspection decision independently. Any value other than Accepted uses `action_if_quality_inspection_is_rejected`. Stop blocks submission, otherwise display an orange alert. Accepted results continue silently.

**Conditions**

- At submission for a required inspection without an exemption, after the submission check read the inspection decision independently.
- Stop blocks submission, otherwise display an orange alert.

**Settings**

- Stock Settings `action_if_quality_inspection_is_rejected` chooses blocking or warning. The schema defaults `action_if_quality_inspection_is_rejected` to Stop.

**Refused when**

- Under Stop, a decision other than Accepted blocks the row and identifies the inspection and item.

**Edge cases**

- Stop blocks submission, otherwise display an orange alert.

**Evidence** [quality_inspection.py L741–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L753) `validate_qi_reference`; [stock_controller.py L2104–2119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2104-L2119) `StockController.validate_inspection`; [stock_controller.py L2147–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2147-L2160) `StockController.validate_qi_rejection`; [stock_settings.json L269–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L269-L275) `<module>`

**Tests cited** `TestQualityInspection.test_rejected_qi_validation`

---

<a id="e-stk-rcpt-dlv-429"></a>

### E-STK-RCPT-DLV-429 · Delivery Note · identity and lifecycle

`naming` · trigger `before_insert` · applies to Delivery Note · confidence high

Delivery Note is an independent document. It supports submission. Use the selected naming series. Track changes to these records. The schema allows import. The configured sort is `creation` in descending order.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L4-L5) `<module>`; [delivery_note.json L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L8-L8) `<module>`; [delivery_note.json L1473–1473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1473-L1473) `<module>`; [delivery_note.json L1478–1479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1478-L1479) `<module>`; [delivery_note.json L1569–1570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1569-L1570) `<module>`; [delivery_note.json L1574–1575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1574-L1575) `<module>`

---

<a id="e-stk-rcpt-dlv-430"></a>

### E-STK-RCPT-DLV-430 · Delivery Note · role grants for Stock User, Stock Manager, Sales User

`permission` · trigger `called-by:has_permission` · applies to Delivery Note · confidence high

At permission level 0, the Delivery Note definition grants `amend`, `cancel`, `create`, `delete`, `email`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Stock User, Stock Manager, Sales User.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1481–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1481-L1565) `<module>`

---

<a id="e-stk-rcpt-dlv-431"></a>

### E-STK-RCPT-DLV-431 · Delivery Note · role grants for Accounts User

`permission` · trigger `called-by:has_permission` · applies to Delivery Note · confidence high

At permission level 0, the Delivery Note definition grants `read`, `report` to the following roles. The roles are Accounts User.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1481–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1481-L1565) `<module>`

---

<a id="e-stk-rcpt-dlv-432"></a>

### E-STK-RCPT-DLV-432 · Delivery Note · role grants for Stock Manager

`permission` · trigger `called-by:has_permission` · applies to Delivery Note · confidence high

At permission level 1, the Delivery Note definition grants `read`, `write` to the following roles. The roles are Stock Manager.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1481–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1481-L1565) `<module>`

---

<a id="e-stk-rcpt-dlv-433"></a>

### E-STK-RCPT-DLV-433 · Delivery Note · role grants for Delivery User, Delivery Manager

`permission` · trigger `called-by:has_permission` · applies to Delivery Note · confidence high

At permission level 0, the Delivery Note definition grants `amend`, `cancel`, `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Delivery User, Delivery Manager.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1481–1565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1481-L1565) `<module>`

---

<a id="e-stk-rcpt-dlv-434"></a>

### E-STK-RCPT-DLV-434 · Delivery Note · choices for naming_series

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note form lists these choices for `naming_series` in order, `MAT-DN-.YYYY.-`, `MAT-DN-RET-.YYYY.-`.

**Conditions**

- The Delivery Note form lists these choices for `naming_series` in order, `MAT-DN-.YYYY.-`, `MAT-DN-RET-.YYYY.-`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L179–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L179-L190) `<module>`

---

<a id="e-stk-rcpt-dlv-435"></a>

### E-STK-RCPT-DLV-435 · Delivery Note · choices for apply_discount_on

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note form lists these choices for `apply_discount_on` in order, a blank choice, `Grand Total`, `Net Total`.

**Conditions**

- The Delivery Note form lists these choices for `apply_discount_on` in order, a blank choice, `Grand Total`, `Net Total`.

**Edge cases**

- The Delivery Note form lists these choices for `apply_discount_on` in order, a blank choice, `Grand Total`, `Net Total`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L729–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L729-L736) `<module>`

---

<a id="e-stk-rcpt-dlv-436"></a>

### E-STK-RCPT-DLV-436 · Delivery Note · choices for status

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note form lists these choices for `status` in order, a blank choice, `Draft`, `To Bill`, `Partially Billed`, `Completed`, `Return`, `Return Issued`, `Cancelled`, `Closed`.

**Conditions**

- The Delivery Note form lists these choices for `status` in order, a blank choice, `Draft`, `To Bill`, `Partially Billed`, `Completed`, `Return`, `Return Issued`, `Cancelled`, `Closed`.

**Edge cases**

- The Delivery Note form lists these choices for `status` in order, a blank choice, `Draft`, `To Bill`, `Partially Billed`, `Completed`, `Return`, `Return Issued`, `Cancelled`, `Closed`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1073–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1090) `<module>`

---

<a id="e-stk-rcpt-dlv-437"></a>

### E-STK-RCPT-DLV-437 · Delivery Note · Link fields from customer

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Link` field type to `customer`, `amended_from`, `company`, `return_against`, `shipping_address_name`, `contact_person`, `customer_address`, `company_address`, `currency`, `selling_price_list`, `price_list_currency`, `set_warehouse`. For `customer`, the linked document type is `Customer`. For `amended_from`, `return_against`, the linked document type is `Delivery Note`. For `company`, the linked document type is `Company`. For `shipping_address_name`, `customer_address`, `company_address`, the linked document type is `Address`. For `contact_person`, the linked document type is `Contact`. For `currency`, `price_list_currency`, the linked document type is `Currency`. For `selling_price_list`, the linked document type is `Price List`. For `set_warehouse`, the linked document type is `Warehouse`.

**Conditions**

- For `customer`, the linked document type is `Customer`.
- For `amended_from`, `return_against`, the linked document type is `Delivery Note`.
- For `company`, the linked document type is `Company`.
- For `shipping_address_name`, `customer_address`, `company_address`, the linked document type is `Address`.
- For `contact_person`, the linked document type is `Contact`.
- For `currency`, `price_list_currency`, the linked document type is `Currency`.
- For `selling_price_list`, the linked document type is `Price List`.
- For `set_warehouse`, the linked document type is `Warehouse`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L191–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L191-L202) `<module>`; [delivery_note.json L218–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L218-L245) `<module>`; [delivery_note.json L297–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L297-L307) `<module>`; [delivery_note.json L348–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L348-L354) `<module>`; [delivery_note.json L361–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L361-L367) `<module>`; [delivery_note.json L397–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L397-L404) `<module>`; [delivery_note.json L417–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L417-L422) `<module>`; [delivery_note.json L437–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L437-L447) `<module>`; [delivery_note.json L463–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L463-L481) `<module>`; [delivery_note.json L499–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L499-L506) `<module>`

---

<a id="e-stk-rcpt-dlv-438"></a>

### E-STK-RCPT-DLV-438 · Delivery Note · Link fields from tax_category

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Link` field type to `tax_category`, `shipping_rule`, `taxes_and_charges`, `tc_name`, `transporter`, `driver`, `project`, `customer_group`, `territory`, `letter_head`, `select_print_heading`, `language`. For `tax_category`, the linked document type is `Tax Category`. For `shipping_rule`, the linked document type is `Shipping Rule`. For `taxes_and_charges`, the linked document type is `Sales Taxes and Charges Template`. For `tc_name`, the linked document type is `Terms and Conditions`. For `transporter`, the linked document type is `Supplier`. For `driver`, the linked document type is `Driver`. For `project`, the linked document type is `Project`. For `customer_group`, the linked document type is `Customer Group`. For `territory`, the linked document type is `Territory`. For `letter_head`, the linked document type is `Letter Head`. For `select_print_heading`, the linked document type is `Print Heading`. For `language`, the linked document type is `Language`.

**Conditions**

- For `tax_category`, the linked document type is `Tax Category`.
- For `shipping_rule`, the linked document type is `Shipping Rule`.
- For `taxes_and_charges`, the linked document type is `Sales Taxes and Charges Template`.
- For `tc_name`, the linked document type is `Terms and Conditions`.
- For `transporter`, the linked document type is `Supplier`.
- For `driver`, the linked document type is `Driver`.
- For `project`, the linked document type is `Project`.
- For `customer_group`, the linked document type is `Customer Group`.
- For `territory`, the linked document type is `Territory`.
- For `letter_head`, the linked document type is `Letter Head`.
- For `select_print_heading`, the linked document type is `Print Heading`.
- For `language`, the linked document type is `Language`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L639–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L639-L645) `<module>`; [delivery_note.json L650–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L650-L657) `<module>`; [delivery_note.json L663–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L663-L671) `<module>`; [delivery_note.json L863–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L863-L871) `<module>`; [delivery_note.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L888-L904) `<module>`; [delivery_note.json L967–974](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L967-L974) `<module>`; [delivery_note.json L992–1006](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L992-L1006) `<module>`; [delivery_note.json L1013–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1013-L1044) `<module>`

---

<a id="e-stk-rcpt-dlv-439"></a>

### E-STK-RCPT-DLV-439 · Delivery Note · Link fields from auto_repeat

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Link` field type to `auto_repeat`, `sales_partner`, `inter_company_reference`, `set_target_warehouse`, `represents_company`, `dispatch_address_name`, `cost_center`, `incoterm`, `delivery_trip`, `utm_medium`, `utm_source`, `utm_campaign`. For `auto_repeat`, the linked document type is `Auto Repeat`. For `sales_partner`, the linked document type is `Sales Partner`. For `inter_company_reference`, the linked document type is `Purchase Receipt`. For `set_target_warehouse`, the linked document type is `Warehouse`. For `represents_company`, the linked document type is `Company`. For `dispatch_address_name`, the linked document type is `Address`. For `cost_center`, the linked document type is `Cost Center`. For `incoterm`, the linked document type is `Incoterm`. For `delivery_trip`, the linked document type is `Delivery Trip`. For `utm_medium`, the linked document type is `UTM Medium`. For `utm_source`, the linked document type is `UTM Source`. For `utm_campaign`, the linked document type is `UTM Campaign`.

**Conditions**

- For `auto_repeat`, the linked document type is `Auto Repeat`.
- For `sales_partner`, the linked document type is `Sales Partner`.
- For `inter_company_reference`, the linked document type is `Purchase Receipt`.
- For `set_target_warehouse`, the linked document type is `Warehouse`.
- For `represents_company`, the linked document type is `Company`.
- For `dispatch_address_name`, the linked document type is `Address`.
- For `cost_center`, the linked document type is `Cost Center`.
- For `incoterm`, the linked document type is `Incoterm`.
- For `delivery_trip`, the linked document type is `Delivery Trip`.
- For `utm_medium`, the linked document type is `UTM Medium`.
- For `utm_source`, the linked document type is `UTM Source`.
- For `utm_campaign`, the linked document type is `UTM Campaign`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1129–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1129-L1137) `<module>`; [delivery_note.json L1148–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1148-L1158) `<module>`; [delivery_note.json L1211–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1211-L1217) `<module>`; [delivery_note.json L1228–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1228-L1250) `<module>`; [delivery_note.json L1258–1264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1258-L1264) `<module>`; [delivery_note.json L1286–1291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1286-L1291) `<module>`; [delivery_note.json L1360–1365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1360-L1365) `<module>`; [delivery_note.json L1372–1386](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1372-L1386) `<module>`; [delivery_note.json L1393–1410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1393-L1410) `<module>`

---

<a id="e-stk-rcpt-dlv-440"></a>

### E-STK-RCPT-DLV-440 · Delivery Note · Link fields from company_contact_person

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Link` field type to `company_contact_person`. For `company_contact_person`, the linked document type is `Contact`.

**Conditions**

- For `company_contact_person`, the linked document type is `Contact`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1411–1417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1411-L1417) `<module>`

---

<a id="e-stk-rcpt-dlv-441"></a>

### E-STK-RCPT-DLV-441 · Delivery Note · Data fields from customer_name

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Data` field type to `customer_name`, `contact_email`, `tax_id`, `scan_barcode`, `base_in_words`, `in_words`, `lr_no`, `vehicle_no`, `transporter_name`, `driver_name`, `excise_page`, `named_place`. For `contact_email`, the field option is `Email`. For `scan_barcode`, the field option is `Barcode`.

**Conditions**

- For `contact_email`, the field option is `Email`.
- For `scan_barcode`, the field option is `Barcode`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L203–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L203-L212) `<module>`; [delivery_note.json L382–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L382-L390) `<module>`; [delivery_note.json L405–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L405-L410) `<module>`; [delivery_note.json L519–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L519-L524) `<module>`; [delivery_note.json L797–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L797-L809) `<module>`; [delivery_note.json L850–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L850-L862) `<module>`; [delivery_note.json L905–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L905-L923) `<module>`; [delivery_note.json L930–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L930-L945) `<module>`; [delivery_note.json L1113–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1113-L1121) `<module>`; [delivery_note.json L1366–1371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1366-L1371) `<module>`

---

<a id="e-stk-rcpt-dlv-442"></a>

### E-STK-RCPT-DLV-442 · Delivery Note · Data fields from utm_content

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Data` field type to `utm_content`, `last_scanned_warehouse`, `title`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1387–1392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1387-L1392) `<module>`; [delivery_note.json L1418–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1418-L1424) `<module>`; [delivery_note.json L1462–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1462-L1469) `<module>`

---

<a id="e-stk-rcpt-dlv-443"></a>

### E-STK-RCPT-DLV-443 · Delivery Note · Date fields from posting_date

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Date` field type to `posting_date`, `po_date`, `lr_date`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L246–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L246-L259) `<module>`; [delivery_note.json L331–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L331-L340) `<module>`; [delivery_note.json L946–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L946-L957) `<module>`

---

<a id="e-stk-rcpt-dlv-444"></a>

### E-STK-RCPT-DLV-444 · Delivery Note · Time fields from posting_time

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Time` field type to `posting_time`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L260–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L260-L271) `<module>`

---

<a id="e-stk-rcpt-dlv-445"></a>

### E-STK-RCPT-DLV-445 · Delivery Note · Check fields from set_posting_time

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Check` field type to `set_posting_time`, `is_return`, `issue_credit_note`, `ignore_pricing_rule`, `print_without_amount`, `group_same_items`, `is_internal_customer`, `disable_rounded_total`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L272–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L272-L296) `<module>`; [delivery_note.json L491–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L491-L498) `<module>`; [delivery_note.json L1049–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1049-L1066) `<module>`; [delivery_note.json L1203–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1203-L1210) `<module>`; [delivery_note.json L1251–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1251-L1257) `<module>`

---

<a id="e-stk-rcpt-dlv-446"></a>

### E-STK-RCPT-DLV-446 · Delivery Note · Small Text fields from po_no

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Small Text` field type to `po_no`, `contact_display`, `contact_mobile`. For `contact_mobile`, the field option is `Phone`.

**Conditions**

- For `contact_mobile`, the field option is `Phone`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L314–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L314-L326) `<module>`; [delivery_note.json L368–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L368-L381) `<module>`

---

<a id="e-stk-rcpt-dlv-447"></a>

### E-STK-RCPT-DLV-447 · Delivery Note · Text Editor fields from shipping_address

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Text Editor` field type to `shipping_address`, `address_display`, `company_address_display`, `other_charges_calculation`, `terms`, `dispatch_address`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L355-L360) `<module>`; [delivery_note.json L411–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L411-L416) `<module>`; [delivery_note.json L423–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L423-L428) `<module>`; [delivery_note.json L686–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L686-L694) `<module>`; [delivery_note.json L872–878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L872-L878) `<module>`; [delivery_note.json L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1265-L1272) `<module>`

---

<a id="e-stk-rcpt-dlv-448"></a>

### E-STK-RCPT-DLV-448 · Delivery Note · Float fields from conversion_rate

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Float` field type to `conversion_rate`, `plc_conversion_rate`, `total_qty`, `total_net_weight`, `additional_discount_percentage`, `commission_rate`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L448–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L448-L458) `<module>`; [delivery_note.json L482–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L482-L490) `<module>`; [delivery_note.json L578–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L578-L583) `<module>`; [delivery_note.json L623–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L623-L630) `<module>`; [delivery_note.json L749–754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L749-L754) `<module>`; [delivery_note.json L1166–1175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1166-L1175) `<module>`

---

<a id="e-stk-rcpt-dlv-449"></a>

### E-STK-RCPT-DLV-449 · Delivery Note · Table fields from items

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Table` field type to `items`, `pricing_rules`, `packed_items`, `taxes`, `sales_team`, `item_wise_tax_details`. For `items`, the child document type is `Delivery Note Item`. For `pricing_rules`, the child document type is `Pricing Rule Detail`. For `packed_items`, the child document type is `Packed Item`. For `taxes`, the child document type is `Sales Taxes and Charges`. For `sales_team`, the child document type is `Sales Team`. For `item_wise_tax_details`, the child document type is `Item Wise Tax Detail`.

**Conditions**

- For `items`, the child document type is `Delivery Note Item`.
- For `pricing_rules`, the child document type is `Pricing Rule Detail`.
- For `packed_items`, the child document type is `Packed Item`.
- For `taxes`, the child document type is `Sales Taxes and Charges`.
- For `sales_team`, the child document type is `Sales Team`.
- For `item_wise_tax_details`, the child document type is `Item Wise Tax Detail`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L525–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L525-L534) `<module>`; [delivery_note.json L540–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L540-L546) `<module>`; [delivery_note.json L558–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L558-L567) `<module>`; [delivery_note.json L672–679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L672-L679) `<module>`; [delivery_note.json L1193–1202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1193-L1202) `<module>`; [delivery_note.json L1425–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1425-L1433) `<module>`

---

<a id="e-stk-rcpt-dlv-450"></a>

### E-STK-RCPT-DLV-450 · Delivery Note · Currency fields from base_total

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Currency` field type to `base_total`, `base_net_total`, `total`, `net_total`, `base_total_taxes_and_charges`, `total_taxes_and_charges`, `base_discount_amount`, `discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, `grand_total`. For `base_total`, `base_net_total`, `base_total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, the currency reference is `Company:company:default_currency`. For `total`, `net_total`, `total_taxes_and_charges`, `discount_amount`, `grand_total`, the currency reference is `currency`.

**Conditions**

- For `base_total`, `base_net_total`, `base_total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, the currency reference is `Company:company:default_currency`.
- For `total`, `net_total`, `total_taxes_and_charges`, `discount_amount`, `grand_total`, the currency reference is `currency`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L584–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L584-L603) `<module>`; [delivery_note.json L608–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L608-L622) `<module>`; [delivery_note.json L699–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L699-L710) `<module>`; [delivery_note.json L715–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L715-L722) `<module>`; [delivery_note.json L737–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L737-L744) `<module>`; [delivery_note.json L755–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L755-L796) `<module>`; [delivery_note.json L815–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L815-L826) `<module>`

---

<a id="e-stk-rcpt-dlv-451"></a>

### E-STK-RCPT-DLV-451 · Delivery Note · Currency fields from rounding_adjustment

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Currency` field type to `rounding_adjustment`, `rounded_total`, `total_commission`, `amount_eligible_for_commission`. For `rounding_adjustment`, `rounded_total`, the currency reference is `currency`. For `total_commission`, `amount_eligible_for_commission`, the currency reference is `Company:company:default_currency`.

**Conditions**

- For `rounding_adjustment`, `rounded_total`, the currency reference is `currency`.
- For `total_commission`, `amount_eligible_for_commission`, the currency reference is `Company:company:default_currency`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L827–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L827-L849) `<module>`; [delivery_note.json L1176–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1176-L1184) `<module>`; [delivery_note.json L1273–1279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1273-L1279) `<module>`

---

<a id="e-stk-rcpt-dlv-452"></a>

### E-STK-RCPT-DLV-452 · Delivery Note · Percent fields from per_billed

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Percent` field type to `per_billed`, `per_installed`, `per_returned`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L983–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L983-L991) `<module>`; [delivery_note.json L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1091-L1101) `<module>`; [delivery_note.json L1218–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1218-L1227) `<module>`

---

<a id="e-stk-rcpt-dlv-453"></a>

### E-STK-RCPT-DLV-453 · Delivery Note · Text fields from instructions

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The Delivery Note schema assigns the `Text` field type to `instructions`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1122–1128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1122-L1128) `<module>`

---

<a id="e-stk-rcpt-dlv-454"></a>

### E-STK-RCPT-DLV-454 · Delivery Note · reqd from naming_series

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note requires a value for `naming_series`, `customer`, `company`, `posting_date`, `posting_time`, `currency`, `conversion_rate`, `selling_price_list`, `price_list_currency`, `plc_conversion_rate`, `items`, `status`.

**Conditions**

- The field definition for Delivery Note requires a value for `naming_series`, `customer`, `company`, `posting_date`, `posting_time`, `currency`, `conversion_rate`, `selling_price_list`, `price_list_currency`, `plc_conversion_rate`, `items`, `status`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L179–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L179-L202) `<module>`; [delivery_note.json L232–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L232-L271) `<module>`; [delivery_note.json L437–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L437-L458) `<module>`; [delivery_note.json L463–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L463-L490) `<module>`; [delivery_note.json L525–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L525-L534) `<module>`; [delivery_note.json L1073–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1090) `<module>`

---

<a id="e-stk-rcpt-dlv-455"></a>

### E-STK-RCPT-DLV-455 · Delivery Note · read_only from customer_name

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note marks these fields as read-only by default, `customer_name`, `amended_from`, `is_return`, `return_against`, `shipping_address`, `contact_display`, `contact_mobile`, `contact_email`, `tax_id`, `address_display`, `company_address_display`, `price_list_currency`, `pricing_rules`, `total_qty`, `base_total`, `base_net_total`, `total`, `net_total`.

**Conditions**

- The field definition for Delivery Note marks these fields as read-only by default, `customer_name`, `amended_from`, `is_return`, `return_against`, `shipping_address`, `contact_display`, `contact_mobile`, `contact_email`, `tax_id`, `address_display`, `company_address_display`, `price_list_currency`, `pricing_rules`, `total_qty`, `base_total`, `base_net_total`, `total`, `net_total`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L203–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L203-L212) `<module>`; [delivery_note.json L218–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L218-L231) `<module>`; [delivery_note.json L281–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L281-L289) `<module>`; [delivery_note.json L297–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L297-L307) `<module>`; [delivery_note.json L355–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L355-L360) `<module>`; [delivery_note.json L368–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L368-L390) `<module>`; [delivery_note.json L405–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L405-L416) `<module>`; [delivery_note.json L423–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L423-L428) `<module>`; [delivery_note.json L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L473-L481) `<module>`; [delivery_note.json L540–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L540-L546) `<module>`; [delivery_note.json L578–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L578-L603) `<module>`; [delivery_note.json L608–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L608-L622) `<module>`

---

<a id="e-stk-rcpt-dlv-456"></a>

### E-STK-RCPT-DLV-456 · Delivery Note · read_only from total_net_weight

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note marks these fields as read-only by default, `total_net_weight`, `other_charges_calculation`, `base_total_taxes_and_charges`, `total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, `base_in_words`, `grand_total`, `rounding_adjustment`, `rounded_total`, `in_words`, `transporter_name`, `per_billed`, `language`, `status`, `per_installed`.

**Conditions**

- The field definition for Delivery Note marks these fields as read-only by default, `total_net_weight`, `other_charges_calculation`, `base_total_taxes_and_charges`, `total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, `base_in_words`, `grand_total`, `rounding_adjustment`, `rounded_total`, `in_words`, `transporter_name`, `per_billed`, `language`, `status`, `per_installed`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L623–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L623-L630) `<module>`; [delivery_note.json L686–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L686-L694) `<module>`; [delivery_note.json L699–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L699-L710) `<module>`; [delivery_note.json L715–722](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L715-L722) `<module>`; [delivery_note.json L737–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L737-L744) `<module>`; [delivery_note.json L762–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L762-L809) `<module>`; [delivery_note.json L815–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L815-L862) `<module>`; [delivery_note.json L930–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L930-L937) `<module>`; [delivery_note.json L983–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L983-L991) `<module>`; [delivery_note.json L1035–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1035-L1044) `<module>`; [delivery_note.json L1073–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1101) `<module>`

---

<a id="e-stk-rcpt-dlv-457"></a>

### E-STK-RCPT-DLV-457 · Delivery Note · read_only from auto_repeat

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note marks these fields as read-only by default, `auto_repeat`, `is_internal_customer`, `per_returned`, `represents_company`, `dispatch_address`, `amount_eligible_for_commission`.

**Conditions**

- The field definition for Delivery Note marks these fields as read-only by default, `auto_repeat`, `is_internal_customer`, `per_returned`, `represents_company`, `dispatch_address`, `amount_eligible_for_commission`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1129–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1129-L1137) `<module>`; [delivery_note.json L1203–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1203-L1210) `<module>`; [delivery_note.json L1218–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1218-L1227) `<module>`; [delivery_note.json L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1241-L1250) `<module>`; [delivery_note.json L1265–1279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1265-L1279) `<module>`

---

<a id="e-stk-rcpt-dlv-458"></a>

### E-STK-RCPT-DLV-458 · Delivery Note · no_copy from naming_series

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note excludes these fields from copying, `naming_series`, `amended_from`, `posting_date`, `is_return`, `return_against`, `po_no`, `other_charges_calculation`, `base_rounding_adjustment`, `rounding_adjustment`, `driver`, `lr_no`, `vehicle_no`, `driver_name`, `lr_date`, `per_billed`, `select_print_heading`, `status`, `per_installed`.

**Conditions**

- The field definition for Delivery Note excludes these fields from copying, `naming_series`, `amended_from`, `posting_date`, `is_return`, `return_against`, `po_no`, `other_charges_calculation`, `base_rounding_adjustment`, `rounding_adjustment`, `driver`, `lr_no`, `vehicle_no`, `driver_name`, `lr_date`, `per_billed`, `select_print_heading`, `status`, `per_installed`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L179–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L179-L190) `<module>`; [delivery_note.json L218–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L218-L231) `<module>`; [delivery_note.json L246–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L246-L259) `<module>`; [delivery_note.json L281–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L281-L289) `<module>`; [delivery_note.json L297–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L297-L307) `<module>`; [delivery_note.json L314–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L314-L326) `<module>`; [delivery_note.json L686–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L686-L694) `<module>`; [delivery_note.json L774–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L774-L783) `<module>`; [delivery_note.json L827–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L827-L836) `<module>`; [delivery_note.json L897–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L897-L923) `<module>`; [delivery_note.json L938–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L938-L957) `<module>`; [delivery_note.json L983–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L983-L991) `<module>`; [delivery_note.json L1023–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1023-L1034) `<module>`; [delivery_note.json L1073–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1101) `<module>`

---

<a id="e-stk-rcpt-dlv-459"></a>

### E-STK-RCPT-DLV-459 · Delivery Note · no_copy from auto_repeat

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note excludes these fields from copying, `auto_repeat`, `per_returned`, `set_target_warehouse`, `delivery_trip`, `item_wise_tax_details`, `title`.

**Conditions**

- The field definition for Delivery Note excludes these fields from copying, `auto_repeat`, `per_returned`, `set_target_warehouse`, `delivery_trip`, `item_wise_tax_details`, `title`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1129–1137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1129-L1137) `<module>`; [delivery_note.json L1218–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1218-L1240) `<module>`; [delivery_note.json L1372–1379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1372-L1379) `<module>`; [delivery_note.json L1425–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1425-L1433) `<module>`; [delivery_note.json L1462–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1462-L1469) `<module>`

---

<a id="e-stk-rcpt-dlv-460"></a>

### E-STK-RCPT-DLV-460 · Delivery Note · hidden from contact_mobile

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note hides these fields by default, `contact_mobile`, `contact_email`, `customer_group`, `installation_status`, `excise_page`, `item_wise_tax_details`.

**Conditions**

- The field definition for Delivery Note hides these fields by default, `contact_mobile`, `contact_email`, `customer_group`, `installation_status`, `excise_page`, `item_wise_tax_details`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L374–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L374-L390) `<module>`; [delivery_note.json L992–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L992-L999) `<module>`; [delivery_note.json L1102–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1102-L1108) `<module>`; [delivery_note.json L1113–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1113-L1121) `<module>`; [delivery_note.json L1425–1433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1425-L1433) `<module>`

---

<a id="e-stk-rcpt-dlv-461"></a>

### E-STK-RCPT-DLV-461 · Delivery Note · allow_on_submit from po_no

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note permits changes after submission to `po_no`, `letter_head`, `select_print_heading`, `print_without_amount`, `group_same_items`, `sales_team`, `title`.

**Conditions**

- The field definition for Delivery Note permits changes after submission to `po_no`, `letter_head`, `select_print_heading`, `print_without_amount`, `group_same_items`, `sales_team`, `title`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L314–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L314-L326) `<module>`; [delivery_note.json L1013–1034](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1013-L1034) `<module>`; [delivery_note.json L1049–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1049-L1066) `<module>`; [delivery_note.json L1193–1202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1193-L1202) `<module>`; [delivery_note.json L1462–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1462-L1469) `<module>`

---

<a id="e-stk-rcpt-dlv-462"></a>

### E-STK-RCPT-DLV-462 · Delivery Note · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note permits initial assignment only for `naming_series`.

**Conditions**

- The field definition for Delivery Note permits initial assignment only for `naming_series`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L179–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L179-L190) `<module>`

---

<a id="e-stk-rcpt-dlv-463"></a>

### E-STK-RCPT-DLV-463 · Delivery Note · ignore_user_permissions from amended_from

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note marks these fields to ignore user permission filtering, `amended_from`, `set_target_warehouse`, `represents_company`.

**Conditions**

- The field definition for Delivery Note marks these fields to ignore user permission filtering, `amended_from`, `set_target_warehouse`, `represents_company`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L218–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L218-L231) `<module>`; [delivery_note.json L1228–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1228-L1250) `<module>`

---

<a id="e-stk-rcpt-dlv-464"></a>

### E-STK-RCPT-DLV-464 · Delivery Note · is_virtual from last_scanned_warehouse

`data-model` · trigger `validate` · applies to Delivery Note · confidence high

The field definition for Delivery Note declares these fields virtual, `last_scanned_warehouse`.

**Conditions**

- The field definition for Delivery Note declares these fields virtual, `last_scanned_warehouse`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1418–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1418-L1424) `<module>`

---

<a id="e-stk-rcpt-dlv-465"></a>

### E-STK-RCPT-DLV-465 · Delivery Note · remember_last_selected_value from company

`data-model` · trigger `client` · applies to Delivery Note · confidence high

The field definition for Delivery Note remembers the last selection for `company`.

**Conditions**

- The field definition for Delivery Note remembers the last selection for `company`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L232–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L232-L245) `<module>`

---

<a id="e-stk-rcpt-dlv-466"></a>

### E-STK-RCPT-DLV-466 · Delivery Note · permission level for ignore_pricing_rule

`data-model` · trigger `client` · applies to Delivery Note · confidence high

When constructing the Delivery Note form, use the permission level `1` for `ignore_pricing_rule`.

**Conditions**

- When constructing the Delivery Note form, use the permission level `1` for `ignore_pricing_rule`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L491–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L491-L498) `<module>`

---

<a id="e-stk-rcpt-dlv-467"></a>

### E-STK-RCPT-DLV-467 · Delivery Note · declared decimal precision for conversion_rate

`data-model` · trigger `client` · applies to Delivery Note · confidence high

When constructing the Delivery Note form, use the declared decimal precision `9` for `conversion_rate`, `plc_conversion_rate`.

**Conditions**

- When constructing the Delivery Note form, use the declared decimal precision `9` for `conversion_rate`, `plc_conversion_rate`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L448–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L448-L458) `<module>`; [delivery_note.json L482–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L482-L490) `<module>`

---

<a id="e-stk-rcpt-dlv-468"></a>

### E-STK-RCPT-DLV-468 · Delivery Note · initial default for posting_date

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When constructing the Delivery Note form, use the initial default `Today` for `posting_date`, `lr_date`.

**Conditions**

- When constructing the Delivery Note form, use the initial default `Today` for `posting_date`, `lr_date`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L246–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L246-L259) `<module>`; [delivery_note.json L946–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L946-L957) `<module>`

---

<a id="e-stk-rcpt-dlv-469"></a>

### E-STK-RCPT-DLV-469 · Delivery Note · initial default for posting_time

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When constructing the Delivery Note form, use the initial default `Now` for `posting_time`.

**Conditions**

- When constructing the Delivery Note form, use the initial default `Now` for `posting_time`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L260–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L260-L271) `<module>`

---

<a id="e-stk-rcpt-dlv-470"></a>

### E-STK-RCPT-DLV-470 · Delivery Note · initial default for set_posting_time

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When constructing the Delivery Note form, use the initial default `0` for `set_posting_time`, `is_return`, `issue_credit_note`, `ignore_pricing_rule`, `print_without_amount`, `group_same_items`, `is_internal_customer`, `disable_rounded_total`.

**Conditions**

- When constructing the Delivery Note form, use the initial default `0` for `set_posting_time`, `is_return`, `issue_credit_note`, `ignore_pricing_rule`, `print_without_amount`, `group_same_items`, `is_internal_customer`, `disable_rounded_total`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L272–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L272-L296) `<module>`; [delivery_note.json L491–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L491-L498) `<module>`; [delivery_note.json L1049–1066](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1049-L1066) `<module>`; [delivery_note.json L1203–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1203-L1210) `<module>`; [delivery_note.json L1251–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1251-L1257) `<module>`

---

<a id="e-stk-rcpt-dlv-471"></a>

### E-STK-RCPT-DLV-471 · Delivery Note · initial default for apply_discount_on

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When constructing the Delivery Note form, use the initial default `Grand Total` for `apply_discount_on`.

**Conditions**

- When constructing the Delivery Note form, use the initial default `Grand Total` for `apply_discount_on`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L729–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L729-L736) `<module>`

---

<a id="e-stk-rcpt-dlv-472"></a>

### E-STK-RCPT-DLV-472 · Delivery Note · initial default for status

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When constructing the Delivery Note form, use the initial default `Draft` for `status`.

**Conditions**

- When constructing the Delivery Note form, use the initial default `Draft` for `status`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1073–1090](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1073-L1090) `<module>`

---
