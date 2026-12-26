---
title: "E-BUY: rules 001 to 121"
description: "Rule catalogue for Buying, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Buying](/kb/trade/e-buy/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-buy-001"></a>

### E-BUY-001 · Global buying defaults

`defaulting` · trigger `validate` · applies to Buying Settings · confidence high

Validation writes the supplier group, supplier naming choice, same-rate flag and buying price list to database defaults under their own keys. Null becomes empty text and other values survive unchanged.

**Evidence** [buying_settings.py L52–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L52-L55) `BuyingSettings.validate`

---

<a id="e-buy-002"></a>

### E-BUY-002 · Supplier series migration

`naming` · trigger `validate` · applies to Buying Settings · confidence high

Choosing Naming Series for `supp_master_name` makes the supplier series visible and required through property overrides. Fill every blank or null existing series with the default, tolerating a missing series configuration. Other modes hide the series and remove its requirement. Leave `supplier_name` visibility and requirement untouched in either case.

**Conditions**

- Fill every blank or null existing series with the default, tolerating a missing series configuration.

**Settings**

- Buying Settings.`supp_master_name` controls series use.

**Evidence** [buying_settings.py L57–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L57-L64) `BuyingSettings.validate`; [naming.py L9–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/naming.py#L9-L39) `<module>`

---

<a id="e-buy-003"></a>

### E-BUY-003 · Rejected value dependency

`defaulting` · trigger `validate` · applies to Buying Settings · confidence high

Clear `set_valuation_rate_for_rejected_materials` when billing rejected quantities is off. Enabling billing leaves the valuation choice untouched.

**Conditions**

- Clear `set_valuation_rate_for_rejected_materials` when billing rejected quantities is off.

**Settings**

- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` permits valuation.

**Evidence** [buying_settings.py L66–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L66-L67) `BuyingSettings.validate`

---

<a id="e-buy-004"></a>

### E-BUY-004 · Invoice landed cost exclusion

`defaulting` · trigger `before_save` · applies to Buying Settings · confidence high

Before saving, force `set_landed_cost_based_on_purchase_invoice_rate` off if `maintain_same_rate` is enabled. Otherwise retain the selected cost basis.

**Conditions**

- Before saving, force `set_landed_cost_based_on_purchase_invoice_rate` off if `maintain_same_rate` is enabled.
- Otherwise retain the selected cost basis.

**Settings**

- Buying Settings.`maintain_same_rate` overrides invoice costing.

**Evidence** [buying_settings.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L69-L70) `BuyingSettings.before_save`; [buying_settings.py L72–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L72-L74) `BuyingSettings.check_maintain_same_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-005"></a>

### E-BUY-005 · Naming controls

`naming` · trigger `client` · applies to Buying Settings · confidence high

On each refresh of the Buying Settings form the browser creates the naming series controller if it does not exist yet, shows `naming_series_details` and the `configure` button only when `supp_master_name` is Naming Series, and in that case also loads the Supplier naming series into `naming_series_details`. When the user changes `supp_master_name` the same visibility rule is applied again; choosing Naming Series loads the Supplier series, and choosing another value empties `naming_series_details`. The `configure` button opens the naming series dialog for Supplier and writes the chosen options back into `naming_series_details`. Both refresh and the change handler draw a table of transaction naming for Supplier, Material Request, Request for Quotation, Purchase Order, Purchase Invoice and Purchase Receipt, leaving Supplier out unless `supp_master_name` is Naming Series.

**Conditions**

- The behaviour runs only in the browser form.

**Evidence** [buying_settings.js L4–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.js#L4-L57) `<module>`

---

<a id="e-buy-006"></a>

### E-BUY-006 · Transfer evidence

`validation` · trigger `called-by:is_rejected_material_valued` · applies to Purchase Receipt, Purchase Invoice · confidence high

Only a Purchase Receipt or Purchase Invoice with a detail identifier qualifies. Treat any populated cached source warehouse on that voucher item as a transfer without checking warehouse type. Missing evidence yields false.

**Conditions**

- Only a Purchase Receipt or Purchase Invoice with a detail identifier qualifies.
- Treat any populated cached source warehouse on that voucher item as a transfer without checking warehouse type.
- Missing evidence yields false.

**Porting notes**

- The same test is also called directly by Serial and Batch Bundle valuation for rejected bundles, in addition to the call from the rejected-value decision.

**Evidence** [buying_settings.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L96-L100) `is_material_from_in_transit_warehouse`

---

<a id="e-buy-007"></a>

### E-BUY-007 · Value rejected stock

`calculation` · trigger `called-by:is_rejected_material_valued` · applies to Purchase Receipt, Purchase Invoice · confidence high

Transfer evidence under [E-BUY-006](/kb/rules/e-buy-1/#e-buy-006) always permits stock value. Otherwise require the rejected valuation switch and, specifically for a Purchase Invoice, the rejected billing switch too. Other voucher types need only valuation.

**Conditions**

- Otherwise require the rejected valuation switch and, specifically for a Purchase Invoice, the rejected billing switch too.
- Other voucher types need only valuation.

**Settings**

- Buying Settings.`set_valuation_rate_for_rejected_materials` controls ordinary rejected value and `bill_for_rejected_quantity_in_purchase_invoice` gates invoice value.

**Edge cases**

- The decision is used by buying valuation, Purchase Receipt postings, Serial and Batch Bundle valuation and the invoice billing test ([E-BUY-008](/kb/rules/e-buy-1/#e-buy-008)).

**Formula**

Value allowed = transfer or (valuation and (other voucher or billing)).

**Evidence** [buying_settings.py L77–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L93) `is_rejected_material_valued`

---

<a id="e-buy-008"></a>

### E-BUY-008 · Whether an invoice bills rejected quantities

`calculation` · trigger `called-by:bills_rejected_quantity` · applies to Purchase Receipt, Purchase Invoice · confidence high

The helper `bills_rejected_quantity` answers no for any document other than a stock-updating Purchase Invoice (`update_stock` on). It also answers no for an internal transfer invoice, that is one with `is_internal_supplier` on whose `represents_company` equals its `company`. In every other case it returns the result of [E-BUY-007](/kb/rules/e-buy-1/#e-buy-007) for voucher type Purchase Invoice without a row identifier, so the in-transit transfer exception cannot apply.

**Conditions**

- Reject the billing option for anything except a stock-updating Purchase Invoice.
- Exclude internal suppliers representing the invoice company.
- Otherwise use [E-BUY-007](/kb/rules/e-buy-1/#e-buy-007) without detail identification, so the transfer exception cannot apply.

**Edge cases**

- The helper refuses nothing; a negative answer means only the accepted quantity is billed. It is consulted by the tax and total calculation and the buying controller for rows with a rejected quantity, and by return charge allocation.

**Evidence** [buying_settings.py L103–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L103-L116) `bills_rejected_quantity`

---

<a id="e-buy-009"></a>

### E-BUY-009 · Numeric conversion and rounding helper

`calculation` · trigger `called-by:update_last_purchase_rate, called-by:set_stock_levels, called-by:get_qty_to_order` · applies to Buying transactions · confidence high

The buying code converts values to numbers with the framework helper `flt`. A null value becomes 0, commas are removed from text, and a value that cannot be converted or rounded becomes 0, except that an unknown rounding method is raised. No rounding happens unless a precision is passed; the last-purchase-rate update passes none, so it stores unrounded figures. With a precision, the rounding method is the one passed by the caller, else the system setting, else the legacy form of bankers rounding.

**Conditions**

- Rounding applies only when a precision is supplied.

**Steps**

1. Legacy bankers rounding multiplies by the scale (only for non-zero precision), rounds that to 8 decimals, and rounds to an integer; an exact half goes to the even neighbour at zero precision and upward toward positive infinity otherwise; then divides by the scale.
2. Current bankers rounding keeps zero, takes the scaled magnitude rounded to 12 decimals, treats a fraction closer to one half than a tolerance of 2 to the power (base-two logarithm of the magnitude minus 52) as a tie when that tolerance is below 0.5, sends ties to even, restores the sign and unscales.
3. Commercial rounding keeps zero; when the floating-point spacing of the value is at least a quarter of the rounding step the exact binary value is quantized with halves away from zero, otherwise one spacing is added away from zero before rounding.

**Settings**

- System Settings.`rounding_method` selects the algorithm.

**Refused when**

- An unknown rounding method is configured or passed: the conversion raises a method error instead of falling back.

**Formula**

scale = 10 ^ precision; rounding step = 10 ^ -precision

**Evidence** [utils.py L42–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L42-L42) `update_last_purchase_rate`; [utils.py L49–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L49-L51) `update_last_purchase_rate`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-buy-010"></a>

### E-BUY-010 · Find the last purchase of an item

`defaulting` · trigger `called-by:update_last_purchase_rate` · applies to Buying transactions · confidence high

The last purchase of an item is found by taking, separately from purchase orders, purchase receipts and purchase invoices, the newest submitted line of that item that is not a free item and belongs to a non-internal supplier, leaving out the document currently being processed. Orders are ranked by transaction date and then name, newest first; receipts and invoices exclude returns and are ranked by posting date, posting time and name. Of these three candidates the one with the latest calendar date wins, and on equal dates the order is preferred over the receipt and the receipt over the invoice. An empty result is returned when there is no candidate.

**Conditions**

- The exclusion of the current document applies only when a name is supplied.

**Edge cases**

- No company filter is applied, so a purchase by any company can set the rate.
- Lines within the same voucher have no tie breaker.

**Porting notes**

- The result is cached for the duration of a request, so repeated lookups with the same arguments do not see later changes.

**Evidence** [utils.py L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L29-L30) `update_last_purchase_rate`; [item.py L1588–1601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1588-L1601) `get_last_purchase_details`; [item.py L1629–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1629-L1666) `get_purchase_voucher_details`

**Tests cited** `TestPurchaseOrder.test_last_purchase_rate_from_a_newer_purchase_invoice`

---

<a id="e-buy-011"></a>

### E-BUY-011 · Normalize prior prices to the requested unit

`calculation` · trigger `called-by:update_last_purchase_rate` · applies to Buying transactions · confidence high

The prices of the found line (company-currency price list rate, rate and net rate) are multiplied by the requested unit factor divided by the line's own `conversion_factor`, and the discount percentage is carried unchanged. Transaction-currency price list rate and rate are obtained by dividing by the requested exchange rate, and the discount amount is the positive part of price list rate minus rate, divided by the same exchange rate. A requested factor or exchange rate that is empty or zero counts as 1; the last-rate update asks with both at their default of 1, so it receives rates per stock unit. No rounding is applied.

**Edge cases**

- A previous line with a zero conversion factor causes a division failure.
- A rate above the price list rate is treated as margin, giving zero discount.

**Formula**

uom factor = (requested factor or 1) / previous conversion_factor; discount_amount = max(base_price_list_rate - base_rate, 0) / conversion_rate

**Evidence** [utils.py L30–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L30-L30) `update_last_purchase_rate`; [item.py L1603–1626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1603-L1626) `get_last_purchase_details`; [item.py L1589–1589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1589) `get_last_purchase_details`

**Tests cited** `TestPurchaseOrder.test_last_purchase_details_carry_discount_amount`, `TestPurchaseOrder.test_last_purchase_discount_amount_leaves_out_its_margin`

---

<a id="e-buy-012"></a>

### E-BUY-012 · Maintain the item last purchase rate

`state` · trigger `on_submit, on_cancel, called-by:update child items of a purchase order` · applies to Purchase Order, Purchase Receipt, Purchase Invoice, Item · confidence high

After submitting a purchase order, receipt or invoice, after cancelling one, and after updating the items of a submitted purchase order, the `last_purchase_rate` of every non-free line item is rewritten. Nothing happens for an internal supplier or when rate maintenance is disabled, and returns are skipped on both submit and cancel. When the newest other purchase is strictly newer than this document, or the document is cancelled and such a purchase exists, the rate is that purchase's company-currency net rate per stock unit. Otherwise, on submission, it is this line's `base_net_rate` divided by its `conversion_factor`. In every other case 0 is written.

**Conditions**

- The supplier is not internal (`is_internal_supplier`).
- Buying Settings `disable_last_purchase_rate` is off.
- The line is not a free item.
- The document is not a return.

**Steps**

1. Take the document date from `posting_date`, else `transaction_date`.
2. For each non-free line look up the last other purchase of the item.
3. Choose the history rate, the current line rate or zero as described.
4. Write the value to the Item without changing its modification time.

**Settings**

- Buying Settings.`disable_last_purchase_rate` suppresses all writes.

**Refused when**

- On submission or item update, a line with an item code and an empty or zero conversion factor needs its own rate: the action is refused, naming the row that requires a unit conversion factor.

**Edge cases**

- A purchase on the same date as this one does not override this document on submission.
- Later lines of the same item overwrite earlier ones.
- A line without an item code and without a factor is not refused.
- A line without an item code writes nothing to any item, because the direct database write ignores an empty record name on a table that is not a single settings record.

**Porting notes**

- Later duplicate lines can overwrite earlier ones.

**Formula**

current rate = base_net_rate / conversion_factor

**Evidence** [utils.py L15–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L15-L51) `update_last_purchase_rate`; [buying_controller.py L1882–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1890) `BuyingController.on_submit`; [buying_controller.py L1892–1899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1892-L1899) `BuyingController.on_cancel`; [accounts_controller.py L5416–5417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5416-L5417) `update_child_qty_rate`; [database.py L983–985](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L983-L985) `Database.set_value`

**Tests cited** `TestPurchaseOrder.test_update_items_keeps_last_purchase_rate_when_disabled`

---

<a id="e-buy-013"></a>

### E-BUY-013 · Initialize stock fields on item rows

`defaulting` · trigger `called-by:validate_for_items (validate of Purchase Order, Supplier Quotation, Request for Quotation, Material Request, Purchase Receipt, stock-updating Purchase Invoice)` · applies to Buying transactions · confidence high

The common item validation processes the rows one at a time: stock fields, item master lookup, warehouse check and eligibility check, and only after all rows the duplicate check. For each row the bin of its item and warehouse is read, `projected_qty` is set to the bin figure or 0, and `ordered_qty` and `received_qty` are reset to 0. Only fields that exist on the row type are written, and `received_qty` is left alone on Purchase Receipt Item and Purchase Invoice Item.

**Conditions**

- On purchase receipts and invoices the buying controller calls this for receipts and for invoices that update stock.

**Edge cases**

- Whatever a saved row held in `ordered_qty` (and in `received_qty`, outside receipt and invoice rows) is overwritten with 0 each time this validation runs, and `projected_qty` becomes 0 when the item has no bin in that warehouse or the row has no warehouse.

**Evidence** [utils.py L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L61) `validate_for_items`; [utils.py L82–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L82-L102) `set_stock_levels`; [buying_controller.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L87) `BuyingController.validate`; [purchase_order.py L225–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L225-L225) `PurchaseOrder.validate`; [supplier_quotation.py L135–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L135-L135) `SupplierQuotation.validate`; [request_for_quotation.py L90–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L90-L90) `RequestforQuotation.validate`; [material_request.py L221–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L221-L221) `MaterialRequest.validate`

---

<a id="e-buy-014"></a>

### E-BUY-014 · Item master lookup for each row

`validation` · trigger `called-by:validate_for_items` · applies to Buying transactions · confidence high

During the common item validation the Item record named by each row's `item_code` is read with its `is_stock_item`, `is_sub_contracted_item`, `end_of_life` and `disabled` values. When no record matches, the document is refused and the user is told the row and the item that does not exist. The values read are used by the warehouse check and the eligibility check that follow for the same row; `is_sub_contracted_item` is fetched but none of the cited steps uses it.

**Conditions**

- The row is being checked by the common item validation (rule [E-BUY-013](/kb/rules/e-buy-1/#e-buy-013) states which documents run it).

**Refused when**

- No item record matches the row's item code: the document is refused, naming the row number and the item.

**Edge cases**

- A row with no item code matches no item record either, so it is refused by the same check.

**Evidence** [utils.py L55–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L55-L59) `validate_for_items`; [utils.py L105–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L105-L115) `validate_item_and_get_basic_data`; [database.py L686–707](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L686-L707) `Database.get_values`

---

<a id="e-buy-015"></a>

### E-BUY-015 · Stock rows need a warehouse

`validation` · trigger `called-by:validate_for_items` · applies to Buying transactions · confidence high

For each row of the common item validation, a warehouse is required when the item is a stock item (`is_stock_item` equals 1), the row quantity `qty` is not empty or zero, the row has no `warehouse`, and the row is not marked `delivered_by_supplier` (a row type without that field counts as not marked). Otherwise the row passes this check.

**Conditions**

- `is_stock_item` equals 1.
- `qty` is non-zero; a negative quantity counts.
- `warehouse` is empty.
- `delivered_by_supplier` is empty or absent.

**Refused when**

- A stock row with a quantity and no warehouse that is not delivered by the supplier: the document is refused, naming the row and item and saying a warehouse is mandatory.

**Edge cases**

- Rows with a zero or missing quantity, and rows of non-stock items, may be left without a warehouse.

**Evidence** [utils.py L55–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L55-L59) `validate_for_items`; [utils.py L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L118-L124) `validate_stock_item_warehouse`

---

<a id="e-buy-016"></a>

### E-BUY-016 · Refuse expired and disabled items

`validation` · trigger `called-by:validate_for_items` · applies to Buying transactions · confidence high

After the warehouse check, each row's item is checked for eligibility. When the `end_of_life` passed in is empty or the `disabled` value passed in is null, both are read again from the Item. The item is refused if `end_of_life` is set, is not the all-zero date, and is today or earlier by the system's current date. It is then refused if `disabled` is set.

**Conditions**

- The check runs row by row inside the common item validation of buying documents.

**Refused when**

- The item's end of life date is today or in the past: refused, naming the item and that date.
- The item is disabled: refused, naming the item.

**Edge cases**

- An item whose end of life is today is already refused.
- The comparison uses the current date, not the document date, so a back-dated document cannot use an item that has since expired.

**Evidence** [utils.py L55–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L55-L59) `validate_for_items`; [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `validate_end_of_life`

---

<a id="e-buy-017"></a>

### E-BUY-017 · Duplicate source combination

`validation` · trigger `called-by:validate_for_items` · applies to Buying transactions · confidence high

A document may not repeat the same combination of item code, purchase receipt, purchase order, material request and supplier quotation references on two rows, unless Buying Settings `allow_multiple_items` is on. Rows without an item code are ignored, and any difference in one of the references makes rows distinct. Besides the common item validation, a purchase invoice that does not update stock runs this check on its own.

**Conditions**

- Rows without an item code are ignored.
- The setting is read only when a repeated combination exists.

**Settings**

- Buying Settings.`allow_multiple_items` permits repeats.

**Refused when**

- With multiple items disabled a repeated combination stops the document as a duplicate item.

**Evidence** [utils.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L61-L61) `validate_for_items`; [utils.py L64–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L64-L79) `validate_duplicate_items`; [buying_controller.py L78–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L78-L81) `BuyingController.validate`

**Tests cited** `TestPurchaseOrder.test_same_item_from_different_material_requests`

---

<a id="e-buy-018"></a>

### E-BUY-018 · Stored status gate

`validation` · trigger `called-by:Material Request before_cancel, Stock Entry, Work Order, Subcontracting Order and Subcontracting Inward Order status changes, sales order mapping` · applies to Buying transactions · confidence high

The stored `status` of the named document is read from the database, and the caller is stopped when it is Closed or On Hold; any other or missing status passes. A material request runs the check on itself before cancellation. A stock entry checks its subcontracting order, else its subcontracting inward order. A work order checks its sales order, unless it is for a production plan sub-assembly item. A subcontracting inward order checks its sales order on validation, and it and a subcontracting order check their source order when their own status is being changed away from Closed. Creating a subcontracting inward order from a sales order checks that sales order first.

**Conditions**

- Only the statuses Closed and On Hold block.
- Each caller decides whether to run the check, as listed in the statement.

**Refused when**

- The referenced document is Closed or On Hold: refused with an invalid status error naming the document type, the document and its status.

**Evidence** [utils.py L127–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L127-L138) `check_on_hold_or_closed_status`; [material_request.py L415–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L415-L417) `MaterialRequest.before_cancel`; [stock_entry.py L3256–3262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3256-L3262) `StockEntry.validate_closed_subcontracting_order`; [subcontracting_order.py L424–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L424-L425) `SubcontractingOrder.update_status`; [sales_order.py L2565–2567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2565-L2567) `make_subcontracting_inward_order`; [work_order.py L642–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L642-L659) `WorkOrder.validate_sales_order`; [subcontracting_inward_order.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L79-L81) `SubcontractingInwardOrder.validate`; [subcontracting_inward_order.py L98–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L98-L100) `SubcontractingInwardOrder.update_status`

**Tests cited** `TestPurchaseOrder.test_purchase_order_on_hold`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-019"></a>

### E-BUY-019 · Request lookup input

`validation` · trigger `api:erpnext.buying.utils.get_linked_material_requests` · applies to Buying transactions · confidence high

Parse the supplied items as framework JSON. Wrap a single resulting string into a list. Accept lists and tuples containing only strings, including empty collections.

**Conditions**

- Accept lists and tuples containing only strings, including empty collections.

**Refused when**

- Parsing type or value errors prompt for a collection of item codes.
- Other shapes or nonstring members are refused with the same guidance.

**Evidence** [utils.py L141–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L141-L157) `get_linked_material_requests`

**Tests cited** `TestGetLinkedMaterialRequests.test_a_single_item_code_is_treated_as_one_code`, `TestGetLinkedMaterialRequests.test_items_that_are_not_item_codes_are_rejected`

---

<a id="e-buy-020"></a>

### E-BUY-020 · Outstanding material request lines for a set of items

`permission` · trigger `api:erpnext.buying.utils.get_linked_material_requests, client` · applies to Material Request, Purchase Order, Supplier Quotation, Request for Quotation · confidence high

The externally callable method first reads the list of item codes (the input handling is rule [E-BUY-019](/kb/rules/e-buy-1/#e-buy-019)). It then lists, with the user's own read permissions and record restrictions, the distinct material requests of type Purchase that are submitted, not Stopped, have `per_ordered` strictly below 99.99 and contain any of the items; with none it returns an empty list. For each code in input order it returns every line of those requests with that item: request name, item code, line identifier and a remaining quantity of `qty` minus `ordered_qty`. The per-code results are concatenated into one flat list. It is used by the Link to Material Request actions on purchase orders, supplier quotations and requests for quotation.

**Conditions**

- The caller can read Material Request; the permission-checked list query supplies the allowed requests.

**Steps**

1. Parse and check the item list.
2. Find the permitted open purchase requests containing any item.
3. Return an empty list when there are none.
4. Query the lines of those requests for each item and append them.

**Refused when**

- The input cannot be parsed as an item list: refused asking for a list of item codes.
- The parsed value is not a list of text values: refused with the same guidance.
- The user lacks permission to read material requests: the framework list query refuses.

**Edge cases**

- A fully ordered line of a partly ordered request is returned with a zero or negative remainder.
- A repeated input code repeats its lines.
- No company filter is applied.
- Line order within one code is not defined, since the only sort key is the item code.
- `qty` is in the line unit while `ordered_qty` is maintained against `stock_qty`, so the remainder mixes units when the conversion factor differs from 1.

**Porting notes**

- One query is run per input code.

**Formula**

remaining = qty - ordered_qty

**Evidence** [utils.py L141–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L141-L157) `get_linked_material_requests`; [utils.py L158–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L158-L196) `get_linked_material_requests`; [purchase_order.py L183–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L183-L189) `PurchaseOrder.__init__`; [purchase_order.js L585–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L585-L599) `<module>`; [buying.js L547–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L547-L553) `<module>`; [supplier_quotation.js L81–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L81-L86) `<module>`; [request_for_quotation.js L453–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.js#L453-L458) `<module>`

**Tests cited** `TestGetLinkedMaterialRequests.test_permitted_role_can_fetch_linked_material_requests`, `TestGetLinkedMaterialRequests.test_populated_result_is_a_flat_list_of_rows`, `TestGetLinkedMaterialRequests.test_empty_result_is_a_flat_empty_list`, `TestGetLinkedMaterialRequests.test_manufacturing_manager_can_fetch_linked_material_requests`, `TestGetLinkedMaterialRequests.test_unpermitted_role_cannot_fetch_linked_material_requests`, `TestGetLinkedMaterialRequests.test_role_with_only_select_permission_cannot_fetch_linked_material_requests`

---

<a id="e-buy-021"></a>

### E-BUY-021 · Quantity of each source row still to be ordered

`calculation` · trigger `called-by:make_purchase_order from a Supplier Quotation, called-by:make_purchase_order from a Sales Order` · applies to Supplier Quotation, Sales Order, Purchase Order · confidence high

For a set of source rows, the stock quantities (`qty` times `conversion_factor`) of all submitted purchase order lines linked to each row through the given link field are summed without rounding. The remaining quantity of a row is its `qty` minus that sum divided by the row's `conversion_factor`, rounded only at the end to the precision of the row's `qty` field (rounding method as in [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009)). A row with no orders keeps its full quantity.

**Conditions**

- Only submitted purchase order lines count; the status of their orders, closed ones included, does not matter.

**Edge cases**

- Over-ordering gives a negative result; callers decide how to treat it.
- A source row with a zero conversion factor causes a division failure.
- The link field is supplier_quotation_item or sales_order_item depending on the caller.

**Porting notes**

- Rounding once at the end avoids accumulating errors when parts of a row are ordered separately.

**Formula**

remaining = round(qty - sum(po qty * po conversion_factor) / source conversion_factor, precision of qty)

**Evidence** [utils.py L199–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L199-L214) `get_qty_to_order`; [supplier_quotation.py L282–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L282-L282) `make_purchase_order`; [sales_order.py L2083–2083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L2083-L2083) `make_purchase_order`

**Tests cited** `TestPurchaseOrder.test_orders_for_parts_of_a_material_request_add_up_to_its_stock_qty`, `TestPurchaseOrder.test_orders_for_parts_of_a_supplier_quotation_add_up_to_its_stock_qty`, `TestPurchaseOrder.test_orders_for_parts_of_a_sales_order_add_up_to_its_stock_qty`

---

<a id="e-buy-022"></a>

### E-BUY-022 · Service unit selection

`defaulting` · trigger `before_validate` · applies to Purchase Order · confidence high

For subcontracting rows with both finished good and service, index active Subcontracting BOM records by finished good. Skip mismatched service codes or absent definitions. Default the unit only when missing and quantity is null. Synchronize only if the resulting unit equals the service unit.

**Conditions**

- Skip mismatched service codes or absent definitions.
- Default the unit only when missing and quantity is null.
- Synchronize only if the resulting unit equals the service unit.

**Evidence** [purchase_order.py L212–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L212-L213) `PurchaseOrder.before_validate`; [subcontracting_bom.py L160–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L160-L185) `<module>`

**Tests cited** `TestPurchaseOrder.test_service_qty_and_finished_good_qty_stay_in_step`

---

<a id="e-buy-023"></a>

### E-BUY-023 · Service ratio

`calculation` · trigger `before_validate` · applies to Purchase Order · confidence high

For matching services under [E-BUY-022](/kb/rules/e-buy-1/#e-buy-022) round both quantities at their own field precision using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009). Compare with equally rounded prior values by row name. Changing finished good counts as changing its quantity if service quantity stayed fixed. On new rows a non-null service quantity counts as supplied and only a truthy rounded finished quantity counts as supplied. When exactly one side changed recompute the other and round at its own precision. Otherwise keep both rounded values.

**Conditions**

- Changing finished good counts as changing its quantity if service quantity stayed fixed.
- On new rows a non-null service quantity counts as supplied and only a truthy rounded finished quantity counts as supplied.
- When exactly one side changed recompute the other and round at its own precision.
- Otherwise keep both rounded values.

**Formula**

Service = finished quantity × BOM service quantity / BOM finished quantity. Invert the ratio for the other direction.

**Evidence** [purchase_order.py L212–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L212-L213) `PurchaseOrder.before_validate`; [subcontracting_bom.py L175–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L175-L210) `<module>`

**Tests cited** `TestPurchaseOrder.test_service_qty_and_finished_good_qty_stay_in_step`

---

<a id="e-buy-024"></a>

### E-BUY-024 · Unit price flag

`defaulting` · trigger `before_validate` · applies to Purchase Order · confidence high

When zero quantities are enabled, set `has_unit_price_items` to whether any coded line has false quantity. When disabled leave the existing marker unchanged. Copy that marker into the zero quantity validation flag in either case.

**Conditions**

- When zero quantities are enabled, set `has_unit_price_items` to whether any coded line has false quantity.
- When disabled leave the existing marker unchanged.

**Settings**

- Buying Settings.`allow_zero_qty_in_purchase_order` controls detection.

**Evidence** [purchase_order.py L214–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L214-L216) `PurchaseOrder.before_validate`; [purchase_order.py L266–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L266-L275) `PurchaseOrder.set_has_unit_price_items`

**Tests cited** `TestPurchaseOrder.test_purchase_order_zero_qty`, `TestPurchaseOrder.test_receive_zero_qty_purchase_order`, `TestPurchaseOrder.test_bill_zero_qty_purchase_order`

---

<a id="e-buy-025"></a>

### E-BUY-025 · Remove stale contract links

`defaulting` · trigger `before_validate` · applies to Purchase Order · confidence high

For each line whose `against_blanket_order` flag converts to integer zero, clear both the blanket reference and its rate. Preserve both on checked lines.

**Conditions**

- For each line whose `against_blanket_order` flag converts to integer zero, clear both the blanket reference and its rate.

**Evidence** [purchase_order.py L216–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L216-L216) `PurchaseOrder.before_validate`; [blanket_order.py L394–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L394-L398) `<module>`

**Tests cited** `TestPurchaseOrder.test_po_optional_blanket_order`

---

<a id="e-buy-026"></a>

### E-BUY-026 · Order validation sequence

`validation` · trigger `validate` · applies to Purchase Order · confidence medium

Validating a Purchase Order first runs the shared buying validation (terms, supplier name fallback, item and manufacturer checks, stock quantity, warehouses, addresses). It then derives the status ([E-BUY-027](/kb/rules/e-buy-1/#e-buy-027)), checks the supplier scorecard and payable currency ([E-BUY-029](/kb/rules/e-buy-1/#e-buy-029), [E-BUY-030](/kb/rules/e-buy-1/#e-buy-030)), the delivery dates ([E-BUY-031](/kb/rules/e-buy-1/#e-buy-031)), the item lines through `validate_for_items` ([E-BUY-013](/kb/rules/e-buy-1/#e-buy-013) to [E-BUY-017](/kb/rules/e-buy-1/#e-buy-017)), and refreshes previous purchase prices ([E-BUY-032](/kb/rules/e-buy-1/#e-buy-032)). Next it blocks Closed or On Hold Material Requests ([E-BUY-434](/kb/rules/e-buy-4/#e-buy-434)), enforces whole units ([E-BUY-033](/kb/rules/e-buy-1/#e-buy-033)), compares source documents ([E-BUY-034](/kb/rules/e-buy-1/#e-buy-034)), checks subcontracting rows, minimum order quantities and blanket orders, and for drafts only warns about quantities above the source quotation ([E-BUY-046](/kb/rules/e-buy-1/#e-buy-046)).

**Conditions**

- Then derive status before checking supplier and dates.
- Check linked Material Requests for hold or closure before integer checks.

**Steps**

1. Run the shared buying validation.
2. Set status, supplier checks, delivery dates, item checks and last purchase rates.
3. Check linked Material Requests, whole units, source consistency, subcontracting, minimum quantity and blanket orders.
4. For the legacy subcontracting flow require bills of materials and build the supplied materials, then check finished goods.
5. Default an empty `advance_payment_status` to Not Initiated, check the intercompany pairing and reconcile the header warehouse `set_warehouse`.

**Open questions**

- Which additional inherited controller or installed app validations run at this site?

**Evidence** [purchase_order.py L218–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L218-L251) `PurchaseOrder.validate`; [buying_controller.py L56–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L76) `<module>`

**Tests cited** `TestPurchaseOrder.test_purchase_order_negative_grand_total_blocked_without_setting`, `TestPurchaseOrder.test_purchase_order_negative_grand_total_allowed_with_setting`, `TestPurchaseOrder.test_purchase_order_negative_rate_setting_does_not_allow_negative_quantity`, `TestPurchaseOrder.test_warehouse_company_validation`, `TestPurchaseOrder.test_po_for_blocked_supplier_all`, `TestPurchaseOrder.test_po_for_blocked_supplier_invoices`

---

<a id="e-buy-027"></a>

### E-BUY-027 · Order state precedence

`state` · trigger `validate` · applies to Purchase Order · confidence high

For new records force amendments to Draft and otherwise retain status. For existing orders apply a truthy requested state first, then take the first match in this order. Preserve Closed unless cancelled, preserve On Hold, select Cancelled for cancelled records, then preserve Delivered. For submitted records choose Completed for receipt at least 100 percent and billing exactly 100, then To Pay for advance Initiated, then To Receive and Bill if both below 100, To Receive if receipt below 100 and billing exactly 100, To Bill if receipt at least 100 and billing below 100. Fall back to Draft.

**Conditions**

- For new records force amendments to Draft and otherwise retain status.
- Preserve Closed unless cancelled, preserve On Hold, select Cancelled for cancelled records, then preserve Delivered.
- For submitted records choose Completed for receipt at least 100 percent and billing exactly 100, then To Pay for advance Initiated, then To Receive and Bill if both below 100, To Receive if receipt below 100 and billing exactly 100, To Bill if receipt at least 100 and billing below 100.
- Fall back to Draft.

**Edge cases**

- When the derived value differs from original add a label except for cancellation, assign it and persist only when the update flag is true. If unchanged an explicit input may remain in memory.
- A submitted order that matches no status condition, for example one billed above 100 percent without an initiated advance, gets the status Draft.

**Evidence** [purchase_order.py L218–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L218-L221) `PurchaseOrder.validate`; [status_updater.py L86–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L86-L100) `<module>`; [status_updater.py L101–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L101-L108) `<module>`; [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `<module>`; [status_updater.py L260–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L279) `<module>`

**Tests cited** `TestPurchaseOrder.test_purchase_order_invoice_receipt_workflow`, `TestPurchaseOrder.test_purchase_order_advance_payment_status`, `TestPurchaseOrder.test_update_status_accepts_only_hold_close_and_reopen_on_submitted_po`

---

<a id="e-buy-028"></a>

### E-BUY-028 · Stock quantity

`calculation` · trigger `validate` · applies to Purchase Order · confidence high

For rows with a stock quantity field multiply numeric purchase quantity by numeric conversion factor. Round using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009) at stock quantity precision only for editable purchase stock quantities or whole-number stock units. Keep the raw product otherwise.

**Conditions**

- Round using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009) at stock quantity precision only for editable purchase stock quantities or whole-number stock units.
- Keep the raw product otherwise.

**Settings**

- Stock Settings.`allow_to_edit_stock_uom_qty_for_purchase` enables rounding.

**Refused when**

- A coded item with a false factor is refused and the missing conversion field and row are identified.

**Formula**

Stock quantity = qty × `conversion_factor`.

**Evidence** [purchase_order.py L219–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L219-L219) `PurchaseOrder.validate`; [buying_controller.py L64–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L64-L69) `<module>`; [buying_controller.py L1337–1354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1337-L1354) `<module>`; [buying_controller.py L1354–1365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1354-L1365) `<module>`

**Tests cited** `TestPurchaseOrder.test_uom_integer_check_tolerates_conversion_dust`, `TestPurchaseOrder.test_whole_number_stock_qty_and_ordered_qty_drop_conversion_dust`

---

<a id="e-buy-029"></a>

### E-BUY-029 · Scorecard order restrictions

`validation` · trigger `validate` · applies to Purchase Order · confidence high

Read `prevent_pos` on the supplier. If set, look up the supplier scorecard status and block only for a populated result. Independently if `warn_pos` is set display an orange warning with the retrieved standing even when blank. Otherwise proceed silently.

**Conditions**

- If set, look up the supplier scorecard status and block only for a populated result.
- Independently if `warn_pos` is set display an orange warning with the retrieved standing even when blank.
- Otherwise proceed silently.

**Refused when**

- A prevention flag plus standing blocks ordering and identifies supplier and standing.

**Evidence** [purchase_order.py L223–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L223-L223) `PurchaseOrder.validate`; [purchase_order.py L320–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L320-L340) `PurchaseOrder.validate_supplier`

**Tests cited** `TestSupplierScorecard.test_renamed_supplier_keeps_scorecard_block`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-030"></a>

### E-BUY-030 · Payable currency

`defaulting` · trigger `validate` · applies to Purchase Order · confidence high

Cache `party_account_currency` by Supplier, supplier identity and company from the resolved account. Without a supplier use the company default payable. Otherwise try supplier then supplier group settings then company payable. Where existing ledger currency conflicts or no account exists, use the prior ledger account if ledger currency exists. Last fallback uses the company default based on party account type.

**Conditions**

- Without a supplier use the company default payable.
- Otherwise try supplier then supplier group settings then company payable.
- Where existing ledger currency conflicts or no account exists, use the prior ledger account if ledger currency exists.

**Refused when**

- The shared lookup requires party type, supplied here as Supplier.
- A missing company stops account resolution and asks for company selection.

**Evidence** [purchase_order.py L223–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L223-L223) `PurchaseOrder.validate`; [purchase_order.py L342–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L342-L342) `PurchaseOrder.validate_supplier`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `<module>`; [party.py L529–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L529-L567) `<module>`

---

<a id="e-buy-031"></a>

### E-BUY-031 · Required delivery date

`defaulting` · trigger `validate` · applies to Purchase Order · confidence high

Skip empty tables. If any row has a date replace the header `schedule_date` with the earliest supplied date. Otherwise keep the header. Fill blank rows from it. Equal transaction and delivery dates are valid.

**Conditions**

- Skip empty tables.
- If any row has a date replace the header `schedule_date` with the earliest supplied date.
- Otherwise keep the header.

**Refused when**

- Refuse an earlier row date when both dates exist and identify the row and conflicting fields.
- If no header or row date exists ask for a schedule date.

**Evidence** [purchase_order.py L224–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L224-L224) `PurchaseOrder.validate`; [buying_controller.py L2102–2132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2102-L2132) `<module>`

**Tests cited** `TestPurchaseOrder.test_schedule_date`

---

<a id="e-buy-032"></a>

### E-BUY-032 · Historical rate display

`calculation` · trigger `validate` · applies to Purchase Order · confidence high

Unless disabled, refresh `last_purchase_rate` on coded lines at that field's precision using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009). Prefer the company net stock rate in [E-BUY-011](/kb/rules/e-buy-1/#e-buy-011) excluding this order, then truthy cached Item history, otherwise display zero. Cache the lookup within the request. A false numeric unit or currency factor becomes one.

**Conditions**

- Unless disabled, refresh `last_purchase_rate` on coded lines at that field's precision using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009).
- Prefer the company net stock rate in [E-BUY-011](/kb/rules/e-buy-1/#e-buy-011) excluding this order, then truthy cached Item history, otherwise display zero.

**Settings**

- Buying Settings.`disable_last_purchase_rate` preserves existing values.

**Edge cases**

- The same rate function also supplies `last_purchase_rate` when item details are fetched for a line of any purchase document, unless `disable_last_purchase_rate` is on.

**Formula**

Displayed rate = round(stock rate × line factor / `conversion_rate`, line rate field precision).

**Evidence** [purchase_order.py L225–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L225-L227) `PurchaseOrder.validate`; [purchase_order.py L253–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L253-L264) `PurchaseOrder.set_last_purchase_rate`; [purchase_order.py L844–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L844-L859) `item_last_purchase_rate`; [get_item_details.py L766–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L766-L774) `get_basic_details`

**Tests cited** `TestPurchaseOrder.test_update_items_keeps_last_purchase_rate_when_disabled`, `TestPurchaseOrder.test_item_last_purchase_rate_in_row_uom`, `TestPurchaseOrder.test_last_purchase_rate_follows_row_uom_change`, `TestPurchaseOrder.test_last_purchase_rate_follows_update_items_uom_change`, `TestPurchaseOrder.test_last_purchase_rate_from_a_newer_purchase_invoice`

---

<a id="e-buy-033"></a>

### E-BUY-033 · Whole purchase and stock units

`validation` · trigger `validate` · applies to Purchase Order · confidence high

Check enabled units across children and then quantity in purchase units and stock quantity in stock units. Cache the subset marked `must_be_whole_number` by sorted distinct nonempty unit names. Skip false quantities or unrestricted units. Compare each other quantity rounded at its field precision using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009) with its integer truncation.

**Conditions**

- Check enabled units across children and then quantity in purchase units and stock quantity in stock units.
- Cache the subset marked `must_be_whole_number` by sorted distinct nonempty unit names.
- Skip false quantities or unrestricted units.

**Refused when**

- A disabled unit fails the enabled-unit check.
- A remaining fractional quantity stops the document with row, unit and whole-number restriction.

**Evidence** [purchase_order.py L229–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L229-L230) `PurchaseOrder.validate`; [transaction_base.py L770–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L795) `<module>`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `<module>`

**Tests cited** `TestPurchaseOrder.test_disabled_uom_cannot_be_used_by_purchase_order`, `TestPurchaseOrder.test_uom_integer_validation`, `TestPurchaseOrder.test_uom_integer_check_tolerates_conversion_dust`

---

<a id="e-buy-034"></a>

### E-BUY-034 · Origin consistency

`validation` · trigger `validate` · applies to Purchase Order · confidence high

For populated references fetch source names and comparison fields in batches. Compare each distinct quotation header on supplier, company and currency and each quotation row on project, item, unit and conversion factor. Compare request headers on company and lines on project plus item unless subcontracted, when only project is compared. Permit repeated source rows in both child mappings. Skip empty text or null source values and omit unit and factor comparisons for returns.

**Conditions**

- Compare request headers on company and lines on project plus item unless subcontracted, when only project is compared.
- Skip empty text or null source values and omit unit and factor comparisons for returns.

**Refused when**

- An unresolved reference reports its type and name.
- Any enforced inequality stops the mismatched field comparison.
- The generic repeated-row refusal is disabled for both mappings.

**Evidence** [purchase_order.py L232–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L232-L232) `PurchaseOrder.validate`; [purchase_order.py L277–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L277-L312) `PurchaseOrder.validate_with_previous_doc`; [transaction_base.py L108–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L168) `<module>`

**Tests cited** `TestPurchaseOrder.test_same_item_from_different_material_requests`

---

<a id="e-buy-035"></a>

### E-BUY-035 · Quoted rate enforcement

`validation` · trigger `validate` · applies to Purchase Order · confidence high

When same-rate enforcement converts to true, skip internal transfers and fetch referenced quotation rows by name. Flag absolute differences at least 0.01 after rounding the signed order rate minus quoted rate to row rate precision. For Stop, allow the override role silently and collect all other violations. Any other action warns in orange per mismatch. Reveal both rates only if the user may access the actual parent quotation.

**Conditions**

- When same-rate enforcement converts to true, skip internal transfers and fetch referenced quotation rows by name.
- Flag absolute differences at least 0.01 after rounding the signed order rate minus quoted rate to row rate precision.
- Reveal both rates only if the user may access the actual parent quotation.

**Settings**

- Buying Settings.`maintain_same_rate` enables this check. Buying Settings.`maintain_same_rate_action` and `role_to_override_stop_action` determine blocking.

**Refused when**

- Stop without the override role rejects all mismatches together with row and quotation references.

**Porting notes**

- The same check runs again when rows of a submitted order are changed through Update Items.

**Evidence** [purchase_order.py L312–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L312-L312) `PurchaseOrder.validate_with_previous_doc`; [purchase_order.py L314–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L314-L318) `PurchaseOrder.validate_maintain_same_rate`; [transaction_base.py L170–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L227) `<module>`; [accounts_controller.py L5396–5421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5396-L5421) `update_child_qty_rate`

**Tests cited** `TestPurchaseOrder.test_update_purchase_order_rate_same_as_supplier_quotation`

---

<a id="e-buy-036"></a>

### E-BUY-036 · Combined minimum purchase

`validation` · trigger `validate` · applies to Purchase Order · confidence high

Skip an empty order. Fetch minimums for distinct item codes. Sum numeric stock quantities across all lines of each code irrespective of warehouse or source. Compare after rounding both sides at the first line's stock quantity precision using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009). Missing minimums become zero. Equality passes.

**Conditions**

- Skip an empty order.
- Compare after rounding both sides at the first line's stock quantity precision using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009).
- Missing minimums become zero.

**Refused when**

- Below-minimum totals stop ordering with item, rounded total and original minimum.

**Porting notes**

- The same check runs again when rows of a submitted order are changed through Update Items.

**Evidence** [purchase_order.py L234–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L234-L234) `PurchaseOrder.validate`; [purchase_order.py L344–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L344-L371) `PurchaseOrder.validate_minimum_order_qty`; [accounts_controller.py L5396–5421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5396-L5421) `update_child_qty_rate`

**Tests cited** `TestPurchaseOrder.test_marginal_min_order_qty_toast_with_duplicate_rows`, `TestPurchaseOrder.test_min_order_qty_with_uom_conversion_dust`

---

<a id="e-buy-037"></a>

### E-BUY-037 · Small excess warning

`calculation` · trigger `validate` · applies to Purchase Order · confidence high

Only for new orders after minimum checks, collect distinct stock increments by item. For a single common increment and a nonzero minimum, warn in orange only if the excess rounded at first-line stock precision is positive and its raw value is strictly below the increment. Show rounded total and excess with the last observed stock unit and original minimum.

**Conditions**

- Only for new orders after minimum checks, collect distinct stock increments by item.
- For a single common increment and a nonzero minimum, warn in orange only if the excess rounded at first-line stock precision is positive and its raw value is strictly below the increment.

**Formula**

Increment = 10 raised to negative row quantity precision × conversion factor. Excess = summed stock quantity − minimum.

**Evidence** [purchase_order.py L371–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L371-L371) `PurchaseOrder.validate_minimum_order_qty`; [purchase_order.py L373–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L373-L406) `PurchaseOrder.warn_marginal_min_order_qty`

**Tests cited** `TestPurchaseOrder.test_marginal_min_order_qty_overage_toast`, `TestPurchaseOrder.test_marginal_min_order_qty_toast_with_duplicate_rows`

---

<a id="e-buy-038"></a>

### E-BUY-038 · Legacy material prerequisites

`validation` · trigger `validate` · applies to Purchase Order · confidence medium

For subcontracted legacy orders require bills of materials on subcontracted lines and reserve warehouses on supplied lines. The shared validator clears populated bills on all other orders. Independently the legacy flag requires bills on every line before generating supplied materials.

**Conditions**

- For subcontracted legacy orders require bills of materials on subcontracted lines and reserve warehouses on supplied lines.
- Independently the legacy flag requires bills on every line before generating supplied materials.

**Refused when**

- The shared receipt or invoice path requires supplier warehouse, outside the order branch.
- Missing bills for designated subcontract items prompt selection.
- Missing reserve warehouse blocks the identified raw material.
- A legacy row without a bill stops generation with row and item.

**Open questions**

- How do site-specific BOM explosion and backflush choices affect generated legacy rows?

**Evidence** [purchase_order.py L233–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L233-L233) `PurchaseOrder.validate`; [purchase_order.py L239–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L239-L241) `PurchaseOrder.validate`; [purchase_order.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L408-L415) `PurchaseOrder.validate_bom_for_subcontracting_items`; [buying_controller.py L1307–1335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1307-L1335) `<module>`

---

<a id="e-buy-039"></a>

### E-BUY-039 · Service finished goods

`validation` · trigger `validate` · applies to Purchase Order · confidence high

Only new-flow subcontract orders require each service row to identify a finished good enabled for subcontracting. Where no row bill remains, look up one submitted active default BOM for that good then its variant template. This check does not assign the result.

**Conditions**

- Only new-flow subcontract orders require each service row to identify a finished good enabled for subcontracting.
- Where no row bill remains, look up one submitted active default BOM for that good then its variant template.

**Refused when**

- A missing finished good stops the service row.
- An item without the subcontract flag is rejected as ineligible.
- Absence of both explicit bill and default stops with the finished good identified.

**Evidence** [purchase_order.py L243–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L243-L243) `PurchaseOrder.validate`; [purchase_order.py L417–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L417-L439) `PurchaseOrder.validate_fg_item_for_subcontracting`; [get_item_details.py L2129–2143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2129-L2143) `<module>`

**Tests cited** `TestPurchaseOrder.test_update_items_adds_variant_fg_item_without_bom`, `TestPurchaseOrder.test_new_sc_flow`

---

<a id="e-buy-040"></a>

### E-BUY-040 · Finished quantity integrity

`validation` · trigger `validate` · applies to Purchase Order · confidence high

For new-flow subcontracting require truthy finished quantities, then fetch stock units for distinct finished goods. Where present and restricted to whole units, compare the finished quantity rounded at its own precision to its integer value. Skip legacy subcontract rows. On nonsubcontract orders clear `fg_item` and set `fg_item_qty` to zero on every row.

**Conditions**

- For new-flow subcontracting require truthy finished quantities, then fetch stock units for distinct finished goods.
- Where present and restricted to whole units, compare the finished quantity rounded at its own precision to its integer value.
- Skip legacy subcontract rows.

**Refused when**

- False finished quantity is refused as zero with row identification.
- A fractional result for a whole unit identifies row, quantity and unit.

**Evidence** [purchase_order.py L417–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L417-L420) `PurchaseOrder.validate_fg_item_for_subcontracting`; [purchase_order.py L440–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L440-L447) `PurchaseOrder.validate_fg_item_for_subcontracting`; [purchase_order.py L449–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L449-L465) `PurchaseOrder.validate_finished_good_qty`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `<module>`

**Tests cited** `TestPurchaseOrder.test_subcontracting_finished_good_qty_must_be_whole_number`

---

<a id="e-buy-041"></a>

### E-BUY-041 · Intercompany pairing

`validation` · trigger `validate` · applies to Purchase Order · confidence high

Skip absent suppliers. With an intercompany reference, load the Sales Order and require its company to resolve to this supplier through an enabled representative. Its customer must represent this purchasing company. Without a reference require an internal supplier to list this company among its allowed companies. Ordinary unlinked suppliers pass. The opposite document for an order can be created through `make_inter_company_sales_order`, which hands the order to the shared intercompany mapping ([E-BUY-084](/kb/rules/e-buy-1/#e-buy-084) to [E-BUY-086](/kb/rules/e-buy-1/#e-buy-086)).

**Conditions**

- Skip absent suppliers.
- With an intercompany reference, load the Sales Order and require its company to resolve to this supplier through an enabled representative.
- Without a reference require an internal supplier to list this company among its allowed companies.

**Refused when**

- A different or absent representative is reported as an invalid supplier.
- The opposite customer representing another company causes a company error.
- An unlisted purchasing company blocks the internal transaction and prompts a company or permission change.

**Evidence** [purchase_order.py L248–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L248-L250) `PurchaseOrder.validate`; [sales_invoice.py L2954–2996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2954-L2996) `<module>`; [purchase_order.py L1112–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1112-L1116) `make_inter_company_sales_order`

**Tests cited** `TestPurchaseOrder.test_internal_transfer_flow`

---

<a id="e-buy-042"></a>

### E-BUY-042 · Header warehouse reconciliation

`defaulting` · trigger `validate` · applies to Purchase Order · confidence high

With a prior save and a changed nonempty `set_warehouse` value, compare surviving item and packed rows by name. If none changed warehouse, propagate to surviving nondrop rows and recheck write permission. Do not propagate to new lines or when any saved line changed. Then clear the header if nondrop item rows have more than one distinct warehouse including blank values.

**Conditions**

- With a prior save and a changed nonempty `set_warehouse` value, compare surviving item and packed rows by name.
- If none changed warehouse, propagate to surviving nondrop rows and recheck write permission.
- Do not propagate to new lines or when any saved line changed.
- Then clear the header if nondrop item rows have more than one distinct warehouse including blank values.

**Refused when**

- A failed write check after propagation prevents saving.

**Evidence** [purchase_order.py L251–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L251-L251) `PurchaseOrder.validate`; [transaction_base.py L266–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L266-L276) `<module>`; [transaction_base.py L278–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L278-L300) `<module>`

**Tests cited** `TestPurchaseOrder.test_update_child_adding_new_item_without_any_default_warehouse`

---

<a id="e-buy-043"></a>

### E-BUY-043 · Blanket agreement identity

`validation` · trigger `validate` · applies to Purchase Order · confidence high

Group checked lines with blanket links by agreement and item. Lock each agreement for update in sorted name order. Require Purchasing type, identical supplier and currency and membership of every item referencing that agreement. Unlinked rows do not trigger lookup.

**Conditions**

- Require Purchasing type, identical supplier and currency and membership of every item referencing that agreement.

**Refused when**

- A different contract type is incompatible with purchase orders.
- A different supplier produces a party mismatch.
- Different currencies produce a currency mismatch.
- An absent item is refused with row and contract identified.

**Evidence** [purchase_order.py L235–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L235-L235) `PurchaseOrder.validate`; [blanket_order.py L401–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L401-L414) `<module>`; [blanket_order.py L31–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L31-L35) `<module>`; [blanket_order.py L150–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L150-L192) `<module>`

---

<a id="e-buy-044"></a>

### E-BUY-044 · Blanket capacity

`validation` · trigger `validate` · applies to Purchase Order · confidence high

Sum checked linked quantities per agreement and item using numeric conversion factors defaulted to one. When leaving Closed, instead use all nonclosed linked lines and add only positive converted balances after subtracting receipts, locking agreements in sorted order. Compare at the agreement row's quantity precision on both sides using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009). A false contracted quantity has no cap.

**Conditions**

- When leaving Closed, instead use all nonclosed linked lines and add only positive converted balances after subtracting receipts, locking agreements in sorted order.

**Settings**

- Buying Settings.`blanket_order_allowance` expands capacity by percentage.

**Refused when**

- A higher rounded demand blocks ordering or reopening and reports item, allowed amount and agreement.

**Formula**

Available = round(contract quantity × (1 + allowance / 100) − previously ordered, contract precision).

**Evidence** [purchase_order.py L235–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L235-L235) `PurchaseOrder.validate`; [purchase_order.py L559–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L559-L560) `PurchaseOrder.update_status`; [blanket_order.py L405–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L405-L416) `<module>`; [blanket_order.py L420–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L420-L436) `<module>`; [blanket_order.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L24-L24) `<module>`; [blanket_order.py L116–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L116-L134) `<module>`

**Tests cited** `TestPurchaseOrder.test_blanket_order_on_po_close_and_open`

---

<a id="e-buy-045"></a>

### E-BUY-045 · Contract price warning

`calculation` · trigger `validate` · applies to Purchase Order · confidence high

After capacity validation write the numeric blanket rate by matching agreement and item. Compare the order rate to the agreement rate scaled to the order unit after rounding both to order rate precision. Warn in orange with both rates for differences and keep the entered order rate.

**Conditions**

- After capacity validation write the numeric blanket rate by matching agreement and item.
- Compare the order rate to the agreement rate scaled to the order unit after rounding both to order rate precision.

**Formula**

Expected rate = round(blanket rate × (factor or unity), order rate precision).

**Evidence** [purchase_order.py L235–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L235-L235) `PurchaseOrder.validate`; [blanket_order.py L412–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L412-L417) `<module>`; [blanket_order.py L194–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L194-L211) `<module>`

---

<a id="e-buy-046"></a>

### E-BUY-046 · Advisory quote excess

`validation` · trigger `validate` · applies to Purchase Order · confidence high

For drafts group linked lines by quotation row. Fetch targets in bulk and process by first matching order line index. Add draft stock quantities to existing ordered quantity and subtract quoted stock quantity. Round at target stock precision. Positive excess prompts an orange warning with first row, item, quotation and excess in stock units. Do not block submission for quotation overflow. The same warning is raised after Update Items changes quantities or rows of a submitted order; in that case the order rows are already in the quotation's ordered quantity and are not added again.

**Conditions**

- The warning is raised when validating a draft, and after Update Items when quantities, rows or unit factors changed.

**Evidence** [purchase_order.py L196–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L196-L206) `PurchaseOrder.__init__`; [purchase_order.py L236–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L236-L237) `PurchaseOrder.validate`; [status_updater.py L567–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L567-L615) `<module>`; [accounts_controller.py L5396–5421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5396-L5421) `update_child_qty_rate`

**Tests cited** `TestPurchaseOrder.test_purchase_order_can_exceed_supplier_quotation_qty`

---

<a id="e-buy-047"></a>

### E-BUY-047 · Request delivery fallback

`defaulting` · trigger `called-by:get_schedule_dates` · applies to Purchase Order · confidence high

When schedule dates are requested fill only missing dates on rows referencing a Material Request Item, using that row's stored schedule date. Preserve explicit dates and unlinked rows.

**Conditions**

- When schedule dates are requested fill only missing dates on rows referencing a Material Request Item, using that row's stored schedule date.

**Edge cases**

- The fill is requested when a Purchase Order is mapped from a Supplier Quotation.

**Evidence** [purchase_order.py L467–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L467-L472) `PurchaseOrder.get_schedule_dates`; [supplier_quotation.py L286–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L286-L289) `make_purchase_order.set_missing_values`

---

<a id="e-buy-048"></a>

### E-BUY-048 · Reprice order lines from purchase history, falling back to the Item last rate

`calculation` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.PurchaseOrder.get_last_purchase_rate` · applies to Purchase Order · confidence high

The externally callable document method `get_last_purchase_rate` reprices every order line that has an `item_code`. It takes the order `conversion_rate`, or 1 when empty or zero, and looks up the latest purchase of the item, excluding this order (see [E-BUY-011](/kb/rules/e-buy-1/#e-buy-011) for the lookup). When history exists, `base_price_list_rate` and `base_rate` become the historical per-stock-unit values times the line `conversion_factor` (1 when empty or zero); `discount_percentage` is copied; `discount_amount` is the historical per-unit discount (the positive part of list rate minus rate) times the factor divided by `conversion_rate`; `price_list_rate` and `rate` are the two company-currency values divided by `conversion_rate`; `last_purchase_rate` is set to the new `rate`; and `margin_type` is cleared with `margin_rate_or_amount` set to 0. When there is no history but the Item record has a non-zero `last_purchase_rate`, that rate times the factor becomes both company-currency rates, its quotient by `conversion_rate` becomes `price_list_rate`, `rate` and `last_purchase_rate`, the margin is cleared and the discount fields are left as they were. A line with neither source is left unchanged.

**Conditions**

- The line has an `item_code`.

**Edge cases**

- The method applies no rounding and does not consult the Buying Settings switch that disables the last purchase rate.
- The method changes only the in-memory document; it does not save it or recompute totals itself (the client action recomputes them, see [E-BUY-104](/kb/rules/e-buy-1/#e-buy-104)).

**Formula**

history: base_rate = historical base rate x factor; rate = base_rate / conversion_rate; discount_amount = max(historical list rate - historical rate, 0) x factor / conversion_rate. No history: rate = Item last_purchase_rate x factor / conversion_rate

**Evidence** [purchase_order.py L474–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L474-L506) `PurchaseOrder.get_last_purchase_rate`; [taxes_and_totals.py L1436–1438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1436-L1438) `remove_margin`; [item.py L1589–1626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1626) `get_last_purchase_details`

**Tests cited** `TestPurchaseOrder.test_update_rate_as_per_last_purchase_carries_discount_amount`, `TestPurchaseOrder.test_update_rate_as_per_last_purchase_clears_the_row_margin`

---

<a id="e-buy-049"></a>

### E-BUY-049 · Reprice without voucher history

`defaulting` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.PurchaseOrder.get_last_purchase_rate` · applies to Purchase Order · confidence high

On coded lines lacking history use a truthy cached Item last rate for both company list and gross after multiplying by line factor. Divide by exchange rate for both transaction prices and last rate. Default false numeric factors to one. Clear margin type and zero its value without resetting discounts. Leave rows with neither source unchanged.

**Conditions**

- On coded lines lacking history use a truthy cached Item last rate for both company list and gross after multiplying by line factor.
- Clear margin type and zero its value without resetting discounts.

**Evidence** [purchase_order.py L474–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L474-L482) `PurchaseOrder.get_last_purchase_rate`; [purchase_order.py L497–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L497-L506) `PurchaseOrder.get_last_purchase_rate`; [taxes_and_totals.py L1436–1438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1436-L1438) `<module>`

---

<a id="e-buy-050"></a>

### E-BUY-050 · Edit eligibility

`permission` · trigger `onload` · applies to Purchase Order · confidence high

On load expose `can_update_items` as false only for subcontracted new-flow orders with at least one linked Subcontracting Order whose document status differs from cancelled, including drafts. All others receive true. The same test is enforced on the server by Update Items: for a subcontracted order of the current flow with such a Subcontracting Order, the change is refused.

**Conditions**

- On load expose `can_update_items` as false only for subcontracted new-flow orders with at least one linked Subcontracting Order whose document status differs from cancelled, including drafts.

**Refused when**

- Update Items on a current-flow subcontracted order that has a non-cancelled Subcontracting Order is refused.

**Evidence** [purchase_order.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L209-L210) `PurchaseOrder.onload`; [purchase_order.py L807–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L807-L816) `PurchaseOrder.can_update_items`; [accounts_controller.py L5428–5440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5428-L5440) `update_child_qty_rate`

**Tests cited** `TestPurchaseOrder.test_new_sc_flow`

---

<a id="e-buy-051"></a>

### E-BUY-051 · Supply missing services

`defaulting` · trigger `called-by:set_service_items_for_finished_goods` · applies to Purchase Order · confidence high

Only for new-flow subcontract orders, find distinct finished goods on uncoded rows. With read access to Purchase Order or Sales Order look up active subcontracting bills by those goods. For each uncoded match assign service item, service unit and numeric finished quantity multiplied by the bill conversion factor without rounding. Leave existing codes and unmatched rows alone.

**Conditions**

- Only for new-flow subcontract orders, find distinct finished goods on uncoded rows.
- For each uncoded match assign service item, service unit and numeric finished quantity multiplied by the bill conversion factor without rounding.

**Refused when**

- Lack of both order read permissions denies the lookup.

**Edge cases**

- This fill is run by Production Plan when it creates subcontract purchase orders, before inserting them.

**Evidence** [purchase_order.py L788–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L788-L805) `PurchaseOrder.set_service_items_for_finished_goods`; [subcontracting_bom.py L214–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L214-L230) `<module>`; [subcontracting_bom.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L154-L157) `<module>`; [production_plan.py L1183–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan/production_plan.py#L1183-L1187) `ProductionPlan.make_subcontracted_purchase_order`

**Tests cited** `TestPurchaseOrder.test_new_sc_flow`

---

<a id="e-buy-052"></a>

### E-BUY-052 · Submission order

`state` · trigger `on_submit` · applies to Purchase Order · confidence medium

Submitting a Purchase Order first runs the inherited submission logic. When rows link a Sales Order or Production Plan it adds their quantity updates, then updates source document quantities, the requested quantity and the ordered quantity in stock bins, checks the budget, recomputes legacy subcontract reservations, asks Authorization Control to approve the company grand total `base_grand_total`, refreshes blanket order consumption, writes the intercompany link and finally creates a subcontracting order automatically when configured ([E-BUY-066](/kb/rules/e-buy-1/#e-buy-066)). The budget check uses the newer budget controller unless `use_legacy_budget_controller` is on, in which case each row of the submitted order is checked with its company, document type and `transaction_date` as posting date.

**Conditions**

- After inherited submission extend applicable sales and planning updates.
- Run document budget validation unless legacy mode is enabled, which checks each submitted row with company, type and transaction date as posting date.

**Settings**

- Accounts Settings.`use_legacy_budget_controller` selects line-level checks.

**Open questions**

- What limits and approval combinations are installed in the external budget and authorization controllers?

**Evidence** [purchase_order.py L573–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L573-L597) `PurchaseOrder.on_submit`; [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `<module>`

**Tests cited** `TestPurchaseOrder.test_ordered_qty`, `TestPurchaseOrder.test_auto_create_subcontracting_order`

---

<a id="e-buy-053"></a>

### E-BUY-053 · Cancellation sequence

`state` · trigger `on_cancel` · applies to Purchase Order · confidence high

Exclude GL Entry, Payment Ledger Entry, Advance Payment Ledger Entry and both Unreconcile Payment and Unreconcile Payment Entries from linked checks before inherited cancellation. Extend sales and plan updates where linked. If any supplier-delivered line exists write zero received quantity to every such row, recompute receipt percentage and refresh sales deliveries.

**Conditions**

- Exclude GL Entry, Payment Ledger Entry, Advance Payment Ledger Entry and both Unreconcile Payment and Unreconcile Payment Entries from linked checks before inherited cancellation.
- Extend sales and plan updates where linked.
- If any supplier-delivered line exists write zero received quantity to every such row, recompute receipt percentage and refresh sales deliveries.

**Steps**

1. Refresh subcontract reservations and check referenced Material Requests for hold or closure. Persist Cancelled. Recompute source rows before requested bins, then ordered bins and agreement consumption. Finally sever counterpart links.

**Evidence** [purchase_order.py L599–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L599-L636) `PurchaseOrder.on_cancel`; [purchase_order.py L696–699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L696-L699) `PurchaseOrder.set_received_qty_to_zero_for_drop_ship_items`; [purchase_order.py L701–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L701-L702) `PurchaseOrder.has_drop_ship_item`

**Tests cited** `TestPurchaseOrder.test_cancelling_drop_ship_po_resets_sales_order_delivery`, `TestPurchaseOrder.test_cancelling_subcontracted_po_keeps_material_request_ordered_qty_in_fg`

---

<a id="e-buy-054"></a>

### E-BUY-054 · Source commitments

`calculation` · trigger `called-by:update_prevdoc_status` · applies to Purchase Order · confidence high

On submission or cancellation sum submitted Purchase Order Item quantities per populated `material_request_item` and `supplier_quotation_item`, including this parent explicitly at submission and excluding it otherwise. Write `ordered_qty`, zero when absent, before overflow checks. Normally sum `stock_qty`. With editable purchase stock units sum raw products and round the total once to target field precision. For subcontracted requests only, substitute finished quantity per line with nonblank finished good, leaving the other lines on the ordinary basis.

**Conditions**

- On submission or cancellation sum submitted Purchase Order Item quantities per populated `material_request_item` and `supplier_quotation_item`, including this parent explicitly at submission and excluding it otherwise.
- Write `ordered_qty`, zero when absent, before overflow checks.
- For subcontracted requests only, substitute finished quantity per line with nonblank finished good, leaving the other lines on the ordinary basis.

**Settings**

- Stock Settings.`allow_to_edit_stock_uom_qty_for_purchase` switches to raw products.

**Formula**

Raw contribution = qty × `conversion_factor`.

**Evidence** [purchase_order.py L179–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L179-L207) `PurchaseOrder.__init__`; [purchase_order.py L533–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L533-L540) `PurchaseOrder.update_prevdoc_status`; [buying_controller.py L2281–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2281-L2287) `<module>`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `<module>`; [status_updater.py L634–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L634-L666) `<module>`; [status_updater.py L687–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L687-L726) `<module>`

**Tests cited** `TestPurchaseOrder.test_orders_for_parts_of_a_material_request_add_up_to_its_stock_qty`, `TestPurchaseOrder.test_orders_for_parts_of_a_supplier_quotation_add_up_to_its_stock_qty`, `TestPurchaseOrder.test_cancelling_subcontracted_po_keeps_material_request_ordered_qty_in_fg`, `TestPurchaseOrder.test_material_request_ordered_qty_adds_up_each_subcontracted_purchase_order_row`

---

<a id="e-buy-055"></a>

### E-BUY-055 · Request ordering progress

`calculation` · trigger `called-by:update_prevdoc_status` · applies to Purchase Order · confidence high

For each distinct populated material request reference fetch all its rows by parent and parent type. Weight by absolute requested stock quantity and cap the absolute ordered contribution per row. Use zero for a zero denominator. Round to six decimals with ordinary nearest-even rounding and snap values at least 99.999999 to 100. Apply `per_ordered` before deriving request status and save both with notification.

**Conditions**

- For each distinct populated material request reference fetch all its rows by parent and parent type.
- Round to six decimals with ordinary nearest-even rounding and snap values at least 99.999999 to 100.
- Apply `per_ordered` before deriving request status and save both with notification.

**Formula**

Progress = 100 × sum(min(abs(ordered), abs(requested))) / sum(abs(requested)).

**Evidence** [purchase_order.py L181–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L181-L195) `PurchaseOrder.__init__`; [status_updater.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L753) `<module>`; [status_updater.py L756–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L756-L758) `<module>`; [status_updater.py L778–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L778-L830) `<module>`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`

**Tests cited** `TestPurchaseOrder.test_orders_for_parts_of_a_material_request_add_up_to_its_stock_qty`, `TestPurchaseOrder.test_update_remove_child_linked_to_mr`

---

<a id="e-buy-056"></a>

### E-BUY-056 · Quantity and rate signs

`validation` · trigger `called-by:update_prevdoc_status` · applies to Purchase Order · confidence high

During source validation inspect all children with quantities. Disallow negatives outside returns and positives on returns. Zero passes these sign tests. For children exposing item code and rate, disallow negative numeric rates unless buying permits them independently of quantity.

**Conditions**

- For children exposing item code and rate, disallow negative numeric rates unless buying permits them independently of quantity.

**Settings**

- Buying Settings.`allow_negative_rates_for_items` relaxes the rate test only.

**Refused when**

- A negative ordinary quantity requires a positive item quantity.
- A positive return quantity requires a negative quantity.
- A negative rate with the switch off reports the item and setting needed.

**Evidence** [purchase_order.py L181–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L181-L207) `PurchaseOrder.__init__`; [purchase_order.py L533–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L533-L540) `PurchaseOrder.update_prevdoc_status`; [status_updater.py L283–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L332) `<module>`

**Tests cited** `TestPurchaseOrder.test_purchase_order_negative_grand_total_blocked_without_setting`, `TestPurchaseOrder.test_purchase_order_negative_grand_total_allowed_with_setting`, `TestPurchaseOrder.test_purchase_order_negative_rate_setting_does_not_allow_negative_quantity`

---

<a id="e-buy-057"></a>

### E-BUY-057 · Request allowance

`validation` · trigger `called-by:update_prevdoc_status` · applies to Purchase Order · confidence high

For submitted linked targets whose ordered quantity exceeds a nonzero reference, check stock items and enabled bundle parents. Split out subcontract plan subassembly references, checking these only against plan subassemblies using production item. Skip quotations. For requests use a truthy item `over_order_allowance` or the global buying allowance, default numeric zero. Other quantity configurations default to stock over-delivery allowance. There is no delivery override role on the request mapping.

**Conditions**

- For submitted linked targets whose ordered quantity exceeds a nonzero reference, check stock items and enabled bundle parents.
- Split out subcontract plan subassembly references, checking these only against plan subassemblies using production item.
- Skip quotations.

**Settings**

- Buying Settings.`over_order_allowance` applies if the item override is false.

**Refused when**

- Excess more than 0.01 percentage points above allowance triggers the limit error with the reduction required.

**Formula**

Excess percent = (ordered − reference) / reference × 100. Maximum = reference × (100 + allowance) / 100.

**Evidence** [purchase_order.py L181–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L181-L206) `PurchaseOrder.__init__`; [status_updater.py L363–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L363-L374) `<module>`; [status_updater.py L373–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L373-L417) `<module>`; [status_updater.py L427–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L427-L474) `<module>`; [status_updater.py L476–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L476-L520) `<module>`; [status_updater.py L943–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L943-L944) `<module>`; [status_updater.py L945–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L945-L952) `<module>`

**Tests cited** `TestPurchaseOrder.test_over_order_allowance_against_material_request`

---

<a id="e-buy-058"></a>

### E-BUY-058 · Quote status refresh

`state` · trigger `called-by:update_prevdoc_status` · applies to Purchase Order · confidence high

After source quantity updates load each distinct nonblank supplier quotation. Recompute and persist status for live quotations. No quotation link means no refresh.

**Conditions**

- After source quantity updates load each distinct nonblank supplier quotation.

**Refused when**

- A cancelled source quotation blocks processing and is identified.

**Evidence** [purchase_order.py L542–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L542-L550) `PurchaseOrder.update_prevdoc_status`

**Tests cited** `TestPurchaseOrder.test_purchase_order_updates_order_status`, `TestPurchaseOrder.test_removing_purchase_order_item_updates_quotation_status`

---

<a id="e-buy-059"></a>

### E-BUY-059 · Sales and plan commitments

`state` · trigger `called-by:update_status_updater` · applies to Purchase Order · confidence high

On submission and cancellation any sales order link adds ordered quantity updates for sales items by `sales_order_item` against stock quantity and packed lines by `sales_order_packed_item` against quantity. Use [E-BUY-054](/kb/rules/e-buy-1/#e-buy-054) stock sourcing, rounding raw totals on ordinary sales rows only when sales stock quantity editing is enabled and on packed rows by default. Any production plan link adds ordered quantity from finished goods by `production_plan_sub_assembly_item` against plan quantity. None sets a parent percentage.

**Conditions**

- Use [E-BUY-054](/kb/rules/e-buy-1/#e-buy-054) stock sourcing, rounding raw totals on ordinary sales rows only when sales stock quantity editing is enabled and on packed rows by default.

**Settings**

- Stock Settings.`allow_to_edit_stock_uom_qty_for_sales` controls ordinary sales target rounding.

**Evidence** [purchase_order.py L576–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L576-L581) `PurchaseOrder.on_submit`; [purchase_order.py L610–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L610-L614) `PurchaseOrder.on_cancel`; [purchase_order.py L638–639](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L638-L639) `PurchaseOrder.update_status_updater`; [purchase_order.py L642–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L642-L666) `PurchaseOrder.get_sales_order_status_updater`; [purchase_order.py L668–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L668-L680) `PurchaseOrder.update_status_updater_if_from_pp`; [purchase_order.py L765–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L765-L766) `PurchaseOrder.is_against_so`; [purchase_order.py L768–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L768-L769) `PurchaseOrder.is_against_pp`; [buying_controller.py L2281–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2281-L2287) `<module>`

**Tests cited** `TestPurchaseOrder.test_orders_for_parts_of_a_sales_order_add_up_to_its_stock_qty`, `TestPurchaseOrder.test_material_request_ordered_qty_adds_up_each_subcontracted_purchase_order_row`

---

<a id="e-buy-060"></a>

### E-BUY-060 · Refresh removed sales links

`state` · trigger `called-by:update_ordered_qty_in_so_for_removed_items` · applies to Purchase Order · confidence high

If any items were removed, rerun both sales and packed child aggregations over the still present in-memory source links with no current-parent inclusion or exclusion. Sum only submitted rows and update modification details. An empty removal list does nothing.

**Conditions**

- If any items were removed, rerun both sales and packed child aggregations over the still present in-memory source links with no current-parent inclusion or exclusion.
- Sum only submitted rows and update modification details.

**Evidence** [purchase_order.py L818–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L818-L825) `PurchaseOrder.update_ordered_qty_in_so_for_removed_items`; [purchase_order.py L642–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L642-L666) `PurchaseOrder.get_sales_order_status_updater`; [status_updater.py L657–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L657-L666) `<module>`; [status_updater.py L687–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L687-L726) `<module>`

**Tests cited** `TestPurchaseOrder.test_removing_rows_ordered_for_a_sales_order_row_clears_its_ordered_qty`

---

<a id="e-buy-061"></a>

### E-BUY-061 · Requested bin balance

`calculation` · trigger `called-by:update_requested_qty` · applies to Purchase Order · confidence high

Group referenced request line identifiers by populated parent for submit, cancellation and status changes. For distinct matching request item and warehouse pairs with warehouse and stock item, refresh `indented_qty` from submitted, non-Stopped requests with stock quantity above ordered. Add outstanding Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting lines and subtract Material Issue balances. Empty sums become zero.

**Conditions**

- For distinct matching request item and warehouse pairs with warehouse and stock item, refresh `indented_qty` from submitted, non-Stopped requests with stock quantity above ordered.
- Add outstanding Purchase, Manufacture, Customer Provided, Material Transfer and Subcontracting lines and subtract Material Issue balances.

**Refused when**

- On submit only, Stopped or Cancelled request status blocks the order and names the request.

**Formula**

Outstanding per line = `stock_qty` − `ordered_qty`.

**Evidence** [purchase_order.py L583–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L583-L585) `PurchaseOrder.on_submit`; [purchase_order.py L628–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L628-L632) `PurchaseOrder.on_cancel`; [purchase_order.py L563–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L563-L564) `PurchaseOrder.update_status`; [subcontracting_controller.py L1961–1977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1961-L1977) `<module>`; [material_request.py L590–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L590-L621) `<module>`; [stock_balance.py L155–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L155-L181) `<module>`

**Tests cited** `TestPurchaseOrder.test_ordered_qty`

---

<a id="e-buy-062"></a>

### E-BUY-062 · Ordered bin balance

`calculation` · trigger `called-by:update_ordered_qty` · applies to Purchase Order · confidence high

Visit each distinct stock item and warehouse with warehouse present and supplier delivery false, restricted to listed order row names only when the list is nonempty. Add submitted purchase and subcontract order balances with quantity above receipts. Exclude Closed and Delivered purchases and supplier deliveries, treating null delivery as false. Exclude Closed and Completed subcontract orders. Use database rounding per contribution at bin ordered precision only for whole stock units. Treat absent totals as zero and write only changed numeric balances.

**Conditions**

- Visit each distinct stock item and warehouse with warehouse present and supplier delivery false, restricted to listed order row names only when the list is nonempty.
- Add submitted purchase and subcontract order balances with quantity above receipts.
- Exclude Closed and Delivered purchases and supplier deliveries, treating null delivery as false.
- Exclude Closed and Completed subcontract orders.
- Use database rounding per contribution at bin ordered precision only for whole stock units.
- Treat absent totals as zero and write only changed numeric balances.

**Formula**

Contribution = (quantity − received quantity) × conversion factor.

**Evidence** [purchase_order.py L508–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L508-L521) `PurchaseOrder.update_ordered_qty`; [stock_balance.py L184–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L227) `<module>`; [stock_balance.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L230-L255) `<module>`; [stock_balance.py L279–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L279-L289) `<module>`

**Tests cited** `TestPurchaseOrder.test_ordered_qty`, `TestPurchaseOrder.test_ordered_qty_against_pi_with_update_stock`, `TestPurchaseOrder.test_whole_number_stock_qty_and_ordered_qty_drop_conversion_dust`, `TestPurchaseOrder.test_ordered_qty_rounds_each_open_order_for_whole_number_item`, `TestPurchaseOrder.test_ordered_qty_for_closing_po`, `TestPurchaseOrder.test_deleting_rows_with_update_items_refreshes_their_other_bins`

---

<a id="e-buy-063"></a>

### E-BUY-063 · Legacy component reservation

`calculation` · trigger `called-by:update_reserved_qty_for_subcontract` · applies to Purchase Order · confidence high

For legacy orders visit supplied lines with raw item codes using their reserve warehouse. For that bin gather submitted legacy orders other than Closed with receipt below 100 percent. Group by order, treating null quantities as zero. Write `reserved_qty_for_sub_contract` and touch modification time. Other orders skip this step. The bin then recalculates and saves its `projected_qty`.

**Conditions**

- For that bin gather submitted legacy orders other than Closed with receipt below 100 percent.
- Other orders skip this step.

**Edge cases**

- The recomputation also filters supplied rows to the bin's raw item and reserve warehouse.

**Formula**

Reservation = sum over orders of max(sum(`required_qty`) − sum(`total_supplied_qty`), zero).

**Evidence** [purchase_order.py L771–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L771-L776) `PurchaseOrder.update_reserved_qty_for_subcontract`; [bin.py L164–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L164-L205) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-064"></a>

### E-BUY-064 · Blanket consumption

`calculation` · trigger `called-by:update_blanket_order` · applies to Purchase Order · confidence high

On submit, cancellation or state change lock distinct linked agreements in sorted order. For purchasing contracts group submitted linked order rows by item. Count stock quantity except for Stopped or Closed orders where only received quantity, null as zero, times conversion factor counts. Persist each agreement line's total or zero if absent.

**Conditions**

- On submit, cancellation or state change lock distinct linked agreements in sorted order.
- For purchasing contracts group submitted linked order rows by item.
- Count stock quantity except for Stopped or Closed orders where only received quantity, null as zero, times conversion factor counts.
- Persist each agreement line's total or zero if absent.

**Formula**

Consumed = sum(open stock quantities) + sum(stopped or closed receipts × conversion factors).

**Evidence** [purchase_order.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L569-L569) `PurchaseOrder.update_status`; [purchase_order.py L593–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L593-L593) `PurchaseOrder.on_submit`; [purchase_order.py L634–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L634-L634) `PurchaseOrder.on_cancel`; [stock_controller.py L2162–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2162-L2166) `<module>`; [blanket_order.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L24-L24) `<module>`; [blanket_order.py L286–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L286-L311) `<module>`

**Tests cited** `TestPurchaseOrder.test_blanket_order_on_po_close_and_open`

---

<a id="e-buy-065"></a>

### E-BUY-065 · Counterpart continuity

`state` · trigger `called-by:unlink_inter_company_doc` · applies to Purchase Order · confidence high

On submission with a reference set the Sales Order reciprocal order reference to this order. On cancellation clear references from all cancelled counterparts pointing here. Retain the cancelling order's own link for amendments. If its referenced sales order still points here replace that pointer with a remaining submitted purchase order referencing it, otherwise empty. Leave unrelated pointers intact.

**Conditions**

- On cancellation clear references from all cancelled counterparts pointing here.
- If its referenced sales order still points here replace that pointer with a remaining submitted purchase order referencing it, otherwise empty.

**Evidence** [purchase_order.py L595–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L595-L595) `PurchaseOrder.on_submit`; [purchase_order.py L636–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L636-L636) `PurchaseOrder.on_cancel`; [sales_invoice.py L2999–3027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2999-L3027) `<module>`

**Tests cited** `TestPurchaseOrder.test_internal_sales_order_links_back_to_purchase_order`, `TestPurchaseOrder.test_cancelling_one_partial_internal_order_keeps_source_linked_to_the_other`

---

<a id="e-buy-066"></a>

### E-BUY-066 · Automatic subcontract

`automation` · trigger `on_submit` · applies to Purchase Order · confidence high

Only on new-flow subcontract submission with automatic creation enabled call the subcontract mapper with save and notification requested. Submission of the resulting order is not requested. The mapper is `make_subcontracting_order`, which first refuses an order with no line whose quantity exceeds its subcontracted quantity, and saves the result only if the user may create Subcontracting Orders ([E-BUY-088](/kb/rules/e-buy-1/#e-buy-088)).

**Conditions**

- Only on new-flow subcontract submission with automatic creation enabled call the subcontract mapper with save and notification requested.

**Settings**

- Buying Settings.`auto_create_subcontracting_order` enables the request.

**Refused when**

- A fully subcontracted Purchase Order is refused.

**Evidence** [purchase_order.py L597–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L597-L597) `PurchaseOrder.on_submit`; [purchase_order.py L827–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L827-L830) `PurchaseOrder.auto_create_subcontracting_order`; [purchase_order.py L1119–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1119-L1144) `make_subcontracting_order`

**Tests cited** `TestPurchaseOrder.test_auto_create_subcontracting_order`

---

<a id="e-buy-067"></a>

### E-BUY-067 · Dropship selection

`permission` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.PurchaseOrder.update_dropship_received_qty` · applies to Purchase Order · confidence high

Recording delivered quantities for drop-ship lines through `update_dropship_received_qty` first requires write permission on the order and a non-empty list of changes. The changes are then processed one by one in the order given; for each, the first order line whose row name equals the supplied `name` is selected, and the call is refused if no line has that name. The per-line checks and the update that follow are described in the other rules on this method.

**Conditions**

- The caller has write permission on the Purchase Order.

**Refused when**

- The caller lacks write permission on the order: the framework refuses the call.
- The list of changes is empty: the user is told to select at least one item.
- A supplied row name matches no line of the order: the user is told the named row was not found.

**Evidence** [purchase_order.py L704–717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L704-L717) `PurchaseOrder.update_dropship_received_qty`

---

<a id="e-buy-068"></a>

### E-BUY-068 · Dropship field rights

`permission` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.PurchaseOrder.update_dropship_received_qty` · applies to Purchase Order · confidence high

Only supplier-delivered rows qualify for direct quantity edits. Check write access at the permission level of `received_qty` separately on each row. An empty selection is refused, and every entry must name a row of this order.

**Conditions**

- Only supplier-delivered rows qualify for direct quantity edits.

**Refused when**

- Ordinary rows are rejected as ineligible for direct delivery updates.
- Insufficient field access blocks changing received quantity for the item.
- Document write denial also stops editing.
- An empty selection asks the user to pick at least one item.
- An entry naming a row not on the order is refused.

**Evidence** [purchase_order.py L705–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L705-L706) `PurchaseOrder.update_dropship_received_qty`; [purchase_order.py L707–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L707-L730) `PurchaseOrder.update_dropship_received_qty`

---

<a id="e-buy-069"></a>

### E-BUY-069 · Dropship bounds

`validation` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.PurchaseOrder.update_dropship_received_qty` · applies to Purchase Order · confidence high

Require a nonzero quantity change. Compare decreases with current receipts and increases with unreceived quantity using unrounded values. Exact exhaustion in either direction is allowed.

**Conditions**

- Require a nonzero quantity change.

**Refused when**

- A false change requires deselecting the unchanged item.
- An excessive reduction reports the amount already delivered as limit.
- An excessive increase reports the remaining amount as limit.

**Evidence** [purchase_order.py L705–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L705-L705) `PurchaseOrder.update_dropship_received_qty`; [purchase_order.py L732–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L732-L751) `PurchaseOrder.update_dropship_received_qty`

---

<a id="e-buy-070"></a>

### E-BUY-070 · Apply direct delivery

`state` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.PurchaseOrder.update_dropship_received_qty` · applies to Purchase Order · confidence high

For each accepted change write `received_qty` as existing quantity plus the submitted change and touch modification time. Record a label comment naming the item and new total. After the batch recalculate receipt percentage, persist derived order status and refresh linked sales deliveries.

**Conditions**

- For each accepted change write `received_qty` as existing quantity plus the submitted change and touch modification time.
- After the batch recalculate receipt percentage, persist derived order status and refresh linked sales deliveries.

**Porting notes**

- No comparison with client-reported current quantity or explicit submitted-state guard appears here.
- Rows are checked and written one at a time, so a refusal on a later row relies on the request transaction to roll back earlier writes.

**Evidence** [purchase_order.py L705–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L705-L705) `PurchaseOrder.update_dropship_received_qty`; [purchase_order.py L753–763](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L753-L763) `PurchaseOrder.update_dropship_received_qty`

**Tests cited** `TestPurchaseOrder.test_drop_ship_delivered_qty_is_converted_to_sales_order_uom`

---

<a id="e-buy-071"></a>

### E-BUY-071 · Receipt percentage

`calculation` · trigger `called-by:update_receiving_percentage` · applies to Purchase Order · confidence high

Across all order rows cap received quantity at ordered quantity per row without a lower bound. Write `per_received` without touching modified time. If either sum is zero write zero, otherwise use the numeric ratio without explicit precision.

**Conditions**

- Across all order rows cap received quantity at ordered quantity per row without a lower bound.
- Write `per_received` without touching modified time.
- If either sum is zero write zero, otherwise use the numeric ratio without explicit precision.

**Formula**

Percentage = 100 × sum(min(received, ordered)) / sum(ordered).

**Evidence** [purchase_order.py L761–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L761-L761) `PurchaseOrder.update_dropship_received_qty`; [purchase_order.py L616–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L616-L619) `PurchaseOrder.on_cancel`; [purchase_order.py L778–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L778-L786) `PurchaseOrder.update_receiving_percentage`

**Tests cited** `TestPurchaseOrder.test_cancelling_drop_ship_po_resets_sales_order_delivery`

---

<a id="e-buy-072"></a>

### E-BUY-072 · Sales delivery conversion

`calculation` · trigger `called-by:update_delivered_qty_in_sales_order` · applies to Purchase Order · confidence high

For distinct linked sales orders in first encounter order where supplier delivery equals one, recompute each supplier-delivered sales row from all submitted purchase lines referencing that sales row. Divide summed received stock units by the sales factor or one and round at delivered field precision. Compute percentage over all sales lines only when ordered total is nonzero. Write delivery values without touching modification time, recompute sales status and notify.

**Conditions**

- For distinct linked sales orders in first encounter order where supplier delivery equals one, recompute each supplier-delivered sales row from all submitted purchase lines referencing that sales row.
- Compute percentage over all sales lines only when ordered total is nonzero.
- Write delivery values without touching modification time, recompute sales status and notify.

**Formula**

Delivered stock = sum(`received_qty` × `conversion_factor`). Percentage = 100 × sum(min(delivered, ordered)) / sum(ordered).

**Evidence** [purchase_order.py L682–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L682-L694) `PurchaseOrder.update_delivered_qty_in_sales_order`; [sales_order.py L806–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L806-L830) `<module>`

**Tests cited** `TestPurchaseOrder.test_drop_ship_delivered_qty_is_converted_to_sales_order_uom`, `TestPurchaseOrder.test_cancelling_drop_ship_po_resets_sales_order_delivery`

---

<a id="e-buy-073"></a>

### E-BUY-073 · Modification conflict

`validation` · trigger `called-by:update_status` · applies to Purchase Order · confidence high

Before a status update read the stored modification timestamp by order name and subtract the in-memory timestamp using database arithmetic. Continue if the query yields no difference.

**Conditions**

- Before a status update read the stored modification timestamp by order name and subtract the in-memory timestamp using database arithmetic.
- Continue if the query yields no difference.

**Refused when**

- A truthy difference raises a refresh request because the document changed.

**Porting notes**

- Subtraction depends on database timestamp coercion and does not lock the row.

**Evidence** [purchase_order.py L523–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L523-L531) `PurchaseOrder.check_modified_date`; [purchase_order.py L557–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L557-L557) `PurchaseOrder.update_status`

---

<a id="e-buy-074"></a>

### E-BUY-074 · Status change effects

`state` · trigger `called-by:update_status` · applies to Purchase Order · confidence high

After [E-BUY-073](/kb/rules/e-buy-1/#e-buy-073) check agreement capacity only when leaving Closed. Resolve the requested state using [E-BUY-027](/kb/rules/e-buy-1/#e-buy-027), refresh requested, ordered and legacy reserved quantities. Only when requesting Closed for new-flow subcontracting close all submitted linked subcontract orders. Reopening leaves those orders alone. Refresh blanket balances, notify and clear document notifications. The method is reached from the `update_status` endpoint, which accepts only Draft, Submitted, On Hold or Closed on a submitted order ([E-BUY-076](/kb/rules/e-buy-1/#e-buy-076)), and from the bulk action `close_or_unclose_purchase_orders`, which closes or reopens submitted orders only ([E-BUY-075](/kb/rules/e-buy-1/#e-buy-075)).

**Conditions**

- After [E-BUY-073](/kb/rules/e-buy-1/#e-buy-073) check agreement capacity only when leaving Closed.
- Only when requesting Closed for new-flow subcontracting close all submitted linked subcontract orders.

**Refused when**

- Endpoint: a requested status outside the four accepted values is refused.
- Endpoint: an order that is not submitted is refused.
- Bulk action: a supplied name that is not text is refused as a permission error.

**Evidence** [purchase_order.py L552–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L552-L571) `PurchaseOrder.update_status`; [purchase_order.py L832–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L832-L841) `PurchaseOrder.close_subcontracting_orders`; [subcontracting_order.py L782–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L782-L786) `<module>`; [purchase_order.py L1099–1109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1099-L1109) `update_status`; [purchase_order.py L862–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L862-L885) `close_or_unclose_purchase_orders`

**Tests cited** `TestPurchaseOrder.test_ordered_qty_for_closing_po`, `TestPurchaseOrder.test_blanket_order_on_po_close_and_open`

---

<a id="e-buy-075"></a>

### E-BUY-075 · Bulk close or reopen purchase orders

`state` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.close_or_unclose_purchase_orders` · applies to Purchase Order · confidence high

The bulk action `close_or_unclose_purchase_orders` accepts only POST requests and first requires write permission on the Purchase Order type. The `names` argument is decoded from JSON, and each name must be text. Each named order is then loaded with a submit permission check on that order. Only submitted orders (`docstatus` 1) are acted on. When the requested `status` is Closed, an order is closed only if its status is neither Cancelled nor Closed and either `per_received` or `per_billed` is below 100. For any other requested value, an order is reopened (with status Draft, from which the real status is derived again) only if its status is Closed. The blanket order balances are refreshed for every submitted order, whether or not its status changed, and the queued user messages are cleared at the end.

**Conditions**

- Orders that are draft or cancelled are skipped.
- An order that is both fully received and fully billed is not closed.

**Refused when**

- The user lacks write permission on Purchase Order: the call is refused.
- A supplied name is not a text value: refused as a permission error for an invalid name.
- The user lacks submit permission on a named order: loading it is refused and the batch stops.

**Edge cases**

- The status change itself has the effects of the single-order status change (see [E-BUY-074](/kb/rules/e-buy-1/#e-buy-074)).
- Unlike the single-order endpoint ([E-BUY-076](/kb/rules/e-buy-1/#e-buy-076)), the bulk action does not refresh delivery status on linked Sales Orders.

**Evidence** [purchase_order.py L862–885](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L862-L885) `close_or_unclose_purchase_orders`

---

<a id="e-buy-076"></a>

### E-BUY-076 · Set one purchase order status through the API

`permission` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.update_status` · applies to Purchase Order · confidence high

The POST endpoint `update_status` accepts only the requested values Draft, Submitted, On Hold or Closed. It loads the order with a submit permission check and requires the order to be submitted. It then applies the status change (see [E-BUY-074](/kb/rules/e-buy-1/#e-buy-074)) and afterwards refreshes the delivery status of the Sales Orders linked through drop-ship lines. No received or billed percentage is checked here, so an order can be closed or held through this endpoint even when it is complete.

**Conditions**

- The order has `docstatus` 1.
- The caller has submit permission on the order.

**Refused when**

- The requested status is not one of the four accepted values: refused, naming the value.
- The order is not submitted: the user is told that only a submitted order can be held, closed or re-opened.
- The user lacks submit permission on the order: refused by the permission check.

**Evidence** [purchase_order.py L1099–1109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1099-L1109) `update_status`

**Tests cited** `TestPurchaseOrder.test_update_status_accepts_only_hold_close_and_reopen_on_submitted_po`

---

<a id="e-buy-077"></a>

### E-BUY-077 · Select receipt rows

`integration` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_receipt` · applies to Purchase Order · confidence high

Decode string options, default missing options to empty. Require a submitted order. Parse a string target and aggregate its quantities by populated `purchase_order_item` including zero entries. Exclude delivery flag equal to one and enforce `filtered_children` membership only when nonempty. A zero quantity with the stored unit-price marker maps only when absent from that target. Other lines need absolute receipts plus absolute mapped quantity strictly below absolute ordered quantity. Carry supplier warehouse, order and row references, BOM, request and sales references including rows, and composite asset. Reset taxes and postprocess before returning.

**Conditions**

- Decode string options, default missing options to empty.
- Require a submitted order.
- Exclude delivery flag equal to one and enforce `filtered_children` membership only when nonempty.
- A zero quantity with the stored unit-price marker maps only when absent from that target.
- Other lines need absolute receipts plus absolute mapped quantity strictly below absolute ordered quantity.
- Reset taxes and postprocess before returning.

**Refused when**

- The mapper rejects an unsubmitted source.

**Edge cases**

- The mapping itself does not refuse a Closed or On Hold order; only the submitted document status is required here.
- The same method is used by the bulk creation of receipts from the order list.

**Evidence** [purchase_order.py L899–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L899-L907) `make_purchase_receipt`; [purchase_order.py L918–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L918-L961) `make_purchase_receipt`; [purchase_order.py L918–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L918-L921) `make_purchase_receipt.select_item`; [purchase_order.py L895–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L895-L896) `is_unit_price_row`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `<module>`; [bulk_transaction.py L202–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L202-L206) `task`

**Tests cited** `TestPurchaseOrder.test_make_purchase_receipt`, `TestPurchaseOrder.test_receive_zero_qty_purchase_order`

---

<a id="e-buy-078"></a>

### E-BUY-078 · Mapped receipt amounts

`calculation` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_receipt` · applies to Purchase Order · confidence high

For each selected order line the pending quantity in order units is the order `qty` minus `received_qty` minus the quantity already mapped into the target for that line, taken with their signs. The receipt row `qty` is set to the pending quantity, except on a unit price row (the order has `has_unit_price_items` on and the line `qty` is 0), where it is set to the order quantity, that is zero. The row `stock_qty`, `amount` and `base_amount` are computed from the pending quantity in both cases. No explicit rounding is applied.

**Conditions**

- The order line has been selected for mapping ([E-BUY-077](/kb/rules/e-buy-1/#e-buy-077)).

**Edge cases**

- For a unit price row the pending quantity is zero minus what was already received, so after earlier receipts the mapped stock quantity and amounts are negative until the receipt recalculates them.

**Formula**

pending = qty - (received_qty + mapped qty); receipt qty = pending, or the order qty (0) on a unit price row; stock_qty = pending * conversion_factor; amount = pending * rate; base_amount = pending * rate * conversion_rate

**Evidence** [purchase_order.py L900–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L900-L916) `make_purchase_receipt`; [purchase_order.py L909–916](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L909-L916) `make_purchase_receipt.update_item`; [purchase_order.py L895–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L895-L896) `is_unit_price_row`

**Tests cited** `TestPurchaseOrder.test_make_purchase_receipt`, `TestPurchaseOrder.test_discount_amount_partial_purchase_receipt`, `TestPurchaseOrder.test_receive_zero_qty_purchase_order`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-buy-079"></a>

### E-BUY-079 · Mapped receipt and invoice defaults

`defaulting` · trigger `called-by:set_missing_values` · applies to Purchase Order · confidence medium

Before filling missing values, when currency and the date-rate switch are set and no target item links a purchase receipt or invoice, mark `use_transaction_date_exchange_rate` and replace conversion rate with the buying rate from transaction to company currency on posting date. Otherwise keep the mapped rate. Run target defaults, taxes and totals, then serial and batch field selection in order.

**Conditions**

- Before filling missing values, when currency and the date-rate switch are set and no target item links a purchase receipt or invoice, mark `use_transaction_date_exchange_rate` and replace conversion rate with the buying rate from transaction to company currency on posting date.
- Otherwise keep the mapped rate.

**Settings**

- Buying Settings.`use_transaction_date_exchange_rate` enables replacement.

**Open questions**

- Which exchange quote providers and tax templates will the target site configure?

**Evidence** [purchase_order.py L888–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L888-L892) `set_missing_values`; [buying_controller.py L607–619](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L607-L619) `<module>`

---

<a id="e-buy-080"></a>

### E-BUY-080 · Invoice eligibility

`integration` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_invoice` · applies to Purchase Order · confidence high

For a submitted order parse optional JSON arguments and restrict to nonempty `filtered_children` when supplied. Sum submitted invoice quantity times invoice factor per `po_detail`, excluding returns unless they update order billing. Divide by order factor, round at order row quantity precision using [E-BUY-009](/kb/rules/e-buy-1/#e-buy-009) then add numeric existing target quantities by reference. A marked zero line maps only if unrepresented. Other rows map for a positive quantity balance or when unrepresented with billed quantity at least ordered but absolute billed value below absolute amount. Reset taxes, carry supplier warehouse and account currency, exclude payment terms template and map order, request and composite asset references. The portal action `make_purchase_invoice_from_portal` uses the same mapping with permission checks ignored and then requires the session user to be a portal user of the supplier ([E-BUY-083](/kb/rules/e-buy-1/#e-buy-083)).

**Conditions**

- For a submitted order parse optional JSON arguments and restrict to nonempty `filtered_children` when supplied.
- Sum submitted invoice quantity times invoice factor per `po_detail`, excluding returns unless they update order billing.
- A marked zero line maps only if unrepresented.
- Other rows map for a positive quantity balance or when unrepresented with billed quantity at least ordered but absolute billed value below absolute amount.
- Reset taxes, carry supplier warehouse and account currency, exclude payment terms template and map order, request and composite asset references.

**Refused when**

- The mapper requires a submitted source.
- Portal action: a session user who is not a portal user of the invoice supplier is refused.

**Edge cases**

- The same method serves the order's create action, the Purchase Invoice get-items action, bulk creation from the order list and the portal ([E-BUY-083](/kb/rules/e-buy-1/#e-buy-083)).

**Evidence** [purchase_order.py L964–966](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L964-L966) `make_purchase_invoice`; [purchase_order.py L983–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L983-L987) `get_mapped_purchase_invoice`; [purchase_order.py L1000–1016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1000-L1016) `get_mapped_purchase_invoice`; [purchase_order.py L1007–1009](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1007-L1009) `get_mapped_purchase_invoice.get_billed_and_mapped_qty`; [purchase_order.py L1011–1016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1011-L1016) `get_mapped_purchase_invoice.is_qty_billed_below_amount`; [purchase_order.py L1034–1080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1034-L1080) `get_mapped_purchase_invoice`; [purchase_order.py L1034–1037](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1034-L1037) `get_mapped_purchase_invoice.select_item`; [purchase_order.py L895–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L895-L896) `is_unit_price_row`; [mapper.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/mapper.py#L8-L25) `<module>`; [purchase_order_analysis.py L125–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/report/purchase_order_analysis/purchase_order_analysis.py#L125-L145) `get_billed_qty_data`; [purchase_order.py L969–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L969-L980) `make_purchase_invoice_from_portal`

**Tests cited** `TestPurchaseOrder.test_make_purchase_invoice`, `TestPurchaseOrder.test_po_billed_amount_against_return_entry`, `TestPurchaseOrder.test_billed_qty_after_debit_note_in_stock_uom`, `TestPurchaseOrder.test_fully_billed_row_with_recurring_conversion_factor_is_not_billed_again`, `TestPurchaseOrder.test_returned_qty_from_invoice_return_ignores_receipts`, `TestPurchaseOrder.test_order_neutral_debit_note_stays_out_of_later_billing`

---

<a id="e-buy-081"></a>

### E-BUY-081 · Invoice line balance

`calculation` · trigger `called-by:get_mapped_purchase_invoice` · applies to Purchase Order · confidence high

For eligible lines set zero quantity for marked unit-price rows. Otherwise subtract the billed and mapped total from [E-BUY-080](/kb/rules/e-buy-1/#e-buy-080) with a zero floor. Resolve cost center from source row then project then company-specific buying defaults on item and item group in that order.

**Conditions**

- Otherwise subtract the billed and mapped total from [E-BUY-080](/kb/rules/e-buy-1/#e-buy-080) with a zero floor.

**Edge cases**

- A row that qualifies only because its billed amount is below its ordered amount, while the billed quantity already covers the ordered quantity, is mapped with quantity zero, so the invoice shows the line without any quantity to bill.

**Formula**

Invoice quantity = max(order quantity − accounted quantity, zero) except marked rows.

**Evidence** [purchase_order.py L983–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L983-L983) `get_mapped_purchase_invoice`; [purchase_order.py L1018–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1018-L1032) `get_mapped_purchase_invoice.update_item`; [purchase_order.py L895–896](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L895-L896) `is_unit_price_row`; [purchase_order.py L1011–1016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1011-L1016) `get_mapped_purchase_invoice.is_qty_billed_below_amount`

**Tests cited** `TestPurchaseOrder.test_bill_zero_qty_purchase_order`, `TestPurchaseOrder.test_purchase_invoice_creation_with_partial_qty`, `TestPurchaseOrder.test_full_qty_billed_below_amount_is_mapped_with_zero_qty`

---

<a id="e-buy-082"></a>

### E-BUY-082 · Invoice postprocessing

`defaulting` · trigger `called-by:get_mapped_purchase_invoice` · applies to Purchase Order · confidence medium

Forward the permission bypass flag, false by default, to mapping and to the invoice. Apply [E-BUY-079](/kb/rules/e-buy-1/#e-buy-079), fetch advances only when automatic allocation is enabled, set the payment schedule and assign the supplier account for the order company to `credit_to`. Return the mapped document without an explicit save here.

**Conditions**

- Apply [E-BUY-079](/kb/rules/e-buy-1/#e-buy-079), fetch advances only when automatic allocation is enabled, set the payment schedule and assign the supplier account for the order company to `credit_to`.
- Return the mapped document without an explicit save here.

**Open questions**

- How does the external invoice controller distribute each advance and schedule remainder?

**Evidence** [purchase_order.py L983–998](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L983-L998) `get_mapped_purchase_invoice`; [purchase_order.py L989–998](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L989-L998) `get_mapped_purchase_invoice.postprocess`; [purchase_order.py L1071–1080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1071-L1080) `get_mapped_purchase_invoice`

**Tests cited** `TestPurchaseOrder.test_make_purchase_invoice_with_terms`, `TestPurchaseOrder.test_terms_are_not_copied_if_automatically_fetch_payment_terms_is_unchecked`, `TestPurchaseOrder.test_terms_copied`, `TestPurchaseOrder.test_payment_terms_are_fetched_when_creating_purchase_invoice`, `TestPurchaseOrder.test_multiple_advances_against_purchase_order_are_allocated_across_partial_purchase_invoices`

---

<a id="e-buy-083"></a>

### E-BUY-083 · Portal user creates a purchase invoice from an order

`permission` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_purchase_invoice_from_portal` · applies to Purchase Order, Purchase Invoice · confidence high

The POST method `make_purchase_invoice_from_portal` first maps the order into a Purchase Invoice with permission checks switched off (`ignore_permissions`), using the same mapping as the desk action, and marks the new invoice to ignore permissions. Only after mapping does it require that the session user is listed among the Portal User rows of the invoice supplier. It then removes every invoice line whose quantity is zero, saves the invoice as a draft (which therefore also bypasses role permissions) and answers with a redirect to the invoice under the purchase invoices portal route.

**Conditions**

- The source order is submitted (checked by the mapping).

**Refused when**

- The session user is not a portal user of the invoice supplier: refused as not permitted, and nothing is saved.

**Edge cases**

- Unit price lines are mapped with zero quantity and are therefore removed.
- No explicit check covers the case where every line is removed.

**Porting notes**

- The authorisation check runs after the mapping; a re-implementation should authorise before doing the work.

**Evidence** [purchase_order.py L969–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L969-L980) `make_purchase_invoice_from_portal`; [purchase_order.py L989–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L989-L991) `get_mapped_purchase_invoice.postprocess`; [purchase_order.py L1018–1023](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1018-L1023) `get_mapped_purchase_invoice.update_item`

**Tests cited** `TestPurchaseOrder.test_portal_purchase_invoice_skips_zero_qty_rows`

---

<a id="e-buy-084"></a>

### E-BUY-084 · Internal order direction

`permission` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_inter_company_sales_order` · applies to Purchase Order · confidence high

Creating the counterpart Sales Order from a Purchase Order (`make_inter_company_sales_order`) delegates to the shared intercompany mapping with the Purchase Order as source and Sales Order as target. The mapping loads the source order and sums, by `purchase_order_item`, the stock quantities already on submitted Sales Orders that reference it; reading these requires read access to the source order. If the source order itself carries a counterpart reference and none of its lines appears in that sum, it was created from a sales document and the opposite direction cannot be created from it.

**Conditions**

- Sum stock quantities by populated `purchase_order_item` for submitted Sales Orders referencing it.
- If the source has a counterpart reference but none of its lines occurs in that map, disallow creating the opposite direction again.

**Refused when**

- The source order was itself created from a counterpart sales document: refused, naming that document.
- The user lacks read access to the source order: the lookup of already ordered quantities is refused.

**Evidence** [purchase_order.py L1112–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1112-L1116) `make_inter_company_sales_order`; [sales_invoice.py L3262–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3262-L3276) `<module>`; [sales_invoice.py L3475–3487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3475-L3487) `<module>`; [sales_invoice.py L3499–3532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3499-L3532) `<module>`; [sales_invoice.py L3538–3556](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3538-L3556) `<module>`; [sales_invoice.py L3261–3276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3261-L3276) `make_inter_company_transaction`

**Tests cited** `TestPurchaseOrder.test_no_internal_sales_order_from_purchase_order_made_from_one`, `TestPurchaseOrder.test_second_partial_internal_order_links_to_its_own_source`

---

<a id="e-buy-085"></a>

### E-BUY-085 · Internal sales identity

`defaulting` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_inter_company_sales_order` · applies to Purchase Order · confidence high

Use the company represented by the supplier. Find enabled internal customers representing the purchasing company. With multiple candidates prefer the Customer dynamic link from company address or else shipping address, falling back to the first candidate. Require the buying price list to support both directions except for internal transfers. Set selling list from buying list and link the source. Clear inapplicable terms, use linked supplier address as company address and linked shipping address as both customer and shipping address, then request customer taxes for those addresses. Zero both exchange rates before filling defaults and purchase references.

**Conditions**

- Find enabled internal customers representing the purchasing company.
- Require the buying price list to support both directions except for internal transfers.
- Zero both exchange rates before filling defaults and purchase references.

**Refused when**

- Absent customer representatives block mapping for this company.
- A single-direction list outside internal transfer is rejected.
- Unresolved counterpart identity stops mapping.

**Evidence** [purchase_order.py L1112–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1112-L1116) `make_inter_company_sales_order`; [sales_invoice.py L3172–3230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3172-L3230) `<module>`; [sales_invoice.py L3275–3298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3275-L3298) `<module>`; [sales_invoice.py L3346–3377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3346-L3377) `<module>`

**Tests cited** `TestPurchaseOrder.test_internal_sales_order_drops_buying_only_terms`

---

<a id="e-buy-086"></a>

### E-BUY-086 · Internal sales balance

`calculation` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_inter_company_sales_order` · applies to Purchase Order · confidence high

Map positive remaining quantities from submitted purchase orders. With no previous stock use numeric source quantity. Otherwise round remaining stock at source stock precision, floor at zero, divide by numeric factor or one and round at quantity precision. Preserve rate, source order and request links including rows. Exclude income and expense accounts, cost center and ordinary warehouse. For non-stock-updating orders map source warehouse to sales warehouse. Clear tax templates belonging to another company and enable separate serial or batch fields when supplied without bundle.

**Conditions**

- Map positive remaining quantities from submitted purchase orders.
- Otherwise round remaining stock at source stock precision, floor at zero, divide by numeric factor or one and round at quantity precision.
- Exclude income and expense accounts, cost center and ordinary warehouse.
- Clear tax templates belonging to another company and enable separate serial or batch fields when supplied without bundle.

**Refused when**

- No resulting lines reports that all rows were ordered.
- A draft or cancelled order fails source validation.

**Formula**

Remaining stock = `stock_qty` − previously ordered stock.

**Evidence** [purchase_order.py L1112–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1112-L1116) `make_inter_company_sales_order`; [sales_invoice.py L3262–3269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3262-L3269) `<module>`; [sales_invoice.py L3379–3472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3379-L3472) `<module>`; [sales_invoice.py L3490–3495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3490-L3495) `<module>`

**Tests cited** `TestPurchaseOrder.test_internal_sales_order_maps_only_open_unordered_rows_of_submitted_po`, `TestPurchaseOrder.test_repeat_internal_order_converts_ordered_qty_to_source_uom`

---

<a id="e-buy-087"></a>

### E-BUY-087 · Subcontract capacity

`validation` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_subcontracting_order` · applies to Purchase Order · confidence high

Before mapping require at least one order row with quantity strictly above subcontracted quantity under the named parent. The existence test alone has no status filter.

**Conditions**

- Before mapping require at least one order row with quantity strictly above subcontracted quantity under the named parent.

**Refused when**

- No qualifying rows, including an empty order, reports full subcontracting.

**Evidence** [purchase_order.py L1119–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1119-L1125) `make_subcontracting_order`; [purchase_order.py L1142–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1142-L1144) `make_subcontracting_order`; [purchase_order.py L1147–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1147-L1154) `is_po_fully_subcontracted`

**Tests cited** `TestPurchaseOrder.test_subcontracting_order_skips_closed_rows_and_closed_pos`

---

<a id="e-buy-088"></a>

### E-BUY-088 · Saving and submitting the mapped subcontracting order

`state` · trigger `api:erpnext.buying.doctype.purchase_order.purchase_order.make_subcontracting_order` · applies to Purchase Order, Subcontracting Order · confidence high

`make_subcontracting_order` refuses a fully subcontracted order (see [E-BUY-087](/kb/rules/e-buy-1/#e-buy-087)) and otherwise maps the Purchase Order into a Subcontracting Order. The mapped document is returned unsaved unless saving or submitting was requested and the user may create Subcontracting Orders; in that case it is saved. Submission is attempted only when requested and the user may submit that document; an error raised during submission is caught and written as a comment on the saved draft instead of failing the call. When notification was requested, a green alert with a link to the created order is shown, but only on the path where the document was saved, and even if the submission failed.

**Conditions**

- Saving requires `save` or `submit` to be requested and create permission.

**Refused when**

- No order line has a quantity above its subcontracted quantity: refused as fully subcontracted.

**Edge cases**

- Without create permission the unsaved mapped document is returned silently.

**Evidence** [purchase_order.py L1119–1144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1119-L1144) `make_subcontracting_order`

**Tests cited** `TestPurchaseOrder.test_auto_create_subcontracting_order`

---

<a id="e-buy-089"></a>

### E-BUY-089 · Subcontract service mapping

`integration` · trigger `called-by:get_mapped_subcontracting_order` · applies to Purchase Order · confidence high

For string targets decode JSON, remove service, finished and supplied item tables and serialize again. Map a submitted order excluding overall quantity, total and net total. Select only rows exceeding subcontracted quantities and create service lines carrying purchase row and material request references, omitting quantity, finished quantity and amount until populated.

**Conditions**

- Map a submitted order excluding overall quantity, total and net total.
- Select only rows exceeding subcontracted quantities and create service lines carrying purchase row and material request references, omitting quantity, finished quantity and amount until populated.

**Refused when**

- A nonsubmitted source fails mapping.

**Evidence** [purchase_order.py L1157–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1157-L1158) `get_mapped_subcontracting_order`; [purchase_order.py L1158–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1158-L1158) `get_mapped_subcontracting_order.post_process`; [purchase_order.py L1188–1222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1188-L1222) `get_mapped_subcontracting_order`

**Tests cited** `TestPurchaseOrder.test_subcontracting_order_skips_closed_rows_and_closed_pos`, `TestPurchaseOrder.test_subcontracting_order_qty_is_limited_in_po_uom`

---

<a id="e-buy-090"></a>

### E-BUY-090 · Populate subcontract goods

`calculation` · trigger `called-by:get_mapped_subcontracting_order` · applies to Purchase Order · confidence high

Load the finished item and reread quantities, subassembly and project from each linked order line. Skip exactly zero available service quantity. Set service quantity to available, amount to available times service rate and finished quantity at Purchase Order Item quantity precision. Append goods with item identity, description, stock unit, target schedule, conversion ratio, BOM, order row, request links, subassembly and project, then fill defaults. The goods row BOM is the finished good BOM of the active Subcontracting BOM, else the item's default BOM, else the template's default BOM, and the target then fills its remaining missing values.

**Conditions**

- Skip exactly zero available service quantity.

**Refused when**

- A service without a finished item is refused with the service identified.

**Edge cases**

- A service row whose available quantity is negative is not skipped; only an exact zero is.

**Formula**

Available = ordered − subcontracted. Ratio = original service / original finished quantity. Goods = round(available / ratio, order quantity precision).

**Evidence** [purchase_order.py L1157–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1157-L1160) `get_mapped_subcontracting_order`; [purchase_order.py L1158–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1158-L1160) `get_mapped_subcontracting_order.post_process`; [subcontracting_order.py L357–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L357-L415) `<module>`; [subcontracting_order.py L417–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L417-L421) `<module>`; [subcontracting_bom.py L111–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L111-L119) `get_finished_good_bom`

**Tests cited** `TestPurchaseOrder.test_new_sc_flow`, `TestPurchaseOrder.test_subcontracting_order_qty_is_limited_in_po_uom`

---

<a id="e-buy-091"></a>

### E-BUY-091 · Subcontract locations

`defaulting` · trigger `called-by:get_mapped_subcontracting_order` · applies to Purchase Order · confidence high

After population assign all goods the target default warehouse, otherwise source default, otherwise each linked order line's warehouse. Copy each source job card. While supplier warehouse is blank try each job card's cached work-in-progress warehouse. Pick one arbitrary distinct nonblank source plan if available. Reserve stock from the global switch or, if false, the target plan flag.

**Conditions**

- After population assign all goods the target default warehouse, otherwise source default, otherwise each linked order line's warehouse.
- Pick one arbitrary distinct nonblank source plan if available.
- Reserve stock from the global switch or, if false, the target plan flag.

**Settings**

- Stock Settings.`auto_reserve_stock` takes priority over Production Plan.`reserve_stock`.

**Evidence** [purchase_order.py L1157–1186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1157-L1186) `get_mapped_subcontracting_order`; [purchase_order.py L1158–1186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1158-L1186) `get_mapped_subcontracting_order.post_process`

**Tests cited** `TestPurchaseOrder.test_subcontracting_order_takes_warehouse_from_its_own_po_row`

---

<a id="e-buy-092"></a>

### E-BUY-092 · Portal list

`integration` · trigger `called-by:get_list_context` · applies to Purchase Order · confidence high

Extend contact list context with search and sidebar enabled and breadcrumbs suppressed. Use the standard list template and a purchase order heading.

**Conditions**

- Extend contact list context with search and sidebar enabled and breadcrumbs suppressed.

**Evidence** [purchase_order.py L1083–1096](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L1083-L1096) `get_list_context`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-093"></a>

### E-BUY-093 · Order dashboard

`integration` · trigger `called-by:get_data` · applies to Purchase Order · confidence high

Use `purchase_order` for receipts, invoices, sales, subcontract orders, subcontract receipts and stock entries. Journal and payment entries and payment requests use `reference_name` and repeat records use `reference_document`. Obtain request, quotation, project, sales, BOM, plan and blanket links from order items.

**Evidence** [purchase_order_dashboard.py L4–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order_dashboard.py#L4-L38) `get_data`

---

<a id="e-buy-094"></a>

### E-BUY-094 · Lookup index

`data-model` · trigger `on_doctype_update` · applies to Purchase Order · confidence high

When Purchase Order Item metadata changes create a composite index ordered by `item_code` then warehouse for item and location lookups.

**Conditions**

- When Purchase Order Item metadata changes create a composite index ordered by `item_code` then warehouse for item and location lookups.

**Evidence** [purchase_order_item.py L103–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order_item/purchase_order_item.py#L103-L104) `on_doctype_update`

---

<a id="e-buy-095"></a>

### E-BUY-095 · Form setup

`defaulting` · trigger `client` · applies to Purchase Order · confidence high

Install purchasing tax checks and warehouse queries. Constrain expenses by company, refresh dimensions on company change and use subcontracted item lookup for finished goods. Legacy reserve locations must be company leaves excluding supplier warehouse. Legacy BOMs must be active, submitted and match company and item. On subcontract change in legacy mode request default bills for coded rows with exactly empty bill strings. On load add both unreconciliation types to cancellation exclusions, default missing transaction date to today and zero advance paid on new orders including amendments.

**Conditions**

- Legacy reserve locations must be company leaves excluding supplier warehouse.
- Legacy BOMs must be active, submitted and match company and item.
- On load add both unreconciliation types to cancellation exclusions, default missing transaction date to today and zero advance paid on new orders including amendments.

**Evidence** [purchase_order.js L7–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L7-L55) `<module>`; [purchase_order.js L127–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L127-L145) `<module>`; [purchase_order.js L856–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L856-L888) `<module>`; [buying.js L607–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L607-L624) `<module>`

---

<a id="e-buy-096"></a>

### E-BUY-096 · Form schedule

`defaulting` · trigger `client` · applies to Purchase Order · confidence high

On the Purchase Order form, changing the header `schedule_date` to a value overwrites `schedule_date` on every item row. When the form loads, is validated or renders a row, the header date is copied only into rows whose date is empty. Changing a row `schedule_date` to a value fills the empty rows from the header date, or, when the header date is empty, from that row. On refresh and when `transaction_date` changes, the header date picker does not allow a date earlier than `transaction_date`, and changing `transaction_date` also clears the header `schedule_date`. A saved draft with `has_unit_price_items` on shows a note that the order contains unit price items.

**Conditions**

- On load, validation and row rendering fill blanks only.
- Refresh and transaction date change set the header picker minimum to the transaction date when present.
- Show the unit pricing note on draft refresh.

**Evidence** [purchase_order.js L57–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L57-L87) `<module>`; [purchase_order.js L132–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L132-L135) `<module>`; [purchase_order.js L169–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L169-L178) `<module>`; [purchase_order.js L467–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L467-L469) `<module>`; [purchase_order.js L837–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L837-L839) `<module>`; [purchase_order.js L870–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L870-L879) `<module>`; [utils.js L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L298-L307) `<module>`; [buying.js L712–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L712-L718) `<module>`; [transaction.js L3619–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3619-L3634) `<module>`

---

<a id="e-buy-097"></a>

### E-BUY-097 · Legacy component returns

`integration` · trigger `client` · applies to Purchase Order · confidence high

Legacy refresh removes Duplicate and offers component return only when receipt is exactly 100 percent or order Closed and supplied rows have truthy total supplied unequal to consumption. Pass those row names with order type and name, then open the returned stock entry when present.

**Conditions**

- Legacy refresh removes Duplicate and offers component return only when receipt is exactly 100 percent or order Closed and supplied rows have truthy total supplied unequal to consumption.
- Pass those row names with order type and name, then open the returned stock entry when present.

**Evidence** [purchase_order.js L70–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L70-L125) `<module>`

---

<a id="e-buy-098"></a>

### E-BUY-098 · Service to finished good

`defaulting` · trigger `client` · applies to Purchase Order · confidence high

On a subcontracted Purchase Order of the current flow, when a row gets an `item_code` and has no `fg_item`, the browser asks for the active Subcontracting BOMs that use the code as service item. If exactly one finished good is returned, it is written to `fg_item` and the row `uom` is set to that finished good's unit. If several are returned, the user picks one in a dialog and only a selection that matches a returned entry is applied in the same way. The values are assigned directly to the row, so the handler that runs on a change of `fg_item` ([E-BUY-099](/kb/rules/e-buy-1/#e-buy-099)) is not triggered and service quantity is not recalculated. An empty result leaves the row unchanged.

**Conditions**

- `is_subcontracted` is on and `is_old_subcontracting_flow` is off.

**Evidence** [purchase_order.js L147–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L147-L165) `<module>`; [purchase_order.js L180–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L180-L226) `<module>`; [subcontracting_bom.py L234–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L234-L243) `<module>`

---

<a id="e-buy-099"></a>

### E-BUY-099 · Finished good to service

`calculation` · trigger `client` · applies to Purchase Order · confidence high

On a subcontracted Purchase Order of the current flow, choosing `fg_item` on a row fetches one active Subcontracting BOM for that finished good (no ordering is specified). The row `item_code` is set to its `service_item`, `qty` to `fg_item_qty` times `conversion_factor`, and `uom` to `service_item_uom`. Changing `qty` on a row with a finished good sets `fg_item_qty` to `qty` divided by `conversion_factor`, but only when both the row item and the row unit equal the BOM service item and service unit. The `conversion_factor` of a Subcontracting BOM is its service item quantity divided by its finished good quantity. When no BOM is found, or item or unit differ, nothing changes. The lookup requires read permission on Purchase Order or Sales Order.

**Conditions**

- `is_subcontracted` is on and `is_old_subcontracting_flow` is off.

**Refused when**

- The user can read neither Purchase Order nor Sales Order: the lookup is refused.

**Formula**

Service quantity = finished quantity × conversion factor. In reverse divide by that factor.

**Evidence** [purchase_order.js L228–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L228-L271) `<module>`; [subcontracting_bom.py L214–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L214-L230) `<module>`; [subcontracting_bom.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L107-L108) `SubcontractingBOM.set_conversion_factor`; [subcontracting_bom.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L154-L157) `check_order_read_permission`

---

<a id="e-buy-100"></a>

### E-BUY-100 · Order action visibility

`state` · trigger `client` · applies to Purchase Order · confidence high

For submitted orders outside Closed and Delivered allow item editing including additions if both receipt and billing are below 100 and load metadata is absent or permits it. If either percentage is below 100 and the user can submit, offer Close plus Hold or Resume according to hold state. Require a hold reason and post a signed comment before requesting On Hold on success. Resume requests Draft. Closed or Delivered orders with submit rights instead offer reopening through Submitted. Reload after status callbacks.

**Conditions**

- For submitted orders outside Closed and Delivered allow item editing including additions if both receipt and billing are below 100 and load metadata is absent or permits it.
- If either percentage is below 100 and the user can submit, offer Close plus Hold or Resume according to hold state.
- Require a hold reason and post a signed comment before requesting On Hold on success.
- Resume requests Draft.
- Closed or Delivered orders with submit rights instead offer reopening through Submitted.
- Reload after status callbacks.

**Evidence** [purchase_order.js L289–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L289-L373) `<module>`; [purchase_order.js L685–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L685-L730) `<module>`; [purchase_order.js L845–854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L845-L854) `<module>`

---

<a id="e-buy-101"></a>

### E-BUY-101 · Delivery editor

`defaulting` · trigger `client` · applies to Purchase Order · confidence high

Show the delivery area for any supplier-delivered item. Offer direct delivery on submitted orders excluding Closed, Delivered and Completed. Include only supplier-delivered rows with fixed membership, precheck open rows and require change defaulted to ordered minus received. Send selected names, current delivered values defaulted to zero and changes. On success reload, confirm and dismiss.

**Conditions**

- Show the delivery area for any supplier-delivered item.
- Offer direct delivery on submitted orders excluding Closed, Delivered and Completed.
- Include only supplier-delivered rows with fixed membership, precheck open rows and require change defaulted to ordered minus received.
- The order is submitted and its status is not Closed, Delivered or Completed.

**Evidence** [purchase_order.js L289–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L289-L310) `<module>`; [purchase_order.js L356–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L356-L365) `<module>`; [purchase_order.js L732–835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L732-L835) `<module>`

---

<a id="e-buy-102"></a>

### E-BUY-102 · Receipt and supply buttons

`integration` · trigger `client` · applies to Purchase Order · confidence high

For a submitted order whose status is neither Closed nor On Hold, receipt mapping is offered when the order has at least one row not delivered by the supplier and some such row has `received_qty` below `qty`. Only when that receipt action is offered can the subcontracting actions appear for a subcontracted order: in the legacy flow a material transfer to the supplier if any supplied component has `required_qty` above `supplied_qty`, and in the current flow a Subcontracting Order if any item row has a quantity different from its `subcontracted_qty`. The created records are opened as unsaved forms.

**Conditions**

- The order is submitted, not Closed and not On Hold.
- An ordinary row is still short of its ordered quantity; an order whose ordinary rows are fully received offers neither receipt nor subcontracting actions.

**Evidence** [purchase_order.js L310–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L310-L311) `<module>`; [purchase_order.js L374–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L374-L412) `<module>`; [purchase_order.js L471–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L471-L487) `<module>`; [purchase_order.js L496–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L496-L502) `<module>`; [purchase_order.js L511–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L511-L517) `<module>`

---

<a id="e-buy-103"></a>

### E-BUY-103 · Billing buttons

`integration` · trigger `client` · applies to Purchase Order · confidence high

For submitted orders outside Closed and On Hold, billing strictly below 100 without rounding offers invoice mapping. Also offer scheduled payment requests with create permission and payment entries with create permission unless Delivered. For an internal supplier independently offer sales mapping using the purchase row reference, labelled internal for equal companies and intercompany otherwise.

**Conditions**

- For submitted orders outside Closed and On Hold, billing strictly below 100 without rounding offers invoice mapping.
- Also offer scheduled payment requests with create permission and payment entries with create permission unless Delivered.
- For an internal supplier independently offer sales mapping using the purchase row reference, labelled internal for equal companies and intercompany otherwise.

**Evidence** [purchase_order.js L310–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L310-L311) `<module>`; [purchase_order.js L374–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L374-L375) `<module>`; [purchase_order.js L413–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L413-L464) `<module>`; [purchase_order.js L489–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L489-L509) `<module>`

---

<a id="e-buy-104"></a>

### E-BUY-104 · Draft sources

`integration` · trigger `client` · applies to Purchase Order · confidence high

Allow child selection from submitted Purchase requests for this company excluding Stopped and requiring ordering below 100 percent. Also offer submitted supplier quotations excluding Stopped, Ordered and Expired, seeded with current supplier. The historical pricing action marks the order dirty and recomputes taxes and totals after repricing.

**Conditions**

- Allow child selection from submitted Purchase requests for this company excluding Stopped and requiring ordering below 100 percent.
- Also offer submitted supplier quotations excluding Stopped, Ordered and Expired, seeded with current supplier.
- The historical pricing action marks the order dirty and recomputes taxes and totals after repricing.

**Evidence** [purchase_order.js L462–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L462-L464) `<module>`; [purchase_order.js L519–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L519-L583) `<module>`

---

<a id="e-buy-106"></a>

### E-BUY-106 · New order row

`defaulting` · trigger `client` · applies to Purchase Order · confidence high

On adding an item take project and schedule from the header independently, falling back to the first row for each missing header value. A changed terms template requests its terms.

**Conditions**

- On adding an item take project and schedule from the header independently, falling back to the first row for each missing header value.

**Evidence** [purchase_order.js L663–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L663-L683) `<module>`

---

<a id="e-buy-107"></a>

### E-BUY-107 · Progress indicators

`state` · trigger `client` · applies to Purchase Order · confidence high

A marked zero row is yellow, otherwise a row received at least in full is green and the rest orange. List precedence is Closed, On Hold, Delivered, then initiated advance as To Pay. Below 100 percent receipt show both pending if billing is below 100 and receipt pending otherwise. At or above full receipt show pending billing below 100 and completion for exactly 100 billed. Delivered links to the Closed filter. Progress filters require submitted nonclosed orders and use equality for the full side.

**Conditions**

- A marked zero row is yellow, otherwise a row received at least in full is green and the rest orange.
- Below 100 percent receipt show both pending if billing is below 100 and receipt pending otherwise.
- At or above full receipt show pending billing below 100 and completion for exactly 100 billed.
- Progress filters require submitted nonclosed orders and use equality for the full side.

**Edge cases**

- When received is at least 100 percent and billed is above 100 percent (and no earlier condition applies), the list function returns no indicator of its own.

**Evidence** [purchase_order.js L27–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L27-L37) `<module>`; [purchase_order_list.js L1–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order_list.js#L1-L50) `<module>`

---

<a id="e-buy-108"></a>

### E-BUY-108 · List operations

`integration` · trigger `client` · applies to Purchase Order · confidence high

Send selected orders to bulk status change with Closed or Submitted. Offer bulk invoice, receipt and advance payment creation independently according to create permission for the respective destination.

**Conditions**

- Send selected orders to bulk status change with Closed or Submitted.

**Evidence** [purchase_order_list.js L51–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order_list.js#L51-L79) `<module>`

---

<a id="e-buy-109"></a>

### E-BUY-109 · Buying Settings fields from supp_master_name to bill_for_rejected_quantity_in_purchase_invoice

`data-model` · trigger `called-by:frappe.new_doc` · applies to Buying Settings · confidence high

The Buying Settings definition declares these fields. `supp_master_name` is a selection among Supplier Name, Naming Series, Auto Name; it is defaulted to Supplier Name. `supplier_group` is a link to Supplier Group. `buying_price_list` is a link to Price List. `po_required` is a selection among No, Yes. `pr_required` is a selection among No, Yes. `maintain_same_rate` is a yes/no flag; it is defaulted to off. `allow_multiple_items` is a yes/no flag; it is defaulted to off. `backflush_raw_materials_of_subcontract_based_on` is a selection among BOM, Material Transferred for Subcontract; it is defaulted to BOM. `over_transfer_allowance` is a decimal number; it is shown only when the backflush setting `backflush_raw_materials_of_subcontract_based_on` equals BOM. `maintain_same_rate_action` is a selection among Stop, Warn; it is defaulted to Stop; it is shown only when `maintain_same_rate` is on; it becomes mandatory when `maintain_same_rate` is on. `role_to_override_stop_action` is a link to Role; it is shown only when `maintain_same_rate` is on. `bill_for_rejected_quantity_in_purchase_invoice` is a yes/no flag; it is defaulted to on.

**Evidence** [buying_settings.json L58–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L58-L146) `<module>`; [buying_settings.py L11–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L11-L50) `<module>`

---

<a id="e-buy-110"></a>

### E-BUY-110 · Buying Settings fields from disable_last_purchase_rate to allow_negative_rates_for_items

`data-model` · trigger `called-by:frappe.new_doc` · applies to Buying Settings · confidence high

The Buying Settings definition declares these fields. `disable_last_purchase_rate` is a yes/no flag; it is defaulted to off. `show_pay_button` is a yes/no flag; it is defaulted to on; it is shown only when the payments application is installed. `set_landed_cost_based_on_purchase_invoice_rate` is a yes/no flag; it is defaulted to off; it is shown only when `maintain_same_rate` is off. `use_transaction_date_exchange_rate` is a yes/no flag; it is defaulted to off. `blanket_order_allowance` is a decimal number; it is defaulted to 0. `auto_create_subcontracting_order` is a yes/no flag; it is defaulted to off. `auto_create_purchase_receipt` is a yes/no flag; it is defaulted to off. `project_update_frequency` is a selection among Each Transaction, Manual; it is defaulted to Each Transaction. `allow_zero_qty_in_purchase_order` is a yes/no flag; it is defaulted to off. `allow_zero_qty_in_request_for_quotation` is a yes/no flag; it is defaulted to off. `allow_zero_qty_in_supplier_quotation` is a yes/no flag; it is defaulted to off. `set_valuation_rate_for_rejected_materials` is a yes/no flag; it is defaulted to off; it is shown only when `bill_for_rejected_quantity_in_purchase_invoice` is on. `fixed_email` is a link to Email Account; only Email Account records with `enable_outgoing` on can be picked. `validate_consumed_qty` is a yes/no flag; it is defaulted to off; it is shown only when `backflush_raw_materials_of_subcontract_based_on` equals Material Transferred for Subcontract. `allow_negative_rates_for_items` is a yes/no flag; it is defaulted to off.

**Evidence** [buying_settings.json L161–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L161-L281) `<module>`; [buying_settings.py L11–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L11-L50) `<module>`

---

<a id="e-buy-111"></a>

### E-BUY-111 · Buying Settings fields from configure to over_order_allowance

`data-model` · trigger `called-by:frappe.new_doc` · applies to Buying Settings · confidence high

The Buying Settings definition declares these fields. `configure` is an action button; it is hidden. `transaction_naming_html` is a display-only area. `naming_series_details` is a long text; it is hidden, computed and not stored. `over_order_allowance` is a decimal number.

**Evidence** [buying_settings.json L320–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L320-L342) `<module>`; [buying_settings.py L11–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L11-L50) `<module>`

---

<a id="e-buy-112"></a>

### E-BUY-112 · Buying Settings document behaviour and naming

`data-model` · trigger `called-by:frappe.new_doc` · applies to Buying Settings · confidence high

Buying Settings is a single settings record. Changes are tracked as versions.

**Evidence** [buying_settings.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L1-L8) `<module>`; [buying_settings.json L347–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L347-L404) `<module>`; [buying_settings.py L11–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L11-L50) `<module>`

---

<a id="e-buy-113"></a>

### E-BUY-113 · Buying Settings role permissions

`permission` · trigger `called-by:check_permission` · applies to Buying Settings · confidence high

The Buying Settings definition grants these rights. At document level, System Manager, Purchase Manager each have read, write, create, print, email, share; Accounts User, Accounts Manager, Stock Manager, Stock User, Purchase User each have read. Roles not listed get no rights from the definition.

**Evidence** [buying_settings.json L359–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L359-L398) `<module>`; [buying_settings.py L11–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L11-L50) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-114"></a>

### E-BUY-114 · Customer Number At Supplier fields from company to customer_number

`data-model` · trigger `called-by:frappe.new_doc` · applies to Customer Number At Supplier · confidence high

The Customer Number At Supplier definition declares these fields. `company` is a link to Company. `customer_number` is a short text.

**Evidence** [customer_number_at_supplier.json L13–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/customer_number_at_supplier/customer_number_at_supplier.json#L13-L25) `<module>`; [customer_number_at_supplier.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/customer_number_at_supplier/customer_number_at_supplier.py#L8-L22) `<module>`

---

<a id="e-buy-115"></a>

### E-BUY-115 · Customer Number At Supplier document behaviour and naming

`data-model` · trigger `called-by:frappe.new_doc` · applies to Customer Number At Supplier · confidence high

Customer Number At Supplier is a child table that exists only as rows of a parent document. The definition sets no naming rule of its own. Records may be renamed. It is editable directly in a grid.

**Evidence** [customer_number_at_supplier.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/customer_number_at_supplier/customer_number_at_supplier.json#L1-L8) `<module>`; [customer_number_at_supplier.json L26–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/customer_number_at_supplier/customer_number_at_supplier.json#L26-L41) `<module>`; [customer_number_at_supplier.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/customer_number_at_supplier/customer_number_at_supplier.py#L8-L22) `<module>`

---

<a id="e-buy-116"></a>

### E-BUY-116 · Purchase Order fields from naming_series to customer_contact_email

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

The Purchase Order definition declares these fields. `naming_series` is a selection among PUR-ORD-.YYYY.-; it is mandatory, settable only once, left out of copies. `supplier` is a link to Supplier; it is mandatory. `supplier_name` is a short text; it is read-only, filled from field `supplier_name` of the record linked in `supplier`. `company` is a link to Company; it is mandatory, prefilled with the last selected value. `transaction_date` is a date; it is mandatory, defaulted to Today. `schedule_date` is a date; it is editable after submission. `order_confirmation_no` is a short text; it is editable after submission; it is shown only when the document is submitted (`docstatus` is 1). `order_confirmation_date` is a date; it is editable after submission; it is shown only when `order_confirmation_no` has a value. `amended_from` is a link to Purchase Order; it is read-only, left out of copies, not restricted by user permissions. The section holding `customer`, `customer_name`, `customer_contact_person`, `customer_contact_display`, `customer_contact_mobile`, `customer_contact_email` is shown only when `customer` has a value. `customer` is a link to Customer; it is read-only. `customer_name` is a short text; it is read-only. `customer_contact_person` is a link to Contact. `customer_contact_display` is a long text. `customer_contact_mobile` is a long text; it is hidden. `customer_contact_email` is a code text; it is hidden.

**Evidence** [purchase_order.json L176–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L176-L325) `<module>`; [purchase_order.json L325–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L325-L326) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---

<a id="e-buy-117"></a>

### E-BUY-117 · Purchase Order fields from supplier_address to shipping_address_display

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

The Purchase Order definition declares these fields. `supplier_address` is a link to Address. `contact_person` is a link to Contact. `address_display` is a formatted text; it is read-only. `contact_display` is a long text; it is read-only. `contact_mobile` is a long text; it is read-only. `contact_email` is a long text; it is read-only. `shipping_address` is a link to Address. `shipping_address_display` is a formatted text; it is read-only.

**Evidence** [purchase_order.json L332–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L332-L390) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---

<a id="e-buy-118"></a>

### E-BUY-118 · Purchase Order fields from currency to supplied_items

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

The Purchase Order definition declares these fields. `currency` is a link to Currency; it is mandatory; it becomes read-only when `inter_company_order_reference` has a value. `conversion_rate` is a decimal number; it is mandatory, kept to 9 decimal places. `buying_price_list` is a link to Price List. `price_list_currency` is a link to Currency; it is read-only. `plc_conversion_rate` is a decimal number; it is kept to 9 decimal places. `ignore_pricing_rule` is a yes/no flag; it is defaulted to off, at permission level 1. `set_warehouse` is a link to Warehouse. `is_subcontracted` is a yes/no flag; it is defaulted to off. `supplier_warehouse` is a link to Warehouse; it is not restricted by user permissions; it is shown only when `is_subcontracted` is on. `scan_barcode` is a short text in Barcode format. `items` is a child table of Purchase Order Item rows; it is mandatory. `pricing_rules` is a child table of Pricing Rule Detail rows; it is read-only. `supplied_items` is a child table of Purchase Order Item Supplied rows; it is read-only, left out of copies.

**Evidence** [purchase_order.json L399–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L399-L528) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---

<a id="e-buy-119"></a>

### E-BUY-119 · Purchase Order fields from total_qty to total_taxes_and_charges

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

The Purchase Order definition declares these fields. `total_qty` is a decimal number; it is read-only. `base_total` is a money amount in the currency named by `default_currency`; it is read-only. `base_net_total` is a money amount in the currency named by `default_currency`; it is read-only, left out of copies. `total` is a money amount in the document currency; it is read-only. `net_total` is a money amount in the document currency; it is read-only. `total_net_weight` is a decimal number; it is read-only; it is shown only when `total_net_weight` is non-zero. `taxes_and_charges` is a link to Purchase Taxes and Charges Template. `shipping_rule` is a link to Shipping Rule. `taxes` is a child table of Purchase Taxes and Charges rows. `other_charges_calculation` is a formatted text; it is read-only, left out of copies. `base_taxes_and_charges_added` is a money amount in the currency named by `default_currency`; it is read-only; it is shown only when `base_taxes_and_charges_added` is non-zero. `base_taxes_and_charges_deducted` is a money amount in the currency named by `default_currency`; it is read-only; it is shown only when `base_taxes_and_charges_deducted` is non-zero. `base_total_taxes_and_charges` is a money amount in the currency named by `default_currency`; it is read-only, left out of copies; it is shown only when `base_total_taxes_and_charges` is non-zero. `taxes_and_charges_added` is a money amount in the document currency; it is read-only; it is shown only when `taxes_and_charges_added` is non-zero. `taxes_and_charges_deducted` is a money amount in the document currency; it is read-only; it is shown only when `taxes_and_charges_deducted` is non-zero. `total_taxes_and_charges` is a money amount in the document currency; it is read-only.

**Evidence** [purchase_order.json L533–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L533-L682) `<module>`; [purchase_order.json L683–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L683-L716) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---

<a id="e-buy-120"></a>

### E-BUY-120 · Purchase Order fields from apply_discount_on to payment_schedule

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

The Purchase Order definition declares these fields. `apply_discount_on` is a selection among Grand Total, Net Total, or blank; it is defaulted to Grand Total. `base_discount_amount` is a money amount in the currency named by `default_currency`; it is read-only. `additional_discount_percentage` is a decimal number. `discount_amount` is a money amount in the document currency. `base_grand_total` is a money amount in the currency named by `default_currency`; it is read-only, left out of copies. `base_rounding_adjustment` is a money amount in the currency named by `default_currency`; it is read-only, left out of copies; it is shown only when `disable_rounded_total` is off. `base_in_words` is a short text; it is read-only, limited to 240 characters. `base_rounded_total` is a money amount in the currency named by `default_currency`; it is read-only. `grand_total` is a money amount in the document currency; it is read-only. `rounding_adjustment` is a money amount in the document currency; it is read-only, left out of copies; it is shown only when `disable_rounded_total` is off. `rounded_total` is a money amount in the document currency; it is read-only. `disable_rounded_total` is a yes/no flag; it is defaulted to off. `in_words` is a short text; it is read-only, limited to 240 characters. `advance_paid` is a money amount in the currency named by `party_account_currency`; it is read-only, left out of copies. `payment_terms_template` is a link to Payment Terms Template. `payment_schedule` is a child table of Payment Schedule rows; it is left out of copies.

**Evidence** [purchase_order.json L723–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L723-L872) `<module>`; [purchase_order.json L873–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L873-L877) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---

<a id="e-buy-121"></a>

### E-BUY-121 · Purchase Order fields from tc_name to per_billed

`data-model` · trigger `called-by:frappe.new_doc` · applies to Purchase Order · confidence high

The Purchase Order definition declares these fields. `tc_name` is a link to Terms and Conditions. `terms` is a formatted text. `status` is a selection among Draft, On Hold, To Pay, To Receive and Bill, To Bill, To Receive, Completed, Cancelled, Closed, Delivered, or blank; it is mandatory, read-only, defaulted to Draft, left out of copies. `ref_sq` is a link to Supplier Quotation; it is read-only, left out of copies. `party_account_currency` is a link to Currency; it is read-only, hidden, left out of copies. `inter_company_order_reference` is a link to Sales Order; it is read-only, left out of copies. `remarks` is a long text; it is left out of copies. `per_received` is a percentage; it is read-only, left out of copies; it is shown only when the record has already been saved. `per_billed` is a percentage; it is read-only, left out of copies; it is shown only when the record has already been saved.

**Evidence** [purchase_order.json L886–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.json#L886-L977) `<module>`; [purchase_order.py L41–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L41-L177) `<module>`

---
