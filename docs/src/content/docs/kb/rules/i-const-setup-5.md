---
title: "I-CONST-SETUP: rules 481 to 555"
description: "Rule catalogue for GST constants, custom fields, setup and shared utilities, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [GST constants, custom fields, setup and shared utilities](/kb/india-gst/i-const-setup/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-const-setup-481"></a>

### I-CONST-SETUP-481 · Purchase reverse charge lock

`state` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

On refresh, category, scope, reverse charge, item or HSN change and line removal lock reverse charge for Overseas or SEZ with any nonblank HSN not starting 99, irrespective of quantity. Clear a checked flag only in that goods case on drafts. Independently lock out-of-scope transactions except Opening Entry. Otherwise unlock.

**Conditions**

- Opening entries can still be locked by imported goods. Submitted values are not cleared.

**Evidence** [purchase_invoice.js L25–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L25-L37) `<module>`; [purchase_invoice.js L61–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L61-L64) `<module>`; [purchase_invoice.js L125–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L125-L179) `<module>`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-482"></a>

### I-CONST-SETUP-482 · Purchase creation shortcuts

`automation` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

On refresh annotate `bill_no` when `reconciliation_status` exists, using green for reconciled, red for unreconciled, grey for ignored or inapplicable and yellow for Match Found. The negated status comparison does not limit this display to submission. For submitted purchases offer mapped Bill of Entry creation only for `is_boe_applicable` with pending onload quantity. Offer the distribution dialog only for `is_isd_applicable` without the place-of-supply restriction, distribution percentage below 100 and create rights on ISD Distribution Invoice.

**Conditions**

- Creation requires docstatus 1 and the respective creation conditions.

**Evidence** [purchase_invoice.js L61–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L61-L99) `<module>`; [utils.js L518–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L518-L535) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-483"></a>

### I-CONST-SETUP-483 · Return to reconciliation

`automation` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Before save copy the form’s inward supply context onto the document if present. After submit with the same form context wait 2000 milliseconds then install an after-load callback and navigate to its source document. Only when that form has reconciliation tabs invoke `link_documents` with the source form, invoice name, inward supply name, Purchase Invoice type and false.

**Conditions**

- Absent inward supply skips both actions.

**Evidence** [purchase_invoice.js L101–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L101-L122) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-484"></a>

### I-CONST-SETUP-484 · Sales tax and status feedback

`validation` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

On refresh restrict waybill status options to Pending, Not Applicable and the current value if distinct. Add a red settings warning for clean in-scope invoices with company GSTIN, any Taxable or Zero-Rated line and no tax row bearing `gst_tax_type`. When the first line is Zero-Rated also require `is_export_with_gst`.

**Conditions**

- Dirty, excluded or unregistered-company invoices and invoices already showing tax components get no warning.

**Evidence** [sales_invoice.js L28–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L28-L34) `<module>`; [sales_invoice.js L56–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L56-L88) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-485"></a>

### I-CONST-SETUP-485 · Claim period menu

`calculation` · trigger `client` · applies to Purchase Invoice · India-specific · confidence high

Check GST Return Log access by [I-CONST-SETUP-025](/kb/rules/i-const-setup-1/#i-const-setup-025). Missing company GSTIN or posting date yields no options. Otherwise offer Deferred first then descending MMYYYY months inclusive, marking periods present in any Filed GSTR3B GST Return Log for this GSTIN without removing or reordering them. The posting fiscal year begins on the most recent April first including posting day. The deadline is November of the calendar year in which this fiscal year ends.

**Conditions**

- Only months between the bounds are included.

**Refused when**

- Denied registration scope prevents loading options.

**Formula**

Start = earlier of fiscal start and first day three months before posting month. End = earlier of current month end and deadline month end.

**Evidence** [purchase_invoice.js L22–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L22-L22) `<module>`; [utils.js L477–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L477-L509) `<module>`; [itc_claim.py L120–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L120-L156) `<module>`; [itc_claim.py L213–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L213-L248) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

**Tests cited** `TestITCClaim.test_get_itc_period_options`, `TestITCClaim.test_get_itc_period_options_empty_inputs`

---

<a id="i-const-setup-486"></a>

### I-CONST-SETUP-486 · Estimated tax form setup

`defaulting` · trigger `client` · applies to Stock Entry, Subcontracting Receipt, Subcontracting Order, Asset Movement · India-specific · confidence high

Filter tax templates by enabled status and company. For stock, asset and receipt restrict transporters to enabled transporter suppliers. Restrict enabled Indian addresses to both shipping links on stock, all four movement links on assets and supplier and shipping links on subcontracting receipts. On stock and assets bind each billing and shipping address change to its display field. Load the tax controller using assets for Asset Movement and items otherwise, with `account_head` choices restricted to non-group accounts of the document company. Use the transaction controller’s item template query. Without an item code the item template query filters only by company when present. With an item code it requests enabled templates for that code, `item_group` and `base_net_rate`, with `valid_from` on or before the first available transaction, bill or posting date. Include company and tax category when present.

**Conditions**

- The order and asset template filters read the company dynamically while stock and receipt capture it at setup.

**Evidence** [asset_movement.js L5–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L5-L31) `<module>`; [stock_entry.js L6–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L6-L47) `<module>`; [subcontracting_order.js L1–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_order.js#L1-L23) `<module>`; [subcontracting_receipt.js L5–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L5-L59) `<module>`; [taxes_controller.js L4–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L4-L52) `<module>`; [utils.js L732–758](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L732-L758) `<module>`; [transaction.js L3283–3302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3283-L3302) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-487"></a>

### I-CONST-SETUP-487 · Roundable estimated tax accounts

`defaulting` · trigger `client` · applies to Stock Entry, Subcontracting Receipt, Subcontracting Order, Asset Movement · India-specific · confidence high

At controller setup for a draft with company request regional rounding accounts with the document and an empty starting list. In India add [I-CONST-SETUP-052](/kb/rules/i-const-setup-1/#i-const-setup-052) accounts only for an Indian company with `round_off_gst_values` enabled and no truthy numeric `conversion_rate` different from one. Replace the shared browser list only on a truthy response.

**Conditions**

- Skip the request for non-drafts or missing company. Zero or missing conversion rate does not exclude rounding.

**Settings**

- GST Settings `round_off_gst_values` gates whole-unit tax rounding.
- GST Settings defaults component rounding off.

**Porting notes**

- Asynchronous completion may leave stale global account choices until the response.

**Evidence** [asset_movement.js L28–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L28-L31) `<module>`; [stock_entry.js L44–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L44-L48) `<module>`; [subcontracting_order.js L12–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_order.js#L12-L16) `<module>`; [subcontracting_receipt.js L56–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L56-L60) `<module>`; [taxes_controller.js L16–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L16-L37) `<module>`; [taxes_and_totals.py L1487–1497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1487-L1497) `<module>`; [transaction.py L785–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L785-L809) `<module>`; [hooks.py L380–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L380-L382) `<module>`; [gst_settings.json L107–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L107-L113) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-488"></a>

### I-CONST-SETUP-488 · Load tax rows and overrides

`state` · trigger `client` · applies to Stock Entry, Subcontracting Receipt, Subcontracting Order, Asset Movement · India-specific · confidence high

On a nonempty `taxes_and_charges` selection fetch template rows by the field’s target type and selected name. On success replace taxes, await rate population if rows exist, then recalculate. The rate service processes the supplied document without permission checks, narrowing items and taxes by optional row names. With tax accounts present, fetch all Item Tax Template Detail rates matching selected templates and accounts, last match per pair winning. For Actual force rate zero and initialize absent `item_wise_tax_rates` to an empty JSON map, otherwise clear the map when no selected items remain or update it by item name with the matching rate or tax row rate on a miss. Send the modified document back in response documents.

**Conditions**

- Blank template or failed fetch does not clear taxes. Existing Actual maps survive.

**Evidence** [asset_movement.js L64–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L64-L66) `<module>`; [stock_entry.js L116–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L116-L118) `<module>`; [subcontracting_order.js L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_order.js#L18-L23) `<module>`; [subcontracting_receipt.js L110–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L110-L115) `<module>`; [taxes_controller.js L63–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L63-L130) `<module>`; [taxes_controller.py L91–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L91-L99) `<module>`; [taxes_controller.py L126–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L126-L161) `<module>`; [taxes_controller.py L210–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L210-L258) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-489"></a>

### I-CONST-SETUP-489 · Edit estimated tax rows

`state` · trigger `client` · applies to Stock Entry, Subcontracting Receipt, Subcontracting Order, Asset Movement · India-specific · confidence high

On item template selection refresh rates for that item and on tax account change for that tax. Removing an item template replaces every untemplated item’s mapped value with each row’s rate. Recalculate after these events, direct tax amount changes and item removal. A rate edit on a blank or Actual charge zeros only its rate, otherwise update untemplated overrides in that row and recalculate. A charge type edit to blank or Actual zeros rate, resets the rate map and refreshes the table, otherwise reload that row’s rates and recalculate. Removing a tax recomputes only `total_taxes` from remaining amounts.

**Conditions**

- Server rate refresh is skipped without taxes.

**Evidence** [stock_entry.js L154–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L154-L154) `<module>`; [subcontracting_order.js L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_order.js#L23-L23) `<module>`; [subcontracting_receipt.js L115–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L115-L115) `<module>`; [asset_movement.js L97–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L97-L124) `<module>`; [taxes_controller.js L54–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L54-L61) `<module>`; [taxes_controller.js L86–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L86-L109) `<module>`; [taxes_controller.js L240–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L240-L292) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-490"></a>

### I-CONST-SETUP-490 · Movement taxable base

`calculation` · trigger `client` · applies to Stock Entry, Subcontracting Receipt, Subcontracting Order, Asset Movement · India-specific · confidence high

On quantity or item code change for stock and subcontracting rows, numerically coerce both factors, round the product to the named row precision under [I-CONST-SETUP-491](/kb/rules/i-const-setup-5/#i-const-setup-491), assign `taxable_value`, refresh items and recalculate taxes. For Stock Entry add the independently rounded `additional_taxable_value` after product rounding.

**Conditions**

- Use `basic_amount` precision for stock and amount precision for subcontracting.

**Edge cases**

- Only the qty and item_code handlers recompute the value: editing `basic_rate`, rate or `additional_taxable_value` alone leaves `taxable_value` as it was until quantity or item changes.

**Formula**

Stock = rounded `transfer_qty` × `basic_rate` product plus rounded `additional_taxable_value`. Subcontracting = rounded qty × rate product.

**Evidence** [stock_entry.js L154–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L154-L154) `<module>`; [subcontracting_order.js L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_order.js#L23-L23) `<module>`; [subcontracting_receipt.js L115–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L115-L115) `<module>`; [taxes_controller.js L132–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L132-L157) `<module>`; [taxes_controller.js L248–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L248-L256) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-491"></a>

### I-CONST-SETUP-491 · Browser numeric rounding

`calculation` · trigger `client` · applies to Stock Entry, Subcontracting Receipt, Subcontracting Order, Asset Movement · India-specific · confidence high

Coerce null or empty to zero. For nonnumbers stringify, keep only the final space-separated component if the first is nonnumeric, remove configured group separators, normalize decimal separator and parse a floating prefix or zero. Without decimal places specified stop there. Otherwise use field metadata precision or boot float precision without a current form, scale the magnitude and restore sign after integer rounding and unscaling. Legacy uses eight fixed decimals on the scaled magnitude before nearest rounding with half upward except even ties at false precision. Modern banker’s uses even ties within strictly less than epsilon of half when epsilon is below half, or exactly half otherwise. Commercial rounds magnitude plus epsilon with half upward, discarding epsilon at or above 0.25.

**Conditions**

- Modern and commercial paths preserve zero.

**Settings**

- Boot `rounding_method` defaults to legacy banker’s.

**Refused when**

- An unsupported rounding choice fails with a method error.

**Formula**

Scale = 10 raised to integer places. Epsilon = 2 raised to (base-two log of scaled magnitude minus 52).

**Evidence** [stock_entry.js L154–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L154-L154) `<module>`; [taxes_controller.js L132–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L132-L157) `<module>`; [number_format.js L8–46](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L46) `<module>`; [number_format.js L208–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L281) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-492"></a>

### I-CONST-SETUP-492 · Estimated taxes and running totals

`calculation` · trigger `client` · applies to Stock Entry, Subcontracting Receipt, Subcontracting Order, Asset Movement · India-specific · confidence high

Sum taxable values with false aggregate falling back to zero. Skip rows without charge type. For Actual coerce the entered amount without precision rounding. Otherwise parse the JSON rate map or empty map and sum per-item products, treating a false aggregate as zero. Round only computed amounts for accounts under [I-CONST-SETUP-487](/kb/rules/i-const-setup-5/#i-const-setup-487) to nearest whole unit with half toward positive infinity. Write each `tax_amount`, accumulate `total_taxes` and write each `base_total` as taxable sum plus running taxes, then write `base_grand_total` if present and refresh taxes.

**Conditions**

- A zero item override falls back to row rate. No currency conversion is performed.

**Edge cases**

- The `total_taxable_value` entry that Stock Entry passes in the field map is never read by this calculation, so the browser refreshes total taxes but not that total.

**Formula**

Per item = (qty for On Item Quantity, otherwise `taxable_value` / 100) × (truthy mapped rate or row rate). Grand total = taxable sum + `total_taxes`.

**Evidence** [asset_movement.js L118–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L118-L124) `<module>`; [stock_entry.js L116–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L116-L118) `<module>`; [subcontracting_order.js L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_order.js#L18-L23) `<module>`; [subcontracting_receipt.js L110–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L110-L115) `<module>`; [taxes_controller.js L159–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L159-L237) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`; [stock_entry.js L44–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L44-L48) `<module>`

---

<a id="i-const-setup-493"></a>

### I-CONST-SETUP-493 · Asset company address

`defaulting` · trigger `client` · applies to Asset Movement · India-specific · confidence high

On load and purpose changes label bill-to as company for Receipt and bill-from as company otherwise. On company or purpose changes only for a selected boot registered Indian company with `enable_api`, `enable_e_waybill` and `enable_e_waybill_from_asset_movement` clear both bill addresses, then set the company side to the first enabled linked address in descending primary flag order if returned.

**Conditions**

- A failed gate leaves both links unchanged. A lookup miss after clearing leaves them empty.

**Evidence** [asset_movement.js L28–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L28-L32) `<module>`; [asset_movement.js L55–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L55-L94) `<module>`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `<module>`; [utils.js L717–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L717-L730) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-494"></a>

### I-CONST-SETUP-494 · Asset taxable estimate

`calculation` · trigger `client` · applies to Asset Movement · India-specific · confidence high

On asset change for a boot registered Indian company set `taxable_value` to zero if cleared. Otherwise fetch the asset value without specifying a finance book, coerce to a browser float and assign. Without depreciation calculation the service uses the asset’s own floating `value_after_depreciation`. With depreciation use the first finance book row rounded at `net_purchase_amount` precision by [I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102). Value changes and removals recalculate estimated taxes.

**Conditions**

- Other companies skip the lookup and reset.

**Refused when**

- The lookup requires write permission on at least one of Asset Value Adjustment, Asset Capitalization or Asset Repair.
- It also requires select on the asset for select-only users or read otherwise.

**Formula**

Taxable estimate = returned value for one asset record.

**Evidence** [asset_movement.js L97–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L97-L124) `<module>`; [utils.js L717–721](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L717-L721) `<module>`; [asset.py L1592–1615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1592-L1615) `<module>`; [asset.py L989–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L989-L996) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-495"></a>

### I-CONST-SETUP-495 · Stock address synchronization

`defaulting` · trigger `client` · applies to Stock Entry · India-specific · confidence high

On load and supplier address edits use `supplier_address` for bill-from on Material Transfer returns and bill-to otherwise. Label the linked side as customer for Subcontracting Delivery or Return Raw Material to Customer and supplier otherwise. Map source and target warehouse address edits to ship-from and ship-to respectively. For drafts a populated source copies and locks the target with a matching label, while a blank unlocks and restores the generic label without clearing. Trigger bill-to on new loads. Company changes with a company for the two inward purposes or Send to Subcontractor assign its primary-first enabled default address to bill-from.

**Conditions**

- Skip source synchronization above draft status. Company lookup has no draft guard.

**Evidence** [stock_entry.js L44–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L44-L54) `<module>`; [stock_entry.js L77–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L77-L114) `<module>`; [stock_entry.js L139–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L139-L152) `<module>`; [stock_entry.js L169–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L169-L192) `<module>`; [utils.js L55–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L55-L76) `<module>`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-496"></a>

### I-CONST-SETUP-496 · Stock return references

`integration` · trigger `client` · applies to Stock Entry · India-specific · confidence high

Restrict manual choices to Stock Entry. Search submitted Send to Subcontractor records for the supplier and any distinct current item code, with the current subcontracting order or none and optional name substring. Group by name and return name, posting date and order. The fetch button instead lists submitted sends for the exact order and any current code grouped by name without supplier filter, and receives at most the first 20 because the browser list call applies that limit when none is given. Append only names absent from existing references and refresh.

**Conditions**

- The search query supplies no explicit ordering or result limit of its own; the fetch button is capped at 20 records.

**Edge cases**

- With more than 20 matching sends for one order, the button adds only the first 20; running it again fetches the same page, so the rest must be chosen by hand.

**Evidence** [stock_entry.js L28–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L28-L41) `<module>`; [stock_entry.js L120–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L120-L136) `<module>`; [stock_entry.js L156–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L156-L167) `<module>`; [subcontracting_transaction.py L352–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L352-L391) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`; [db.js L5–25](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/db.js#L5-L25) `<module>`

---

<a id="i-const-setup-497"></a>

### I-CONST-SETUP-497 · Receipt source references

`integration` · trigger `client` · applies to Subcontracting Receipt · India-specific · confidence high

Collect unique supplied raw material codes, received item codes and receipt line subcontracting orders. Offer only submitted sends to the subcontractor matching supplier and supplied code, or submitted Subcontracting Receipt returns matching supplier, received code and order. Manual searches allow name substring and allow stock orders either matching or unset. Group by name with posting date and additionally stock order, using permission-filtered lists without explicit order or page length. Automatic fetch requires matching orders on both paths and appends each returned type and name absent from the initial references by type. Refresh references only for a response.

**Conditions**

- The initial duplicate index is not extended as rows are appended.

**Evidence** [subcontracting_receipt.js L24–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L24-L53) `<module>`; [subcontracting_receipt.js L79–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L79-L108) `<module>`; [subcontracting_receipt.js L117–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L117-L138) `<module>`; [subcontracting_transaction.py L292–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L292-L391) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-498"></a>

### I-CONST-SETUP-498 · Invoice applicability date

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Use `e_invoice_applicable_from` unless company selection is enabled, then use only the first matching company row’s `applicable_from`. Missing date fails. Purchase Invoice also requires `e_invoice_from_pi_applicable_from` even in sandbox. In sandbox a purchase then passes regardless of posting date, otherwise use the later of both starts. Require posting date on or after the effective start for every remaining case.

**Conditions**

- Missing selected company has no fallback. Sandbox sales still compare dates.

**Settings**

- GST Settings `apply_e_invoice_only_for_selected_companies` selects `e_invoice_applicable_companies`. Only `sandbox_mode` purchases bypass date comparison.
- The company restriction defaults off. Its company table appears only with both electronic invoicing and the restriction enabled.

**Evidence** [e_invoice_actions.js L406–430](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L406-L430) `<module>`; [gst_settings.json L329–350](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L329-L350) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-499"></a>

### I-CONST-SETUP-499 · Invoice eligibility

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Clear prior messages and require enabled API with settings secret or boot configuration, enabled e-Invoice and the date gate [I-CONST-SETUP-498](/kb/rules/i-const-setup-5/#i-const-setup-498). Silent checks additionally require submitted status. Otherwise collect every scope, registration, party and treatment failure, exposing the list only when requested. A self-invoice means in scope, reverse charge and no supplier GSTIN with invoice services enabled.

**Conditions**

- For purchases require self-invoice. Sales need billing GSTIN unless place is 96-Other Countries.

**Settings**

- GST Settings `enable_api`, `enable_e_invoice`, `api_secret` and `nil_exempt_e_invoice_treatment` control these checks.
- GST Settings defaults electronic invoicing off.

**Refused when**

- Out-of-scope transactions fail with the recorded reason.
- Missing company GSTIN prompts address correction.
- A purchase outside self-invoicing is rejected with reverse charge guidance.
- Nonforeign sales without `billing_address_gstin` cannot qualify as business sales.
- With Do Not Generate and no Taxable or Zero-Rated item, including no items, generation fails with treatment guidance.

**Evidence** [e_invoice_actions.js L333–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L333-L391) `<module>`; [utils.js L378–399](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L399) `<module>`; [gst_settings.json L260–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L260-L265) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-500"></a>

### I-CONST-SETUP-500 · Browser number gate

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Use the document name for e-Invoice. Only its diagnostic check validates the number after eligibility. For waybills use the selected number field, skipping validation entirely once a waybill exists. Require at most 16 characters starting with ASCII alphanumeric then ASCII alphanumeric, hyphen or slash. Append length then syntax findings and fail generation if any occur.

**Conditions**

- Waybill number failures are appended even when ordinary applicability messages were not requested.

**Refused when**

- Excess length reports the limit for the field.
- Invalid initial or remaining characters prompt the allowed syntax.

**Evidence** [e_invoice_actions.js L319–331](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L319-L331) `<module>`; [e_waybill_applicability.js L61–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L61-L89) `<module>`; [utils.js L537–554](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L537-L554) `<module>`; [regex_constants.js L20–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/regex_constants.js#L20-L21) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-501"></a>

### I-CONST-SETUP-501 · Invoice refresh actions

`permission` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Purchase Invoice skips every action without either IRN or self-invoice eligibility. Flag sandbox-generated references from onload data. Cancelled documents with IRN and cancel permission get manual cancellation even before checking API availability. With e-Invoice enabled offer portal cancellation for existing IRN with cancel permission and onload acknowledgement time plus one user-zone day strictly in the future. On cancelled records also show an active cancellation link then stop. Only generation uses the date gate.

**Conditions**

- Expired or absent acknowledgement information prevents portal cancellation. The date gate does not prevent cancellation.

**Evidence** [e_invoice_actions.js L1–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L1-L51) `<module>`; [e_invoice_actions.js L95–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L95-L115) `<module>`; [utils.js L387–399](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L387-L399) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-502"></a>

### I-CONST-SETUP-502 · Generate or explain invoice

`automation` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

With the refresh and date gates passed run diagnostic eligibility. Drafts or failed checks offer only the applicability result for generation, green with a submit reminder for an eligible draft and red with reasons on failure. Otherwise without IRN and with submit permission offer generation and manual recording. Generate using type and name, route response `error_code` 2283 through `handle_duplicate_irn_error` with the response payload, then refresh.

**Conditions**

- Existing IRN or missing submission rights prevents both generation actions.

**Evidence** [e_invoice_actions.js L53–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L53-L93) `<module>`; [e_invoice_actions.js L393–404](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L393-L404) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-503"></a>

### I-CONST-SETUP-503 · Record an external IRN

`state` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Manual generation requires IRN, acknowledgement number `ack_no` and datetime `ack_dt`. Submit values with type and name to `mark_e_invoice_as_generated`, then hide and refresh on callback.

**Conditions**

- Only the manual generation choice uses this form.

**Refused when**

- Incomplete identification or acknowledgement fields prevent confirmation.

**Evidence** [e_invoice_actions.js L197–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L197-L243) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-504"></a>

### I-CONST-SETUP-504 · IRN before document cancellation

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

If invoice service is disabled or acknowledgement plus one user-zone day is not strictly future, ask whether to proceed despite manual return exclusion. Recommend a standalone debit note for returns, a standalone credit note for debit notes and a credit note otherwise. Only explicit assent proceeds. When cancellable and enabled, automatic cancellation allows the document operation immediately, otherwise open the portal dialog with document-only bypass.

**Conditions**

- The warning takes priority over automatic cancellation.

**Settings**

- GST Settings `auto_cancel_e_invoice` bypasses the dialog only on an eligible path.
- Automatic invoice cancellation defaults off.

**Refused when**

- Declining or dismissing the warning stops the proposed cancellation.

**Evidence** [e_invoice_actions.js L117–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L117-L156) `<module>`; [e_invoice_actions.js L95–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L95-L101) `<module>`; [utils.js L645–651](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L645-L651) `<module>`; [gst_settings.json L609–616](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L609-L616) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-505"></a>

### I-CONST-SETUP-505 · IRN cancellation details

`state` · trigger `client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence medium

Show the read-only IRN. Require Duplicate, Data Entry Mistake, Order Cancelled or Others as reason. Mark remark required and also attach an Others mandatory condition. Portal mode shows the read-only waybill or blank, defaults the reason from settings then Data Entry Mistake and leaves remark empty. Manual mode defaults Others with a manual return deletion explanation, requires `cancelled_on` default now and calls `mark_e_invoice_as_cancelled` with document identity and values before hiding and refreshing on callback. Portal mode calls `cancel_e_invoice` with identity and values and includes the waybill in the dialog title when present.

**Conditions**

- Portal success refreshes and resolves true, closing resolves false and only before document cancellation a secondary choice proceeds without portal work.

**Settings**

- GST Settings `reason_for_e_invoice_cancellation` controls the portal default.
- GST Settings defaults the reason to Data Entry Mistake and requires it for automatic electronic invoice cancellation.

**Refused when**

- A failed portal call leaves the dialog available for retry or exit.
- Required dialog values must be supplied.

**Open questions**

- How does the target dialog engine reconcile static and conditional remark requirements?

**Evidence** [e_invoice_actions.js L159–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L159-L195) `<module>`; [e_invoice_actions.js L245–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L245-L317) `<module>`; [e_waybill_actions.js L735–744](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L735-L744) `<module>`; [gst_settings.json L627–635](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L627-L635) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-506"></a>

### I-CONST-SETUP-506 · Intercept direct and workflow cancellation

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Register cancellation checks before the global waybill gate. Prefer IRN confirmation over waybill confirmation and proceed immediately without either. Direct cancellation sets validation false on refusal. For workflow cancellation require a selected action and workflow, find the first transition matching action and current state, then its target. Only a submitted document targeting integer status two unfreezes for confirmation. Refreeze on approval and leave the workflow promise unresolved on refusal.

**Conditions**

- Other workflow transitions run without interception.

**Refused when**

- A declined confirmation halts direct cancellation or prevents workflow continuation.

**Evidence** [e_waybill_actions.js L1–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1-L21) `<module>`; [e_waybill_actions.js L1540–1575](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1540-L1575) `<module>`; [e_waybill_actions.js L708–715](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L708-L715) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-507"></a>

### I-CONST-SETUP-507 · Synchronize portal changes

`automation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

With API and credentials register `ic_doc_sync` independently of waybill enablement. Sync and refresh only the current matching type and name on a clean form. With waybills also enabled, PDF updates synchronize document information and refresh attachments when available. Announce attachment in green unless the PDF was deleted.

**Conditions**

- Dirty forms skip document sync. The PDF handler has no matching-name check.

**Evidence** [e_waybill_actions.js L14–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L14-L51) `<module>`; [e_waybill_actions.js L1577–1594](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1577-L1594) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-508"></a>

### I-CONST-SETUP-508 · Transport fields and validity

`state` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

With waybills enabled, on refresh or mode change permit transporter, `gst_transporter_id`, `vehicle_no`, `mode_of_transport`, `gst_vehicle_type`, `lr_no` and `lr_date` when there is no waybill or updates are permitted. Updates require type API eligibility, submit permission and onload waybill information with no expiry or a strictly future user-zone expiry. Ship always locks vehicle type. Mode edits choose Regular for Road, over-dimensional cargo for Ship and blank otherwise, with dialogs preferring the saved type for Road. Removing transporter clears its ID and name, removing driver clears its name.

**Conditions**

- A missing information object blocks updates even though a missing expiry inside it does not.

**Evidence** [e_waybill_actions.js L11–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L11-L34) `<module>`; [e_waybill_actions.js L1285–1292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1285-L1292) `<module>`; [e_waybill_actions.js L1492–1505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1492-L1505) `<module>`; [e_waybill_actions.js L1431–1439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1431-L1439) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-509"></a>

### I-CONST-SETUP-509 · Intercept submitted transport changes

`state` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Wrap form save once. Only on Update for a submitted document with waybill and update rights fetch the saved transport fields of [I-CONST-SETUP-508](/kb/rules/i-const-setup-5/#i-const-setup-508) that exist on the form. Compare after replacing false values by empty text using loose inequality. Changes to transporter or its GST identifier request the transporter page, changes to the remaining fields the vehicle page. Open the appropriate dialog and suppress ordinary save if either changed.

**Conditions**

- All other saves use the original handler.

**Evidence** [e_waybill_actions.js L11–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L11-L12) `<module>`; [e_waybill_actions.js L1507–1538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1507-L1538) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-510"></a>

### I-CONST-SETUP-510 · Ordinary waybill applicability

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Dispatch by document type. For Sales Invoice, Purchase Invoice, Purchase Receipt, Delivery Note and Subcontracting Receipt reset messages and return false immediately if waybills are off. Require company registration, a transaction within GST scope and at least one line with a present HSN outside prefix 99 and quantity not strictly numeric zero. Negative quantities count. Collect reasons only when requested. The base API predicate requires both `enable_api` and `enable_e_waybill`.

**Conditions**

- Stock Entry and Asset Movement replace the ordinary applicability test. The goods test uses assets on Asset Movement or items otherwise and falls back to an empty list.

**Settings**

- GST Settings `enable_e_waybill` gates applicability. The API predicate also tests `enable_api`.

**Refused when**

- Missing company registration prompts correction of company address.
- Excluded scope reports its reason.
- No qualifying line produces a service-only explanation.

**Evidence** [e_waybill_actions.js L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1-L9) `<module>`; [e_waybill_actions.js L1316–1333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1316-L1333) `<module>`; [e_waybill_applicability.js L6–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L6-L59) `<module>`; [e_waybill_applicability.js L91–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L91-L94) `<module>`; [utils.js L748–758](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L748-L758) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-511"></a>

### I-CONST-SETUP-511 · Waybill generation by type

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Subcontracting Receipt · India-specific · confidence high

Apply [I-CONST-SETUP-510](/kb/rules/i-const-setup-5/#i-const-setup-510) and [I-CONST-SETUP-500](/kb/rules/i-const-setup-5/#i-const-setup-500). Purchase Invoice uses `bill_no` if present on a non-return and name otherwise. All other types use name. Sales Invoice and Delivery Note need `customer_address`. Purchase Invoice, Purchase Receipt and Subcontracting Receipt need `supplier_address`. Purchase Receipt additionally compares the company and supplier registrations for strict equality.

**Conditions**

- Both applicability and API predicates also need the corresponding type switch except for Sales Invoice. Address and equality reasons appear only when requested.

**Settings**

- GST Settings `enable_e_waybill_from_pi`, `enable_e_waybill_from_pr`, `enable_e_waybill_from_dn` and `enable_e_waybill_for_sc` gate their corresponding types.
- Delivery Note waybills default off.
- Purchase Invoice waybills default off.
- Purchase Receipt waybills default off.
- Subcontracting waybills default off.

**Refused when**

- Missing customer address prevents sales generation.
- Missing supplier address prevents purchase or subcontracting receipt generation.
- Equal registrations block Purchase Receipt generation.

**Evidence** [e_waybill_applicability.js L96–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L96-L200) `<module>`; [e_waybill_applicability.js L341–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L341-L366) `<module>`; [e_waybill_applicability.js L61–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L61-L94) `<module>`; [gst_settings.json L272–278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L272-L278) `<module>`; [gst_settings.json L299–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L299-L305) `<module>`; [gst_settings.json L438–444](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L438-L444) `<module>`; [gst_settings.json L578–584](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L578-L584) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-512"></a>

### I-CONST-SETUP-512 · Stock waybill applicability

`validation` · trigger `client` · applies to Stock Entry · India-specific · confidence high

Reset messages and require waybills and subcontracting enabled for Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer. The API predicate additionally needs general API enablement. Apply the goods test in [I-CONST-SETUP-510](/kb/rules/i-const-setup-5/#i-const-setup-510), registration and opening checks without the ordinary scope gate. For generation also check name under [I-CONST-SETUP-500](/kb/rules/i-const-setup-5/#i-const-setup-500) and require `bill_to_address`.

**Conditions**

- Only non-return Material Transfer and Material Issue permit equal registration values. Explanations are conditional on diagnostic mode.

**Settings**

- GST Settings `enable_e_waybill` and `enable_e_waybill_for_sc` gate stock eligibility.
- The subcontracting and transfer switch defaults off.

**Refused when**

- Returns without `bill_to_gstin` fail the receiving registration check.
- Non-returns without `bill_from_gstin` fail the origin registration check.
- Matching registrations on returns or subcontracting fail the distinct-party check.
- Opening entries marked Yes are refused.
- Absent goods or bill-to address prevents generation.

**Evidence** [e_waybill_applicability.js L202–276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L202-L276) `<module>`; [utils.js L55–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L55-L76) `<module>`; [gst_settings.json L578–584](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L578-L584) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-513"></a>

### I-CONST-SETUP-513 · Asset waybill applicability

`validation` · trigger `client` · applies to Asset Movement · India-specific · confidence high

Require both global and asset waybill switches before resetting messages. Receipt uses `bill_to_gstin` as company registration and `bill_from_address` as counterparty, other purposes use `bill_from_gstin` and `bill_to_address` respectively. Require company registration and goods under [I-CONST-SETUP-510](/kb/rules/i-const-setup-5/#i-const-setup-510). Generation adds the counterparty address and number test [I-CONST-SETUP-500](/kb/rules/i-const-setup-5/#i-const-setup-500). Equal GSTINs are not excluded.

**Conditions**

- The API predicate also requires general API access. Only diagnostic mode reports reasons.

**Settings**

- GST Settings `enable_e_waybill` and `enable_e_waybill_from_asset_movement` must both be on.
- Asset movement waybills default off.

**Refused when**

- No company-side registration identifies the relevant address for correction.
- No qualifying goods prevents applicability.
- Missing opposite billing address prevents generation.

**Evidence** [e_waybill_applicability.js L278–339](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L278-L339) `<module>`; [e_waybill_applicability.js L44–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_applicability.js#L44-L59) `<module>`; [gst_settings.json L585–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L585-L591) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-514"></a>

### I-CONST-SETUP-514 · Waybill refresh gates

`permission` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

With waybill handlers active indicate sandbox generation from onload data. Cancelled records with a number and cancel permission get manual cancellation before the clean-form and type API gates. After both gates cancelled records offer portal cancellation and an active link only without IRN and with cancellation eligibility, then stop. Others run diagnostic generation checks. Drafts, failed checks and Not Applicable status get an applicability button instead of actions, with green for eligible and red otherwise.

**Conditions**

- For an eligible Not Applicable status suggest Pending. An eligible draft replaces feedback with a submit reminder.

**Evidence** [e_waybill_actions.js L52–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L52-L110) `<module>`; [e_waybill_actions.js L1453–1463](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1453-L1463) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-515"></a>

### I-CONST-SETUP-515 · Waybill creation choices

`permission` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

After [I-CONST-SETUP-514](/kb/rules/i-const-setup-5/#i-const-setup-514) permits actions, a missing number with Pending status gets a yellow reminder. Without a number submit permission offers generation and manual recording, plus matching lookup only with credentials and API enabled. With a number but no credentialed API only manual cancellation with cancel permission is offered.

**Conditions**

- The type API gate already required `enable_api`. Credential checks are separate.

**Evidence** [e_waybill_actions.js L90–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L90-L156) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-516"></a>

### I-CONST-SETUP-516 · Existing waybill actions

`permission` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

For an existing number passing [I-CONST-SETUP-514](/kb/rules/i-const-setup-5/#i-const-setup-514) and the credentialed API gate, offer vehicle and transporter changes only with [I-CONST-SETUP-508](/kb/rules/i-const-setup-5/#i-const-setup-508) rights. Offer extension with submit rights until the cutoff. Print permission on e-Waybill Log opens its print route by number. Write permission enables `fetch_e_waybill_data` with type and name, attach set to one followed by refresh or force enabled followed by success feedback. Cancel permission enables manual cancellation and eligible portal cancellation.

**Conditions**

- Updates, printing, writing and cancellation have independent permission tests.

**Evidence** [e_waybill_actions.js L158–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L158-L237) `<module>`; [e_waybill_actions.js L1492–1498](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1492-L1498) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-517"></a>

### I-CONST-SETUP-517 · Generate or download waybill

`integration` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

On opening validate transporter ID and recheck generation. Failure disables the primary action, citing missing party address when neither customer nor supplier address exists and identical registrations otherwise. Warn without blocking for an applicable Sales Invoice lacking IRN. Hide on action and send type, name and values to `generate_e_waybill` with API credentials, otherwise `generate_e_waybill_json`. With credentials offer JSON as a secondary action too. Refresh on response and download JSON using the name stripped to ASCII word characters, periods, parentheses, spaces and hyphens or Bulk for absent name, followed by underscore, `e-Waybill_Data`, underscore, five random characters and .json.

**Conditions**

- Secondary JSON labeling also requires a document type.

**Refused when**

- An unsuccessful generation recheck disables primary submission with the address or registration explanation.

**Evidence** [e_waybill_actions.js L239–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L239-L325) `<module>`; [e_waybill_actions.js L1470–1477](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1470-L1477) `<module>`; [utils.js L556–565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L556-L565) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-518"></a>

### I-CONST-SETUP-518 · Waybill supply dialog

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Treat Overseas with 96-Other Countries as foreign. Set supply and document type read-only and default subtype to the first choice, locking a sole choice and requiring selection otherwise. For Others show and require a description with any supplied default. Foreign Sales Invoice and Delivery Note add the existing `port_address` restricted to India and required unless onload `shipping_address_in_india` loosely equals true. Temporarily suppress input change firing during construction.

**Conditions**

- No other document gets the port link.

**Refused when**

- Missing required subtype, Others description or applicable Indian port prevents dialog completion.

**Evidence** [e_waybill_actions.js L327–375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L327-L375) `<module>`; [e_waybill_actions.js L465–491](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L465-L491) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-519"></a>

### I-CONST-SETUP-519 · Delivery challan choices

`defaulting` · trigger `client` · applies to Delivery Note · India-specific · confidence high

Use Delivery Challan, Inward for returns and Outward otherwise. With loosely equal billing and company registrations offer For Own Use, Exhibition or Fairs, then only on non-returns Line Sales and Recipient Not Known, then Others. With differing registrations offer Job Work Returns for returns or Job Work otherwise, then SKD/CKD and Others.

**Conditions**

- The first offered subtype defaults.

**Evidence** [e_waybill_actions.js L499–528](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L499-L528) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-520"></a>

### I-CONST-SETUP-520 · Movement challan choices

`defaulting` · trigger `client` · applies to Stock Entry, Asset Movement · India-specific · confidence high

Use Delivery Challan. Send to Subcontractor is outward Job Work, while Subcontracting Delivery and Return Raw Material to Customer are outward Others with Job Work Delivery and Return Raw Material descriptions respectively. Material Transfer or Issue returns use inward Job Work Returns, otherwise use the outward Delivery Note list of [I-CONST-SETUP-519](/kb/rules/i-const-setup-5/#i-const-setup-519) based on strictly equal bill-from and bill-to registrations. Asset Receipt is inward and other asset purposes outward. Equal asset registrations offer For Own Use, Exhibition or Fairs and Others, otherwise offer Job Work Returns inward or Job Work outward followed by SKD/CKD and Others.

**Conditions**

- The first choice defaults.

**Evidence** [e_waybill_actions.js L494–497](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L494-L497) `<module>`; [e_waybill_actions.js L528–568](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L528-L568) `<module>`; [utils.js L55–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L55-L76) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-521"></a>

### I-CONST-SETUP-521 · Invoice and receipt supply defaults

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Purchase Receipt, Subcontracting Receipt · India-specific · confidence high

A foreign Sales Invoice with `is_return` strictly zero uses outward Export with Tax Invoice if `is_export_with_gst`, otherwise Bill of Supply. Other sales use outward Supply with Tax Invoice or inward Sales Return with Delivery Challan on return. Purchases use inward Supply with Tax Invoice, switching on return to outward Others described as Purchase Return, document Others for invoices and Delivery Challan for receipts. Subcontracting Receipt uses Delivery Challan with inward Job Work Returns or outward Job Work on return.

**Conditions**

- The fallback type key treats false return values as zero.

**Evidence** [e_waybill_actions.js L568–622](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L568-L622) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-522"></a>

### I-CONST-SETUP-522 · Generation transport details

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Default to document transporter filtered to transporter suppliers, integer kilometres or zero for portal lookup, a 15-character transporter ID or blank, existing vehicle and receipt numbers, receipt date or today and mode or Road. Offer blank, Road, Air, Rail and Ship. Show Regular or over-dimensional vehicle type only for Road or Ship with the saved type or Regular initially, locking Ship. Transporter changes replace ID from Supplier or clear on removal or miss. ID changes use [I-CONST-SETUP-467](/kb/rules/i-const-setup-4/#i-const-setup-467).

**Conditions**

- Receipt number requires receipt date. Mode changes reset vehicle type per [I-CONST-SETUP-508](/kb/rules/i-const-setup-5/#i-const-setup-508).

**Refused when**

- A supplied receipt without date prevents completion.

**Evidence** [e_waybill_actions.js L376–463](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L376-L463) `<module>`; [e_waybill_actions.js L1373–1439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1373-L1439) `<module>`; [utils.js L281–290](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L281-L290) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-523"></a>

### I-CONST-SETUP-523 · Part A versus full generation

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Transport is complete for Road with vehicle, Air or Rail with receipt number or Ship with both. Otherwise suffix the API generation or JSON action with Part A. On vehicle, receipt number or mode changes require `gst_transporter_id` exactly when the action label contains Part A. Relabel only when the original document has own properties to preserve the bulk action.

**Conditions**

- Initial labeling alone does not apply the dynamic required flag.

**Refused when**

- After such a change a missing transporter ID blocks Part A completion.

**Evidence** [e_waybill_actions.js L1392–1429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1392-L1429) `<module>`; [e_waybill_actions.js L418–452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L418-L452) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-524"></a>

### I-CONST-SETUP-524 · Match or record an existing waybill

`integration` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Lookup defaults the date to today, sends type, name and selected date to `find_matching_e_waybill`, hides immediately and refreshes on callback. Manual generation requires number, `e_waybill_date` datetime and `valid_upto` datetime. Send identity and values to `mark_e_waybill_as_generated` and hide and refresh on callback.

**Conditions**

- These actions are for a missing local number.

**Refused when**

- Missing number or either timestamp prevents manual recording.

**Evidence** [e_waybill_actions.js L625–697](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L625-L697) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-525"></a>

### I-CONST-SETUP-525 · Waybill cancellation window

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Require onload waybill information and user-zone `created_on` plus one day strictly later than now. Portal buttons additionally require a number and cancel permission. During document cancellation without an IRN but with a waybill, if the type API is off or time check fails, ask whether to continue without cancellation. Otherwise automatic cancellation proceeds immediately and manual mode opens the cancellation dialog.

**Conditions**

- Only explicit approval of the warning proceeds. IRN takes precedence.

**Settings**

- GST Settings `auto_cancel_e_waybill` bypasses manual entry on eligible cancellation.
- Automatic waybill cancellation defaults off and is locked when electronic invoicing is enabled.

**Refused when**

- Declining or dismissing the warning stops document cancellation.

**Evidence** [e_waybill_actions.js L699–744](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L699-L744) `<module>`; [e_waybill_actions.js L1357–1371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1357-L1371) `<module>`; [utils.js L645–651](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L645-L651) `<module>`; [gst_settings.json L600–608](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L600-L608) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-526"></a>

### I-CONST-SETUP-526 · Cancel or record cancellation

`state` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Show the current number read-only and require a reason among Duplicate, Order Cancelled, Data Entry Mistake and Others, defaulting to the configured reason or Data Entry Mistake. Require a remark for Others. Send document identity and values to `cancel_e_waybill`, refreshing and resolving true on success. Closing without action resolves false and only before document cancellation a secondary choice skips portal work and proceeds. Manual recording adds required `cancelled_on` default now and uses `mark_e_waybill_as_cancelled` with hide and refresh on callback.

**Conditions**

- Manual recording is distinct from a portal request.

**Settings**

- GST Settings `reason_for_e_waybill_cancellation` supplies the first default.
- GST Settings defaults the reason to Data Entry Mistake. The setting is required for automatic waybill cancellation and locked with electronic invoicing enabled.

**Refused when**

- Failure keeps the portal dialog open for retry or dismissal.
- Missing reason, required remark or manual timestamp prevents submission.

**Evidence** [e_waybill_actions.js L735–842](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L735-L842) `<module>`; [gst_settings.json L617–626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L617-L626) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-527"></a>

### I-CONST-SETUP-527 · Update and extension addresses

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Load by type and name with permission and onload per [I-CONST-SETUP-003](/kb/rules/i-const-setup-1/#i-const-setup-003), then use the address roles in [I-CONST-SETUP-152](/kb/rules/i-const-setup-2/#i-const-setup-152). For foreign transactions prefer a populated `port_address` as ship-to. On returns swap both billing sides and both shipping sides. For `source_address` return the dispatch Address falling back to billing origin, for `destination_address` return the delivery Address falling back to billing destination.

**Conditions**

- Return reversal follows port substitution.

**Refused when**

- Any other selector is rejected as an invalid address type.
- Read permission failure prevents lookup.

**Evidence** [e_waybill_actions.js L1479–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1479-L1489) `<module>`; [e_waybill.py L1205–1251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1205-L1251) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-528"></a>

### I-CONST-SETUP-528 · Vehicle update fields

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Request source details under [I-CONST-SETUP-527](/kb/rules/i-const-setup-5/#i-const-setup-527) and require place of change and state defaulted from source city and state, with boot India state suggestions. Default vehicle, receipt, mode, vehicle type and receipt date from the document. Offer blank, Road, Air, Rail and Ship and the vehicle choices of [I-CONST-SETUP-522](/kb/rules/i-const-setup-5/#i-const-setup-522). Require a reason of breakdown, transshipment, first use or other.

**Conditions**

- Road and Ship require vehicle number. Rail, Air and Ship require receipt number. Receipt number requires mode and receipt date. Others requires remark.

**Refused when**

- Omission of place, state, reason or any conditionally required vehicle, receipt, date, mode or remark blocks vehicle confirmation.

**Evidence** [e_waybill_actions.js L845–934](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L845-L934) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-529"></a>

### I-CONST-SETUP-529 · Transporter and combined updates

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Include only requested pages, starting with vehicle if requested, and show the waybill read-only. Both pages together use Next to reach transporter and Back to revisit vehicle. On the transporter page require a transporter ID, default only a saved 15-character value and select only transporter suppliers. Refresh ID on supplier change and check it on opening and editing. Show the print/data update choice on the final page, defaulted from `fetch_e_waybill_data`.

**Conditions**

- Only combined updates paginate. Suppress duplicate input events during construction.

**Settings**

- GST Settings `fetch_e_waybill_data` supplies the initial update checkbox.

**Refused when**

- Missing transporter ID blocks transporter page submission.

**Evidence** [e_waybill_actions.js L936–1030](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L936-L1030) `<module>`; [e_waybill_actions.js L845–850](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L845-L850) `<module>`; [e_waybill_actions.js L1373–1389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1373-L1389) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-530"></a>

### I-CONST-SETUP-530 · Sequence transport changes

`state` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

If dirty restore saved transport fields on the document and invoke the unwrapped Update save before portal calls. Freeze during each call with type, name and values. Send `update_vehicle_info` first when selected, suppressing `update_e_waybill_data` for that call if transporter follows. Clear the vehicle step after success and send `update_transporter` if requested. Refresh even on failure and hide only after successful completion.

**Conditions**

- Clean records skip local save. Retrying after successful vehicle change skips that completed step.

**Steps**

1. Save local edits after restoring saved transport values when dirty.
2. Complete any vehicle change first.
3. Perform any transporter update, then refresh even if the operation failed.

**Edge cases**

- Clean records skip local save. Retrying after successful vehicle change skips that completed step.

**Evidence** [e_waybill_actions.js L1007–1012](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1007-L1012) `<module>`; [e_waybill_actions.js L1032–1058](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1032-L1058) `<module>`; [e_waybill_actions.js L1507–1513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1507-L1513) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-531"></a>

### I-CONST-SETUP-531 · Validity extension window

`calculation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Without `valid_upto` the dialog exits. Use UTC date arithmetic, format boundaries with the framework default datetime format and compare with the system datetime string. Immediate extension requires now strictly between eight hours before and eight hours after expiry. Suppress the action only strictly after the upper endpoint. At either endpoint the dialog offers scheduling instead. Format scheduled time one hour after expiry as day-month-year with two-digit day and month, four-digit year, twenty-four-hour hours and minutes plus meridiem.

**Conditions**

- A prior schedule triggers prefilling.

**Formula**

Immediate when expiry − 8 hours &lt; now &lt; expiry + 8 hours. Scheduled time = expiry + 1 hour.

**Evidence** [e_waybill_actions.js L1060–1067](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1060-L1067) `<module>`; [e_waybill_actions.js L1235–1247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1235-L1247) `<module>`; [e_waybill_actions.js L1335–1355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1335-L1355) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-532"></a>

### I-CONST-SETUP-532 · Extension location and transport

`validation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Show the current waybill read-only. Require remaining integer kilometres defaulting to document distance, consignment status default In Movement, and current place, PIN and state defaulted from destination city, PIN and state by [I-CONST-SETUP-527](/kb/rules/i-const-setup-5/#i-const-setup-527). In Movement shows and requires mode and shows receipt number, requiring it for Rail, Air or Ship. In Transit shows and requires transit type among Road, Warehouse and Others and three address lines from destination lines one and two and city. Status or mode changes clear transit type for movement and choose Road for road transit or Others for other transit. Use document vehicle, mode, receipt and receipt date with today fallback for date.

**Conditions**

- Road mode requires vehicle even without a status guard. A receipt number requires its date.

**Refused when**

- Missing required location, distance, status, mode, transit address or transport details prevents confirmation.

**Evidence** [e_waybill_actions.js L1060–1191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1060-L1191) `<module>`; [e_waybill_actions.js L1441–1451](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1441-L1451) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-533"></a>

### I-CONST-SETUP-533 · Submit or schedule extension

`automation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Require reason among natural calamity, public order, transshipment, accident and other, with remark for Others. Default the data update flag from settings. For immediate requests send type, name and values to `extend_validity`, close the dialog immediately without waiting for the reply and refresh the form on callback. Otherwise disable primary action and on scheduling send only valid values with `scheduled_time` and identity to `schedule_ewaybill_for_extension`, flagging existing onload information scheduled on callback. Hide after scheduling even without usable values. If already scheduled show the time and parse the log’s `extension_data` JSON into the dialog.

**Conditions**

- Scheduling replaces immediate submission outside [I-CONST-SETUP-531](/kb/rules/i-const-setup-5/#i-const-setup-531).

**Settings**

- GST Settings `fetch_e_waybill_data` defaults the data update preference.

**Refused when**

- No reason or missing required remark prevents a valid submission.

**Evidence** [e_waybill_actions.js L1193–1283](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1193-L1283) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-534"></a>

### I-CONST-SETUP-534 · Threshold for address reminders

`calculation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Ask the server by document type and name with read permission. Use `e_waybill_threshold` for interstate supplies under [I-CONST-SETUP-097](/kb/rules/i-const-setup-1/#i-const-setup-097). For intrastate build a map by known state codes, skipping unknown names and overwriting earlier duplicates. Look up the source state, using the global threshold on a miss, null when disabled or `intrastate_threshold` otherwise. Treat an undefined response as infinity. Return false for null, otherwise compare absolute `base_grand_total` inclusively.

**Conditions**

- Use signed amounts only through their magnitude. Zero threshold is valid.

**Settings**

- GST Settings `e_waybill_threshold_for_intrastate` overrides the global threshold by state.

**Refused when**

- Read denial blocks the threshold lookup.

**Formula**

Threshold met = non-null threshold and absolute `base_grand_total` ≥ threshold.

**Evidence** [e_waybill_actions.js L1294–1314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1294-L1314) `<module>`; [e_waybill.py L2029–2078](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2029-L2078) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

**Tests cited** `TestEWaybillThreshold.test_inter_state_supply_returns_default_threshold`, `TestEWaybillThreshold.test_intra_state_no_state_config_returns_default_threshold`, `TestEWaybillThreshold.test_intra_state_with_custom_threshold`, `TestEWaybillThreshold.test_intra_state_not_applicable_returns_none`

---

<a id="i-const-setup-535"></a>

### I-CONST-SETUP-535 · Missing address reminders

`automation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

After save on an applicable waybill show a yellow ten-second reminder only for a missing address. Sales Invoice needs missing customer address, neither return nor debit note and threshold met. Purchase Invoice and Purchase Receipt need missing supplier address, either Unregistered or return and threshold met. Delivery Note checks customer address, Subcontracting Receipt supplier address and Stock Entry bill-to address without a threshold. Asset Movement checks bill-from for Receipt or bill-to otherwise, also without a threshold.

**Conditions**

- Applicability is required on every path. These alerts do not refuse a save.

**Evidence** [sales_invoice.js L36–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L36-L54) `<module>`; [purchase_invoice.js L43–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L43-L59) `<module>`; [purchase_receipt.js L26–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_receipt.js#L26-L43) `<module>`; [delivery_note.js L17–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/delivery_note.js#L17-L27) `<module>`; [asset_movement.js L43–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L43-L53) `<module>`; [stock_entry.js L66–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L66-L75) `<module>`; [subcontracting_receipt.js L68–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L68-L77) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-536"></a>

### I-CONST-SETUP-536 · Transport selectors and sandbox warning

`defaulting` · trigger `client` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt, Asset Movement · India-specific · confidence high

Invoices and Purchase Receipt filter suppliers to transporters and drivers to the chosen transporter. Sales Invoice and Delivery Note restrict port addresses to India. Refresh replaces the sidebar sandbox notice with a yellow settings link only in sandbox. Invoke for Sales Invoice with either electronic service switch, for Purchase Invoice with enabled electronic invoicing or both purchase waybill switches, for Delivery Note and Purchase Receipt with global and respective switches, and for Stock Entry and Subcontracting Receipt with global and subcontracting switches.

**Conditions**

- Asset Movement calls the indicator only for an Indian registered company with general API, global waybill and asset switches enabled. Skipping invocation does not remove an existing indicator.

**Settings**

- GST Settings `sandbox_mode` determines whether a replacement appears.

**Evidence** [e_waybill_actions.js L1596–1614](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1596-L1614) `<module>`; [sales_invoice.js L5–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L5-L34) `<module>`; [purchase_invoice.js L7–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L7-L22) `<module>`; [purchase_invoice.js L61–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L61-L70) `<module>`; [delivery_note.js L4–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/delivery_note.js#L4-L15) `<module>`; [purchase_receipt.js L4–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_receipt.js#L4-L24) `<module>`; [stock_entry.js L57–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L57-L64) `<module>`; [subcontracting_receipt.js L62–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L62-L66) `<module>`; [asset_movement.js L33–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L33-L41) `<module>`; [utils.js L723–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L723-L730) `<module>`; [hooks.py L49–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L49-L120) `<module>`

---

<a id="i-const-setup-537"></a>

### I-CONST-SETUP-537 · Bulk action eligibility

`permission` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

Run the previous list load first, then require Sales Invoice submit permission. Waybill enablement offers JSON, transporter update and queued generation. Independently allow bulk print with log print rights and queued invoice generation with credentialed electronic invoicing. Partition checked names in selection order by permitted status. All actions require submitted except transporter update also permits drafts. No invalid selections returns the valid list even if empty.

**Conditions**

- Mixed status requires confirmation to skip named invalid entries. There is no explicit negative resolution callback.

**Refused when**

- If every selected record is invalid reject with the permitted states. Cancelled records are always invalid.

**Evidence** [sales_invoice_list.js L1–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L1-L47) `<module>`; [sales_invoice_list.js L158–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L158-L194) `<module>`; [utils.js L378–389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L389) `<module>`; [hooks.py L122–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L122-L128) `<module>`

---

<a id="i-const-setup-538"></a>

### I-CONST-SETUP-538 · Bulk transport and JSON

`integration` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

For accepted selections request `generate_e_waybill_json` with Sales Invoice type and names, downloading via the bulk naming rule [I-CONST-SETUP-517](/kb/rules/i-const-setup-5/#i-const-setup-517). For transporter changes construct the shared generation form with an empty document, hide on confirmation and send the selected names, type and values to `bulk_update_transporter_in_docs`.

**Conditions**

- Bulk transporter edits allow draft and submitted records under [I-CONST-SETUP-537](/kb/rules/i-const-setup-5/#i-const-setup-537).

**Evidence** [sales_invoice_list.js L49–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L49-L80) `<module>`; [e_waybill_actions.js L327–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L327-L365) `<module>`; [hooks.py L122–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L122-L128) `<module>`

---

<a id="i-const-setup-539"></a>

### I-CONST-SETUP-539 · Bulk PDF printing

`integration` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

Request valid and invalid waybill log lists with type and JSON-encoded invoice names. For a truthy response list failed links and reasons only when more than one failed. Post the JSON list of valid log names to the multi-PDF endpoint for e-Waybill Log even when empty.

**Conditions**

- A single invalid record produces no list. Missing response skips printing.

**Evidence** [sales_invoice_list.js L82–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L82-L111) `<module>`; [hooks.py L122–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L122-L128) `<module>`

---

<a id="i-const-setup-540"></a>

### I-CONST-SETUP-540 · Queue bulk generation

`automation` · trigger `client` · applies to Sales Invoice · India-specific · confidence high

Send names to `enqueue_bulk_e_invoice_generation` or names plus type to `enqueue_bulk_e_waybill_generation`. After getting a job ID capture current system time and show links to that RQ Job, Integration Request limited to India Compliance API and Error Log. Filter both logs to creation strictly after the captured time.

**Conditions**

- The log links are time filters and do not constrain results to the job.

**Evidence** [sales_invoice_list.js L113–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L113-L156) `<module>`; [hooks.py L122–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L122-L128) `<module>`

---

<a id="i-const-setup-541"></a>

### I-CONST-SETUP-541 · Read a site JSON document

`integration` · trigger `called-by:get_json_from_file (Purchase Reconciliation Tool upload)` · applies to File · confidence high

Resolve the supplied file reference against File by name or file name and take the first URL without explicit ordering, retaining unmatched input. Treat bare file names as public. Resolve /files/ and /private/files/ relative to their respective site directories and check containment after real path resolution. Open the result, parse JSON and wrap it as a mapping supporting attribute lookup.

**Conditions**

- A reference containing a parent directory followed by a slash yields no path before the lookup. The reader still attempts to open the result.

**Refused when**

- An unsupported URL prefix produces a file URL error.
- A resolved path outside its selected files directory produces an access error.
- Opening an unusable path or reading invalid JSON propagates the underlying error.

**Evidence** [__init__.py L956–957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L956-L957) `get_json_from_file`; [file_manager.py L350–389](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/file_manager.py#L350-L389) `<module>`; [__init__.py L1125–1128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1125-L1128) `<module>`; [purchase_reconciliation_tool.py L135–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/purchase_reconciliation_tool/purchase_reconciliation_tool.py#L135-L135) `PurchaseReconciliationTool.upload_gstr`

---

<a id="i-const-setup-542"></a>

### I-CONST-SETUP-542 · Choose a category before validating the party

`defaulting` · trigger `validate` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

Company, Customer and Supplier first store the registration returned under [I-CONST-SETUP-027](/kb/rules/i-const-setup-1/#i-const-setup-027) in their shared party validator. Address uses the same sequence. Preserve Overseas unconditionally or Deemed Export with a registration. Otherwise, for a populated registration when it or the category changed, outside import and with party autofill available under [I-CONST-SETUP-057](/kb/rules/i-const-setup-1/#i-const-setup-057), request registration details with errors suppressed and prefer a returned category. Fall back to [I-CONST-SETUP-037](/kb/rules/i-const-setup-1/#i-const-setup-037) and [I-CONST-SETUP-038](/kb/rules/i-const-setup-1/#i-const-setup-038) if skipped or absent. Write and announce a changed category only, then check the result under [I-CONST-SETUP-032](/kb/rules/i-const-setup-1/#i-const-setup-032) and [I-CONST-SETUP-033](/kb/rules/i-const-setup-1/#i-const-setup-033).

**Conditions**

- Supplier runs supplier validation before shared party validation. The shared validator continues to PAN, while Address continues to overseas, state and postal checks.

**Settings**

- The party lookup requires [I-CONST-SETUP-057](/kb/rules/i-const-setup-1/#i-const-setup-057).

**Evidence** [__init__.py L379–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L385) `validate_gstin`; [party.py L18–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L18-L64) `<module>`; [address.py L52–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L52-L58) `<module>`; [hooks.py L162–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L162-L167) `<module>`; [hooks.py L177–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L177-L186) `<module>`; [hooks.py L320–324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L320-L324) `<module>`

---

<a id="i-const-setup-543"></a>

### I-CONST-SETUP-543 · Replace or check the party PAN

`validation` · trigger `validate` · applies to Company, Customer, Supplier · India-specific · confidence high

After category validation a registration replaces the party PAN with the extraction result from [I-CONST-SETUP-034](/kb/rules/i-const-setup-1/#i-const-setup-034), even when empty. Otherwise leave a false PAN alone or uppercase and trim a populated PAN and require the format in [I-CONST-SETUP-034](/kb/rules/i-const-setup-1/#i-const-setup-034).

**Conditions**

- The standalone PAN check runs only without a registration.

**Refused when**

- Reject a malformed standalone PAN with a format warning.

**Evidence** [__init__.py L461–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L461-L462) `get_pan_from_gstin`; [party.py L67–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L67-L82) `<module>`; [party.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L18-L23) `<module>`

---

<a id="i-const-setup-544"></a>

### I-CONST-SETUP-544 · Check the address jurisdiction

`validation` · trigger `validate` · applies to Address · India-specific · confidence high

After the shared registration and category checks, require Overseas for addresses outside India and clear both `gst_state` and `gst_state_number` for those addresses. Indian addresses may be Overseas but always require a state in `STATE_NUMBERS`. Copy that state and its mapped code to the two GST fields. When a registration exists compare its leading two characters with this code. Continue to [I-CONST-SETUP-035](/kb/rules/i-const-setup-1/#i-const-setup-035) and [I-CONST-SETUP-036](/kb/rules/i-const-setup-1/#i-const-setup-036) after the state check.

**Conditions**

- Only Indian addresses undergo the state and registration comparison.

**Refused when**

- Reject a foreign address with a different category and require Overseas.
- Reject a missing Indian state and request one.
- Reject an unknown Indian state and request a listed state.
- Reject an Indian registration whose prefix differs from the selected state number and identify the expected state and code.

**Evidence** [__init__.py L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L76) `get_state`; [address.py L52–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L52-L104) `<module>`

---

<a id="i-const-setup-545"></a>

### I-CONST-SETUP-545 · Promote linked unregistered parties

`state` · trigger `on_update` · applies to Address, Customer, Supplier · India-specific · confidence high

On an Address update with a changed nonempty GSTIN examine every Customer and Supplier link. Read the linked category and PAN. Only for Unregistered parties with no PAN or a PAN equal to the one extracted from the address registration by [I-CONST-SETUP-034](/kb/rules/i-const-setup-1/#i-const-setup-034), write the address registration and category and the extracted PAN directly to the linked record. Announce the update once if any write occurred.

**Conditions**

- Skip every other linked type, registered party and conflicting PAN. Clearing a registration does not propagate through this hook.

**Evidence** [__init__.py L461–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L461-L462) `get_pan_from_gstin`; [address.py L14–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L14-L49) `<module>`; [hooks.py L162–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L162-L168) `<module>`

---

<a id="i-const-setup-546"></a>

### I-CONST-SETUP-546 · Prepare and apply changes to shared registrations

`state` · trigger `validate` · applies to Address, Company, Customer, Supplier · India-specific · confidence high

Within a request outside propagation, compare the pre-save registration with the new one. For a nonempty old value differing from the new value collect names by type from permission-filtered Address, Supplier, Customer and Company lists matching the old value, excluding the current record. Supply the old value and groups to the response only for nonempty results. When [I-CONST-SETUP-458](/kb/rules/i-const-setup-4/#i-const-setup-458) confirms propagation, set the recursion flag, parse the supplied groups as JSON and load each record, assign the supplied GSTIN and category and save with normal permissions. Announce completion after all saves.

**Conditions**

- The lists specify no ordering or page size. The update method trusts the supplied groups and does not repeat the old value comparison.

**Refused when**

- On load or save failure clear the last message and stop with the affected type, name and underlying problem.

**Evidence** [party.js L3–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L3-L40) `<module>`; [party.py L85–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L85-L132) `<module>`; [hooks.py L162–166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L162-L166) `<module>`; [party.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L18-L23) `<module>`

---

<a id="i-const-setup-547"></a>

### I-CONST-SETUP-547 · Dispatch outstanding return requests

`automation` · trigger `scheduler:every 5 minutes` · applies to GSTR Import Log · India-specific · confidence high

Every five minutes when scheduled, fetch every GSTR Import Log with `request_id` set. Select name, registration, return type, classification, period, request identifier and request time without explicit ordering or limit. Stop the job through [I-CONST-SETUP-113](/kb/rules/i-const-setup-1/#i-const-setup-113) when none remain. Otherwise queue one long job per result, deduplicated by `download_queued_request` and log name joined with a colon.

**Conditions**

- The scan imposes no `request_time` cutoff.

**Edge cases**

- The scan imposes no `request_time` cutoff.

**Evidence** [gstr_import_log.py L50–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L50-L59) `toggle_scheduled_jobs`; [hooks.py L504–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L509) `<module>`; [gstr_utils.py L100–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L100-L125) `<module>`

---

<a id="i-const-setup-548"></a>

### I-CONST-SETUP-548 · Resolve an outstanding return request

`state` · trigger `called-by:_download_queued_request` · applies to GSTR Import Log · India-specific · confidence high

Download by registration, period and request identifier using the IMS service for IMS and the returns service for GSTR2a, GSTR2b, GSTR1 and Unfiled GSTR1. If no documents exist clear the corresponding GSTR2a category for that type only, then record no data under [I-CONST-SETUP-112](/kb/rules/i-const-setup-1/#i-const-setup-112) for all types. A queued response leaves the record waiting. Other reported errors delete the log. On success clear the request identifier before passing registration, period and response to the corresponding GSTR2a download, GSTR2b save, filed or unfiled GSTR1 save or IMS save routine.

**Conditions**

- The worker processes one log from [I-CONST-SETUP-547](/kb/rules/i-const-setup-5/#i-const-setup-547).

**Refused when**

- An exception constructing the service or downloading files attempts log deletion and propagates the original failure.

**Evidence** [gstr_import_log.py L13–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L13-L22) `create_import_log`; [gstr_utils.py L128–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L128-L182) `<module>`; [gstr_utils.py L29–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L29-L35) `<module>`

---

<a id="i-const-setup-549"></a>

### I-CONST-SETUP-549 · Retry failed portal generation

`automation` · trigger `scheduler:every 5 minutes` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Every five minutes skip sandbox runs outside tests. Require both `enable_retry_einv_ewb_generation` and `is_retry_einv_ewb_generation_pending`. Reset the pending flag to zero without changing modification time, then clear e-Invoice and e-Waybill outage keys. For Sales Invoice then Purchase Invoice fetch all submitted names with `einvoice_status` equal to Auto-Retry and dispatch nonempty batches by type. Finally repeat for Sales Invoice alone using `e_waybill_status`.

**Conditions**

- Neither query specifies an order or limit. A skipped run leaves the pending flag and outage keys alone.

**Settings**

- GST Settings controls both retry flags and `sandbox_mode`.

**Evidence** [__init__.py L1337–1338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1337-L1338) `clear_server_down`; [hooks.py L504–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L509) `<module>`; [e_invoice.py L767–795](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L767-L795) `<module>`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [e_waybill.py L758–771](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L758-L771) `<module>`

---

<a id="i-const-setup-550"></a>

### I-CONST-SETUP-550 · Feed shared portal health from network calls

`state` · trigger `called-by:_make_request` · applies to GST transactions · India-specific · confidence high

Time the request with a monotonic clock using `FAIL_FAST_IF_SERVER_DOWN` as the tracking choice in [I-CONST-SETUP-007](/kb/rules/i-const-setup-1/#i-const-setup-007). When that flag is enabled and sandbox is off or tests permit sandbox tracking, mark the portal slow under [I-CONST-SETUP-009](/kb/rules/i-const-setup-1/#i-const-setup-009) only after a reply taking strictly more than 5 seconds. Under the same tracking gate mark the named API down under [I-CONST-SETUP-010](/kb/rules/i-const-setup-1/#i-const-setup-010) for provider server errors excluding limit errors. A gateway timeout is a subclass of the provider server error, so it also marks the API down; the account limit error is the excluded subclass.

**Conditions**

- Both slow and outage marking require the fail-fast flag. In-flight tracking separately requires a web request.

**Refused when**

- A timeout becomes a gateway timeout with the original details.
- A connection failure becomes a provider server error with the original details.
- The outer handler records the error text and propagates the failure even when no outage is marked.

**Evidence** [__init__.py L1347–1348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1347-L1348) `mark_portal_slow`; [__init__.py L1296–1296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1296-L1296) `<module>`; [base.py L183–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L183-L198) `<module>`; [base.py L316–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L316-L325) `<module>`; [base.py L230–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L230-L237) `<module>`; [exceptions.py L9–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/exceptions.py#L9-L17) `GSPLimitExceededError`

---

<a id="i-const-setup-551"></a>

### I-CONST-SETUP-551 · Gate the portal document number

`validation` · trigger `called-by:validate_transaction` · applies to GST transactions · India-specific · confidence high

Before portal generation reject a document status above 1. Otherwise enforce [I-CONST-SETUP-069](/kb/rules/i-const-setup-1/#i-const-setup-069) against the document name by default. For a waybill on a Purchase Invoice that is not a return and has a populated `bill_no`, enforce it on that supplier number instead.

**Conditions**

- Purchase returns and purchases lacking a bill number use the name.

**Refused when**

- A cancelled document cannot be used to generate either portal document.
- An invalid selected number stops generation with the length or character findings of [I-CONST-SETUP-069](/kb/rules/i-const-setup-1/#i-const-setup-069).

**Edge cases**

- Purchase returns and purchases lacking a bill number use the name.

**Evidence** [__init__.py L1250–1255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1250-L1255) `validate_invoice_number`; [transaction_data.py L257–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L257-L268) `<module>`; [e_waybill.py L1469–1470](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1469-L1470) `<module>`; [e_waybill.py L847–851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L847-L851) `<module>`

**Tests cited** `TestEWaybill.test_invalid_doc_no_stops_before_the_portal`, `TestEWaybill.test_purchase_invoice_doc_no_is_the_bill_no`, `TestEWaybill.test_unregistered_purchase_without_bill_no_checks_the_name`

---

<a id="i-const-setup-552"></a>

### I-CONST-SETUP-552 · Expose GST helpers to print templates

`integration` · trigger `called-by:jinja` · applies to Print formats · India-specific · confidence high

Register `get_state` and `add_spacing`, the supply, sub-supply, transport type, transport mode and document type decoders, both QR routines and the waybill barcode routine. Also expose the invoice item and amount field selectors and `get_gst_breakup`. Their output follows [I-CONST-SETUP-001](/kb/rules/i-const-setup-1/#i-const-setup-001) and [I-CONST-SETUP-089](/kb/rules/i-const-setup-1/#i-const-setup-089) through [I-CONST-SETUP-102](/kb/rules/i-const-setup-1/#i-const-setup-102).

**Conditions**

- Templates invoke the helpers on demand.

**Evidence** [__init__.py L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L76) `get_state`; [jinja.py L161–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L161-L162) `get_gst_breakup`; [hooks.py L419–435](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L419-L435) `<module>`

---

<a id="i-const-setup-553"></a>

### I-CONST-SETUP-553 · Repair HSN codes on upgrade or install

`automation` · trigger `migration patch, and post-install patch run when an Indian company already exists` · applies to GST HSN Code, Item · India-specific · confidence high

Unless the seeding flag of [I-CONST-SETUP-127](/kb/rules/i-const-setup-2/#i-const-setup-127) is set, collect the distinct non-empty `gst_hsn_code` values of all Items that exist as GST HSN Code records, delete every GST HSN Code not in that list and reseed the master from the data file. Then left-pad with one zero each surviving used code whose length is 3, 5 or 7 by renaming the record, merging when the padded code already exists.

**Conditions**

- Skip when `hsn_codes_corrected` is already set in the process.

**Steps**

1. Read the codes used by Items and keep those present in the master.
2. Delete all other master records and bulk insert the seed data.
3. Rename each short code to its zero-padded form, merging into an existing record and committing after every 100 renames.
4. Queue a global search rebuild for the master when any code needed renaming.

**Edge cases**

- Custom codes not used on any Item are lost unless they are part of the seed data.
- Codes used only on transactions and not on an Item are not preserved.
- Renames are forced and commit in batches, so an interrupted run is partly applied.

**Porting notes**

- A rename rewrites links to the old code, so Items and documents follow the padded value.

**Formula**

New code = old code padded on the left with zeros to length + 1.

**Evidence** [update_hsn_code.py L9–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_hsn_code.py#L9-L21) `<module>`; [update_hsn_code.py L24–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_hsn_code.py#L24-L52) `<module>`; [update_hsn_code.py L55–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_hsn_code.py#L55-L83) `<module>`; [update_hsn_code.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_hsn_code.py#L6-L6) `<module>`; [__init__.py L163–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L163-L198) `_create_hsn_codes`; [patches.txt L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches.txt#L25-L25) `<module>`; [install.py L86–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L86-L97) `<module>`

---

<a id="i-const-setup-554"></a>

### I-CONST-SETUP-554 · Limits of registration to party resolution

`permission` · trigger `called-by:company GSTIN access check, GST return log creation, reconciliation supplier guess and filing status, GSTR-2 save and GSTR-1 party naming` · applies to Company, Supplier, Customer, Address · India-specific · confidence high

In addition to [I-CONST-SETUP-021](/kb/rules/i-const-setup-1/#i-const-setup-021), the lookup checks only type-level read permission: the party it resolves is not checked record by record, and neither the direct party match nor the linked Address match excludes disabled records. The company GSTIN access check relies on this resolution before testing access to the resolved Company.

**Conditions**

- The Address fallback runs only when no party of the type stores the registration itself.

**Refused when**

- A user without read permission on the party type cannot resolve a registration at all.

**Edge cases**

- When several parties share one registration, which one is returned is not defined.

**Evidence** [__init__.py L272–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L272-L296) `get_party_for_gstin`; [__init__.py L315–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L315-L327) `validate_company_gstin_access`

---

<a id="i-const-setup-555"></a>

### I-CONST-SETUP-555 · Who receives the two migration reminders and what dismissal does

`state` · trigger `data migration patches; client (reminder dialog closed)` · applies to User, Item Tax Template, Purchase Invoice · India-specific · confidence high

Two one-time reminders are stored as per-user defaults for every user with the Accounts Manager role. The item tax template migration sets `needs_item_tax_template_notification` to 1 only when it inserted at least one new Item Tax Template. The GST category migration sets `needs_new_gst_category_notification` to 1 only when a Company in India exists and some Purchase Invoice has `itc_classification` Input Service Distributor. Closing the item tax reminder dialog calls the dismissal method, which clears that default for the current user only, so other managers keep being reminded until each closes it.

**Conditions**

- The item tax template migration runs only when the Item table still has the column `is_nil_exempt`.

**Edge cases**

- The dismissal methods themselves are [I-CONST-SETUP-067](/kb/rules/i-const-setup-1/#i-const-setup-067) and [I-CONST-SETUP-068](/kb/rules/i-const-setup-1/#i-const-setup-068); the gate that shows each reminder at session start is described by the I-REST package.

**Evidence** [improve_item_tax_template.py L53–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/improve_item_tax_template.py#L53-L59) `execute`; [improve_item_tax_template.py L145–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/improve_item_tax_template.py#L145-L171) `create_or_update_item_tax_templates`; [set_default_for_new_gst_category_notification.py L6–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/v15/set_default_for_new_gst_category_notification.py#L6-L15) `execute`; [item_tax_template_notification.js L40–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/item_tax_template_notification.js#L40-L42) `<module>`; [__init__.py L1235–1237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1235-L1237) `disable_item_tax_template_notification`; [__init__.py L1240–1242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1240-L1242) `disable_new_gst_category_notification`

---
