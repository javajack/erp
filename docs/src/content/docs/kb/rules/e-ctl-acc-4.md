---
title: "E-CTL-ACC: rules 361 to 464"
description: "Rule catalogue for Accounts controller and tax totals, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-acc-361"></a>

### E-CTL-ACC-361 · Payment mode account

`defaulting` · trigger `client` · applies to Forms with payment modes · confidence high

On payment mode change require company before even checking for an empty mode. Skip an empty mode, otherwise request the cash or bank account by mode and company. Set the payment row account only on a nonempty response.

**Conditions**

- On payment mode change require company before even checking for an empty mode.
- Skip an empty mode, otherwise request the cash or bank account by mode and company.
- Set the payment row account only on a nonempty response.

**Steps**

1. On payment mode change require company before even checking for an empty mode.
2. Skip an empty mode, otherwise request the cash or bank account by mode and company.
3. Set the payment row account only on a nonempty response.

**Refused when**

- Block lookup without company and request company selection.

**Edge cases**

- On payment mode change require company before even checking for an empty mode.
- Skip an empty mode, otherwise request the cash or bank account by mode and company.

**Evidence** [accounts.js L259–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L259-L294) `erpnext.accounts.pos.setup`

---

<a id="e-ctl-acc-362"></a>

### E-CTL-ACC-362 · Load preview rounding

`defaulting` · trigger `client` · applies to Transaction previews · confidence high

At setup reset applicable rounding accounts. With a company query the regional list using company, empty list and document, appending returned accounts. Independently request the per-row rounding setting.

**Conditions**

- With a company query the regional list using company, empty list and document, appending returned accounts.

**Steps**

1. At setup reset applicable rounding accounts.
2. With a company query the regional list using company, empty list and document, appending returned accounts.
3. Independently request the per-row rounding setting.

**Edge cases**

- With a company query the regional list using company, empty list and document, appending returned accounts.

**Porting notes**

- Both requests complete asynchronously and this routine does not await them.

**Evidence** [taxes_and_totals.js L12–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L12-L14) `TaxesAndTotals.setup`; [taxes_and_totals.js L342–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L342-L371) `TaxesAndTotals.fetch_round_off_accounts`

---

<a id="e-ctl-acc-363"></a>

### E-CTL-ACC-363 · Preview promotional price

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Start client repricing from numeric list price on every applicable item. Only Sales Order, Quotation and Purchase Order substitute a truthy blanket rate times the conversion factor with a unity fallback. Increase the basis by the margin percentage or add the numeric margin otherwise. Round at margin-inclusive rate precision. A truthy percentage replaces the fixed discount at discount precision. Subtract any discount and write the rate at rate precision through the model.

**Conditions**

- Start client repricing from numeric list price on every applicable item.
- Only Sales Order, Quotation and Purchase Order substitute a truthy blanket rate times the conversion factor with a unity fallback.
- Increase the basis by the margin percentage or add the numeric margin otherwise.

**Steps**

1. Start client repricing from numeric list price on every applicable item.
2. Only Sales Order, Quotation and Purchase Order substitute a truthy blanket rate times the conversion factor with a unity fallback.
3. Increase the basis by the margin percentage or add the numeric margin otherwise.
4. Round at margin-inclusive rate precision.
5. A truthy percentage replaces the fixed discount at discount precision.
6. Subtract any discount and write the rate at rate precision through the model.

**Formula**

rate = round(`rate_with_margin` − applicable `discount_amount`, rate precision). Percentage discount = `rate_with_margin` × `discount_percentage` / 100.

**Evidence** [taxes_and_totals.js L16–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L16-L48) `TaxesAndTotals.apply_pricing_rule_on_item`; [transaction.js L991–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L991-L1019) `TransactionController.price_list_rate`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-364"></a>

### E-CTL-ACC-364 · Form recalculation

`automation` · trigger `client` · applies to Transaction previews · confidence high

Calculate discounted totals then await shipping. For sales, point-of-sale and purchase invoices below cancelled status without return calculate advances. For point-of-sale returns on Sales Invoice or POS Invoice await refund allocation then calculate paid amount. Calculate commission then contribution for Quotation, Sales Order, Delivery Note and Sales Invoice. On Purchase Invoice returns with negative grand total above paid amount replace payment with grand total rounded at grand precision. Refresh all fields.

**Conditions**

- For sales, point-of-sale and purchase invoices below cancelled status without return calculate advances.
- For point-of-sale returns on Sales Invoice or POS Invoice await refund allocation then calculate paid amount.
- Calculate commission then contribution for Quotation, Sales Order, Delivery Note and Sales Invoice.
- On Purchase Invoice returns with negative grand total above paid amount replace payment with grand total rounded at grand precision.

**Steps**

1. Calculate discounted totals then await shipping.
2. For sales, point-of-sale and purchase invoices below cancelled status without return calculate advances.
3. For point-of-sale returns on Sales Invoice or POS Invoice await refund allocation then calculate paid amount.
4. Calculate commission then contribution for Quotation, Sales Order, Delivery Note and Sales Invoice.
5. On Purchase Invoice returns with negative grand total above paid amount replace payment with grand total rounded at grand precision.
6. Refresh all fields.

**Edge cases**

- For sales, point-of-sale and purchase invoices below cancelled status without return calculate advances.
- For point-of-sale returns on Sales Invoice or POS Invoice await refund allocation then calculate paid amount.
- On Purchase Invoice returns with negative grand total above paid amount replace payment with grand total rounded at grand precision.

**Evidence** [taxes_and_totals.js L50–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L50-L89) `TaxesAndTotals.calculate_taxes_and_totals`

---

<a id="e-ctl-acc-365"></a>

### E-CTL-ACC-365 · Preview discount sequence

`automation` · trigger `client` · applies to Transaction previews · confidence high

Reset discount flag and run core totals. Filter alternatives only for Quotation, validate conversion, calculate items, initialize taxes, extract exclusive prices, apply mapped discounts, sum items and taxes, reconcile inclusion, calculate totals and clean up. With discount metadata and no mapping set and apply discount. For Grand Total cash or nontrade subtract both discounts from corresponding grand totals, clear adjustments and reround.

**Conditions**

- Filter alternatives only for Quotation, validate conversion, calculate items, initialize taxes, extract exclusive prices, apply mapped discounts, sum items and taxes, reconcile inclusion, calculate totals and clean up.
- With discount metadata and no mapping set and apply discount.
- For Grand Total cash or nontrade subtract both discounts from corresponding grand totals, clear adjustments and reround.

**Steps**

1. Reset discount flag and run core totals.
2. Filter alternatives only for Quotation, validate conversion, calculate items, initialize taxes, extract exclusive prices, apply mapped discounts, sum items and taxes, reconcile inclusion, calculate totals and clean up.
3. With discount metadata and no mapping set and apply discount.
4. For Grand Total cash or nontrade subtract both discounts from corresponding grand totals, clear adjustments and reround.

**Evidence** [taxes_and_totals.js L91–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L91-L130) `TaxesAndTotals.calculate_discounted_totals`; [taxes_and_totals.js L1423–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1423-L1425) `TaxesAndTotals.filtered_items`

---

<a id="e-ctl-acc-366"></a>

### E-CTL-ACC-366 · Preview mapped discounts

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Only before discount application outside consolidation with some working mapped discount, multiply per-unit amounts by quantity and conversion factor defaulting to unity and round at distributed precision. For nonzero shares reduce rounded net, divide by raw quantity at rate precision, discard raw net and convert. Force Net Total and zero additional percentage then convert the sum rounded at header discount precision.

**Conditions**

- Only before discount application outside consolidation with some working mapped discount, multiply per-unit amounts by quantity and conversion factor defaulting to unity and round at distributed precision.
- For nonzero shares reduce rounded net, divide by raw quantity at rate precision, discard raw net and convert.
- Force Net Total and zero additional percentage then convert the sum rounded at header discount precision.

**Steps**

1. Only before discount application outside consolidation with some working mapped discount, multiply per-unit amounts by quantity and conversion factor defaulting to unity and round at distributed precision.
2. For nonzero shares reduce rounded net, divide by raw quantity at rate precision, discard raw net and convert.
3. Force Net Total and zero additional percentage then convert the sum rounded at header discount precision.

**Edge cases**

- Force Net Total and zero additional percentage then convert the sum rounded at header discount precision.

**Formula**

`net_rate` = round(adjusted `net_amount` / `qty`, net rate precision).

**Evidence** [taxes_and_totals.js L132–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L132-L174) `TaxesAndTotals.apply_mapped_additional_discount`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-367"></a>

### E-CTL-ACC-367 · Remove preview mappings

`state` · trigger `client` · applies to Transaction previews · confidence high

Dropping a nonzero row mapping clears it and zeros header discount only when no document item retains a mapping. Bulk clearing zeros every row mapping without directly touching the header.

**Conditions**

- Dropping a nonzero row mapping clears it and zeros header discount only when no document item retains a mapping.
- Bulk clearing zeros every row mapping without directly touching the header.

**Edge cases**

- Bulk clearing zeros every row mapping without directly touching the header.

**Evidence** [taxes_and_totals.js L176–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L176-L189) `TaxesAndTotals.drop_mapped_discount`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-368"></a>

### E-CTL-ACC-368 · Preview conversion

`validation` · trigger `client` · applies to Transaction previews · confidence high

Round `conversion_rate` to field precision with a current form or nine places otherwise. Only if the result is zero default to unity for equal currencies. Preserve nonzero inputs.

**Conditions**

- Round `conversion_rate` to field precision with a current form or nine places otherwise.
- Only if the result is zero default to unity for equal currencies.
- Preserve nonzero inputs.

**Steps**

1. Round `conversion_rate` to field precision with a current form or nine places otherwise.
2. Only if the result is zero default to unity for equal currencies.
3. Preserve nonzero inputs.

**Refused when**

- Reject missing foreign conversion and suggest an exchange record for the currency pair.

**Edge cases**

- Round `conversion_rate` to field precision with a current form or nine places otherwise.
- Only if the result is zero default to unity for equal currencies.
- Preserve nonzero inputs.

**Evidence** [taxes_and_totals.js L191–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L191-L215) `TaxesAndTotals.validate_conversion_rate`

---

<a id="e-ctl-acc-369"></a>

### E-CTL-ACC-369 · Preview item fields

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Before discount application round each item’s Currency and Float fields selected from first-row metadata except `conversion_factor`. Reset the inclusive mapped amount and copy rate to net rate. Only a quantity still undefined after rounding defaults to negative unity on returns or unity otherwise. A missing Float quantity such as Sales Invoice Item quantity already becomes zero during rounding. Use negative unity for a return outside Purchase Receipt without accepted or rejected quantity, then unity for a zero-quantity debit note, otherwise billed quantity under [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370). Multiply rate by that effective quantity and round the product at amount precision for both amount and net amount. Clear item tax and multiply unit weight by stock quantity for total weight. Convert list, ordinary and net rates and both amounts. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Conditions**

- Before discount application round each item’s Currency and Float fields selected from first-row metadata except `conversion_factor`.
- Only a quantity still undefined after rounding defaults to negative unity on returns or unity otherwise.
- A missing Float quantity such as Sales Invoice Item quantity already becomes zero during rounding.
- Use negative unity for a return outside Purchase Receipt without accepted or rejected quantity, then unity for a zero-quantity debit note, otherwise billed quantity under [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370).
- Multiply rate by that effective quantity and round the product at amount precision for both amount and net amount.
- Clear item tax and multiply unit weight by stock quantity for total weight.
- For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Steps**

1. Before discount application round each item’s Currency and Float fields selected from first-row metadata except `conversion_factor`.
2. Reset the inclusive mapped amount and copy rate to net rate.
3. Only a quantity still undefined after rounding defaults to negative unity on returns or unity otherwise.
4. A missing Float quantity such as Sales Invoice Item quantity already becomes zero during rounding.
5. Use negative unity for a return outside Purchase Receipt without accepted or rejected quantity, then unity for a zero-quantity debit note, otherwise billed quantity under [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370).
6. Multiply rate by that effective quantity and round the product at amount precision for both amount and net amount.
7. Clear item tax and multiply unit weight by stock quantity for total weight.
8. Convert list, ordinary and net rates and both amounts.
9. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Settings**

- Both `set_valuation_rate_for_rejected_materials` and `bill_for_rejected_quantity_in_purchase_invoice` must be enabled.

**Formula**

Base field = round(rounded source × `conversion_rate`, target precision).

**Evidence** [taxes_and_totals.js L217–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L217-L229) `TaxesAndTotals.get_item_fields_to_round`; [taxes_and_totals.js L267–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L267-L304) `TaxesAndTotals.calculate_item_values`; [taxes_and_totals.js L231–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L231-L265) `TaxesAndTotals.get_billed_qty`; [model.js L818–831](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L818-L831) `frappe.model.round_floats_in`; [number_format.js L8–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L28) `flt`; [sales_invoice_item.json L203–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice_item/sales_invoice_item.json#L203-L204) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-370"></a>

### E-CTL-ACC-370 · Preview billed units

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Use negative unity for returns outside Purchase Receipt with neither quantity nor rejected units, otherwise unity for zero-quantity debit notes. Normally add rejected units only for stock-updating Purchase Invoice outside internal same-company supply with both boot options enabled. Otherwise use numeric quantity.

**Conditions**

- Use negative unity for returns outside Purchase Receipt with neither quantity nor rejected units, otherwise unity for zero-quantity debit notes.
- Normally add rejected units only for stock-updating Purchase Invoice outside internal same-company supply with both boot options enabled.
- Otherwise use numeric quantity.

**Steps**

1. Use negative unity for returns outside Purchase Receipt with neither quantity nor rejected units, otherwise unity for zero-quantity debit notes.
2. Normally add rejected units only for stock-updating Purchase Invoice outside internal same-company supply with both boot options enabled.
3. Otherwise use numeric quantity.

**Settings**

- Both `set_valuation_rate_for_rejected_materials` and `bill_for_rejected_quantity_in_purchase_invoice` must be enabled.

**Edge cases**

- Use negative unity for returns outside Purchase Receipt with neither quantity nor rejected units, otherwise unity for zero-quantity debit notes.
- Otherwise use numeric quantity.

**Formula**

Billed units = `qty` + eligible `rejected_qty`.

**Evidence** [taxes_and_totals.js L231–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L231-L265) `TaxesAndTotals.get_billed_qty`

---

<a id="e-ctl-acc-371"></a>

### E-CTL-ACC-371 · Preview tax reset

`state` · trigger `client` · applies to Transaction previews · confidence high

Clear `item_wise_tax_detail` unless `dont_recompute_tax`. Reset net, total, after-discount amount and current-item amount and fraction accumulators. Clear original tax unless Actual or applied Grand Total discount. Before discount application validate charge and inclusion after resets. Round each row.

**Conditions**

- Clear `item_wise_tax_detail` unless `dont_recompute_tax`.
- Reset net, total, after-discount amount and current-item amount and fraction accumulators.
- Clear original tax unless Actual or applied Grand Total discount.
- Before discount application validate charge and inclusion after resets.

**Steps**

1. Clear `item_wise_tax_detail` unless `dont_recompute_tax`.
2. Reset net, total, after-discount amount and current-item amount and fraction accumulators.
3. Clear original tax unless Actual or applied Grand Total discount.
4. Before discount application validate charge and inclusion after resets.
5. Round each row.

**Evidence** [taxes_and_totals.js L306–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L306-L340) `TaxesAndTotals.initialize_taxes`

---

<a id="e-ctl-acc-372"></a>

### E-CTL-ACC-372 · Preview inclusive split

`calculation` · trigger `client` · applies to Transaction previews · confidence high

When any tax is inclusive evaluate every row's slope and intercept per document item in sequence, accumulating slopes from unity and unit intercepts from zero. Gross up mapped stock discount by cumulative slope. Before discount for nonzero quantity and any aggregate contribution round exclusive net at item precision. Unless rounding per row or on alternative quotations use rounded cumulative net differences by sorted serialized tax map. Divide by billed quantity at net rate precision or use zero and convert. Round the cumulative raw amount and the resulting difference at item net amount precision. Use billed quantity under [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370) without the return and debit-note amount substitutions. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Conditions**

- When any tax is inclusive evaluate every row's slope and intercept per document item in sequence, accumulating slopes from unity and unit intercepts from zero.
- Before discount for nonzero quantity and any aggregate contribution round exclusive net at item precision.
- Unless rounding per row or on alternative quotations use rounded cumulative net differences by sorted serialized tax map.
- Use billed quantity under [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370) without the return and debit-note amount substitutions.
- For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Steps**

1. When any tax is inclusive evaluate every row's slope and intercept per document item in sequence, accumulating slopes from unity and unit intercepts from zero.
2. Gross up mapped stock discount by cumulative slope.
3. Before discount for nonzero quantity and any aggregate contribution round exclusive net at item precision.
4. Unless rounding per row or on alternative quotations use rounded cumulative net differences by sorted serialized tax map.
5. Divide by billed quantity at net rate precision or use zero and convert.
6. Round the cumulative raw amount and the resulting difference at item net amount precision.
7. Use billed quantity under [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370) without the return and debit-note amount substitutions.
8. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Settings**

- Both `set_valuation_rate_for_rejected_materials` and `bill_for_rejected_quantity_in_purchase_invoice` must be enabled.
- Accounts Settings.`round_row_wise_tax` selects per-item rounding.

**Formula**

Raw net = (amount − sum of unit intercepts × `qty`) / (1 + total tax slope).

**Evidence** [taxes_and_totals.js L373–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L373-L441) `TaxesAndTotals.determine_exclusive_rate`; [taxes_and_totals.js L231–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L231-L265) `TaxesAndTotals.get_billed_qty`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`; [taxes_and_totals.js L12–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L12-L14) `TaxesAndTotals.setup`; [taxes_and_totals.js L342–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L342-L371) `TaxesAndTotals.fetch_round_off_accounts`; [taxes_and_totals.py L1571–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1571-L1572) `get_rounding_tax_settings`

---

<a id="e-ctl-acc-373"></a>

### E-CTL-ACC-373 · Preview tax coefficients

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Prefer account override rounded at rate precision to row rate and preserve `N/A`. For excluded or exclusive charges use zero coefficients. Net percentage contributes slope only, previous amount or total scales the referenced row or cumulative coefficient pair, and quantity contributes rate as intercept. For custom charges use registered `taxable_base_resolvers` by charge type or net amount. Negate both coefficients for deductions.

**Conditions**

- Prefer account override rounded at rate precision to row rate and preserve `N/A`.
- For excluded or exclusive charges use zero coefficients.
- Net percentage contributes slope only, previous amount or total scales the referenced row or cumulative coefficient pair, and quantity contributes rate as intercept.
- For custom charges use registered `taxable_base_resolvers` by charge type or net amount.
- Negate both coefficients for deductions.

**Steps**

1. Prefer account override rounded at rate precision to row rate and preserve `N/A`.
2. For excluded or exclusive charges use zero coefficients.
3. Net percentage contributes slope only, previous amount or total scales the referenced row or cumulative coefficient pair, and quantity contributes rate as intercept.
4. For custom charges use registered `taxable_base_resolvers` by charge type or net amount.
5. Negate both coefficients for deductions.

**Edge cases**

- Prefer account override rounded at rate precision to row rate and preserve `N/A`.
- For excluded or exclusive charges use zero coefficients.

**Formula**

Percentage multiplier = rate / 100. Custom intercept = multiplier × resolved base / (`qty` or 1).

**Evidence** [taxes_and_totals.js L443–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L443-L501) `TaxesAndTotals.get_current_tax_fraction`; [taxes_and_totals.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L4-L4) `<module>`

---

<a id="e-ctl-acc-374"></a>

### E-CTL-ACC-374 · Preview totals before freight

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Sum working quantity and gross and net amounts in both currencies from zero and round monetary totals. For shipping skip point-of-sale, otherwise round totals again and invoke shipping when the field is defined.

**Conditions**

- Sum working quantity and gross and net amounts in both currencies from zero and round monetary totals.
- For shipping skip point-of-sale, otherwise round totals again and invoke shipping when the field is defined.

**Edge cases**

- Sum working quantity and gross and net amounts in both currencies from zero and round monetary totals.
- For shipping skip point-of-sale, otherwise round totals again and invoke shipping when the field is defined.

**Formula**

Each aggregate = sum of the matching working row values.

**Evidence** [taxes_and_totals.js L503–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L503-L533) `TaxesAndTotals.calculate_net_total`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-375"></a>

### E-CTL-ACC-375 · Preview item tax additions

`defaulting` · trigger `client` · applies to Transaction previews · confidence high

With populated map and enabled default decode text if necessary. Skip `N/A` and existing accounts. Add missing On Net Total rows at zero rate with the item template marker.

**Conditions**

- With populated map and enabled default decode text if necessary.
- Skip `N/A` and existing accounts.
- Add missing On Net Total rows at zero rate with the item template marker.

**Steps**

1. With populated map and enabled default decode text if necessary.
2. Skip `N/A` and existing accounts.
3. Add missing On Net Total rows at zero rate with the item template marker.

**Settings**

- The `add_taxes_from_item_tax_template` default enables this step.

**Edge cases**

- Skip `N/A` and existing accounts.
- Add missing On Net Total rows at zero rate with the item template marker.

**Evidence** [taxes_and_totals.js L535–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L535-L558) `TaxesAndTotals.add_taxes_from_item_tax_template`; [taxes_and_totals.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L4-L4) `<module>`

---

<a id="e-ctl-acc-376"></a>

### E-CTL-ACC-376 · Preview fixed allocation

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Reset discrepancy and skip absent taxes. Track rounded Actual amounts by index and decode item maps. Allocate by eligible net, using the last eligible item for zero denominator and last working index if none eligible. Round current net and tax at field precision only with row rounding. Apply any residual at the designated last index. Use account overrides rounded at rate precision and skip inapplicable rates before the residual step. The row rounding flag comes from the settings request.

**Conditions**

- Reset discrepancy and skip absent taxes.
- Allocate by eligible net, using the last eligible item for zero denominator and last working index if none eligible.
- Round current net and tax at field precision only with row rounding.
- Use account overrides rounded at rate precision and skip inapplicable rates before the residual step.

**Steps**

1. Reset discrepancy and skip absent taxes.
2. Track rounded Actual amounts by index and decode item maps.
3. Allocate by eligible net, using the last eligible item for zero denominator and last working index if none eligible.
4. Round current net and tax at field precision only with row rounding.
5. Apply any residual at the designated last index.
6. Use account overrides rounded at rate precision and skip inapplicable rates before the residual step.
7. The row rounding flag comes from the settings request.

**Settings**

- Accounts Settings.`round_row_wise_tax` selects per-item rounding.

**Formula**

Actual share = rounded charge × item net / eligible net when denominator is nonzero.

**Evidence** [taxes_and_totals.js L560–598](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L560-L598) `TaxesAndTotals.calculate_taxes`; [taxes_and_totals.js L696–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L696-L723) `TaxesAndTotals._load_item_tax_rate`; [taxes_and_totals.js L747–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L747-L757) `TaxesAndTotals.get_current_tax_amount`; [taxes_and_totals.js L443–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L443-L501) `TaxesAndTotals.get_current_tax_fraction`; [taxes_and_totals.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L4-L4) `<module>`; [taxes_and_totals.js L12–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L12-L14) `TaxesAndTotals.setup`; [taxes_and_totals.js L342–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L342-L371) `TaxesAndTotals.fetch_round_off_accounts`; [taxes_and_totals.py L1571–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1571-L1572) `get_rounding_tax_settings`

---

<a id="e-ctl-acc-377"></a>

### E-CTL-ACC-377 · Preview reference fallback

`defaulting` · trigger `client` · applies to Transaction previews · confidence high

Return zero tax and taxable amount immediately for an excluded rate. For previous amount or total default a missing `row_id` to the immediately preceding index.

**Conditions**

- Return zero tax and taxable amount immediately for an excluded rate.
- For previous amount or total default a missing `row_id` to the immediately preceding index.

**Refused when**

- Reject previous-row charges at index one even without a reference.

**Edge cases**

- Return zero tax and taxable amount immediately for an excluded rate.
- For previous amount or total default a missing `row_id` to the immediately preceding index.

**Evidence** [taxes_and_totals.js L725–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L725-L746) `TaxesAndTotals.get_current_tax_amount`

---

<a id="e-ctl-acc-378"></a>

### E-CTL-ACC-378 · Preview variable tax

`calculation` · trigger `client` · applies to Transaction previews · confidence high

For net taxes use raw net if included and nonnull, otherwise item net, reporting taxable net only with a map entry. Use referenced item tax or cumulative item total for previous charges. Quantity charges leave taxable net zero. Custom charges report the resolved base.

**Conditions**

- For net taxes use raw net if included and nonnull, otherwise item net, reporting taxable net only with a map entry.
- Use referenced item tax or cumulative item total for previous charges.
- Quantity charges leave taxable net zero.

**Steps**

1. For net taxes use raw net if included and nonnull, otherwise item net, reporting taxable net only with a map entry.
2. Use referenced item tax or cumulative item total for previous charges.
3. Quantity charges leave taxable net zero.
4. Custom charges report the resolved base.

**Edge cases**

- For net taxes use raw net if included and nonnull, otherwise item net, reporting taxable net only with a map entry.
- Quantity charges leave taxable net zero.

**Formula**

Tax = rate × basis / 100 except quantity where tax = rate × `qty`.

**Evidence** [taxes_and_totals.js L758–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L758-L787) `TaxesAndTotals.get_current_tax_amount`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-379"></a>

### E-CTL-ACC-379 · Preview tax direction

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Accumulate original tax and net except Actual or a discounted Grand Total pass. Save current item tax and add to discounted amount before sign changes. For item totals with category omit Valuation and negate Deduct. For cumulative document rows omit Valuation and negate Deduct regardless of category presence. Round cumulative row totals at row precision.

**Conditions**

- Accumulate original tax and net except Actual or a discounted Grand Total pass.
- Save current item tax and add to discounted amount before sign changes.
- For item totals with category omit Valuation and negate Deduct.
- For cumulative document rows omit Valuation and negate Deduct regardless of category presence.

**Steps**

1. Accumulate original tax and net except Actual or a discounted Grand Total pass.
2. Save current item tax and add to discounted amount before sign changes.
3. For item totals with category omit Valuation and negate Deduct.
4. For cumulative document rows omit Valuation and negate Deduct regardless of category presence.
5. Round cumulative row totals at row precision.

**Formula**

Running total = preceding cumulative value or starting net plus signed charge.

**Evidence** [taxes_and_totals.js L600–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L600-L635) `TaxesAndTotals.calculate_taxes`; [taxes_and_totals.js L679–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L679-L694) `TaxesAndTotals.set_cumulative_total`

---

<a id="e-ctl-acc-380"></a>

### E-CTL-ACC-380 · Preview charge rounding

`calculation` · trigger `client` · applies to Transaction previews · confidence high

For Grand Total with discount amount, percentage or applied flag, build cumulative totals, first rounding discounted tax at the first tax row’s tax amount precision on the applied pass. Save the final total before distribution or round the discrepancy at grand precision afterwards. In each build start at net, add discounted tax with valuation-only rows zeroed and deductions reversed, and round the running sum at each row’s total precision. For every row round both transaction taxes to integers for listed accounts, then both at `tax_amount` precision and net at its own precision for all accounts. Convert those fields, round both listed base taxes to integers, rebuild cumulative totals and convert them. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Conditions**

- For Grand Total with discount amount, percentage or applied flag, build cumulative totals, first rounding discounted tax at the first tax row’s tax amount precision on the applied pass.
- Save the final total before distribution or round the discrepancy at grand precision afterwards.
- In each build start at net, add discounted tax with valuation-only rows zeroed and deductions reversed, and round the running sum at each row’s total precision.
- For every row round both transaction taxes to integers for listed accounts, then both at `tax_amount` precision and net at its own precision for all accounts.
- For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Steps**

1. For Grand Total with discount amount, percentage or applied flag, build cumulative totals, first rounding discounted tax at the first tax row’s tax amount precision on the applied pass.
2. Save the final total before distribution or round the discrepancy at grand precision afterwards.
3. In each build start at net, add discounted tax with valuation-only rows zeroed and deductions reversed, and round the running sum at each row’s total precision.
4. For every row round both transaction taxes to integers for listed accounts, then both at `tax_amount` precision and net at its own precision for all accounts.
5. Convert those fields, round both listed base taxes to integers, rebuild cumulative totals and convert them.
6. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Porting notes**

- Browser integer ties round toward positive infinity.

**Formula**

Discrepancy = round(saved total − `discount_amount` − final total, grand precision).

**Evidence** [taxes_and_totals.js L637–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L637-L677) `TaxesAndTotals.calculate_taxes`; [taxes_and_totals.js L789–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L789-L808) `TaxesAndTotals.round_off_totals`; [taxes_and_totals.js L679–693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L679-L693) `TaxesAndTotals.set_cumulative_total`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-381"></a>

### E-CTL-ACC-381 · Preview inclusive residual

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Require at least one numerically included tax, otherwise leave the adjustment unchanged. Select excluded rows by raw falsiness, reverse deductions and treat missing mapped amounts as zero. With included taxes start at total plus exclusive signed discounted taxes excluding valuation, subtract last total rounded at grand precision, inclusive mapped discounts and any applied discount. Round at adjustment precision and keep only nonzero differences within tolerance. Add to a truthy distribution total before discount. The legacy entry delegates here.

**Conditions**

- Require at least one numerically included tax, otherwise leave the adjustment unchanged.
- With included taxes start at total plus exclusive signed discounted taxes excluding valuation, subtract last total rounded at grand precision, inclusive mapped discounts and any applied discount.
- Round at adjustment precision and keep only nonzero differences within tolerance.
- Add to a truthy distribution total before discount.

**Steps**

1. Require at least one numerically included tax, otherwise leave the adjustment unchanged.
2. Select excluded rows by raw falsiness, reverse deductions and treat missing mapped amounts as zero.
3. With included taxes start at total plus exclusive signed discounted taxes excluding valuation, subtract last total rounded at grand precision, inclusive mapped discounts and any applied discount.
4. Round at adjustment precision and keep only nonzero differences within tolerance.
5. Add to a truthy distribution total before discount.
6. The legacy entry delegates here.

**Formula**

Tolerance = 5 / 10 raised to last tax amount precision.

**Evidence** [taxes_and_totals.js L810–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L810-L867) `TaxesAndTotals.round_off_base_values`; [number_format.js L8–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L28) `flt`

---

<a id="e-ctl-acc-382"></a>

### E-CTL-ACC-382 · Preview grand totals

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Use final tax total plus correction or net without taxes. For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice convert grand only with nonzero rounded charges. Else bucket Total and Valuation and Total discounted charges by Add versus others, round buckets and convert grand if either is nonzero. Fall back to base net in both branches. Convert charge totals, round both grand totals then apply payable rounding. On the separate-bucket path clear both amounts before summing, including with no taxes. Convert each bucket even when they cancel. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Conditions**

- Use final tax total plus correction or net without taxes.
- For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice convert grand only with nonzero rounded charges.
- Else bucket Total and Valuation and Total discounted charges by Add versus others, round buckets and convert grand if either is nonzero.
- On the separate-bucket path clear both amounts before summing, including with no taxes.
- Convert each bucket even when they cancel.
- For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Steps**

1. Use final tax total plus correction or net without taxes.
2. For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice convert grand only with nonzero rounded charges.
3. Else bucket Total and Valuation and Total discounted charges by Add versus others, round buckets and convert grand if either is nonzero.
4. Fall back to base net in both branches.
5. Convert charge totals, round both grand totals then apply payable rounding.
6. On the separate-bucket path clear both amounts before summing, including with no taxes.
7. Convert each bucket even when they cancel.
8. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Formula**

Charges = round(grand total − net − correction, charges precision).

**Evidence** [taxes_and_totals.js L869–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L869-L934) `TaxesAndTotals.calculate_totals`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`

---

<a id="e-ctl-acc-383"></a>

### E-CTL-ACC-383 · Preview payable rounding

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Prefer local `disable_rounded_total` metadata to system fallback. When rounded fields exist clear rounded and adjustment if disabled or use smallest currency fraction at rounded precision and round the difference at adjustment precision. Convert both then derive base adjustment from base rounded less base grand for nonzero adjustment. Otherwise for nonzero rounded derive base rounded from base grand plus base adjustment at destination precision.

**Conditions**

- When rounded fields exist clear rounded and adjustment if disabled or use smallest currency fraction at rounded precision and round the difference at adjustment precision.
- Convert both then derive base adjustment from base rounded less base grand for nonzero adjustment.
- Otherwise for nonzero rounded derive base rounded from base grand plus base adjustment at destination precision.

**Steps**

1. Prefer local `disable_rounded_total` metadata to system fallback.
2. When rounded fields exist clear rounded and adjustment if disabled or use smallest currency fraction at rounded precision and round the difference at adjustment precision.
3. Convert both then derive base adjustment from base rounded less base grand for nonzero adjustment.
4. Otherwise for nonzero rounded derive base rounded from base grand plus base adjustment at destination precision.

**Settings**

- System `disable_rounded_total` applies without a local field.

**Edge cases**

- Prefer local `disable_rounded_total` metadata to system fallback.
- Otherwise for nonzero rounded derive base rounded from base grand plus base adjustment at destination precision.

**Formula**

Adjustment = `rounded_total` − `grand_total`.

**Evidence** [taxes_and_totals.js L936–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L936-L976) `TaxesAndTotals.set_rounded_total`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-384"></a>

### E-CTL-ACC-384 · Clear preview working fields

`state` · trigger `client` · applies to Transaction previews · confidence high

Blank both amounts in words. Remove `item_tax_amount` from all rows if unsupported by first item metadata. Remove current-item tax, grand and fractional fields from every tax, also removing `tax_amount_after_discount_amount` if unsupported by first tax metadata.

**Conditions**

- Blank both amounts in words.
- Remove `item_tax_amount` from all rows if unsupported by first item metadata.
- Remove current-item tax, grand and fractional fields from every tax, also removing `tax_amount_after_discount_amount` if unsupported by first tax metadata.

**Steps**

1. Blank both amounts in words.
2. Remove `item_tax_amount` from all rows if unsupported by first item metadata.
3. Remove current-item tax, grand and fractional fields from every tax, also removing `tax_amount_after_discount_amount` if unsupported by first tax metadata.

**Evidence** [taxes_and_totals.js L978–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L978-L1014) `TaxesAndTotals._cleanup`

---

<a id="e-ctl-acc-385"></a>

### E-CTL-ACC-385 · Preview header discount

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Require discount metadata and no mapped working discount outside consolidation. For nonzero percentage compute the amount from the normalized selected field at discount precision. Reset base and distributed discounts first. Convert a nonzero amount at base precision and skip distribution for Grand Total cash or nontrade discounts.

**Conditions**

- Require discount metadata and no mapped working discount outside consolidation.
- For nonzero percentage compute the amount from the normalized selected field at discount precision.
- Convert a nonzero amount at base precision and skip distribution for Grand Total cash or nontrade discounts.

**Steps**

1. Require discount metadata and no mapped working discount outside consolidation.
2. For nonzero percentage compute the amount from the normalized selected field at discount precision.
3. Reset base and distributed discounts first.
4. Convert a nonzero amount at base precision and skip distribution for Grand Total cash or nontrade discounts.

**Refused when**

- Require a basis when discount amount is nonzero.

**Formula**

Discount = selected value × `additional_discount_percentage` / 100.

**Evidence** [taxes_and_totals.js L1016–1045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1016-L1045) `TaxesAndTotals.set_discount_amount`; [taxes_and_totals.js L1110–1114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1110-L1114) `TaxesAndTotals.clear_distributed_discount`; [taxes_and_totals.js L105–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L105-L114) `TaxesAndTotals.calculate_discount_amount`; [taxes_and_totals.js L168–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L168-L174) `TaxesAndTotals.has_mapped_discount`

---

<a id="e-ctl-acc-386"></a>

### E-CTL-ACC-386 · Preview discount shares

`calculation` · trigger `client` · applies to Transaction previews · confidence high

For a nonzero denominator use available raw net and group by sorted tax map only for inclusive Grand Total without row rounding. Otherwise share a single accumulator and clear raw net. Round adjusted net and original less rounded net at their field precisions. Add cumulative unrounded less rounded difference at document net precision to item net and subtract it from discount, rerounding both. Update net rate from billed units or zero, convert and repeat core totals with discount applied. Use billed quantity from [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370) before its special return and debit-note substitutions. Round the quotient at net rate precision. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Conditions**

- For a nonzero denominator use available raw net and group by sorted tax map only for inclusive Grand Total without row rounding.
- Otherwise share a single accumulator and clear raw net.
- Update net rate from billed units or zero, convert and repeat core totals with discount applied.
- Use billed quantity from [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370) before its special return and debit-note substitutions.
- For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Steps**

1. For a nonzero denominator use available raw net and group by sorted tax map only for inclusive Grand Total without row rounding.
2. Otherwise share a single accumulator and clear raw net.
3. Round adjusted net and original less rounded net at their field precisions.
4. Add cumulative unrounded less rounded difference at document net precision to item net and subtract it from discount, rerounding both.
5. Update net rate from billed units or zero, convert and repeat core totals with discount applied.
6. Use billed quantity from [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370) before its special return and debit-note substitutions.
7. Round the quotient at net rate precision.
8. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Settings**

- Both `set_valuation_rate_for_rejected_materials` and `bill_for_rejected_quantity_in_purchase_invoice` must be enabled.
- Accounts Settings.`round_row_wise_tax` selects per-item rounding.

**Formula**

Adjusted net = net − `discount_amount` × net / distribution total.

**Evidence** [taxes_and_totals.js L1047–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1047-L1108) `TaxesAndTotals.apply_discount_amount`; [taxes_and_totals.js L231–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L231-L265) `TaxesAndTotals.get_billed_qty`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`; [taxes_and_totals.py L1571–1572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1571-L1572) `get_rounding_tax_settings`

---

<a id="e-ctl-acc-387"></a>

### E-CTL-ACC-387 · Preview fixed exclusions

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Use net for Net Total or no taxes. Otherwise track Actual and quantity charges and dependent percentages of their signed amount or cumulative contribution. Negate deductions and exclude Valuation from cumulative sums. Prefer a truthy stored distribution total over grand total. For tracked dependencies use the referenced signed amount only for previous-row amount, otherwise the cumulative contribution, multiplied by the dependent rate divided by one hundred.

**Conditions**

- Use net for Net Total or no taxes.
- Otherwise track Actual and quantity charges and dependent percentages of their signed amount or cumulative contribution.
- For tracked dependencies use the referenced signed amount only for previous-row amount, otherwise the cumulative contribution, multiplied by the dependent rate divided by one hundred.

**Steps**

1. Use net for Net Total or no taxes.
2. Otherwise track Actual and quantity charges and dependent percentages of their signed amount or cumulative contribution.
3. Negate deductions and exclude Valuation from cumulative sums.
4. Prefer a truthy stored distribution total over grand total.
5. For tracked dependencies use the referenced signed amount only for previous-row amount, otherwise the cumulative contribution, multiplied by the dependent rate divided by one hundred.

**Formula**

Denominator = chosen grand total − accumulated fixed charges. Dependent charge = tracked basis × rate / 100.

**Evidence** [taxes_and_totals.js L1116–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1116-L1153) `TaxesAndTotals.get_total_for_discount_amount`

---

<a id="e-ctl-acc-388"></a>

### E-CTL-ACC-388 · Preview settlement guards

`state` · trigger `client` · applies to Sales Invoice, POS Invoice, Purchase Invoice · confidence high

During totals preview invoke advance calculation only on nonreturns of Sales Invoice, POS Invoice or Purchase Invoice below cancelled status. Sum individually rounded advances and round at total advance precision. Clear automatic write-off before outstanding, then calculate write-off. Outstanding first recalculates payments for selling invoice returns including POS Invoice. Skip remaining outstanding work for any return, positive document status or sales or purchase invoice where company equals represented company.

**Conditions**

- During totals preview invoke advance calculation only on nonreturns of Sales Invoice, POS Invoice or Purchase Invoice below cancelled status.
- Clear automatic write-off before outstanding, then calculate write-off.
- Outstanding first recalculates payments for selling invoice returns including POS Invoice.
- Skip remaining outstanding work for any return, positive document status or sales or purchase invoice where company equals represented company.

**Steps**

1. During totals preview invoke advance calculation only on nonreturns of Sales Invoice, POS Invoice or Purchase Invoice below cancelled status.
2. Sum individually rounded advances and round at total advance precision.
3. Clear automatic write-off before outstanding, then calculate write-off.
4. Outstanding first recalculates payments for selling invoice returns including POS Invoice.
5. Skip remaining outstanding work for any return, positive document status or sales or purchase invoice where company equals represented company.

**Evidence** [taxes_and_totals.js L1155–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1155-L1188) `TaxesAndTotals.calculate_total_advance`; [taxes_and_totals.js L50–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L50-L61) `TaxesAndTotals.calculate_taxes_and_totals`

---

<a id="e-ctl-acc-389"></a>

### E-CTL-ACC-389 · Preview outstanding

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice, Purchase Invoice · confidence high

Skip returns, positive document status and internal sales or purchase invoices where company equals represented company. For sales, purchase and point-of-sale invoices round totals, advances and write-off. Prefer rounded totals and use base amounts when party currency differs, rounding due at matching grand precision. Round, convert and refresh paid amounts. For selling invoices reduce default payment target for redeemed loyalty, dividing loyalty by rate for matching party and transaction currencies and rounding reduced target at base grand precision. Recompute payments then change. Round final outstanding at its precision. For differing currencies round the selected base total at base grand precision before subtraction. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Conditions**

- Skip returns, positive document status and internal sales or purchase invoices where company equals represented company.
- For sales, purchase and point-of-sale invoices round totals, advances and write-off.
- Prefer rounded totals and use base amounts when party currency differs, rounding due at matching grand precision.
- For selling invoices reduce default payment target for redeemed loyalty, dividing loyalty by rate for matching party and transaction currencies and rounding reduced target at base grand precision.
- For differing currencies round the selected base total at base grand precision before subtraction.
- For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Steps**

1. Skip returns, positive document status and internal sales or purchase invoices where company equals represented company.
2. For sales, purchase and point-of-sale invoices round totals, advances and write-off.
3. Prefer rounded totals and use base amounts when party currency differs, rounding due at matching grand precision.
4. Round, convert and refresh paid amounts.
5. For selling invoices reduce default payment target for redeemed loyalty, dividing loyalty by rate for matching party and transaction currencies and rounding reduced target at base grand precision.
6. Recompute payments then change.
7. Round final outstanding at its precision.
8. For differing currencies round the selected base total at base grand precision before subtraction.
9. For each conversion round the source at its own precision before multiplying by the conversion rate and round the result at the corresponding base field precision.

**Formula**

Outstanding = selected total − advances − selected write-off − selected paid + selected change.

**Evidence** [taxes_and_totals.js L1190–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1190-L1244) `TaxesAndTotals.calculate_outstanding_amount`; [taxes_and_totals.js L1171–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1171-L1178) `TaxesAndTotals.is_internal_invoice`; [taxes_and_totals.js L1180–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1180-L1189) `TaxesAndTotals.calculate_outstanding_amount`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`

---

<a id="e-ctl-acc-390"></a>

### E-CTL-ACC-390 · Preview refund selection

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

On a return marked point-of-sale for Sales Invoice or POS Invoice use rounded or fallback grand total less advances and write-off at grand precision, dividing advances by rate when party currency differs. Preserve payments if the sum rounded at grand precision matches. Otherwise for a linked return look up authorized original payment rows under [E-CTL-ACC-418](/kb/rules/e-ctl-acc-4/#e-ctl-acc-418), including zero amounts and repeated modes. Only if exactly one row is returned give the full payable to every matching current mode and zero all others. For no link or any other row count assign the full payable to each default row and zero the others. Refresh after changes and recalculate paid totals after the refund check.

**Conditions**

- On a return marked point-of-sale for Sales Invoice or POS Invoice use rounded or fallback grand total less advances and write-off at grand precision, dividing advances by rate when party currency differs.
- Preserve payments if the sum rounded at grand precision matches.
- Otherwise for a linked return look up authorized original payment rows under [E-CTL-ACC-418](/kb/rules/e-ctl-acc-4/#e-ctl-acc-418), including zero amounts and repeated modes.
- Only if exactly one row is returned give the full payable to every matching current mode and zero all others.
- For no link or any other row count assign the full payable to each default row and zero the others.
- Refresh after changes and recalculate paid totals after the refund check.

**Steps**

1. On a return marked point-of-sale for Sales Invoice or POS Invoice use rounded or fallback grand total less advances and write-off at grand precision, dividing advances by rate when party currency differs.
2. Preserve payments if the sum rounded at grand precision matches.
3. Otherwise for a linked return look up authorized original payment rows under [E-CTL-ACC-418](/kb/rules/e-ctl-acc-4/#e-ctl-acc-418), including zero amounts and repeated modes.
4. Only if exactly one row is returned give the full payable to every matching current mode and zero all others.
5. For no link or any other row count assign the full payable to each default row and zero the others.
6. Refresh after changes and recalculate paid totals after the refund check.

**Refused when**

- Reject another parent type as invalid.
- Deny retrieval without access to the original invoice.

**Formula**

Refund = round(selected invoice total − invoice-currency advances − write-off, grand precision).

**Evidence** [taxes_and_totals.js L1246–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1246-L1310) `TaxesAndTotals.set_total_amount_to_default_mop`; [sales_and_purchase_return.py L1892–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1892-L1892) `<module>`; [sales_and_purchase_return.py L1896–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1896-L1909) `get_payment_data`; [taxes_and_totals.js L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L63-L69) `TaxesAndTotals.calculate_taxes_and_totals`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-ctl-acc-391"></a>

### E-CTL-ACC-391 · Preview default tender

`defaulting` · trigger `client` · applies to Transaction previews · confidence high

Require `is_pos`, enabled form `set_default_payment` and `update_paid_amount` omitted or truthy. Put a positive due amount into the first default row. For matching party and invoice currencies multiply by conversion rate for base, otherwise divide for transaction. Round at row amount precisions. Clear other transaction payments only when `paid_amount` is truthy.

**Conditions**

- Require `is_pos`, enabled form `set_default_payment` and `update_paid_amount` omitted or truthy.
- For matching party and invoice currencies multiply by conversion rate for base, otherwise divide for transaction.
- Clear other transaction payments only when `paid_amount` is truthy.

**Steps**

1. Require `is_pos`, enabled form `set_default_payment` and `update_paid_amount` omitted or truthy.
2. Put a positive due amount into the first default row.
3. For matching party and invoice currencies multiply by conversion rate for base, otherwise divide for transaction.
4. Round at row amount precisions.
5. Clear other transaction payments only when `paid_amount` is truthy.

**Edge cases**

- For matching party and invoice currencies multiply by conversion rate for base, otherwise divide for transaction.

**Evidence** [taxes_and_totals.js L1312–1350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1312-L1350) `TaxesAndTotals.set_default_payment`

---

<a id="e-ctl-acc-392"></a>

### E-CTL-ACC-392 · Preview payment aggregation

`calculation` · trigger `client` · applies to Transaction previews · confidence high

For point-of-sale payments write each tender times the conversion rate back to the row’s `base_amount` at that row’s base amount precision. Sum tenders and stored base amounts separately from zero. Outside point-of-sale clear payment rows unless returning, without summing them. Add redeemed nonzero loyalty to base and its value divided by conversion rate rounded at paid precision to transaction paid. Set both totals through the form at their respective precisions.

**Conditions**

- For point-of-sale payments write each tender times the conversion rate back to the row’s `base_amount` at that row’s base amount precision.
- Outside point-of-sale clear payment rows unless returning, without summing them.

**Steps**

1. For point-of-sale payments write each tender times the conversion rate back to the row’s `base_amount` at that row’s base amount precision.
2. Sum tenders and stored base amounts separately from zero.
3. Outside point-of-sale clear payment rows unless returning, without summing them.
4. Add redeemed nonzero loyalty to base and its value divided by conversion rate rounded at paid precision to transaction paid.
5. Set both totals through the form at their respective precisions.

**Formula**

Transaction paid = tender sum + round(eligible `loyalty_amount` / `conversion_rate`, payment precision).

**Evidence** [taxes_and_totals.js L1352–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1352-L1378) `TaxesAndTotals.calculate_paid_amount`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-393"></a>

### E-CTL-ACC-393 · Preview cash excess

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

Reset both change fields. Only for nonreturn Sales Invoice or POS Invoice with a Cash row and transaction payment above rounded or fallback grand amount compute each currency's excess independently.

**Conditions**

- Reset both change fields.
- Only for nonreturn Sales Invoice or POS Invoice with a Cash row and transaction payment above rounded or fallback grand amount compute each currency's excess independently.

**Edge cases**

- Only for nonreturn Sales Invoice or POS Invoice with a Cash row and transaction payment above rounded or fallback grand amount compute each currency's excess independently.

**Formula**

Change = round(payment − corresponding rounded or fallback grand amount, matching change precision).

**Evidence** [taxes_and_totals.js L1380–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1380-L1406) `TaxesAndTotals.calculate_change_amount`

---

<a id="e-ctl-acc-394"></a>

### E-CTL-ACC-394 · Preview write-off

`calculation` · trigger `client` · applies to Transaction previews · confidence high

When automatic write-off is active round outstanding at write-off precision and convert the result at base write-off precision. Repeat outstanding calculation with default tender assignment disabled. Paid-field updates and tender calculations still run where eligible under [E-CTL-ACC-388](/kb/rules/e-ctl-acc-4/#e-ctl-acc-388) and [E-CTL-ACC-389](/kb/rules/e-ctl-acc-4/#e-ctl-acc-389). Otherwise preserve current values.

**Conditions**

- When automatic write-off is active round outstanding at write-off precision and convert the result at base write-off precision.
- Repeat outstanding calculation with default tender assignment disabled.
- Paid-field updates and tender calculations still run where eligible under [E-CTL-ACC-388](/kb/rules/e-ctl-acc-4/#e-ctl-acc-388) and [E-CTL-ACC-389](/kb/rules/e-ctl-acc-4/#e-ctl-acc-389).
- Otherwise preserve current values.

**Steps**

1. When automatic write-off is active round outstanding at write-off precision and convert the result at base write-off precision.
2. Repeat outstanding calculation with default tender assignment disabled.
3. Paid-field updates and tender calculations still run where eligible under [E-CTL-ACC-388](/kb/rules/e-ctl-acc-4/#e-ctl-acc-388) and [E-CTL-ACC-389](/kb/rules/e-ctl-acc-4/#e-ctl-acc-389).
4. Otherwise preserve current values.

**Formula**

Base write-off = round(`write_off_amount` × `conversion_rate`, base write-off precision).

**Evidence** [taxes_and_totals.js L1408–1421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1408-L1421) `TaxesAndTotals.calculate_write_off_amount`; [taxes_and_totals.js L1155–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1155-L1188) `TaxesAndTotals.calculate_total_advance`; [taxes_and_totals.js L50–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L50-L61) `TaxesAndTotals.calculate_taxes_and_totals`; [taxes_and_totals.js L1190–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1190-L1244) `TaxesAndTotals.calculate_outstanding_amount`; [taxes_and_totals.js L1171–1178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1171-L1178) `TaxesAndTotals.is_internal_invoice`; [taxes_and_totals.js L1180–1189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1180-L1189) `TaxesAndTotals.calculate_outstanding_amount`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`; [taxes_and_totals.js L1312–1350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1312-L1350) `TaxesAndTotals.set_default_payment`; [taxes_and_totals.js L1352–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1352-L1378) `TaxesAndTotals.calculate_paid_amount`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-ctl-acc-395"></a>

### E-CTL-ACC-395 · Fiscal year precedence

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Choose `posting_date` if defined by metadata, otherwise `transaction_date` if supported. Skip when the chosen field or its value is absent. Use cached enabled fiscal years by company. When company is specified include its explicit years before unrestricted years and exclude other company restrictions. Within each priority prefer later starts. Select the first interval containing the date inclusively. With a fiscal year field replace an unmatched value with that selected year.

**Conditions**

- Choose `posting_date` if defined by metadata, otherwise `transaction_date` if supported.
- Skip when the chosen field or its value is absent.
- When company is specified include its explicit years before unrestricted years and exclude other company restrictions.
- With a fiscal year field replace an unmatched value with that selected year.

**Steps**

1. Choose `posting_date` if defined by metadata, otherwise `transaction_date` if supported.
2. Skip when the chosen field or its value is absent.
3. Use cached enabled fiscal years by company.
4. When company is specified include its explicit years before unrestricted years and exclude other company restrictions.
5. Within each priority prefer later starts.
6. Select the first interval containing the date inclusively.
7. With a fiscal year field replace an unmatched value with that selected year.

**Refused when**

- Reject a date outside all eligible years and give its label, date and company if supplied.

**Evidence** [accounts_controller.py L1050–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1050-L1073) `AccountsController.validate_date_with_fiscal_year`; [utils.py L99–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [utils.py L191–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L191-L195) `validate_fiscal_year`; [utils.py L66–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L96) `get_fiscal_year`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-396"></a>

### E-CTL-ACC-396 · Credit term deadline

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Outside the early-date import correction use the invoice date basis as lower bound. With a template start at bill or posting date. For each term advance from the running date by credit days, by credit days from month end or otherwise to month end after credit months, never moving backwards. Later maturity requires the configured role and then warns of excess days.

**Conditions**

- Outside the early-date import correction use the invoice date basis as lower bound.
- With a template start at bill or posting date.
- For each term advance from the running date by credit days, by credit days from month end or otherwise to month end after credit months, never moving backwards.
- Later maturity requires the configured role and then warns of excess days.

**Steps**

1. Outside the early-date import correction use the invoice date basis as lower bound.
2. With a template start at bill or posting date.
3. For each term advance from the running date by credit days, by credit days from month end or otherwise to month end after credit months, never moving backwards.
4. Later maturity requires the configured role and then warns of excess days.

**Settings**

- Accounts Settings.`credit_controller` permits extended maturity.

**Refused when**

- Reject a due date before the applicable posting or supplier invoice date.
- Without the authorized role reject a due date after the calculated template limit.

**Edge cases**

- For each term advance from the running date by credit days, by credit days from month end or otherwise to month end after credit months, never moving backwards.

**Evidence** [accounts_controller.py L1250–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1250-L1273) `AccountsController.validate_due_date`; [party.py L799–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L799-L810) `validate_due_date`; [party.py L813–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L813-L832) `validate_due_date_with_template`; [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`

---

<a id="e-ctl-acc-397"></a>

### E-CTL-ACC-397 · Discount date ordering

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation · confidence high

Outside point-of-sale Sales Invoice clear `discount_date` when the discount is zero. Skip comparison if either date is missing. Otherwise compare calendar days.

**Conditions**

- Outside point-of-sale Sales Invoice clear `discount_date` when the discount is zero.
- Skip comparison if either date is missing.
- Otherwise compare calendar days.

**Steps**

1. Outside point-of-sale Sales Invoice clear `discount_date` when the discount is zero.
2. Skip comparison if either date is missing.
3. Otherwise compare calendar days.

**Refused when**

- Reject a discount date later than due date and identify the schedule row.

**Edge cases**

- Outside point-of-sale Sales Invoice clear `discount_date` when the discount is zero.
- Skip comparison if either date is missing.
- Otherwise compare calendar days.

**Evidence** [accounts_controller.py L3325–3331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3325-L3331) `AccountsController.validate_payment_schedule_dates`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

---

<a id="e-ctl-acc-398"></a>

### E-CTL-ACC-398 · Party restriction predicate

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Read Party Specific Item rules ignoring permission filters for the exact party and its group including ancestors. Without rules return no predicate. Accept any matching Item name or variant template, any selected Item Group or descendant by nested set bounds, or a selected Brand. Match empty brand and variant values as empty text.

**Conditions**

- Read Party Specific Item rules ignoring permission filters for the exact party and its group including ancestors.
- Without rules return no predicate.
- Match empty brand and variant values as empty text.

**Steps**

1. Read Party Specific Item rules ignoring permission filters for the exact party and its group including ancestors.
2. Without rules return no predicate.
3. Accept any matching Item name or variant template, any selected Item Group or descendant by nested set bounds, or a selected Brand.
4. Match empty brand and variant values as empty text.

**Edge cases**

- Without rules return no predicate.
- Match empty brand and variant values as empty text.

**Evidence** [accounts_controller.py L2927–2939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2927-L2939) `AccountsController.validate_party_specific_items`; [party_specific_item.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L46-L48) `get_allowed_items_condition`; [party_specific_item.py L51–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L51-L62) `get_group_ancestors`; [party_specific_item.py L65–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L65-L79) `get_rules_condition`; [party_specific_item.py L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L82-L92) `get_item_group_subtree_query`; [party_specific_item.py L173–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/party_specific_item/party_specific_item.py#L173-L189) `get_party_rules`

---

<a id="e-ctl-acc-399"></a>

### E-CTL-ACC-399 · Promotion test price

`calculation` · trigger `called-by:AccountsController.validate_applied_pricing_rules` · applies to Accounts transactions · confidence high

Normalize the pricing rule unit. Apply a Rate adjustment before the rule margin or other adjustments after the margin. Return no comparison when the resulting margin-inclusive basis is zero. Otherwise deduct the computed amount discount. The check passes when there is no comparison rate or the numeric item rate is at most the comparison rate rounded at item rate precision.

**Conditions**

- Apply a Rate adjustment before the rule margin or other adjustments after the margin.
- Return no comparison when the resulting margin-inclusive basis is zero.
- Otherwise deduct the computed amount discount.
- The check passes when there is no comparison rate or the numeric item rate is at most the comparison rate rounded at item rate precision.

**Steps**

1. Normalize the pricing rule unit.
2. Apply a Rate adjustment before the rule margin or other adjustments after the margin.
3. Return no comparison when the resulting margin-inclusive basis is zero.
4. Otherwise deduct the computed amount discount.
5. The check passes when there is no comparison rate or the numeric item rate is at most the comparison rate rounded at item rate precision.

**Formula**

Comparison rate = rate with rule margin − `discount_amount`.

**Evidence** [accounts_controller.py L4503–4515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4503-L4515) `is_pricing_rule_given`; [pricing_rule.py L812–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L812-L828) `get_rate_by_pricing_rule`

---

<a id="e-ctl-acc-400"></a>

### E-CTL-ACC-400 · Shipping charge amount

`calculation` · trigger `called-by:ShippingRule.apply` · applies to Accounts transactions · confidence high

With a selected rule and shipping address, check the permitted countries before computing shipping. For a selected shipping rule use fixed amount, base net total bands or total net weight bands. Take the first band with no upper limit regardless of lower limit or both bounds inclusive. Unmatched bands yield zero. Convert only for foreign documents and apply to the tax table. After application through the controller, recalculate taxes and totals.

**Conditions**

- With a selected rule and shipping address, check the permitted countries before computing shipping.
- For a selected shipping rule use fixed amount, base net total bands or total net weight bands.
- Take the first band with no upper limit regardless of lower limit or both bounds inclusive.
- Convert only for foreign documents and apply to the tax table.
- After application through the controller, recalculate taxes and totals.

**Steps**

1. With a selected rule and shipping address, check the permitted countries before computing shipping.
2. For a selected shipping rule use fixed amount, base net total bands or total net weight bands.
3. Take the first band with no upper limit regardless of lower limit or both bounds inclusive.
4. Unmatched bands yield zero.
5. Convert only for foreign documents and apply to the tax table.
6. After application through the controller, recalculate taxes and totals.

**Refused when**

- Require a country if absent from that shipping address.
- Reject a country outside the configured list and identify it.

**Formula**

Foreign shipping = round(company shipping / `conversion_rate`, 2 decimals).

**Evidence** [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`; [taxes_and_totals.py L548–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L548-L557) `calculate_taxes_and_totals.calculate_shipping_charges`; [shipping_rule.py L102–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L102-L131) `ShippingRule.apply`; [shipping_rule.py L133–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L133-L138) `ShippingRule.get_shipping_amount_from_rules`; [shipping_rule.py L140–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L140-L153) `ShippingRule.validate_countries`

---

<a id="e-ctl-acc-401"></a>

### E-CTL-ACC-401 · Freight country

`validation` · trigger `called-by:ShippingRule.apply` · applies to Accounts transactions · confidence high

Check country only with a shipping address and a nonempty rule country list. Otherwise skip geographic restrictions.

**Conditions**

- Check country only with a shipping address and a nonempty rule country list.
- Otherwise skip geographic restrictions.

**Refused when**

- Require a country if absent from that shipping address.
- Reject a country outside the configured list and identify it.

**Edge cases**

- Otherwise skip geographic restrictions.

**Evidence** [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`; [shipping_rule.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L108-L110) `ShippingRule.apply`; [shipping_rule.py L140–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L140-L153) `ShippingRule.validate_countries`

---

<a id="e-ctl-acc-402"></a>

### E-CTL-ACC-402 · Shipping tax upsert

`state` · trigger `api:erpnext.controllers.accounts_controller.AccountsController.apply_shipping_rule` · applies to Accounts transactions · confidence high

Skip application and recalculation without a selected shipping rule. Require matching sales or purchase tax metadata. Use Actual with the shipping account and center and the tax child type for the rule direction. Buying requires direction Add. Use category Valuation and Total when any stock or asset item exists, or Total otherwise. Match these attributes allowing null, empty or company default center when unconfigured. Replace the last matching amount, otherwise append with the rule label. Recalculate taxes and totals after successful application.

**Conditions**

- Skip application and recalculation without a selected shipping rule.
- Require matching sales or purchase tax metadata.
- Use Actual with the shipping account and center and the tax child type for the rule direction.
- Buying requires direction Add. Use category Valuation and Total when any stock or asset item exists, or Total otherwise.
- Match these attributes allowing null, empty or company default center when unconfigured.
- Replace the last matching amount, otherwise append with the rule label.
- Recalculate taxes and totals after successful application.

**Steps**

1. Skip application and recalculation without a selected shipping rule.
2. Require matching sales or purchase tax metadata.
3. Use Actual with the shipping account and center and the tax child type for the rule direction.
4. Buying requires direction Add. Use category Valuation and Total when any stock or asset item exists, or Total otherwise.
5. Match these attributes allowing null, empty or company default center when unconfigured.
6. Replace the last matching amount, otherwise append with the rule label.
7. Recalculate taxes and totals after successful application.

**Refused when**

- Reject a Selling rule without sales tax metadata.
- Reject a buying rule without purchase tax metadata.

**Evidence** [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`; [shipping_rule.py L155–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L155-L191) `ShippingRule.add_shipping_rule_to_tax_table`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `AccountsController.get_stock_items`; [accounts_controller.py L2794–2802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2794-L2802) `AccountsController.get_asset_items`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-403"></a>

### E-CTL-ACC-403 · Rounding defaults

`validation` · trigger `called-by:get_gl_entries` · applies to Sales Invoice, Purchase Invoice · confidence high

Read company `round_off_account` and `round_off_cost_center` before testing the residual. Fall back to `default_expense_account` for a missing account. Unless company defaults are forced prefer a populated stored Purchase Invoice center where supported.

**Conditions**

- Read company `round_off_account` and `round_off_cost_center` before testing the residual.
- Fall back to `default_expense_account` for a missing account.
- Unless company defaults are forced prefer a populated stored Purchase Invoice center where supported.

**Steps**

1. Read company `round_off_account` and `round_off_cost_center` before testing the residual.
2. Fall back to `default_expense_account` for a missing account.
3. Unless company defaults are forced prefer a populated stored Purchase Invoice center where supported.

**Settings**

- Company.`round_off_account` and `round_off_cost_center` supply the defaults.

**Refused when**

- If both accounts are absent request a rounding account on company.
- If no center resolves request a rounding center on company.

**Edge cases**

- Fall back to `default_expense_account` for a missing account.

**Evidence** [accounts_controller.py L2086–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2086-L2093) `AccountsController.make_precision_loss_gl_entry`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`; [sales_invoice.py L2015–2022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2015-L2022) `SalesInvoice.get_gl_entries`; [purchase_invoice.py L1114–1120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1114-L1120) `PurchaseInvoice.get_gl_entries`

---

<a id="e-ctl-acc-404"></a>

### E-CTL-ACC-404 · Resolve deferred return rows

`state` · trigger `called-by:get_gl_entries` · applies to Sales Invoice · confidence high

Use ordinary item income when deferral is disabled and deferred revenue on enabled nonreturns. For deferred returns require both original invoice and item links and membership by return row name in the qualifying set. Accept a supplied set even if empty. Otherwise, with linked candidates, lock the original and retain current uncancelled ledger matches by detail and deferred account. Add remaining candidates only for enabled originals with the same account and zero recognition in both currencies. Use ordinary income for other returns. Separately require the historical excess-credit test in [E-CTL-ACC-215](/kb/rules/e-ctl-acc-2/#e-ctl-acc-215) for deferred discount reversal.

**Conditions**

- Use ordinary item income when deferral is disabled and deferred revenue on enabled nonreturns.
- For deferred returns require both original invoice and item links and membership by return row name in the qualifying set.
- Accept a supplied set even if empty.
- Otherwise, with linked candidates, lock the original and retain current uncancelled ledger matches by detail and deferred account.
- Add remaining candidates only for enabled originals with the same account and zero recognition in both currencies.
- Use ordinary income for other returns.
- Separately require the historical excess-credit test in [E-CTL-ACC-215](/kb/rules/e-ctl-acc-2/#e-ctl-acc-215) for deferred discount reversal.

**Steps**

1. Use ordinary item income when deferral is disabled and deferred revenue on enabled nonreturns.
2. For deferred returns require both original invoice and item links and membership by return row name in the qualifying set.
3. Accept a supplied set even if empty.
4. Otherwise, with linked candidates, lock the original and retain current uncancelled ledger matches by detail and deferred account.
5. Add remaining candidates only for enabled originals with the same account and zero recognition in both currencies.
6. Use ordinary income for other returns.
7. Separately require the historical excess-credit test in [E-CTL-ACC-215](/kb/rules/e-ctl-acc-2/#e-ctl-acc-215) for deferred discount reversal.

**Evidence** [sales_invoice.py L2200–2212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2200-L2212) `SalesInvoice.get_item_income_account`; [sales_invoice.py L2259–2302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2259-L2302) `SalesInvoice.get_deferred_return_items`; [accounts_controller.py L2538–2542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2538-L2542) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L2214–2221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2214-L2221) `SalesInvoice.reverses_discount_in_deferred_revenue`; [sales_invoice.py L2223–2257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2223-L2257) `SalesInvoice.get_deferred_accounts_with_discount`

**Tests cited** `TestSalesInvoice.test_return_reverses_discount_where_original_invoice_booked_it`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-405"></a>

### E-CTL-ACC-405 · Bank unlinking

`state` · trigger `on_cancel` · applies to Accounts transactions · confidence high

On cancellation find Bank Transaction parents through payment rows matching voucher type and name. Skip cancelled bank transactions, remove matching payment rows and save only modified parents.

**Conditions**

- On cancellation find Bank Transaction parents through payment rows matching voucher type and name.
- Skip cancelled bank transactions, remove matching payment rows and save only modified parents.

**Edge cases**

- Skip cancelled bank transactions, remove matching payment rows and save only modified parents.

**Evidence** [accounts_controller.py L2420–2420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2420-L2420) `AccountsController.on_cancel`; [bank_transaction.py L569–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L569-L574) `get_reconciled_bank_transactions`; [bank_transaction.py L577–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_transaction/bank_transaction.py#L577-L592) `remove_from_bank_transaction`

---

<a id="e-ctl-acc-406"></a>

### E-CTL-ACC-406 · Common journal cancellation

`state` · trigger `on_cancel` · applies to Accounts transactions · confidence high

Only for sales and purchase invoices with common accounting enabled and an existing party link, look up one submitted journal account referencing the invoice. Cancel its parent only if submitted and system-generated. No subtype filter is applied.

**Conditions**

- Only for sales and purchase invoices with common accounting enabled and an existing party link, look up one submitted journal account referencing the invoice.
- Cancel its parent only if submitted and system-generated.

**Steps**

1. Only for sales and purchase invoices with common accounting enabled and an existing party link, look up one submitted journal account referencing the invoice.
2. Cancel its parent only if submitted and system-generated.
3. No subtype filter is applied.

**Settings**

- Accounts Settings.`enable_common_party_accounting` gates cancellation too.

**Evidence** [accounts_controller.py L2427–2427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2427-L2427) `AccountsController.on_cancel`; [utils.py L949–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L949-L986) `cancel_common_party_journal`

**Tests cited** `TestSalesInvoice.test_sales_invoice_cancel_with_common_party_advance_jv`

---

<a id="e-ctl-acc-407"></a>

### E-CTL-ACC-407 · Release journal references

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry, Sales Order, Purchase Order · confidence high

On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order. When payment unlinking runs, first find matching journal account rows below cancelled status. If any exist clear reference and advance voucher type and number on matching rows, update modification time and user and announce linked journals. The write itself does not repeat the status filter. Continue with payment references, accounting ledgers and invoice advances.

**Conditions**

- On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order.
- When payment unlinking runs, first find matching journal account rows below cancelled status.
- If any exist clear reference and advance voucher type and number on matching rows, update modification time and user and announce linked journals.
- Continue with payment references, accounting ledgers and invoice advances.

**Steps**

1. On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order.
2. When payment unlinking runs, first find matching journal account rows below cancelled status.
3. If any exist clear reference and advance voucher type and number on matching rows, update modification time and user and announce linked journals.
4. The write itself does not repeat the status filter.
5. Continue with payment references, accounting ledgers and invoice advances.

**Settings**

- Accounts Settings.`unlink_payment_on_cancellation_of_invoice` enables unlinking for this whole group.
- Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` enables payment removal and advance refresh.

**Evidence** [accounts_controller.py L2429–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2429-L2435) `AccountsController.on_cancel`; [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [utils.py L1067–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1067-L1099) `remove_ref_doc_link_from_jv`; [accounts_controller.py L2410–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2430) `AccountsController.on_cancel`; [accounts_controller.py L2432–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2438) `AccountsController.on_cancel`

---

<a id="e-ctl-acc-408"></a>

### E-CTL-ACC-408 · Restore transferred order advances

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry, Sales Order, Purchase Order · confidence high

On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order. On unlink select matching noncancelled Payment Entry references. For a payment request with both advance voucher identifiers and nonzero allocation, add it back to the first submitted order reference under that payment and request. If absent insert a submitted reference with same index, request, account and rate and allocation as both outstanding and allocated. Use source account currency for Receive and target otherwise, taking base totals for company currency and transaction totals otherwise, preferring rounded values.

**Conditions**

- On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order.
- On unlink select matching noncancelled Payment Entry references.
- For a payment request with both advance voucher identifiers and nonzero allocation, add it back to the first submitted order reference under that payment and request.
- If absent insert a submitted reference with same index, request, account and rate and allocation as both outstanding and allocated.
- Use source account currency for Receive and target otherwise, taking base totals for company currency and transaction totals otherwise, preferring rounded values.

**Steps**

1. On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order.
2. On unlink select matching noncancelled Payment Entry references.
3. For a payment request with both advance voucher identifiers and nonzero allocation, add it back to the first submitted order reference under that payment and request.
4. If absent insert a submitted reference with same index, request, account and rate and allocation as both outstanding and allocated.
5. Use source account currency for Receive and target otherwise, taking base totals for company currency and transaction totals otherwise, preferring rounded values.

**Settings**

- Accounts Settings.`unlink_payment_on_cancellation_of_invoice` enables unlinking for this whole group.
- Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` enables payment removal and advance refresh.

**Evidence** [accounts_controller.py L2429–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2429-L2435) `AccountsController.on_cancel`; [utils.py L1109–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1205) `remove_ref_doc_link_from_pe`; [accounts_controller.py L2410–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2430) `AccountsController.on_cancel`; [accounts_controller.py L2432–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2438) `AccountsController.on_cancel`

---

<a id="e-ctl-acc-409"></a>

### E-CTL-ACC-409 · Rebalance unlinked payments

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry, Sales Order, Purchase Order · confidence high

On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order. Cancel request allocations only on nontransferred rows. Zero removed allocations and stamp user and time. Recalculate each payment, temporarily restoring each removed amount to reverse its advance entries then zeroing it, clearing unused references and validating direction. Repost advance ledger for submitted payments without separate booking. Write both allocated totals and unallocated amount, refresh affected advance vouchers and notify.

**Conditions**

- On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order.
- Cancel request allocations only on nontransferred rows.
- Repost advance ledger for submitted payments without separate booking.

**Steps**

1. On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order.
2. Cancel request allocations only on nontransferred rows.
3. Zero removed allocations and stamp user and time.
4. Recalculate each payment, temporarily restoring each removed amount to reverse its advance entries then zeroing it, clearing unused references and validating direction.
5. Repost advance ledger for submitted payments without separate booking.
6. Write both allocated totals and unallocated amount, refresh affected advance vouchers and notify.

**Settings**

- Accounts Settings.`unlink_payment_on_cancellation_of_invoice` enables unlinking for this whole group.
- Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` enables payment removal and advance refresh.

**Refused when**

- If recalculation, reversal, clearing or validation fails stop unlinking and request manual payment cancellation.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Original advance entry counterpart | Original advance entry counterpart | Original amount of each removed reference | The payment service reverses each removed advance reference. |

**Evidence** [accounts_controller.py L2429–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2429-L2435) `AccountsController.on_cancel`; [utils.py L1207–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1274) `remove_ref_doc_link_from_pe`; [accounts_controller.py L2410–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2430) `AccountsController.on_cancel`; [accounts_controller.py L2432–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2438) `AccountsController.on_cancel`

---

<a id="e-ctl-acc-410"></a>

### E-CTL-ACC-410 · Release accounting references

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice, Journal Entry, Payment Entry, Sales Order, Purchase Order · confidence high

On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order. On unlink clear opposing voucher type and identity on matching general ledger rows. Redirect nondelinked matching payment entries against their own voucher. Mark active advance ledger rows delinked for either voucher side. Stamp modification user and time. For sales and purchase invoices delete advance children matching the optional payment name, which is null here.

**Conditions**

- On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order.
- On unlink clear opposing voucher type and identity on matching general ledger rows.
- Mark active advance ledger rows delinked for either voucher side.
- For sales and purchase invoices delete advance children matching the optional payment name, which is null here.

**Steps**

1. On cancellation require the invoice unlink setting for Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry, or the advance unlink setting for Sales Order or Purchase Order.
2. On unlink clear opposing voucher type and identity on matching general ledger rows.
3. Redirect nondelinked matching payment entries against their own voucher.
4. Mark active advance ledger rows delinked for either voucher side.
5. Stamp modification user and time.
6. For sales and purchase invoices delete advance children matching the optional payment name, which is null here.

**Settings**

- Accounts Settings.`unlink_payment_on_cancellation_of_invoice` enables unlinking for this whole group.
- Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` enables payment removal and advance refresh.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | No new debit | No new credit | Reference update only | Clear general references, point active payments to themselves and delink advances. |
| general | No new debit | No new credit | Reference update only | Clear general references, point active payments to themselves and delink advances. |

**Evidence** [accounts_controller.py L2429–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2429-L2435) `AccountsController.on_cancel`; [utils.py L989–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L989-L1040) `update_accounting_ledgers_after_reference_removal`; [utils.py L1043–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1043-L1057) `remove_ref_from_advance_section`; [accounts_controller.py L2410–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2410-L2430) `AccountsController.on_cancel`; [accounts_controller.py L2432–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2432-L2438) `AccountsController.on_cancel`

---

<a id="e-ctl-acc-411"></a>

### E-CTL-ACC-411 · Open reservation keys

`calculation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order · confidence high

For a picked sales order restrict to submitted reservations matching voucher and type with `delivered_qty` strictly below `reserved_qty`. Aggregate by `voucher_detail_no` before mapping packed rows to parents.

**Conditions**

- For a picked sales order restrict to submitted reservations matching voucher and type with `delivered_qty` strictly below `reserved_qty`.
- Aggregate by `voucher_detail_no` before mapping packed rows to parents.

**Steps**

1. For a picked sales order restrict to submitted reservations matching voucher and type with `delivered_qty` strictly below `reserved_qty`.
2. Aggregate by `voucher_detail_no` before mapping packed rows to parents.

**Formula**

Remaining = sum of `reserved_qty` − sum of `delivered_qty`.

**Evidence** [accounts_controller.py L4673–4684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4673-L4684) `get_rows_with_kept_reservation`; [stock_reservation_entry.py L1066–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1085) `get_sre_reserved_qty_details_for_voucher`

---

<a id="e-ctl-acc-412"></a>

### E-CTL-ACC-412 · Blanket increase limit

`validation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order · confidence high

Only for Sales Order or Purchase Order edits, process net increases in sorted blanket order and item order and lock each affected blanket for update before validation. For positive aggregated changes on matching blanket item codes with nonzero blanket quantity, compare the increase and remaining allowance after rounding each at blanket quantity precision. Equality passes.

**Conditions**

- Only for Sales Order or Purchase Order edits, process net increases in sorted blanket order and item order and lock each affected blanket for update before validation.
- For positive aggregated changes on matching blanket item codes with nonzero blanket quantity, compare the increase and remaining allowance after rounding each at blanket quantity precision.

**Steps**

1. Only for Sales Order or Purchase Order edits, process net increases in sorted blanket order and item order and lock each affected blanket for update before validation.
2. For positive aggregated changes on matching blanket item codes with nonzero blanket quantity, compare the increase and remaining allowance after rounding each at blanket quantity precision.
3. Equality passes.

**Settings**

- Selling Settings.`blanket_order_allowance` applies to sales orders and Buying Settings.`blanket_order_allowance` otherwise.

**Refused when**

- Reject excess with code, allowable amount and blanket order.

**Formula**

Remaining = `qty` + `qty` × `blanket_order_allowance` / 100 − `ordered_qty`.

**Evidence** [blanket_order.py L116–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L116-L134) `BlanketOrder.validate_qty_can_be_ordered`; [accounts_controller.py L4752–4778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4752-L4778) `validate_blanket_order_changes`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-413"></a>

### E-CTL-ACC-413 · Italian address fields

`validation` · trigger `validate` · applies to Sales Invoice · confidence high

For nonopening Italian Sales Invoice check each company and customer address for pincode, city and `country_code` in order using cached address values.

**Conditions**

- For nonopening Italian Sales Invoice check each company and customer address for pincode, city and `country_code` in order using cached address values.

**Refused when**

- Reject a missing field naming the address and required electronic invoice detail.

**Evidence** [accounts_controller.py L5552–5553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5552-L5553) `validate_regional`; [hooks.py L727–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L727-L730) `<module>`; [utils.py L225–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L225-L226) `sales_invoice_validate`; [utils.py L234–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L234-L234) `sales_invoice_validate`; [utils.py L282–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L282-L282) `sales_invoice_validate`; [utils.py L439–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/italy/utils.py#L439-L448) `validate_address`

---

<a id="e-ctl-acc-414"></a>

### E-CTL-ACC-414 · Item tax date and price bands

`validation` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Accounts transactions · confidence high

Determine validity date using bill then posting then transaction date. Require enabled same-company template with `valid_from` no later than that date, treating absent start as earliest possible date. Ignore both price limits for zero maximum. Otherwise require `base_net_rate` between `minimum_net_rate` and `maximum_net_rate` inclusive.

**Conditions**

- Require enabled same-company template with `valid_from` no later than that date, treating absent start as earliest possible date.
- Ignore both price limits for zero maximum.
- Otherwise require `base_net_rate` between `minimum_net_rate` and `maximum_net_rate` inclusive.

**Steps**

1. Determine validity date using bill then posting then transaction date.
2. Require enabled same-company template with `valid_from` no later than that date, treating absent start as earliest possible date.
3. Ignore both price limits for zero maximum.
4. Otherwise require `base_net_rate` between `minimum_net_rate` and `maximum_net_rate` inclusive.

**Edge cases**

- Require enabled same-company template with `valid_from` no later than that date, treating absent start as earliest possible date.
- Ignore both price limits for zero maximum.
- Otherwise require `base_net_rate` between `minimum_net_rate` and `maximum_net_rate` inclusive.

**Evidence** [taxes_and_totals.py L112–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L112-L122) `calculate_taxes_and_totals.validate_item_tax_template`; [taxes_and_totals.py L138–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L138-L138) `calculate_taxes_and_totals.validate_item_tax_template`; [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1084–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1084-L1085) `get_item_tax_valid_from`; [get_item_details.py L1089–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1089-L1103) `is_within_valid_range`

**Tests cited** `TestSalesInvoice.test_item_tax_template_change_with_grand_total_discount`

---

<a id="e-ctl-acc-415"></a>

### E-CTL-ACC-415 · Rank item tax templates

`defaulting` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Accounts transactions · confidence high

Sort eligible taxes descending by effective start then positive maximum rate indicator. Within each parent type, parent and textual category retain all ties for highest priority. Validation returns matching category templates. Selection preserves an eligible existing choice in category or among all candidates if category has none, otherwise takes the first category match. For fresh selection try item then each successive ancestor until a match.

**Conditions**

- Within each parent type, parent and textual category retain all ties for highest priority.
- Validation returns matching category templates.
- Selection preserves an eligible existing choice in category or among all candidates if category has none, otherwise takes the first category match.
- For fresh selection try item then each successive ancestor until a match.

**Steps**

1. Sort eligible taxes descending by effective start then positive maximum rate indicator.
2. Within each parent type, parent and textual category retain all ties for highest priority.
3. Validation returns matching category templates.
4. Selection preserves an eligible existing choice in category or among all candidates if category has none, otherwise takes the first category match.
5. For fresh selection try item then each successive ancestor until a match.

**Edge cases**

- Validation returns matching category templates.
- Selection preserves an eligible existing choice in category or among all candidates if category has none, otherwise takes the first category match.

**Evidence** [taxes_and_totals.py L138–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L138-L142) `calculate_taxes_and_totals.validate_item_tax_template`; [accounts_controller.py L4543–4548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4543-L4548) `set_child_tax_template_and_map`; [get_item_details.py L1031–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1031-L1047) `_get_item_tax_template`; [get_item_details.py L1068–1077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1068-L1077) `get_latest_item_taxes`; [get_item_details.py L1080–1081](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1080-L1081) `get_item_tax_priority`; [get_item_details.py L987–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L987-L997) `get_item_tax_template`; [get_item_details.py L1000–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1000-L1008) `_get_item_tax_template_from_item_group`

---

<a id="e-ctl-acc-416"></a>

### E-CTL-ACC-416 · Item tax map contents

`defaulting` · trigger `called-by:calculate_taxes_and_totals._calculate` · applies to Accounts transactions · confidence high

Seed account rates from document taxes excluding `set_by_item_tax_template` rows. If a template exists overlay only accounts belonging to this company. Use `N/A` for `not_applicable` and the template rate otherwise. Later entries replace earlier entries for the same key. Serialize the result.

**Conditions**

- If a template exists overlay only accounts belonging to this company.
- Use `N/A` for `not_applicable` and the template rate otherwise.
- Later entries replace earlier entries for the same key.

**Steps**

1. Seed account rates from document taxes excluding `set_by_item_tax_template` rows.
2. If a template exists overlay only accounts belonging to this company.
3. Use `N/A` for `not_applicable` and the template rate otherwise.
4. Later entries replace earlier entries for the same key.
5. Serialize the result.

**Edge cases**

- Use `N/A` for `not_applicable` and the template rate otherwise.

**Evidence** [taxes_and_totals.py L188–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L188-L194) `calculate_taxes_and_totals.update_item_tax_map`; [get_item_details.py L1114–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1114-L1129) `_get_item_tax_map`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-ctl-acc-417"></a>

### E-CTL-ACC-417 · Payment mode access

`permission` · trigger `client` · applies to Forms with payment modes · confidence high

For the preview account lookup require company selection rights, a visible payment mode and selection rights on the resolved account. Resolve `default_account` by mode and company.

**Conditions**

- For the preview account lookup require company selection rights, a visible payment mode and selection rights on the resolved account.

**Refused when**

- Deny selection of an inaccessible company.
- Deny a payment mode missing from the permitted list.
- Require a configured default account if resolution fails.
- Deny selection of the resolved account when unauthorized.

**Evidence** [accounts.js L280–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L280-L292) `erpnext.accounts.pos.get_payment_mode_account`; [sales_invoice.py L3047–3052](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3047-L3052) `get_bank_cash_account`; [sales_invoice.py L3055–3062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3055-L3062) `check_mode_of_payment_permission`; [sales_invoice.py L3065–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3065-L3076) `get_mode_of_payment_account`

---

<a id="e-ctl-acc-418"></a>

### E-CTL-ACC-418 · Refund mode lookup

`permission` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

For a linked refund resolve parent type from Sales Invoice Payment by invoice name and return an empty list if absent. Require a Sales Invoice or POS Invoice with document access. Return mode and amount for each matching payment row without grouping.

**Conditions**

- For a linked refund resolve parent type from Sales Invoice Payment by invoice name and return an empty list if absent.
- Require a Sales Invoice or POS Invoice with document access.
- Return mode and amount for each matching payment row without grouping.

**Refused when**

- Reject another parent type as invalid.
- Deny retrieval without access to the original invoice.

**Edge cases**

- For a linked refund resolve parent type from Sales Invoice Payment by invoice name and return an empty list if absent.
- Return mode and amount for each matching payment row without grouping.

**Evidence** [taxes_and_totals.js L1279–1298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1279-L1298) `TaxesAndTotals.set_total_amount_to_default_mop`; [sales_and_purchase_return.py L1892–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1892-L1892) `<module>`; [sales_and_purchase_return.py L1896–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1896-L1909) `get_payment_data`

---

<a id="e-ctl-acc-419"></a>

### E-CTL-ACC-419 · Field precision

`defaulting` · trigger `called-by:calculate_taxes_and_totals._set_in_company_currency` · applies to Accounts transactions · confidence high

Cache precision by parent table and field for Currency, Float and Percent, leaving it null for unsupported fields. Prefer truthy explicit precision. For currency prefer a nonnull global currency precision then the number format precision. When enabled use a populated currency number format before the locale format. Otherwise for noncurrency fields use numeric `float_precision` or three.

**Conditions**

- Cache precision by parent table and field for Currency, Float and Percent, leaving it null for unsupported fields.
- For currency prefer a nonnull global currency precision then the number format precision.
- When enabled use a populated currency number format before the locale format.
- Otherwise for noncurrency fields use numeric `float_precision` or three.

**Steps**

1. Cache precision by parent table and field for Currency, Float and Percent, leaving it null for unsupported fields.
2. Prefer truthy explicit precision.
3. For currency prefer a nonnull global currency precision then the number format precision.
4. When enabled use a populated currency number format before the locale format.
5. Otherwise for noncurrency fields use numeric `float_precision` or three.

**Settings**

- System Settings.`use_number_format_from_currency` selects currency-specific formatting.
- The global `float_precision` supplies precision for other numeric fields.

**Edge cases**

- Cache precision by parent table and field for Currency, Float and Percent, leaving it null for unsupported fields.
- Otherwise for noncurrency fields use numeric `float_precision` or three.

**Evidence** [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [document.py L3551–3578](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3578) `Document.precision`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `get_field_precision`; [meta.py L957–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L957-L967) `get_precision_from_currency_format`

---

<a id="e-ctl-acc-420"></a>

### E-CTL-ACC-420 · Numeric conversion

`defaulting` · trigger `called-by:calculate_taxes_and_totals._set_in_company_currency` · applies to Accounts transactions · confidence high

Treat null as zero and discard commas in text. Convert to floating point, returning zero on conversion failure except invalid rounding methods. Round only for supplied precision. Prefer explicit rounding method then system choice then legacy banker rounding.

**Conditions**

- Treat null as zero and discard commas in text.
- Convert to floating point, returning zero on conversion failure except invalid rounding methods.
- Round only for supplied precision.

**Steps**

1. Treat null as zero and discard commas in text.
2. Convert to floating point, returning zero on conversion failure except invalid rounding methods.
3. Round only for supplied precision.
4. Prefer explicit rounding method then system choice then legacy banker rounding.

**Settings**

- System Settings.`rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- Reject unknown methods and identify the invalid rounding choice.

**Edge cases**

- Treat null as zero and discard commas in text.
- Convert to floating point, returning zero on conversion failure except invalid rounding methods.

**Evidence** [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

---

<a id="e-ctl-acc-421"></a>

### E-CTL-ACC-421 · Legacy banker rounding

`calculation` · trigger `called-by:calculate_taxes_and_totals._set_in_company_currency` · applies to Accounts transactions · confidence high

Round the source before conversion and the product at base precision. Use this algorithm only for legacy banker rounding, also the fallback under System Settings.`rounding_method`. Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420). Scale the signed amount by the precision multiplier and round to eight decimal places before examining the fractional part over the floor. Use nearest even for zero-precision ties. For other exact halves choose floor plus unity including negative inputs. Otherwise choose nearest integer and undo scaling.

**Conditions**

- Round the source before conversion and the product at base precision.
- Use this algorithm only for legacy banker rounding, also the fallback under System Settings.`rounding_method`.
- Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420).
- Scale the signed amount by the precision multiplier and round to eight decimal places before examining the fractional part over the floor.
- Use nearest even for zero-precision ties.
- For other exact halves choose floor plus unity including negative inputs.
- Otherwise choose nearest integer and undo scaling.

**Steps**

1. Round the source before conversion and the product at base precision.
2. Use this algorithm only for legacy banker rounding, also the fallback under System Settings.`rounding_method`.
3. Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420).
4. Scale the signed amount by the precision multiplier and round to eight decimal places before examining the fractional part over the floor.
5. Use nearest even for zero-precision ties.
6. For other exact halves choose floor plus unity including negative inputs.
7. Otherwise choose nearest integer and undo scaling.

**Settings**

- System Settings.`rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- Reject unknown methods and identify the invalid rounding choice.

**Formula**

Multiplier = 10 raised to precision.

**Evidence** [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Audit** round 2: faithful

---

<a id="e-ctl-acc-422"></a>

### E-CTL-ACC-422 · Banker rounding

`calculation` · trigger `called-by:calculate_taxes_and_totals._set_in_company_currency` · applies to Accounts transactions · confidence high

Round the source before conversion and the product at base precision. Use this algorithm only for nonlegacy banker rounding under System Settings.`rounding_method`. Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420). Return zero for zero input. Scale magnitude by ten to the requested power and round to twelve places. Return zero for zero scaled magnitude. When epsilon is below half and distance from half is strictly smaller than epsilon choose the even neighbor. Otherwise use nearest integer with even ties. Undo scaling and restore sign.

**Conditions**

- Round the source before conversion and the product at base precision.
- Use this algorithm only for nonlegacy banker rounding under System Settings.`rounding_method`.
- Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420).
- Return zero for zero input.
- Return zero for zero scaled magnitude.
- When epsilon is below half and distance from half is strictly smaller than epsilon choose the even neighbor.
- Otherwise use nearest integer with even ties.
- An unrecognized method stops rounding. An empty setting selects legacy banker rounding.

**Steps**

1. Round the source before conversion and the product at base precision.
2. Use this algorithm only for nonlegacy banker rounding under System Settings.`rounding_method`.
3. Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420).
4. Return zero for zero input.
5. Scale magnitude by ten to the requested power and round to twelve places.
6. Return zero for zero scaled magnitude.
7. When epsilon is below half and distance from half is strictly smaller than epsilon choose the even neighbor.
8. Otherwise use nearest integer with even ties.
9. Undo scaling and restore sign.

**Settings**

- System Settings.`rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- Reject unknown methods and identify the invalid rounding choice.

**Formula**

Epsilon = 2 raised to (base two logarithm of scaled magnitude − 52).

**Evidence** [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-423"></a>

### E-CTL-ACC-423 · Commercial rounding

`calculation` · trigger `called-by:calculate_taxes_and_totals._set_in_company_currency` · applies to Accounts transactions · confidence high

Round the source before conversion and the product at base precision. Use this algorithm only for commercial rounding under System Settings.`rounding_method`. Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420). Return zero for zero. Use the spacing at the absolute input as epsilon. For finite inputs with spacing at least one quarter step quantize the exact decimal representation of the binary value with ties away from zero. Otherwise move one spacing away from zero and round to the requested places.

**Conditions**

- Round the source before conversion and the product at base precision.
- Use this algorithm only for commercial rounding under System Settings.`rounding_method`.
- Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420).
- Return zero for zero.
- For finite inputs with spacing at least one quarter step quantize the exact decimal representation of the binary value with ties away from zero.
- Otherwise move one spacing away from zero and round to the requested places.

**Steps**

1. Round the source before conversion and the product at base precision.
2. Use this algorithm only for commercial rounding under System Settings.`rounding_method`.
3. Other supported choices dispatch separately under [E-CTL-ACC-420](/kb/rules/e-ctl-acc-4/#e-ctl-acc-420).
4. Return zero for zero.
5. Use the spacing at the absolute input as epsilon.
6. For finite inputs with spacing at least one quarter step quantize the exact decimal representation of the binary value with ties away from zero.
7. Otherwise move one spacing away from zero and round to the requested places.

**Settings**

- System Settings.`rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- Reject unknown methods and identify the invalid rounding choice.

**Formula**

Step = 10 raised to negative precision.

**Evidence** [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

---

<a id="e-ctl-acc-424"></a>

### E-CTL-ACC-424 · Smallest fraction arithmetic

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_discounted_totals` · applies to Accounts transactions · confidence high

If the currency has a nonzero smallest fraction, scale both operands by ten to the precision, compute modulo with divisor sign, unscale and round the remainder to that precision. Increase to the next multiple only when remainder exceeds half the fraction, otherwise subtract remainder including exact ties. Without a fraction round to whole units using configured rounding. Finally round at field precision. Use the system rounding method for remainder, whole-unit fallback and final precision, defaulting to legacy banker rounding.

**Conditions**

- If the currency has a nonzero smallest fraction, scale both operands by ten to the precision, compute modulo with divisor sign, unscale and round the remainder to that precision.
- Increase to the next multiple only when remainder exceeds half the fraction, otherwise subtract remainder including exact ties.
- Without a fraction round to whole units using configured rounding.
- Use the system rounding method for remainder, whole-unit fallback and final precision, defaulting to legacy banker rounding.

**Steps**

1. If the currency has a nonzero smallest fraction, scale both operands by ten to the precision, compute modulo with divisor sign, unscale and round the remainder to that precision.
2. Increase to the next multiple only when remainder exceeds half the fraction, otherwise subtract remainder including exact ties.
3. Without a fraction round to whole units using configured rounding.
4. Finally round at field precision.
5. Use the system rounding method for remainder, whole-unit fallback and final precision, defaulting to legacy banker rounding.

**Settings**

- Currency.`smallest_currency_fraction_value` defines the increment.
- System Settings.`rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- Reject unknown methods and identify the invalid rounding choice.

**Formula**

Result before final rounding = value − remainder + fraction only when above halfway, otherwise value − remainder.

**Evidence** [taxes_and_totals.py L1008–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1008-L1015) `calculate_taxes_and_totals.set_rounded_total`; [data.py L1340–1350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1340-L1350) `remainder`; [data.py L1367–1381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1367-L1381) `round_based_on_smallest_currency_fraction`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

---

<a id="e-ctl-acc-425"></a>

### E-CTL-ACC-425 · Browser fraction arithmetic

`calculation` · trigger `client` · applies to Accounts transactions · confidence high

When a currency fraction exists scale value and increment equally, take the remainder and undo scaling. For a nonzero result with a different sign from the increment add the increment before rounding at field precision. Round the remainder at field precision and subtract it from the original value. Add the increment only when the rounded remainder strictly exceeds half the increment. Without a fraction apply integer rounding. Return this value without another field rounding pass. For remainder and integer fallback use boot `rounding_method`, defaulting to legacy banker rounding and rejecting unknown methods. The caller rounds the adjustment separately at adjustment precision.

**Conditions**

- When a currency fraction exists scale value and increment equally, take the remainder and undo scaling.
- For a nonzero result with a different sign from the increment add the increment before rounding at field precision.
- Round the remainder at field precision and subtract it from the original value. Add the increment only when the rounded remainder strictly exceeds half the increment.
- Without a fraction apply integer rounding.
- Return this value without another field rounding pass.
- For remainder and integer fallback use boot `rounding_method`, defaulting to legacy banker rounding and rejecting unknown methods.

**Steps**

1. When a currency fraction exists scale value and increment equally, take the remainder and undo scaling.
2. For a nonzero result with a different sign from the increment add the increment before rounding at field precision.
3. Round the remainder at field precision and subtract it from the original value. Add the increment only when the rounded remainder strictly exceeds half the increment.
4. Without a fraction apply integer rounding.
5. Return this value without another field rounding pass.
6. For remainder and integer fallback use boot `rounding_method`, defaulting to legacy banker rounding and rejecting unknown methods.
7. The caller rounds the adjustment separately at adjustment precision.

**Settings**

- Currency.`smallest_currency_fraction_value` defines the increment.
- Boot `rounding_method` controls the default.

**Refused when**

- Reject an unsupported rounding choice and identify the method.

**Formula**

Scale = 10 raised to precision.

**Evidence** [taxes_and_totals.js L949–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L949-L957) `TaxesAndTotals.set_rounded_total`; [number_format.js L287–303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L287-L303) `remainder`; [number_format.js L305–321](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L305-L321) `round_based_on_smallest_currency_fraction`; [number_format.js L208–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L265) `_round`; [number_format.js L272–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L281) `precision`; [number_format.js L8–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L28) `flt`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-426"></a>

### E-CTL-ACC-426 · Browser rounding methods

`calculation` · trigger `client` · applies to Transaction previews · confidence high

With a form use field metadata precision, otherwise boot `float_precision`. Use explicit or boot rounding choice defaulting to legacy. Legacy rounds scaled magnitude to eight decimal places and uses even ties only at zero precision, otherwise nearest with positive halves up before sign restoration. Banker uses even ties within strict epsilon of half if epsilon is below half, otherwise exact half. Commercial adds epsilon to scaled magnitude only below one quarter and rounds halves up. Restore sign and unscale.

**Conditions**

- With a form use field metadata precision, otherwise boot `float_precision`.
- Legacy rounds scaled magnitude to eight decimal places and uses even ties only at zero precision, otherwise nearest with positive halves up before sign restoration.
- Banker uses even ties within strict epsilon of half if epsilon is below half, otherwise exact half.
- Commercial adds epsilon to scaled magnitude only below one quarter and rounds halves up.

**Steps**

1. With a form use field metadata precision, otherwise boot `float_precision`.
2. Use explicit or boot rounding choice defaulting to legacy.
3. Legacy rounds scaled magnitude to eight decimal places and uses even ties only at zero precision, otherwise nearest with positive halves up before sign restoration.
4. Banker uses even ties within strict epsilon of half if epsilon is below half, otherwise exact half.
5. Commercial adds epsilon to scaled magnitude only below one quarter and rounds halves up.
6. Restore sign and unscale.

**Settings**

- Boot `rounding_method` controls the default.

**Refused when**

- Reject an unsupported rounding choice and identify the method.

**Edge cases**

- With a form use field metadata precision, otherwise boot `float_precision`.
- Legacy rounds scaled magnitude to eight decimal places and uses even ties only at zero precision, otherwise nearest with positive halves up before sign restoration.
- Banker uses even ties within strict epsilon of half if epsilon is below half, otherwise exact half.

**Formula**

Magnitude scale = 10 raised to precision. Epsilon = 2 raised to (base two logarithm of scaled magnitude − 52).

**Evidence** [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`; [number_format.js L208–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L265) `_round`; [number_format.js L272–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L281) `precision`

---

<a id="e-ctl-acc-427"></a>

### E-CTL-ACC-427 · Deferred recognition test

`calculation` · trigger `called-by:get_gl_entries` · applies to Sales Invoice · confidence high

For original sales items group uncancelled invoice ledger debits and draft or submitted referencing journal debits by detail and deferred account in the same company. Discard other account matches. Sum both sources in company and account currency using company values for both when invoice currency equals company currency. Either nonzero sum disqualifies an otherwise unposted deferred return item.

**Conditions**

- For original sales items group uncancelled invoice ledger debits and draft or submitted referencing journal debits by detail and deferred account in the same company.
- Sum both sources in company and account currency using company values for both when invoice currency equals company currency.
- Either nonzero sum disqualifies an otherwise unposted deferred return item.

**Steps**

1. For original sales items group uncancelled invoice ledger debits and draft or submitted referencing journal debits by detail and deferred account in the same company.
2. Discard other account matches.
3. Sum both sources in company and account currency using company values for both when invoice currency equals company currency.
4. Either nonzero sum disqualifies an otherwise unposted deferred return item.

**Edge cases**

- Either nonzero sum disqualifies an otherwise unposted deferred return item.

**Formula**

Recognized pair = ledger debits + matching journal debits per currency and item.

**Evidence** [accounts_controller.py L2538–2541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2538-L2541) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L2291–2302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2291-L2302) `SalesInvoice.get_deferred_return_items`; [deferred_revenue.py L283–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L283-L356) `get_already_booked_amounts`

**Audit** round 1: faithful, then none-needed

---

<a id="e-ctl-acc-428"></a>

### E-CTL-ACC-428 · Invoice repost triggers

`state` · trigger `on_update_after_submit` · applies to Sales Invoice, Purchase Invoice · confidence high

After submission compare `cash_bank_account`, `write_off_account`, `unrealized_profit_loss_account` and `is_opening` plus item expense and tax accounts. Sales also checks additional discount, change and loyalty accounts plus item income and discount accounts. Include dimension checks. Only when a difference is found validate repost eligibility then submit a repost request. Unchanged accounting data does not trigger a request. The invoice type must be allowed, and no submitted item may have deferred revenue on sales or deferred expense on purchases. Before the eligibility checks validate write-off accounts on both invoice types, change and income accounts on sales, and write-off center and expense accounts on purchases.

**Conditions**

- After submission compare `cash_bank_account`, `write_off_account`, `unrealized_profit_loss_account` and `is_opening` plus item expense and tax accounts.
- Only when a difference is found validate repost eligibility then submit a repost request.
- The invoice type must be allowed, and no submitted item may have deferred revenue on sales or deferred expense on purchases.
- Before the eligibility checks validate write-off accounts on both invoice types, change and income accounts on sales, and write-off center and expense accounts on purchases.

**Steps**

1. After submission compare `cash_bank_account`, `write_off_account`, `unrealized_profit_loss_account` and `is_opening` plus item expense and tax accounts.
2. Sales also checks additional discount, change and loyalty accounts plus item income and discount accounts.
3. Include dimension checks.
4. Only when a difference is found validate repost eligibility then submit a repost request.
5. Unchanged accounting data does not trigger a request.
6. The invoice type must be allowed, and no submitted item may have deferred revenue on sales or deferred expense on purchases.
7. Before the eligibility checks validate write-off accounts on both invoice types, change and income accounts on sales, and write-off center and expense accounts on purchases.

**Settings**

- Accounts Settings must include the invoice type in the Repost Allowed Types table under `document_type`.

**Refused when**

- If the invoice type is absent from the allowed list, refuse reposting and direct the user to enable that type in Accounts Settings.
- If a submitted item has the corresponding deferral flag, refuse reposting and identify the affected invoices.

**Evidence** [accounts_controller.py L3596–3614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3596-L3614) `AccountsController.check_if_fields_updated`; [accounts_controller.py L3616–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3622) `AccountsController.repost_accounting_entries`; [sales_invoice.py L1025–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1025-L1042) `SalesInvoice.on_update_after_submit`; [purchase_invoice.py L1031–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1031-L1042) `PurchaseInvoice.on_update_after_submit`; [sales_invoice.py L479–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L479-L484) `SalesInvoice.validate_for_repost`; [purchase_invoice.py L971–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L971-L976) `PurchaseInvoice.validate_for_repost`; [repost_accounting_ledger.py L443–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L457) `get_allowed_types_from_settings`; [repost_accounting_ledger.py L500–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L500-L515) `validate_docs_for_voucher_types`; [repost_accounting_ledger.py L470–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L470-L497) `validate_docs_for_deferred_accounting`

---

<a id="e-ctl-acc-429"></a>

### E-CTL-ACC-429 · Invoice recurrence

`state` · trigger `on_recurring` · applies to Sales Invoice, Purchase Invoice · confidence high

Run the shared rate refresh first. Sales Invoice additionally restores source write-off, purchase order number and terms template. Both invoice types clear due date then shift service dates.

**Conditions**

- Both invoice types clear due date then shift service dates.

**Steps**

1. Run the shared rate refresh first.
2. Sales Invoice additionally restores source write-off, purchase order number and terms template.
3. Both invoice types clear due date then shift service dates.

**Evidence** [accounts_controller.py L840–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L840-L845) `AccountsController.shift_service_dates`; [accounts_controller.py L1322–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1322-L1323) `AccountsController.on_recurring`; [sales_invoice.py L2642–2649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2642-L2649) `SalesInvoice.on_recurring`; [purchase_invoice.py L2280–2283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2280-L2283) `PurchaseInvoice.on_recurring`

---

<a id="e-ctl-acc-430"></a>

### E-CTL-ACC-430 · Billing measure by invoice

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Sales checks Delivery Note amount via `dn_detail`. Purchases check receipt `pr_detail` for nonreturns, returns updating billed amounts or returns with a referenced negative received quantity. Compare amounts unless landed cost uses invoice rate, then compare quantities against received quantity if rejected billing is active or ordinary quantity otherwise.

**Conditions**

- Purchases check receipt `pr_detail` for nonreturns, returns updating billed amounts or returns with a referenced negative received quantity.
- Compare amounts unless landed cost uses invoice rate, then compare quantities against received quantity if rejected billing is active or ordinary quantity otherwise.

**Steps**

1. Sales checks Delivery Note amount via `dn_detail`.
2. Purchases check receipt `pr_detail` for nonreturns, returns updating billed amounts or returns with a referenced negative received quantity.
3. Compare amounts unless landed cost uses invoice rate, then compare quantities against received quantity if rejected billing is active or ordinary quantity otherwise.

**Settings**

- Buying Settings.`set_landed_cost_based_on_purchase_invoice_rate` changes the measure to quantity.
- Buying Settings.`bill_for_rejected_quantity_in_purchase_invoice` selects `received_qty`.

**Edge cases**

- Purchases check receipt `pr_detail` for nonreturns, returns updating billed amounts or returns with a referenced negative received quantity.
- Compare amounts unless landed cost uses invoice rate, then compare quantities against received quantity if rejected billing is active or ordinary quantity otherwise.

**Evidence** [accounts_controller.py L2605–2613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2605-L2613) `AccountsController.validate_multiple_billing`; [sales_invoice.py L419–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L419-L419) `SalesInvoice.validate`; [purchase_invoice.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L345) `PurchaseInvoice.validate`; [purchase_invoice.py L2250–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2250-L2256) `PurchaseInvoice.counts_as_receipt_billing`; [purchase_invoice.py L2258–2267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2258-L2267) `PurchaseInvoice.has_purchase_return_reference`

---

<a id="e-ctl-acc-431"></a>

### E-CTL-ACC-431 · Purchase billing history

`defaulting` · trigger `validate` · applies to Purchase Invoice · confidence high

When the reference is a purchase return, include earlier debit notes regardless of whether they update receipt billing. Otherwise include returns only when `update_billed_amount_in_purchase_receipt` is set. For quantity history, group submitted invoice rows by receipt detail. Debit notes against invoice items can reduce billed quantity only to the extent that the corresponding returned units have not already been invoiced against the return. The purchase-return exception applies across the invoice if any linked receipt row has negative received quantity on a return. Separate non-stock-updating returns linked to original invoice items from ordinary quantities. Subtract at most the smaller of their negated quantity sum and the remaining return quantity floored at zero. For the latter subtract submitted invoiced returns from submitted returned units, excluding rejected-warehouse returns and converting absolute quantities through stock factors into original receipt units. Normalize the adjusted billed quantity to zero if zero at nine places.

**Conditions**

- When the reference is a purchase return, include earlier debit notes regardless of whether they update receipt billing.
- Otherwise include returns only when `update_billed_amount_in_purchase_receipt` is set.
- For quantity history, group submitted invoice rows by receipt detail.
- Debit notes against invoice items can reduce billed quantity only to the extent that the corresponding returned units have not already been invoiced against the return.
- The purchase-return exception applies across the invoice if any linked receipt row has negative received quantity on a return.
- For the latter subtract submitted invoiced returns from submitted returned units, excluding rejected-warehouse returns and converting absolute quantities through stock factors into original receipt units.
- Normalize the adjusted billed quantity to zero if zero at nine places.

**Steps**

1. When the reference is a purchase return, include earlier debit notes regardless of whether they update receipt billing.
2. Otherwise include returns only when `update_billed_amount_in_purchase_receipt` is set.
3. For quantity history, group submitted invoice rows by receipt detail.
4. Debit notes against invoice items can reduce billed quantity only to the extent that the corresponding returned units have not already been invoiced against the return.
5. The purchase-return exception applies across the invoice if any linked receipt row has negative received quantity on a return.
6. Separate non-stock-updating returns linked to original invoice items from ordinary quantities.
7. Subtract at most the smaller of their negated quantity sum and the remaining return quantity floored at zero.
8. For the latter subtract submitted invoiced returns from submitted returned units, excluding rejected-warehouse returns and converting absolute quantities through stock factors into original receipt units.
9. Normalize the adjusted billed quantity to zero if zero at nine places.

**Formula**

Billed quantity = ordinary quantity sum − min(debit quantity, max(0, returned units − units billed on returns)).

**Evidence** [accounts_controller.py L2729–2753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2729-L2753) `AccountsController.get_already_billed_amount`; [purchase_invoice.py L2269–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2269-L2278) `PurchaseInvoice.get_already_billed_amount`; [purchase_receipt.py L1641–1679](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1641-L1679) `get_billed_qty_amount_against_purchase_receipt`; [purchase_receipt.py L1682–1684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1682-L1684) `updates_receipt_billing`; [purchase_receipt.py L1687–1693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1687-L1693) `is_invoice_debit_note`; [purchase_receipt.py L1696–1728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1696-L1728) `get_returned_qty_left_for_invoice_debit_notes`; [purchase_receipt.py L1831–1859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L1831-L1859) `get_returned_qty_of_rows`; [accounts_controller.py L2605–2613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2605-L2613) `AccountsController.validate_multiple_billing`; [sales_invoice.py L419–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L419-L419) `SalesInvoice.validate`; [purchase_invoice.py L333–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L333-L345) `PurchaseInvoice.validate`; [purchase_invoice.py L2250–2256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2250-L2256) `PurchaseInvoice.counts_as_receipt_billing`; [purchase_invoice.py L2258–2267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2258-L2267) `PurchaseInvoice.has_purchase_return_reference`

---

<a id="e-ctl-acc-432"></a>

### E-CTL-ACC-432 · Return rate and sign

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

For each status update configuration with `target_ref_field` reset allowance caches and inspect all children. Returns may have negative or zero quantity. Check negative rates on rows supporting rate and item code against the respective side's setting.

**Conditions**

- For each status update configuration with `target_ref_field` reset allowance caches and inspect all children.
- Returns may have negative or zero quantity.
- Check negative rates on rows supporting rate and item code against the respective side's setting.

**Steps**

1. For each status update configuration with `target_ref_field` reset allowance caches and inspect all children.
2. Returns may have negative or zero quantity.
3. Check negative rates on rows supporting rate and item code against the respective side's setting.

**Settings**

- Selling Settings.`allow_negative_rates_for_items` and Buying Settings.`allow_negative_rates_for_items` permit negative prices on their respective sides.

**Refused when**

- Outside returns this shared validator rejects negative quantities and identifies the item.
- Reject positive return quantity and identify the item.
- When the side disallows negative rates reject a negative price and name the enabling option.

**Edge cases**

- Returns may have negative or zero quantity.
- Check negative rates on rows supporting rate and item code against the respective side's setting.

**Evidence** [accounts_controller.py L329–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L331) `AccountsController.validate`; [status_updater.py L283–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L330) `StatusUpdater.validate_qty`

---

<a id="e-ctl-acc-433"></a>

### E-CTL-ACC-433 · Return billing overflow scope

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence medium

Collect source-type children with the configured join key. For billing returns exclude all rows if the configured billing flag is off. Otherwise outside cancellation retain only rows whose quantity times rate is positive. Skip installation overflow on cancellation and skip any disabled or empty overflow check.

**Conditions**

- Collect source-type children with the configured join key.
- For billing returns exclude all rows if the configured billing flag is off.
- Otherwise outside cancellation retain only rows whose quantity times rate is positive.
- Skip installation overflow on cancellation and skip any disabled or empty overflow check.

**Steps**

1. Collect source-type children with the configured join key.
2. For billing returns exclude all rows if the configured billing flag is off.
3. Otherwise outside cancellation retain only rows whose quantity times rate is positive.
4. Skip installation overflow on cancellation and skip any disabled or empty overflow check.

**Edge cases**

- For billing returns exclude all rows if the configured billing flag is off.
- Otherwise outside cancellation retain only rows whose quantity times rate is positive.
- Skip installation overflow on cancellation and skip any disabled or empty overflow check.

**Open questions**

- Which downstream overflow limits apply under each status updater configuration?

**Evidence** [accounts_controller.py L329–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L331) `AccountsController.validate`; [status_updater.py L332–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L332-L363) `StatusUpdater.validate_qty`

---

<a id="e-ctl-acc-434"></a>

### E-CTL-ACC-434 · Linked return identity

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

Only for supported returns with `return_against` check the original first, then item validation and warehouse availability. Look up the same type and compare customer for Sales Invoice and Delivery Note or supplier otherwise.

**Conditions**

- Only for supported returns with `return_against` check the original first, then item validation and warehouse availability.
- Look up the same type and compare customer for Sales Invoice and Delivery Note or supplier otherwise.

**Steps**

1. Only for supported returns with `return_against` check the original first, then item validation and warehouse availability.
2. Look up the same type and compare customer for Sales Invoice and Delivery Note or supplier otherwise.

**Refused when**

- Reject a missing source and name its reference.
- Reject a different party and show both values and the original.

**Edge cases**

- Only for supported returns with `return_against` check the original first, then item validation and warehouse availability.
- Look up the same type and compare customer for Sales Invoice and Delivery Note or supplier otherwise.

**Evidence** [accounts_controller.py L355–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L364) `AccountsController.validate`; [sales_and_purchase_return.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L39-L47) `validate_return`; [sales_and_purchase_return.py L159–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L159-L177) `validate_return_against`

---

<a id="e-ctl-acc-435"></a>

### E-CTL-ACC-435 · Return date and currency

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

For a submitted original matching company and party compare posting timestamps using midnight for missing times. Require currency and conversion rate equality. A sales return cannot introduce inventory movement. This branch has no independent rejection for a different company or an unsubmitted original.

**Conditions**

- For a submitted original matching company and party compare posting timestamps using midnight for missing times.
- Require currency and conversion rate equality.
- A sales return cannot introduce inventory movement.
- This branch has no independent rejection for a different company or an unsubmitted original.

**Steps**

1. For a submitted original matching company and party compare posting timestamps using midnight for missing times.
2. Require currency and conversion rate equality.
3. A sales return cannot introduce inventory movement.
4. This branch has no independent rejection for a different company or an unsubmitted original.

**Refused when**

- Reject earlier returns with the original timestamp.
- Reject a changed currency and give the source currency.
- Reject a changed rate and give the original rate.
- Reject stock updating Sales Invoice returns when the original did not update stock.

**Edge cases**

- For a submitted original matching company and party compare posting timestamps using midnight for missing times.
- A sales return cannot introduce inventory movement.
- The date comparison permits equal timestamps.

**Evidence** [accounts_controller.py L364–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L364-L364) `AccountsController.validate`; [sales_and_purchase_return.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L39-L47) `validate_return`; [sales_and_purchase_return.py L179–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L179-L217) `validate_return_against`

---

<a id="e-ctl-acc-436"></a>

### E-CTL-ACC-436 · Moved return stock

`validation` · trigger `validate` · applies to Purchase Invoice, Purchase Receipt · confidence medium

For linked submitted Purchase Receipt returns and stock-updating Purchase Invoice returns process selected moved-stock consumers by item, warehouse and rounded original rate. Initialize available quantity at that rate once per key. Deduct absolute rounded stock quantities using unity for stock units or supplied factor defaulting to unity. Compare remaining stock at row stock precision.

**Conditions**

- For linked submitted Purchase Receipt returns and stock-updating Purchase Invoice returns process selected moved-stock consumers by item, warehouse and rounded original rate.
- Deduct absolute rounded stock quantities using unity for stock units or supplied factor defaulting to unity.

**Steps**

1. For linked submitted Purchase Receipt returns and stock-updating Purchase Invoice returns process selected moved-stock consumers by item, warehouse and rounded original rate.
2. Initialize available quantity at that rate once per key.
3. Deduct absolute rounded stock quantities using unity for stock units or supplied factor defaulting to unity.
4. Compare remaining stock at row stock precision.

**Refused when**

- For a moved row with negative remaining stock identify the shortage and request returning from the original warehouse.

**Edge cases**

- For linked submitted Purchase Receipt returns and stock-updating Purchase Invoice returns process selected moved-stock consumers by item, warehouse and rounded original rate.

**Open questions**

- Which other rows count as consumers of the relocated stock?

**Evidence** [accounts_controller.py L364–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L364-L364) `AccountsController.validate`; [sales_and_purchase_return.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L39-L47) `validate_return`; [sales_and_purchase_return.py L50–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L50-L85) `validate_return_warehouse_stock`

---

<a id="e-ctl-acc-437"></a>

### E-CTL-ACC-437 · Reconciliation batches

`state` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice · confidence high

On submission reconcile nonreturn purchase invoices and nonreturn sales invoices outside point-of-sale. Group positive allocations by source type and number. Load each source once, suppress party validation and check every allocation for staleness then size. Prepare populated active dimensions for exchange booking.

**Conditions**

- On submission reconcile nonreturn purchase invoices and nonreturn sales invoices outside point-of-sale.
- Load each source once, suppress party validation and check every allocation for staleness then size.
- Prepare populated active dimensions for exchange booking.

**Steps**

1. On submission reconcile nonreturn purchase invoices and nonreturn sales invoices outside point-of-sale.
2. Group positive allocations by source type and number.
3. Load each source once, suppress party validation and check every allocation for staleness then size.
4. Prepare populated active dimensions for exchange booking.

**Evidence** [accounts_controller.py L2324–2346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2324-L2346) `AccountsController.update_against_document_in_jv`; [sales_invoice.py L626–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L626-L627) `SalesInvoice.on_submit`; [purchase_invoice.py L998–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L1000) `PurchaseInvoice.on_submit`; [utils.py L511–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L511-L536) `reconcile_against_document`; [utils.py L500–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L500-L508) `_build_dimensions_dict_for_exc_gain_loss`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

---

<a id="e-ctl-acc-438"></a>

### E-CTL-ACC-438 · Advance freshness

`validation` · trigger `called-by:reconcile_against_document` · applies to Sales Invoice, Purchase Invoice · confidence high

Use unadjusted as fallback unreconciled amount. Require a submitted source for the same party and type. A journal must match account, detail and null, blank or order reference type. It selects the amount without comparing it. For payments with detail match that row with blank, order or Employee Advance reference and exact allocation. Otherwise compare rounded unallocated and unreconciled at payment unallocated precision.

**Conditions**

- Require a submitted source for the same party and type.
- A journal must match account, detail and null, blank or order reference type.
- It selects the amount without comparing it.
- For payments with detail match that row with blank, order or Employee Advance reference and exact allocation.
- Otherwise compare rounded unallocated and unreconciled at payment unallocated precision.

**Steps**

1. Use unadjusted as fallback unreconciled amount.
2. Require a submitted source for the same party and type.
3. A journal must match account, detail and null, blank or order reference type.
4. It selects the amount without comparing it.
5. For payments with detail match that row with blank, order or Employee Advance reference and exact allocation.
6. Otherwise compare rounded unallocated and unreconciled at payment unallocated precision.

**Refused when**

- On no match reject the stale advance and request a fresh fetch.

**Edge cases**

- Use unadjusted as fallback unreconciled amount.
- A journal must match account, detail and null, blank or order reference type.
- It selects the amount without comparing it.
- Otherwise compare rounded unallocated and unreconciled at payment unallocated precision.
- A journal balance change alone does not change the presence test.

**Evidence** [accounts_controller.py L2381–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2381-L2390) `AccountsController.update_against_document_in_jv`; [utils.py L585–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L585-L654) `check_if_advance_entry_modified`

---

<a id="e-ctl-acc-439"></a>

### E-CTL-ACC-439 · Allocation bounds

`validation` · trigger `called-by:reconcile_against_document` · applies to Sales Invoice, Purchase Invoice · confidence high

Use supplied precision or global currency precision. Compare the raw allocation against zero and rounded allocation against rounded unadjusted amount.

**Conditions**

- Compare the raw allocation against zero and rounded allocation against rounded unadjusted amount.

**Settings**

- System Settings.`currency_precision` supplies fallback precision.

**Refused when**

- Reject negative allocation.
- Reject an allocation above the available amount after rounding.

**Edge cases**

- Compare the raw allocation against zero and rounded allocation against rounded unadjusted amount.

**Evidence** [accounts_controller.py L2381–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2381-L2390) `AccountsController.update_against_document_in_jv`; [utils.py L657–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L657-L662) `validate_allocated_amount`

---

<a id="e-ctl-acc-440"></a>

### E-CTL-ACC-440 · Split journal advance

`state` · trigger `called-by:reconcile_against_document` · applies to Sales Invoice, Purchase Invoice · confidence high

At invoice submission skip returns of either type and point-of-sale sales invoices. Split only journal sources. For a nonempty batch of positive invoice allocations, pass active dimensions and copy each populated invoice dimension to every allocation for exchange booking. If the opposite account side is populated switch sides and negate allocated and unadjusted amounts. On a partial split leave the original row with the account remainder and original base less rounded allocated base, rounded at company side precision. On full allocation remove the row and preserve original base and position. Copy the value fields to a submitted row and assign the allocated amounts in account and company currencies, zero opposite sides, link invoice and copy the previous reference type and name as advance identifiers only for registered advance types. Save bypassing permissions and update checks with automatic repost suppressed, then request exchange booking using the new row name and those dimensions.

**Conditions**

- At invoice submission skip returns of either type and point-of-sale sales invoices. Split only journal sources.
- For a nonempty batch of positive invoice allocations, pass active dimensions and copy each populated invoice dimension to every allocation for exchange booking.
- If the opposite account side is populated switch sides and negate allocated and unadjusted amounts.
- On a partial split leave the original row with the account remainder and original base less rounded allocated base, rounded at company side precision.
- On full allocation remove the row and preserve original base and position.
- Copy the value fields to a submitted row and assign the allocated amounts in account and company currencies, zero opposite sides, link invoice and copy the previous reference type and name as advance identifiers only for registered advance types.
- Save bypassing permissions and update checks with automatic repost suppressed, then request exchange booking using the new row name and those dimensions.

**Steps**

1. At invoice submission skip returns of either type and point-of-sale sales invoices. Split only journal sources.
2. For a nonempty batch of positive invoice allocations, pass active dimensions and copy each populated invoice dimension to every allocation for exchange booking.
3. If the opposite account side is populated switch sides and negate allocated and unadjusted amounts.
4. On a partial split leave the original row with the account remainder and original base less rounded allocated base, rounded at company side precision.
5. On full allocation remove the row and preserve original base and position.
6. Copy the value fields to a submitted row and assign the allocated amounts in account and company currencies, zero opposite sides, link invoice and copy the previous reference type and name as advance identifiers only for registered advance types.
7. Save bypassing permissions and update checks with automatic repost suppressed, then request exchange booking using the new row name and those dimensions.

**Formula**

Partial base allocation = round(allocated amount × journal row exchange rate, company side precision).

**Evidence** [utils.py L665–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L665-L739) `update_reference_in_journal_entry`; [accounts_controller.py L2324–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2324-L2390) `AccountsController.update_against_document_in_jv`; [sales_invoice.py L626–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L626-L627) `SalesInvoice.on_submit`; [purchase_invoice.py L998–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L999) `PurchaseInvoice.on_submit`; [utils.py L500–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L500-L508) `_build_dimensions_dict_for_exc_gain_loss`; [utils.py L511–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L511-L582) `reconcile_against_document`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`

**Tests cited** `TestSalesInvoice.test_gain_loss_with_advance_entry`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-441"></a>

### E-CTL-ACC-441 · Split payment advance

`state` · trigger `called-by:reconcile_against_document` · applies to Sales Invoice, Purchase Invoice · confidence high

Append a submitted invoice reference at maximum index plus one with total, outstanding, allocation, account and dimensions. Use supplied rate for nonnull `difference_amount` or the payment rate otherwise, using `difference_amount` as exchange difference. With existing detail subtract allocation at row precision and carry eligible advance type, name and payment request. When input outstanding is null subtract allocation from any nonzero resulting reference outstanding.

**Conditions**

- Append a submitted invoice reference at maximum index plus one with total, outstanding, allocation, account and dimensions.
- Use supplied rate for nonnull `difference_amount` or the payment rate otherwise, using `difference_amount` as exchange difference.
- With existing detail subtract allocation at row precision and carry eligible advance type, name and payment request.
- When input outstanding is null subtract allocation from any nonzero resulting reference outstanding.

**Steps**

1. Append a submitted invoice reference at maximum index plus one with total, outstanding, allocation, account and dimensions.
2. Use supplied rate for nonnull `difference_amount` or the payment rate otherwise, using `difference_amount` as exchange difference.
3. With existing detail subtract allocation at row precision and carry eligible advance type, name and payment request.
4. When input outstanding is null subtract allocation from any nonzero resulting reference outstanding.

**Refused when**

- Reject a negative rounded remainder and show requested and available amounts.

**Edge cases**

- Use supplied rate for nonnull `difference_amount` or the payment rate otherwise, using `difference_amount` as exchange difference.
- When input outstanding is null subtract allocation from any nonzero resulting reference outstanding.

**Evidence** [accounts_controller.py L2381–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2381-L2390) `AccountsController.update_against_document_in_jv`; [utils.py L544–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L544-L555) `reconcile_against_document`; [utils.py L742–792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L742-L792) `update_reference_in_payment_entry`; [utils.py L832–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L832-L846) `get_remaining_reference_amount`

---

<a id="e-ctl-acc-442"></a>

### E-CTL-ACC-442 · Advance reconciliation date

`defaulting` · trigger `called-by:reconcile_against_document` · applies to Sales Invoice, Purchase Invoice · confidence high

Only for separately booked payment advances set the effective date. Default to payment posting, use today for Reconciliation Date and for Oldest Of Invoice Or Advance choose the later of payment posting and target posting or order transaction date. The comparison raises an earlier target date to the payment date.

**Conditions**

- Only for separately booked payment advances set the effective date.
- Default to payment posting, use today for Reconciliation Date and for Oldest Of Invoice Or Advance choose the later of payment posting and target posting or order transaction date.
- The comparison raises an earlier target date to the payment date.

**Steps**

1. Only for separately booked payment advances set the effective date.
2. Default to payment posting, use today for Reconciliation Date and for Oldest Of Invoice Or Advance choose the later of payment posting and target posting or order transaction date.
3. The comparison raises an earlier target date to the payment date.

**Settings**

- Company.`reconciliation_takes_effect_on` selects the date policy.

**Evidence** [accounts_controller.py L2381–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2381-L2390) `AccountsController.update_against_document_in_jv`; [utils.py L763–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L763-L767) `update_reference_in_payment_entry`; [utils.py L849–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L849-L869) `get_reconciliation_effect_date`

---

<a id="e-ctl-acc-443"></a>

### E-CTL-ACC-443 · Repost reconciled balances

`state` · trigger `called-by:reconcile_against_document` · applies to Sales Invoice, Purchase Invoice · confidence high

At invoice submission skip returns of either type and point-of-sale sales invoices. For a nonempty batch of positive invoice allocations, pass active dimensions and copy each populated invoice dimension to every allocation for exchange booking. For payment entries bypass submitted-update checks, clear unused rows, set party account fields and missing data. Unless the caller sets `skip_ref_details_update_for_pe`, request a refresh of allocated references matching the target pair, overriding the rate only for a journal target with a supplied nonzero rate. Skip field updates for non-drafts with an exchange difference outside submission. Otherwise refresh the rate and fill missing values. Set amounts, request exchange booking with date, account, row index and dimensions, and suppress automatic reposting. Save the group ignoring permissions. For separately booked payment advances post general ledger pairs only for matching new Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry references. Credit the sales reference account or debit the purchase reference account against the payment party account on the reconciliation date under [E-CTL-ACC-463](/kb/rules/e-ctl-acc-4/#e-ctl-acc-463). Otherwise delete payment and advance ledger rows and rebuild the ledger map. Reject excessive imbalance except on exchange journals and round eligible differences under [E-CTL-ACC-464](/kb/rules/e-ctl-acc-4/#e-ctl-acc-464) before recreating payment ledger entries as advance adjustments without refreshing outstanding. Finally refresh each newly linked balance and schedule and restore party validation.

**Conditions**

- At invoice submission skip returns of either type and point-of-sale sales invoices.
- For a nonempty batch of positive invoice allocations, pass active dimensions and copy each populated invoice dimension to every allocation for exchange booking.
- For payment entries bypass submitted-update checks, clear unused rows, set party account fields and missing data.
- Unless the caller sets `skip_ref_details_update_for_pe`, request a refresh of allocated references matching the target pair, overriding the rate only for a journal target with a supplied nonzero rate.
- Skip field updates for non-drafts with an exchange difference outside submission.
- Otherwise refresh the rate and fill missing values.
- Set amounts, request exchange booking with date, account, row index and dimensions, and suppress automatic reposting.
- For separately booked payment advances post general ledger pairs only for matching new Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry references.
- Credit the sales reference account or debit the purchase reference account against the payment party account on the reconciliation date under [E-CTL-ACC-463](/kb/rules/e-ctl-acc-4/#e-ctl-acc-463).
- Otherwise delete payment and advance ledger rows and rebuild the ledger map.
- Reject excessive imbalance except on exchange journals and round eligible differences under [E-CTL-ACC-464](/kb/rules/e-ctl-acc-4/#e-ctl-acc-464) before recreating payment ledger entries as advance adjustments without refreshing outstanding.

**Steps**

1. At invoice submission skip returns of either type and point-of-sale sales invoices.
2. For a nonempty batch of positive invoice allocations, pass active dimensions and copy each populated invoice dimension to every allocation for exchange booking.
3. For payment entries bypass submitted-update checks, clear unused rows, set party account fields and missing data.
4. Unless the caller sets `skip_ref_details_update_for_pe`, request a refresh of allocated references matching the target pair, overriding the rate only for a journal target with a supplied nonzero rate.
5. Skip field updates for non-drafts with an exchange difference outside submission.
6. Otherwise refresh the rate and fill missing values.
7. Set amounts, request exchange booking with date, account, row index and dimensions, and suppress automatic reposting.
8. Save the group ignoring permissions.
9. For separately booked payment advances post general ledger pairs only for matching new Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry references.
10. Credit the sales reference account or debit the purchase reference account against the payment party account on the reconciliation date under [E-CTL-ACC-463](/kb/rules/e-ctl-acc-4/#e-ctl-acc-463).
11. Otherwise delete payment and advance ledger rows and rebuild the ledger map.
12. Reject excessive imbalance except on exchange journals and round eligible differences under [E-CTL-ACC-464](/kb/rules/e-ctl-acc-4/#e-ctl-acc-464) before recreating payment ledger entries as advance adjustments without refreshing outstanding.
13. Finally refresh each newly linked balance and schedule and restore party validation.

**Refused when**

- Reject excessive debit and credit imbalance before or after rounding except on exchange journals, identifying the voucher and difference.

**Porting notes**

- A failure can leave request-local flags set unless the surrounding transaction resets them.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | Rebuilt from source voucher | Rebuilt from source voucher | Reconciled allocations | Unlinking handles payment references. |
| general | Purchase reference account or the payment party account offsetting a sales credit. For journals and payments follow E-CTL-ACC-463. | Sales reference account or the payment party account offsetting a purchase debit. For journals and payments follow E-CTL-ACC-463. | Party allocation converted at the payment rate and rounded at base paid precision. | The advance posting helper uses partial reversal when called with cancellation. |

**Evidence** [utils.py L793–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L793-L829) `update_reference_in_payment_entry`; [accounts_controller.py L2324–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2324-L2390) `AccountsController.update_against_document_in_jv`; [sales_invoice.py L626–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L626-L627) `SalesInvoice.on_submit`; [purchase_invoice.py L998–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L999) `PurchaseInvoice.on_submit`; [utils.py L500–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L500-L508) `_build_dimensions_dict_for_exc_gain_loss`; [utils.py L511–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L511-L582) `reconcile_against_document`; [payment_entry.py L675–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L675-L723) `PaymentEntry.set_missing_ref_details`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [general_ledger.py L510–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L540) `process_debit_credit_difference`; [payment_entry.py L1702–1720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1702-L1720) `PaymentEntry.get_dr_and_account_for_advances`; [payment_entry.py L1722–1791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1722-L1791) `PaymentEntry.add_advance_gl_for_reference`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [general_ledger.py L567–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L567-L573) `get_debit_credit_allowance`; [general_ledger.py L576–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L576-L581) `raise_debit_credit_not_equal_error`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-444"></a>

### E-CTL-ACC-444 · Invoice posting and reversal

`state` · trigger `called-by:get_gl_entries` · applies to Sales Invoice, Purchase Invoice · confidence high

For sales build customer, tax, internal, item, precision and discount entries in order before regional processing and merging. Submit nonempty entries without a second merge and request exchange booking. Defer outstanding refresh for point-of-sale, write-off account or loyalty redemption, targeting the original on linked returns. Purchase defers for paid invoices or write-off account and cancels provisional entries before submission. On cancellation reverse by type and number for purchases and for sales with entries or stock movement under perpetual inventory. Purchases also cancel provisional entries and refresh supplier outstanding.

**Conditions**

- For sales build customer, tax, internal, item, precision and discount entries in order before regional processing and merging.
- Submit nonempty entries without a second merge and request exchange booking.
- Defer outstanding refresh for point-of-sale, write-off account or loyalty redemption, targeting the original on linked returns.
- Purchase defers for paid invoices or write-off account and cancels provisional entries before submission.
- On cancellation reverse by type and number for purchases and for sales with entries or stock movement under perpetual inventory.

**Steps**

1. For sales build customer, tax, internal, item, precision and discount entries in order before regional processing and merging.
2. Submit nonempty entries without a second merge and request exchange booking.
3. Defer outstanding refresh for point-of-sale, write-off account or loyalty redemption, targeting the original on linked returns.
4. Purchase defers for paid invoices or write-off account and cancels provisional entries before submission.
5. On cancellation reverse by type and number for purchases and for sales with entries or stock movement under perpetual inventory.
6. Purchases also cancel provisional entries and refresh supplier outstanding.

**Edge cases**

- Submit nonempty entries without a second merge and request exchange booking.
- Defer outstanding refresh for point-of-sale, write-off account or loyalty redemption, targeting the original on linked returns.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Invoice debit rows | Invoice credit rows | Invoice ledger map | Request reversal by invoice type and number. |

**Evidence** [accounts_controller.py L2086–2115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2086-L2115) `AccountsController.make_precision_loss_gl_entry`; [accounts_controller.py L2529–2542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2529-L2542) `AccountsController.make_discount_gl_entries`; [sales_invoice.py L1968–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2007) `SalesInvoice.make_gl_entries`; [sales_invoice.py L2009–2027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2009-L2027) `SalesInvoice.get_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`

---

<a id="e-ctl-acc-445"></a>

### E-CTL-ACC-445 · Quotation committed quantity

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Quotation, Supplier Quotation · confidence high

Both quotation variants read submitted item rows of the named parent with strictly positive `ordered_qty`. Use each stored row name and that quantity directly for transacted stock comparisons. Before editing Supplier Quotation retain its requests for quotation and use them when refreshing supplier status after saving. Pass each quantity map into deletion validation, where only Quotation blocks removal for an ordered row. On retained coded rows of either type with a mapped quantity, reject a changed numeric rate first, then proposed quantity times the effective factor below the stored ordered quantity.

**Conditions**

- Both quotation variants read submitted item rows of the named parent with strictly positive `ordered_qty`.
- Use each stored row name and that quantity directly for transacted stock comparisons.
- Before editing Supplier Quotation retain its requests for quotation and use them when refreshing supplier status after saving.
- Pass each quantity map into deletion validation, where only Quotation blocks removal for an ordered row.
- On retained coded rows of either type with a mapped quantity, reject a changed numeric rate first, then proposed quantity times the effective factor below the stored ordered quantity.

**Refused when**

- Reject removal of an ordered Quotation item and explain that it has been ordered.
- Refuse to reprice a row already ordered or purchased against a quotation.
- Refuse stock below the ordered or purchased quantity.

**Evidence** [accounts_controller.py L5220–5226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5220-L5226) `update_child_qty_rate`; [quotation.py L738–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L738-L746) `get_ordered_items`; [supplier_quotation.py L415–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L415-L423) `get_ordered_items`; [accounts_controller.py L4723–4725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4723-L4725) `validate_child_on_delete`; [accounts_controller.py L4891–4893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4891-L4893) `validate_and_delete_children`; [accounts_controller.py L5458–5460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5458-L5460) `update_child_qty_rate`; [accounts_controller.py L5234–5239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5234-L5239) `update_child_qty_rate`; [accounts_controller.py L5251–5271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5251-L5271) `update_child_qty_rate`; [accounts_controller.py L5289–5289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5289-L5289) `update_child_qty_rate`; [accounts_controller.py L5067–5069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5067-L5069) `update_child_qty_rate.validate_quantity_and_rate`; [accounts_controller.py L5096–5111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5096-L5111) `update_child_qty_rate.validate_quantity_and_rate`; [accounts_controller.py L5113–5127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5113-L5127) `update_child_qty_rate.get_new_conversion_factor`; [accounts_controller.py L5245–5249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5245-L5249) `update_child_qty_rate`

**Audit** round 1: incomplete, then corrected

---

<a id="e-ctl-acc-446"></a>

### E-CTL-ACC-446 · Reset detail sums

`state` · trigger `called-by:calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details` · applies to Transactions with items and taxes · confidence high

Without item tax detail metadata or temporary rows, skip this pass. Before scanning, set the breakup total on every tax to zero even when the tax will have no qualifying details.

**Conditions**

- Without item tax detail metadata or temporary rows, skip this pass.
- Before scanning, set the breakup total on every tax to zero even when the tax will have no qualifying details.

**Evidence** [taxes_and_totals.py L678–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L678-L689) `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`; [taxes_and_totals.py L1575–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1575-L1580) `ignore_item_wise_tax_details`

---

<a id="e-ctl-acc-447"></a>

### E-CTL-ACC-447 · Invalidate old detail positions

`state` · trigger `called-by:calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details` · applies to Transactions with items and taxes · confidence high

Without item tax detail metadata or temporary rows, skip this pass. Clear every tax’s last detail index before scanning. Skip correction when it remains absent, but accept a new index of zero.

**Conditions**

- Without item tax detail metadata or temporary rows, skip this pass.
- Clear every tax’s last detail index before scanning.
- Skip correction when it remains absent, but accept a new index of zero.

**Evidence** [taxes_and_totals.py L678–704](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L678-L704) `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`; [taxes_and_totals.py L1575–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1575-L1580) `ignore_item_wise_tax_details`

---

<a id="e-ctl-acc-448"></a>

### E-CTL-ACC-448 · Accumulate blank detail amounts

`calculation` · trigger `called-by:calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details` · applies to Transactions with items and taxes · confidence high

Without item tax detail metadata or temporary rows, skip this pass. For details with a linked tax, except Actual details with zero rate, add the amount to that tax using zero for a falsy value. Remember the position even when the contribution is zero.

**Conditions**

- Without item tax detail metadata or temporary rows, skip this pass.
- For details with a linked tax, except Actual details with zero rate, add the amount to that tax using zero for a falsy value.
- Remember the position even when the contribution is zero.

**Steps**

1. Without item tax detail metadata or temporary rows, skip this pass.
2. For details with a linked tax, except Actual details with zero rate, add the amount to that tax using zero for a falsy value.
3. Remember the position even when the contribution is zero.

**Formula**

New breakup = prior breakup + (detail amount or 0).

**Evidence** [taxes_and_totals.py L678–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L678-L698) `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`; [taxes_and_totals.py L1575–1580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1575-L1580) `ignore_item_wise_tax_details`

---

<a id="e-ctl-acc-449"></a>

### E-CTL-ACC-449 · Retain mapped target discounts

`state` · trigger `called-by:AccountsController.set_discount_amount_after_mapping` · applies to Accounts transactions · confidence high

After confirming the same transaction side, discount fields on both documents and a nonzero source discount, check mapped source items before testing percentages. When any source item carries a mapped discount, zero only the target header discount if no target item retains a mapped discount. Otherwise preserve the header in this branch. Recalculate taxes and totals and exit in either case.

**Conditions**

- After confirming the same transaction side, discount fields on both documents and a nonzero source discount, check mapped source items before testing percentages.
- When any source item carries a mapped discount, zero only the target header discount if no target item retains a mapped discount.
- Otherwise preserve the header in this branch.
- The source must have a discount amount and share the target’s sales or purchase side.

**Steps**

1. After confirming the same transaction side, discount fields on both documents and a nonzero source discount, check mapped source items before testing percentages.
2. When any source item carries a mapped discount, zero only the target header discount if no target item retains a mapped discount.
3. Otherwise preserve the header in this branch.
4. Recalculate taxes and totals and exit in either case.

**Evidence** [accounts_controller.py L3753–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3789) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

---

<a id="e-ctl-acc-450"></a>

### E-CTL-ACC-450 · Select the mapped child table

`data-model` · trigger `called-by:AccountsController.set_discount_amount_after_mapping` · applies to Accounts transactions · confidence high

Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount. For an unmapped source without an additional percentage, use the options of the target `items` field to identify its child table. For different types use this same table for standard Link discovery, distinct linked parents and the exclusion of parents with any mapped discount. Same-type returns use a header link instead and same-type nonreturns exit.

**Conditions**

- Require the same sales or purchase side, discount amount fields on both documents and a nonzero source discount.
- For an unmapped source without an additional percentage, use the options of the target `items` field to identify its child table.
- For different types use this same table for standard Link discovery, distinct linked parents and the exclusion of parents with any mapped discount.
- The source must have a discount amount and share the target’s sales or purchase side.

**Evidence** [accounts_controller.py L3791–3833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3791-L3833) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3753–3789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3753-L3789) `AccountsController.set_discount_amount_after_mapping`; [accounts_controller.py L3633–3634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3633-L3634) `AccountsController.has_mapped_discount`; [accounts_controller.py L3644–3646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3644-L3646) `AccountsController.clear_stale_mapped_discount_total`; [accounts_controller.py L3670–3674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3670-L3674) `AccountsController.is_same_transaction_side`; [party.py L38–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L50) `<module>`

---

<a id="e-ctl-acc-451"></a>

### E-CTL-ACC-451 · Distinguish inclusion tests

`validation` · trigger `called-by:calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax` · applies to Transactions with items and taxes · confidence high

Require taxes and at least one numerically included row. Otherwise leave the adjustment unchanged. Select excluded rows by raw falsiness, so a nonempty textual zero neither enables the pass nor qualifies as excluded.

**Conditions**

- Require taxes and at least one numerically included row.
- Otherwise leave the adjustment unchanged.
- Select excluded rows by raw falsiness, so a nonempty textual zero neither enables the pass nor qualifies as excluded.

**Evidence** [taxes_and_totals.py L906–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L906-L914) `calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax`

---

<a id="e-ctl-acc-452"></a>

### E-CTL-ACC-452 · Sign excluded charges

`calculation` · trigger `called-by:calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax` · applies to Transactions with items and taxes · confidence high

Require taxes and at least one numerically included row. Use discounted tax on rows with a falsy raw inclusion flag. Treat Valuation as zero. Negate deductions only with a populated category on Purchase Order, Purchase Invoice, Purchase Receipt or Supplier Quotation. Add the resulting sum to gross.

**Conditions**

- Require taxes and at least one numerically included row.
- Use discounted tax on rows with a falsy raw inclusion flag.
- Negate deductions only with a populated category on Purchase Order, Purchase Invoice, Purchase Receipt or Supplier Quotation.

**Steps**

1. Require taxes and at least one numerically included row.
2. Use discounted tax on rows with a falsy raw inclusion flag.
3. Treat Valuation as zero.
4. Negate deductions only with a populated category on Purchase Order, Purchase Invoice, Purchase Receipt or Supplier Quotation.
5. Add the resulting sum to gross.

**Formula**

Adjusted gross = total + sum of signed excluded discounted amounts.

**Evidence** [taxes_and_totals.py L906–917](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L906-L917) `calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax`; [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`

---

<a id="e-ctl-acc-453"></a>

### E-CTL-ACC-453 · Round the inclusive comparison total

`calculation` · trigger `called-by:calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax` · applies to Transactions with items and taxes · confidence high

Require taxes and at least one numerically included row. Subtract the last cumulative tax total rounded at that last row’s total precision from gross plus signed excluded charges. Do this before subtracting mapped discounts.

**Conditions**

- Require taxes and at least one numerically included row.
- Do this before subtracting mapped discounts.

**Formula**

Initial gap = gross + signed excluded charges − round(last total, last total precision).

**Evidence** [taxes_and_totals.py L906–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L906-L919) `calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax`; [taxes_and_totals.py L732–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L732-L744) `calculate_taxes_and_totals.get_tax_amount_if_for_valuation_or_deduction`

---

<a id="e-ctl-acc-454"></a>

### E-CTL-ACC-454 · Coerce mapped inclusive discounts

`calculation` · trigger `called-by:calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax` · applies to Transactions with items and taxes · confidence high

Require taxes and at least one numerically included row. Convert each working item’s inclusive mapped amount to a number with zero for missing values. Subtract the sum before applying any document discount. Exclude alternative quotation items.

**Conditions**

- Require taxes and at least one numerically included row.
- Convert each working item’s inclusive mapped amount to a number with zero for missing values.
- Subtract the sum before applying any document discount.

**Steps**

1. Require taxes and at least one numerically included row.
2. Convert each working item’s inclusive mapped amount to a number with zero for missing values.
3. Subtract the sum before applying any document discount.
4. Exclude alternative quotation items.

**Formula**

Remaining gap = initial gap − sum of numeric mapped inclusive amounts.

**Evidence** [taxes_and_totals.py L906–924](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L906-L924) `calculate_taxes_and_totals.adjust_grand_total_for_inclusive_tax`; [taxes_and_totals.py L38–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L38-L46) `calculate_taxes_and_totals.__init__`; [taxes_and_totals.py L48–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L48-L51) `calculate_taxes_and_totals.filter_rows`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="e-ctl-acc-455"></a>

### E-CTL-ACC-455 · Derive expected installment totals

`calculation` · trigger `called-by:AccountsController.validate_payment_schedule_amount` · applies to Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Quotation · confidence high

Skip opening entries marked Yes, point-of-sale Sales Invoices and empty schedules. Resolve missing party currency from a known party. Prefer nonzero rounded totals independently and subtract the respective write-offs only on sales and purchase invoices. With a nonzero advance and company-currency party, subtract the advance from base and divide by the conversion rate at grand total precision. For other party currencies subtract the advance from transaction total and multiply by the rate at base grand precision. Without advances keep both adjusted totals independently.

**Conditions**

- Skip opening entries marked Yes, point-of-sale Sales Invoices and empty schedules.
- Prefer nonzero rounded totals independently and subtract the respective write-offs only on sales and purchase invoices.
- With a nonzero advance and company-currency party, subtract the advance from base and divide by the conversion rate at grand total precision.
- For other party currencies subtract the advance from transaction total and multiply by the rate at base grand precision.
- Without advances keep both adjusted totals independently.

**Steps**

1. Skip opening entries marked Yes, point-of-sale Sales Invoices and empty schedules.
2. Resolve missing party currency from a known party.
3. Prefer nonzero rounded totals independently and subtract the respective write-offs only on sales and purchase invoices.
4. With a nonzero advance and company-currency party, subtract the advance from base and divide by the conversion rate at grand total precision.
5. For other party currencies subtract the advance from transaction total and multiply by the rate at base grand precision.
6. Without advances keep both adjusted totals independently.

**Formula**

Recomputed opposite total = remaining base / conversion rate or remaining transaction total × conversion rate, rounded at destination grand precision.

**Evidence** [accounts_controller.py L3351–3362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3351-L3362) `AccountsController.validate_payment_schedule_amount`; [accounts_controller.py L3380–3407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3380-L3407) `AccountsController.get_payment_schedule_grand_totals`

---

<a id="e-ctl-acc-456"></a>

### E-CTL-ACC-456 · Convert the tax total

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_totals` · applies to Transactions with items and taxes · confidence high

Even for zero charges, round total charges at source precision, multiply by the conversion rate and round at base total charge precision. Store the result even when there are no taxes.

**Conditions**

- Even for zero charges, round total charges at source precision, multiply by the conversion rate and round at base total charge precision.
- Store the result even when there are no taxes.

**Formula**

Base charges = round(round(total charges, source precision) × conversion rate, destination precision).

**Evidence** [taxes_and_totals.py L938–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L938-L954) `calculate_taxes_and_totals.calculate_totals`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

---

<a id="e-ctl-acc-457"></a>

### E-CTL-ACC-457 · Clear both tax buckets

`state` · trigger `called-by:calculate_taxes_and_totals.calculate_totals` · applies to Transactions with items and taxes · confidence high

Outside Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, initialize added and deducted charges to zero before scanning taxes. Both stay zero without Total or Valuation and Total rows.

**Conditions**

- Outside Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, initialize added and deducted charges to zero before scanning taxes.
- Both stay zero without Total or Valuation and Total rows.

**Evidence** [taxes_and_totals.py L956–975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L956-L975) `calculate_taxes_and_totals.calculate_totals`

**Audit** round 2: incomplete

---

<a id="e-ctl-acc-458"></a>

### E-CTL-ACC-458 · Convert charge buckets independently

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_totals` · applies to Transactions with items and taxes · confidence high

Outside Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, convert added and deducted charges separately even if they cancel. After rounding each bucket at its own precision, multiply each by the conversion rate and round at its corresponding base precision.

**Conditions**

- Outside Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, convert added and deducted charges separately even if they cancel.
- After rounding each bucket at its own precision, multiply each by the conversion rate and round at its corresponding base precision.

**Steps**

1. Outside Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, convert added and deducted charges separately even if they cancel.
2. After rounding each bucket at its own precision, multiply each by the conversion rate and round at its corresponding base precision.

**Formula**

Each base bucket = round(round(bucket, source precision) × conversion rate, destination precision).

**Evidence** [taxes_and_totals.py L956–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L956-L985) `calculate_taxes_and_totals.calculate_totals`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`

---

<a id="e-ctl-acc-459"></a>

### E-CTL-ACC-459 · Choose advance payment searches

`defaulting` · trigger `called-by:get_advance_payment_entries_for_regional` · applies to Accounts transactions · confidence high

By default there is no order list, `against_all_orders` is false and `include_unallocated` is true. With neither a populated order list nor an all-orders request, skip allocated references. If unallocated payments are also disabled, return an empty list.

**Conditions**

- With neither a populated order list nor an all-orders request, skip allocated references.
- If unallocated payments are also disabled, return an empty list.

**Evidence** [accounts_controller.py L4183–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4237) `get_advance_payment_entries`

---

<a id="e-ctl-acc-460"></a>

### E-CTL-ACC-460 · Share payment search criteria

`defaulting` · trigger `called-by:get_advance_payment_entries_for_regional` · applies to Accounts transactions · confidence high

Build an independent query for each enabled search, allocated for a populated order list or all orders and unallocated when requested. Pass the same party type, party and candidate accounts to both. The default advance account, limit and filter conditions each default to absent. Apply any truthy limit independently after sorting by posting date.

**Conditions**

- Build an independent query for each enabled search, allocated for a populated order list or all orders and unallocated when requested.
- Apply any truthy limit independently after sorting by posting date.

**Evidence** [accounts_controller.py L4183–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4237) `get_advance_payment_entries`; [accounts_controller.py L4240–4287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4240-L4287) `get_common_query`; [accounts_controller.py L4289–4335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4289-L4335) `get_common_query`

---

<a id="e-ctl-acc-461"></a>

### E-CTL-ACC-461 · Restrict linked order names

`validation` · trigger `called-by:get_advance_payment_entries_for_regional` · applies to Accounts transactions · confidence high

With a populated order list or an all-orders request, always require the requested order type. Restrict the linked names to a nonempty list even in all-orders mode. All-orders mode with an empty or absent list leaves names unrestricted.

**Conditions**

- With a populated order list or an all-orders request, always require the requested order type.
- All-orders mode with an empty or absent list leaves names unrestricted.

**Evidence** [accounts_controller.py L4183–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4237) `get_advance_payment_entries`

---

<a id="e-ctl-acc-462"></a>

### E-CTL-ACC-462 · Keep individual payment references

`defaulting` · trigger `called-by:get_advance_payment_entries_for_regional` · applies to Accounts transactions · confidence high

When an order list or all-orders request enables the allocated search, append a separate record for every matching joined reference. Use its allocated amount even if zero or negative. Keep repeated payments and append any positive unallocated results afterwards.

**Conditions**

- When an order list or all-orders request enables the allocated search, append a separate record for every matching joined reference.
- Use its allocated amount even if zero or negative.

**Evidence** [accounts_controller.py L4183–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4237) `get_advance_payment_entries`

---

<a id="e-ctl-acc-463"></a>

### E-CTL-ACC-463 · Post a separately booked payment advance

`posting` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

For separate payment advances, match each new reference by name. Credit a Sales Invoice account and debit a Purchase Invoice account. For a journal credit the reference account only for a customer receipt and debit otherwise. For a payment use the payment party account, crediting only for a Receivable reference of type Pay and debiting otherwise. Offset on the payment party account at the reconciliation effective date, deriving and storing it if absent. Carry party, payment center, detail and advance identifiers. Use the allocation in party currency and its converted base value. In transaction currency use the allocation for matching party currency or base divided by transaction rate otherwise. Submit normally with outstanding updates or request partial reversal on cancellation. Where the target is outside the registered advance types, default a null reference rate to unity and set the difference to base allocation less the allocation converted at that reference rate, rounded separately at base paid precision. Use the effective date selection in [E-CTL-ACC-442](/kb/rules/e-ctl-acc-4/#e-ctl-acc-442).

**Conditions**

- For separate payment advances, match each new reference by name.
- For a journal credit the reference account only for a customer receipt and debit otherwise.
- For a payment use the payment party account, crediting only for a Receivable reference of type Pay and debiting otherwise.
- Offset on the payment party account at the reconciliation effective date, deriving and storing it if absent.
- In transaction currency use the allocation for matching party currency or base divided by transaction rate otherwise.
- Submit normally with outstanding updates or request partial reversal on cancellation.
- Where the target is outside the registered advance types, default a null reference rate to unity and set the difference to base allocation less the allocation converted at that reference rate, rounded separately at base paid precision.

**Steps**

1. For separate payment advances, match each new reference by name.
2. Credit a Sales Invoice account and debit a Purchase Invoice account.
3. For a journal credit the reference account only for a customer receipt and debit otherwise.
4. For a payment use the payment party account, crediting only for a Receivable reference of type Pay and debiting otherwise.
5. Offset on the payment party account at the reconciliation effective date, deriving and storing it if absent.
6. Carry party, payment center, detail and advance identifiers.
7. Use the allocation in party currency and its converted base value.
8. In transaction currency use the allocation for matching party currency or base divided by transaction rate otherwise.
9. Submit normally with outstanding updates or request partial reversal on cancellation.
10. Where the target is outside the registered advance types, default a null reference rate to unity and set the difference to base allocation less the allocation converted at that reference rate, rounded separately at base paid precision.
11. Use the effective date selection in [E-CTL-ACC-442](/kb/rules/e-ctl-acc-4/#e-ctl-acc-442).

**Settings**

- Company.`reconciliation_takes_effect_on` selects the date policy.

**Porting notes**

- The offset reuses the first line’s argument map. It clears the first company and account sides but does not explicitly clear the first transaction-currency side.

**Formula**

Base = allocation × source rate for Receive or target rate for Pay, otherwise allocation, rounded at base paid precision.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Purchase reference, other debit-side reference, or payment party offset for a credited reference. | Sales reference, other credit-side reference, or payment party offset for a debited reference. | Party allocation converted at the payment rate and rounded at base paid precision. | The advance posting helper uses partial reversal when called with cancellation. |

**Evidence** [accounts_controller.py L2381–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2381-L2390) `AccountsController.update_against_document_in_jv`; [utils.py L511–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L511-L582) `reconcile_against_document`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [payment_entry.py L1702–1720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1702-L1720) `PaymentEntry.get_dr_and_account_for_advances`; [payment_entry.py L1722–1791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1722-L1791) `PaymentEntry.add_advance_gl_for_reference`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `PaymentEntry.calculate_base_allocated_amount_for_reference`; [utils.py L763–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L763-L767) `update_reference_in_payment_entry`; [utils.py L849–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L849-L869) `get_reconciliation_effect_date`

---

<a id="e-ctl-acc-464"></a>

### E-CTL-ACC-464 · Check the rebuilt reconciliation ledger

`calculation` · trigger `called-by:reconcile_against_document` · applies to Sales Invoice, Purchase Invoice · confidence high

Outside separate payment advances, round each debit and credit at company GL debit precision and transaction amounts at their entry precision. Sum debit less credit, rounding each sum at company or maximum transaction precision respectively. Reject an absolute company difference above five smallest units for payments or journals except exchange journals. From one through five units request a round-off entry, crediting a positive remainder and debiting a negative one after excluding existing round-off amounts. Use the opening account for opening entries and remove the existing rounding row if the remaining difference falls below one unit. Recalculate and apply the same rejection again. Reconcile transaction differences independently on the rounding row. Reuse the last matching rounding account or append a new row, applying the rounding center and accounting dimensions.

**Conditions**

- Outside separate payment advances, round each debit and credit at company GL debit precision and transaction amounts at their entry precision.
- Reject an absolute company difference above five smallest units for payments or journals except exchange journals.
- From one through five units request a round-off entry, crediting a positive remainder and debiting a negative one after excluding existing round-off amounts.
- Use the opening account for opening entries and remove the existing rounding row if the remaining difference falls below one unit.
- Reconcile transaction differences independently on the rounding row.

**Steps**

1. Outside separate payment advances, round each debit and credit at company GL debit precision and transaction amounts at their entry precision.
2. Sum debit less credit, rounding each sum at company or maximum transaction precision respectively.
3. Reject an absolute company difference above five smallest units for payments or journals except exchange journals.
4. From one through five units request a round-off entry, crediting a positive remainder and debiting a negative one after excluding existing round-off amounts.
5. Use the opening account for opening entries and remove the existing rounding row if the remaining difference falls below one unit.
6. Recalculate and apply the same rejection again.
7. Reconcile transaction differences independently on the rounding row.
8. Reuse the last matching rounding account or append a new row, applying the rounding center and accounting dimensions.

**Settings**

- Company.`round_off_account` and `round_off_cost_center` supply the defaults.

**Refused when**

- Reject excessive debit and credit imbalance before or after rounding except on exchange journals, identifying the voucher and difference.
- Reject a remaining excessive difference on the repeat balance check unless the voucher is an exchange journal.
- Reject rounding an opening balance without a configured company opening round-off account.
- If both accounts are absent request a rounding account on company.
- If no center resolves request a rounding center on company.

**Formula**

Allowance = 5 / 10 raised to company debit precision for payments and journals.

**Evidence** [accounts_controller.py L2381–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2381-L2390) `AccountsController.update_against_document_in_jv`; [utils.py L511–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L511-L582) `reconcile_against_document`; [general_ledger.py L510–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L540) `process_debit_credit_difference`; [general_ledger.py L543–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L543-L564) `get_debit_credit_difference`; [general_ledger.py L567–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L567-L573) `get_debit_credit_allowance`; [general_ledger.py L576–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L576-L581) `raise_debit_credit_not_equal_error`; [general_ledger.py L584–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L584-L588) `has_opening_entries`; [general_ledger.py L591–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L591-L655) `make_round_off_gle`; [general_ledger.py L656–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L656-L661) `make_round_off_gle`; [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`

---
