---
title: "E-CTL-ACC: rules 365 to 505"
description: "Rule catalogue for Accounts controller and tax totals, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Accounts controller and tax totals](/kb/accounting/e-ctl-acc/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-ctl-acc-365"></a>

### E-CTL-ACC-365 · Preview calculation pipeline

`automation` · trigger `client` · applies to Transaction previews · confidence high

The browser marks the header discount as not yet applied, runs the core totals pipeline, and then applies the header discount when the document type has a `discount_amount` field and no item carries a mapped discount. The core pipeline works on the items of the document, except that for Quotation the totals use only rows that are not marked `is_alternative`.

**Conditions**

- Applying the discount repeats the whole core pipeline with the applied flag set ([E-CTL-ACC-386](/kb/rules/e-ctl-acc-4/#e-ctl-acc-386)).

**Steps**

1. Check the exchange rate ([E-CTL-ACC-368](/kb/rules/e-ctl-acc-4/#e-ctl-acc-368)).
2. Compute item values ([E-CTL-ACC-369](/kb/rules/e-ctl-acc-4/#e-ctl-acc-369)).
3. Reset tax rows ([E-CTL-ACC-371](/kb/rules/e-ctl-acc-4/#e-ctl-acc-371)).
4. Extract inclusive taxes from item prices ([E-CTL-ACC-372](/kb/rules/e-ctl-acc-4/#e-ctl-acc-372)).
5. Apply mapped item discounts ([E-CTL-ACC-366](/kb/rules/e-ctl-acc-4/#e-ctl-acc-366)).
6. Sum net totals ([E-CTL-ACC-374](/kb/rules/e-ctl-acc-4/#e-ctl-acc-374)).
7. Compute taxes ([E-CTL-ACC-376](/kb/rules/e-ctl-acc-4/#e-ctl-acc-376) to [E-CTL-ACC-380](/kb/rules/e-ctl-acc-4/#e-ctl-acc-380)).
8. Reconcile the inclusive-tax difference ([E-CTL-ACC-381](/kb/rules/e-ctl-acc-4/#e-ctl-acc-381)).
9. Compute grand and rounded totals ([E-CTL-ACC-382](/kb/rules/e-ctl-acc-4/#e-ctl-acc-382), [E-CTL-ACC-383](/kb/rules/e-ctl-acc-4/#e-ctl-acc-383)).
10. Clear working fields ([E-CTL-ACC-384](/kb/rules/e-ctl-acc-4/#e-ctl-acc-384)).

**Edge cases**

- Item value computation and inclusive extraction iterate all document items, including Quotation alternatives; only the later totals and tax steps skip them.

**Evidence** [taxes_and_totals.js L91–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L91-L97) `TaxesAndTotals.calculate_discounted_totals`; [taxes_and_totals.js L105–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L105-L130) `TaxesAndTotals._calculate_taxes_and_totals`; [taxes_and_totals.js L1423–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1423-L1425) `TaxesAndTotals.filtered_items`

---

<a id="e-ctl-acc-366"></a>

### E-CTL-ACC-366 · Preview mapped item discounts

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Items mapped from a source document may carry `mapped_additional_discount_amount`, a per-stock-unit discount. When the document is not consolidated and any working item has a non-zero value, and before any header discount pass, the browser sets each item `distributed_discount_amount` to that value times stock quantity (`qty` times `conversion_factor`, 1 if empty), rounded. For a non-zero share it lowers `net_amount` by the share, sets `net_rate` to `net_amount` divided by `qty`, discards the unrounded net and converts both to company currency. It then forces `apply_discount_on` to `Net Total`, sets `additional_discount_percentage` to zero and sets `discount_amount` to the sum of the shares, converted as well. The normal header discount step is skipped while any mapping exists.

**Conditions**

- `is_consolidated` is not set.
- At least one working item has a non-zero mapped amount.
- The header discount applied flag is off.

**Edge cases**

- An item with a zero share is left unchanged.
- Here the divisor is `qty`, not the billed quantity that includes rejected units.

**Formula**

distributed_discount_amount = round(mapped_additional_discount_amount × qty × (conversion_factor or 1)). net_amount = round(net_amount − distributed_discount_amount). net_rate = round(net_amount / qty).

**Evidence** [taxes_and_totals.js L132–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L132-L174) `TaxesAndTotals.apply_mapped_additional_discount`; [taxes_and_totals.js L106–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L106-L113) `TaxesAndTotals.calculate_discount_amount`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-367"></a>

### E-CTL-ACC-367 · Preview removal of mapped discounts

`state` · trigger `client` · applies to Transaction previews · confidence high

`drop_mapped_discount` acts on one row with a non-zero mapped discount: it zeroes that mapping and, if no row of the document still has one, zeroes the header `discount_amount`. The form calls it when an item code on a row changes and before a row is removed. `clear_mapped_discounts` zeroes the mapping on every row without touching the header; the form calls it when `apply_discount_on` changes to something other than `Net Total`, when a non-zero `additional_discount_percentage` is entered, and when `discount_amount` changes.

**Conditions**

- A row with no mapped amount is ignored by the single-row removal.

**Evidence** [taxes_and_totals.js L176–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L176-L189) `TaxesAndTotals.drop_mapped_discount`; [transaction.js L146–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L146-L187) `<module>`; [transaction.js L805–813](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L805-L813) `<module>`; [transaction.js L1983–1985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L1983-L1985) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-368"></a>

### E-CTL-ACC-368 · Preview exchange rate check

`validation` · trigger `client` · applies to Transaction previews · confidence high

At the start of each browser calculation `conversion_rate` is rounded to its field precision (or to 9 places when there is no current form). If the result is zero and the document currency equals the company currency, the rate is set to 1. If it is zero for a foreign currency the calculation stops. A non-zero rate is kept as entered.

**Conditions**

- The fallback applies only when the rounded rate is zero.

**Refused when**

- A zero or missing rate on a foreign-currency document is refused; the user is told the rate is mandatory and that an exchange rate record may be missing for the currency pair.

**Edge cases**

- The same-currency case is not forced to 1 when the rate is already non-zero.

**Evidence** [taxes_and_totals.js L191–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L191-L215) `TaxesAndTotals.validate_conversion_rate`

---

<a id="e-ctl-acc-369"></a>

### E-CTL-ACC-369 · Preview item amounts, weight and company-currency values

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Unless the header discount pass is running, the browser processes every document item. It rounds each Currency and Float field (the field list is taken from the first row type and excludes `conversion_factor`), resets the gross-up of the mapped discount, copies `rate` to `net_rate`, defaults an undefined quantity to -1 on returns and 1 otherwise, and sets `amount` and `net_amount` to `rate` times the effective quantity of [E-CTL-ACC-370](/kb/rules/e-ctl-acc-4/#e-ctl-acc-370) rounded at `amount` precision. It zeroes `item_tax_amount`, sets `total_weight` to `weight_per_unit` times `stock_qty`, and derives the company-currency list rate, rate, amount, net rate and net amount ([E-CTL-ACC-466](/kb/rules/e-ctl-acc-4/#e-ctl-acc-466)).

**Conditions**

- The header discount applied flag is off.
- With no items the field list is empty and nothing is processed.

**Edge cases**

- The undefined-quantity default is applied after field rounding, and the framework rounding helper turns a missing numeric value into zero, so for a standard Float quantity the default normally never applies.
- `total_weight` is not rounded here.

**Formula**

amount = net_amount = round(rate × effective quantity). total_weight = weight_per_unit × stock_qty.

**Evidence** [taxes_and_totals.js L217–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L217-L229) `TaxesAndTotals.get_item_fields_to_round`; [taxes_and_totals.js L267–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L267-L294) `TaxesAndTotals.calculate_item_values`; [model.js L818–830](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/model/model.js#L818-L830) `round_floats_in`; [number_format.js L8–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L28) `flt`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-370"></a>

### E-CTL-ACC-370 · Preview billed and effective quantity

`calculation` · trigger `client` · applies to item rows · confidence high

The billed quantity is `qty`, plus `rejected_qty` when all of these hold: the document is a Purchase Invoice with `update_stock`, it is not an internal supplier transfer within the same company (`is_internal_supplier` with `represents_company` equal to `company`), and both rejected-quantity boot defaults are on. The effective quantity used for item amounts is different in two cases: it is -1 for a return, other than a Purchase Receipt, on a row with neither quantity nor rejected quantity, and it is 1 for a zero-quantity row of a debit note (`is_debit_note`). Otherwise it equals the billed quantity.

**Settings**

- `set_valuation_rate_for_rejected_materials` and `bill_for_rejected_quantity_in_purchase_invoice` (read from the browser system defaults) must both be on to bill rejected units.

**Edge cases**

- The return case is tested before the debit note case.

**Formula**

billed quantity = qty + rejected_qty when eligible, else qty.

**Evidence** [taxes_and_totals.js L231–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L231-L265) `TaxesAndTotals.get_billed_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-371"></a>

### E-CTL-ACC-371 · Preview reset of tax rows

`state` · trigger `client` · applies to Transaction previews · confidence high

Before computing taxes the browser resets every tax row. It clears `item_wise_tax_detail` unless the row has `dont_recompute_tax`, and zeroes `net_amount`, `total`, `tax_amount_after_discount_amount` and the per-item working amounts and fractions. It also zeroes `tax_amount`, except for `Actual` rows and except during the header discount pass on `Grand Total`. On the first pass only it runs the reference and inclusive checks ([E-CTL-ACC-357](/kb/rules/e-ctl-acc-3/#e-ctl-acc-357), [E-CTL-ACC-359](/kb/rules/e-ctl-acc-3/#e-ctl-acc-359)) for each row. Finally it rounds every Currency and Float field of the row.

**Refused when**

- Any reference or inclusive-tax check of [E-CTL-ACC-357](/kb/rules/e-ctl-acc-3/#e-ctl-acc-357) or [E-CTL-ACC-359](/kb/rules/e-ctl-acc-3/#e-ctl-acc-359) that fails stops the calculation.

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

### E-CTL-ACC-373 · Preview inclusive-tax coefficients per tax row

`calculation` · trigger `client` · applies to Transaction previews · confidence high

For each item and tax row the browser expresses an inclusive tax as a slope times the net amount plus a per-unit intercept. Exclusive rows and rows marked not applicable give zero for both. `On Net Total` gives slope rate over 100. `On Previous Row Amount` multiplies the referenced row slope and intercept by rate over 100, and `On Previous Row Total` does the same with the referenced cumulative slope and intercept. `On Item Quantity` gives intercept equal to the rate. Any other charge type gives an intercept of rate over 100 times the resolved base divided by `qty` (1 if zero). A `Deduct` row negates both.

**Conditions**

- `included_in_print_rate` is set on the tax row.
- The rate is the item tax override for the account when the map has that account (rounded at `rate` precision, or the not-applicable marker `N/A`), otherwise the row rate.

**Formula**

custom intercept = (rate / 100 × base) / (qty or 1).

**Evidence** [taxes_and_totals.js L443–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L443-L501) `TaxesAndTotals.get_current_tax_fraction`; [taxes_and_totals.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L4-L4) `<module>`

---

<a id="e-ctl-acc-374"></a>

### E-CTL-ACC-374 · Preview net totals and shipping call

`calculation` · trigger `client` · applies to Transaction previews · confidence high

The browser sets `total_qty`, `total`, `base_total`, `net_total` and `base_net_total` to the sums of `qty`, `amount`, `base_amount`, `net_amount` and `base_net_amount` over the working items and rounds the four money totals. After the discounted calculation, shipping is handled once: nothing happens on a point-of-sale document (`is_pos`); otherwise the four totals are rounded again and the form `shipping_rule` routine is called when the document type has a `shipping_rule` field.

**Conditions**

- Shipping is skipped when `is_pos` is set.

**Edge cases**

- `total_qty` is not rounded here.
- Quotation alternative rows are not in the sums.

**Formula**

net_total = Σ net_amount; total = Σ amount; total_qty = Σ qty.

**Evidence** [taxes_and_totals.js L503–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L503-L533) `TaxesAndTotals.calculate_net_total`; [taxes_and_totals.js L50–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L50-L52) `TaxesAndTotals.calculate_taxes_and_totals`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-375"></a>

### E-CTL-ACC-375 · Preview adds tax rows from an item tax template

`defaulting` · trigger `client` · applies to Transaction previews · confidence high

After item details or an item tax template are fetched, the browser adds missing tax rows for the accounts in the item tax map. It acts only when the map is present and the default `add_taxes_from_item_tax_template` is on, decoding the map if it is text. For every account that is not marked `N/A` and not already among the tax rows, it appends a row with `charge_type` `On Net Total`, that `account_head`, `rate` 0 and `set_by_item_tax_template` set.

**Settings**

- Default `add_taxes_from_item_tax_template` enables the step.

**Edge cases**

- The row rate stays 0; the effective rate comes from each item tax map.
- The browser sets no category, deduction direction or description on the appended row, unlike the server insertion in [E-CTL-ACC-216](/kb/rules/e-ctl-acc-2/#e-ctl-acc-216).

**Evidence** [taxes_and_totals.js L535–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L535-L558) `TaxesAndTotals.add_taxes_from_item_tax_template`; [taxes_and_totals.js L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L4-L4) `<module>`; [transaction.js L885–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L885-L893) `<module>`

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

### E-CTL-ACC-377 · Preview previous-row reference default

`defaulting` · trigger `client` · applies to Transaction previews · confidence high

When the preview computes the tax of one item on one tax row, a row whose item tax map marks the account `N/A` returns zero tax and zero taxable amount before any other check. For `On Previous Row Amount` and `On Previous Row Total`, the first tax row is refused, and a row with no `row_id` is given the index of the row directly above, which is written back to the row.

**Refused when**

- A previous-row charge type on tax row index 1 is refused, whatever its `row_id`.

**Evidence** [taxes_and_totals.js L725–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L725-L746) `TaxesAndTotals.get_current_tax_amount`

---

<a id="e-ctl-acc-378"></a>

### E-CTL-ACC-378 · Preview tax amount by charge type

`calculation` · trigger `client` · applies to Transaction previews · confidence high

For one item and tax row the browser computes the tax and the taxable amount by charge type. `On Net Total` uses the unrounded net of the item when the tax is inclusive and that value exists, otherwise `net_amount`; the taxable amount is reported only when the account appears in the item tax map. `On Previous Row Amount` applies the rate to the referenced row tax on this item. `On Previous Row Total` applies it to the referenced row running total for this item. `On Item Quantity` is rate times `qty` with no taxable amount. Other charge types apply the rate to the resolved base ([E-CTL-ACC-467](/kb/rules/e-ctl-acc-4/#e-ctl-acc-467)), which is also the taxable amount. `Actual` distribution is [E-CTL-ACC-376](/kb/rules/e-ctl-acc-4/#e-ctl-acc-376).

**Edge cases**

- `On Item Quantity` uses `qty`, not billed quantity.
- The referenced previous amount is the value stored before the `Valuation` and `Deduct` adjustments, so it is unsigned by those settings.

**Formula**

tax = rate / 100 × base; for On Item Quantity, tax = rate × qty.

**Evidence** [taxes_and_totals.js L758–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L758-L787) `TaxesAndTotals.get_current_tax_amount`; [taxes_and_totals.js L600–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L600-L635) `TaxesAndTotals.calculate_taxes`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-379"></a>

### E-CTL-ACC-379 · Preview accumulation of item taxes and running totals

`calculation` · trigger `client` · applies to Transaction previews · confidence high

For each item and tax row the browser adds the item tax and taxable amount to the row `tax_amount` and `net_amount`, except for `Actual` rows and except during the header discount pass on `Grand Total`. It always records the item tax for later reference and adds it to `tax_amount_after_discount_amount`. When the row has a `category`, a `Valuation` tax then counts as zero and a `Deduct` tax is negated in the item running total; without a category neither adjustment happens there. The item running total is the item net plus this value on the first row, and the previous row running total plus it afterwards. The document-level `total` of each row is `net_total` (or the previous row `total`) plus the after-discount tax, with `Valuation` counted as zero and `Deduct` negated whether or not a category exists, rounded at `total` precision.

**Formula**

total[i] = round(total[i−1] (or net_total) + signed tax_amount_after_discount_amount[i]).

**Evidence** [taxes_and_totals.js L600–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L600-L635) `TaxesAndTotals.calculate_taxes`; [taxes_and_totals.js L679–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L679-L694) `TaxesAndTotals.set_cumulative_total`

---

<a id="e-ctl-acc-380"></a>

### E-CTL-ACC-380 · Preview tax rounding and discount bookkeeping

`calculation` · trigger `client` · applies to Transaction previews · confidence high

After all items, when `apply_discount_on` is `Grand Total` and the discount pass is running or `discount_amount` or `additional_discount_percentage` is set, the browser first builds running totals. On the discount pass each row after-discount tax is rounded first at the `tax_amount` precision of the first tax row. Before distribution the last running total is stored as the distribution total; on the discount pass the discrepancy becomes the stored total minus `discount_amount` minus the new last total, rounded at grand total precision. Then every row is finalised in order: accounts on the round-off list have `tax_amount` and the after-discount amount rounded to integers with `Math.round`; all rows are rounded at field precision; amounts are converted to company currency; listed accounts have the two base amounts rounded to integers; the running `total` is rebuilt and converted.

**Edge cases**

- When any tax is inclusive, the discrepancy computed here is later replaced by the inclusive reconciliation of [E-CTL-ACC-381](/kb/rules/e-ctl-acc-4/#e-ctl-acc-381).
- The round-off list comes from [E-CTL-ACC-362](/kb/rules/e-ctl-acc-3/#e-ctl-acc-362).

**Porting notes**

- `Math.round` rounds ties toward positive infinity and ignores the configured rounding method.

**Formula**

discrepancy = round(distribution total − discount_amount − last total, grand total precision).

**Evidence** [taxes_and_totals.js L637–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L637-L677) `TaxesAndTotals.calculate_taxes`; [taxes_and_totals.js L789–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L789-L808) `TaxesAndTotals.round_off_totals`; [taxes_and_totals.js L679–693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L679-L693) `TaxesAndTotals.set_cumulative_total`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-381"></a>

### E-CTL-ACC-381 · Preview inclusive-tax rounding reconciliation

`calculation` · trigger `client` · applies to Transaction previews · confidence high

If at least one tax is inclusive, the browser computes the difference between what the printed prices imply and the last running total: `total` plus the after-discount amounts of exclusive rows (`Valuation` as zero, `Deduct` negated), minus the last row `total` rounded at grand total precision, minus the grossed-up mapped discounts of the working items, and minus `discount_amount` on the discount pass. The difference is rounded at `rounding_adjustment` precision. If it is non-zero and its magnitude is at most 5 divided by 10 to the power of the last row `tax_amount` precision it becomes the grand total correction; otherwise the correction is set to zero. Before distribution, a truthy distribution total is increased by the correction. The old method name `manipulate_grand_total_for_inclusive_tax` only delegates here.

**Conditions**

- The document has taxes and at least one has `included_in_print_rate`.

**Edge cases**

- With no inclusive tax the discrepancy from [E-CTL-ACC-380](/kb/rules/e-ctl-acc-4/#e-ctl-acc-380) is left as it is.
- An out-of-tolerance difference also discards that earlier discrepancy.

**Formula**

diff = round(total + Σ exclusive signed tax − round(last total) − Σ mapped gross discount − applied discount_amount). Accept when |diff| ≤ 5 / 10^precision.

**Evidence** [taxes_and_totals.js L810–867](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L810-L867) `TaxesAndTotals.round_off_base_values`; [number_format.js L8–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L28) `flt`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-382"></a>

### E-CTL-ACC-382 · Preview grand total and tax totals

`calculation` · trigger `client` · applies to Transaction previews · confidence high

`grand_total` is the last tax row `total` plus the correction, or `net_total` without taxes. `total_taxes_and_charges` is grand total minus net total minus the correction, rounded. On Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice, `base_grand_total` is the converted grand total when the tax total is non-zero, otherwise `base_net_total`. On other documents the browser resets `taxes_and_charges_added` and `taxes_and_charges_deducted`, sums the after-discount amounts of rows of category `Total` or `Valuation and Total` into added (for `Add`) or deducted (otherwise), rounds both, sets the base grand total to the converted grand total if either is non-zero and `base_net_total` otherwise, and converts both sums. It then converts the tax total, rounds both grand totals and computes the rounded total ([E-CTL-ACC-383](/kb/rules/e-ctl-acc-4/#e-ctl-acc-383)).

**Edge cases**

- On purchase-type documents, equal non-zero additions and deductions still take the converted grand total because the test is on either bucket.

**Formula**

total_taxes_and_charges = round(grand_total − net_total − correction).

**Evidence** [taxes_and_totals.js L869–934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L869-L934) `TaxesAndTotals.calculate_totals`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-383"></a>

### E-CTL-ACC-383 · Preview rounded total and rounding adjustment

`calculation` · trigger `client` · applies to Transaction previews · confidence high

The browser takes `disable_rounded_total` from the document when the type has that field, otherwise from the system default. When the type has a `rounded_total` field: if disabled, `rounded_total` and `rounding_adjustment` are zero; otherwise `rounded_total` is the grand total rounded to the currency smallest fraction ([E-CTL-ACC-425](/kb/rules/e-ctl-acc-4/#e-ctl-acc-425)) and `rounding_adjustment` is rounded total minus grand total. Both are converted to company currency. If the adjustment is non-zero, `base_rounding_adjustment` is then replaced by `base_rounded_total` minus `base_grand_total`. If the adjustment is zero and the rounded total is non-zero, `base_rounded_total` is replaced by `base_grand_total` plus `base_rounding_adjustment`.

**Conditions**

- Nothing is computed for document types without `rounded_total`.

**Settings**

- System default `disable_rounded_total` applies to types without their own field.

**Formula**

rounding_adjustment = round(rounded_total − grand_total). base_rounding_adjustment = round(base_rounded_total − base_grand_total) when adjustment ≠ 0.

**Evidence** [taxes_and_totals.js L936–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L936-L976) `TaxesAndTotals.set_rounded_total`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-ctl-acc-384"></a>

### E-CTL-ACC-384 · Preview clears words and temporary fields

`state` · trigger `client` · applies to Transaction previews · confidence high

At the end of each pipeline run the browser blanks `in_words` and `base_in_words`. If the item document type has no `item_tax_amount` field, that property is removed from every item. From every tax row it removes the four per-item working values, and also `tax_amount_after_discount_amount` when the tax document type has no such field.

**Evidence** [taxes_and_totals.js L978–1014](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L978-L1014) `TaxesAndTotals._cleanup`

---

<a id="e-ctl-acc-385"></a>

### E-CTL-ACC-385 · Preview header discount amount

`calculation` · trigger `client` · applies to Transaction previews · confidence high

When the document type has `discount_amount` and no mapped discount exists, a truthy `additional_discount_percentage` overwrites `discount_amount` with that percentage of the field named by `apply_discount_on` (grand or net total), rounded. The browser then zeroes `base_discount_amount` and every item `distributed_discount_amount`. For a non-zero discount it requires `apply_discount_on`, sets `base_discount_amount` to the converted amount, and stops without distributing when the basis is `Grand Total` with `is_cash_or_non_trade_discount` ([E-CTL-ACC-465](/kb/rules/e-ctl-acc-4/#e-ctl-acc-465)). Otherwise distribution follows ([E-CTL-ACC-386](/kb/rules/e-ctl-acc-4/#e-ctl-acc-386)).

**Refused when**

- A non-zero discount with no `apply_discount_on` is refused and the user is asked to choose what the discount applies to.

**Edge cases**

- With a zero percentage a manually entered amount is kept.

**Formula**

discount_amount = round(value of the apply_discount_on field × additional_discount_percentage / 100).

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

### E-CTL-ACC-387 · Preview basis for distributing a header discount

`calculation` · trigger `client` · applies to Transaction previews · confidence high

The basis for spreading the discount over item net amounts is `net_total` when the discount applies on `Net Total` or there are no taxes. Otherwise the browser subtracts fixed charges from the grand total. It tracks `Actual` and `On Item Quantity` rows by their `tax_amount`, and any row whose `row_id` points to a tracked row: a previous-amount row uses the tracked row amount and any other uses the tracked cumulative amount, times the row `rate` over 100. Each tracked amount is negated for `Deduct`, and added to the cumulative fixed total unless the category is `Valuation`. The basis is the stored pre-discount distribution total (or `grand_total` when that is empty) minus the cumulative fixed total.

**Edge cases**

- The cumulative amount counts tracked fixed charges only, not percentage taxes on net.
- The dependent rate is the row `rate`, not an item tax override.

**Formula**

basis = (distribution total or grand_total) − Σ fixed and fixed-dependent charges.

**Evidence** [taxes_and_totals.js L1116–1153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1116-L1153) `TaxesAndTotals.get_total_for_discount_amount`

---

<a id="e-ctl-acc-388"></a>

### E-CTL-ACC-388 · Preview advance total and settlement order

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice, Purchase Invoice · confidence high

For a non-return Sales Invoice, POS Invoice or Purchase Invoice with `docstatus` below 2, the browser rounds each advance `allocated_amount`, sums them into `total_advance`, zeroes `write_off_amount` when `write_off_outstanding_amount_automatically` is on, computes outstanding ([E-CTL-ACC-389](/kb/rules/e-ctl-acc-4/#e-ctl-acc-389)) and then the automatic write-off ([E-CTL-ACC-394](/kb/rules/e-ctl-acc-4/#e-ctl-acc-394)).

**Conditions**

- `docstatus` is below 2 and `is_return` is off.

**Settings**

- Document field `write_off_outstanding_amount_automatically`.

**Edge cases**

- A submitted document (`docstatus` 1) still has `total_advance` recomputed and, with automatic write-off, `write_off_amount` reset and refilled from the stored `outstanding_amount`, because the outstanding routine returns early for it.

**Formula**

total_advance = round(Σ round(allocated_amount)).

**Evidence** [taxes_and_totals.js L1155–1188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1155-L1188) `TaxesAndTotals.calculate_total_advance`; [taxes_and_totals.js L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L54-L61) `TaxesAndTotals.calculate_taxes_and_totals`; [taxes_and_totals.js L1408–1419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1408-L1419) `TaxesAndTotals.calculate_write_off_amount`

---

<a id="e-ctl-acc-389"></a>

### E-CTL-ACC-389 · Preview outstanding amount

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice, Purchase Invoice · confidence high

For a Sales Invoice or POS Invoice return the payments are first re-totalled; then every return, every document with `docstatus` above 0 and every internal Sales or Purchase Invoice (`company` equal to `represents_company`) stops. Otherwise `grand_total`, `total_advance` and `write_off_amount` are rounded. The amount to pay uses the rounded total, or the grand total when there is none. When the party account currency equals the document currency it is that total minus advances minus `write_off_amount`; otherwise it is the company-currency total, rounded, minus advances minus `base_write_off_amount`. `paid_amount` is rounded and converted. Sales and POS invoices then set the default tender for the amount to pay, reduced by loyalty when `redeem_loyalty_points` and `loyalty_amount` are set ([E-CTL-ACC-391](/kb/rules/e-ctl-acc-4/#e-ctl-acc-391), [E-CTL-ACC-392](/kb/rules/e-ctl-acc-4/#e-ctl-acc-392)). Change is computed ([E-CTL-ACC-393](/kb/rules/e-ctl-acc-4/#e-ctl-acc-393)), and outstanding is the amount to pay minus paid plus change, taken in company currency when the currencies differ.

**Conditions**

- The document is one of the three invoice types, is not a return, has `docstatus` 0 and is not internal.

**Edge cases**

- The internal-invoice test does not include POS Invoice and does not look at any internal-party flag.
- For Purchase Invoice the entered `paid_amount` is used as is, without building tenders.

**Formula**

outstanding_amount = round(amount to pay − paid + change). Loyalty is divided by conversion_rate when the party currency equals the document currency.

**Evidence** [taxes_and_totals.js L1171–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1171-L1244) `TaxesAndTotals.calculate_outstanding_amount`; [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-390"></a>

### E-CTL-ACC-390 · Preview refund tender allocation on point-of-sale returns

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

On a point-of-sale return the amount to refund is the rounded total (or grand total) minus advances minus `write_off_amount`, rounded at grand total precision; advances are divided by `conversion_rate` when the party account currency differs from the document currency. If the current payment rows already add up, after rounding, to that amount, the user tender choice is kept. Otherwise, for a return with `return_against`, the original payment rows are fetched ([E-CTL-ACC-418](/kb/rules/e-ctl-acc-4/#e-ctl-acc-418)); if exactly one row comes back, every current row with that mode gets the full amount and the others zero. In all other cases every row marked default gets the full amount and the others zero. Fields are refreshed after a change.

**Conditions**

- The document is a Sales Invoice or POS Invoice with `is_pos` and `is_return`.

**Refused when**

- The original invoice lookup refuses a parent document type other than Sales Invoice or POS Invoice.
- The original invoice lookup refuses a user without access to that invoice.

**Edge cases**

- With several default rows each receives the full amount; with none, all rows become zero.
- A single-row original whose mode is not among current rows leaves every current row at zero.

**Formula**

refund = round((rounded_total or grand_total) − invoice-currency advances − write_off_amount).

**Evidence** [taxes_and_totals.js L1246–1310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1246-L1310) `TaxesAndTotals.set_total_amount_to_default_mop`; [sales_and_purchase_return.py L1892–1892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1892-L1892) `<module>`; [sales_and_purchase_return.py L1896–1909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1896-L1909) `get_payment_data`; [taxes_and_totals.js L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L63-L69) `TaxesAndTotals.calculate_taxes_and_totals`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-ctl-acc-391"></a>

### E-CTL-ACC-391 · Preview fills the default tender

`defaulting` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

On a point-of-sale document, when the form flag `set_default_payment` is on and `update_paid_amount` is either not given or truthy, the browser walks the payment rows. The first default row receives the amount to pay if it is positive. When the party account currency equals the document currency, `amount` is that value and `base_amount` is it times `conversion_rate`; otherwise `base_amount` is that value and `amount` is it divided by `conversion_rate`; both are rounded at the row precisions. Every other row has `amount` set to zero when the document `paid_amount` is truthy. The form flag is loaded from the POS Profile option `set_grand_total_to_default_mop`.

**Conditions**

- `is_pos` is set.
- The form flag is a truthy integer.

**Settings**

- POS Profile `set_grand_total_to_default_mop` enables automatic filling of the default tender.

**Edge cases**

- When the amount to pay is not positive no row is filled, and all rows are zeroed if `paid_amount` is truthy.
- Automatic write-off passes `update_paid_amount` false, so tenders are not refilled then.

**Evidence** [taxes_and_totals.js L1312–1350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1312-L1350) `TaxesAndTotals.set_default_payment`; [sales_invoice.js L66–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L66-L69) `<module>`; [pos_invoice.js L60–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L60-L65) `<module>`; [taxes_and_totals.js L1412–1419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1412-L1419) `TaxesAndTotals.calculate_write_off_amount`

---

<a id="e-ctl-acc-392"></a>

### E-CTL-ACC-392 · Preview paid totals from tenders and loyalty

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

On a point-of-sale document the browser writes `base_amount` of each payment row as `amount` times `conversion_rate`, rounded, and sums both columns. On a document that is neither point-of-sale nor a return it empties the `payments` table. Redeemed loyalty (`redeem_loyalty_points` with non-zero `loyalty_amount`) is added to the company-currency paid sum as is, and to the transaction sum divided by `conversion_rate` and rounded. `paid_amount` and `base_paid_amount` are then set, rounded, through the form.

**Edge cases**

- A non-point-of-sale return keeps its payment rows but they are not counted.

**Formula**

paid_amount = round(Σ amount + round(loyalty_amount / conversion_rate)). base_paid_amount = round(Σ base_amount + loyalty_amount).

**Evidence** [taxes_and_totals.js L1352–1378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1352-L1378) `TaxesAndTotals.calculate_paid_amount`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-393"></a>

### E-CTL-ACC-393 · Preview change for cash overpayment

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice · confidence high

The browser zeroes `change_amount` and `base_change_amount`. It computes change only for a Sales Invoice or POS Invoice that is not a return, when `paid_amount` exceeds the rounded total (or grand total) and at least one payment row has `type` Cash. Change is paid minus total, and base change is base paid minus the base rounded (or base grand) total, each rounded at its own precision.

**Edge cases**

- Both amounts are gated on the transaction-currency comparison only.
- Without a cash row an overpayment yields no change.

**Formula**

change_amount = round(paid_amount − (rounded_total or grand_total)). base_change_amount = round(base_paid_amount − (base_rounded_total or base_grand_total)).

**Evidence** [taxes_and_totals.js L1380–1406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1380-L1406) `TaxesAndTotals.calculate_change_amount`

---

<a id="e-ctl-acc-394"></a>

### E-CTL-ACC-394 · Preview automatic write-off of the outstanding amount

`calculation` · trigger `client` · applies to Sales Invoice, POS Invoice, Purchase Invoice · confidence high

When `write_off_outstanding_amount_automatically` is on, the browser sets `write_off_amount` to the current `outstanding_amount` rounded, sets `base_write_off_amount` to it times `conversion_rate` rounded, and recomputes outstanding with default tender filling switched off.

**Settings**

- Document field `write_off_outstanding_amount_automatically`.

**Edge cases**

- When the party account currency differs from the document currency, `outstanding_amount` is a company-currency figure but is copied into `write_off_amount` without conversion and then multiplied by `conversion_rate` again.

**Formula**

write_off_amount = round(outstanding_amount). base_write_off_amount = round(write_off_amount × conversion_rate).

**Evidence** [taxes_and_totals.js L1408–1421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1408-L1421) `TaxesAndTotals.calculate_write_off_amount`; [taxes_and_totals.js L1198–1244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1198-L1244) `TaxesAndTotals.calculate_outstanding_amount`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-ctl-acc-395"></a>

### E-CTL-ACC-395 · Transaction date must fall in an enabled fiscal year

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

The date checked is `posting_date` if the type has that field, otherwise `transaction_date`. When the type has neither, or the chosen field is empty, nothing is checked. Enabled fiscal years are read for the company: years that list the company come first, years with no company list follow, years listing only other companies are excluded, and each group is ordered by latest start date. The first year containing the date (both ends included) is selected. If the type has `fiscal_year` and its value is not that selected year, it is overwritten with it. Without the field the date only has to match some year.

**Conditions**

- A date field with a value exists.

**Refused when**

- No eligible fiscal year contains the date: the message gives the field label, date and company and the save is refused.

**Edge cases**

- A stored fiscal year that also covers the date is replaced when another year has higher priority.
- An empty `posting_date` does not fall back to `transaction_date`.

**Porting notes**

- The year list is cached per company.

**Evidence** [accounts_controller.py L1050–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1050-L1073) `AccountsController.validate_date_with_fiscal_year`; [utils.py L99–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [utils.py L191–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L191-L195) `validate_fiscal_year`; [utils.py L66–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L96) `get_fiscal_year`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-396"></a>

### E-CTL-ACC-396 · Due date limits from dates and payment terms

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

A due date before the base date is refused. With a payment terms template, a latest allowed date is computed starting from `bill_date` or else `posting_date` and applying every term in turn to the running date: a credit-days term adds the days, an end-of-invoice-month term adds the days to the month end, and any other term takes the month end after the credit months; the running date never moves back. A later due date is refused unless the user holds the credit controller role, in which case only a message with the excess days is shown.

**Conditions**

- The upper limit applies only when a template is set.

**Steps**

1. Refuse a due date before the base date.
2. Compute the template limit term by term.
3. Compare and refuse or warn.

**Settings**

- Accounts Settings `credit_controller` names the role that may exceed the limit.

**Refused when**

- The due date is before the posting date (Sales Invoice) or supplier invoice date (Purchase Invoice).
- The due date is after the template limit and the user lacks the role.

**Edge cases**

- With several terms the offsets accumulate one on another.

**Evidence** [accounts_controller.py L1250–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1250-L1273) `AccountsController.validate_due_date`; [party.py L799–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L799-L810) `validate_due_date`; [party.py L813–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L813-L832) `validate_due_date_with_template`; [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`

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

`calculation` · trigger `called-by:is_pricing_rule_given` · applies to Accounts transactions · confidence high

The rule rate starts from the item `price_list_rate`. A rule of type Rate replaces that list rate with its own `rate` only when the rule currency equals the document currency and the rate is non-zero, multiplying by the row `conversion_factor` when no matching rule unit is found. The rule margin is then applied: a Percentage margin in any currency, an Amount margin only in the matching currency. A Discount Amount rule subtracts its `discount_amount` without a currency test, and a Discount Percentage rule subtracts that percentage of the rate including margin. If the rate including margin is zero, no rule rate exists.

**Conditions**

- A matching rule unit is one on an item, item group or brand row of the rule that matches the item (or its template, or an ancestor group) and the row unit.

**Edge cases**

- The result is not rounded here; the caller rounds it.
- A Rate rule in another currency leaves the item list rate in place.

**Formula**

rule rate = list rate with margin - discount amount; percentage discount amount = list rate with margin x discount_percentage / 100

**Evidence** [accounts_controller.py L4503–4515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4503-L4515) `is_pricing_rule_given`; [pricing_rule.py L459–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L459-L475) `update_pricing_rule_uom`; [pricing_rule.py L743–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L743-L799) `apply_price_discount_rule`; [pricing_rule.py L802–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L802-L809) `get_rate_with_rule_margin`; [pricing_rule.py L812–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L812-L828) `get_rate_by_pricing_rule`; [pricing_rule.py L831–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L831-L850) `apply_pricing_rule_margin`

---

<a id="e-ctl-acc-400"></a>

### E-CTL-ACC-400 · Shipping charge amount

`calculation` · trigger `called-by:ShippingRule.apply` · applies to all transactions · confidence high

The charge starts at zero. The rule basis Net Total compares `base_net_total` with the bands, Net Weight compares `total_net_weight`, and Fixed takes `shipping_amount`. For a band basis the first band that has no upper value, or whose lower and upper values include the figure, gives the amount; with no matching band the amount is zero. When the document currency differs from the company currency the amount is divided by `conversion_rate` and rounded to 2 decimals. The result is then written to the tax table ([E-CTL-ACC-402](/kb/rules/e-ctl-acc-4/#e-ctl-acc-402)).

**Conditions**

- A shipping rule is selected.

**Formula**

document-currency charge = round(company charge / `conversion_rate`, 2) for foreign-currency documents

**Evidence** [shipping_rule.py L102–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L102-L131) `ShippingRule.apply`; [shipping_rule.py L133–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L133-L138) `ShippingRule.get_shipping_amount_from_rules`; [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-401"></a>

### E-CTL-ACC-401 · Shipping destination country restriction

`validation` · trigger `called-by:ShippingRule.apply` · applies to all transactions · confidence high

The country is checked only when the document has a shipping address. When the rule lists countries, the address must have a country and that country must be in the list. A rule without a country list, or a document without a shipping address, is not restricted.

**Conditions**

- The document has a shipping address.

**Refused when**

- A shipping address without a country is refused when the rule restricts countries.
- A country outside the rule list is refused and named.

**Evidence** [shipping_rule.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L108-L110) `ShippingRule.apply`; [shipping_rule.py L140–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L140-L153) `ShippingRule.validate_countries`; [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-402"></a>

### E-CTL-ACC-402 · Writing the shipping charge into the tax table

`posting` · trigger `called-by:ShippingRule.apply` · applies to all transactions · confidence high

A selling rule needs a document type with sales taxes and a buying rule one with purchase taxes. The charge row is of type Actual with the rule account and cost center; a buying rule also sets direction Add and category Valuation and Total when any item is a stock or asset item, else Total. Existing rows are matched on these values, where an unconfigured cost center matches empty, null or the company default. The amount of the last matching row is replaced; with no match a new row labelled with the rule is appended. When the rule is applied through the controller method, a rule must be selected and taxes and totals are recalculated afterwards.

**Conditions**

- A shipping rule is selected.

**Refused when**

- A selling rule is refused on a document without sales tax rows.
- A buying rule is refused on a document without purchase tax rows.

**Evidence** [shipping_rule.py L155–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shipping_rule/shipping_rule.py#L155-L191) `ShippingRule.add_shipping_rule_to_tax_table`; [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`; [accounts_controller.py L2784–2802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2802) `AccountsController.get_stock_items`; [accounts_controller.py L1885–1889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1885-L1889) `AccountsController.apply_shipping_rule`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-403"></a>

### E-CTL-ACC-403 · Resolving the round-off account and cost center

`defaulting` · trigger `called-by:AccountsController.make_precision_loss_gl_entry` · applies to Sales Invoice, Purchase Invoice · confidence high

The company `round_off_account` is used, or else `default_expense_account`, and the company `round_off_cost_center`. Unless company defaults are forced, a cost center stored on the Purchase Invoice with the current document name takes precedence, so for a Sales Invoice no stored center is normally found. Both values are resolved before the difference is tested, so a missing setup stops posting even when there is no precision loss.

**Settings**

- Company.`round_off_account`, `default_expense_account` and `round_off_cost_center` supply the defaults.

**Refused when**

- Posting is refused when neither a round-off account nor a default expense account is configured.
- Posting is refused when no round-off cost center can be resolved.

**Evidence** [general_ledger.py L694–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L725) `get_round_off_account_and_cost_center`; [accounts_controller.py L2086–2093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2086-L2093) `AccountsController.make_precision_loss_gl_entry`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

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

### E-CTL-ACC-406 · Cancel the common party journal

`automation` · trigger `on_cancel (sales and purchase invoices)` · applies to Sales Invoice, Purchase Invoice · confidence high

When Accounts Settings `enable_common_party_accounting` is on and the invoice party has a Party Link as secondary party, one submitted journal account row referencing the invoice is looked up. Its journal is cancelled only if it is submitted and system-generated. No journal type filter is applied and only that first row is examined, so if it belongs to a manual journal nothing is cancelled here.

**Conditions**

- The document is a Sales Invoice or Purchase Invoice.
- Common party accounting is enabled and a party link exists.

**Settings**

- Accounts Settings.`enable_common_party_accounting` gates the cancellation.

**Evidence** [accounts_controller.py L2427–2427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2427-L2427) `AccountsController.on_cancel`; [utils.py L949–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L949-L986) `cancel_common_party_journal`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`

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

### E-CTL-ACC-409 · Recalculate payments whose references were removed

`posting` · trigger `on_cancel, when payment unlinking is enabled for the cancelled document` · applies to Payment Entry · confidence high

Matching payment references that are not cancelled have their payment request allocations reversed (except rows moved back to an order) and are set to zero with a new modification stamp. Each affected payment recalculates its amounts; for each removed reference the advance ledger posting is partially reversed using the original amount, which only produces rows when advances are booked in a separate party account. Unused rows are cleared and the payment type is validated against outstanding. A submitted payment without separate booking then has its advance payment ledger rebuilt. The allocated totals and unallocated amount are written directly, order balances of advance vouchers are refreshed, and the user is told which payments were unlinked.

**Conditions**

- Payment references to the cancelled document exist.

**Settings**

- Accounts Settings.`unlink_payment_on_cancellation_of_invoice` (invoices, payments, journals).
- Accounts Settings.`unlink_advance_payment_on_cancelation_of_order` (sales and purchase orders).

**Refused when**

- If any step of recalculating one payment fails, unlinking stops with a payment unlink error asking to cancel that payment entry manually first.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Counterpart of the original advance entry | Counterpart of the original advance entry | Original amount of each removed reference, only with separate advance booking | Partial reversal of the advance posting. |

**Evidence** [utils.py L1211–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1211-L1274) `remove_ref_doc_link_from_pe`; [payment_entry.py L1688–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1688-L1700) `PaymentEntry.add_advance_gl_entries`; [accounts_controller.py L2429–2435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2429-L2435) `AccountsController.on_cancel`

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

`calculation` · trigger `called-by:get_rows_with_kept_reservation` · applies to Sales Order · confidence high

Open reservations are the submitted Stock Reservation Entries of the voucher type and number whose `delivered_qty` is strictly below `reserved_qty`, grouped by `voucher_detail_no`. A detail row therefore keeps its reservation as long as one of its entries is not fully delivered.

**Formula**

open quantity = sum of reserved_qty - sum of delivered_qty per detail row

**Evidence** [accounts_controller.py L4683–4684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4683-L4684) `get_rows_with_kept_reservation`; [stock_reservation_entry.py L1066–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_reservation_entry/stock_reservation_entry.py#L1066-L1085) `get_sre_reserved_qty_details_for_voucher`

---

<a id="e-ctl-acc-412"></a>

### E-CTL-ACC-412 · Blanket increase limit

`validation` · trigger `called-by:validate_blanket_order_changes` · applies to Sales Order, Purchase Order · confidence high

The Blanket Order tests each of its item rows whose item code has a positive increase. The allowance percentage comes from Selling Settings for a Sales Order and from Buying Settings for a Purchase Order. The remaining quantity is the blanket quantity plus the allowance less the quantity already ordered, rounded at the precision of the blanket `qty`. The update is refused when that row has a non-zero `qty` and the remaining quantity is below the increase rounded at the same precision; equality passes. The check is reached only from Update Items on a Sales Order or Purchase Order, for a positive change on a blanket order ([E-CTL-ACC-226](/kb/rules/e-ctl-acc-2/#e-ctl-acc-226)).

**Conditions**

- The check is reached only from Update Items on a Sales Order or Purchase Order, for a positive change on a blanket order ([E-CTL-ACC-226](/kb/rules/e-ctl-acc-2/#e-ctl-acc-226)).

**Settings**

- Selling Settings `blanket_order_allowance` applies to sales orders and Buying Settings `blanket_order_allowance` to purchase orders; empty counts as zero.

**Refused when**

- The increase exceeds the remaining quantity; the message names the item, the remaining quantity and the blanket order.

**Edge cases**

- A blanket row with zero `qty` imposes no limit.
- Several blanket rows for the same item are each tested against the whole increase.

**Formula**

remaining = qty + qty x blanket_order_allowance / 100 - ordered_qty

**Evidence** [accounts_controller.py L4774–4778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4774-L4778) `validate_blanket_order_changes`; [blanket_order.py L116–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L116-L134) `BlanketOrder.validate_qty_can_be_ordered`; [accounts_controller.py L4752–4761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4752-L4761) `validate_blanket_order_changes`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

A tax row of an item or item group is applicable only if its Item Tax Template is enabled and belongs to the document's company, its `valid_from` is not after the validity date (an empty start counts as the earliest date), and its net rate band admits the row. The validity date is the bill date, else posting date, else transaction date, else today. A zero `maximum_net_rate` means no band; otherwise `base_net_rate` must lie between `minimum_net_rate` and `maximum_net_rate` inclusive.

**Conditions**

- Require enabled same-company template with `valid_from` no later than that date, treating absent start as earliest possible date.
- Ignore both price limits for zero maximum.
- Otherwise require `base_net_rate` between `minimum_net_rate` and `maximum_net_rate` inclusive.

**Edge cases**

- Require enabled same-company template with `valid_from` no later than that date, treating absent start as earliest possible date.
- Ignore both price limits for zero maximum.
- Otherwise require `base_net_rate` between `minimum_net_rate` and `maximum_net_rate` inclusive.

**Evidence** [taxes_and_totals.py L112–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L112-L122) `calculate_taxes_and_totals.validate_item_tax_template`; [taxes_and_totals.py L138–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L138-L138) `calculate_taxes_and_totals.validate_item_tax_template`; [get_item_details.py L1050–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1050-L1065) `get_applicable_item_taxes`; [get_item_details.py L1084–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1084-L1085) `get_item_tax_valid_from`; [get_item_details.py L1089–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1089-L1103) `is_within_valid_range`; [data.py L126–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L126-L127) `getdate`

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

### E-CTL-ACC-417 · Server permission checks for the payment mode account

`permission` · trigger `api:erpnext.accounts.doctype.sales_invoice.sales_invoice.get_bank_cash_account` · applies to Mode of Payment, forms with payment modes · confidence high

`get_bank_cash_account` requires select permission on the Company, then that the Mode of Payment appears in the user permitted list, then reads `default_account` from the Mode of Payment Account row of that mode and company, and finally requires select permission on that account before returning it.

**Refused when**

- The user cannot select the company: a permission error is raised.
- The mode of payment is not in the user permitted list: a permission error naming the mode is raised.
- No default account is configured for the mode in the company: the user is asked to set a default cash or bank account in the mode of payment.
- The user cannot select the resolved account: a permission error is raised.

**Evidence** [sales_invoice.py L3046–3076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3046-L3076) `get_bank_cash_account`; [accounts.js L280–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L280-L292) `erpnext.accounts.pos.get_payment_mode_account`

---

<a id="e-ctl-acc-418"></a>

### E-CTL-ACC-418 · Original payment modes for a point-of-sale refund

`permission` · trigger `api:erpnext.controllers.sales_and_purchase_return.get_payment_data` · applies to Sales Invoice, POS Invoice · confidence high

`get_payment_data` finds the parent document type of the invoice from its Sales Invoice Payment rows and returns an empty list if there are none. It refuses parent types other than Sales Invoice and POS Invoice, requires permission on the named invoice, and returns `mode_of_payment` and `amount` of every payment row, without grouping or filtering out zero amounts.

**Refused when**

- A parent type other than Sales Invoice or POS Invoice is refused as an invalid document type.
- A user without access to the original invoice gets a permission error.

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

**Audit** round 2 (before the re-read): faithful

---

<a id="e-ctl-acc-422"></a>

### E-CTL-ACC-422 · Banker rounding

`calculation` · trigger `called-by:calculate_taxes_and_totals._set_in_company_currency` · applies to Accounts transactions · confidence high

Under nonlegacy Banker's Rounding, chosen by System Settings.`rounding_method` (an empty setting means the legacy variant of [E-CTL-ACC-421](/kb/rules/e-ctl-acc-4/#e-ctl-acc-421), and an unknown value is refused), zero rounds to zero. Otherwise the absolute value is scaled by ten to the precision and rounded to 12 places, returning zero if nothing remains. With epsilon equal to 2 raised to (log base 2 of the scaled value minus 52), a value whose fraction is within epsilon of one half, while epsilon is below one half, goes to the even neighbour; other values round to nearest with ties to even. The result is unscaled and the sign restored.

**Conditions**

- System Settings.`rounding_method` is Banker's Rounding.

**Settings**

- System Settings.`rounding_method` selects legacy banker, banker or commercial rounding.

**Refused when**

- Reject unknown methods and identify the invalid rounding choice.

**Formula**

Epsilon = 2 raised to (base two logarithm of scaled magnitude − 52).

**Evidence** [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Edge cases**

- The remainder takes the sign of the fraction, so for a negative total an exact half is rounded away from zero, while for a positive total it is rounded down.

**Formula**

Result before final rounding = value − remainder + fraction only when above halfway, otherwise value − remainder.

**Evidence** [taxes_and_totals.py L1008–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1008-L1015) `calculate_taxes_and_totals.set_rounded_total`; [data.py L1340–1350](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1340-L1350) `remainder`; [data.py L1367–1381](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1367-L1381) `round_based_on_smallest_currency_fraction`; [taxes_and_totals.py L359–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L359-L365) `calculate_taxes_and_totals._set_in_company_currency`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

---

<a id="e-ctl-acc-425"></a>

### E-CTL-ACC-425 · Browser rounding to the smallest currency fraction

`calculation` · trigger `client` · applies to transaction previews · confidence high

`round_based_on_smallest_currency_fraction` reads `smallest_currency_fraction_value` of the currency. When it is set, the browser takes the remainder of the value by that increment (both scaled by 10 to the precision, with the sign aligned to the increment and the result rounded at the precision). A remainder strictly greater than half the increment rounds up by adding the increment minus the remainder; otherwise the remainder is subtracted. With no increment the value is rounded to an integer by the configured rounding method. No further field rounding is applied to the result.

**Settings**

- Currency `smallest_currency_fraction_value`.
- System default `rounding_method` governs the remainder and integer rounding ([E-CTL-ACC-426](/kb/rules/e-ctl-acc-4/#e-ctl-acc-426)).

**Refused when**

- An unknown rounding method raises an error naming it.

**Formula**

r = value mod fraction; result = value + fraction − r if r &gt; fraction / 2, else value − r.

**Evidence** [taxes_and_totals.js L949–957](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L949-L957) `TaxesAndTotals.set_rounded_total`; [number_format.js L287–303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L287-L303) `remainder`; [number_format.js L305–321](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L305-L321) `round_based_on_smallest_currency_fraction`; [number_format.js L208–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L265) `_round`; [number_format.js L272–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L281) `precision`; [number_format.js L8–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L28) `flt`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-426"></a>

### E-CTL-ACC-426 · Browser rounding methods

`calculation` · trigger `client` · applies to Transaction previews · confidence high

Browser rounding uses the method passed in, else the system default `rounding_method`, else `Banker's Rounding (legacy)`. Legacy works on the absolute value scaled by 10 to the precision, first fixed to 8 decimals; only at zero precision does an exact half go to the even integer, and otherwise halves round up in magnitude. `Banker's Rounding` sends a value within a tiny tolerance of half to the even neighbour at any precision. `Commercial Rounding` adds the tolerance (dropped when it reaches 0.25) to the magnitude and rounds halves away from zero. Without a current form, field precision is the system default `float_precision`.

**Refused when**

- Any other method name raises an error naming it.

**Edge cases**

- A call with no precision given returns the parsed number unrounded.

**Formula**

tolerance = 2^(log2(|scaled value|) − 52).

**Evidence** [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`; [number_format.js L208–265](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L208-L265) `_round`; [number_format.js L272–281](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L272-L281) `precision`; [number_format.js L8–28](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/utils/number_format.js#L8-L28) `flt`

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

**Audit** round 1 (before the re-read): faithful, then none-needed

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

### E-CTL-ACC-429 · Recurrence hook for invoices

`state` · trigger `on_recurring` · applies to Sales Invoice, Purchase Invoice · confidence high

The invoice recurrence hook first runs the shared rate refresh ([E-CTL-ACC-065](/kb/rules/e-ctl-acc-1/#e-ctl-acc-065)). A Sales Invoice then copies `write_off_amount`, `po_no` and `payment_terms_template` from the reference document. Both invoice types clear `due_date`, so the schedule is rebuilt for the new posting date, and then shift service dates ([E-CTL-ACC-042](/kb/rules/e-ctl-acc-1/#e-ctl-acc-042)).

**Edge cases**

- Sales Order and Quotation extend the same shared hook with their own date handling.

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

### E-CTL-ACC-432 · Quantity and rate signs on invoice returns

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

A Sales or Purchase Invoice return runs the status updater row check. For each status configuration that has `target_ref_field`, every child row with a quantity must not be positive, and rows with item code and rate must not have a negative rate unless that side allows negative rates. Zero quantity passes.

**Conditions**

- The invoice is a return.
- At least one status configuration with a reference field exists; invoices define one for billing against their order from the start.

**Settings**

- Selling Settings `allow_negative_rates_for_items` (sales documents).
- Buying Settings `allow_negative_rates_for_items` (purchase documents).

**Refused when**

- A row quantity is positive on a return: the item must have a negative quantity.
- A row rate is negative and negative rates are not allowed for the side: the message names the setting to enable.
- A negative quantity on a non-return is refused by the same shared check.

**Evidence** [accounts_controller.py L329–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L331) `AccountsController.validate`; [status_updater.py L283–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L283-L330) `StatusUpdater.validate_qty`; [sales_invoice.py L300–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L300-L315) `SalesInvoice.__init__`

---

<a id="e-ctl-acc-433"></a>

### E-CTL-ACC-433 · Over-billing check run by the return quantity validator

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence medium

In the same validator, rows of the configured source type that carry the order link are collected. For a billing configuration on a return, they are all discarded when the invoice does not update the order billed amount (`update_billed_amount_in_sales_order` or `update_billed_amount_in_purchase_order` off); otherwise, outside cancellation, only rows whose `qty` times `rate` is positive are kept. For the remaining rows, submitted order rows whose billed value already exceeds their amount are compared with the allowance: an excess of more than 0.01 percentage points beyond it is refused unless the user holds the over-billing role, who only gets a warning.

**Conditions**

- Overflow checking is not disabled for the configuration and rows remain.

**Settings**

- Accounts Settings `role_allowed_to_over_bill`.

**Refused when**

- The billed amount exceeds the allowed amount and the user lacks the role.

**Edge cases**

- Internal customers and suppliers are exempt from the amount limit.
- Because return rows normally have negative quantity and positive rate, they are filtered out before any limit test.

**Evidence** [status_updater.py L345–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L345-L365) `StatusUpdater.validate_qty`; [status_updater.py L407–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L407-L420) `StatusUpdater.validate_qty`; [status_updater.py L440–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L440-L465) `StatusUpdater.fetch_items_with_pending_qty`; [status_updater.py L500–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L500-L535) `StatusUpdater.check_overflow_with_allowance`; [sales_invoice.py L313–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L313-L314) `SalesInvoice.__init__`; [purchase_invoice.py L271–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L271-L272) `PurchaseInvoice.__init__`; [accounts_controller.py L329–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L329-L331) `AccountsController.validate`

---

<a id="e-ctl-acc-434"></a>

### E-CTL-ACC-434 · Return must reference an existing document of the same party

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

For a return with `return_against`, the original must exist among documents of the same type and have the same party: `customer` for Sales Invoice and Delivery Note, `supplier` for other types. A return without `return_against` is not checked by the shared return validation.

**Conditions**

- The type has `is_return`, it is set and `return_against` is filled.

**Refused when**

- The referenced document does not exist.
- The party differs from the original: both parties and the original are named.

**Evidence** [accounts_controller.py L355–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L355-L364) `AccountsController.validate`; [sales_and_purchase_return.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L39-L47) `validate_return`; [sales_and_purchase_return.py L159–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L159-L177) `validate_return_against`

---

<a id="e-ctl-acc-435"></a>

### E-CTL-ACC-435 · Return posting time, currency and rate

`validation` · trigger `validate` · applies to Accounts transactions · confidence high

When the original is submitted and has the same company and party, the return posting date and time must not be earlier than the original (a missing time counts as midnight), and `currency` and `conversion_rate` must equal the original values. A Sales Invoice return may not have `update_stock` if the original did not.

**Conditions**

- Same company, same party, original submitted; otherwise these four tests are skipped.

**Refused when**

- The return is posted before the original.
- The currency differs from the original.
- The exchange rate differs from the original.
- Stock update is selected although the original sales invoice did not deliver stock.

**Edge cases**

- An identical timestamp is accepted.

**Evidence** [accounts_controller.py L364–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L364-L364) `AccountsController.validate`; [sales_and_purchase_return.py L39–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L39-L47) `validate_return`; [sales_and_purchase_return.py L179–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L179-L217) `validate_return_against`

---

<a id="e-ctl-acc-436"></a>

### E-CTL-ACC-436 · Purchase return from a warehouse that did not receive the goods

`validation` · trigger `validate during submit` · applies to Purchase Receipt, Purchase Invoice · confidence medium

On submission of a linked Purchase Receipt return, or a stock-updating Purchase Invoice return, a row is "moved" when it has negative quantity, a stock item without serial or batch numbers valued by FIFO or LIFO, and a warehouse that is neither the accepted nor rejected warehouse of its source receipt row (any row of the same item when the return row has no reference). All negative rows of the same item and warehouse are then processed, rows from their receipt warehouse first. Each deducts its absolute stock quantity from the quantity that the warehouse queue holds at the rounded return rate just before the posting time. A moved row that leaves this negative is refused.

**Conditions**

- `docstatus` is 1; a Purchase Invoice also needs `update_stock`.

**Refused when**

- The warehouse does not hold enough of the item at the receipt rate: the user is asked to move the goods back to the receiving warehouse and return them from there.

**Formula**

stock quantity = |round(qty × conversion factor)|, with factor 1 when `uom` equals `stock_uom`.

**Evidence** [sales_and_purchase_return.py L50–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L50-L85) `validate_return_warehouse_stock`; [sales_and_purchase_return.py L88–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L88-L157) `get_receipt_warehouses_if_moved`; [accounts_controller.py L364–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L364-L364) `AccountsController.validate`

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

**Audit** round 1 (before the re-read): incomplete, then corrected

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

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-444"></a>

### E-CTL-ACC-444 · Ledger submission and reversal of invoices

`posting` · trigger `called-by:make_gl_entries of Sales Invoice and Purchase Invoice` · applies to Sales Invoice, Purchase Invoice · confidence high

A Sales Invoice builds its customer, tax, internal transfer, item, precision and discount rows, applies regional processing, merges them and then adds the later point of sale, write-off and rounding rows. On submit both invoice types post nonempty rows without a second merge and then call exchange booking, which does nothing for invoices ([E-CTL-ACC-489](/kb/rules/e-ctl-acc-4/#e-ctl-acc-489)). The outstanding update is deferred and run afterwards for a sales invoice with point of sale, write-off account or loyalty redemption, and for a purchase invoice that is paid or has a write-off account, targeting the original of a linked return. A Purchase Invoice cancels provisional entries on submit and cancel. Cancellation reverses rows by voucher type and number: always for purchases, and for sales when rows exist or when stock is updated under perpetual inventory.

**Conditions**

- The invoice is being submitted or cancelled.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Invoice debit rows | Invoice credit rows | Invoice ledger rows | Reversed by voucher type and number. |

**Evidence** [sales_invoice.py L1968–2007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2007) `SalesInvoice.make_gl_entries`; [sales_invoice.py L2012–2035](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2012-L2035) `SalesInvoice.get_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `PurchaseInvoice.make_gl_entries`; [purchase_invoice.py L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1091-L1101) `PurchaseInvoice.update_supplier_outstanding`; [accounts_controller.py L2163–2164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2164) `AccountsController.make_exchange_gain_loss_journal`

---

<a id="e-ctl-acc-445"></a>

### E-CTL-ACC-445 · Quotation ordered quantities and floors

`defaulting` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Quotation, Supplier Quotation · confidence high

For a Quotation or Supplier Quotation, the call first reads the parent's submitted rows whose `ordered_qty` is above zero, keyed by row name. The map is passed to row deletion, where only a Quotation refuses removing an ordered row. For a retained row found in the map, a changed numeric rate is refused first, then a proposed quantity times the effective factor that is strictly below the stored `ordered_qty`. A Supplier Quotation also remembers the requests for quotation on its rows before the edit, so their supplier status is refreshed afterwards even if the rows are gone.

**Conditions**

- The parent is a Quotation or Supplier Quotation.

**Refused when**

- Reject removal of an ordered Quotation item and explain that it has been ordered.
- Refuse to reprice a row already ordered or purchased against a quotation.
- Refuse stock below the ordered or purchased quantity.

**Edge cases**

- Rows with no ordered quantity, and new rows, have no floor.
- Rows skipped as unchanged are not tested.

**Evidence** [accounts_controller.py L5220–5226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5220-L5226) `update_child_qty_rate`; [quotation.py L738–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L738-L746) `get_ordered_items`; [supplier_quotation.py L415–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L415-L423) `get_ordered_items`; [accounts_controller.py L4723–4725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4723-L4725) `validate_child_on_delete`; [accounts_controller.py L4891–4893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4891-L4893) `validate_and_delete_children`; [accounts_controller.py L5458–5460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5458-L5460) `update_child_qty_rate`; [accounts_controller.py L5234–5239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5234-L5239) `update_child_qty_rate`; [accounts_controller.py L5251–5271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5251-L5271) `update_child_qty_rate`; [accounts_controller.py L5289–5289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5289-L5289) `update_child_qty_rate`; [accounts_controller.py L5067–5069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5067-L5069) `update_child_qty_rate.validate_quantity_and_rate`; [accounts_controller.py L5096–5111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5096-L5111) `update_child_qty_rate.validate_quantity_and_rate`; [accounts_controller.py L5113–5127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5113-L5127) `update_child_qty_rate.get_new_conversion_factor`; [accounts_controller.py L5245–5249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5245-L5249) `update_child_qty_rate`

**Audit** round 1 (before the re-read): incomplete, then corrected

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

<a id="e-ctl-acc-465"></a>

### E-CTL-ACC-465 · Preview cash or non-trade discount reduces the grand total only

`calculation` · trigger `client` · applies to Sales and purchase transaction forms (browser preview) · confidence high

After the header discount step, when `apply_discount_on` is `Grand Total` and `is_cash_or_non_trade_discount` is set, the browser subtracts `discount_amount` from `grand_total` and `base_discount_amount` from `base_grand_total`, zeroes `rounding_adjustment` and `base_rounding_adjustment`, and recomputes the rounded total. Items, taxes and net totals are not reduced, because the distribution is skipped for this combination.

**Conditions**

- `apply_discount_on` is `Grand Total`.
- `is_cash_or_non_trade_discount` is truthy.

**Evidence** [taxes_and_totals.js L91–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L91-L103) `TaxesAndTotals.calculate_discounted_totals`; [taxes_and_totals.js L1027–1045](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L1027-L1045) `TaxesAndTotals.apply_discount_amount`

---

<a id="e-ctl-acc-466"></a>

### E-CTL-ACC-466 · Preview conversion to company currency

`calculation` · trigger `client` · applies to Sales and purchase transaction forms (browser preview) · confidence high

Every browser conversion made through the shared helper `set_in_company_currency` from a transaction-currency field to its `base_` counterpart first rounds the source value at the source field precision, multiplies by the document `conversion_rate`, and rounds the product at the precision of the `base_` field. Not every company-currency value goes through this helper: for example `base_grand_total` is multiplied out from `grand_total` in the totals step without first rounding the source at its field precision ([E-CTL-ACC-382](/kb/rules/e-ctl-acc-4/#e-ctl-acc-382)).

**Formula**

company-currency value = round(round(value, its precision) × conversion_rate, base field precision).

**Evidence** [taxes_and_totals.js L296–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L296-L304) `TaxesAndTotals.set_in_company_currency`; [taxes_and_totals.js L885–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L885-L919) `TaxesAndTotals.calculate_totals`

---

<a id="e-ctl-acc-467"></a>

### E-CTL-ACC-467 · Preview custom charge type base resolvers

`integration` · trigger `client` · applies to Sales and purchase transaction forms (browser preview) · confidence high

A localisation can register a browser function per charge type in `taxable_base_resolvers`. For a charge type that is not one of the built-in calculation cases, the preview takes the taxable base of an item from the registered function, converted to a number, and falls back to the item `net_amount` when none is registered. The same base is used both for the inclusive-price extraction and for the tax amount. The registry mirrors the server hook `erpnext_taxable_base_resolvers` but is populated separately, so a localisation must register both to keep preview and saved values equal.

**Conditions**

- The registry is keyed by `charge_type`; an existing registry object is kept when the script loads.

**Edge cases**

- `On Paid Amount` rows fall through to this custom path in a transaction preview.

**Evidence** [taxes_and_totals.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L6-L9) `<module>`; [taxes_and_totals.js L472–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L472-L490) `TaxesAndTotals.get_item_taxable_base`; [taxes_and_totals.js L779–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/taxes_and_totals.js#L779-L786) `TaxesAndTotals.get_current_tax_amount`; [taxes_and_totals.py L802–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L802-L829) `calculate_taxes_and_totals.get_item_taxable_base`

---

<a id="e-ctl-acc-468"></a>

### E-CTL-ACC-468 · Which forms get the shared tax, advance and payment behaviours

`automation` · trigger `client` · applies to Sales Invoice, Purchase Invoice, POS Invoice, Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Payment Entry, Sales Taxes and Charges Template, Purchase Taxes and Charges Template, Quotation · confidence medium

The shared browser behaviours apply only where a form script registers them. Tax form validations (`setup_tax_validations`) are registered for Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Delivery Note, Purchase Receipt, Payment Entry and both tax templates. Row triggers (`setup_tax_filters`) are registered on the child types Sales Taxes and Charges, Purchase Taxes and Charges or Advance Taxes and Charges. Advance refetch triggers are registered for Sales and Purchase Invoice, and the payment mode handler for Sales Invoice and POS Invoice. The Quotation script registers the form validations under the sales template type, not under Quotation.

**Edge cases**

- The Quotation form therefore does not get the account and cost center filters or the grid-row mandatory toggle from its own registration.

**Open questions**

- Whether another loaded script supplies these filters on Quotation and POS Invoice forms.

**Evidence** [sales_invoice.js L6–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.js#L6-L11) `<module>`; [purchase_invoice.js L6–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.js#L6-L10) `<module>`; [sales_order.js L4–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L4-L7) `<module>`; [purchase_order.js L7–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L7-L10) `<module>`; [delivery_note.js L6–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.js#L6-L13) `<module>`; [purchase_receipt.js L6–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.js#L6-L9) `<module>`; [payment_entry.js L5–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.js#L5-L8) `<module>`; [quotation.js L4–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L4-L7) `<module>`; [sales_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_taxes_and_charges_template/sales_taxes_and_charges_template.js#L4-L6) `<module>`; [purchase_taxes_and_charges_template.js L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_taxes_and_charges_template/purchase_taxes_and_charges_template.js#L4-L6) `<module>`; [pos_invoice.js L7–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.js#L7-L7) `<module>`; [accounts.js L8–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/accounts.js#L8-L11) `erpnext.accounts.taxes.setup_tax_validations`

---

<a id="e-ctl-acc-469"></a>

### E-CTL-ACC-469 · Typed refusal errors of the accounts controller

`data-model` · trigger `validate` · applies to all transactions · confidence high

The accounts controller defines two distinct validation error types that callers can catch: `AccountMissingError`, raised when no default party account can be determined, and `InvalidQtyError`, raised when an item quantity is zero where that is not allowed. Both are subclasses of the framework validation error. The conditions are [E-CTL-ACC-137](/kb/rules/e-ctl-acc-2/#e-ctl-acc-137) and [E-CTL-ACC-089](/kb/rules/e-ctl-acc-1/#e-ctl-acc-089).

**Refused when**

- A required party account cannot be found: `AccountMissingError` with a message listing where to set it.
- A row has zero quantity (returns early when `allow_zero_qty` is flagged, and skips stock receipt rows with rejected quantity): `InvalidQtyError` naming the row and item.

**Evidence** [accounts_controller.py L102–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L102-L107) `AccountMissingError`; [accounts_controller.py L1845–1860](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1845-L1860) `AccountsController.validate_qty_is_not_zero`; [accounts_controller.py L2914–2914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2914-L2914) `AccountsController.raise_missing_debit_credit_account_error`

---

<a id="e-ctl-acc-470"></a>

### E-CTL-ACC-470 · Application wiring into the accounts controller and tax totals

`integration` · trigger `scheduler:daily_maintenance` · applies to all transactions · confidence high

The application configuration connects this package in two ways. The daily maintenance schedule runs `update_invoice_status`. Regional overrides replace, by company region, `validate_regional` for Italy (with the Italian sales invoice validation) and `update_itemised_tax_data` for Italy, the United Arab Emirates and Saudi Arabia (Saudi Arabia reuses the Emirates function). A function marked regional runs its own body unless the current region has an override for its path, in which case the last registered override runs instead.

**Conditions**

- An override applies only when the region returned for the current company lists the function path.

**Evidence** [hooks.py L718–735](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L718-L735) `<module>`; [hooks.py L569–572](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L572) `<module>`; [__init__.py L136–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L136-L152) `allow_regional`; [accounts_controller.py L5551–5553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5551-L5553) `validate_regional`; [accounts_controller.py L4338–4341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4338-L4341) `update_invoice_status`; [taxes_and_totals.py L1500–1503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1500-L1503) `update_itemised_tax_data`

---

<a id="e-ctl-acc-471"></a>

### E-CTL-ACC-471 · Print templates and compact item printing

`report` · trigger `before_print` · applies to Transactions built on the accounts controller · confidence high

For every document, after the type-specific steps, the item table and tax print templates are attached, using the print settings passed by the caller. The item step sets templates for quantity and serial and batch details and the compact field list description, qty, rate and amount. When `compact_item_print` is on, the description column also gets its own template and a column formatter that returns the display columns other than the compact fields, image, item code and item name. The tax step always attaches the total template, and attaches the separate taxes template only when taxes are not shown as a table. It also flags inclusive tax display when Accounts Settings `show_inclusive_tax_in_print` is on and at least one tax row is included in the print rate.

**Settings**

- Print setting `compact_item_print` enables compact item rows.
- Accounts Settings `show_inclusive_tax_in_print` enables inclusive tax presentation.
- Accounts Settings `show_taxes_as_table_in_print` suppresses the separate taxes template.

**Evidence** [accounts_controller.py L912–913](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L912-L913) `AccountsController.before_print`; [print_settings.py L5–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L5-L51) `set_print_templates_for_item_table`; [print_settings.py L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/print_settings.py#L48-L54) `format_columns`; [accounts_controller.py L2036–2047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2036-L2047) `AccountsController.is_inclusive_tax`

---

<a id="e-ctl-acc-472"></a>

### E-CTL-ACC-472 · Default terms when a sales or purchase draft is loaded

`defaulting` · trigger `onload` · applies to Selling documents, Buying documents · confidence high

When a draft with a company and empty terms is loaded, a missing `tc_name` is taken from the company `default_selling_terms` (selling documents) or `default_buying_terms` (buying documents). The terms are then rendered for display only if the template exists, is not disabled and is marked for that side.

**Conditions**

- The document is a draft, has a company and no terms.

**Settings**

- Company `default_selling_terms` and `default_buying_terms`.

**Edge cases**

- The defaulted `tc_name` stays on the loaded document even when the template is disabled or for the other side.

**Evidence** [selling_controller.py L53–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L53-L58) `SellingController.onload`; [buying_controller.py L145–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L145-L150) `BuyingController.onload`; [accounts_controller.py L937–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L937-L950) `AccountsController.set_missing_terms_for_display`

---

<a id="e-ctl-acc-473"></a>

### E-CTL-ACC-473 · Terms are defaulted and rendered on every save

`defaulting` · trigger `validate (document event set_terms)` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, Request for Quotation · confidence high

A document event runs after controller validation. For a new document with neither `tc_name` nor terms it selects the company default template for the document side, only if that template is enabled, applicable to the side and readable by the user. Then, if a template is selected and the user may read it, it first clears terms left over from a previous template (the template changed while the terms text did not) and renders missing terms with errors raised.

**Conditions**

- Rendering is skipped, keeping the existing terms, when the user cannot read the template.

**Refused when**

- The selected template fails to render with a template or type error: saving is refused.

**Evidence** [hooks.py L512–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L512-L540) `<module>`; [terms_and_conditions.py L201–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L201-L241) `set_terms`; [accounts_controller.py L915–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L935) `AccountsController.set_missing_terms`

---

<a id="e-ctl-acc-474"></a>

### E-CTL-ACC-474 · Return rows must correspond to the original rows

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, other returnable transactions · confidence high

Return rows are matched with rows of the original by item, or by item and source row where the row carries the source link; for Delivery Note and Sales Invoice the packed items of the original also count. A row with a negative or zero quantity or received quantity whose key is not in the original is reported: it is refused when matched by source row or on a Delivery Note, otherwise only warned. A matched row passes the quantity limit of [E-CTL-ACC-475](/kb/rules/e-ctl-acc-4/#e-ctl-acc-475). On Delivery Note and Sales Invoice, unless the item is valued by Moving Average, its rate must not exceed the highest original rate per stock unit times the row conversion factor, both rounded at rate precision. Stock items need a warehouse, except on invoices without `update_stock`. At least one row must actually return something.

**Conditions**

- Runs for a return with `return_against`.

**Refused when**

- A referenced return item does not exist in the original.
- The rate exceeds the original rate.
- A warehouse is missing on a stock item where it is mandatory.
- No item has a negative quantity (for the listed document types, a negative received or rejected quantity also counts).

**Edge cases**

- On Delivery Note all returns of an item are additionally held to its total delivered quantity, and returned product bundle components are limited to what is left of each delivered component.
- A row without item code but with an item name counts as returned on sales documents, and on purchase documents only when its quantity is negative.
- When the original rate is zero the rate ceiling is not applied.

**Evidence** [sales_and_purchase_return.py L220–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L220-L300) `validate_returned_items`; [sales_and_purchase_return.py L302–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L302-L333) `validate_returned_items`; [sales_and_purchase_return.py L336–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L336-L392) `validate_returned_bundle_components`; [sales_and_purchase_return.py L499–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L499-L504) `validate_delivery_note_item_qty`; [accounts_controller.py L364–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L364-L364) `AccountsController.validate`

---

<a id="e-ctl-acc-475"></a>

### E-CTL-ACC-475 · Cannot return more than what was billed or moved

`validation` · trigger `validate` · applies to Returnable sales and purchase transactions · confidence high

For each matched return row, the quantity already returned by other submitted returns against the same original, plus this row, plus earlier rows of this return, must not exceed the original quantity. Stock quantity is checked, and also received and rejected quantity on receipts and stock-updating purchase invoices. Invoices without `update_stock` are compared in the row unit, rounding the original quantity down; a Delivery Note check keyed by item code alone (the item total across all delivered rows, and return rows without `dn_detail`) is made in the stock unit; every other check is made in the finer of the row and stock units. A positive quantity is refused.

**Conditions**

- A column is tested only when the original or the row has a non-zero quantity in it.

**Refused when**

- A quantity is not negative in the return.
- The item has already been fully returned and the row returns nothing.
- The row would return more than the remaining quantity: the maximum returnable is stated.

**Edge cases**

- A row returning from the rejected warehouse of a receipt is compared against the original rejected quantity.
- A Delivery Note row without `dn_detail` counts at the stock quantity it stores.

**Formula**

returned so far + |this row| ≤ original quantity (in the checking unit).

**Evidence** [sales_and_purchase_return.py L395–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L395-L476) `validate_quantity`; [sales_and_purchase_return.py L479–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L479-L496) `get_return_check_uom_factor`; [sales_and_purchase_return.py L507–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L507-L520) `add_returned_row`; [sales_and_purchase_return.py L585–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L585-L620) `get_already_returned_items`; [accounts_controller.py L364–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L364-L364) `AccountsController.validate`; [sales_and_purchase_return.py L499–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L499-L504) `validate_delivery_note_item_qty`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-ctl-acc-476"></a>

### E-CTL-ACC-476 · Item lookup requires permission on the Item

`permission` · trigger `called-by:AccountsController.set_missing_item_details` · applies to all transactions · confidence high

The item detail lookup loads the Item from cache and checks that the current user has permission on it before returning any value, so filling missing item details fails for a user without that permission. The only exception is a Supplier Quotation document object saved with `ignore_permissions`, which is how the supplier portal saves it.

**Conditions**

- The row has an `item_code`.

**Refused when**

- The lookup is refused when the user lacks permission on the Item, except for the portal supplier quotation case.

**Evidence** [accounts_controller.py L1397–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1397-L1397) `AccountsController.set_missing_item_details`; [get_item_details.py L135–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L135-L142) `_get_item_details`

---

<a id="e-ctl-acc-477"></a>

### E-CTL-ACC-477 · A row saved without a rate is remembered as left out

`state` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

Before looked-up values are written, a row whose `rate` is null is flagged `rate_left_out`. A later check that tells a deliberately entered zero rate from a missing one uses this flag: a row keeps its zero rate only if the rate is not null, the flag is absent, the rate is zero and none of `discount_percentage`, `discount_amount` or `margin_rate_or_amount` is nonzero.

**Evidence** [accounts_controller.py L1403–1404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1403-L1404) `AccountsController.set_missing_item_details`; [accounts_controller.py L997–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L997-L1008) `AccountsController.flag_zero_rates_entered`

---

<a id="e-ctl-acc-478"></a>

### E-CTL-ACC-478 · Serial list replaced when its count does not match the stock quantity

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

For a row that already holds `serial_no` and does not use `use_serial_batch_fields`, the system multiplies the absolute row quantity by `conversion_factor` (1.0 when falsy) and counts the parsed serial numbers. If the two numbers differ, the serial list on the row is replaced by the looked-up list; if they are equal the entered list is kept.

**Conditions**

- A non-null `serial_no` is returned by the lookup and the general overwrite policy did not apply.

**Formula**

serials replaced when abs(`qty`) × (`conversion_factor` or 1.0) ≠ number of serial numbers on the row

**Evidence** [accounts_controller.py L1432–1438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1432-L1438) `AccountsController.set_missing_item_details`; [accounts_controller.py L1410–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1410-L1415) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-479"></a>

### E-CTL-ACC-479 · Empty expense account is filled from the lookup

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to all transactions · confidence high

A looked-up `expense_account` is written when the row `expense_account` is empty. This applies whether or not any pricing rule was removed.

**Evidence** [accounts_controller.py L1457–1458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1457-L1458) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-480"></a>

### E-CTL-ACC-480 · How the factor between two units is looked up

`calculation` · trigger `called-by:AccountsController.set_missing_item_details (rows without an item code)` · applies to all transactions · confidence high

The factor from one unit to the stock unit is 1.0 when both are the same. Otherwise the system takes, in this order: a positive UOM Conversion Factor defined from the unit to the stock unit; the reciprocal of a positive factor defined the opposite way, rounded to the precision of the factor field; the ratio of two positive factors of the same category that share a source unit; and the ratio of two such factors that share a target unit. Each ratio query takes one record ordered by the names of the two records.

**Evidence** [item.py L1772–1797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1797) `get_uom_conv_factor`; [item.py L1804–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1804-L1839) `get_uom_conv_factor`; [accounts_controller.py L1490–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1490-L1492) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-481"></a>

### E-CTL-ACC-481 · Purchase invoices resolve expense accounts after item details

`defaulting` · trigger `called-by:AccountsController.set_missing_item_details; reached from set_price_list_and_item_details of the selling and buying controllers, which run when missing values are set (server validation and client requests)` · applies to Purchase Invoice · confidence high

After item details of a Purchase Invoice with an `items` collection have been filled, the system always runs the expense account assignment of the purchase invoice (`set_expense_account`), passing on the validation flag, whether or not any pricing rule was removed.

**Evidence** [accounts_controller.py L1510–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1510-L1511) `AccountsController.set_missing_item_details`

---

<a id="e-ctl-acc-482"></a>

### E-CTL-ACC-482 · Adding or refreshing free items from a product discount

`automation` · trigger `called-by:AccountsController.apply_pricing_rule_on_items` · applies to all transactions · confidence high

For a result that is not a price discount and carries `free_item_data`, the free rows are matched by item code and pricing rule. An existing free row with a matching pair is updated with the new data except its name and description. Each pair not found on the document is appended as a new row when the document is new, or when its Pricing Rule does not have `dont_enforce_free_item_qty` set; otherwise it is not added back.

**Conditions**

- `validate_applied_rule` is not set on the result.
- The result carries `free_item_data`.

**Settings**

- Pricing Rule.`dont_enforce_free_item_qty` stops a free row being added again on a saved document.

**Evidence** [accounts_controller.py L1543–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1543-L1544) `AccountsController.apply_pricing_rule_on_items`; [utils.py L914–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L914-L933) `apply_pricing_rule_for_free_items`; [accounts_controller.py L1513–1514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1513-L1514) `AccountsController.apply_pricing_rule_on_items`

---

<a id="e-ctl-acc-483"></a>

### E-CTL-ACC-483 · When a row counts as following a pricing rule

`calculation` · trigger `called-by:AccountsController.validate_applied_pricing_rules` · applies to all transactions · confidence high

The system computes the rate the pricing rule would give, using the row list rate, conversion factor (1 when zero or empty), unit, item, item group, brand and the document currency. The row follows the rule when the rule yields no rate at all (there is no list rate to work from) or when the row rate is not above the rule rate rounded to the row rate precision. A lower row rate therefore passes.

**Formula**

follows rule when rule rate is none, or `rate` ≤ round(rule rate, rate precision)

**Evidence** [accounts_controller.py L4503–4515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4503-L4515) `is_pricing_rule_given`; [pricing_rule.py L812–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L812-L828) `get_rate_by_pricing_rule`

---

<a id="e-ctl-acc-484"></a>

### E-CTL-ACC-484 · Fiscal year refusals while building a ledger row

`validation` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

With a posting date, the fiscal year list of the company (years restricted to it listed before unrestricted ones, then newest start date first, disabled years excluded) yields only the first year that contains the date, and a date inside no active year raises a fiscal year error. When neither the caller nor the document supplies a posting date, the lookup returns all active years, and more than one of them stops the posting. Overlapping years for one dated posting therefore do not raise here; the first in that order wins.

**Conditions**

- A ledger row is being built.

**Refused when**

- The posting is refused when more than one fiscal year is returned, telling the user to set the company in Fiscal Year.
- The posting is refused when the date is in no active fiscal year of the company.

**Evidence** [accounts_controller.py L1691–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1691-L1700) `AccountsController.get_gl_dict`; [utils.py L115–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L115-L144) `get_fiscal_years`; [utils.py L155–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L155-L167) `_get_fiscal_years`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-486"></a>

### E-CTL-ACC-486 · Against-voucher inherited from the document

`posting` · trigger `called-by:AccountsController.get_gl_dict, used by every document that builds general ledger rows` · applies to all transactions · confidence high

When the caller passes no `against_voucher_type` and the document has one, the document value is put on the row. The same is done independently for `against_voucher`.

**Evidence** [accounts_controller.py L1784–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1784-L1790) `AccountsController.get_gl_dict`

---

<a id="e-ctl-acc-487"></a>

### E-CTL-ACC-487 · Rounding, account and switch reading of advance rows

`calculation` · trigger `called-by:AccountsController._set_advances` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

The switch `only_include_allocated_payments` is read as an integer before it is negated, so empty or unreadable text means unallocated payments are searched. The running total adds each allocation after number conversion without the field precision, while the row keeps the computed minimum itself. `advance_amount` and `ref_exchange_rate` are number-converted, so a missing rate becomes 0. The advance `account` is taken from `paid_from` and then replaced by `paid_to` when present; journal entry candidates supply neither, so their rows get no account. The row type is the document type followed by the word Advance, appended to the `advances` table. None of this happens for a return, which gets no advance rows ([E-CTL-ACC-095](/kb/rules/e-ctl-acc-1/#e-ctl-acc-095)).

**Conditions**

- None of this happens for a return, which gets no advance rows ([E-CTL-ACC-095](/kb/rules/e-ctl-acc-1/#e-ctl-acc-095)).

**Evidence** [accounts_controller.py L1928–1953](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1928-L1953) `AccountsController._set_advances`; [accounts_controller.py L1938–1954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1938-L1954) `AccountsController._set_advances`; [accounts_controller.py L1924–1926](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1924-L1926) `AccountsController._set_advances`

---

<a id="e-ctl-acc-488"></a>

### E-CTL-ACC-488 · Party account lookup inside the advance search

`permission` · trigger `called-by:AccountsController.get_advance_entries` · applies to Sales Invoice, Purchase Invoice, POS Invoice · confidence high

The party account lookup, asked to include the advance account, returns a list with the receivable or payable account and, when one is configured for separate advance booking, the advance account. The lookup checks that the user may select or read the account. The search only takes the first element, so an advance account is added only when the list holds two.

**Evidence** [accounts_controller.py L1987–1995](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1987-L1995) `AccountsController.get_advance_entries`; [party.py L503–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L503-L567) `get_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`

---

<a id="e-ctl-acc-489"></a>

### E-CTL-ACC-489 · Exchange booking does nothing when called for an invoice

`automation` · trigger `called-by:make_gl_entries of Sales Invoice and Purchase Invoice` · applies to Sales Invoice, Purchase Invoice · confidence high

The exchange booking routine has work only for a Journal Entry and a Payment Entry. Called after posting a Sales Invoice or Purchase Invoice it derives dimension values and creates no journal. Exchange differences on invoice advances are booked through the reconciliation of the advance voucher.

**Evidence** [accounts_controller.py L2163–2175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2163-L2175) `AccountsController.make_exchange_gain_loss_journal`; [accounts_controller.py L2229–2229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2229-L2229) `AccountsController.make_exchange_gain_loss_journal`; [sales_invoice.py L1991–1991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1991-L1991) `SalesInvoice.make_gl_entries`; [purchase_invoice.py L1062–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1062-L1062) `PurchaseInvoice.make_gl_entries`

---

<a id="e-ctl-acc-492"></a>

### E-CTL-ACC-492 · Tax rate map for an added order row

`defaulting` · trigger `called-by:set_order_defaults through set_child_tax_template_and_map` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

The added row stores `item_tax_rate` as a serialized map from tax account to rate. The map starts with the account and rate of every parent tax row that was not created from an item tax template (`set_by_item_tax_template`). The selected template then adds or overrides an entry for each of its tax accounts that belongs to the parent company, storing the not-applicable marker N/A instead of a rate when the template line is marked `not_applicable`. Without a template the map holds only the parent rows.

**Evidence** [accounts_controller.py L4548–4553](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4548-L4553) `set_child_tax_template_and_map`; [get_item_details.py L1114–1129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1114-L1129) `_get_item_tax_map`; [get_item_details.py L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L50-L50) `<module>`

---

<a id="e-ctl-acc-493"></a>

### E-CTL-ACC-493 · Conversion factor of an added order row

`calculation` · trigger `called-by:set_order_defaults` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

The looked-up conversion factor is 1 when the unit is the item stock unit. Otherwise it is read from the unit conversion rows of the item and of its variant template that share the item stock unit, taking a row of an item without variants first. When neither has one, the general unit conversion table is consulted, and if that also gives nothing the factor is 1. A non-zero factor submitted with the row overrides the lookup.

**Evidence** [accounts_controller.py L4615–4616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4615-L4616) `set_order_defaults`; [get_item_details.py L1884–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1884-L1915) `get_conversion_factor`

---

<a id="e-ctl-acc-494"></a>

### E-CTL-ACC-494 · Price and stock figures of an added order row

`defaulting` · trigger `called-by:set_order_defaults` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

When the submitted row has no `rate` key, it is first priced from the price list ([E-CTL-ACC-218](/kb/rules/e-ctl-acc-2/#e-ctl-acc-218)). The row `price_list_rate` is then set to the submitted `price_list_rate` as a number, so a row sent with a rate but no list rate gets list rate zero. The row also receives projected, actual and reserved quantities summed from the Bin of its item and warehouse (zero without a warehouse) and, when the parent has a company, the total actual quantity of the item across that company warehouses. A Purchase Order Item or Supplier Quotation Item starts with `base_rate` and `base_amount` of 1, which later parent calculation replaces.

**Evidence** [accounts_controller.py L4617–4626](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4617-L4626) `set_order_defaults`; [get_item_details.py L1948–1971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1948-L1971) `_get_bin_details`; [get_item_details.py L1974–1984](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1974-L1984) `get_company_total_stock`

---

<a id="e-ctl-acc-495"></a>

### E-CTL-ACC-495 · Restore quotation ordered quantity for removed sales rows

`calculation` · trigger `called-by:validate_and_delete_children` · applies to Sales Order, Quotation · confidence high

For each removed Sales Order row that came from a quotation item, the quotation item `ordered_qty` is rewritten as the sum of `stock_qty` over submitted Sales Order Item rows that reference it, zero when there are none. Each affected Quotation then has its status recalculated and saved.

**Formula**

ordered_qty = sum of stock_qty of submitted Sales Order Item rows with this quotation_item

**Evidence** [accounts_controller.py L4903–4904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4903-L4904) `validate_and_delete_children`; [sales_order.py L567–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L567-L592) `SalesOrder.update_ordered_qty_in_quotation_for_removed_items`

---

<a id="e-ctl-acc-496"></a>

### E-CTL-ACC-496 · Restore sales order ordered quantity for removed purchase rows

`calculation` · trigger `called-by:validate_and_delete_children` · applies to Purchase Order, Sales Order · confidence high

When Update Items removes Purchase Order rows, the `ordered_qty` of the Sales Order Item and Packed Item rows linked to any row of that order, including the removed ones, is recalculated from submitted Purchase Order Item rows. Nothing is recalculated when no row was removed. With purchase stock quantity editing off, the sum of `stock_qty` is used without extra rounding. With it on, the sum is `qty` times `conversion_factor`; for Sales Order Items it is rounded at the target precision only when sales stock quantity editing is also on, and for Packed Items it is always rounded.

**Settings**

- Stock Settings `allow_to_edit_stock_uom_qty_for_purchase` selects the summed source; `allow_to_edit_stock_uom_qty_for_sales` selects rounding for Sales Order Items.

**Evidence** [accounts_controller.py L4901–4902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4901-L4902) `validate_and_delete_children`; [purchase_order.py L818–825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L818-L825) `PurchaseOrder.update_ordered_qty_in_so_for_removed_items`; [purchase_order.py L641–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L641-L666) `PurchaseOrder.get_sales_order_status_updater`; [buying_controller.py L2281–2287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2281-L2287) `get_stock_qty_status_args`; [status_updater.py L687–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L687-L720) `StatusUpdater._update_children`

**Tests cited** `TestPurchaseOrder.test_removing_rows_ordered_for_a_sales_order_row_clears_its_ordered_qty`

---

<a id="e-ctl-acc-497"></a>

### E-CTL-ACC-497 · Source document refresh after Update Items deletion step

`state` · trigger `called-by:validate_and_delete_children, on every Update Items call for these orders, with or without removed rows` · applies to Sales Order, Purchase Order · confidence high

After the deletion step, a parent other than a Quotation or Supplier Quotation refreshes its source documents, and only then are bins refreshed for removed rows. A Purchase Order runs the status updater, which updates source row quantities and validates them, then recalculates the status of each linked Supplier Quotation; a subcontracted order counts finished good quantity for rows that have one. A Sales Order, called without the quotation quantity flag, only recalculates the status of each linked Quotation and sets its opportunity to Quotation.

**Refused when**

- A linked Supplier Quotation of a purchase order is cancelled.
- A linked Quotation of a sales order is cancelled.
- The status updater may refuse an update that breaks a source quantity limit.

**Evidence** [accounts_controller.py L4908–4911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4908-L4911) `validate_and_delete_children`; [purchase_order.py L533–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L533-L550) `PurchaseOrder.update_prevdoc_status`; [sales_order.py L552–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L552-L565) `SalesOrder.update_prevdoc_status`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`

---

<a id="e-ctl-acc-499"></a>

### E-CTL-ACC-499 · No document status gate on item edit

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence medium

The Update Items server call does not test the parent's `docstatus`. Only the status lists of [E-CTL-ACC-234](/kb/rules/e-ctl-acc-2/#e-ctl-acc-234) and [E-CTL-ACC-235](/kb/rules/e-ctl-acc-2/#e-ctl-acc-235), permissions, workflow and the row checks limit it; restricting the action to submitted documents is done by the form buttons ([E-CTL-ACC-503](/kb/rules/e-ctl-acc-4/#e-ctl-acc-503)). The same call saves the parent with the check on changes after submission bypassed.

**Open questions**

- Whether the framework itself rejects the child or parent writes for a cancelled or draft parent was not traced.

**Evidence** [accounts_controller.py L5199–5211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5199-L5211) `update_child_qty_rate`; [accounts_controller.py L5376–5382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5376-L5382) `update_child_qty_rate`

---

<a id="e-ctl-acc-500"></a>

### E-CTL-ACC-500 · Which row fields an edit writes

`state` · trigger `api:erpnext.controllers.accounts_controller.update_child_qty_rate` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

On a processed existing row the incoming quantity, rate, description, unit and factor are applied, plus the finished good quantity and dates or bill of materials where [E-CTL-ACC-248](/kb/rules/e-ctl-acc-3/#e-ctl-acc-248) and [E-CTL-ACC-254](/kb/rules/e-ctl-acc-3/#e-ctl-acc-254) allow. The payload is treated as complete for quantity, rate and description: an omitted quantity or rate is read as zero and an omitted description is written as empty. Other incoming values such as `item_code` or `warehouse` are not applied to an existing row by these lines.

**Porting notes**

- A caller must resend current values it does not intend to change.

**Evidence** [accounts_controller.py L5251–5253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5251-L5253) `update_child_qty_rate`; [accounts_controller.py L5307–5317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5307-L5317) `update_child_qty_rate`; [accounts_controller.py L5334–5343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5334-L5343) `update_child_qty_rate`; [accounts_controller.py L5237–5239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5237-L5239) `update_child_qty_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-ctl-acc-501"></a>

### E-CTL-ACC-501 · India GST checks after item edit

`validation` · trigger `before_update_after_submit (India compliance)` · applies to Sales Order, Purchase Order · India-specific · confidence medium

In India, saving or inserting an order item with the change check bypassed, as Update Items does, sets a request flag. When the order is then saved after submission and GST validation is not ignored for it, the flag makes the app re-run GST item treatment, item validation, HSN code validation (sales documents only), GST account checks, item-wise tax detail checks, taxable value and item GST detail updates and item tax template validation. Without the flag only address-dependent fields are synchronised.

**Conditions**

- The India compliance app is installed.
- GST validations are not ignored for the document.

**Edge cases**

- An edit that only deletes rows saves no child, so it does not set the flag through this hook.

**Evidence** [transaction.py L2104–2105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2104-L2105) `on_change_item`; [transaction.py L2108–2126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2126) `before_update_after_submit`; [hooks.py L283–291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L283-L291) `<module>`; [hooks.py L239–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L239-L248) `<module>`; [accounts_controller.py L5364–5370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5364-L5370) `update_child_qty_rate`

---

<a id="e-ctl-acc-502"></a>

### E-CTL-ACC-502 · Update Items dialog behaviour

`defaulting` · trigger `client` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

The dialog lists the current rows; the item of an existing row and its warehouse are read-only, and only new rows may choose a warehouse, limited to enabled non-group warehouses of the company. The item search is limited to sales items for selling documents (non-stock ones for a subcontracted Sales Order) and purchase items for buying documents (for a subcontracted Purchase Order, subcontracted items in the old flow and non-stock purchase items otherwise). Choosing an item fills empty quantity, unit, factor, rate and description from item details, and changing the unit fetches its conversion factor. Before sending, rows without an item code are removed; on a non-subcontracted, unpicked Sales Order with reserved stock the user must confirm that reservations will be released.

**Conditions**

- The user opens Update Items on a form.

**Edge cases**

- These filters and the confirmation have no identical server check.

**Evidence** [utils.js L840–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L840-L866) `erpnext.utils.update_child_items`; [utils.js L871–897](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L871-L897) `erpnext.utils.update_child_items`; [utils.js L922–940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L922-L940) `erpnext.utils.update_child_items`; [utils.js L999–1016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L999-L1016) `erpnext.utils.update_child_items`; [utils.js L1072–1095](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1072-L1095) `erpnext.utils.update_child_items`; [utils.js L1090–1094](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L1090-L1094) `erpnext.utils.update_child_items`; [accounts_controller.py L4938–4940](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4938-L4940) `update_child_qty_rate`

---

<a id="e-ctl-acc-503"></a>

### E-CTL-ACC-503 · When the Update Items button is offered

`permission` · trigger `client` · applies to Sales Order, Purchase Order, Quotation, Supplier Quotation · confidence high

Forms offer Update Items only on submitted documents. A non-subcontracted Sales Order needs write permission, a status other than Closed, and delivered and billed percentages below 100; a subcontracted one gets it through the onload flag `can_update_items`, with status not Closed or Completed and the same percentages. A Purchase Order needs status not Closed or Delivered, received and billed percentages below 100, and that flag when onload data exists. A Quotation needs status not Lost or Ordered, permission to create a Sales Order, and an unexpired `valid_till` unless expired-quotation orders are allowed. A Supplier Quotation needs status not Stopped, Ordered or Expired.

**Conditions**

- The document is submitted.

**Settings**

- The default `allow_sales_order_creation_for_expired_quotation` also shows the button on an expired quotation, although the server still refuses the edit.

**Evidence** [sales_order.js L90–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L90-L106) `<module>`; [sales_order.js L989–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.js#L989-L1003) `<module>`; [purchase_order.js L310–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L310-L331) `<module>`; [quotation.js L127–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.js#L127-L142) `<module>`; [supplier_quotation.js L37–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L37-L52) `<module>`; [accounts_controller.py L4959–4986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4959-L4986) `update_child_qty_rate.validate_parent_status`

---

<a id="e-ctl-acc-504"></a>

### E-CTL-ACC-504 · Prompt for company details at print preview

`automation` · trigger `client` · applies to Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, POS Invoice, Quotation, Request for Quotation · confidence high

Opening a print preview of one of these documents asks the server for missing company details when the selected print format is one of the listed type-and-style formats or the letterhead is a Company Letterhead variant, and only once per document per browser session. A non-false answer opens a dialog that requires only the values that are missing (logo and website stay optional). Saving calls the update and reloads the page; Skip records the company in the user's `skipped_print_details` so optional details are not asked again.

**Evidence** [print.js L1–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L1-L15) `<module>`; [print.js L23–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L23-L31) `check_company_details`; [print.js L71–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L71-L100) `build_dialog_fields`; [print.js L138–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/print.js#L138-L153) `skip_company_details`; [accounts_controller.py L5621–5632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5621-L5632) `get_missing_company_details`

---

<a id="e-ctl-acc-505"></a>

### E-CTL-ACC-505 · Zero-rate Actual details skip reconciliation

`calculation` · trigger `called-by:calculate_taxes_and_totals.calculate_taxes` · applies to transactions with Actual tax rows · confidence medium

The item tax map lists every tax row of the document that was not added by a template, with that row's `rate`; entries from the item's tax template replace these values for the same account ([E-CTL-ACC-416](/kb/rules/e-ctl-acc-4/#e-ctl-acc-416)). Item-wise reconciliation ([E-CTL-ACC-312](/kb/rules/e-ctl-acc-3/#e-ctl-acc-312)) skips, one item detail at a time and not per tax row, every detail of an Actual row whose recorded rate equals 0. When all details of the row have rate 0, which is the case when the row's `rate` is empty or zero and no template gives the account another rate, nothing is pushed to any detail and no mismatch is raised. When some items carry a non-zero rate for the account, only those details are summed and compared with the full `base_tax_amount_after_discount_amount` of the row (negated for Deduct), so the difference is added to the last counted detail if it is within tolerance and is otherwise reported as a mismatch.

**Conditions**

- The tax row has charge type Actual.
- The skip applies to each item detail whose recorded rate is 0.

**Edge cases**

- An Actual row whose account is missing from the map keeps the row's own rate value, and an empty value is not equal to zero, so it is reconciled.

**Open questions**

- The value an empty Actual rate takes when the map is built depends on how the row was loaded or validated on an earlier pass.

**Evidence** [taxes_and_totals.py L525–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L525-L532) `calculate_taxes_and_totals._get_tax_rate`; [get_item_details.py L1117–1118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1117-L1118) `_get_item_tax_map`; [taxes_and_totals.py L692–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L692-L698) `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`; [taxes_and_totals.py L861–866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L861-L866) `calculate_taxes_and_totals.set_item_wise_tax`; [data.py L1148–1149](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1149) `flt`; [taxes_and_totals.py L699–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L699-L721) `calculate_taxes_and_totals.adjust_rounding_in_item_wise_tax_details`

**Audit** round 3 (after the re-read): incomplete, then corrected

---
