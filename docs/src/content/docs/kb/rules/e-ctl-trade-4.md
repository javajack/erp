---
title: "E-CTL-TRADE: rules 362 to 485"
description: "Rule catalogue for Buying, selling, returns and status tracking controllers, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Buying, selling, returns and status tracking controllers](/kb/trade/e-ctl-trade/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-trade-362"></a>

### E-CTL-TRADE-362 · Recurring setup

`defaulting` · trigger `client` · applies to all transactions · confidence high

Recurring mode requires a saved document. Clearing the flag sets no new defaults. When enabled, default an absent `recurring_id` to the document name. Every time the handler runs with the flag set it overwrites `notification_email_address` with the nonempty values of owner email and `contact_email` joined by comma and space, resolving Administrator to its user email, and sets `repeat_on_day_of_month` to the day of `posting_date`.

**Conditions**

- Recurring mode requires a saved document. Clearing the flag sets no new defaults.

**Refused when**

- When enabled before saving, warn to save first, reset the flag to zero and stop.

**Edge cases**

- The day is always derived from `posting_date`, with no fallback for a form that dates itself by another field.
- A manually edited recipient list is replaced when the handler runs again.

**Evidence** [transaction.js L2906–2936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2906-L2936) `<module>`

---

<a id="e-ctl-trade-363"></a>

### E-CTL-TRADE-363 · Recurring end date

`calculation` · trigger `client` · applies to all transactions · confidence high

A `from_date` and recognized `recurring_type` exist. Use 1 month for Monthly, 3 for Quarterly, 6 for Half-yearly or 12 for Yearly. Set `to_date` to one day before the resulting date. Unknown types leave it unchanged.

**Conditions**

- A `from_date` and recognized `recurring_type` exist.

**Formula**

End equals start plus interval months minus one day.

**Evidence** [transaction.js L2938–2950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2938-L2950) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-364"></a>

### E-CTL-TRADE-364 · Company-currency profit preview

`calculation` · trigger `client` · applies to Sales Order, Quotation · confidence high

Only sales orders and quotations update browser profit. Convert rate into company currency then into stock units. Both missing or zero conversion inputs default to one. Subtract valuation and multiply by stock units, rounding at `gross_profit` precision. The exchange fallback precedes numeric conversion, while the unit factor defaults after numeric conversion. Unlike [E-CTL-TRADE-205](/kb/rules/e-ctl-trade-2/#e-ctl-trade-205) this calculation includes currency conversion and uses profit field precision.

**Conditions**

- Only sales orders and quotations update browser profit.

**Formula**

`gross_profit` equals round((rate × `conversion_rate` / `conversion_factor` minus `valuation_rate`) × `stock_qty`, `gross_profit` precision).

**Evidence** [transaction.js L2952–2963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2952-L2963) `<module>`

---

<a id="e-ctl-trade-365"></a>

### E-CTL-TRADE-365 · Load advances

`integration` · trigger `client` · applies to all transactions · confidence high

The form-level `is_return` property is false or absent. Call `set_advances` on the document. Refresh advances and mark the form dirty on callback. The guard reads the form directly.

**Conditions**

- The form-level `is_return` property is false or absent.

**Evidence** [transaction.js L2974–2986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2974-L2986) `<module>`

---

<a id="e-ctl-trade-366"></a>

### E-CTL-TRADE-366 · Payment document and discount date

`integration` · trigger `client` · applies to all transactions · confidence high

A sales or purchase order or invoice with any discounted schedule row requires a reference date unless journal entry mode is active. Prompt for a mandatory `reference_date` in that case. Otherwise map with type and name alone. Use the payment entry service by default or journal mapping for invoices and a separate order mapper for other journal requests. Synchronize successful results and open the first document.

**Conditions**

- A sales or purchase order or invoice with any discounted schedule row requires a reference date unless journal entry mode is active.

**Settings**

- The onload flag `make_payment_via_journal_entry` chooses the journal path.

**Evidence** [transaction.js L2988–3044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2988-L3044) `<module>`; [transaction.js L3231–3244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3231-L3244) `<module>`

---

<a id="e-ctl-trade-367"></a>

### E-CTL-TRADE-367 · Bulk inspection selection

`automation` · trigger `client` · applies to Quality Inspection · confidence high

Request inspection candidates using document type, status and items. Retain only those passing the row inspection check. Present eligible rows with fixed item and quantity, required `sample_size` from `sample_quantity`, description, serial, batch and child reference. Disallow new rows. Send only checked rows with company, voucher and direction. Open a single inspection directly or the filtered list for multiple results. Hide the dialog after response.

**Conditions**

- Request inspection candidates using document type, status and items. Retain only those passing the row inspection check.

**Refused when**

- When no candidates return, explain that the appropriate purchase or delivery inspection flag must be enabled.
- If none survive filtering, report that inspections are already linked and skip the dialog.

**Edge cases**

- The submit action has no explicit empty-selection guard.

**Evidence** [transaction.js L3046–3154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3046-L3154) `<module>`; [transaction.js L3156–3210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3156-L3210) `<module>`

---

<a id="e-ctl-trade-368"></a>

### E-CTL-TRADE-368 · Batch picker constraints

`validation` · trigger `client` · applies to all transactions · confidence high

An item code must exist. Receipts and stock-updating purchase invoices restrict only by item. For other documents query by item, posting date or today and optional warehouse. Mark returns and set inward direction specifically for returning sales invoices or deliveries. On the inward path append an additional page of enabled batches for the item without expiry, balance or warehouse checks. Existing result names are excluded by replacing any text filter with the exclusion. Without existing names the optional name substring remains. Use the same offset and page size of 300.

**Conditions**

- An item code must exist. Receipts and stock-updating purchase invoices restrict only by item.

**Refused when**

- Stop batch lookup when the item is missing and request an item code.

**Evidence** [transaction.js L3246–3281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3246-L3281) `<module>`; [queries.py L548–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L548-L573) `get_batch_no`; [queries.py L576–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L576-L592) `get_empty_batches`

---

<a id="e-ctl-trade-369"></a>

### E-CTL-TRADE-369 · Tax template lookup

`defaulting` · trigger `client` · applies to all transactions · confidence high

Without an item filter by company if supplied, otherwise apply no filter. For coded rows query enabled templates by code, group and `base_net_rate` with `valid_from` no later than transaction date or fallback bill then posting date. Include category and company when populated. Require item read access. Combine item taxes with all groups starting at the supplied group. Without tax rows offer accessible enabled company templates matching text in name, title or configured search fields. Otherwise apply the effective date and range ranking of [E-CTL-TRADE-472](/kb/rules/e-ctl-trade-4/#e-ctl-trade-472) to the combined rows and select distinct category-matching template names containing the search text case-insensitively, subject to list permissions. Neither list passes the supplied page limits.

**Conditions**

- Without an item filter by company if supplied, otherwise apply no filter.

**Refused when**

- Reject a nonstring code or a supplied group other than a string or null as invalid.
- Deny lookup without item read access.

**Porting notes**

- The server appends each item group's tax rows to the list object taken from the cached item record. When the item has its own tax rows this mutates the cached list, so later readers of the same cached record could see group rows as item rows. Build a new list instead.

**Evidence** [transaction.js L3283–3303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3283-L3303) `<module>`; [queries.py L1112–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L1112-L1170) `get_tax_template`

---

<a id="e-ctl-trade-370"></a>

### E-CTL-TRADE-370 · Build scheduled payments

`defaulting` · trigger `client` · applies to all transactions · confidence high

A selected terms template requires a non-return outside Delivery Note. Request the schedule with posting or transaction date, bill date and rounded or fallback grand totals in each currency. Replace on successful populated response and refresh currency columns. When a party update leaves no template clear a nonempty old schedule. Otherwise leave it.

**Conditions**

- A selected terms template requires a non-return outside Delivery Note.

**Evidence** [transaction.js L3305–3337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3305-L3337) `<module>`

---

<a id="e-ctl-trade-371"></a>

### E-CTL-TRADE-371 · Refresh a payment term

`defaulting` · trigger `client` · applies to all transactions · confidence high

On term edits clear `due_date_based_on`, `credit_days`, `credit_months`, `discount_validity` and `discount_validity_based_on` even when removing the term. If selected retrieve details with bill date, posting or transaction date, and both rounded or fallback grand totals. Merge all successful returned fields and refresh currency columns and schedule. Without a selection refresh the cleared row only.

**Conditions**

- On term edits clear `due_date_based_on`, `credit_days`, `credit_months`, `discount_validity` and `discount_validity_based_on` even when removing the term.

**Evidence** [transaction.js L3339–3378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3339-L3378) `<module>`

---

<a id="e-ctl-trade-372"></a>

### E-CTL-TRADE-372 · Blanket selection

`validation` · trigger `client` · applies to all transactions · confidence high

Turning off `against_blanket_order` clears the link and rate. A selected blanket on a sales or purchase order triggers verification. Request details by type, item, customer, supplier, company, currency, date and blanket. On a populated response set `blanket_order_rate` before triggering `price_list_rate`. After pricing authorization require an item, company, selected submitted blanket, matching Selling customer for sales or Purchasing supplier for purchases, matching currency when supplied and inclusive validity when dated. Require ordered units strictly below agreed units times one plus the applicable allowance percentage divided by 100. Take one result ordered by end date then name.

**Conditions**

- Turning off `against_blanket_order` clears the link and rate. A selected blanket on a sales or purchase order triggers verification.

**Settings**

- Sales Order uses `blanket_order_allowance` in Selling Settings and Purchase Order uses Buying Settings.

**Refused when**

- When no details return reject the blanket as incompatible with the selected party and item.

**Evidence** [transaction.js L3380–3425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3380-L3425) `<module>`; [get_item_details.py L2212–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2212-L2214) `get_blanket_order_details`; [get_item_details.py L2218–2266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2218-L2266) `_get_blanket_order_details`

---

<a id="e-ctl-trade-373"></a>

### E-CTL-TRADE-373 · Bulk warehouse assignment

`defaulting` · trigger `client` · applies to all transactions · confidence high

A populated warehouse and nonempty destination table are required. Overwrite every supplied row's `reserve_warehouse` for a reservation default. Apply ordinary and target defaults to items and packed rows and `from_warehouse` only to items. Clearing a default leaves existing selections.

**Conditions**

- A populated warehouse and nonempty destination table are required.

**Evidence** [transaction.js L3427–3460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3427-L3460) `<module>`

---

<a id="e-ctl-trade-374"></a>

### E-CTL-TRADE-374 · Base coupon change reset

`state` · trigger `client` · applies to transactions without their own coupon handler · confidence medium

The base transaction controller has a coupon handler that runs when the current or the last remembered coupon is populated. It saves `ignore_pricing_rule`, temporarily sets it, triggers rule removal, restores the saved value, triggers rule application and remembers the current coupon. The selling controller defines its own coupon handler, which replaces this one and only zeros the document discounts ([E-CTL-TRADE-289](/kb/rules/e-ctl-trade-3/#e-ctl-trade-289)). The coupon fields found in the sales definitions belong to forms that use the selling controller, so this reset is not reached there.

**Conditions**

- A controller that does not define its own coupon handler.
- The current coupon or the previously remembered coupon is populated.

**Edge cases**

- With neither a current nor a remembered coupon nothing happens.

**Open questions**

- No form was found on which this base handler is reached; a customisation could add one.

**Evidence** [transaction.js L3462–3474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3462-L3474) `<module>`; [sales_common.js L604–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L604-L607) `<module>`

---

<a id="e-ctl-trade-375"></a>

### E-CTL-TRADE-375 · Dimension changes

`automation` · trigger `client` · applies to all transactions · confidence high

The user dimension service returns dimension fields. Install an item-copy handler for each field. Preserve and call its earlier handler after copying only for fields outside custom metadata. A cost center event also delegates to the common copy helper. Copy a truthy value directly only to items where the target field is false, then refresh the table even if nothing changed.

**Conditions**

- The user dimension service returns dimension fields.

**Evidence** [transaction.js L1483–1485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1483-L1485) `<module>`; [transaction.js L3476–3496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3476-L3496) `<module>`; [utils.js L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L298-L307) `<module>`

---

<a id="e-ctl-trade-376"></a>

### E-CTL-TRADE-376 · Preserve exact bundle quantity

`calculation` · trigger `client` · applies to all transactions · confidence high

Use `stock_qty` or `transfer_qty` metadata in that order. Without either, use unit factor one and quantity precision. Use the numeric `conversion_factor` or one for rows with a stock field. If absolute row quantity converted and rounded at stock precision equals the rounded requested stock quantity, keep that absolute row quantity. Otherwise divide stock units by factor and round at quantity precision. Negate nonzero magnitudes on returns except Stock Entry.

**Conditions**

- Use `stock_qty` or `transfer_qty` metadata in that order. Without either, use unit factor one and quantity precision.

**Formula**

Reconstructed units equal round(stock units / factor, quantity precision) unless the existing units already match.

**Evidence** [transaction.js L3500–3515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3500-L3515) `<module>`

---

<a id="e-ctl-trade-377"></a>

### E-CTL-TRADE-377 · Generic bundle selector

`defaulting` · trigger `client` · applies to all transactions · confidence high

Sales invoices and delivery notes use outward for sales and inward for returns. All other types use inward normally and outward for returns. For non-return Stock Entry write the selected location to `s_warehouse` for Material Transfer, Send to Subcontractor, Material Issue, Material Consumption for Manufacture and Material Transfer for Manufacture, otherwise `t_warehouse`. All other cases use warehouse. On selection assign bundle, quantity reconstructed from absolute `total_qty` and any returned location. Purchase returns seek existing row stock and sales returns seek incoming stock. Ordinary Stock Entry receipts seek incoming stock and other purposes use existing source stock. Other ordinary rows use their warehouse. An absent incoming location suggests an empty match and absent existing location a nonempty match, but neither local filter reaches the picker.

**Conditions**

- Sales invoices and delivery notes use outward for sales and inward for returns. All other types use inward normally and outward for returns.

**Edge cases**

- The computed existing-stock or receiving-stock location filter and supplied close and caller callbacks are not passed into the selector.

**Evidence** [transaction.js L3517–3584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3517-L3584) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-378"></a>

### E-CTL-TRADE-378 · Apply putaway

`automation` · trigger `client` · applies to all transactions · confidence high

Require company before testing whether items exist. Stop with an empty table. Request synchronized allocation by document type, items, company and optional purpose defaulting null. On successful returned data replace items with new children, discard returned names, trigger quantity handling per row and refresh. Failure leaves existing items.

**Conditions**

- Require company before testing whether items exist. Stop with an empty table.

**Refused when**

- Refuse the action without company and request company selection.

**Evidence** [transaction.js L3586–3617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3586-L3617) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-379"></a>

### E-CTL-TRADE-379 · Unit-price notice

`state` · trigger `client` · applies to all transactions · confidence high

The document is saved and `has_unit_price_items` is true. Remove an earlier unit-price note's container if present and display a yellow reminder for this document type. Other forms get no new notice.

**Conditions**

- The document is saved and `has_unit_price_items` is true.

**Evidence** [transaction.js L3619–3635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3619-L3635) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-380"></a>

### E-CTL-TRADE-380 · Terms eligibility

`validation` · trigger `validate` · applies to all transactions · confidence high

A purchase or sale supplies a terms template. Without one there is no check. Load the cached template and check disabled status before the corresponding buying or selling flag.

**Conditions**

- A purchase or sale supplies a terms template. Without one there is no check.

**Refused when**

- Reject a disabled template and identify it.
- Reject an enabled template lacking the applicable buying or selling flag and identify the unsupported use.

**Evidence** [buying_controller.py L56–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L56-L57) `BuyingController.validate`; [selling_controller.py L60–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L60-L61) `SellingController.validate`; [terms_and_conditions.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L198) `validate_terms_and_conditions`

---

<a id="e-ctl-trade-381"></a>

### E-CTL-TRADE-381 · Allowed trade units

`validation` · trigger `validate` · applies to all transactions · confidence high

Stock Settings restricts units and a row has both code and unit. Allow the stock unit and positive item conversions. Include positive conversions inherited from the variant template only for the same stock unit. Apply own entries after inherited entries, in detail index order. This checks unit membership only.

**Conditions**

- Stock Settings restricts units and a row has both code and unit.

**Settings**

- Stock Settings.`allow_uom_with_conversion_rate_defined_in_item` activates the restriction.

**Refused when**

- Reject an unsupported unit and identify the row and item needing a conversion or settings change.

**Evidence** [buying_controller.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L66-L66) `BuyingController.validate`; [selling_controller.py L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L65-L65) `SellingController.validate`; [item.py L1842–1855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1842-L1855) `get_allowed_uoms`; [item.py L1858–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1858-L1875) `get_uom_conversions`; [item.py L1878–1903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1878-L1903) `validate_item_uoms`

---

<a id="e-ctl-trade-382"></a>

### E-CTL-TRADE-382 · Repeat period order

`validation` · trigger `validate` · applies to all transactions · confidence high

Both `from_date` and `to_date` exist. Compare calendar dates on both purchase and sales validation. Equal dates and incomplete date pairs pass.

**Conditions**

- Both `from_date` and `to_date` exist.

**Refused when**

- Refuse a start later than the end and identify the invalid recurrence period.

**Evidence** [buying_controller.py L75–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L75-L75) `BuyingController.validate`; [selling_controller.py L79–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L79-L79) `SellingController.validate`; [accounts_controller.py L767–769](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L767-L769) `AccountsController.validate_auto_repeat_subscription_dates`

---

<a id="e-ctl-trade-383"></a>

### E-CTL-TRADE-383 · Avoid duplicate receipt stock

`validation` · trigger `validate` · applies to Purchase Invoice · confidence high

A purchase invoice has `update_stock` enabled. Check every item for an existing `purchase_receipt`. With stock updates disabled this check is skipped.

**Conditions**

- A purchase invoice has `update_stock` enabled.

**Refused when**

- Block a receipt-linked row and request turning off invoice stock updates to avoid recording the receipt again.

**Evidence** [buying_controller.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L78-L79) `BuyingController.validate`; [purchase_invoice.py L960–969](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L960-L969) `PurchaseInvoice.validate_purchase_receipt_if_update_stock`

---

<a id="e-ctl-trade-384"></a>

### E-CTL-TRADE-384 · Rejection location constraints

`validation` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

For purchase receipts and stock-updating purchase invoices check each item after return cleanup. Fill missing `rejected_warehouse` from the header only for nonzero rejection. Compare any populated rejection warehouse with acceptance even for zero rejected quantity.

**Conditions**

- For purchase receipts and stock-updating purchase invoices check each item after return cleanup.

**Refused when**

- Without a rejection location at either level refuse nonzero rejection and identify the item.
- Reject identical accepted and rejection locations and identify the row.

**Evidence** [buying_controller.py L83–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L85) `BuyingController.validate`; [subcontracting_controller.py L538–553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L538-L553) `SubcontractingController.validate_rejected_warehouse`

---

<a id="e-ctl-trade-385"></a>

### E-CTL-TRADE-385 · Repeated purchase identities

`validation` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

Purchase invoices without stock updates check directly. Purchase receipts and invoices updating stock check after item validation. Ignore uncoded rows. Compare item code together with `purchase_receipt`, `purchase_order`, `material_request` and `supplier_quotation`. A difference in warehouse alone does not distinguish two rows.

**Conditions**

- Purchase invoices without stock updates check directly. Purchase receipts and invoices updating stock check after item validation. Ignore uncoded rows.

**Settings**

- Buying Settings.`allow_multiple_items` permits duplicates.

**Refused when**

- When repeats are disabled reject a repeated key and explain that the item occurs more than once.

**Evidence** [buying_controller.py L78–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L78-L87) `BuyingController.validate`; [utils.py L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L61) `validate_for_items`; [utils.py L64–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L64-L79) `validate_duplicate_items`

---

<a id="e-ctl-trade-386"></a>

### E-CTL-TRADE-386 · Receipt item checks

`validation` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

A receipt or stock-updating invoice runs item validation. Enforce a warehouse for stock items with nonzero quantity unless `delivered_by_supplier`. Refresh supported `projected_qty` from the item warehouse bin and reset supported `ordered_qty` to zero. Preserve `received_qty` for these child types. Load item attributes then validate location, life and enabled status in order.

**Conditions**

- A receipt or stock-updating invoice runs item validation. Enforce a warehouse for stock items with nonzero quantity unless `delivered_by_supplier`.

**Refused when**

- Reject a nonexistent item with its row number.
- Require a warehouse on an applicable stock row if absent.
- Reject an `end_of_life` date on or before today except the all-zero date sentinel and show the date.
- Reject a disabled item and identify it.

**Evidence** [buying_controller.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L87) `BuyingController.validate`; [utils.py L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L54-L61) `validate_for_items`; [utils.py L82–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L82-L102) `set_stock_levels`; [utils.py L105–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L105-L115) `validate_item_and_get_basic_data`; [utils.py L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L118-L124) `validate_stock_item_warehouse`; [item.py L1559–1569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1559-L1569) `validate_end_of_life`

---

<a id="e-ctl-trade-387"></a>

### E-CTL-TRADE-387 · Putaway capacity at validation

`validation` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

The purchase receipt or stock invoice has an enabled rule matching a positive rounded net inflow by item and warehouse. Sum preview movements at populated locations. Round at `stock_capacity` precision and ignore zero or outward totals. For each matching enabled rule subtract today's stock balance from capacity with a floor of zero then round at the same precision. Equality fits.

**Conditions**

- The purchase receipt or stock invoice has an enabled rule matching a positive rounded net inflow by item and warehouse.

**Refused when**

- Refuse net receipts above free space and report the over-receipt.

**Edge cases**

- The capacity lookup uses today even for a back-dated voucher.

**Formula**

Available space equals round(max(`stock_capacity` minus current balance, 0)).

**Evidence** [buying_controller.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L88) `BuyingController.validate`; [buying_controller.py L1663–1677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1663-L1677) `BuyingController.get_stock_movements`; [stock_controller.py L2399–2402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2399-L2402) `StockController.validate_putaway_capacity`; [putaway_rule.py L533–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L533-L551) `validate_putaway_capacity`; [putaway_rule.py L554–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L554-L565) `get_enabled_putaway_rules`; [putaway_rule.py L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/putaway_rule/putaway_rule.py#L122-L128) `_get_available_putaway_capacity`

---

<a id="e-ctl-trade-388"></a>

### E-CTL-TRADE-388 · Order exclusions and combined errors

`validation` · trigger `called-by:StockController.check_for_on_hold_or_closed_status` · applies to Sales Order, Purchase Order · confidence high

Outside returns include item rows with the specified order link unless the optional buying `exclude_if_field` is populated on that row. Read statuses of distinct referenced orders in bulk. Report each offending name once in item order. Missing orders do not match a blocked status here.

**Conditions**

- Outside returns include item rows with the specified order link unless the optional buying `exclude_if_field` is populated on that row.

**Refused when**

- If any included order is Closed or On Hold, reject with the names and respective states.

**Evidence** [buying_controller.py L1848–1854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1848-L1854) `BuyingController.check_purchase_order_on_hold_or_close`; [selling_controller.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L656-L659) `SellingController.check_sales_order_on_hold_or_close`; [stock_controller.py L2859–2894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2894) `StockController.check_for_on_hold_or_closed_status`

---

<a id="e-ctl-trade-389"></a>

### E-CTL-TRADE-389 · Last purchase price after submit or cancel

`calculation` · trigger `called-by:update_last_purchase_rate` · applies to Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

Skip returns, internal suppliers, free rows and disabled last-price updates. Exclude the current name from historical candidates. Find each item's latest submitted external nonfree item candidate per type, excluding returns on receipts and invoices. Sort descending by posting date, time and name, or transaction date and name on orders. Prefer order then receipt then invoice on equal dates across types. Use historical base net price per stock unit on cancellation or if history is strictly later than this posting or transaction date. Otherwise use the submitted row's base net price per stock unit. Without history on cancellation write zero. Update the item without changing modification time.

**Conditions**

- Skip returns, internal suppliers, free rows and disabled last-price updates. Exclude the current name from historical candidates.

**Steps**

1. Find each item's latest submitted external nonfree item candidate per type, excluding returns on receipts and invoices. Sort descending by posting date, time and name, or transaction date and name on orders. Prefer order then receipt then invoice on equal dates across types.
2. Use historical base net price per stock unit on cancellation or if history is strictly later than this posting or transaction date. Otherwise use the submitted row's base net price per stock unit. Without history on cancellation write zero. Update the item without changing modification time.

**Settings**

- Buying Settings.`disable_last_purchase_rate` suppresses updates.

**Refused when**

- For a coded submission requiring its own rate, stop without a factor and identify the row.

**Formula**

`last_purchase_rate` equals the selected `base_net_rate` divided by its `conversion_factor`.

**Evidence** [buying_controller.py L1882–1890](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1882-L1890) `BuyingController.on_submit`; [buying_controller.py L1892–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1892-L1905) `BuyingController.on_cancel`; [utils.py L15–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L15-L51) `update_last_purchase_rate`; [item.py L1589–1612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1589-L1612) `get_last_purchase_details`; [item.py L1629–1666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1629-L1666) `get_purchase_voucher_details`

---

<a id="e-ctl-trade-390"></a>

### E-CTL-TRADE-390 · Match original valuation charges

`calculation` · trigger `called-by:BuyingController.set_missing_values` · applies to buying transactions · confidence high

A receipt or stock update is a linked return with Actual charges categorized Valuation or Valuation and Total, and every row has an original detail. Group eligible original charges by account and description. Consume the first unused matching charge for each current row, leaving unmatched charges alone. Convert its returned company-currency share to a negative transaction amount.

**Conditions**

- A receipt or stock update is a linked return with Actual charges categorized Valuation or Valuation and Total, and every row has an original detail.

**Formula**

`tax_amount` equals negative round(`base_share` / `conversion_rate`, `tax_amount` precision).

**Evidence** [buying_controller.py L596–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L596-L599) `BuyingController.set_missing_values`; [return_charges.py L16–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L16-L33) `ReturnChargesService.set_returned_valuation_charges`; [return_charges.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L35-L37) `ReturnChargesService.is_traced_to_original`; [return_charges.py L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L83-L88) `get_actual_valuation_charges`

---

<a id="e-ctl-trade-391"></a>

### E-CTL-TRADE-391 · Partial return share of freight

`calculation` · trigger `called-by:BuyingController.set_missing_values` · applies to buying transactions · confidence high

A matched original charge is being apportioned. Restrict coded originals to stock and assets only when `allocate_full_amount_to_stock_items` is set. Group negative rounded conversions of accepted and rejected quantities by original detail. A flagged rejected-warehouse return contributes only its main quantity to rejection. Spread original `base_tax_amount` by [E-CTL-TRADE-046](/kb/rules/e-ctl-trade-1/#e-ctl-trade-046). For originals with acceptance use valued stock units and returned acceptance plus returned rejection only if billed. For zero acceptance use rejected units and returned rejection alone. Skip zero denominators.

**Conditions**

- A matched original charge is being apportioned. Restrict coded originals to stock and assets only when `allocate_full_amount_to_stock_items` is set.

**Steps**

1. Group negative rounded conversions of accepted and rejected quantities by original detail. A flagged rejected-warehouse return contributes only its main quantity to rejection.
2. Spread original `base_tax_amount` by [E-CTL-TRADE-046](/kb/rules/e-ctl-trade-1/#e-ctl-trade-046). For originals with acceptance use valued stock units and returned acceptance plus returned rejection only if billed. For zero acceptance use rejected units and returned rejection alone. Skip zero denominators.

**Formula**

base share equals the sum of each original charge allocation × returned units / carried units.

**Evidence** [buying_controller.py L596–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L596-L599) `BuyingController.set_missing_values`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `get_stock_qty`; [return_charges.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L39-L52) `ReturnChargesService.get_returned_qty_by_original_row`; [return_charges.py L55–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/services/return_charges.py#L55-L80) `ReturnChargesService.get_returned_base_share`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-ctl-trade-392"></a>

### E-CTL-TRADE-392 · Supplied material cost

`calculation` · trigger `called-by:BuyingController.update_valuation_rate` · applies to buying transactions · confidence high

For old subcontracting sum supplied rows whose `reference_name` matches the finished row. Reprice only stock raw materials with `reset_outgoing_rate` enabled. Request the supplier warehouse valuation using negative consumption, posting date and time, supplied detail and tracking. Replace the existing rate only with a positive result. Round each row's extended cost at its amount precision before addition. Write each rounded cost to the supplied row’s `amount` even when retaining its prior rate, then write the sum to the finished row.

**Conditions**

- For old subcontracting sum supplied rows whose `reference_name` matches the finished row. Reprice only stock raw materials with `reset_outgoing_rate` enabled.

**Refused when**

- For a stock raw material that is repriced, the incoming rate lookup refuses when no rate can be found, because it keeps the default of raising an error.

**Edge cases**

- A supplied row of a non-stock item keeps its stored rate.

**Formula**

`rm_supp_cost` equals sum of round(`consumed_qty` × rate, amount precision).

**Evidence** [buying_controller.py L971–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L971-L978) `BuyingController.update_valuation_rate`; [subcontracting_controller.py L1822–1851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1851) `SubcontractingController.get_supplied_items_cost`; [utils.py L415–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L415) `_get_incoming_rate`

---

<a id="e-ctl-trade-393"></a>

### E-CTL-TRADE-393 · Supplier material issue

`posting` · trigger `called-by:BuyingController.update_stock_ledger` · applies to buying transactions · confidence high

The legacy subcontract flow is active and supplied rows exist. Append a movement per raw material at `supplier_warehouse`. Link to the referenced finished row and use its project or header project. Set incoming rate to material rate on returns and zero otherwise. Recalculate only on returns.

**Conditions**

- The legacy subcontract flow is active and supplied rows exist.

**Formula**

`actual_qty` equals negative `consumed_qty` rounded at `consumed_qty` precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| stock | Production consumption | Supplier warehouse | Negative rounded consumed stock units with material rate on return. | Cancellation reverses the prepared sign. |

**Evidence** [buying_controller.py L1813–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1813-L1820) `BuyingController.update_stock_ledger`; [subcontracting_controller.py L1758–1777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1758-L1777) `SubcontractingController.make_sl_entries_for_supplier_warehouse`; [stock_ledger.py L279–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L306) `make_sl_entries`

---

<a id="e-ctl-trade-394"></a>

### E-CTL-TRADE-394 · Expense pair placement

`integration` · trigger `called-by:make_gl_entries` · applies to Purchase Receipt, Purchase Invoice · confidence high

For generated GL maps on submission the optional expense pair requires the conditions of [E-CTL-TRADE-034](/kb/rules/e-ctl-trade-1/#e-ctl-trade-034). A receipt needs perpetual inventory with stock or packed rows, provisional non-stock accounting or fixed assets for stock-controller posting. On the receipt add the pair after item and tax lines before regional updates and map processing. On the invoice add it after payment, write-off, rounding and transaction-currency preparation. The invoice passes its populated map for posting without merging and disables outstanding updates for paid invoices or a write-off account.

**Conditions**

- For generated GL maps on submission the optional expense pair requires the conditions of [E-CTL-TRADE-034](/kb/rules/e-ctl-trade-1/#e-ctl-trade-034). A receipt needs perpetual inventory with stock or packed rows, provisional non-stock accounting or fixed assets for stock-controller posting.

**Settings**

- Company.`enable_provisional_accounting_for_non_stock_items` permits receipt posting alongside the inventory and asset routes.

**Evidence** [buying_controller.py L828–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L828-L855) `BuyingController.set_gl_entry_for_purchase_expense`; [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `PurchaseReceipt.get_gl_entries`; [purchase_invoice.py L1126–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1126-L1131) `PurchaseInvoice.get_gl_entries`; [stock_controller.py L376–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L403) `StockController.make_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`

---

<a id="e-ctl-trade-395"></a>

### E-CTL-TRADE-395 · Expense currency amounts

`calculation` · trigger `called-by:BuyingController.set_gl_entry_for_purchase_expense` · applies to Purchase Receipt, Purchase Invoice · confidence high

For each purchase expense and contra entry, apply document dimensions with populated item overrides, skipping lists and dictionaries, then merge explicit entry fields last. Resolve cached account currency afresh, defaulting to its company’s default currency. Both purchase types bypass account currency validation but still require conversion for a foreign account. For each nonzero base side lacking an account amount, copy company currency amounts or divide foreign amounts by the transaction exchange rate or document rate and round to two places under [E-CTL-TRADE-407](/kb/rules/e-ctl-trade-4/#e-ctl-trade-407). For receipts alone store document currency or company currency and the explicit exchange rate or document rate, defaulting an absent rate field to one. Compare account currency to the raw document currency, copying account amounts on equality or dividing each base side by the document rate (absent field defaults to one) without explicit rounding otherwise.

**Conditions**

- Each expense or contra line has a nonzero company amount and no populated account amount. Use the account's currency and the transaction exchange rate or document `conversion_rate`.

**Refused when**

- When a foreign account lacks conversion, reject the account and identify its currency.

**Edge cases**

- Purchase Invoice expense entries are added after the invoice has stamped transaction currency fields on the earlier entries, so this pair does not get them.

**Formula**

Foreign account amount equals base amount divided by the effective conversion rate and rounded to 2 places.

**Evidence** [buying_controller.py L855–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L855-L881) `BuyingController.set_gl_entry_for_purchase_expense`; [stock_controller.py L2491–2518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2491-L2518) `StockController.add_gl_entry`; [accounts_controller.py L1729–1780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1729-L1780) `AccountsController.get_gl_dict`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `AccountsController.get_value_in_transaction_currency`; [accounts_controller.py L4096–4117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4096-L4117) `set_balance_in_account_currency`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [purchase_invoice.py L1129–1130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1129-L1130) `PurchaseInvoice.get_gl_entries`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-396"></a>

### E-CTL-TRADE-396 · Reverse purchase expense entries

`posting` · trigger `on_cancel` · applies to Purchase Receipt, Purchase Invoice · confidence high

Cancellation requests voucher-wide reversal. Only active original GL rows qualify. Empty selections produce no reversal. Lock originals, request payment-ledger cancellation and apply period, freeze and closing checks. In ordinary mode mark originals cancelled and date opposite rows as before, also marked cancelled. With immutable accounting leave originals active and use active opposite rows dated today. Swap debit and credit across base, account and transaction currencies, creating reversals only for nonzero base or account amounts.

**Conditions**

- Cancellation requests voucher-wide reversal. Only active original GL rows qualify. Empty selections produce no reversal.

**Settings**

- Accounts Settings.`enable_immutable_ledger` selects active cancellation-day reversals.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credit side | Original debit side | Original recorded amounts in each currency. | The opposite entry offsets the purchase expense or contra entry. |

**Evidence** [buying_controller.py L855–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L855-L881) `BuyingController.set_gl_entry_for_purchase_expense`; [stock_controller.py L376–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L378) `StockController.make_gl_entries`; [purchase_invoice.py L1063–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1063-L1065) `PurchaseInvoice.make_gl_entries`; [general_ledger.py L728–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L776) `make_reverse_gl_entries`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

---

<a id="e-ctl-trade-397"></a>

### E-CTL-TRADE-397 · Stock locks before save

`state` · trigger `called-by:StockController.run_before_save_methods` · applies to all transactions · confidence high

Submit and cancel actions on stock controllers lock bins before inherited pre-save methods except POS Invoice and types with `update_stock` present and false. Build distinct item and location pairs across regular, packed, supplied and stock tables. Prefer raw material code, combine row warehouse, source, destination, rejected, target and from locations with all header warehouse defaults including supplier and transit endpoints. Look up existing bins using sorted pairs and lock by ascending bin name for update. No pairs or existing bins means no locks. MariaDB sets a statement wait timeout from configuration or 600.

**Conditions**

- Submit and cancel actions on stock controllers lock bins before inherited pre-save methods except POS Invoice and types with `update_stock` present and false.

**Steps**

1. Build distinct item and location pairs across regular, packed, supplied and stock tables. Prefer raw material code, combine row warehouse, source, destination, rejected, target and from locations with all header warehouse defaults including supplier and transit endpoints.
2. Look up existing bins using sorted pairs and lock by ascending bin name for update. No pairs or existing bins means no locks. MariaDB sets a statement wait timeout from configuration or 600.

**Settings**

- The MariaDB `bin_lock_wait_timeout` option replaces the default timeout.

**Evidence** [buying_controller.py L1679–1688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1679-L1688) `BuyingController.update_stock_ledger`; [selling_controller.py L862–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L869) `SellingController.update_stock_ledger`; [stock_controller.py L2404–2410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2404-L2410) `StockController.run_before_save_methods`; [stock_controller.py L115–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L115-L132) `<module>`; [utils.py L331–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L331-L356) `lock_bins`; [utils.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L23-L23) `<module>`; [stock_controller.py L2413–2417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2413-L2417) `StockController.has_stock_update`; [stock_controller.py L2419–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2419-L2430) `StockController.get_item_warehouses`

---

<a id="e-ctl-trade-398"></a>

### E-CTL-TRADE-398 · Stock valuation request priority

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

An incoming-rate lookup has item and company context. Construct a posting timestamp from date and time when missing. Standard Cost requests the dated item and company standard rate. Otherwise favor a serialized bundle, a batch bundle, direct nonblank serials without bundle, then a direct batch without bundle. Pass signed requested units as actual quantity. For a serialized item without individual valuation bypass both serial and batch methods. Suppress batch valuation under the pooling setting unless a selected batch has individual valuation. A bundle replaces the direct batch list for that test. Choose the item method first. With a company use its method next, otherwise use Stock Settings or FIFO. For Standard Cost take one submitted item and company record effective by posting date or today, newest effective date then creation first. A missing record yields null for fallback. Direct serial text uses [E-CTL-TRADE-016](/kb/rules/e-ctl-trade-1/#e-ctl-trade-016) parsing. For provider-specific selection, depletion and history see [E-CTL-TRADE-492](/kb/rules/e-ctl-trade-5/#e-ctl-trade-492) through [E-CTL-TRADE-498](/kb/rules/e-ctl-trade-5/#e-ctl-trade-498).

**Conditions**

- An incoming-rate lookup has item and company context. Construct a posting timestamp from date and time when missing.

**Steps**

1. Standard Cost requests the dated item and company standard rate. Otherwise favor a serialized bundle, a batch bundle, direct nonblank serials without bundle, then a direct batch without bundle. Pass signed requested units as actual quantity.
2. For a serialized item without individual valuation bypass both serial and batch methods. Suppress batch valuation under the pooling setting unless a selected batch has individual valuation. A bundle replaces the direct batch list for that test.

**Settings**

- Item.`use_serial_no_wise_valuation` governs individual serial handling.
- Stock Settings.`do_not_use_batchwise_valuation` permits pooling unless a Batch has `use_batchwise_valuation`.

**Edge cases**

- A rate returned by the serial or batch providers is returned at once, with no fallback to other prices and no missing-rate refusal, even when it is zero.
- When the item has no method and a company is given but the company has none either, no method is selected. The lookup then goes straight to the fallback of [E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400) unless a tracked provider applies.

**Formula**

A tracked lookup returns the chosen serial or batch provider's incoming unit rate directly.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L415–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L510) `_get_incoming_rate`; [utils.py L543–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L543-L554) `has_batchwise_valued_batch`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`; [utils.py L211–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L211-L214) `get_serial_nos_data`; [item_standard_cost.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item_standard_cost/item_standard_cost.py#L345-L365) `get_item_standard_rate`; [utils.py L524–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L524-L540) `_get_incoming_rate`

---

<a id="e-ctl-trade-399"></a>

### E-CTL-TRADE-399 · Queue rate on untracked stock

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

Read one active ledger entry through the posting timestamp, filtering supplied item and warehouse without serial filtering and ordering by newest timestamp then creation. Without date or timestamp use midnight at the start of 1900. Moving Average takes its valuation rate. For FIFO or LIFO use all bins of a nonempty queue for nonnegative or missing requests. For negative requests take the magnitude from the front or back respectively, part-consuming the final bin when needed and pricing any shortage at the last consumed rate. Zero residual bin or request quantities and selected total quantity and value only when their magnitudes are strictly below one ten-millionth. Only null results, including an unusable queue, start fallback.

**Conditions**

- The valuation request reached the prior-entry path. Read prior stock without a serial restriction.

**Steps**

1. Sales use packed quantity or the first truthy stock, actual or entered quantity. Keep the sign for returns and negate it otherwise.
2. For standalone purchase debit notes use signed quantity times conversion factor rounded at stock quantity precision before the lookup.

**Formula**

Sum selected quantity times rate and divide by selected total units, returning zero on zero total units. The strict noise threshold is 10 raised to minus 7.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L511–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L511-L540) `_get_incoming_rate`; [utils.py L610–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L610-L621) `_get_fifo_lifo_rate`; [selling_controller.py L757–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L757-L789) `SellingController.set_incoming_rate`; [buying_controller.py L501–517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L501-L517) `BuyingController.set_rate_for_standalone_debit_note`; [stock_ledger.py L2843–2847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2843-L2847) `get_previous_sle`; [stock_ledger.py L2850–2930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L2850-L2930) `get_stock_ledger_entries`; [valuation.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L33-L41) `BinWiseValuation.get_total_stock_and_value`; [valuation.py L102–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L102-L159) `FIFOValuation.remove_stock`; [valuation.py L212–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L212-L266) `LIFOValuation.remove_stock`; [valuation.py L274–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/valuation.py#L274-L281) `round_off_if_near_zero`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-400"></a>

### E-CTL-TRADE-400 · Missing valuation fallback

`calculation` · trigger `called-by:_get_incoming_rate` · applies to selling transactions, standalone purchase debit notes · confidence high

Standalone sales returns request refusal and disable master prices. Other sales and standalone stock debit notes allow prices and suppress refusal. On a null valuation, take one newest active nonnegative rate by item and warehouse, excluding the named voucher pair, ordered by descending posting timestamp then creation. If a timestamp is supplied include earlier entries and ties, restricting ties to earlier creation when supplied. Accept ledger zero immediately. With no row and prices enabled take the first nonzero Item valuation, standard rate or converted buying Item Price. Take one buying price by item and company currency without explicit ordering or validity filters and divide by the unit factor under [E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413). Unresolved values become zero unless refusal applies.

**Conditions**

- A null result reaches fallback. Standalone sales returns have no original document. Missing company defaults from the warehouse in the fallback helper.

**Refused when**

- If unresolved with refusal requested, zero disallowed and perpetual inventory enabled, require a cost. Suggest explicit zero authorization or incoming stock, and an item valuation when prices are enabled or entered incoming cost otherwise.

**Formula**

Buying fallback equals `price_list_rate` divided by the price unit `conversion_factor`.

**Evidence** [selling_controller.py L782–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L782-L800) `SellingController.set_incoming_rate`; [buying_controller.py L511–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L511-L525) `BuyingController.set_rate_for_standalone_debit_note`; [utils.py L524–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L524-L540) `_get_incoming_rate`; [stock_ledger.py L3041–3047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3041-L3047) `get_prior_ledger_condition`; [stock_ledger.py L3115–3190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3115-L3190) `get_valuation_rate`; [stock_ledger.py L3193–3206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3193-L3206) `get_buying_price_per_stock_uom`; [selling_controller.py L709–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L709-L721) `SellingController.set_incoming_rate`; [utils.py L415–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L425) `_get_incoming_rate`; [stock_ledger.py L3050–3068](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3050-L3068) `get_valuation_rate`; [buying_controller.py L501–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L501-L510) `BuyingController.set_rate_for_standalone_debit_note`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-ctl-trade-401"></a>

### E-CTL-TRADE-401 · Selection service sequence

`integration` · trigger `api:erpnext.controllers.selling_controller.SellingController.process_item_selection` · applies to selling transactions · confidence high

The requested parentfield must be a child table. Use the first row at `item_idx`. The inherited handler skips missing or uncoded rows. When `reset_item_details` is true clear unit weight, weight unit, transaction unit, factor, barcode and pricing rules. Only on that reset with a nonzero mapped discount, zero it and clear the header discount amount if no item retains a mapped amount. Fetch item details and assign only supported attributes. Outside Request for Quotation apply rate and discounts, template taxes, free item handling, internal party handling, conversion and totals. The selling extension requests profit for a selected row afterward.

**Conditions**

- The requested parentfield must be a child table. Use the first row at `item_idx`. The inherited handler skips missing or uncoded rows.

**Refused when**

- Reject an invalid parent field and identify the requested table and document type.

**Evidence** [selling_controller.py L1009–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1009-L1014) `SellingController.process_item_selection`; [transaction_base.py L485–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L485-L523) `TransactionBase.process_item_selection`; [transaction_base.py L524–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L524-L529) `TransactionBase.get_selected_item_row`; [transaction_base.py L531–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L531-L534) `TransactionBase.set_fetched_values`; [accounts_controller.py L3632–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3632-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3640–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3640-L3646) `AccountsController.drop_mapped_discount`

---

<a id="e-ctl-trade-402"></a>

### E-CTL-TRADE-402 · Pick update order

`state` · trigger `called-by:SellingController.update_pick_list_status` · applies to Pick List · confidence high

For each referenced pick list load its document. Refresh delivered bundle quantities, invoke status updating, then refresh the work order's picked quantity. Without an explicit status the pick list derives one and writes it only if truthy. Only a linked work order receives a request to update its required material picks.

**Conditions**

- For each referenced pick list load its document.

**Evidence** [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `SellingController.update_pick_list_status`; [pick_list.py L1218–1223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1218-L1223) `update_pick_list_status`; [pick_list.py L546–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L546-L551) `PickList.update_status`; [pick_list.py L637–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L637-L641) `PickList.update_picked_qty_in_work_order`

---

<a id="e-ctl-trade-403"></a>

### E-CTL-TRADE-403 · Pair packed deliveries

`state` · trigger `called-by:SellingController.update_stock_reservation_entries` · applies to selling transactions · confidence high

Match each packed delivery to its parent row name or index and the available order components for that item. Prefer an explicit order packed row link. Otherwise remove and use the first remaining order row with matching parent and component codes. Skip unmatched rows. Explicit links can identify the same order component from multiple locations. Use the current parent name if truthy and its index only otherwise. Returns resolve `return_against_packed_item` against the original document, ordinary deliveries resolve `sales_order_packed_item` against the order. Explicit matches use a separate name map and do not remove candidates from the fallback list.

**Conditions**

- Match each packed delivery to its parent row name or index and the available order components for that item.

**Evidence** [selling_controller.py L1234–1243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1234-L1243) `SellingController.update_stock_reservation_entries`; [packed_item.py L572–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L572-L590) `get_order_packed_item_pairs`; [packed_item.py L540–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L540-L544) `pop_order_packed_item`; [packed_item.py L476–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L476-L482) `get_order_packed_items`; [packed_item.py L491–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L491-L492) `get_packed_item_link_field`; [packed_item.py L495–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L495-L501) `get_order_row`

---

<a id="e-ctl-trade-404"></a>

### E-CTL-TRADE-404 · Pair returned component occurrences

`defaulting` · trigger `called-by:validate_returned_items` · applies to Delivery Note · confidence high

For a bundle return locate delivered component rows using `dn_detail` for a delivery or normalized document item reference otherwise. Group rows by `sales_order_packed_item` or their own name. For each component remove the first matching representative by parent and item code. Pair that component with every delivered location in its group or with a single absent row when unmatched. Fetch packed rows by matching parent type and distinct populated source detail names, joining the source detail by name and ordering by packed index. Group by detail and compute each ratio as packed quantity divided by source stock quantity, or zero for a zero denominator.

**Conditions**

- For a bundle return locate delivered component rows using `dn_detail` for a delivery or normalized document item reference otherwise.

**Evidence** [sales_and_purchase_return.py L354–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L354-L368) `validate_returned_bundle_components`; [packed_item.py L495–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L495-L501) `get_order_row`; [packed_item.py L540–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L540-L544) `pop_order_packed_item`; [packed_item.py L547–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L547-L569) `get_component_order_rows`; [packed_item.py L476–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L476-L482) `get_order_packed_items`; [packed_item.py L504–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L504-L537) `get_packed_items_of_order_rows`

---

<a id="e-ctl-trade-407"></a>

### E-CTL-TRADE-407 · Server numeric conversions and rounding

`calculation` · trigger `called-by:flt` · applies to all server trade calculations using flt · confidence high

Server `flt` removes commas from strings and converts missing or invalid input to zero. Without precision it performs no rounding. With precision, an explicit method precedes System Settings and then legacy banker’s rounding. Legacy rounding scales the signed value, rounds to eight places and rounds to nearest integer, breaking exact halves toward even at zero precision and toward positive infinity otherwise. Modern banker’s rounding scales the magnitude, rounds to twelve places and treats a distance from half strictly below epsilon as a tie when epsilon is below one half. Ties go to even, otherwise use nearest integer, then restore sign and scale.

**Conditions**

- Precision is supplied for rounding. Both modern methods return zero for zero input.

**Steps**

1. Commercial rounding adds one binary spacing in the direction away from zero before rounding at the requested precision.
2. For finite input whose spacing reaches a quarter rounding step, quantize the exact decimal value of the float with half ties away from zero instead.

**Settings**

- System Settings `rounding_method` selects the method when callers omit it.

**Refused when**

- An unknown rounding method stops the operation and identifies the unsupported setting.

**Formula**

Scale by 10 raised to precision and divide back afterward. Modern banker’s epsilon is the scaled magnitude times two raised to minus 52.

**Evidence** [buying_controller.py L510–530](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L510-L530) `BuyingController.set_rate_for_standalone_debit_note`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-ctl-trade-408"></a>

### E-CTL-TRADE-408 · Landed costs by purchase detail

`calculation` · trigger `validate (receipts and stock-updating invoices) and Landed Cost Voucher processing (E-CTL-TRADE-504)` · applies to Purchase Receipt, Purchase Invoice · confidence high

For receipts and stock-updating invoices group submitted Landed Cost Item records matching this document name by `purchase_receipt_item`. Write the sum of applicable charges to each matching row’s landed cost amount and zero for an absent group. If the row has no cost center and the group maximum cost center is populated, persist that center directly.

**Conditions**

- Purchase Receipts and Purchase Invoices with stock updating reach this step regardless of subcontracting flow.

**Formula**

The amount is the sum of `applicable_charges` by detail.

**Evidence** [buying_controller.py L83–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L83-L94) `BuyingController.validate`; [stock_controller.py L1604–1610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1604-L1610) `StockController.set_landed_cost_voucher_amount`; [stock_controller.py L1612–1625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1612-L1625) `StockController.get_landed_cost_by_receipt_row`; [landed_cost_voucher.py L514–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L514-L515) `LandedCostVoucher.update_landed_cost`

---

<a id="e-ctl-trade-409"></a>

### E-CTL-TRADE-409 · Transfer copy and batch selection

`defaulting` · trigger `called-by:StockController.make_package_for_transfer` · applies to buying transactions · confidence high

Copy the source as a noncancelled draft with the requested warehouse, direction (default inward) and company or original company. Clear the detail on a voucher type change and blank the voucher number for new or cancelling parents. Append included entries without default fields before excluding specified serials. For batch exclusions consume up to each absolute entry quantity from the remaining allowance for its batch, rounding the leftover entry at entry quantity precision and retaining only positive balances. For nonserialized bundles only, limit to a nonzero requested magnitude from the front or back and restore original order. Renumber from one.

**Conditions**

- A source bundle is supplied. Exclusions and inclusion apply only when provided.

**Formula**

Keep the lesser of absolute entry quantity and remaining request. After each take round the remaining request at entry quantity precision and stop at zero or below.

**Evidence** [buying_controller.py L267–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L267-L288) `BuyingController.make_accepted_package`; [buying_controller.py L381–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L381-L392) `BuyingController.set_rejected_package`; [stock_controller.py L1418–1447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1418-L1447) `StockController.make_package_for_transfer`; [stock_controller.py L3404–3443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3404-L3443) `make_bundle_for_material_transfer`; [stock_controller.py L3476–3490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3476-L3490) `remove_batch_qty`; [stock_controller.py L3493–3508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3493-L3508) `keep_entries_up_to_qty`

---

<a id="e-ctl-trade-410"></a>

### E-CTL-TRADE-410 · Transfer copy persistence

`state` · trigger `called-by:StockController.make_package_for_transfer` · applies to buying transactions · confidence high

After any requested nonserial total adjustment, set entry quantity and value difference to absolute values, negating both and setting the outward flag only for outward copies. Propagate warehouse, timestamp, voucher identity and detail, direction and item to each entry. Refresh rates and recalculate amounts. Bypass permissions and validation, save the copy as a draft when `do_not_submit` is set. Otherwise submit it and, unless the parent is cancelled, check for future stock entries. Return the new bundle name. For a nonzero requested total without serial tracking, set the last quantity before sign normalization to the absolute request less the sum of earlier magnitudes.

**Conditions**

- The controller copies a transfer bundle.

**Formula**

Entry value is signed quantity times incoming rate. Sum quantities and values and divide total value by total quantity for the average, using zero for zero quantity.

**Evidence** [buying_controller.py L267–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L267-L288) `BuyingController.make_accepted_package`; [stock_controller.py L1431–1447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1431-L1447) `StockController.make_package_for_transfer`; [stock_controller.py L3442–3473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3442-L3473) `make_bundle_for_material_transfer`; [serial_and_batch_bundle.py L1614–1626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1626) `SerialandBatchBundle.calculate_qty_and_amount`; [stock_controller.py L3639–3641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3639-L3641) `set_entries_total_qty`

---

<a id="e-ctl-trade-411"></a>

### E-CTL-TRADE-411 · Attach tracking to purchase rows

`state` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

Check the ordinary, current and rejected bundles of each item in order, pairing them with `qty`, `current_qty` and `rejected_qty`. Clear cancellation, correct voucher type, number and detail, and refresh a changed timestamp when date and time exist. On returns set the bundle’s `returned_against` from the populated original purchase detail. Propagate the other changes to all child entries by parent without updating modification time.

**Conditions**

- A Purchase Receipt or Purchase Invoice has a populated bundle link. Check ownership first when both previous voucher identifiers exist and differ as a pair.

**Refused when**

- If the other voucher is still draft, identify its link and require another bundle.

**Evidence** [buying_controller.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L96-L100) `BuyingController.validate`; [stock_controller.py L1401–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1401-L1416) `StockController.set_serial_and_batch_bundle`; [serial_and_batch_bundle.py L1120–1158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1120-L1158) `SerialandBatchBundle.set_serial_and_batch_values`; [serial_and_batch_bundle.py L1172–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1172-L1192) `SerialandBatchBundle.validate_not_linked_to_another_draft`

---

<a id="e-ctl-trade-412"></a>

### E-CTL-TRADE-412 · Bundle totals and row tolerance

`calculation` · trigger `validate` · applies to Purchase Receipt, Purchase Invoice · confidence high

Normalize entries to magnitudes, capping serialized quantities at one each and negating quantity and value for outward movement. Save the total, refresh rates for draft inward bundles and reset quantities for draft bundles of new returns. Use stock quantity even when zero for ordinary invoice items. For ordinary receipt items prefer nonzero stock quantity to entered quantity. Multiply rejection by the factor or one and use other quantities directly. Recompute and persist quantity, amount and average without changing modification time, then compare the magnitudes rounded separately at the selected row field precision.

**Conditions**

- A receipt or invoice item has a bundle link.

**Steps**

1. For a reset take the absolute request at total quantity precision. Traverse entries while positive, subtracting rounded magnitudes and rounding the remainder at entry quantity precision.
2. At the covering entry write the residual positive for inward and negative otherwise. Remove later entries and save ignoring links if any were removed.

**Refused when**

- A difference over 0.01 rejects the bundle and identifies both quantities, item and voucher.

**Porting notes**

- The quantity reset loops while a requested quantity remains, so a bundle whose entries are all zero or empty would not terminate.

**Formula**

Sum signed quantity and quantity times incoming rate. Average equals amount divided by total quantity or zero if there is no quantity.

**Evidence** [buying_controller.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L96-L100) `BuyingController.validate`; [stock_controller.py L1401–1416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1401-L1416) `StockController.set_serial_and_batch_bundle`; [serial_and_batch_bundle.py L1160–1170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1160-L1170) `SerialandBatchBundle.set_serial_and_batch_values`; [serial_and_batch_bundle.py L840–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L840-L852) `SerialandBatchBundle.calculate_total_qty`; [serial_and_batch_bundle.py L1403–1439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1403-L1439) `SerialandBatchBundle.reset_qty`; [serial_and_batch_bundle.py L1432–1440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1432-L1440) `SerialandBatchBundle.get_row_qty`; [serial_and_batch_bundle.py L1442–1461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1442-L1461) `SerialandBatchBundle.validate_quantity`; [serial_and_batch_bundle.py L1614–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1614-L1638) `SerialandBatchBundle.calculate_qty_and_amount`; [serial_and_batch_bundle.py L1586–1597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/serial_and_batch_bundle/serial_and_batch_bundle.py#L1586-L1597) `SerialandBatchBundle.get_qty_field`

---

<a id="e-ctl-trade-413"></a>

### E-CTL-TRADE-413 · Item and unit conversion lookup

`defaulting` · trigger `called-by:get_conversion_factor` · applies to buying transactions · confidence high

Use one when the code or cached item is absent or the unit equals the stock unit. Otherwise take one matching conversion detail for the item or its template with the same stock unit, ordering by `has_variants` ascending. Only when no detail exists, try a positive direct unit conversion, then a positive inverse, then a common source and finally a common target. For each common-unit search take one pair of positive factors of the same category ordered by both names. Unless strict stock validation fails, a false result becomes one.

**Conditions**

- The standalone debit calculation needs a factor or valuation repairs a zero factor. Only assignment of a missing unit requests strict checking here.

**Refused when**

- A missing or zero result in strict mode for a stock item requires a conversion for the given unit and item.

**Formula**

Round the reciprocal or ratio at UOM Conversion Factor value precision. Divide the shared source’s factor to stock by its factor to the requested unit, or the requested unit’s factor to the common target by the stock unit’s factor to that target.

**Evidence** [buying_controller.py L549–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L549-L567) `BuyingController.get_standalone_debit_note_conversion_factor`; [buying_controller.py L946–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L946-L950) `BuyingController.update_valuation_rate`; [get_item_details.py L1883–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1915) `get_conversion_factor`; [item.py L1772–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1839) `get_uom_conv_factor`

---

<a id="e-ctl-trade-414"></a>

### E-CTL-TRADE-414 · Price list exchange defaults

`defaulting` · trigger `called-by:AccountsController.set_price_list_currency` · applies to buying transactions · confidence high

When the document supports currency, use posting date if supported, else transaction date. For a selected supported buying or selling list reload its currency. Set the list rate to one for company currency, otherwise fetch the corresponding buying or selling exchange rate only if list and document currencies differ and the list rate is missing or a known prior list currency changed. For absent document currency copy the list currency and rate. For existing company currency force parity, otherwise fetch a missing conversion rate. When currencies match, copy document conversion back to the list rate.

**Conditions**

- Currency metadata exists. List lookup additionally needs a supported and selected list.

**Evidence** [buying_controller.py L501–506](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L501-L506) `BuyingController.set_rate_for_standalone_debit_note`; [buying_controller.py L569–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L569-L573) `BuyingController.set_missing_values`; [accounts_controller.py L1275–1320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1275-L1320) `AccountsController.set_price_list_currency`

---

<a id="e-ctl-trade-415"></a>

### E-CTL-TRADE-415 · Field precision for numeric writes

`calculation` · trigger `called-by:Document.precision` · applies to buying transactions · confidence high

Resolve each field on the main type or the specified child table and cache precision per document, table and field. For Currency, Float and Percent prefer a truthy explicit precision converted to integer. Otherwise Currency uses configured currency precision if non-null, then number format precision, with the currency format taking precedence when enabled and present. Other numeric fields in this group use integer float precision or three. Missing or unsupported fields yield no precision.

**Conditions**

- A server document resolves precision for a numeric field.

**Settings**

- The float default is `float_precision`. System Settings `use_number_format_from_currency` permits currency-specific formatting.

**Evidence** [buying_controller.py L941–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L941-L946) `BuyingController.update_valuation_rate`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`

---

<a id="e-ctl-trade-417"></a>

### E-CTL-TRADE-417 · Ordered balance in the bin

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Order · confidence high

For each selected item and warehouse total pending units on submitted Purchase Orders excluding Closed, Delivered and supplier deliveries (null delivery flag counts as off). Add pending submitted Subcontracting Orders excluding Closed and Completed. Both require ordered quantity above received. Apply database rounding to each converted difference before summing only for whole stock units. Write the combined ordered quantity to the bin.

**Conditions**

- The linked order passes [E-CTL-TRADE-078](/kb/rules/e-ctl-trade-1/#e-ctl-trade-078) and a qualifying pair exists.

**Formula**

Each pending quantity is ordered less received, multiplied by conversion factor. Use Bin `ordered_qty` precision for whole units and treat missing totals as zero.

**Evidence** [buying_controller.py L1878–1878](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1878-L1878) `BuyingController.update_ordered_and_reserved_qty`; [purchase_order.py L508–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L508-L521) `PurchaseOrder.update_ordered_qty`; [stock_balance.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L184-L192) `get_ordered_qty`; [stock_balance.py L195–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L195-L198) `get_whole_number_qty_precision`; [stock_balance.py L201–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L201-L227) `get_purchase_order_qty`; [stock_balance.py L230–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L230-L255) `get_subcontracting_order_qty`

---

<a id="e-ctl-trade-418"></a>

### E-CTL-TRADE-418 · Subcontracting reservations in the bin

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Order · confidence high

For each coded supplied material of a qualifying legacy order, select matching material and reserve warehouse across submitted legacy Purchase Orders below 100 percent received and outside Closed. Sum requirements less total supplied per order, treating nulls as zero and flooring each order’s difference at zero. Write their sum to the bin and recompute projected quantity, updating modification time on both writes.

**Conditions**

- The purchasing document and its linked order both use the old flow.

**Formula**

Projected quantity equals actual plus ordered, indented and planned amounts less ordinary, production, subcontract and production plan reservations.

**Evidence** [buying_controller.py L1878–1880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1878-L1880) `BuyingController.update_ordered_and_reserved_qty`; [purchase_order.py L771–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L771-L776) `PurchaseOrder.update_reserved_qty_for_subcontract`; [bin.py L164–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L164-L205) `Bin.update_reserved_qty_for_sub_contracting`; [bin.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L100-L110) `Bin.set_projected_qty`

---

<a id="e-ctl-trade-419"></a>

### E-CTL-TRADE-419 · Closed stock periods

`validation` · trigger `called-by:make_sl_entries` · applies to Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice · confidence high

Use the first entry’s company or its warehouse company. Find the latest submitted period closing end and the latest completed submitted stock closing through that date with any supported warehouse, item, group and warehouse type scopes empty. If no such period or closing exists skip freezing. For dated entries use the earliest posting date to lock the company if a submitted queued, running or completed closing reaches that date. Mark submitted completed closings ending then or later Outdated, locking selected rows and skipping locked ones.

**Conditions**

- There is a nonempty stock batch. Freezing precedes invalidation.

**Refused when**

- A posting on or before the selected closing end is refused until the related period closing is cancelled.

**Evidence** [buying_controller.py L1816–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1816-L1820) `BuyingController.update_stock_ledger`; [selling_controller.py L893–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L893-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L275–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L275-L277) `make_sl_entries`; [stock_ledger.py L128–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L128-L151) `validate_stock_frozen_by_closing_entry`; [stock_ledger.py L154–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L154-L172) `mark_stock_closing_outdated`; [stock_closing_entry.py L26–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L26-L35) `apply_unscoped_filters`; [stock_closing_entry.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L38-L45) `get_closing_entry_for_closed_period`; [stock_closing_entry.py L48–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L48-L63) `mark_closing_entries_outdated`; [stock_closing_entry.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L66-L75) `has_closing_entry_to_coordinate`; [stock_closing_entry.py L78–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L78-L79) `lock_company_for_closing`; [stock_closing_entry.py L82–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L82-L84) `_get_completed_closing_entry`; [stock_closing_entry.py L87–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_closing_entry/stock_closing_entry.py#L87-L103) `get_completed_closing_entry`

---

<a id="e-ctl-trade-420"></a>

### E-CTL-TRADE-420 · Standard cost boundary and repost interlock

`validation` · trigger `called-by:make_sl_entries` · applies to Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice · confidence high

For each dated item and company pair using Standard Cost, select one submitted Item Standard Cost by descending effective date. Use its effective date at midnight, replacing it with a linked revaluation’s posting timestamp when present. Skip absent boundaries and that revaluation itself. For cancellation ties compare a single active original creation by voucher type, number and detail to the revaluation creation if both exist. For a cancelling batch look up one submitted Repost Item Valuation for the first voucher type and number with ledger recreation off, without explicit ordering. Mark a queued match Skipped and cancel it ignoring permissions, then mark active voucher stock entries cancelled with current user and modification time.

**Conditions**

- The first entry determines cancellation. Check standard cost dates on both submission and cancellation.

**Refused when**

- Reject an earlier standard cost posting, including an earlier original at a cancellation tie, and identify the effective cost boundary.
- An in-progress valuation repost prevents cancellation until it completes.

**Evidence** [buying_controller.py L1816–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1816-L1820) `BuyingController.update_stock_ledger`; [selling_controller.py L893–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L893-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L175–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L175-L194) `validate_standard_cost_posting_date`; [stock_ledger.py L197–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L197-L215) `is_before_standard_cost_boundary`; [stock_ledger.py L218–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L218-L240) `get_standard_cost_boundary`; [stock_ledger.py L243–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L243-L257) `throw_standard_cost_backdated_error`; [stock_ledger.py L401–426](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L401-L426) `validate_cancellation`; [stock_ledger.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L429-L435) `set_as_cancel`; [utils.py L761–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L761-L773) `get_incoming_outgoing_rate_for_cancel`; [stock_ledger.py L279–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L279-L287) `make_sl_entries`; [utils.py L580–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L580-L589) `get_valuation_method`

---

<a id="e-ctl-trade-421"></a>

### E-CTL-TRADE-421 · Inventory dimension routing

`state` · trigger `called-by:StockController.get_sl_entries` · applies to Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice · confidence high

After movement overrides use the underlying item row when provided. For each evaluated dimension on a purchase posting into its specified rejection warehouse, copy the rejection-prefixed source directly and continue. Otherwise copy the ordinary source field on positive purchases or negative sales, reversing these tests on returns. On the other side try the purchase source or sales destination prefix before the ordinary field. If still empty with parent fetching configured, try the specified parent field then the first metadata field whose options match. In this fallback block persist any resolved value on the source row on submission.

**Conditions**

- A dimension was selected for the movement. A configured parent fallback is only entered for a missing target.

**Evidence** [buying_controller.py L1816–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1816-L1820) `BuyingController.update_stock_ledger`; [selling_controller.py L893–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L893-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_controller.py L1567–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1567-L1602) `StockController.get_sl_entries`; [stock_controller.py L1751–1836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1751-L1836) `StockController.update_inventory_dimensions`

---

<a id="e-ctl-trade-422"></a>

### E-CTL-TRADE-422 · Negative stock during current valuation

`validation` · trigger `called-by:make_sl_entries` · applies to Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice · confidence high

Allow negative stock by explicit request, Stock Settings or the item flag. Still validate any direct serial outside landed cost processing, and validate all entries when negatives are disallowed. Cache the submitted reservation balance for item and warehouse created through the posting timestamp, treating an absent aggregate as zero. Round the projected movement less this balance at system float precision or two. Record a negative result as a warehouse exception, advance running quantity by the movement and stop processing that entry.

**Conditions**

- Current reposting is skipped for cancellation via landed cost. Negative permission alone does not bypass direct serial checks.

**Settings**

- Stock Settings or Item `allow_negative_stock` can permit negative quantities.

**Refused when**

- When the rounded available balance is negative record the shortage against the warehouse.

**Formula**

Available quantity equals prior balance plus movement less submitted reserved units net of delivered, transferred and consumed units.

**Evidence** [buying_controller.py L1816–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1816-L1820) `BuyingController.update_stock_ledger`; [selling_controller.py L893–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L893-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L360–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L360-L387) `repost_current_voucher`; [stock_ledger.py L879–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L879-L888) `update_entries_after.__init__`; [stock_ledger.py L906–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L912) `update_entries_after.set_item_settings`; [stock_ledger.py L1572–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1572-L1577) `update_entries_after.process_sle`; [stock_ledger.py L3469–3475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3469-L3475) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [stock_ledger.py L914–941](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L914-L941) `update_entries_after.get_reserved_stock`; [stock_ledger.py L1927–1937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1927-L1937) `update_entries_after.get_reserved_stock_to_keep`; [stock_ledger.py L1945–1959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1945-L1959) `update_entries_after.validate_negative_stock`

---

<a id="e-ctl-trade-423"></a>

### E-CTL-TRADE-423 · Future balance and reserved stock checks

`validation` · trigger `called-by:make_sl_entries` · applies to Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice · confidence high

Explicit negative permission bypasses future checks. With permission from settings alone check reservations only for a noncancelled outflow with reserved stock and global negatives off. Without permission skip nonnegative trade movements. For an outflow take the first negative active balance for this item and warehouse on another voucher number at or after posting, ordered by posting timestamp then creation. For a direct batch also test the first negative cumulative quantity from that timestamp onward using all active same-item, warehouse and batch movements ordered by timestamp and creation. With reserved stock check the present balance less reservations. Round each tested deficit at system float precision or two.

**Conditions**

- A stock movement reaches future balance validation. The explicit permission defaults off.

**Refused when**

- A negative rounded future balance blocks posting and identifies the item, date, place and voucher shortage.
- A negative rounded batch balance blocks posting with equivalent batch details.
- Checking present balance requires Item read permission.
- A negative rounded free balance refuses the movement and reports the reserved shortage.

**Evidence** [buying_controller.py L1816–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1816-L1820) `BuyingController.update_stock_ledger`; [selling_controller.py L893–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L893-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_ledger.py L360–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L360-L387) `repost_current_voucher`; [stock_ledger.py L879–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L879-L888) `update_entries_after.__init__`; [stock_ledger.py L906–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L906-L912) `update_entries_after.set_item_settings`; [stock_ledger.py L1572–1577](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L1572-L1577) `update_entries_after.process_sle`; [stock_ledger.py L3469–3475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3469-L3475) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3511–3517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3511-L3517) `is_reserved_stock_drawn`; [stock_ledger.py L3646–3651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3646-L3651) `is_negative_stock_allowed`; [stock_ledger.py L3478–3508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3478-L3508) `validate_negative_qty_in_future_sle`; [stock_ledger.py L3520–3533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3520-L3533) `is_negative_with_precision`; [stock_ledger.py L3536–3555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3536-L3555) `get_future_sle_with_negative_qty`; [stock_ledger.py L3558–3581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3558-L3581) `get_future_sle_with_negative_batch_qty`; [stock_ledger.py L3584–3598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3584-L3598) `validate_reserved_stock`; [utils.py L136–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L136-L164) `_get_stock_balance`; [utils.py L180–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L180-L180) `_get_stock_balance`; [utils.py L207–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L207-L208) `_get_stock_balance`

---

<a id="e-ctl-trade-424"></a>

### E-CTL-TRADE-424 · Reserved batch conflicts

`validation` · trigger `called-by:make_sl_entries` · applies to Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice · confidence high

For submitted bundles of this voucher sum nonempty batch entries by batch, warehouse and detail. Retain negative detail contributors where the pair’s net rounds negative at entry quantity precision. Exempt reservation voucher numbers common to every contributing detail’s sales order links, using parent links for packed items and no exemptions for purchases. For other submitted reservations joined to batch entries sum quantity less delivered by matching pair, including negative differences. Compare a positive rounded reservation to the lowest rounded stock balance from the later of now and posting.

**Conditions**

- Stock Settings enables `enable_stock_reservation` and a trade voucher has net outward batch pairs.

**Steps**

1. Start with batch stock including negatives at the comparison time. Accumulate later active ledger-linked batch entries in that warehouse grouped by timestamp, voucher type and number in ascending time then earliest creation order.
2. Keep the minimum including the initial balance and compare both sides at entry quantity precision.

**Refused when**

- If the minimum is below the reservation, refuse posting with batch, warehouse and distinct reserving vouchers with positive outstanding quantities.

**Evidence** [buying_controller.py L1816–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1816-L1820) `BuyingController.update_stock_ledger`; [selling_controller.py L893–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L893-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [stock_controller.py L1849–1912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1849-L1912) `StockController.validate_reserved_batches`; [stock_controller.py L1914–1936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1914-L1936) `StockController.get_own_vouchers`; [stock_controller.py L1938–1967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1938-L1967) `StockController.get_outward_batch_rows`; [stock_controller.py L1969–1986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1969-L1986) `StockController.get_reserved_batches`; [stock_controller.py L3717–3749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3717-L3749) `get_lowest_batch_qty_after`

---

<a id="e-ctl-trade-425"></a>

### E-CTL-TRADE-425 · Return mapper field and hook order

`defaulting` · trigger `called-by:make_return_doc` · applies to sales and purchase returns · confidence high

Run the target’s before-mapping hook before validating and copying the source. Copy nonempty matching fields except source no-copy fields, table fields and standard metadata. For an empty eligible link to the source type or source parent type, use the corresponding name if the target is blank. Apply explicit mappings for non-null, nonempty values and copy a populated index. For populated links fill empty or read-only eligible fetch fields from nonempty linked values, abandoning that link on a read failure.

**Conditions**

- The mapper uses the return table mappings and respects child selection under [E-CTL-TRADE-123](/kb/rules/e-ctl-trade-2/#e-ctl-trade-123).

**Steps**

1. Implicitly include other tables only for matching field names and child types when neither forbids copying.
2. Create and postprocess each qualifying child, clear its index and append it. Postprocess the document, run the after-mapping hook and set the load-after-mapping flag.

**Refused when**

- The mapping validation excludes a source whose docstatus differs from one.

**Evidence** [sales_and_purchase_return.py L1161–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1161-L1193) `make_return_doc`; [mapper.py L103–170](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L103-L170) `get_mapped_doc`; [mapper.py L178–189](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L178-L189) `map_doc`; [mapper.py L192–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L243) `map_fields`; [mapper.py L246–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L246-L265) `map_fetch_fields`; [mapper.py L268–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L268-L277) `map_child_doc`

---

<a id="e-ctl-trade-427"></a>

### E-CTL-TRADE-427 · Batch expansion with empty identifiers

`integration` · trigger `called-by:get_returned_batches` · applies to sales and purchase returns · confidence high

Collect one ordinary bundle value per matching history row, including nulls even when selecting the rejection field. Any matched row triggers expansion. Fetch Serial and Batch Entry pairs by parent membership only, ordered by entry index without a batch presence or status filter. Keep the last quantity per batch from that sequence, overwriting any first direct stock quantity for the same key. Without matches return an empty map.

**Conditions**

- At least one matched row triggers expansion even when no identifier is usable. Direct batches require an empty requested bundle.

**Edge cases**

- The expansion query has no batch filter for a list of bundles, so serial or batchless entries can produce an empty batch key.
- The quantity kept per batch is the signed bundle entry quantity.

**Evidence** [sales_and_purchase_return.py L1531–1560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1531-L1560) `get_returned_batches`; [serial_batch_bundle.py L721–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L721-L738) `get_batches_from_bundle`

---

<a id="e-ctl-trade-428"></a>

### E-CTL-TRADE-428 · Select rows needing return tracking

`integration` · trigger `called-by:StockController.make_bundle_for_sales_purchase_return` · applies to sales and purchase returns · confidence high

On a return, tracking bundles are prepared for ordinary rows first and, on `Purchase Invoice`, `Purchase Receipt` and `Subcontracting Receipt`, then for rejected quantities. The original-row link field depends on the document type (`dn_detail` on a delivery). A row contributes its link when its item has serial or batch numbers, it has a nonzero quantity, is not a rejected-warehouse row, has no bundle yet and does not use `use_serial_batch_fields`. For packed rows the links of the matching parent item row are added as well when that parent row has no bundle, unless the packed row is legacy: it has a serial or batch value and no bundled original packed row exists for that parent detail and item. With no links nothing is looked up.

**Conditions**

- The document is a return. Legacy detection requires a direct serial or batch and no matching original bundled packed row by parent detail and item.

**Refused when**

- A row naming an item that does not exist is refused, identifying the item.

**Evidence** [stock_controller.py L674–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L674-L684) `StockController.make_bundle_for_sales_purchase_return`; [stock_controller.py L739–751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L739-L751) `StockController.make_bundle_for_non_rejected_qty`; [stock_controller.py L804–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L804-L846) `StockController.get_reference_ids`; [stock_controller.py L848–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L848-L861) `StockController.is_legacy_packed_item`; [stock_controller.py L863–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L863-L873) `StockController.is_serial_batch_item`; [sales_and_purchase_return.py L1563–1564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1563-L1564) `available_serial_batch_for_return`

---

<a id="e-ctl-trade-429"></a>

### E-CTL-TRADE-429 · Persist ordinary return picks

`state` · trigger `called-by:StockController.make_bundle_for_non_rejected_qty` · applies to sales and purchase returns · confidence high

Once ordinary references exist revisit every nonzero quantity outside rejected-warehouse mode. Use the original detail key or, for a packed row with parent detail, the component and first matching current parent’s original reference. Skip missing parent matches and missing availability keys. Filter, create and remove picks from the shared pool, then persist the ordinary bundle and blank the batch and serial. Only Sales Invoice and Delivery Note also persist the new bundle’s average as incoming rate.

**Conditions**

- References were collected and the row resolves to an availability entry. This loop does not recheck direct fields or existing bundle.

**Evidence** [sales_and_purchase_return.py L1804–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1804-L1812) `remove_picked_serial_batches`; [sales_and_purchase_return.py L1853–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1853-L1872) `make_serial_batch_bundle_for_return`; [stock_controller.py L739–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L739-L777) `StockController.make_bundle_for_non_rejected_qty`; [stock_controller.py L797–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L797-L802) `StockController.get_value_for_packed_item`

---

<a id="e-ctl-trade-430"></a>

### E-CTL-TRADE-430 · Persist rejected return picks

`state` · trigger `called-by:StockController.make_bundle_for_rejected_qty` · applies to sales and purchase returns · confidence high

For Purchase Receipt, Purchase Invoice and Subcontracting Receipt returns collect eligible tracked references without direct fields. Flagged rejected-warehouse rows need a missing ordinary bundle. Otherwise require a rejected warehouse, nonzero rejected conversion at bundle entry quantity precision and no rejection bundle. Skip absent references or unmatched availability. Filter, build and consume the pick using stock quantity and main warehouse for flagged rows or rejection quantity and warehouse otherwise. Persist the corresponding ordinary or rejected bundle and clear the batch and corresponding serial field.

**Conditions**

- The ordinary pass has finished. Check bundle need again on each row.

**Refused when**

- A matched availability record with zero total blocks the return and identifies item and warehouse.

**Evidence** [sales_and_purchase_return.py L1732–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1732-L1744) `filter_serial_batches`; [sales_and_purchase_return.py L1804–1812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1804-L1812) `remove_picked_serial_batches`; [stock_controller.py L674–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L674-L684) `StockController.make_bundle_for_sales_purchase_return`; [stock_controller.py L686–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L686-L737) `StockController.make_bundle_for_rejected_qty`; [stock_controller.py L779–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L779-L788) `StockController.needs_rejected_bundle`; [stock_controller.py L790–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L790-L795) `StockController.get_rejected_stock_qty`; [stock_controller.py L822–835](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L822-L835) `StockController.get_reference_ids`

---

<a id="e-ctl-trade-431"></a>

### E-CTL-TRADE-431 · Return bundle entry values

`calculation` · trigger `called-by:make_serial_batch_bundle_for_return` · applies to sales and purchase returns · confidence high

For missing outward selections request serials or available batches by item and warehouse, absolute demand and configured picking basis. A single selected batch can restrict automatic serials. Sales additionally pass reservation context. For inward processing retain supplied tracking, otherwise create required batches or serials, including serials for a lone batch of a doubly tracked item. A dated non-null standard cost supersedes both rate maps. Otherwise use supplied per-identifier rates when present. Serial entries take priority and use each serial’s batch or the selected batch.

**Conditions**

- A return bundle is requested. Standard cost requires a company or warehouse company and the Standard Cost method.

**Settings**

- Stock Settings `pick_serial_and_batch_based_on` determines the outward selection basis.

**Edge cases**

- If the picked serial or batch map is empty on an outward return, the builder selects any available stock by the configured basis, not only what the original row moved.
- If an inward return supplies neither a usable batch nor serial selection, a new batch or new serial numbers are created.
- Without serial or batch valuations the entry rate is the builder `incoming_rate`, which this return path does not pass.

**Formula**

Assign one unit per serial or round each batch quantity at entry quantity precision. Multiply by minus one for outward and one otherwise.

**Evidence** [sales_and_purchase_return.py L1853–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1853-L1872) `make_serial_batch_bundle_for_return`; [serial_batch_bundle.py L1328–1355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1328-L1355) `SerialBatchCreation.make_serial_and_batch_bundle`; [serial_batch_bundle.py L1382–1390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1382-L1390) `SerialBatchCreation.add_serial_nos_for_batch_item`; [serial_batch_bundle.py L1426–1477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1426-L1477) `SerialBatchCreation.set_auto_serial_batch_entries_for_outward`; [serial_batch_bundle.py L1479–1488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1479-L1488) `SerialBatchCreation.get_reservation_kwargs`; [serial_batch_bundle.py L1559–1605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1559-L1605) `SerialBatchCreation.set_serial_batch_entries`; [serial_batch_bundle.py L1607–1624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1607-L1624) `SerialBatchCreation.get_standard_cost_rate`; [serial_batch_bundle.py L1490–1504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1490-L1504) `SerialBatchCreation.set_auto_serial_batch_entries_for_inward`; [sales_and_purchase_return.py L1853–1869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1853-L1869) `make_serial_batch_bundle_for_return`

---

<a id="e-ctl-trade-432"></a>

### E-CTL-TRADE-432 · Batch quantity write after posting

`calculation` · trigger `called-by:StockController.make_sl_entries` · applies to Purchase Receipt, Purchase Invoice, Delivery Note, Sales Invoice · confidence high

Collect all bundles for the voucher type and number with positive document status. Sum child quantities by populated batch. Skip absent bundles or batches. Lock each batch before reading its current quantity, defaulting missing balances to zero. Persist the adjusted quantity before the reserved batch check.

**Conditions**

- Voucher bundles have batch quantities. Landed cost processing bypasses the negative result refusal.

**Refused when**

- Outside landed cost processing a negative result stops the write and suggests recalculating the batch or receiving stock.

**Formula**

Round the voucher sum at Batch quantity precision. Add on submission and subtract on cancellation.

**Evidence** [buying_controller.py L1816–1820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1816-L1820) `BuyingController.update_stock_ledger`; [selling_controller.py L893–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L893-L893) `SellingController.update_stock_ledger`; [stock_controller.py L1838–1847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1838-L1847) `StockController.make_sl_entries`; [serial_batch_bundle.py L1777–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1777-L1790) `update_batch_qty`; [serial_batch_bundle.py L1793–1798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1793-L1798) `get_batch_current_qty`; [serial_batch_bundle.py L1801–1808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1801-L1808) `throw_negative_batch_validation`; [serial_batch_bundle.py L1811–1831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/serial_batch_bundle.py#L1811-L1831) `get_batchwise_qty`

---

<a id="e-ctl-trade-433"></a>

### E-CTL-TRADE-433 · Choose order details for cancellation history

`state` · trigger `on_cancel` · applies to selling transactions · confidence high

Before restoration, take distinct populated `so_detail` values from all supplied items, even rows without an order number. If there are none, skip both queries and return a map whose missing groups supply zero quantity, an empty serial list and batch quantities defaulting to zero. Only rows with both links create groups to restore.

**Conditions**

- A non-return cancellation requests delivery history.

**Evidence** [selling_controller.py L1323–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1323-L1334) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1336–1345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1336-L1345) `SellingController.get_other_deliveries_of_order_rows`

---

<a id="e-ctl-trade-434"></a>

### E-CTL-TRADE-434 · Assign repeated delivery bundles once

`state` · trigger `on_cancel` · applies to selling transactions · confidence high

Process qualifying delivery notes first and stock invoices second without explicit sorting. Add each signed numeric stock quantity to its detail and warehouse group, but remember only the last group for each populated bundle. For those bundle names alone read all matching entries without status restrictions. Append each populated serial without deduplication and independently add the absolute numeric quantity for each populated batch to that last group. Without bundle names skip this read.

**Conditions**

- Other submitted non-return rows match the detail selection in [E-CTL-TRADE-219](/kb/rules/e-ctl-trade-2/#e-ctl-trade-219).

**Evidence** [selling_controller.py L1336–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1336-L1378) `SellingController.get_other_deliveries_of_order_rows`

---

<a id="e-ctl-trade-435"></a>

### E-CTL-TRADE-435 · Partition cancellation reservations

`state` · trigger `on_cancel` · applies to Stock Reservation Entry · confidence high

After selecting submitted Sales Order reservations in creation order for the order, detail, warehouse and statuses in [E-CTL-TRADE-227](/kb/rules/e-ctl-trade-2/#e-ctl-trade-227), exit on no match. Snapshot delivered quantities by name. Only the exact Serial and Batch mode is tracked. Every other mode, including an absent value, enters the quantity pool in the same order. Reuse both collections for each cancelled row.

**Conditions**

- A non-return cancellation has linked rows to restore.

**Evidence** [selling_controller.py L1535–1559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1535-L1559) `give_back_stock_reservations`

---

<a id="e-ctl-trade-436"></a>

### E-CTL-TRADE-436 · Remove excess recorded deliveries after restoration

`state` · trigger `on_cancel` · applies to Stock Reservation Entry · confidence high

After all rows have returned quantities, skip reconciliation if the first cancelled row is a Packed Item. Otherwise sum the remaining delivered quantities of all selected reservations including tracked ones. Subtract the other deliveries’ quantity for this detail and warehouse and round the difference at Stock Reservation Entry `delivered_qty` precision. Apply only positive excess to the quantity pool oldest first, deducting at most each delivered balance. Ignore any remainder and leave tracked balances alone in this pass.

**Conditions**

- At least one reservation matched and the first cancelled row is not packed.

**Formula**

Excess equals round(sum of remaining delivered units minus other deliveries, reservation delivery precision).

**Evidence** [selling_controller.py L1553–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1553-L1573) `give_back_stock_reservations`; [selling_controller.py L1632–1638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1632-L1638) `give_back_qty`

---

<a id="e-ctl-trade-437"></a>

### E-CTL-TRADE-437 · Exclude existing serials and batches when packing

`automation` · trigger `called-by:SellingController.update_stock_ledger` · applies to selling transactions · confidence high

Read regular rows and only packed rows whose parent name and code still match a regular row. Group parsed direct serials by raw material code or item code. Without direct serials use populated bundle entry serials, assigning a repeated bundle to its last associated code. For batches prefer all populated batch entries of the selected bundles. Otherwise use a direct batch with negated packed quantity or negated ordinary stock quantity rounded at Serial and Batch Entry quantity precision. Sum signed quantities by batch and warehouse.

**Conditions**

- At least one current packed row lacks a bundle.

**Evidence** [selling_controller.py L507–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L507-L523) `SellingController.make_packed_item_bundles`; [stock_controller.py L584–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L584-L604) `StockController.get_serial_nos_used_in_rows`; [stock_controller.py L606–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L606-L629) `StockController.get_batches_used_in_rows`; [stock_controller.py L631–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L631-L638) `StockController.get_current_packed_rows`; [stock_controller.py L3780–3787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3780-L3787) `add_picked_batches`

---

<a id="e-ctl-trade-438"></a>

### E-CTL-TRADE-438 · Check new outward batches after packing

`validation` · trigger `called-by:SellingController.update_stock_ledger` · applies to selling transactions · confidence high

Skip consolidated processing, non-stock invoices, returns, cancellations and missing posting dates. Among the rows submitted for missing bundle allocation, keep positive quantities with populated bundles and the last row index per bundle. Join their outward bundles to entries and batches without a submission filter. Reject disabled batches or those expiring strictly before posting, testing disability first. No qualifying bundles means no check.

**Conditions**

- Missing packed bundles were requested for a dated, nonconsolidated stock movement outside returns and cancellation.

**Refused when**

- A disabled batch blocks posting and identifies the row and batch.
- An expired batch blocks posting with the row and expired batch identified.

**Evidence** [selling_controller.py L507–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L507-L523) `SellingController.make_packed_item_bundles`; [stock_controller.py L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L447-L454) `StockController.is_batch_check_needed`; [stock_controller.py L456–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L456-L468) `StockController.validate_batch_is_usable`; [stock_controller.py L470–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L470-L492) `StockController.validate_outward_bundle_batches`; [stock_controller.py L3752–3770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3752-L3770) `get_unusable_outward_bundle_batches`; [stock_controller.py L3773–3777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3773-L3777) `unusable_batch_condition`

---

<a id="e-ctl-trade-439"></a>

### E-CTL-TRADE-439 · Recompute order demand in sales bins

`calculation` · trigger `called-by:SellingController.update_stock_ledger` · applies to Sales Order · confidence high

For affected nonsupplier-delivered order items use their saved packed rows by parent detail if present, otherwise the item itself. Refresh each distinct populated stock item and warehouse pair once. Sum demand from submitted orders except closed or held orders, combining ordinary stock quantities and packed quantities where component differs from parent. Use order item quantities for both, excluding supplier delivery and overdelivery. Ordinary rows allow a null supplier flag, while packed delivery figures require explicit false. Deduct returns only with the selling switch enabled. A null sum becomes zero.

**Conditions**

- The selling ledger refreshes eligible linked order details.

**Settings**

- Selling Settings `dont_reserve_sales_order_qty_on_sales_return` makes returned units reduce demand.

**Formula**

Bin `reserved_qty` is the sum of component quantity or ordinary stock quantity multiplied by max(ordered minus delivered minus applicable returns, zero) divided by ordered quantity.

**Evidence** [selling_controller.py L661–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L661-L673) `SellingController.update_reserved_qty`; [sales_order.py L751–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L751-L774) `SalesOrder.update_reserved_qty`; [stock_balance.py L94–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_balance.py#L94-L152) `get_reserved_qty`

---

<a id="e-ctl-trade-440"></a>

### E-CTL-TRADE-440 · Recalculate delivery reservation state

`state` · trigger `called-by:StockReservationEntry.update_status` · applies to Stock Reservation Entry · confidence high

Write the reservation status with a modification timestamp. Cancellation wins, then any other unsubmitted state gives Draft. For submitted reservations with transfers, round transferred plus consumed and separately reserved at reserved quantity precision. A smaller sum gives Partially Used, otherwise Closed. Without transfers, delivered plus consumed at least reserved before rounding gives Delivered. Otherwise a nonzero rounded delivery gives Partially Delivered, then any consumption gives Partially Used, then rounded reserved at least rounded voucher quantity gives Reserved, else Partially Reserved.

**Conditions**

- Consumption processes the reservation on submit, or cancellation changes its delivered balance.

**Evidence** [selling_controller.py L1305–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1305-L1321) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1568–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1568-L1573) `give_back_stock_reservations`; [stock_reservation_entry.py L658–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L658-L662) `StockReservationEntry.update_status`; [stock_reservation_entry.py L2362–2383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L2362-L2383) `get_status`

---

<a id="e-ctl-trade-441"></a>

### E-CTL-TRADE-441 · Propagate outstanding reservations to bin and order

`state` · trigger `called-by:SellingController.update_stock_reservation_entries` · applies to Stock Reservation Entry · confidence high

After status, get or create the bin. Sum submitted reservations for its item and warehouse with delivery below reserved, grouping by item and warehouse. Write `reserved_stock` with modification time. Separately sum submitted Sales Order reservations by order and detail across warehouses with no delivery filter. Target Sales Order Item by detail even for component references and write `stock_reserved_qty` without modification time. Missing totals give zero.

**Conditions**

- Consumption processes the reservation on submit, or cancellation changes its delivered balance.

**Formula**

Each contribution equals reserved minus delivered minus transferred minus consumed.

**Evidence** [selling_controller.py L1305–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1305-L1321) `SellingController.update_stock_reservation_entries`; [selling_controller.py L1568–1573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1568-L1573) `give_back_stock_reservations`; [stock_reservation_entry.py L587–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L587-L623) `StockReservationEntry.update_reserved_qty_in_voucher`; [stock_reservation_entry.py L651–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L651-L656) `StockReservationEntry.update_reserved_stock_in_bin`; [bin.py L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/bin/bin.py#L207-L216) `Bin.update_reserved_stock`; [stock_reservation_entry.py L1008–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1008-L1028) `get_sre_reserved_qty_for_item_and_warehouse`

---

<a id="e-ctl-trade-442"></a>

### E-CTL-TRADE-442 · Order sales stock submission work

`state` · trigger `on_submit` · applies to selling transactions · confidence high

For each populated item table, ordinary then packed, process return bundles then convert legacy tracking. Check standalone serial ownership, prepare missing packed bundles, apply reservations and post stock before validating produced serials. Delivery Note refreshes pick lists before these steps and posts accounts afterward. Sales Invoice refreshes pick lists after accounting and future repost processing.

**Conditions**

- Submit a Delivery Note or Sales Invoice with the invoice stock flag equal to one.

**Evidence** [delivery_note.py L510–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L510-L539) `DeliveryNote.on_submit`; [sales_invoice.py L586–599](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L586-L599) `SalesInvoice.on_submit`; [sales_invoice.py L608–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L608-L617) `SalesInvoice.on_submit`; [selling_controller.py L1222–1245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1222-L1245) `SellingController.update_stock_reservation_entries`

---

<a id="e-ctl-trade-443"></a>

### E-CTL-TRADE-443 · Order sales stock cancellation work

`state` · trigger `on_cancel` · applies to selling transactions · confidence high

A Delivery Note updates earlier documents and billing, restores reservations before stock reversal, then cancels packing slips and refreshes pick lists before reversing accounting. A stock-updating Sales Invoice reverses stock first, processes asset depreciation and reverses accounting before restoring reservations, requesting future reposts and refreshing pick lists. The reservation routine skips returns.

**Conditions**

- Cancel a Delivery Note or a Sales Invoice whose stock flag equals one.

**Evidence** [delivery_note.py L541–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L541-L560) `DeliveryNote.on_cancel`; [sales_invoice.py L754–765](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L754-L765) `SalesInvoice.on_cancel`; [selling_controller.py L1222–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1222-L1235) `SellingController.update_stock_reservation_entries`

---

<a id="e-ctl-trade-444"></a>

### E-CTL-TRADE-444 · Gate purchase stock submission and cancellation

`state` · trigger `called-by:PurchaseReceipt.on_submit and invoice or cancellation counterparts` · applies to buying transactions · confidence high

Purchase Receipt and stock-updating Purchase Invoice process return bundles then legacy tracking before posting stock on submission. Receipt then posts accounts, requests future reposts, updates subcontract consumption and reserves stock. On cancellation it updates prior progress and billing before reversing stock, accounting and requesting reposts. Invoice cancellation deletes automatically created batches after reversing stock. Invoice subcontract consumption is updated on either path only when stock updating is on and the invoice uses the old flow.

**Conditions**

- Submit or cancel a receipt or purchase invoice. Invoice stock processing requires `update_stock` equal to one.

**Evidence** [purchase_receipt.py L411–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L411-L420) `PurchaseReceipt.on_submit`; [purchase_receipt.py L422–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L434) `PurchaseReceipt.on_cancel`; [purchase_invoice.py L1007–1013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1007-L1013) `PurchaseInvoice.on_submit`; [purchase_invoice.py L2120–2127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2120-L2127) `PurchaseInvoice.on_cancel`; [buying_controller.py L1683–1694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1683-L1694) `BuyingController.update_stock_ledger`

---

<a id="e-ctl-trade-445"></a>

### E-CTL-TRADE-445 · Allocate delivered components to pick locations

`state` · trigger `called-by:SellingController.update_pick_list_status` · applies to Pick List · confidence high

Group bundle locations by order detail, component, warehouse and batch or blank. Without groups skip this refresh. Join submitted delivery and stock invoice items for the pick list and selected details to packed rows by parent, type and detail. Include returns. Sum signed packed units grouped also by serial text, combining parsed lowercase serials into sets per location key. Give each location its distinct matched serial count, then distribute the nonnegative remaining total in row order up to picked less assigned. Round each delivery to location field precision and bulk write only rounded changes without modifying timestamps. Recalculate and persist the pick list delivery percentage and status without modifying timestamps. Use [E-CTL-TRADE-261](/kb/rules/e-ctl-trade-3/#e-ctl-trade-261) with picked units as reference for all pick items, without snapping the percentage. Derive delivery status at the boundaries of [E-CTL-TRADE-262](/kb/rules/e-ctl-trade-3/#e-ctl-trade-262).

**Conditions**

- A referenced Pick List has product bundle locations.

**Evidence** [pick_list.py L1112–1148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1112-L1148) `PickList.update_bundle_delivered_qty`; [pick_list.py L1151–1165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1151-L1165) `PickList._get_bundle_location_delivered_qty`; [pick_list.py L1167–1177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L1167-L1177) `PickList._set_delivery_status_from_items`; [pick_list.py L2598–2607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2598-L2607) `get_delivered_bundle_component_qty`; [pick_list.py L2610–2650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/pick_list/pick_list.py#L2610-L2650) `get_delivered_packed_items`; [selling_controller.py L1436–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1436-L1441) `SellingController.update_pick_list_status`; [status_updater.py L729–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L753) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L761–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L761-L767) `StatusUpdater._determine_status`

---

<a id="e-ctl-trade-446"></a>

### E-CTL-TRADE-446 · Calculate selected item price

`calculation` · trigger `api:erpnext.controllers.selling_controller.SellingController.process_item_selection` · applies to selling transactions · confidence high

For Quotation, Sales Order and Purchase Order prefer a nonzero blanket rate multiplied by factor or one and rounded at list rate precision. Otherwise use the fetched numeric list rate. Add percentage margin on that base or add fixed margin, storing both the result and its company value multiplied by conversion rate before rounding. A nonzero discount percentage replaces the discount amount using the unrounded margin price. Subtract a nonzero discount amount and round the final price at rate precision.

**Conditions**

- A selected coded row outside Request for Quotation receives item details.

**Edge cases**

- Unless internal cost pricing applies, a later step of the same selection replaces the rate with the discounted list price when both a list price and a discount percentage are present, which drops any margin ([E-CTL-TRADE-448](/kb/rules/e-ctl-trade-4/#e-ctl-trade-448)).

**Formula**

Rate equals rounded margin price after discount at item rate precision.

**Evidence** [transaction_base.py L514–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L514-L522) `TransactionBase.process_item_selection`; [transaction_base.py L662–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L662-L692) `TransactionBase.set_item_rate_and_discounts`; [blanket_order_pricing.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L16-L16) `<module>`; [blanket_order_pricing.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L40-L46) `get_effective_base_rate`; [selling_controller.py L1009–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1009-L1014) `SellingController.process_item_selection`

---

<a id="e-ctl-trade-447"></a>

### E-CTL-TRADE-447 · Insert template heads and free selections

`integration` · trigger `api:erpnext.controllers.selling_controller.SellingController.process_item_selection` · applies to selling transactions · confidence high

With fetched item tax rates and template tax insertion enabled, append each missing applicable account as an On Net Total charge at zero rate. For each returned free item reuse the first previously free sibling matching code and pricing rules or append a row. Set all supplied fields, then copy available expense and income accounts and accounting dimensions from the first row of the same child table. Newly appended rows do not enter the initial match list.

**Conditions**

- Item selection continues outside Request for Quotation.

**Settings**

- Accounts Settings `add_taxes_from_item_tax_template` permits inserting tax heads.

**Edge cases**

- The copy takes the values of the table first row whether or not that row is a free item, and it also overwrites those fields on a reused free row.

**Evidence** [transaction_base.py L514–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L514-L522) `TransactionBase.process_item_selection`; [transaction_base.py L582–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L582-L598) `TransactionBase.add_taxes_from_item_template`; [transaction_base.py L607–612](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L607-L612) `TransactionBase.copy_from_first_row`; [transaction_base.py L614–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L614-L636) `TransactionBase.add_free_item`; [selling_controller.py L1009–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1009-L1014) `SellingController.process_item_selection`

---

<a id="e-ctl-trade-448"></a>

### E-CTL-TRADE-448 · Reprice selected rows for internal parties or list discounts

`integration` · trigger `api:erpnext.controllers.selling_controller.SellingController.process_item_selection` · applies to selling transactions · confidence high

This step runs during item selection, after free items are added. When the document marks an internal customer or internal supplier and the accounts setting for valuation pricing is on, the server looks up the stock cost for quantity times `conversion_factor`, negated only for an internal customer on a non-return. Purchase Receipt and Purchase Invoice use the row source warehouse `from_warehouse`, other documents the row warehouse. Purchase and Sales Orders pass the transaction date and time. Other documents pass the posting date and time with the serial number, batch number and zero valuation flag. The row rate becomes that cost times `conversion_factor`, without rounding here. In every other case the row rate is replaced only when both a list price and a discount percentage are non-zero, by the list price less that percentage, rounded at rate precision.

**Conditions**

- A selected coded row outside Request for Quotation receives item details.
- The valuation branch does not test whether the party represents the billing company.

**Settings**

- Accounts Settings `fetch_valuation_rate_for_internal_transaction` enables cost pricing.

**Refused when**

- The cost lookup uses its default settings, so it can refuse the selection for a missing valuation rate as in [E-CTL-TRADE-400](/kb/rules/e-ctl-trade-4/#e-ctl-trade-400).

**Edge cases**

- The non-internal branch runs for every ordinary selection and overwrites the rate computed with margin and discount amount, so a margin is lost when a discount percentage is present.
- The flag is passed under the name `allow_zero_valuation_rate`, while the lookup reads `allow_zero_valuation`, so a row that allows zero valuation can still be refused for a missing cost.

**Formula**

Internal: rate = incoming cost × conversion_factor. Otherwise: rate = round(price_list_rate × (1 − discount_percentage / 100), rate precision).

**Evidence** [transaction_base.py L514–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L514-L522) `TransactionBase.process_item_selection`; [transaction_base.py L536–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L536-L580) `TransactionBase.handle_internal_parties`; [transaction_base.py L600–605](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L600-L605) `TransactionBase.set_rate_based_on_price_list`; [selling_controller.py L1009–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1009-L1014) `SellingController.process_item_selection`; [utils.py L415–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L415-L415) `_get_incoming_rate`; [utils.py L526–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L526-L537) `_get_incoming_rate`

---

<a id="e-ctl-trade-449"></a>

### E-CTL-TRADE-449 · Update selected units and weight

`integration` · trigger `api:erpnext.controllers.selling_controller.SellingController.process_item_selection` · applies to selling transactions · confidence high

Where stock quantity exists, round quantity times factor at stock quantity precision. Outside Material Request multiply those units by unit weight, sum item weights with missing weights zero and apply shipping. If price retrieval is suppressed stop this helper. Otherwise with price list currency metadata request repricing only outside Material Request with items, a row price list and no running application. Set the application flag and supply all rows with their names, party, company, currency, pricing and date context. For a truthy rate set the stock unit price to numeric rate divided by numeric factor. Selection then recalculates taxes and totals.

**Conditions**

- Item selection continues outside Request for Quotation.

**Edge cases**

- The repricing request looks for `selling_price_list` or `buying_price_list` on the selected row itself, not on the document header. The standard sales and purchase item rows were not found to define either field, so for them the repricing is skipped.
- When price fetching is suppressed, the stock unit price is not updated either.

**Open questions**

- Whether a custom field supplies a row price list in deployed systems cannot be established from the code.

**Evidence** [transaction_base.py L514–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L514-L522) `TransactionBase.process_item_selection`; [transaction_base.py L638–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L638-L656) `TransactionBase.conversion_factor`; [transaction_base.py L658–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L658-L660) `TransactionBase.calculate_stock_uom_rate`; [transaction_base.py L694–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L694-L696) `TransactionBase.calculate_net_weight`; [transaction_base.py L698–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L698-L746) `TransactionBase._apply_price_list`; [selling_controller.py L1009–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1009-L1014) `SellingController.process_item_selection`

---

<a id="e-ctl-trade-450"></a>

### E-CTL-TRADE-450 · Refresh linked blanket commitments

`state` · trigger `called-by:StatusUpdater.update_prevdoc_status` · applies to status-tracked documents · confidence high

After child and parent updates collect distinct non-null joined detail keys by target type only for delivery or receipt quantity updates on sales or purchase order items. Read distinct populated blanket orders on matching details, skip empty sets and lock each blanket order for update in sorted name order within type. For a selling blanket use submitted sales orders, otherwise submitted purchase orders. Group linked rows by item code and sum stock quantity except on Stopped or Closed orders, where delivered or received units respectively default to zero and are multiplied by the row factor. Write `ordered_qty` to every blanket item, using zero for absent codes.

**Conditions**

- The updater targets `delivered_qty` or `received_qty` on Sales Order Item or Purchase Order Item.

**Evidence** [status_updater.py L639–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L639-L655) `StatusUpdater.update_qty`; [blanket_order.py L439–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L439-L463) `refresh_blanket_orders_of_fulfilled_rows`; [blanket_order.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L24-L24) `<module>`; [blanket_order.py L286–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L286-L311) `BlanketOrder.update_ordered_qty`

---

<a id="e-ctl-trade-451"></a>

### E-CTL-TRADE-451 · Interpret browser numbers and field precision

`calculation` · trigger `client` · applies to buying and selling forms · confidence high

Browser `flt` treats null and empty inputs as zero. For nonnumbers with spaces and a nonnumeric first token use the last token. Remove format grouping marks, normalize decimal marks and parse a numeric prefix, using zero on parse failure. Round only when decimal places are supplied. With a current form prefer truthy field precision converted to integer, then for currency use a nonblank currency precision default including zero or the currency number format precision. Other fields use integer float precision or 3. Without a form use boot float precision. Row rounding writes each requested field in place and defaults to Currency and Float fields.

**Settings**

- The `currency_precision` and `float_precision` defaults fill missing field precision.

**Evidence** [buying.js L245–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L245-L262) `<module>`; [sales_common.js L254–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L254-L266) `<module>`; [number_format.js L8–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L29) `flt`; [number_format.js L31–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L31-L46) `strip_number_groups`; [number_format.js L272–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L281) `precision`; [meta.js L368–390](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/meta.js#L368-L390) `<module>`; [model.js L818–831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L818-L831) `<module>`

---

<a id="e-ctl-trade-452"></a>

### E-CTL-TRADE-452 · Round browser amounts and quantities

`calculation` · trigger `client` · applies to buying and selling forms · confidence high

Use the explicit rounding method, then system default, then legacy banker’s rounding. Scale by ten to integer precision and undo scaling after rounding. Legacy rounds the scaled magnitude to 8 decimal places before nearest integer, using even ties only for falsy precision and upward magnitude ties otherwise, then restores sign. Modern banker’s rounding takes the nearest even integer at ties, treating distance from half strictly below epsilon as tied when epsilon is below 0.5 and requiring exact equality otherwise. Commercial rounding adds epsilon to the magnitude before nearest rounding with upward ties, discarding epsilon at or above 0.25. Both restore sign and return zero immediately for zero.

**Conditions**

- The browser receives a decimal precision.

**Settings**

- System `rounding_method` defaults to legacy banker’s rounding.

**Refused when**

- An unsupported method stops rounding and identifies the unknown method.

**Formula**

Epsilon equals 2 raised to the power of the base two logarithm of the scaled magnitude minus 52.

**Evidence** [buying.js L245–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L245-L262) `<module>`; [sales_common.js L397–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L397-L400) `<module>`; [number_format.js L208–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L265) `_round`

---

<a id="e-ctl-trade-453"></a>

### E-CTL-TRADE-453 · Select pending material requests for linking

`calculation` · trigger `client` · applies to buying transactions · confidence high

Parse the supplied item codes, wrapping a decoded single string as a list. Require a list or tuple containing only strings. Select distinct permitted submitted Purchase requests outside Stopped with `per_ordered` below 99.99 and a matching child. Without matches return an empty list. For each supplied code in order, including repetitions, fetch distinct permitted request and child identifiers, code and quantity less ordered quantity under the same parent restrictions. Order only by item code, with no tie breaker or positive balance condition until client matching.

**Conditions**

- The buyer requests linking for the form’s item codes.

**Refused when**

- A decoding error rejects the request and asks for a list of item codes.
- An invalid collection or nonstring element also causes a request for an item code list.

**Evidence** [buying.js L547–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L547-L578) `<module>`; [utils.py L142–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/utils.py#L142-L196) `get_linked_material_requests`

---

<a id="e-ctl-trade-454"></a>

### E-CTL-TRADE-454 · Convert imported product bundle units

`calculation` · trigger `client` · applies to Purchase Order, Material Request · confidence high

Join components to enabled bundle parents by new item code and read components in child index order. Reuse the request context, replacing item code and quantity for each component. Default a missing unit or false numeric conversion factor to one. Override conversion rate to one and currency to the defaults currency before obtaining each item’s details. Return details in component order.

**Conditions**

- The import dialog supplies a bundle and requested quantity.

**Formula**

Requested units equal numeric bundle count × numeric component units × component unit factor.

**Evidence** [buying.js L649–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L649-L675) `<module>`; [packed_item.py L813–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L813-L829) `get_items_from_product_bundle`; [packed_item.py L250–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L250-L267) `get_product_bundle_items`; [packed_item.py L429–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L429-L433) `get_component_conversion_factor`

---

<a id="e-ctl-trade-455"></a>

### E-CTL-TRADE-455 · Prepare a party change

`defaulting` · trigger `client` · applies to buying and selling forms · confidence high

Prefer customer outside Purchase Order or a named Quotation or Opportunity party. Use Customer unless the quotation targets Lead, Prospect or CRM Deal. Otherwise use supplier with bill date. Stop on absent party. Include company, document type, posting or transaction date and payment terms unless ignored. Carry sales company address or purchase billing, shipping and dispatch addresses where present. For the same remembered party carry currency. On a party change use the matching default price list and request a fallback tax template.

**Conditions**

- A customer or supplier change requests party details.

**Refused when**

- With taxes but no posting or transaction date clear the party selection and require the date first.
- Without company clear the selection and require a company before loading party details.

**Evidence** [buying.js L165–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L165-L170) `<module>`; [sales_common.js L174–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L174-L179) `<module>`; [party.js L6–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L6-L7) `<module>`; [party.js L14–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L14-L117) `<module>`; [party.js L426–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L426-L447) `<module>`; [party.js L473–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L473-L477) `<module>`

---

<a id="e-ctl-trade-456"></a>

### E-CTL-TRADE-456 · Apply a party response

`defaulting` · trigger `client` · applies to buying and selling forms · confidence high

With returned details remember withholding category and group on the form and party on the document. Set returned values while suppressing address handlers. If an existing tax template disappears and recalculation is supported, retain only shipping-rule taxes and recalculate. Request price list application then refresh the form. On a new document reached from an Item with no item rows, append the preceding item through the model. No response data means no callback processing.

**Conditions**

- The party service returned details.

**Evidence** [buying.js L165–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L165-L170) `<module>`; [sales_common.js L174–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L174-L179) `<module>`; [party.js L117–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L117-L153) `<module>`; [party.js L162–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L162-L174) `<module>`

---

<a id="e-ctl-trade-457"></a>

### E-CTL-TRADE-457 · Handle address changes and tax categories

`defaulting` · trigger `client` · applies to buying and selling forms · confidence high

While applying party data skip display and address tax requests. Clear a removed address display, otherwise assign a truthy rendered result. For address events requesting taxes, require a tax table and identify the supplier for supplier billing, the quotation party when specified, otherwise customer. Submit billing and shipping links and the POS profile only for POS. On success set a different tax category through the form or refresh the tax template directly for an unchanged category. Start with a selected customer or supplier category, then POS profile if absent. A populated category on the shipping address overrides it only when Accounts Settings selects Shipping Address, otherwise use the billing address for the override. Return a string.

**Conditions**

- Address handlers run outside a party update. Tax processing requires tax metadata.

**Settings**

- Accounts Settings `determine_address_tax_category_from` chooses the override address.

**Refused when**

- Clear the edited address and request a party if no customer, supplier, lead or named party is set.
- Clear the edited address and request a date if neither transaction nor posting date is set.
- Deny a customer or supplier category lookup without select permission.

**Evidence** [buying.js L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L201-L213) `<module>`; [buying.js L347–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L347-L380) `<module>`; [sales_common.js L181–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L181-L203) `<module>`; [party.js L176–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L176-L202) `<module>`; [party.js L204–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L204-L264) `<module>`; [party.js L449–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L449-L457) `<module>`; [party.js L473–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L473-L477) `<module>`; [party.py L836–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L836-L857) `get_address_tax_category`; [party.py L860–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L860-L869) `get_party_tax_category`

---

<a id="e-ctl-trade-458"></a>

### E-CTL-TRADE-458 · Refresh the party tax template

`defaulting` · trigger `client` · applies to buying and selling forms · confidence high

Skip when the tax table is unsupported. Prefer lead, then customer outside Purchase Order, then supplier, then quotation party. Request the tax template with party, posting or transaction date, company, customer and supplier groups and category. Pass supplier and dispatch addresses for suppliers and customer and shipping addresses otherwise. Set `taxes_and_charges` only for a populated response. Use the supplier group from the supplier when missing. Add address-based tax details. Customers, leads, prospects and CRM deals select sales taxes, the latter three with no customer identifier. Other parties select purchase taxes.

**Conditions**

- The address category remains unchanged or the form invokes tax selection.

**Refused when**

- Without company clear the triggering field and require company selection.
- Without a party clear the triggering field and require a party.
- Without a posting or transaction date clear the triggering field and require a date.

**Evidence** [buying.js L207–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/buying.js#L207-L212) `<module>`; [sales_common.js L183–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L183-L188) `<module>`; [party.js L254–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L254-L264) `<module>`; [party.js L266–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L266-L342) `<module>`; [party.js L473–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L473-L477) `<module>`; [party.py L873–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L873-L923) `set_taxes`

---

<a id="e-ctl-trade-459"></a>

### E-CTL-TRADE-459 · Save an opportunity loss

`state` · trigger `client` · applies to Opportunity, Quotation · confidence high

Use the active quotation test of [E-CTL-TRADE-236](/kb/rules/e-ctl-trade-2/#e-ctl-trade-236). With no active quotation and at least one reason, set Lost, replace the reasons and competitors and change the detailed reason only when supplied. Save the opportunity.

**Conditions**

- A user declares an Opportunity lost.

**Refused when**

- An active quotation prevents declaring the opportunity lost.
- Without reasons the user must select at least one.

**Evidence** [sales_common.js L667–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L667-L686) `<module>`; [opportunity.py L406–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L406-L427) `Opportunity.declare_enquiry_lost`

---

<a id="e-ctl-trade-460"></a>

### E-CTL-TRADE-460 · Save a quotation loss

`state` · trigger `client` · applies to Opportunity, Quotation · confidence high

Require write permission and a submitted quotation with neither partial nor full orders under [E-CTL-TRADE-237](/kb/rules/e-ctl-trade-2/#e-ctl-trade-237). Read accessible Quotation Lost Reason names. Persist Lost and any supplied detail. Append each validated reason and supplied competitor to existing children. Request opportunity and lead updates before saving.

**Conditions**

- A user declares a Quotation lost.

**Refused when**

- Deny the change without write access.
- Reject an unsubmitted quotation and require submission.
- Require at least one reason.
- Reject an unlisted reason and ask for its creation.
- An existing partial or complete sales order prevents loss.

**Evidence** [sales_common.js L667–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L667-L686) `<module>`; [quotation.py L301–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L301-L338) `Quotation.declare_enquiry_lost`

---

<a id="e-ctl-trade-461"></a>

### E-CTL-TRADE-461 · Search blanket orders

`defaulting` · trigger `client` · applies to all transactions · confidence high

Resolve a quotation customer directly or look up one customer by originating Lead, Prospect or CRM Deal. Require a permitted submitted blanket with matching type, party, company, item, name containing search text and currency when supplied. With read permission use the child item filter. Otherwise collect distinct Blanket Order parent names for the item first, using a blank sentinel for none. Return a page grouped by name with type and end date, without date range or remaining quantity tests.

**Conditions**

- The blanket order field is present.

**Evidence** [transaction.js L325–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L325-L341) `<module>`; [queries.py L768–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L768-L805) `get_blanket_orders`; [quotation.py L684–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L684-L695) `get_existing_customer_name`

---

<a id="e-ctl-trade-462"></a>

### E-CTL-TRADE-462 · Authorize the browser valuation request

`permission` · trigger `client` · applies to all transactions · confidence high

Require Item select access for the supplied item or at type level without a code. With a warehouse, enforce only populated warehouse grants without a document scope when such grants exist. Check the supplied company and the warehouse company independently against the user's Item company restrictions. Missing companies and empty restriction lists bypass those tests.

**Conditions**

- Internal pricing requests the public valuation service.

**Refused when**

- Without Item selection permission deny the lookup.
- Reject a warehouse outside the unscoped grant list.
- Reject a restricted company outside the permitted set, including the warehouse company.

**Evidence** [transaction.js L1060–1098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1060-L1098) `<module>`; [utils.py L376–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L376-L412) `get_incoming_rate`; [utils.py L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L99-L108) `check_company`

---

<a id="e-ctl-trade-463"></a>

### E-CTL-TRADE-463 · Resolve the invoice party account

`defaulting` · trigger `client` · applies to all transactions · confidence high

For a named customer or supplier take one Party Account by parent type, name and company, trying party then group then company receivable or payable default. For this party type, party and company read one active submitted GL currency without ordering. On a currency conflict or missing account with that currency present, use a separately selected active submitted GL account with the same filters. If still absent use the company default for the Party Type account type. Check access to a resolved account, using select for select-only users and read otherwise.

**Conditions**

- The company handler requests a party account under [E-CTL-TRADE-326](/kb/rules/e-ctl-trade-3/#e-ctl-trade-326).

**Refused when**

- A missing party type blocks lookup and requires the type.
- A missing company blocks lookup and requires a company.
- Insufficient access to the resolved account causes a permission error.

**Evidence** [transaction.js L1365–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1365-L1396) `<module>`; [party.py L503–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L524) `get_party_account`; [party.py L527–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L527-L567) `find_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`; [party.py L596–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L596-L610) `get_party_account_from_settings`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L645–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L645-L666) `get_party_gle_account`

---

<a id="e-ctl-trade-464"></a>

### E-CTL-TRADE-464 · Advance the invoice due date through successive terms

`calculation` · trigger `client` · applies to all transactions · confidence high

Start with bill date or posting date for a named party. Look for payment terms on customer or supplier, then the corresponding group, then company. Without a template the supplier path also retries its group. For each template row in order calculate from the running due date. Add credit days directly for invoice-day terms, add them to that month's end for month-end day terms, otherwise take month end after adding credit months. Keep the later of the previous and calculated dates after each row. Without terms keep the starting date.

**Conditions**

- An invoice with the corresponding party requests a due date after a posting date change.

**Evidence** [transaction.js L1434–1457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1434-L1457) `<module>`; [party.py L757–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L757-L775) `get_due_date`; [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`; [party.py L927–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L927-L950) `get_payment_terms_template`

---

<a id="e-ctl-trade-465"></a>

### E-CTL-TRADE-465 · Populate installment amounts and dates

`calculation` · trigger `client` · applies to all transactions · confidence high

Require template read access and process its rows in table order. A separately selected term requires select access. For a template row include its term identifier. Copy description, invoice portion, discount type and value, payment mode, credit fields, discount validity and both date bases. Multiply numeric portion by each numeric total independently and divide by 100 without rounding. Initialize both outstanding amounts to those payments. From bill date or posting date compute due date by adding integer days directly or from month end, or taking month end after adding credit months. For a nonzero discount use its own basis and integer validity in the same way, else clear the discount date. A due date earlier than the starting date is raised to the starting date. An unknown basis produces no due date; the comparison then treats the empty value as the current day, so the starting date is filled in only when it lies after today, and otherwise the due date stays empty. With no date skip date assignments.

**Conditions**

- A template or individual payment term is requested under [E-CTL-TRADE-370](/kb/rules/e-ctl-trade-4/#e-ctl-trade-370) or [E-CTL-TRADE-371](/kb/rules/e-ctl-trade-4/#e-ctl-trade-371).

**Refused when**

- Deny an unreadable template.
- Refuse a blank or inaccessible named term.
- Refuse a term object lacking a payment term attribute.

**Formula**

`payment_amount` and `base_payment_amount` equal `invoice_portion` times the respective total divided by 100.

**Evidence** [transaction.js L3305–3337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3305-L3337) `<module>`; [transaction.js L3339–3378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3339-L3378) `<module>`; [accounts_controller.py L4395–4409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4395-L4409) `get_payment_terms`; [accounts_controller.py L4412–4425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4412-L4425) `_get_payment_terms`; [accounts_controller.py L4429–4476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4429-L4476) `get_payment_term_details`; [accounts_controller.py L4479–4488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4479-L4488) `get_due_date`; [accounts_controller.py L4491–4500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4491-L4500) `get_discount_date`; [data.py L119–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L133) `getdate`

---

<a id="e-ctl-trade-466"></a>

### E-CTL-TRADE-466 · Select a stored currency quote

`integration` · trigger `client` · applies to all transactions · confidence high

After validating currencies return one for identical currencies. Otherwise select one Currency Exchange in the requested direction dated through the requested day. When stale rates are disallowed require a date strictly after that day less the configured stale days. Require the requested buying or selling flag when specified. Sort newest date first, then opposite flag ascending for a specified side, then descending name. Accept even zero for a matching direct record. Only without a record try swapped currencies and opposite side and invert a nonzero result. Without either quote, disabled Currency Exchange Settings returns zero before pegging or provider access.

**Conditions**

- Date and both currency identifiers are provided.

**Settings**

- Accounts Settings `allow_stale` bypasses the `stale_days` cutoff. Currency Exchange Settings `disabled` suppresses further lookup.

**Refused when**

- Reject a nonstring or nonexistent currency and identify it.
- Reject an invalid transaction date.

**Evidence** [transaction.js L1734–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1734-L1766) `<module>`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [utils.py L101–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L138) `get_exchange_rate`

---

<a id="e-ctl-trade-467"></a>

### E-CTL-TRADE-467 · Resolve pegged currencies and provider rates

`integration` · trigger `client` · applies to all transactions · confidence high

If pegging is enabled, map each Pegged Currencies child by source to base currency and numeric ratio. For two pegged currencies divide the target ratio by the source ratio and multiply by the dated base-to-base quote without side when bases differ. A source pegged directly to the target returns its ratio, the opposite case its reciprocal. If no truthy result, check the date and currency pair cache. A cache miss requires a system user. Request configured parameters with pegged bases substituted and a timeout defaulting to 10 seconds. Traverse the configured result keys and cache a positive finite nonboolean numeric quote for 21600 seconds. Validate cached values too, then multiply by target peg ratio and divide by source ratio where applicable. Propagate permission failures. Other provider failures log and request a manual quote, returning zero.

**Conditions**

- Stored quotes failed and Currency Exchange Settings permits lookup.

**Settings**

- Accounts Settings `allow_pegged_currencies_exchange_rates` enables peg resolution.
- Site `currency_exchange_request_timeout` controls provider timeout.

**Refused when**

- A nonsystem user cannot fetch an uncached provider rate.
- An invalid or failed provider result prompts for a manual exchange record.

**Edge cases**

- The two direct-peg cases return the ratio from the pegged currency to its base, and its reciprocal the other way. The two-pegged formula instead treats the ratio as units of the pegged currency per unit of base, so under that reading the direct results are inverted.

**Porting notes**

- Confirm the intended meaning of `pegged_exchange_rate` and use one orientation in every branch.

**Open questions**

- Whether the orientation of the direct-peg branches is intended cannot be told from the cited functions.

**Evidence** [transaction.js L1734–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1734-L1766) `<module>`; [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`; [utils.py L35–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L35-L63) `get_pegged_rate`; [utils.py L136–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L210) `get_exchange_rate`; [utils.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L213-L218) `format_ces_api`

---

<a id="e-ctl-trade-468"></a>

### E-CTL-TRADE-468 · Allocate retrieved advances

`integration` · trigger `client` · applies to all transactions · confidence high

Unless permissions are bypassed require both Payment Entry and Journal Entry read access. Clear advances first and stop on document returns. When party account currency equals company currency use base rounded total or base grand total less base write-off. Otherwise use the transaction equivalents. In result order append each advance with reference type, name and row, remarks, full amount, exchange rate and posting date for differences. Allocate the lesser of the remaining amount and this advance with no zero floor or early exit. Use a populated paid-from account, overwritten by paid-to if present.

**Conditions**

- The form invokes advance retrieval under [E-CTL-TRADE-365](/kb/rules/e-ctl-trade-4/#e-ctl-trade-365).

**Refused when**

- Deny manual retrieval without read access to both voucher types unless permissions are ignored.

**Evidence** [transaction.js L2974–2986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2974-L2986) `<module>`; [accounts_controller.py L1906–1921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1906-L1921) `AccountsController.set_advances`; [accounts_controller.py L1923–1954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1954) `AccountsController._set_advances`; [accounts_controller.py L1956–1963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1956-L1963) `AccountsController.get_amount_to_allocate`

---

<a id="e-ctl-trade-469"></a>

### E-CTL-TRADE-469 · Select journal advances before payments

`integration` · trigger `client` · applies to all transactions · confidence high

Sales and POS invoices use customer, debit account, sales orders and positive account-currency credits. Other callers use supplier, credit account, purchase orders and positive account-currency debits. Validate any invoice party account against company and also include the resolved party account. Select matching advance rows on submitted journals by account, party type and party in posting date order. Include blank or null references unless `only_include_allocated_payments` is enabled and include references to distinct orders linked by invoice items. If neither branch is enabled, no journal reference restriction is added.

**Conditions**

- The invoice requests advances outside returns.

**Refused when**

- Reject a populated account that is not a string naming an account of the invoice company and identify that account.

**Evidence** [transaction.js L2974–2986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2974-L2986) `<module>`; [accounts_controller.py L1923–1930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1923-L1930) `AccountsController._set_advances`; [accounts_controller.py L1965–2013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1965-L2013) `AccountsController.get_advance_entries`; [accounts_controller.py L2015–2030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2015-L2030) `AccountsController.validate_party_account_company`; [accounts_controller.py L4120–4175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4120-L4175) `get_advance_journal_entries`

---

<a id="e-ctl-trade-470"></a>

### E-CTL-TRADE-470 · Collect advance payment entries

`integration` · trigger `client` · applies to all transactions · confidence high

After journals, in the default regional implementation select submitted payments by party and type, Receive for receivables and Pay otherwise. Match paid-from for receipts or paid-to for payments against invoice or resolved party accounts. Also accept the advance account for separately booked advances, resolving it by party, group then company received or paid default with account permission checks. Use source exchange rate for receipts and target for payments. For linked orders take allocations by order type and name first. Unless only allocated payments are requested then take positive unallocated balances separately. Both reads order by posting date without a limit or additional company filter here.

**Conditions**

- The invoice requests advances outside returns.

**Evidence** [transaction.js L2974–2986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2974-L2986) `<module>`; [accounts_controller.py L1965–2013](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1965-L2013) `AccountsController.get_advance_entries`; [accounts_controller.py L4179–4180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4179-L4180) `get_advance_payment_entries_for_regional`; [accounts_controller.py L4183–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4237) `get_advance_payment_entries`; [accounts_controller.py L4240–4335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4240-L4335) `get_common_query`; [party.py L503–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L524) `get_party_account`; [party.py L579–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L579-L593) `get_party_advance_account`

---

<a id="e-ctl-trade-471"></a>

### E-CTL-TRADE-471 · Validate and copy tax templates

`defaulting` · trigger `client` · applies to all transactions · confidence high

Default loading without company returns an empty result. Otherwise a selected template already belonging to that company produces no replacement. Take one default for the company without explicit ordering or a disabled filter. Both default and explicit retrieval require select access to a returned template. Only Sales Taxes and Charges Template and Purchase Taxes and Charges Template qualify. Copy their tax rows in order removing framework default and child linkage fields. A missing template produces no rows.

**Conditions**

- A default or explicit charge template lookup is requested.

**Refused when**

- Reject any other master type as an invalid tax source.
- Reject a default or selected template the caller cannot select.

**Evidence** [transaction.js L703–749](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L703-L749) `<module>`; [transaction.js L2743–2779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2743-L2779) `<module>`; [accounts_controller.py L3892–3892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3892-L3892) `<module>`; [accounts_controller.py L3895–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3895-L3902) `validate_tax_master`; [accounts_controller.py L3906–3910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3906-L3910) `get_default_taxes_and_charges`; [accounts_controller.py L3913–3929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3913-L3929) `_get_default_taxes_and_charges`; [accounts_controller.py L3933–3936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3933-L3936) `get_taxes_and_charges`; [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`; [party.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L135-L136) `get_default_tax_template`

---

<a id="e-ctl-trade-472"></a>

### E-CTL-TRADE-472 · Resolve the effective item tax template

`defaulting` · trigger `client` · applies to all transactions · confidence high

Check item taxes first then each group up to the root until a template is selected. At each level use enabled same-company templates effective by bill date, then posting date, then transaction date, treating an undated start as earliest. A zero maximum ignores the lower limit too. Otherwise require numeric base net rate within both inclusive bounds. Sort descending by effective date then whether the maximum is positive. Retain all highest-priority ties per parent type, parent and string category. Keep an existing template if among category matches, or among retained rows when there are no category matches. Otherwise use the first category match or continue to the next group. No result means no template.

**Conditions**

- A rate edit requests a template for a coded row.

**Refused when**

- Without a supplied item, reject a missing or nonstring code and require an item.

**Evidence** [transaction.js L105–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L105-L124) `<module>`; [get_item_details.py L963–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L963-L997) `get_item_tax_template`; [get_item_details.py L1000–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1000-L1008) `_get_item_tax_template_from_item_group`; [get_item_details.py L1012–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1012-L1047) `_get_item_tax_template`; [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1068–1077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1068-L1077) `get_latest_item_taxes`; [get_item_details.py L1080–1081](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1080-L1081) `get_item_tax_priority`; [get_item_details.py L1084–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1084-L1085) `get_item_tax_valid_from`; [get_item_details.py L1089–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1089-L1103) `is_within_valid_range`

---

<a id="e-ctl-trade-473"></a>

### E-CTL-TRADE-473 · Build an item tax rate map

`calculation` · trigger `client` · applies to all transactions · confidence high

Require select permission for any named template. Start with account and rate from document taxes except rows inserted by an item template. Overlay template accounts belonging to the document company with their rates or the not-applicable marker. Later values replace earlier ones for the same account. Return the serialized mapping for these requests, including the document-only mapping when no template was provided.

**Conditions**

- The form requests a rate map for a selected or blank template.

**Refused when**

- A named template without select access prevents loading its rates.

**Evidence** [transaction.js L2838–2875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2838-L2875) `<module>`; [transaction.js L2883–2897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2883-L2897) `<module>`; [get_item_details.py L1107–1111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1107-L1111) `get_item_tax_map`; [get_item_details.py L1114–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1114-L1129) `_get_item_tax_map`

---

<a id="e-ctl-trade-474"></a>

### E-CTL-TRADE-474 · Add missing item tax heads

`defaulting` · trigger `client` · applies to all transactions · confidence high

With a supplied map and the insertion default enabled, parse string maps before use. Ignore accounts marked not applicable and accounts already in taxes. Append other accounts once as On Net Total with zero rate and mark `set_by_item_tax_template` true. Do not replace existing rates or remove rows.

**Conditions**

- The item selection or template change supplies tax rates and automatic insertion is enabled.

**Settings**

- The `add_taxes_from_item_tax_template` default enables insertion.

**Evidence** [transaction.js L889–895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L889-L895) `<module>`; [transaction.js L2820–2831](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2820-L2831) `<module>`; [transaction.js L2892–2897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2892-L2897) `<module>`; [taxes_and_totals.js L535–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L535-L558) `<module>`

---

<a id="e-ctl-trade-475"></a>

### E-CTL-TRADE-475 · List available batches across tracking formats

`validation` · trigger `client` · applies to all transactions · confidence high

Require Item selection permission and select access to a specified warehouse. Otherwise use the permitted warehouse list if narrower than all warehouses, exiting for none. Read separate pages of up to 300 groups each at the same offset without explicit sorting from active ledger rows and their bundle entries. Match item, ledger warehouse restrictions, enabled batch, unexpired or undated at posting date and text in name or search fields. The form passes no posting time so neither ledger query imposes a posting cutoff. Group direct units by batch and ledger warehouse, bundle units by batch and entry warehouse. Keep nonzero sums, merge by batch in first-seen order adding quantities and retaining first metadata, then keep positive totals.

**Conditions**

- The picker uses the custom batch query outside Purchase Receipt and stock-updating Purchase Invoice.

**Refused when**

- Without Item select permission refuse the query.
- A selected warehouse requires select permission.

**Evidence** [transaction.js L3262–3279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3262-L3279) `<module>`; [queries.py L548–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L548-L573) `get_batch_no`; [queries.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L595-L609) `get_filterd_batches`; [queries.py L612–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L612-L668) `get_batches_from_stock_ledger_entries`; [queries.py L671–732](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L671-L732) `get_batches_from_serial_and_batch_bundle`

---

<a id="e-ctl-trade-476"></a>

### E-CTL-TRADE-476 · Filter and save requested inspections

`automation` · trigger `client` · applies to Quality Inspection · confidence high

The service returns Stock Entry rows unchanged and no rows for unsupported types. For receipts including subcontracting and purchase invoices use the purchase inspection flag, for deliveries and sales invoices the delivery flag. Keep matching items in input order unless submitted with inspection after transaction allowed, which admits all. After the client filters and selects rows save one Quality Inspection per selected row with current user, company, direction, voucher type and name, child reference, code, description, numeric sample, first newline-separated serial or null and batch. Return created names in order.

**Conditions**

- The user requests inspection selection and then submits checked rows.

**Settings**

- Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery` admits all rows on submitted supported transactions.

**Refused when**

- Reject a numeric sample exceeding numeric accepted quantity and show the item and both quantities.

**Evidence** [transaction.js L3125–3152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3125-L3152) `<module>`; [transaction.js L3156–3209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3156-L3209) `<module>`; [stock_controller.py L3106–3141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3106-L3141) `check_item_quality_inspection`; [stock_controller.py L3145–3183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3145-L3183) `make_quality_inspections`

---

<a id="e-ctl-trade-477"></a>

### E-CTL-TRADE-477 · Authorize pricing context

`permission` · trigger `client` · applies to all transactions · confidence high

Accept Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, BOM, Request for Quotation and Opportunity only. Require document access for an existing string name, otherwise type access. Clear the supplied transaction side and check select access for each existing customer or supplier. Except BOM, choose selling list metadata before buying. Each distinct populated list must match that side, or belong to a readable submitted same-type return source with the same party and list, or the relevant master party must be internal. The return exception requires a flagged return, a supported link and a string original.

**Conditions**

- The form requests list application, batch pricing or blanket details.

**Refused when**

- Reject an unsupported transaction type.
- Refuse inaccessible transactions.
- Deny selection of an inaccessible existing party.
- Reject a supplied list when there is no applicable side or the list fails its side checks.

**Evidence** [transaction.js L2592–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2592-L2597) `<module>`; [transaction.js L2195–2201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2195-L2201) `<module>`; [transaction.js L3391–3406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3391-L3406) `<module>`; [get_item_details.py L1998–2000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1998-L2000) `apply_price_list`; [get_item_details.py L1589–1592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1589-L1592) `get_batch_based_item_price`; [get_item_details.py L2212–2214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2212-L2214) `get_blanket_order_details`; [pricing_rule.py L17–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L17-L36) `<module>`; [pricing_rule.py L921–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L921-L937) `validate_pricing_context`; [pricing_rule.py L940–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L940-L944) `validate_pricing_parties`; [pricing_rule.py L947–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L947-L963) `validate_pricing_price_lists`; [pricing_rule.py L966–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L966-L979) `fits_price_list_side`; [pricing_rule.py L982–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L982-L1003) `is_return_against_price_list`

---

<a id="e-ctl-trade-478"></a>

### E-CTL-TRADE-478 · Rank batch prices

`defaulting` · trigger `client` · applies to all transactions · confidence high

Require the exact batch, item and list. Accept blank or requested unit. If dated, require inclusive validity with null boundaries defaulting to 2000-01-01 and 2500-12-31. Allow matching customer, else matching supplier when no customer was supplied, or prices with both parties blank. Order descending by the relevant party if supplied, batch, validity start and unit. Take one row. Only if absent retry without party filtering. Return its list rate only for an exact unit match and a nonfree first request item. Otherwise return zero.

**Conditions**

- A batch change requests authorized item pricing.

**Evidence** [transaction.js L2183–2212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2183-L2212) `<module>`; [get_item_details.py L1479–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1479-L1496) `get_item_price`; [get_item_details.py L1535–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1535-L1572) `_get_item_price_query`; [get_item_details.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1575-L1585) `_order_item_prices`; [get_item_details.py L1595–1607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1595-L1607) `_get_batch_based_item_price`

---

<a id="e-ctl-trade-479"></a>

### E-CTL-TRADE-479 · Lock mapped prices to saved source rows

`integration` · trigger `client` · applies to all transactions · confidence high

With a document and the relevant rate lock enabled, bypass returns and internal parties representing the transaction company. Find the first item by child name, or use the context without a name. Use the first populated link in priority order. Purchase Order uses supplier quotation, Purchase Receipt uses order, Purchase Invoice uses order then receipt. Sales Order uses quotation, Delivery Note uses order then invoice and Sales Invoice uses order then delivery. An absent or unreadable source at that first populated link ends the search without locking. Otherwise copy the saved rate, list price or fallback rate, discounts, margin type and value and bypass pricing rules.

**Conditions**

- A mapped non-return document supplies a readable source under the relevant lock.

**Settings**

- Buying Settings `maintain_same_rate` and Selling Settings `maintain_same_sales_rate` control their respective locks.

**Evidence** [transaction.js L2399–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2399-L2425) `<module>`; [transaction.js L2592–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2592-L2597) `<module>`; [get_item_details.py L56–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L56-L72) `<module>`; [get_item_details.py L240–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L240-L241) `has_source_doc_permission`; [get_item_details.py L244–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L244-L276) `get_rate_locked_source_row`; [get_item_details.py L279–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L279-L290) `maintain_same_rate_enabled`; [get_item_details.py L293–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L293-L303) `lock_source_rate`; [get_item_details.py L2063–2086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2063-L2086) `apply_price_list_on_item`

---

<a id="e-ctl-trade-480"></a>

### E-CTL-TRADE-480 · Determine list currency and rate

`integration` · trigger `client` · applies to all transactions · confidence high

Without a list return no parent details. Otherwise obtain list currency and unit independence, choosing sale or purchase exchange direction by document type. For a missing rate or changed known list currency look up conversion to company currency on transaction date, keeping the old rate if lookup fails. If still absent when list and transaction currencies match, use transaction conversion. Return numeric list conversion including zero. Merge this into the context before each row, keeping the normalized transaction side. Only truthy row responses enter the browser response.

**Conditions**

- The price list handler passes the request guards.

**Evidence** [transaction.js L2584–2618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2584-L2618) `<module>`; [get_item_details.py L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L48) `<module>`; [get_item_details.py L2029–2060](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2029-L2060) `_apply_price_list`; [get_item_details.py L2089–2125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2089-L2125) `get_price_list_currency_and_exchange_rate`

---

<a id="e-ctl-trade-481"></a>

### E-CTL-TRADE-481 · Select an item price and packing increment

`integration` · trigger `client` · applies to all transactions · confidence high

Try the item then its variant template only on a null result. Use the filters and descending order of [E-CTL-TRADE-478](/kb/rules/e-ctl-trade-4/#e-ctl-trade-478) allowing a blank batch as well as the requested one. Read all matches. With matches and truthy requested units take the first without a packing increment or with a nonzero numeric quantity exactly divisible by that increment. If this yields no party price for a named party in a different unit, prefer a fitting party price in stock units. Test the converted quantity rounded to child stock quantity precision, falling back to Item Price packing precision. Only when the original query found no rows, optionally retry ignoring party if requested, then try a different stock unit if still missing, taking one without a packing test. For a different price unit multiply by the numeric factor unless the list is unit independent. When the first query does find rows but the requested quantity is zero or missing, none of them is selected and no price is returned.

**Conditions**

- A nonlocked row requests a price.

**Edge cases**

- A zero requested quantity yields no price even though matching Item Price records exist.

**Evidence** [transaction.js L2399–2425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2399-L2425) `<module>`; [transaction.js L2592–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2592-L2597) `<module>`; [get_item_details.py L1347–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1347-L1352) `get_item_or_template_rate`; [get_item_details.py L1479–1496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1479-L1496) `get_item_price`; [get_item_details.py L1535–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1535-L1572) `_get_item_price_query`; [get_item_details.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1575-L1585) `_order_item_prices`; [get_item_details.py L1611–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1611-L1658) `get_price_list_rate_for`; [get_item_details.py L1661–1669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1661-L1669) `get_party_price_in_stock_uom`; [get_item_details.py L1672–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1672-L1684) `get_stock_qty_precision`; [get_item_details.py L1687–1688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1687-L1688) `is_party_price`; [get_item_details.py L1691–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1691-L1699) `get_prices_fitting_packing_unit`

---

<a id="e-ctl-trade-482"></a>

### E-CTL-TRADE-482 · Convert list prices into transaction currency

`integration` · trigger `client` · applies to all transactions · confidence high

Resolve a false factor through [E-CTL-TRADE-413](/kb/rules/e-ctl-trade-4/#e-ctl-trade-413) and compute stock units without rounding. Outside source locks, a selected list with missing exchange and an available price skips the entire row. With missing exchange and no price only pricing rules remain. Otherwise for currency-bearing transactions default a missing domestic rate to one and recheck foreign parity unless ignored, retaining one if lookup fails. Validate and round transaction conversion at field precision. Once priced validate the list currency and rate and round the latter when supported. Convert the price without further rounding. For zero converted buying prices outside internal suppliers and with purchase history enabled, request last purchase details before applying pricing rules.

**Conditions**

- List application receives an item without a locked rate.

**Settings**

- Buying Settings `disable_last_purchase_rate` prevents the buying history fallback.

**Refused when**

- Reject missing document conversion and require the exchange rate.
- Require a selected list currency when converting a list price.
- Reject missing list conversion and request a currency exchange record.

**Edge cases**

- When the purchase history fallback brings a discount amount, the context is flagged with `has_last_purchase_discount`, so that a later Rate pricing rule replacing the list rate drops that carried discount.

**Formula**

Transaction list rate equals list amount × rounded list conversion / rounded document conversion.

**Evidence** [transaction.js L2592–2618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2592-L2618) `<module>`; [get_item_details.py L2063–2086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2063-L2086) `apply_price_list_on_item`; [get_item_details.py L1292–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1292-L1344) `get_price_list_rate`; [get_item_details.py L1721–1744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1721-L1744) `validate_conversion_rate`; [get_item_details.py L1747–1764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1747-L1764) `validate_price_list_conversion_rate`; [accounts_controller.py L3962–3972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3962-L3972) `validate_conversion_rate`

---

<a id="e-ctl-trade-483"></a>

### E-CTL-TRADE-483 · Maintain stock unit item prices

`integration` · trigger `client` · applies to all transactions · confidence high

Price lookup can request a write for an absent price or when updating is enabled. Require a list, truthy context rate, external parties, matching list and document currencies, auto-insertion and Item Price write permission. Match by item, list, currency and stock unit, allowing blank or matching customer, supplier and batch. Sort descending by these three fields, then dated starts before null, newest validity start then newest creation. Prefer the first valid inclusive interval at posting date, transaction date, posting timestamp or today, otherwise the first candidate. An existing candidate requires updates enabled and a changed nonzero stock unit rate. Update a valid candidate or insert a new price starting that day if invalid or absent. Alert after writing.

**Conditions**

- The pricing context supplies a rate and meets all currency, party, setting and write-access guards.

**Settings**

- Stock Settings `auto_insert_price_list_rate_if_missing` gates writes, `update_existing_price_list_rate` permits changes and `update_price_list_based_on` chooses the rate.

**Edge cases**

- A newly inserted price record carries only price list, item, currency, rate, stock unit and `valid_from`. It gets no customer, supplier or batch, even when the replaced candidate or the context was specific to one.

**Formula**

Use transaction rate unless configured for list rate, which falls back to transaction rate only without a candidate. Divide by factor when truthy.

**Evidence** [transaction.js L2592–2597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2592-L2597) `<module>`; [get_item_details.py L1312–1321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1312-L1321) `get_price_list_rate`; [get_item_details.py L1355–1376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1355-L1376) `get_item_prices_to_auto_update`; [get_item_details.py L1379–1472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1379-L1472) `insert_item_price`; [get_item_details.py L1475–1476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1475-L1476) `_get_stock_uom_rate`

---

<a id="e-ctl-trade-484"></a>

### E-CTL-TRADE-484 · Reset recognized rule effects

`state` · trigger `client` · applies to all transactions · confidence high

Validate each supplied parent context and process only rows with pricing rules for bulk removal. Skip missing rule records. For price rules based on rate or either discount reset both discounts and use supplied list rate or zero. For percentage or fixed margins zero the margin and clear its type. For product rules with enforced free units mark the same or specified free code for removal. Mixed or cross-item rules set the normalized target field and comma-separated affected values. Finally clear pricing rules and flag removal even when no referenced rule survived.

**Conditions**

- An individual or bulk pricing reset reaches the server.

**Evidence** [transaction.js L2277–2291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2277-L2291) `<module>`; [transaction.js L2297–2328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L2297-L2328) `<module>`; [pricing_rule.py L854–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L854-L858) `remove_pricing_rule_for_item`; [pricing_rule.py L861–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L861-L900) `reset_pricing_rule_details`; [pricing_rule.py L904–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L904-L918) `remove_pricing_rules`

---

<a id="e-ctl-trade-485"></a>

### E-CTL-TRADE-485 · Match whole-document budgets

`validation` · trigger `called-by:BuyingController.validate_budget` · applies to buying transactions · confidence high

Use transaction date even for material requests and derive the fiscal year from it. Fetch submitted company budgets whose inclusive dates contain it. Build keys by normalized dimension field, value and account, expanding tree groups to all nodes within their inclusive tree bounds. Later rows replace duplicate budget keys without explicit query ordering. Group purchase order or material request items by each populated accounting dimension, project and cost center and expense account. Check just intersecting keys. Sum each matched budget’s distribution amounts starting on or before transaction date for its accumulated monthly limit, defaulting to zero.

**Conditions**

- The legacy controller is off and [E-CTL-TRADE-081](/kb/rules/e-ctl-trade-1/#e-ctl-trade-081) requests validation.

**Evidence** [buying_controller.py L1907–1929](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1907-L1929) `BuyingController.validate_budget`; [budget_controller.py L19–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L19-L41) `BudgetValidation.__init__`; [budget_controller.py L48–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L48-L91) `BudgetValidation.build_validation_map`; [budget_controller.py L116–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L116-L120) `BudgetValidation.get_child_nodes`; [budget_controller.py L126–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L126-L143) `BudgetValidation.build_budget_keys`; [budget_controller.py L149–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L149-L166) `BudgetValidation.build_item_keys`; [budget_controller.py L168–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L168-L177) `BudgetValidation.get_dimensions`; [budget_controller.py L179–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L179-L223) `BudgetValidation.get_budget_records`; [budget.py L877–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L877-L893) `get_accumulated_monthly_budget`

---
