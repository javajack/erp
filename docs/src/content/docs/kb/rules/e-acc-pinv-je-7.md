---
title: "E-ACC-PINV-JE: rules 721 to 759"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 7 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 7 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-721"></a>

### E-ACC-PINV-JE-721 · Internal sales incoming rate

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

For each internal stock purchase, first copy the numeric sales incoming rate of a linked original purchase row on returns without multiplying it. Otherwise prefer a referenced Packed Item incoming rate, then the linked Sales Invoice Item incoming rate for an internal supplier. Without either, look up source warehouse valuation for negative stock quantity, posting or transaction date, posting or current time, bundle, company, voucher and row with the zero valuation choice and missing-rate errors suppressed. Multiply these alternatives by conversion factor or unity with no explicit rounding.

**Conditions**

- The invoice updates stock and is an internal transfer.
- Return originals precede packed, sales and warehouse rates.

**Formula**

Except for the linked return override, sales incoming rate = selected unit rate × (conversion factor or one).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L141–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L141-L142) `StockController.validate`; [accounts_controller.py L342–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L342-L342) `AccountsController.validate`; [buying_controller.py L226–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L226-L240) `BuyingController.get_component_incoming_rates`; [buying_controller.py L1210–1231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1210-L1231) `BuyingController.set_incoming_rate`; [buying_controller.py L1255–1305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1255-L1305) `BuyingController.set_sales_incoming_rate_for_internal_transfer`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-722"></a>

### E-ACC-PINV-JE-722 · Source posting chronology

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For same-company transfers on a stock-updating nonreturn with a Sales Invoice reference, read a single active stock entry timestamp by that voucher type and name without explicit ordering. Compare the invoice posting date and time to it. Equal times or a missing source time pass.

**Conditions**

- Internal stock transfer has a linked sale and is not a return.

**Refused when**

- An earlier receipt is refused with the source and both posting times.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L158–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L158-L158) `StockController.validate`; [stock_controller.py L2187–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2196) `StockController.validate_internal_transfer`; [stock_controller.py L2237–2268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2237-L2268) `StockController.validate_internal_transfer_posting_datetime`; [accounts_controller.py L1839–1843](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1839-L1843) `AccountsController.is_stock_receipt`; [accounts_controller.py L3435–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3435-L3450) `AccountsController.is_internal_transfer`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_cannot_be_posted_before_sales_invoice`

---

<a id="e-acc-pinv-je-723"></a>

### E-ACC-PINV-JE-723 · Quantities against internal sales

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For submitted internal nonreturns group the submitted linked Sales Invoice quantities by child name and item code. The sales query omits returned quantity, so deduct zero. With any keys, combine current rows and all children of other submitted purchase invoices for that sales reference plus their submitted returns. Use the sales row link or recover it through the original purchase row, preferring a packed reference when available. For each sales key compare numeric summed receipt quantity, missing as zero, to the allowed transfer, rounding both at purchase item quantity precision. Ignore unmatched receipt keys.

**Conditions**

- Only submitted internal nonreturns are checked.
- No source quantities means no limit.

**Settings**

- Stock Settings `over_delivery_receipt_allowance` is a nonnegative percentage. A falsy value adds nothing.

**Refused when**

- An excess identifies item, maximum and sale and stops validation.

**Formula**

Maximum = round(sent + round(sent × allowance / 100, quantity precision), quantity precision).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L158–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L158-L158) `StockController.validate`; [stock_controller.py L2187–2196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2187-L2196) `StockController.validate_internal_transfer`; [stock_controller.py L2270–2356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2270-L2356) `StockController`; [stock_controller.py L2373–2397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2373-L2397) `StockController.get_item_wise_inter_received_qty`; [sales_invoice.py L3535–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3535-L3556) `get_inter_company_items`; [stock_settings.json L125–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L125-L131) `<module>`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-724"></a>

### E-ACC-PINV-JE-724 · Quality inspection linkage

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For nonreturn stock updates, check every selected inspection before applying any inspection exemption. Skip missing records. An existing inspection must reference this Purchase Invoice by type and name and must carry the same item code.

**Conditions**

- Stock is updated and this is not a return.
- An inspection record exists.

**Refused when**

- Incorrect inspection reference blocks the row.
- An inspection for another item blocks the row.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L148-L150) `StockController.validate`; [stock_controller.py L2070–2092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2070-L2092) `StockController.validate_inspection`; [quality_inspection.py L741–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L741-L766) `validate_qi_reference`

---

<a id="e-acc-pinv-je-725"></a>

### E-ACC-PINV-JE-725 · Purchase inspection gates

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On stock-updating nonreturns require inspection for items flagged for inspection before purchase unless deferred inspection is enabled. A missing link warns outside submission. On submission check first that the inspection is submitted, then that its status is Accepted. Each failure warns if its own action differs from Stop.

**Conditions**

- Stock is updated, this is not a return, the item requires inspection and deferral is off.
- Submission enforces the hard gates.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` defaults off.
- Both `action_if_quality_inspection_is_not_submitted` and `action_if_quality_inspection_is_rejected` default to Stop.

**Refused when**

- A missing required inspection blocks submission.
- Stop blocks submission for an unsubmitted inspection.
- Stop blocks submission for any status other than Accepted.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L148-L150) `StockController.validate`; [stock_controller.py L91–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L91-L99) `is_inspection_exempt_secondary_row`; [stock_controller.py L2093–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2093-L2160) `StockController.validate_inspection`; [stock_settings.json L133–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L133-L138) `<module>`; [stock_settings.json L270–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L270-L275) `<module>`; [stock_settings.json L486–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L486-L490) `<module>`

---

<a id="e-acc-pinv-je-726"></a>

### E-ACC-PINV-JE-726 · Bundle ownership and destination

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Cache both main and rejected bundle details by name during validation. Check company for every found record. Only a found main outward bundle outside internal transfer must match the item warehouse or its source fallback. For such serialized bundles recheck serial status if a previous item at the same index exists and had a different bundle.

**Conditions**

- A bundle exists.
- Warehouse and status checks apply only to external outward main bundles.

**Refused when**

- A different bundle company blocks the row.
- A different outward warehouse blocks the row.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L165–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L165-L215) `StockController.validate_warehouse_of_sabb`; [stock_controller.py L151–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L151-L152) `StockController.validate`

---

<a id="e-acc-pinv-je-727"></a>

### E-ACC-PINV-JE-727 · Serial and batch eligibility

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

When both legacy fields are populated, read serial records by parsed names and compare batches for records with a warehouse. Separately check batch usability only for nonconsolidated stock updates with posting date, positive numeric quantity and status before cancellation. Check the named batch directly and, except on returns, join main outward bundles through entries to batches, using the last row index per bundle. Equality with expiry passes.

**Conditions**

- Batch consistency requires serials and batch.
- Usability requires positive quantity and a dated live stock update outside consolidation.
- Outward bundle scans exclude returns.

**Refused when**

- A warehoused serial belonging to another batch blocks the row.
- A disabled batch blocks the row.
- Expiry before posting blocks the row.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [subcontracting_controller.py L81–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L81-L92) `SubcontractingController.validate`; [stock_controller.py L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L151-L151) `StockController.validate`; [stock_controller.py L405–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L405-L492) `StockController.validate_serialized_batch`; [stock_controller.py L3752–3777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3752-L3777) `get_unusable_outward_bundle_batches`

**Tests cited** `TestPurchaseInvoice.test_batch_expiry_for_purchase_invoice`

---

<a id="e-acc-pinv-je-728"></a>

### E-ACC-PINV-JE-728 · Source stock remaining in transit

`calculation` · trigger `called-by:update_stock_ledger` · applies to Purchase Invoice · confidence high

For a capped return sum active source warehouse movements restricted to original receipt detail outflows and inflows on other receipt items referencing it outside this parent. Negate the stock-precision sum. For a capped receipt take the earliest active delivery inflow there. Collect other receipt details for that delivery outside this parent, then submitted receipt rows among them or returning them. Skip the cap without an inflow or if the rounded sum of current and collected unrounded converted accepted plus rejected quantities exceeds it. Otherwise add all active source movements of collected details to the inflow and round at stock precision. Only a positive remainder limits movement.

**Conditions**

- [E-ACC-PINV-JE-358](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-358) selects a fresh capped movement.
- An empty other-receipt set contributes zero.

**Formula**

With positive remainder use the greater of return quantity and negative remainder, or the lesser of receipt quantity and remainder.

**Evidence** [purchase_invoice.py L1007–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1010) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2121) `PurchaseInvoice.on_cancel`; [buying_controller.py L1451–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1451-L1467) `BuyingController.get_source_warehouse_qty`; [buying_controller.py L1469–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1469-L1569) `BuyingController.get_qty_left_to_return`

---

<a id="e-acc-pinv-je-729"></a>

### E-ACC-PINV-JE-729 · Landed charge groups

`calculation` · trigger `called-by:make_item_gl_entries` · applies to Purchase Invoice · confidence high

Only with a truthy landed cost on some invoice item, read all submitted Landed Cost Purchase Receipt links for this invoice by receipt document. In each parent total the selected distribution basis over all voucher items, using applicable charges for manual distribution. For matching invoice items accumulate each tax separately by item code, purchase receipt item, expense, center, project and accounting dimensions, preferring charge values over voucher item values then null. For positive basis total prorate each charge amount and base amount independently. Otherwise add item applicable charges as base and divide them by charge exchange rate or unity for account value. No explicit rounding occurs.

**Conditions**

- Some item has landed cost and submitted links exist.
- Only items referencing this invoice contribute, while all items determine the divisor.

**Formula**

Positive total allocation in each currency = charge × item basis / total basis.

**Evidence** [purchase_invoice.py L1195–1200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1195-L1200) `PurchaseInvoice.make_item_gl_entries`; [stock_controller.py L1627–1704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1627-L1704) `StockController.has_landed_cost_amount`; [landed_cost_voucher.py L759–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L759-L770) `get_lcv_dimension_fields`

**Tests cited** `TestPurchaseInvoice.test_provisional_accounting_entry`, `TestPurchaseInvoice.test_adjust_incoming_rate`, `TestPurchaseInvoice.test_landed_cost_on_an_internal_transfer_invoice`

---

<a id="e-acc-pinv-je-730"></a>

### E-ACC-PINV-JE-730 · Payment balance for a manually refreshed invoice

`calculation` · trigger `called-by:update_supplier_outstanding` · applies to Purchase Invoice · confidence high

For a named invoice and supplier, restrict linked payment ledger rows to this party type and name and the supplied account when present. Independently sum base and account amounts for entries on this invoice and entries against it, grouping each by voucher type, number, party type and party. Left join the second sums to the first on these keys and account. The second sum gives outstanding. No date, sign, ordering or limit filter applies here.

**Conditions**

- The paid or write-off path requests manual outstanding calculation under [E-ACC-PINV-JE-234](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-234).

**Formula**

Paid = voucher sum − against-voucher sum in each currency.

**Evidence** [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [utils.py L2332–2365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2332-L2365) `update_voucher_outstanding`; [utils.py L2499–2519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2499-L2519) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2577–2660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2577-L2660) `QueryPaymentLedger.query_for_outstanding`; [utils.py L2661–2721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2661-L2721) `QueryPaymentLedger.query_for_outstanding`

**Tests cited** `TestPurchaseInvoice.test_auto_allocated_advance_leaves_room_for_write_off`

---

<a id="e-acc-pinv-je-731"></a>

### E-ACC-PINV-JE-731 · Purchase ledger row defaults

`defaulting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

Use supplied or invoice posting date to select a company fiscal year. Start with voucher identity, header project and remarks, opening default No, no party and zero base and account movements. Take the first subtype hook result if truthy, otherwise Debit Note for a return or the invoice type. Run regional and application extensions, take each accounting dimension from a populated item value or the header, skip lists and dictionaries, then apply explicit row values last. Fill absent against-voucher type and number independently from the header. The shared constructor skips automatic transaction amounts for invoices.

**Conditions**

- Build a general ledger row for a Purchase Invoice.

**Refused when**

- Multiple fiscal years require assigning the company to a fiscal year.

**Evidence** [purchase_invoice.py L1326–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1326-L1343) `PurchaseInvoice.make_item_gl_entries`; [accounts_controller.py L1688–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1766) `AccountsController.get_gl_dict`; [accounts_controller.py L1768–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1768-L1820) `AccountsController.get_gl_dict`; [accounts_controller.py L5561–5569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5561-L5569) `<module>`

---

<a id="e-acc-pinv-je-732"></a>

### E-ACC-PINV-JE-732 · Account movement defaults

`calculation` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

For a named account use supplied currency or resolve from account with company fallback. Use the supplied transaction exchange rate or invoice conversion rate. Retain any nonzero account movement. On either side with nonzero base and numerically zero account amount copy local base directly or divide foreign base by rate and round to two places under [E-ACC-PINV-JE-655](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-655).

**Conditions**

- An invoice row has a ledger account.
- Conversion fills only missing or zero account amounts on nonzero base sides.

**Refused when**

- A foreign currency without a conversion rate is refused even when account movements were supplied.

**Formula**

Foreign account movement = round(base / rate, 2).

**Evidence** [purchase_invoice.py L1326–1343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1326-L1343) `PurchaseInvoice.make_item_gl_entries`; [accounts_controller.py L1744–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1744-L1766) `AccountsController.get_gl_dict`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`

---

<a id="e-acc-pinv-je-733"></a>

### E-ACC-PINV-JE-733 · Payment and advance cancellation

`posting` · trigger `on_cancel` · applies to Purchase Invoice, Journal Entry · confidence high

For receivables reverse debit less credit and for payables reverse credit less debit in base and account currencies. Default missing target type and number separately to the current voucher. With advance number first create an advance movement for the reversed account amount referencing that advance, with Submit event for a self target and Adjustment otherwise. Also pass base and transaction rate for Employee Advance. Submit both applicable records ignoring permissions with the supplied advance and outstanding options.

**Conditions**

- A full reversal uses a company receivable or payable account.
- Advance movements require an advance reference.

**Steps**

1. In mutable mode delink originals by company, account type and account, party type and party, voucher and target identities without detail restriction. For advances match voucher, advance and event, changing original events to Cancel. Mark new reversals delinked.
2. In immutable mode keep the new movements linked and assign the supplied reversal date or today.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Reverse prior credit | Reverse prior debit | Opposite signed base and account movements, including referenced advances. | Cancellation preserves original links only under immutable accounting. |

**Evidence** [purchase_invoice.py L1063–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1063-L1065) `PurchaseInvoice.make_gl_entries`; [journal_entry.py L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1272) `JournalEntry.make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L755–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L767) `make_reverse_gl_entries`; [utils.py L2163–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2163-L2256) `get_payment_ledger_entries`; [utils.py L2260–2316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2260-L2316) `<module>`; [utils.py L2424–2468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2424-L2468) `delink_original_entry`

**Tests cited** `TestPurchaseInvoice.test_purchase_invoice_cancellation_post_account_freezing_date`, `TestJournalEntry.test_multi_currency`

---

<a id="e-acc-pinv-je-734"></a>

### E-ACC-PINV-JE-734 · Browser precision and tie breaking

`calculation` · trigger `client` · applies to Purchase Invoice · confidence high

Missing or empty values and unparseable strings become zero. Normalize grouping and decimal separators before numeric parsing. Without decimal precision leave the value unrounded. Form precision prefers field metadata, then configured currency decimals or currency format for money, otherwise float precision or three. For rounding prefer the passed method then system default then legacy banker rounding. Scale by ten to the requested places, restore sign and undo the scale.

**Conditions**

- Browser amount conversion requests a numeric value.
- Rounding requires decimal precision.

**Steps**

1. Legacy rounding takes the scaled magnitude to eight decimals. At zero precision exact halves go to even, otherwise round nearest with halves away from zero.
2. Modern banker rounding sends halves to even, treating distances below tolerance as ties when tolerance is below half. Otherwise only an exact half counts.
3. Commercial rounding adds tolerance to the magnitude unless it reaches a quarter, then rounds nearest with halves away from zero. Both modern methods return zero directly for zero.

**Refused when**

- An unknown rounding method raises an error.

**Formula**

Tolerance = two raised to the power of the base-two logarithm of scaled magnitude minus fifty-two.

**Evidence** [purchase_invoice.js L135–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L135-L135) `<module>`; [purchase_invoice.js L446–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L446-L460) `<module>`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L208–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L281) `<module>`; [meta.js L368–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/meta.js#L368-L390) `<module>`

---

<a id="e-acc-pinv-je-735"></a>

### E-ACC-PINV-JE-735 · Browser outstanding after payment edits

`calculation` · trigger `client` · applies to Purchase Invoice · confidence high

Leave outstanding unchanged on returns, after draft or when company equals represented company. Otherwise round grand total, advance and write-off in their fields. Use transaction values when party account and invoice currencies agree and base values otherwise. Choose a truthy rounded total before grand total and round the chosen base value before subtraction. Subtract advance and corresponding write-off, round at the respective grand total precision, round paid amount and refresh its base equivalent. Clear both change amounts and deduct payment in the chosen currency, rounding at outstanding precision.

**Conditions**

- The invoice is a nonreturn draft outside the represented company.
- Currency equality selects transaction values.

**Formula**

Outstanding = round(rounded amount due − paid, outstanding precision).

**Evidence** [purchase_invoice.js L429–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L429-L461) `<module>`; [taxes_and_totals.js L1171–1217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1171-L1217) `<module>`; [taxes_and_totals.js L1232–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1232-L1244) `<module>`; [taxes_and_totals.js L1380–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1380-L1406) `<module>`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `<module>`

---

<a id="e-acc-pinv-je-736"></a>

### E-ACC-PINV-JE-736 · Browser allocation and automatic write-off

`calculation` · trigger `client` · applies to Purchase Invoice · confidence high

On an allocation edit round each advance at its allocated precision and their sum at total advance precision. With automatic write-off clear the transaction write-off before recalculating outstanding under [E-ACC-PINV-JE-735](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-735). Only if automatic write-off is enabled then copy outstanding at write-off precision, convert to base at base write-off precision and repeat outstanding calculation. The initial reset does not explicitly clear base write-off.

**Conditions**

- An advance allocation changes.
- Automatic write-off controls reset and second calculation.

**Formula**

Base write-off = round(rounded write-off × conversion rate, base write-off precision).

**Evidence** [purchase_invoice.js L458–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L458-L461) `<module>`; [taxes_and_totals.js L1155–1169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1155-L1169) `<module>`; [taxes_and_totals.js L1408–1421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1408-L1421) `<module>`

---

<a id="e-acc-pinv-je-737"></a>

### E-ACC-PINV-JE-737 · Buying terms validation and rendering

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Before defaulting validate any selected buying template. On the terms event, if a new invoice has neither template nor terms, choose the readable enabled buying default of its company. For a readable selection clear old text if the template changed but the text stayed equal to its saved value. Render only missing text from a populated permitted buying template in the restricted environment of its last editor using invoice data. Draft display alerts on rendering or permission failure.

**Conditions**

- A blank template skips initial validation.
- Default insertion requires no prior terms or selection.
- Rendering requires a readable selection and missing terms.

**Refused when**

- Disabled terms are refused.
- A template outside buying is refused.
- Rendering rejects prohibited double-underscore attribute access.
- Template or argument errors block normal rendering.
- Template access is required to render.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [terms_and_conditions.py L187–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L224) `validate_terms_and_conditions`; [terms_and_conditions.py L227–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L227-L233) `clear_stale_terms`; [terms_and_conditions.py L255–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L255-L263) `get_terms_module`; [terms_and_conditions.py L45–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L45-L71) `get_terms_and_conditions`; [accounts_controller.py L915–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L951) `AccountsController.set_missing_terms`

**Tests cited** `TestPurchaseInvoice.test_terms_added_after_save`

---

<a id="e-acc-pinv-je-738"></a>

### E-ACC-PINV-JE-738 · Purchase eligibility and duplicate keys

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For coded rows query matching Item names with purchase eligibility off, using subcontract eligibility instead for the old flow. Skip the query when every code is blank. Check duplicates directly without stock update and after stock-item validation with it. Compare coded rows by item plus receipt, order, material request and supplier quotation references. A difference in detail identifier alone does not distinguish them.

**Conditions**

- Item eligibility applies to coded rows.
- Duplicate refusal requires repeated keys and the multiple item option off.

**Settings**

- Buying Settings `allow_multiple_items` defaults off.

**Refused when**

- Report every matching ineligible item and the required item setting.
- A repeated key is refused when multiple items are disallowed.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L62–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L62-L89) `BuyingController.validate`; [buying_controller.py L2134–2142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2134-L2142) `BuyingController.validate_items`; [buying_controller.py L2157–2195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2157-L2195) `validate_item_type`; [utils.py L54–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L80) `validate_for_items`; [buying_settings.json L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L97-L102) `<module>`

---

<a id="e-acc-pinv-je-739"></a>

### E-ACC-PINV-JE-739 · Accepted quantity in stock units

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Overwrite stock quantity with numeric accepted quantity times numeric conversion factor. Missing operands convert to zero but a coded row requires a truthy factor. Round the product at stock quantity precision only if editing stock units is allowed or the stock unit requires whole numbers. The invoice does not set a separate received stock quantity here.

**Conditions**

- The row has a stock quantity field.
- Rounding depends on editable stock units or a whole-number stock unit.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` defaults off.

**Refused when**

- A coded row without conversion factor requires one.

**Formula**

Unrounded stock quantity = numeric quantity × numeric factor.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L66–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L66-L69) `BuyingController.validate`; [buying_controller.py L1337–1366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1337-L1366) `BuyingController.set_qty_as_per_stock_uom`; [stock_settings.json L390–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_settings/stock_settings.json#L390-L394) `<module>`

**Tests cited** `TestPurchaseInvoice.test_stock_updating_invoice_values_the_stock_qty_the_ledger_posts`

---

<a id="e-acc-pinv-je-740"></a>

### E-ACC-PINV-JE-740 · Receipt arithmetic during buying validation

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

Only for stock updates, fill a numerically zero received quantity from accepted plus rejected when either is nonzero. Round at received precision. On nonreturns prohibit negative values in all three fields. For both directions compare the sum and received amount rounded independently at received precision. Later receipt normalization is separate under [E-ACC-PINV-JE-682](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-682).

**Conditions**

- Stock update is active.
- The sign test excludes returns.

**Refused when**

- A negative received, accepted or rejected value identifies the field and item.
- An unequal rounded receipt total blocks the row.

**Formula**

round(received) = round(accepted + rejected) at received precision.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L66–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L66-L89) `BuyingController.validate`; [buying_controller.py L1372–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1372-L1406) `BuyingController.set_received_qty`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-741"></a>

### E-ACC-PINV-JE-741 · Rejected stock destination

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On a stock-updating return clear an existing rejected warehouse for zero numeric rejects. For all stock updates default a missing destination for nonzero rejects from the header. Compare any remaining rejected warehouse with the accepted one even on a nonreturn row with zero rejects.

**Conditions**

- The invoice updates stock.
- Only returns lose an unused rejected warehouse.

**Refused when**

- Nonzero rejects without a row or header warehouse block validation.
- An identical rejected and accepted warehouse blocks the row.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L83–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L86) `BuyingController.validate`; [buying_controller.py L1367–1370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1367-L1370) `BuyingController.validate_purchase_return`; [subcontracting_controller.py L538–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L538-L553) `SubcontractingController.validate_rejected_warehouse`

**Tests cited** `TestPurchaseInvoice.test_internal_transfer_invoice_with_rejected_qty`

---

<a id="e-acc-pinv-je-742"></a>

### E-ACC-PINV-JE-742 · Warehouse checks and address refresh

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For distinct populated warehouse, target and source values across items and packed items, reject disabled, other-company and group warehouses in that order. A warehouse without company passes the company check. Check each remaining populated item source against destination and subcontract status. Render populated supplier, shipping, dispatch and billing addresses into their display fields without a permission check, leaving blank inputs alone.

**Conditions**

- Validate populated warehouse fields.
- Render only named addresses.

**Refused when**

- A disabled warehouse is unusable.
- A populated different company prevents use.
- A group requires a leaf warehouse.
- Source cannot equal accepted destination.
- Subcontracted invoices cannot specify a row source warehouse.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L71–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L71-L73) `BuyingController.validate`; [buying_controller.py L778–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L778-L808) `BuyingController.validate_from_warehouse`; [stock_controller.py L2010–2028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2010-L2028) `StockController.validate_warehouse`; [utils.py L644–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L675) `validate_warehouse_company`

---

<a id="e-acc-pinv-je-743"></a>

### E-ACC-PINV-JE-743 · Stock receipt item checks

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

On a stock update look up the bin by item and warehouse. Where the metadata includes the fields, set numeric projected quantity or zero and zero ordered quantity, preserving received quantity. Fetch the first item by name. Require a warehouse for a stock item with quantity unless supplier delivered at this stage. Check end of life against today, ignoring a blank or all-zero date, then disabled status. Run [E-ACC-PINV-JE-738](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-738) duplicate screening last.

**Conditions**

- The invoice updates stock.
- The warehouse check at this stage requires a stock item, quantity and no supplier delivery.

**Refused when**

- A missing item blocks the row.
- A missing required stock warehouse blocks the row.
- An item at or beyond end of life is refused.
- A disabled item is refused.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L88) `BuyingController.validate`; [utils.py L54–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L62) `validate_for_items`; [utils.py L82–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L82-L124) `set_stock_levels`; [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `validate_end_of_life`

---

<a id="e-acc-pinv-je-744"></a>

### E-ACC-PINV-JE-744 · Net putaway limit

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For stock updates first seek any enabled putaway rule, limited to one. If present net movements per item and nonblank warehouse. Add separately rounded stock-unit accepted and rejected quantities to destinations and subtract the source quantity including applicable rejects under [E-ACC-PINV-JE-358](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-358) before transit capping. Keep only positive nets at capacity precision. Select all enabled rules for the resulting items and warehouses and check only exact pairs. Compare each rounded net with rounded available space using today and the current time, irrespective of the invoice date.

**Conditions**

- Stock is updated and there is an enabled rule.
- Only net receipts with matching enabled rules consume capacity.

**Refused when**

- Stock lookup requires Item read access.
- Excess requires a lower quantity or changed putaway rule.

**Edge cases**

- Select one balance ordered by posting timestamp then creation descending. Missing stock counts as zero.

**Formula**

Available space = round(maximum of zero and capacity less quantity after latest active item and warehouse movement through now, capacity precision).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L89) `BuyingController.validate`; [buying_controller.py L1663–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1663-L1677) `BuyingController.get_stock_movements`; [buying_controller.py L1571–1579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1571-L1579) `BuyingController.get_received_stock_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [stock_controller.py L2399–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2399-L2402) `StockController.validate_putaway_capacity`; [putaway_rule.py L533–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L579) `validate_putaway_capacity`; [putaway_rule.py L122–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L130) `_get_available_putaway_capacity`; [utils.py L149–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L149-L165) `_get_stock_balance`; [utils.py L180–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L180-L180) `_get_stock_balance`; [utils.py L207–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L207-L208) `_get_stock_balance`; [stock_ledger.py L2829–2877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2829-L2877) `get_previous_sle`; [stock_ledger.py L2897–2938](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2897-L2938) `get_stock_ledger_entries`

---

<a id="e-acc-pinv-je-745"></a>

### E-ACC-PINV-JE-745 · Legacy subcontract checks

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

During stock update require a supplier warehouse only for a subcontracted invoice using the old flow. The bill check compares each row object to a cached list of matching subcontracted item names, so a normal document row does not match the strings. The reserve warehouse test belongs only to orders. Outside the combined subcontract and legacy condition clear every populated row bill of materials. The legacy flag independently calls supplied-material generation.

**Conditions**

- Only stock updates reach this check.
- The warehouse and bill gates require subcontracting and the old flow.

**Refused when**

- A missing supplier warehouse blocks a legacy subcontract invoice.
- If the row itself passes the name-list membership test, a missing bill blocks that item.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L83–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L95) `BuyingController.validate`; [buying_controller.py L1307–1336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1307-L1336) `BuyingController.validate_for_subcontracting`; [subcontracting_controller.py L1949–1959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1949-L1959) `SubcontractingController.sub_contracted_items`

---

<a id="e-acc-pinv-je-746"></a>

### E-ACC-PINV-JE-746 · Valuation tax eligibility

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

If no item master is stock and no row indicates a fixed asset, convert valuation-only and combined taxes to Total and notify when changed. Then test only remaining valuation-only deductions. Permit heads found among distinct nondraft purchase tax deductions with Valuation category on source orders, receipts, invoices, quotations, amended or returned originals or the document named by Auto Repeat. Drop empty source names and allow no exceptions with no sources. Cancelled source tax rows qualify.

**Conditions**

- Category normalization requires no stock or fixed assets.
- Only a remaining valuation-only deduction requires prior evidence.

**Refused when**

- Refuse a deduction with valuation-only category unless its account has matching source evidence.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L69-L70) `BuyingController.validate`; [buying_controller.py L636–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L636-L683) `BuyingController.validate_stock_or_nonstock_items`; [buying_controller.py L772–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L772-L776) `BuyingController.get_asset_items`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [accounts_controller.py L4075–4094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4075-L4094) `is_deduct_with_valuation`

---

<a id="e-acc-pinv-je-747"></a>

### E-ACC-PINV-JE-747 · Return share of actual valuation charges

`calculation` · trigger `called-by:set_missing_values` · applies to Purchase Invoice · confidence high

While filling stock invoice defaults require a linked return, Actual valuation or combined charges, and original invoice detail links on every item. Match each tax to the next unused original charge of that kind by account and description. Spread its original base tax amount under [E-ACC-PINV-JE-262](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-262) across coded items or just stock and asset items when full allocation is enabled. Aggregate negated, separately rounded accepted and rejected stock quantities by original detail, counting a rejected-warehouse-only return as rejected. For an original with accepted units include rejects in both numerator and denominator only if billed, otherwise for a fully rejected original use just rejects. Skip zero denominators, leave unmatched charges intact and write the negative rounded quotient in invoice currency.

**Conditions**

- Missing values are being set on a stock-updating linked return.
- All rows trace to original details and charges match.

**Formula**

Return tax = −round(sum(original row share × returned units / original carrying units) / conversion rate, tax amount precision).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L60) `BuyingController.validate`; [buying_controller.py L569–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L569-L605) `BuyingController.set_missing_values`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L1121–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1155) `BuyingController._spread_charge_over_items`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [return_charges.py L12–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L12-L88) `ReturnChargesService.__init__`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`

**Tests cited** `TestPurchaseInvoice.test_debit_note_reverses_only_the_valuation_charge_it_carried`

---

<a id="e-acc-pinv-je-748"></a>

### E-ACC-PINV-JE-748 · Previous-row charge basis

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

Set the item-wise allocation flag to zero for charges other than previous row amount or total. For those two default to one. Only for linked returns read the original purchase taxes by parent type, name and these charge types without status filter or explicit ordering. Use the integer value from the last match by charge type and account, preserving an original zero.

**Conditions**

- All invoice taxes are processed.
- Original overrides require a linked return and matching charge.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L991–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L991-L1015) `BuyingController.set_allocate_by_item_wise_tax`

---

<a id="e-acc-pinv-je-749"></a>

### E-ACC-PINV-JE-749 · Valuation charge allocation

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

Use only valuation and combined categories. Negate discounted base for deductions. Pool On Net Total amounts, keeping each head and sign. Spread each full-stock Actual charge across coded stock and fixed asset items only and other non-item-wise charges individually over all coded items under [E-ACC-PINV-JE-262](/kb/rules/e-acc-pinv-je-3/#e-acc-pinv-je-262). Instead for quantity charges and flagged previous-row charges with nonzero numeric discounted base use signed item amounts. Match by tax index on an available calculation breakdown or by saved tax name and child link otherwise, taking the last amount per item index for each tax.

**Conditions**

- Only valuation and combined tax rows contribute.
- Full-stock restriction requires an Actual charge with the flag.
- Previous-row breakdown requires the allocation flag and nonzero base.

**Formula**

Item charge = sum of individually allocated shares and signed item-wise amounts.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L902–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L924) `BuyingController.update_valuation_rate`; [buying_controller.py L1034–1059](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1059) `BuyingController.get_tax_details`; [buying_controller.py L1078–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1078-L1155) `BuyingController.distribute_actual_tax_amount`; [buying_controller.py L2244–2255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2255) `is_valued_by_item_wise_tax`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`

---

<a id="e-acc-pinv-je-750"></a>

### E-ACC-PINV-JE-750 · Net total valuation tax residual

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

For coded rows with accepted or rejected quantity, compute each On Net Total contribution from the parsed item tax map, skipping inapplicable rates and treating absent rates as zero. Use base net amount unless sales incoming rate is populated, then use accepted quantity times that rate. Subtract each signed result from the pool before testing stock or asset eligibility. The iteration position matching maximum row index takes the remaining pool. Only stock and asset items receive item tax rounded at their field precision including [E-ACC-PINV-JE-749](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-749) shares. Other rows get zero valuation rate.

**Conditions**

- A code and either quantity are needed to consume the pool.
- Only stock or fixed asset items receive the tax write.

**Formula**

Head contribution = signed basis × numeric head rate / 100.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L902–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L945) `BuyingController.update_valuation_rate`; [buying_controller.py L987–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L987-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1061–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1061-L1076) `BuyingController.get_item_tax_amount`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-acc-pinv-je-751"></a>

### E-ACC-PINV-JE-751 · Stock valuation rate

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

After item tax assignment round row floats except the factor and replace a numeric zero factor by unit lookup or one. Start with base net amount. For sales incoming rate substitute rounded accepted stock quantity times incoming rate divided by factor, using rejected quantity when accepted is zero on internal receipts. For zero basis with rejects and rejected valuation enabled use rejected quantity times base net rate. Divide by rounded accepted stock units plus separately rounded rejects only when billed. A zero divisor falls back first to rounded rejected units, then unrounded accepted units times factor. Apply the regional extension after all rows.

**Conditions**

- [E-ACC-PINV-JE-750](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-750) selects a coded stock or asset row with quantity.
- Billing rejects requires stock update, no internal transfer and both buying switches.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` defaults off and `bill_for_rejected_quantity_in_purchase_invoice` defaults on.

**Edge cases**

- There is no final explicit rate rounding or additional zero divisor guard.

**Formula**

Valuation rate = (basis + item tax + landed cost + legacy supplied cost or, in place of supplied cost, purchase invoice amount difference) / chosen stock quantity.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L940–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L940-L989) `BuyingController.update_valuation_rate`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `BuyingController.get_valued_stock_qty`; [buying_controller.py L1408–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1415) `BuyingController.get_internal_transfer_qty`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `get_transit_amount`; [buying_controller.py L2198–2200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2198-L2200) `<module>`; [buying_settings.py L77–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L116) `is_rejected_material_valued`; [buying_settings.json L141–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L141-L145) `<module>`; [buying_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L248-L254) `<module>`

**Tests cited** `TestPurchaseInvoice.test_stock_updating_invoice_values_the_stock_qty_the_ledger_posts`

---

<a id="e-acc-pinv-je-752"></a>

### E-ACC-PINV-JE-752 · Legacy supplied cost

`calculation` · trigger `validate` · applies to Purchase Invoice · confidence high

In old-flow valuation sum only supplies referencing the current invoice item name. With rate refresh enabled and a stock raw material, request valuation at the supplier warehouse and invoice date and time with negative consumption, child identity and bundle, serial and batch data. Replace the rate only when positive. For every matching supply write consumed quantity times rate rounded at its amount precision. Store their sum on the invoice item before computing its rate.

**Conditions**

- Legacy flow is active and the item is being valued.
- Rate reset defaults on and requires a stock raw material.

**Formula**

Supplied cost = sum(round(consumption × rate, supplied amount precision)).

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L97–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L97-L100) `BuyingController.validate`; [buying_controller.py L970–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L970-L985) `BuyingController.update_valuation_rate`; [subcontracting_controller.py L1822–1850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1850) `SubcontractingController.get_supplied_items_cost`

---

<a id="e-acc-pinv-je-753"></a>

### E-ACC-PINV-JE-753 · Optional stock expense pair

`posting` · trigger `called-by:get_gl_entries` · applies to Purchase Invoice · confidence high

After stamping transaction currency on earlier rows, only for stock-updating invoices with expense booking enabled process stock codes. Resolve the purchase expense and contra pair from item, replacing the pair with group then brand defaults while expense is missing. Fill each remaining blank independently from company and validate both before testing amount. Debit purchase expense and credit its contra with item center and row context, omitting a zero net.

**Conditions**

- Stock update and expense booking are enabled.
- Only stock items require accounts.
- Skip zero after separately rounded subtraction.

**Settings**

- Accounts Settings `book_stock_expense_gl_entries` defaults off.

**Refused when**

- Missing purchase expense requires company or item configuration.
- Missing contra requires company or item configuration.

**Formula**

Signed base amount = round(valuation rate × stock quantity, base amount precision) − round(landed cost, same precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase expense | Purchase expense contra | Signed stock valuation less landed cost in company currency. | Reverse with the invoice under E-ACC-PINV-JE-367. |

**Evidence** [purchase_invoice.py L1128–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1128-L1131) `PurchaseInvoice.get_gl_entries`; [buying_controller.py L810–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L810-L881) `BuyingController.get_validated_purchase_expense_details`; [buying_controller.py L2217–2241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2217-L2241) `get_purchase_expense_account`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [accounts_settings.json L783–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L783-L787) `<module>`

---

<a id="e-acc-pinv-je-754"></a>

### E-ACC-PINV-JE-754 · Asset retention on debit notes

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

For a linked return seek submitted assets by original purchase invoice. If updating stock and all fixed asset rows identify original details, restrict this first test to assets without invoice detail. Only for stock updates then group current absolute fixed asset quantities by populated original detail. Read original quantities by name, deduct summed absolute quantities of other submitted returns by detail and current return quantities. Compare remaining quantity with summed asset quantity of all draft and submitted assets for each detail, reporting the first current row for the detail.

**Conditions**

- The invoice is a return.
- The first test requires a return reference.
- The second requires stock update and referenced fixed assets.

**Refused when**

- A submitted asset matching the first test must be cancelled.
- Excess linked quantity requires deleting draft assets or cancelling submitted assets.

**Formula**

Retained quantity = original quantity − prior absolute returns − current absolute returns.

**Evidence** [purchase_invoice.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L303-L303) `PurchaseInvoice.validate`; [buying_controller.py L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L74-L74) `BuyingController.validate`; [buying_controller.py L685–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L685-L770) `BuyingController.validate_asset_return`; [buying_controller.py L2203–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2203-L2214) `get_linked_asset_qty`

---

<a id="e-acc-pinv-je-755"></a>

### E-ACC-PINV-JE-755 · Create draft assets before submission checks

`state` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Before withholding submission on nonreturn stock updates fetch asset creation flags, series and grouping by fixed item names. Report manual creation for items without automatic creation. With automatic creation require a series and create one asset for a grouped row or one per integer unit otherwise. Show links through five created assets per row and a count above five. If any manual creation is needed display all messages as alerts.

**Conditions**

- The invoice is a nonreturn stock update with fixed assets.
- Only automatic item settings create records.

**Refused when**

- An automatically created asset needs an item naming series.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [buying_controller.py L1882–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1890) `BuyingController.on_submit`; [buying_controller.py L1931–2001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1931-L2001) `BuyingController.process_fixed_asset`; [buying_controller.py L2145–2154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2145-L2154) `get_asset_item_details`

---

<a id="e-acc-pinv-je-756"></a>

### E-ACC-PINV-JE-756 · Initialize a purchased asset

`state` · trigger `on_submit` · applies to Purchase Invoice · confidence high

Require location. Set the draft asset’s item, name, series, category, location, supplier, company, posting date as purchase date, invoice and detail links and disable depreciation. Use row quantity for grouped assets or one otherwise. Fill missing dimensions including cost center and project from item row, header then company default. Populate missing category and finance books from the category configuration, using its depreciation parameters, salvage percentage and start date or month end of availability or today. Default a missing company owner to invoice company for company-owned assets. Bypass validation and mandatory checks and insert directly.

**Conditions**

- Automatic creation under [E-ACC-PINV-JE-755](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-755) requires an asset instance.

**Refused when**

- Missing asset location blocks creation.

**Formula**

Purchase and net amounts = valuation rate × (conversion factor or unity) × asset quantity. Expected end value = net amount × salvage percentage / 100.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [buying_controller.py L1942–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1942-L1961) `BuyingController.auto_make_assets`; [buying_controller.py L2003–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2003-L2051) `BuyingController.make_asset`; [asset.py L430–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L430-L445) `Asset.set_missing_values`; [asset.py L1462–1482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1462-L1482) `get_finance_books_from_category`

---

<a id="e-acc-pinv-je-757"></a>

### E-ACC-PINV-JE-757 · Cancel fixed asset links

`state` · trigger `on_cancel` · applies to Purchase Invoice · confidence high

For nonreturns after parent cancellation and last rate update, a stock-updating invoice force deletes the movement selected by reference name alone without explicit order. Regardless of stock update read assets by invoice and fixed item code without status restriction. With current automatic creation enabled force delete every movement referencing each asset through a movement item and the asset itself. Otherwise skip cancelled assets, block submitted ones and clear invoice and supplier on drafts. Save drafts bypassing validation, submitted-edit checks and mandatory checks.

**Conditions**

- Only nonreturns reach buying asset cleanup.
- Automatic creation is read at cancellation.

**Refused when**

- A manually managed submitted asset requires cancellation before invoice cancellation.

**Evidence** [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1892–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1892-L1905) `BuyingController.on_cancel`; [buying_controller.py L2053–2100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2053-L2100) `BuyingController.update_fixed_asset`

---

<a id="e-acc-pinv-je-758"></a>

### E-ACC-PINV-JE-758 · Maintain the item last purchase rate

`state` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Invoice · confidence high

On nonreturn submission after asset processing and on nonreturn cancellation before asset cleanup skip internal suppliers, disabled rate maintenance and free rows. Use the most recent qualifying other purchase under [E-ACC-PINV-JE-759](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-759) if cancelling or its date is strictly later than the invoice date. Otherwise on submission use current base net rate per stock unit. Cancellation without history writes zero. Update the Item without changing its modification timestamp.

**Conditions**

- The invoice is not a return or internal purchase.
- Last purchase updates are enabled and the item is not free.

**Settings**

- Buying Settings `disable_last_purchase_rate` defaults off.

**Refused when**

- A coded row needing current rate requires a nonzero conversion factor.

**Formula**

Current rate = numeric base net rate / numeric conversion factor without explicit rounding.

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1882–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1905) `BuyingController.on_submit`; [utils.py L15–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L15-L51) `update_last_purchase_rate`; [buying_settings.json L162–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L162-L166) `<module>`

**Tests cited** `TestPurchaseInvoice.test_last_purchase_rate`

---

<a id="e-acc-pinv-je-759"></a>

### E-ACC-PINV-JE-759 · Previous purchase rate candidates

`calculation` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Invoice · confidence high

For each of Purchase Order, Purchase Receipt and Purchase Invoice join submitted external parents to nonfree matching item rows excluding this document name and excluding receipt and invoice returns. No company filter applies. Take one order by descending transaction date then name, one receipt and one invoice each by descending posting date, time and name. Compare winners by date alone, preferring order then receipt then invoice on ties. A missing history yields no candidate.

**Conditions**

- Last rate maintenance applies under [E-ACC-PINV-JE-758](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-758).

**Formula**

Historical rate = selected base net rate × (one / selected conversion factor).

**Evidence** [purchase_invoice.py L981–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L981-L985) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2094–2101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2094-L2101) `PurchaseInvoice.on_cancel`; [buying_controller.py L1882–1900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1900) `BuyingController.on_submit`; [utils.py L25–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L25-L42) `update_last_purchase_rate`; [item.py L1589–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1666) `get_last_purchase_details`

**Tests cited** `TestPurchaseInvoice.test_last_purchase_rate`

---
