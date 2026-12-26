---
title: "E-ACC-PRICE-TAX: rules 241 to 360"
description: "Rule catalogue for Pricing rules, promotions, tax rules, tax templates and tax withholding, part 3 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 5 for [Pricing rules, promotions, tax rules, tax templates and tax withholding](/kb/accounting/e-acc-price-tax/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-price-tax-241"></a>

### E-ACC-PRICE-TAX-241 · Slab overrides

`defaulting` · trigger `on_update of Promotional Scheme, through update_pricing_rules` · applies to Promotional Scheme · confidence high

Scheme header values have been assigned. Copy slab quantity and amount limits, priority, warehouse, suggestion threshold and description, translating amount limits to `min_amt` and `max_amt`. Price rows supply mode, basis, successive discount flag, rate, discounts, validation, stacking and price list. Product rows supply gift, quantity, unit, rate, same-item choice, recursion settings, stacking and rounding. Set both scheme links, prefer a truthy slab disable flag over scheme disable and classify by source table. The slab values are written even when empty, and `apply_multiple_pricing_rules` from the slab replaces the value copied from the scheme header.

**Conditions**

- Scheme header values have been assigned.

**Steps**

1. Copy slab quantity and amount limits, priority, warehouse, suggestion threshold and description, translating amount limits to `min_amt` and `max_amt`.
2. Price rows supply mode, basis, successive discount flag, rate, discounts, validation, stacking and price list.
3. Product rows supply gift, quantity, unit, rate, same-item choice, recursion settings, stacking and rounding.
4. Set both scheme links, prefer a truthy slab disable flag over scheme disable and classify by source table.

**Evidence** [promotional_scheme.py L39–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L39-L73) `<module>`; [promotional_scheme.py L480–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L480-L493) `set_args`

**Tests cited** `TestPromotionalScheme.test_min_max_amount_configuration`, `TestPromotionalScheme.test_pricing_rule_for_product_discount_slabs`

---

<a id="e-acc-price-tax-242"></a>

### E-ACC-PRICE-TAX-242 · Rebuild scheme scope rows

`state` · trigger `on_update of Promotional Scheme, through update_pricing_rules` · applies to Promotional Scheme · confidence high

For each item, group and brand table, replacement requires a nonempty scheme table. Clear populated target tables before copying rows using the normalized application field and unit. An empty source table does not explicitly clear an existing target here.

**Conditions**

- For each item, group and brand table, replacement requires a nonempty scheme table.

**Evidence** [promotional_scheme.py L494–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/promotional_scheme/promotional_scheme.py#L494-L502) `set_args`

**Tests cited** `TestPromotionalScheme.test_promotional_scheme`

---

<a id="e-acc-price-tax-243"></a>

### E-ACC-PRICE-TAX-243 · Pricing validation order

`state` · trigger `validate` · applies to Pricing Rule · confidence high

The pricing rule validator checks mandatory data, duplicates, direction, amount bounds, quantity bounds and recursion in that order. It then clears inactive fields before checking rate, item discount limits, currency, dates, expression and mixed recursion. Finally it clears the margin value to zero if there is no margin type. A populated type preserves the margin value at this step.

**Conditions**

- Clear the margin value only when no margin type remains.

**Steps**

1. The pricing rule validator checks mandatory data, duplicates, direction, amount bounds, quantity bounds and recursion in that order.
2. It then clears inactive fields before checking rate, item discount limits, currency, dates, expression and mixed recursion.
3. Finally it clears the margin value to zero if there is no margin type.
4. A populated type preserves the margin value at this step.

**Evidence** [pricing_rule.py L181–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L181-L197) `PricingRule.validate`

---

<a id="e-acc-price-tax-244"></a>

### E-ACC-PRICE-TAX-244 · Priority presence

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

The priority flag or value is set. Require a truthy priority when explicitly enabled. Conversely a supplied priority automatically turns its flag on. Leave both unset if absent.

**Conditions**

- The priority flag or value is set.

**Steps**

1. Require a truthy priority when explicitly enabled.
2. Conversely a supplied priority automatically turns its flag on.
3. Leave both unset if absent.

**Refused when**

- If enabled without a value, block saving and request priority.

**Evidence** [pricing_rule.py L228–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L228-L233) `PricingRule.validate_mandatory`

---

<a id="e-acc-price-tax-245"></a>

### E-ACC-PRICE-TAX-245 · Pricing scope rows

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Scope is Item Code, Item Group or Brand. Require at least one row in the corresponding items, item groups or brands table. Transaction scope bypasses this requirement. An empty required table causes a mandatory failure naming the missing scope.

**Conditions**

- Scope is Item Code, Item Group or Brand.

**Refused when**

- An empty required table causes a mandatory failure naming the missing scope.

**Evidence** [pricing_rule.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L66-L66) `<module>`; [pricing_rule.py L235–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L235-L237) `PricingRule.validate_mandatory`

---

<a id="e-acc-price-tax-246"></a>

### E-ACC-PRICE-TAX-246 · Party dimension value

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

The normalized applicability selector is nonempty. Require a truthy value in the corresponding field. A blank selector has no associated requirement. If absent, refuse the rule and name the required field.

**Conditions**

- The normalized applicability selector is nonempty.

**Refused when**

- If absent, refuse the rule and name the required field.

**Evidence** [pricing_rule.py L239–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L239-L241) `PricingRule.validate_mandatory`

---

<a id="e-acc-price-tax-247"></a>

### E-ACC-PRICE-TAX-247 · Alternate target required

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Another scope is selected and maps to a recognized alternate field. Require the other item code, group or brand indicated by the selector. An unrecognized field skips this test. A missing recognized target prevents saving and identifies the alternate dimension.

**Conditions**

- Another scope is selected and maps to a recognized alternate field.

**Refused when**

- A missing recognized target prevents saving and identifies the alternate dimension.

**Evidence** [pricing_rule.py L68–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L68-L68) `<module>`; [pricing_rule.py L243–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L243-L250) `PricingRule.validate_mandatory`

---

<a id="e-acc-price-tax-248"></a>

### E-ACC-PRICE-TAX-248 · Price mode required

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

The benefit type is Price. A price benefit must specify rate or discount mode. This test does not apply to product benefits. An empty mode causes a mandatory failure asking for a rate or discount selection.

**Conditions**

- The benefit type is Price.

**Refused when**

- An empty mode causes a mandatory failure asking for a rate or discount selection.

**Evidence** [pricing_rule.py L252–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L252-L253) `PricingRule.validate_mandatory`

---

<a id="e-acc-price-tax-249"></a>

### E-ACC-PRICE-TAX-249 · Successive discount priority

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

The `apply_discount_on_rate` switch is enabled. Require a supplied priority and specifically reject an integer conversion equal to one. No broader numeric lower-bound test runs here.

**Conditions**

- The `apply_discount_on_rate` switch is enabled.

**Refused when**

- Missing priority blocks the successive discount and prompts for priority.
- A priority converting to one fails with a request for a higher value.

**Evidence** [pricing_rule.py L255–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L255-L269) `PricingRule.validate_mandatory`

**Tests cited** `TestPricingRule.test_multiple_pricing_rules_with_apply_discount_on_discounted_rate`

---

<a id="e-acc-price-tax-250"></a>

### E-ACC-PRICE-TAX-250 · Duplicate pricing targets

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Scope is nontransactional and maps to a child table. Collect nonempty values of the normalized scope column and compare count with distinct count, ignoring units. Check template conflicts next only for item codes. A repeated value blocks saving and identifies the duplicate scope type.

**Conditions**

- Scope is nontransactional and maps to a child table.

**Refused when**

- A repeated value blocks saving and identifies the duplicate scope type.

**Evidence** [pricing_rule.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L66-L66) `<module>`; [pricing_rule.py L199–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L199-L211) `PricingRule.validate_duplicate_apply_on`

---

<a id="e-acc-price-tax-251"></a>

### E-ACC-PRICE-TAX-251 · Template and variant exclusion

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Item codes are checked together. Find items whose own name and template name are both in the selected list. With no such pair the rule can continue. The first matching variant and its template are named and their joint selection refused.

**Conditions**

- Item codes are checked together.

**Refused when**

- The first matching variant and its template are named and their joint selection refused.

**Evidence** [pricing_rule.py L213–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L213-L226) `PricingRule.validate_template_with_variant`

**Tests cited** `TestPricingRule.test_pricing_rule_with_template_and_its_variant`

---

<a id="e-acc-price-tax-252"></a>

### E-ACC-PRICE-TAX-252 · Pricing direction

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

A pricing rule is validated. Require buying, selling or both. Neither direction can be inferred here from the linked parties.

**Conditions**

- A pricing rule is validated.

**Refused when**

- When both switches are off the user must enable a direction.

**Evidence** [pricing_rule.py L271–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L271-L274) `PricingRule.validate_applicable_for_selling_or_buying`

---

<a id="e-acc-price-tax-253"></a>

### E-ACC-PRICE-TAX-253 · Party and direction agreement

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

A sales-side or purchase-side applicability dimension is selected. Customer, Customer Group, Territory, Sales Partner and Campaign require selling. Supplier and Supplier Group require buying. Unrestricted applicability needs no further direction check.

**Conditions**

- A sales-side or purchase-side applicability dimension is selected.

**Steps**

1. Customer, Customer Group, Territory, Sales Partner and Campaign require selling.
2. Supplier and Supplier Group require buying.
3. Unrestricted applicability needs no further direction check.

**Refused when**

- Without selling, a sales dimension fails with a request to enable selling.
- Without buying, a supplier dimension fails with a request to enable buying.

**Evidence** [pricing_rule.py L275–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L275-L289) `PricingRule.validate_applicable_for_selling_or_buying`

---

<a id="e-acc-price-tax-254"></a>

### E-ACC-PRICE-TAX-254 · Quantity interval

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Both quantity bounds are truthy. Compare the floating quantity bounds inclusively. A missing or zero endpoint skips ordering. Reject a minimum quantity above the maximum and explain the reversed bounds.

**Conditions**

- Both quantity bounds are truthy.

**Refused when**

- Reject a minimum quantity above the maximum and explain the reversed bounds.

**Evidence** [pricing_rule.py L291–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L291-L293) `PricingRule.validate_min_max_qty`

---

<a id="e-acc-price-tax-255"></a>

### E-ACC-PRICE-TAX-255 · Amount interval

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Both amount bounds are truthy. Compare floating amount bounds. Equality passes and a zero or missing bound bypasses ordering. Reject a minimum amount above the maximum and explain the reversed bounds.

**Conditions**

- Both amount bounds are truthy.

**Refused when**

- Reject a minimum amount above the maximum and explain the reversed bounds.

**Evidence** [pricing_rule.py L295–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L295-L297) `PricingRule.validate_min_max_amt`

---

<a id="e-acc-price-tax-256"></a>

### E-ACC-PRICE-TAX-256 · Gift recursion divisor

`defaulting` · trigger `validate` · applies to Pricing Rule · confidence high

A Product rule already has a free item or same-item flag and its numeric interval is nonpositive. Replace `recurse_for` with one even if recursion is off. Without a gift selection at this point no correction occurs.

**Conditions**

- A Product rule already has a free item or same-item flag and its numeric interval is nonpositive.

**Edge cases**

- This default runs before `same_item` is switched on automatically for a product rule with no free item, so on that first save `recurse_for` is not defaulted to one; a later save applies it.

**Evidence** [pricing_rule.py L299–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L299-L304) `PricingRule.validate_recursion`; [pricing_rule.py L187–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L187-L189) `PricingRule.validate`; [pricing_rule.py L362–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L362-L362) `PricingRule.validate_rate_or_discount`

**Tests cited** `TestPricingRule.test_pricing_rule_for_product_free_item_rounded_qty_and_recursion`

---

<a id="e-acc-price-tax-257"></a>

### E-ACC-PRICE-TAX-257 · Transaction recursion exclusion

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

A Product rule is recursive. Require a scope other than Transaction for recurring gifts. Price rules skip the product recursion check. Reject recursive transaction scope and explain the incompatible options.

**Conditions**

- A Product rule is recursive.

**Refused when**

- Reject recursive transaction scope and explain the incompatible options.

**Evidence** [pricing_rule.py L299–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L299-L301) `PricingRule.validate_recursion`; [pricing_rule.py L305–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L305-L313) `PricingRule.validate_recursion`

**Tests cited** `TestPricingRule.test_recursive_product_rule_on_transaction_is_not_allowed`

---

<a id="e-acc-price-tax-258"></a>

### E-ACC-PRICE-TAX-258 · Gift recursion offset

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

For a recursive product benefit outside transaction scope, the offset (`apply_recursion_over`) must be no greater than the minimum quantity and no less than zero. The upper limit is checked first. Both endpoints pass.

**Conditions**

- A recursive product rule has nontransaction scope.

**Refused when**

- An offset above minimum quantity fails with a request to increase the minimum.
- A negative offset fails with a request for a nonnegative quantity.

**Evidence** [pricing_rule.py L299–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L299-L301) `PricingRule.validate_recursion`; [pricing_rule.py L305–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L305-L306) `PricingRule.validate_recursion`; [pricing_rule.py L314–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L314-L317) `PricingRule.validate_recursion`

**Tests cited** `TestPricingRule.test_free_qty_with_apply_recursion_over`

---

<a id="e-acc-price-tax-259"></a>

### E-ACC-PRICE-TAX-259 · Discard inactive choices

`state` · trigger `validate` · applies to Pricing Rule · confidence high

The application, party and rate selectors have been validated. For each selector, normalize its value and each nonblank metadata option. Set inactive targets to null using scope table mapping with original option fallback for application and normalized field names for other selectors. Retain the selected targets. Concretely, only the table matching `apply_on` survives among `items`, `item_groups` and `brands` (all three are cleared for Transaction). Only the field matching `applicable_for` survives among customer, customer group, territory, sales partner, campaign, supplier and supplier group (all are cleared when it is blank). Only the field matching `rate_or_discount` survives among `rate`, `discount_percentage` and `discount_amount` (all three are cleared when it is blank).

**Conditions**

- The application, party and rate selectors have been validated.

**Steps**

1. For each selector, normalize its value and each nonblank metadata option.
2. Set inactive targets to null using scope table mapping with original option fallback for application and normalized field names for other selectors.
3. Retain the selected targets.

**Evidence** [pricing_rule.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L66-L66) `<module>`; [pricing_rule.py L319–337](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L319-L337) `PricingRule.cleanup_fields_value`; [pricing_rule.py L85–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L85-L99) `<module>`; [pricing_rule.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L163-L163) `<module>`; [pricing_rule.py L112–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L112-L113) `<module>`

---

<a id="e-acc-price-tax-260"></a>

### E-ACC-PRICE-TAX-260 · Clean alternate fields

`state` · trigger `validate` · applies to Pricing Rule · confidence high

Mixed conditions and same-item together trigger the flag reset. Alternate selection governs link cleanup. Unset same-item when mixing. Clear all alternate links except the one selected by the normalized alternate scope. With no selection clear all three.

**Conditions**

- Mixed conditions and same-item together trigger the flag reset. Alternate selection governs link cleanup.

**Steps**

1. Unset same-item when mixing.
2. Clear all alternate links except the one selected by the normalized alternate scope.
3. With no selection clear all three.

**Evidence** [pricing_rule.py L68–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L68-L68) `<module>`; [pricing_rule.py L339–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L339-L351) `PricingRule.cleanup_fields_value`

---

<a id="e-acc-price-tax-261"></a>

### E-ACC-PRICE-TAX-261 · Direct price sign

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

On save, the pricing rule's `rate`, converted to a number, must not be below zero. Only `rate` is tested in this check: `discount_percentage` and `discount_amount` are not tested for negativity here. Zero and positive rates pass.

**Conditions**

- A pricing rule is being validated.

**Refused when**

- A negative `rate` blocks saving, stating that the rate cannot be negative.

**Evidence** [pricing_rule.py L353–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L353-L356) `PricingRule.validate_rate_or_discount`; [pricing_rule.py L112–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L112-L113) `<module>`

---

<a id="e-acc-price-tax-262"></a>

### E-ACC-PRICE-TAX-262 · Implicit gift identity

`defaulting` · trigger `validate` · applies to Pricing Rule · confidence high

When a product benefit has no explicit gift item, the pricing rule defaults to the same item unless quantities are mixed. A mixed basket requires an explicit item. An existing gift selection bypasses the default.

**Conditions**

- Product benefit lacks an explicit free item.

**Steps**

1. When a product benefit has no explicit gift item, the pricing rule defaults to the same item unless quantities are mixed.
2. A mixed basket requires an explicit item.
3. An existing gift selection bypasses the default.

**Refused when**

- Mixed quantities without a gift code fail with a request to choose the gift.

**Evidence** [pricing_rule.py L358–362](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L358-L362) `PricingRule.validate_rate_or_discount`

**Tests cited** `TestPricingRule.test_pricing_rule_for_product_discount_on_same_item`

---

<a id="e-acc-price-tax-263"></a>

### E-ACC-PRICE-TAX-263 · Item discount maximum

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Percentage mode has item rows and the cached item limit is truthy. Compare the numeric percentage with each item’s maximum. Equal percentages pass and zero limits are ignored. A higher percentage fails with the item and allowed maximum.

**Conditions**

- Percentage mode has item rows and the cached item limit is truthy.

**Refused when**

- A higher percentage fails with the item and allowed maximum.

**Evidence** [pricing_rule.py L364–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L364-L369) `PricingRule.validate_max_discount`

---

<a id="e-acc-price-tax-264"></a>

### E-ACC-PRICE-TAX-264 · List currency consistency

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Currency and price list are both set. Require the rule currency to match the stored list currency. Skip when either is absent. A mismatch prevents saving and supplies the required currency.

**Conditions**

- Currency and price list are both set.

**Refused when**

- A mismatch prevents saving and supplies the required currency.

**Evidence** [pricing_rule.py L371–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L371-L375) `PricingRule.validate_price_list_with_currency`

---

<a id="e-acc-price-tax-265"></a>

### E-ACC-PRICE-TAX-265 · Pricing validity dates

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Cumulative pricing requires both validity dates. Other pricing rules permit a missing start or end date. Whenever both dates exist, the rule accepts equal dates and rejects an end before the start.

**Conditions**

- Cumulative rules require both endpoints. Ordering applies whenever both exist.

**Refused when**

- An incomplete cumulative window fails with a request for both dates.
- A reversed interval fails with the date ordering requirement.

**Evidence** [pricing_rule.py L377–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L377-L381) `PricingRule.validate_dates`; [document.py L2272–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2272-L2297) `Document.validate_from_to_dates`

**Tests cited** `TestPricingRule.test_cumulative_pricing_rule`

---

<a id="e-acc-price-tax-266"></a>

### E-ACC-PRICE-TAX-266 · Assignment-like condition

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

A nonempty expression contains an equals sign. Reject a prefix consisting of one or more word characters, periods or colons followed by optional whitespace, one equals sign, optional whitespace and one or more word characters, periods, at signs or quotes. This prefix test does not catch leading whitespace or double equality.

**Conditions**

- A nonempty expression contains an equals sign.

**Refused when**

- A matching prefix is refused as an invalid expression.

**Evidence** [pricing_rule.py L383–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L383-L389) `PricingRule.validate_condition`

---

<a id="e-acc-price-tax-267"></a>

### E-ACC-PRICE-TAX-267 · No mixed recursion

`validation` · trigger `validate` · applies to Pricing Rule · confidence high

Both mixed and recursive flags are enabled. Refuse the combination independently of the benefit type. Either option alone passes this test. When both are set explain that recursion cannot use combined quantities.

**Conditions**

- Both mixed and recursive flags are enabled.

**Refused when**

- When both are set explain that recursion cannot use combined quantities.

**Evidence** [pricing_rule.py L391–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L391-L393) `PricingRule.validate_mixed_with_recursion`

**Tests cited** `TestPricingRule.test_validation_on_mixed_condition_with_recursion`

---

<a id="e-acc-price-tax-268"></a>

### E-ACC-PRICE-TAX-268 · Pricing transaction access

`permission` · trigger `called-by:apply_pricing_rule, remove_pricing_rule_for_item, remove_pricing_rules, get_item_details, get_batch_based_item_price, apply_price_list, get_blanket_order_details and the server-side item detail refresh of a transaction` · applies to Pricing Rule · confidence high

A client supplies a pricing context. Allow Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, BOM, Request for Quotation and Opportunity. Check document permission for a string name that exists and type permission otherwise.

**Conditions**

- A client supplies a pricing context.

**Refused when**

- Reject an unlisted type with an invalid-type permission error.
- A failed transaction permission check denies access.

**Evidence** [pricing_rule.py L16–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L16-L36) `<module>`; [pricing_rule.py L921–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L921-L933) `validate_pricing_context`; [get_item_details.py L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L95-L95) `<module>`; [get_item_details.py L1591–1591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1591-L1591) `<module>`; [get_item_details.py L1999–1999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1999-L1999) `<module>`; [get_item_details.py L2213–2213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2213-L2213) `<module>`; [transaction_base.py L480–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L480-L481) `<module>`; [pricing_rule.py L856–856](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L856-L856) `remove_pricing_rule_for_item`; [pricing_rule.py L907–907](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L907-L907) `remove_pricing_rules`; [pricing_rule.py L425–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L425-L425) `apply_pricing_rule`

**Tests cited** `TestPricingRule.test_remove_pricing_rule_checks_transaction_permission`

---

<a id="e-acc-price-tax-269"></a>

### E-ACC-PRICE-TAX-269 · Pricing party checks

`permission` · trigger `called-by:validate_pricing_context; blanket order validation and price list application use the party check alone` · applies to Pricing Rule · confidence high

The transaction permission check passed. Each party check requires a supplied existing record. Clear the caller’s transaction direction, then verify customer and supplier before checking price lists. Require select permission on each existing named party. Absent or unknown parties skip this check. Deny the request for a named existing party without select access.

**Conditions**

- The transaction permission check passed. Each party check requires a supplied existing record.

**Steps**

1. Clear the caller’s transaction direction, then verify customer and supplier before checking price lists.
2. Require select permission on each existing named party.
3. Absent or unknown parties skip this check.

**Refused when**

- Deny the request for a named existing party without select access.

**Evidence** [pricing_rule.py L935–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L935-L937) `validate_pricing_context`; [pricing_rule.py L940–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L940-L944) `validate_pricing_parties`; [blanket_order.py L90–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L90-L90) `<module>`; [blanket_order_pricing.py L198–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L198-L198) `<module>`

---

<a id="e-acc-price-tax-270"></a>

### E-ACC-PRICE-TAX-270 · Price list side authorization

`permission` · trigger `called-by:validate_pricing_context` · applies to Pricing Rule · confidence high

The transaction is not BOM and a nonblank list is supplied. Prefer selling when metadata has a selling list field, otherwise buying when it has a buying list field. Check every distinct list from generic, selling and buying fields. BOM skips these checks. If no side is available or the list fails side compatibility, deny use of the named list for the transaction type.

**Conditions**

- The transaction is not BOM and a nonblank list is supplied.

**Steps**

1. Prefer selling when metadata has a selling list field, otherwise buying when it has a buying list field.
2. Check every distinct list from generic, selling and buying fields.
3. BOM skips these checks.

**Refused when**

- If no side is available or the list fails side compatibility, deny use of the named list for the transaction type.

**Evidence** [pricing_rule.py L947–963](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L947-L963) `validate_pricing_price_lists`

---

<a id="e-acc-price-tax-271"></a>

### E-ACC-PRICE-TAX-271 · List side exceptions

`permission` · trigger `called-by:validate_pricing_price_lists` · applies to Pricing Rule · confidence high

A list and a metadata-derived side are available. Accept a list flagged for that side or allowed by the return exception. Otherwise require an internal customer for selling or internal supplier for buying. No matching party means failure.

**Conditions**

- A list and a metadata-derived side are available.

**Steps**

1. Accept a list flagged for that side or allowed by the return exception.
2. Otherwise require an internal customer for selling or internal supplier for buying.
3. No matching party means failure.

**Evidence** [pricing_rule.py L966–979](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L966-L979) `fits_price_list_side`

---

<a id="e-acc-price-tax-272"></a>

### E-ACC-PRICE-TAX-272 · Return list exception

`permission` · trigger `called-by:fits_price_list_side` · applies to Pricing Rule · confidence high

The return flag is true, the reference is a string and the type supports `return_against`. Find a submitted original of this type by name. Require the same side-specific list and party plus permission on that original. Missing data or a failed comparison returns false.

**Conditions**

- The return flag is true, the reference is a string and the type supports `return_against`.

**Steps**

1. Find a submitted original of this type by name.
2. Require the same side-specific list and party plus permission on that original.
3. Missing data or a failed comparison returns false.

**Evidence** [pricing_rule.py L982–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L982-L1003) `is_return_against_price_list`

**Tests cited** `TestPricingRule.test_ignore_pricing_rule_for_credit_note`, `TestPricingRule.test_ignore_pricing_rule_for_debit_note`

---

<a id="e-acc-price-tax-273"></a>

### E-ACC-PRICE-TAX-273 · Infer trading direction

`defaulting` · trigger `called-by:apply_pricing_rule and the item details preprocessing` · applies to Pricing Rule · confidence high

No recognized buying or selling direction is already present. Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice imply selling. Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice imply buying. For other types use selling with a customer and buying otherwise.

**Conditions**

- No recognized buying or selling direction is already present.

**Steps**

1. Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice imply selling.
2. Material Request, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice imply buying.
3. For other types use selling with a customer and buying otherwise.

**Evidence** [pricing_rule.py L1006–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L1006-L1022) `set_transaction_type`; [get_item_details.py L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L84-L84) `<module>`; [pricing_rule.py L427–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L427-L427) `apply_pricing_rule`

---

<a id="e-acc-price-tax-274"></a>

### E-ACC-PRICE-TAX-274 · Batch item pricing

`integration` · trigger `api:erpnext.accounts.doctype.pricing_rule.pricing_rule.apply_pricing_rule` · applies to Pricing Rule · confidence high

The context passes authorization. Material Request exits before processing items. Decode string arguments as JSON and validate the context before setting direction. Return an empty list for Material Request. Separate the items, deep-copy header data for each, overlay row fields, resolve direction again and price against the optional document. Return row results in input order. Authorization covers only the header values: each row is overlaid on the header afterwards, so a row value with the same name (for example a price list, party or document type) replaces the authorized one without being checked again. The `doc` argument used for rule conditions is taken as sent by the caller.

**Conditions**

- The context passes authorization. Material Request exits before processing items.

**Steps**

1. Decode string arguments as JSON and validate the context before setting direction.
2. Return an empty list for Material Request.
3. Separate the items, deep-copy header data for each, overlay row fields, resolve direction again and price against the optional document.
4. Return row results in input order.

**Edge cases**

- The header's trading direction set from its document type is carried into every row, so a row cannot change it by changing its document type alone.

**Porting notes**

- The batch serial-number lookup builds an unused map.

**Evidence** [pricing_rule.py L399–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L399-L400) `apply_pricing_rule`; [pricing_rule.py L421–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L421-L456) `apply_pricing_rule`

**Tests cited** `TestPricingRule.test_pricing_rule_for_discount`

---

<a id="e-acc-price-tax-275"></a>

### E-ACC-PRICE-TAX-275 · Recover saved rule unit

`defaulting` · trigger `called-by:get_pricing_rule_for_item, get_rate_by_pricing_rule` · applies to Pricing Rule · confidence high

A rule document is being evaluated for a row. Start with the row’s application value. Include ancestors for groups or the supplied or cached variant template for codes. Clear the rule unit, then take a matching child unit only for an eligible value with exactly the requested unit. Otherwise it remains null. When several child rows match, the last matching row's unit wins.

**Conditions**

- A rule document is being evaluated for a row.

**Steps**

1. Start with the row’s application value.
2. Include ancestors for groups or the supplied or cached variant template for codes.
3. Clear the rule unit, then take a matching child unit only for an eligible value with exactly the requested unit.
4. Otherwise it remains null.

**Porting notes**

- The rule object may be cached. Reinitialize the unit per row.

**Evidence** [pricing_rule.py L459–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L459-L475) `update_pricing_rule_uom`

**Tests cited** `TestPricingRule.test_parent_item_group_uom_rate_rule_on_submit`, `TestPricingRule.test_uom_rate_rule_rows_keep_their_own_uom_on_submit`

---

<a id="e-acc-price-tax-276"></a>

### E-ACC-PRICE-TAX-276 · Initialize row pricing

`defaulting` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price` · applies to Pricing Rule · confidence high

The input can include a serialized or structured document. Decode a string and load any truthy document. Return an empty mapping for free rows or Material Request parents. Otherwise the response starts with row and parent identifiers, child reference, false margin flag and empty gift collection. The item details lookup and the price list application do not call pricing rules at all for a row locked to its source document's rate (the maintain-same-rate case). The web-shop price calculation calls it with `for_shopping_cart` set and no document, so rule conditions are not evaluated there.

**Conditions**

- The input can include a serialized or structured document.
- In the item details and price list routes, no rate-locked source row was found.

**Steps**

1. Decode a string and load any truthy document.
2. Return an empty mapping for free rows or Material Request parents.
3. Otherwise the response starts with row and parent identifiers, child reference, false margin flag and empty gift collection.

**Evidence** [pricing_rule.py L478–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L478-L504) `get_pricing_rule_for_item`; [get_item_details.py L209–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L209-L210) `<module>`; [get_item_details.py L2083–2084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2083-L2084) `<module>`; [get_item_details.py L254–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L254-L276) `<module>`; [product.py L28–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/product.py#L28-L48) `<module>`; [utils.py L119–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L119-L130) `filter_pricing_rule_based_on_condition`

---

<a id="e-acc-price-tax-277"></a>

### E-ACC-PRICE-TAX-277 · Ignored or unidentified items

`state` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

The ignore flag is set or item code is absent. Bypass selection. Only for an existing row with saved pricing data reset it using the item code and list rate. Return the initialized details unchanged otherwise.

**Conditions**

- The ignore flag is set or item code is absent.

**Steps**

1. Bypass selection.
2. Only for an existing row with saved pricing data reset it using the item code and list rate.
3. Return the initialized details unchanged otherwise.

**Evidence** [pricing_rule.py L506–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L506-L514) `get_pricing_rule_for_item`

**Tests cited** `TestPricingRule.test_remove_pricing_rule`, `TestPricingRule.test_ignore_pricing_rule_for_credit_note`, `TestPricingRule.test_ignore_pricing_rule_for_debit_note`

---

<a id="e-acc-price-tax-278"></a>

### E-ACC-PRICE-TAX-278 · Item classification repair

`defaulting` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

Either item group or brand is missing. Read both from the cached item and replace both, even a supplied one. A missing lookup ends argument enrichment before party changes.

**Conditions**

- Either item group or brand is missing.

**Refused when**

- If the item returns no group, require that group in the item master.

**Evidence** [pricing_rule.py L703–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L703-L712) `update_args_for_pricing_rule`

---

<a id="e-acc-price-tax-279"></a>

### E-ACC-PRICE-TAX-279 · Trading party enrichment

`defaulting` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

The item lookup did not exit early and transaction direction is known. On selling, fetch both customer group and territory if a customer lacks either and quotation target is absent or Customer. Assign a truthy result and always clear supplier and supplier group on selling. On the other side only when a supplier lacks its group, fetch it and clear customer, customer group and territory.

**Conditions**

- The item lookup did not exit early and transaction direction is known.

**Steps**

1. On selling, fetch both customer group and territory if a customer lacks either and quotation target is absent or Customer.
2. Assign a truthy result and always clear supplier and supplier group on selling.
3. On the other side only when a supplier lacks its group, fetch it and clear customer, customer group and territory.

**Evidence** [pricing_rule.py L714–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L714-L728) `update_args_for_pricing_rule`

---

<a id="e-acc-price-tax-280"></a>

### E-ACC-PRICE-TAX-280 · Reuse saved selection only on unchanged submit

`integration` · trigger `called-by:select_pricing_rules` · applies to Pricing Rule · confidence high

Validation mode, stored pricing data, submit action, previous document and previous matching item row must all exist. Find the row by child name. Compare item code, quantity, unit, conversion factor, list rate, warehouse and pricing data. Compare existing header fields for company, currency, coupon, customer, supplier, party name, customer and supplier groups, territory, campaign, partner, both price lists, posting and transaction dates. Reuse decoded rules only with no differences. Otherwise perform fresh selection.

**Conditions**

- Validation mode, stored pricing data, submit action, previous document and previous matching item row must all exist.

**Steps**

1. Find the row by child name.
2. Compare item code, quantity, unit, conversion factor, list rate, warehouse and pricing data.
3. Compare existing header fields for company, currency, coupon, customer, supplier, party name, customer and supplier groups, territory, campaign, partner, both price lists, posting and transaction dates.
4. Reuse decoded rules only with no differences.
5. Otherwise perform fresh selection.

**Edge cases**

- The reused names are not selected again, so quantity, amount, priority, conflict and disabled-state filtering are not repeated for that row on submit.

**Evidence** [pricing_rule.py L38–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L38-L64) `<module>`; [pricing_rule.py L670–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L670-L676) `select_pricing_rules`; [pricing_rule.py L679–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L679-L689) `is_row_unchanged_since_save`; [utils.py L52–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L52-L57) `get_pricing_rules`

**Tests cited** `TestPricingRule.test_saved_pricing_rule_is_rechecked_on_save`, `TestPricingRule.test_saved_pricing_rule_stays_on_submit`, `TestPricingRule.test_pricing_rule_posted_on_a_submitted_invoice_is_rechecked`, `TestPricingRule.test_pricing_rule_is_rechecked_on_submit_when_the_row_changed`

---

<a id="e-acc-price-tax-281"></a>

### E-ACC-PRICE-TAX-281 · Dropped rules

`state` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

Prior names are absent from the selected name set. Notices require validation mode. After enrichment, decode old rules, read the coupon’s cached rule if supplied and select candidates. Subtract selected names from previous names in previous order. During validation issue an orange notice per removal identifying row, item and linked rule. Isolate removals whose cached mode is Rate.

**Conditions**

- Prior names are absent from the selected name set. Notices require validation mode.

**Steps**

1. After enrichment, decode old rules, read the coupon’s cached rule if supplied and select candidates.
2. Subtract selected names from previous names in previous order.
3. During validation issue an orange notice per removal identifying row, item and linked rule.
4. Isolate removals whose cached mode is Rate.

**Evidence** [pricing_rule.py L516–537](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L516-L537) `get_pricing_rule_for_item`; [pricing_rule.py L692–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L692-L700) `notify_removed_pricing_rules`

**Tests cited** `TestPricingRule.test_saved_pricing_rule_is_rechecked_on_save`, `TestPricingRule.test_pricing_rule_of_another_item_is_not_applied_on_save`

---

<a id="e-acc-price-tax-282"></a>

### E-ACC-PRICE-TAX-282 · Recover overwritten list price

`defaulting` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

At least one removed rule set the rate. Retry only for a null selling price with fallback enabled. Request the list price for the cached item with both rate fields zeroed on a copy. For the retry use the default selling list and clear unit dependency. A non-null price, including zero, replaces the argument and result list rates as a float. A missing result leaves them unchanged.

**Conditions**

- At least one removed rule set the rate. Retry only for a null selling price with fallback enabled.

**Steps**

1. Request the list price for the cached item with both rate fields zeroed on a copy.
2. For the retry use the default selling list and clear unit dependency.
3. A non-null price, including zero, replaces the argument and result list rates as a float.
4. A missing result leaves them unchanged.

**Settings**

- Selling Settings `fallback_to_default_price_list` enables use of `selling_price_list`.

**Evidence** [pricing_rule.py L538–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L538-L554) `get_pricing_rule_for_item`

**Tests cited** `TestCouponCode.test_replace_rate_coupon`, `TestPricingRule.test_remove_rate_rule_without_item_price`, `TestPricingRule.test_replace_rate_rule_without_item_price`

---

<a id="e-acc-price-tax-283"></a>

### E-ACC-PRICE-TAX-283 · Prepare replacements

`state` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

Candidates exist. Reset requires removed rules and hydration requires a string candidate. Reset only dropped rules against the current list rate. Skip empty candidates. Load named candidates from cache, recover their unit and populate target values using alternate scope when selected. Already structured candidates skip hydration. The reset of dropped rules zeroes discounts, sets `rate` to the list rate and sets the `pricing_rule_removed` marker (and any free-item removal marker); these stay in the result even when other rules are then applied on top of the cleared values.

**Conditions**

- Candidates exist. Reset requires removed rules and hydration requires a string candidate.

**Steps**

1. Reset only dropped rules against the current list rate.
2. Skip empty candidates.
3. Load named candidates from cache, recover their unit and populate target values using alternate scope when selected.
4. Already structured candidates skip hydration.

**Evidence** [pricing_rule.py L558–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L558-L580) `get_pricing_rule_for_item`; [pricing_rule.py L874–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L874-L877) `reset_pricing_rule_details`; [pricing_rule.py L897–898](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L897-L898) `reset_pricing_rule_details`

**Tests cited** `TestCouponCode.test_change_coupon_on_server_save`, `TestPricingRule.test_parent_item_group_uom_rate_rule_on_submit`

---

<a id="e-acc-price-tax-284"></a>

### E-ACC-PRICE-TAX-284 · Record eligible item rules

`state` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

The item pricing loop skips suggestions. When `coupon_code_based` equals 1, a coupon must be present and its linked pricing rule must be the candidate. Each surviving candidate overwrites the result’s validation flag and benefit type, so the last survivor controls those fields. A missing validation flag defaults to zero. The result tracks the rule name, mode, margin type, item and child reference even for validation-only rules.

**Conditions**

- A candidate is not a suggestion and either is not coupon-based or the supplied coupon links to it.

**Steps**

1. The item pricing loop skips suggestions.
2. When `coupon_code_based` equals 1, a coupon must be present and its linked pricing rule must be the candidate.
3. Each surviving candidate overwrites the result’s validation flag and benefit type, so the last survivor controls those fields.
4. A missing validation flag defaults to zero.
5. The result tracks the rule name, mode, margin type, item and child reference even for validation-only rules.

**Evidence** [pricing_rule.py L519–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L519-L523) `get_pricing_rule_for_item`; [pricing_rule.py L556–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L556-L558) `get_pricing_rule_for_item`; [pricing_rule.py L570–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L570-L571) `get_pricing_rule_for_item`; [pricing_rule.py L582–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L582-L594) `get_pricing_rule_for_item`; [pricing_rule.py L731–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L731-L740) `get_pricing_rule_details`

**Tests cited** `TestCouponCode.test_change_coupon_on_server_save`, `TestCouponCode.test_copied_order_uses_selected_coupon`, `TestPricingRule.test_validate_applied_rule_only_checks_the_row`, `TestCouponCode.test_multiple_coupons_for_one_pricing_rule`

---

<a id="e-acc-price-tax-285"></a>

### E-ACC-PRICE-TAX-285 · Expose combined targets

`defaulting` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

The candidate mixes quantities or targets another scope. Return benefit type and normalized target, preferring alternate scope. Serialize any nonempty target list as JSON. Otherwise omit that list.

**Conditions**

- The candidate mixes quantities or targets another scope.

**Steps**

1. Return benefit type and normalized target, preferring alternate scope.
2. Serialize any nonempty target list as JSON.
3. Otherwise omit that list.

**Evidence** [pricing_rule.py L596–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L596-L611) `get_pricing_rule_for_item`

**Tests cited** `TestPricingRule.test_mixed_conditions_for_item_group`, `TestPricingRule.test_pricing_rule_for_other_items_cond_with_amount`

---

<a id="e-acc-price-tax-286"></a>

### E-ACC-PRICE-TAX-286 · Automatic benefit order

`state` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

Only rules without `validate_applied_rule` enter automatic application. Process product gifts as encountered and collect price rules. Apply all direct rates first, then every price margin, then every non-rate discount. Retain encounter order within each pass. Validation-only rules contribute no automatic benefit.

**Conditions**

- Only rules without `validate_applied_rule` enter automatic application.

**Steps**

1. Process product gifts as encountered and collect price rules.
2. Apply all direct rates first, then every price margin, then every non-rate discount.
3. Retain encounter order within each pass.
4. Validation-only rules contribute no automatic benefit.

**Evidence** [pricing_rule.py L613–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L613-L629) `get_pricing_rule_for_item`

**Tests cited** `TestPricingRule.test_pricing_rule_with_margin_and_discount`, `TestPricingRule.test_pricing_rule_with_margin_and_discount_amount`, `TestPricingRule.test_validate_applied_rule_only_checks_the_row`, `TestPricingRule.test_pricing_rule_for_product_discount_on_same_item`

---

<a id="e-acc-price-tax-287"></a>

### E-ACC-PRICE-TAX-287 · Finalize monetary result

`state` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

The candidate collection is nonempty. Flat precedence requires a nonzero amount rule. Margin reset requires an automatic rule and no applied margin. If any flat discount contributes, clear percentage and relabel a percentage result as amount. Clear margin type and zero its value only when automatic processing supplied no margin. Mark the result as having pricing and serialize accepted names, which can be empty.

**Conditions**

- The candidate collection is nonempty. Flat precedence requires a nonzero amount rule. Margin reset requires an automatic rule and no applied margin.

**Steps**

1. If any flat discount contributes, clear percentage and relabel a percentage result as amount.
2. Clear margin type and zero its value only when automatic processing supplied no margin.
3. Mark the result as having pricing and serialize accepted names, which can be empty.

**Evidence** [pricing_rule.py L631–644](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L631-L644) `get_pricing_rule_for_item`

**Tests cited** `TestPricingRule.test_validate_applied_rule_only_checks_the_row`, `TestPricingRule.test_apply_multiple_pricing_rules_for_discount_percentage_and_amount`

---

<a id="e-acc-price-tax-288"></a>

### E-ACC-PRICE-TAX-288 · Missing replacement price

`validation` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

When a direct rate rule has been removed, the pricing routine checks for a missing replacement list rate. An explicit zero rate counts as a replacement. If the result is null and any removed rate rule was coupon-based, processing stops and the user must supply an item price. Otherwise a missing result falls back to the incoming list rate.

**Conditions**

- A rate rule was removed and the output list rate remains null.

**Refused when**

- A removed coupon rate without a replacement base blocks processing and requests an item price.

**Evidence** [pricing_rule.py L646–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L646-L656) `get_pricing_rule_for_item`

**Tests cited** `TestCouponCode.test_replace_rate_coupon`, `TestPricingRule.test_remove_rate_rule_without_item_price`, `TestPricingRule.test_replace_rate_rule_without_item_price`

---

<a id="e-acc-price-tax-289"></a>

### E-ACC-PRICE-TAX-289 · Final row reset

`state` · trigger `called-by:apply_pricing_rule, the item details lookup, the per-item price list application and the web-shop product price (get_pricing_rule_for_item)` · applies to Pricing Rule · confidence high

No accepted rule remains but prior decoded rules exist. Reset the entire previous selection with the item and current list rate. Without an actual prior selection keep the result so a typed rate can survive.

**Conditions**

- No accepted rule remains but prior decoded rules exist.

**Evidence** [pricing_rule.py L658–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L658-L667) `get_pricing_rule_for_item`

**Tests cited** `TestPricingRule.test_typed_rate_stays_when_no_pricing_rule_is_applied`, `TestPricingRule.test_remove_pricing_rule`

---

<a id="e-acc-price-tax-290"></a>

### E-ACC-PRICE-TAX-290 · Direct rate and unit conversion

`calculation` · trigger `called-by:get_pricing_rule_for_item, get_rate_by_pricing_rule` · applies to Pricing Rule · confidence high

Rate mode is selected. Override requires matching currency and a truthy rule rate. Record the mode. Override the list rate and mark a rate rule only for eligible prices. Multiply by conversion factor when units differ, defaulting an absent factor to one. Always zero the percentage in Rate mode and zero the amount only for a carried purchase discount.

**Conditions**

- Rate mode is selected. Override requires matching currency and a truthy rule rate.

**Steps**

1. Record the mode.
2. Override the list rate and mark a rate rule only for eligible prices.
3. Multiply by conversion factor when units differ, defaulting an absent factor to one.
4. Always zero the percentage in Rate mode and zero the amount only for a carried purchase discount.

**Formula**

Replacement = rule rate × (one for equal units, otherwise `conversion_factor`).

**Evidence** [pricing_rule.py L743–766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L743-L766) `apply_price_discount_rule`

**Tests cited** `TestPricingRule.test_item_price_with_blank_uom_pricing_rule`, `TestPricingRule.test_item_price_with_selling_uom_pricing_rule`, `TestPricingRule.test_pricing_rule_for_different_currency`, `TestPricingRule.test_rate_rule_keeps_manual_discount_on_save`

---

<a id="e-acc-price-tax-291"></a>

### E-ACC-PRICE-TAX-291 · Stacked margin

`calculation` · trigger `called-by:get_pricing_rule_for_item, get_rate_by_pricing_rule, calculate_item_rate` · applies to Pricing Rule · confidence high

Percentage margins qualify in any currency. Amount margins require equal currency. Adding prior margin requires stacking and a non-null existing value. Start with the numeric incoming margin. For different known types convert the percentage component to money against the result list rate or incoming list rate if absent. Add the prior margin when stacking, otherwise replace it. Store type, value and presence flag. Ignore ineligible types.

**Conditions**

- Percentage margins qualify in any currency. Amount margins require equal currency. Adding prior margin requires stacking and a non-null existing value.

**Steps**

1. Start with the numeric incoming margin.
2. For different known types convert the percentage component to money against the result list rate or incoming list rate if absent.
3. Add the prior margin when stacking, otherwise replace it.
4. Store type, value and presence flag.
5. Ignore ineligible types.

**Edge cases**

- Two stacked margins of the same type are simply added, so two percentages are summed and not compounded.

**Formula**

Mixed margin = flat component + percentage component × `price_list_rate` ÷ 100.

**Evidence** [pricing_rule.py L831–850](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L831-L850) `apply_pricing_rule_margin`

**Tests cited** `TestPricingRule.test_pricing_rule_for_margin`, `TestPricingRule.test_pricing_rule_with_margin_and_discount`, `TestPricingRule.test_item_price_with_pricing_rule`

---

<a id="e-acc-price-tax-292"></a>

### E-ACC-PRICE-TAX-292 · Margin-adjusted base

`calculation` · trigger `called-by:apply_price_discount_rule, get_rate_by_pricing_rule` · applies to Pricing Rule · confidence high

A rule needs the effective rate. Use the result list rate if present, otherwise the input list rate, coerced to float. Apply the specified percentage or amount. Other margin types leave the base unchanged.

**Conditions**

- A rule needs the effective rate.

**Steps**

1. Use the result list rate if present, otherwise the input list rate, coerced to float.
2. Apply the specified percentage or amount.
3. Other margin types leave the base unchanged.

**Formula**

Percentage base = rate × (1 + margin ÷ 100). Amount base = rate + margin.

**Evidence** [pricing_rule.py L802–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L802-L809) `get_rate_with_rule_margin`

**Tests cited** `TestPricingRule.test_pricing_rule_with_margin_and_discount`, `TestPricingRule.test_pricing_rule_with_margin_and_discount_amount`

---

<a id="e-acc-price-tax-293"></a>

### E-ACC-PRICE-TAX-293 · Discount accumulation

`calculation` · trigger `called-by:get_pricing_rule_for_item, get_rate_by_pricing_rule` · applies to Pricing Rule · confidence high

Mode is percentage or amount and margin-adjusted rate is nonzero. Accumulate flat amounts directly. Convert percentage to amount using the adjusted rate, subtracting accumulated discounts first only for `apply_discount_on_rate`. Initialize an absent amount to zero. No explicit precision is applied. Unlike a direct rate or an Amount margin, a Discount Amount rule is not compared with the transaction currency: its `discount_amount` is added as the plain number even when the rule's currency differs.

**Conditions**

- Mode is percentage or amount and margin-adjusted rate is nonzero.

**Steps**

1. Accumulate flat amounts directly.
2. Convert percentage to amount using the adjusted rate, subtracting accumulated discounts first only for `apply_discount_on_rate`.
3. Initialize an absent amount to zero.
4. No explicit precision is applied.

**Edge cases**

- Currency preference during selection only narrows when more than one rule competes, so a single Discount Amount rule in another currency is applied unconverted.

**Formula**

Added percentage benefit = (adjusted rate − applicable prior amount) × percentage ÷ 100.

**Evidence** [pricing_rule.py L768–789](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L768-L789) `apply_price_discount_rule`; [utils.py L365–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L365-L369) `filter_pricing_rules`

**Tests cited** `TestPricingRule.test_pricing_rule_for_discount`, `TestPricingRule.test_multiple_pricing_rules`, `TestPricingRule.test_multiple_pricing_rules_with_apply_discount_on_discounted_rate`

---

<a id="e-acc-price-tax-294"></a>

### E-ACC-PRICE-TAX-294 · Percentage synchronization

`calculation` · trigger `called-by:get_pricing_rule_for_item, get_rate_by_pricing_rule` · applies to Pricing Rule · confidence high

A discount is applied. Recompute with a nonzero base only for a converted percentage or an existing truthy percentage. Recompute the effective percentage from accumulated money against the full margin-adjusted rate. With a zero base instead accumulate the raw value in its own mode field, initialized to zero if missing.

**Conditions**

- A discount is applied. Recompute with a nonzero base only for a converted percentage or an existing truthy percentage.

**Formula**

Effective percentage = `discount_amount` ÷ `discount_rate` × 100.

**Evidence** [pricing_rule.py L770–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L770-L780) `apply_price_discount_rule`; [pricing_rule.py L790–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L790-L799) `apply_price_discount_rule`

**Tests cited** `TestPricingRule.test_multiple_pricing_rules`, `TestPricingRule.test_apply_multiple_pricing_rules_for_discount_percentage_and_amount`

---

<a id="e-acc-price-tax-295"></a>

### E-ACC-PRICE-TAX-295 · Expected unit rate

`calculation` · trigger `validate (save or submit), through is_pricing_rule_given` · applies to Pricing Rule · confidence high

An individual rule is evaluated for comparison. Recover the applicable unit, apply a direct rate if selected, then margin, then any non-rate benefit. Return null for a falsy adjusted base, otherwise subtract the numeric discount amount.

**Conditions**

- An individual rule is evaluated for comparison.

**Formula**

Expected rate = `rate_with_margin` − discount amount.

**Evidence** [pricing_rule.py L812–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L812-L828) `get_rate_by_pricing_rule`

**Tests cited** `TestPricingRule.test_validate_applied_rule_only_checks_the_row`, `TestPricingRule.test_validate_applied_rate_rule_in_rule_uom`

---

<a id="e-acc-price-tax-296"></a>

### E-ACC-PRICE-TAX-296 · Remove one row’s benefits

`permission` · trigger `api:erpnext.accounts.doctype.pricing_rule.pricing_rule.remove_pricing_rule_for_item` · applies to Pricing Rule · confidence high

The caller passes row details and rule references. Decode the row, authorize the transaction using parent type and name, then return reset details using the optional item and rate. Authorization failure prevents reset.

**Conditions**

- The caller passes row details and rule references.

**Refused when**

- A failed parent context check denies removal.

**Evidence** [pricing_rule.py L853–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L853-L858) `remove_pricing_rule_for_item`

**Tests cited** `TestPricingRule.test_remove_pricing_rule_checks_transaction_permission`

---

<a id="e-acc-price-tax-297"></a>

### E-ACC-PRICE-TAX-297 · Remove a batch of benefits

`permission` · trigger `api:erpnext.accounts.doctype.pricing_rule.pricing_rule.remove_pricing_rules` · applies to Pricing Rule · confidence high

The caller supplies a list of row records. Parse the list. Authorize every distinct parent type and name before processing any rows. Return reset rows in input order only for truthy pricing references, passing their own item and list price.

**Conditions**

- The caller supplies a list of row records.

**Steps**

1. Parse the list.
2. Authorize every distinct parent type and name before processing any rows.
3. Return reset rows in input order only for truthy pricing references, passing their own item and list price.

**Refused when**

- A rejected parent context stops the batch before reset.

**Evidence** [pricing_rule.py L903–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L903-L918) `remove_pricing_rules`

**Tests cited** `TestPricingRule.test_remove_pricing_rule_checks_transaction_permission`

---

<a id="e-acc-price-tax-298"></a>

### E-ACC-PRICE-TAX-298 · Reset price fields

`state` · trigger `called-by:get_pricing_rule_for_item, remove_pricing_rule_for_item, remove_pricing_rules` · applies to Pricing Rule · confidence high

For each decoded, nonempty, still-existing price rule load the cached definition. For a rate, percentage or amount mode clear both discounts and restore the supplied rate or zero. For percentage or amount margins also zero the margin and remove its type. Missing rules have no field effects.

**Conditions**

- For each decoded, nonempty, still-existing price rule load the cached definition.

**Steps**

1. For a rate, percentage or amount mode clear both discounts and restore the supplied rate or zero.
2. For percentage or amount margins also zero the margin and remove its type.
3. Missing rules have no field effects.

**Evidence** [pricing_rule.py L861–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L861-L880) `reset_pricing_rule_details`

**Tests cited** `TestPricingRule.test_remove_pricing_rule`, `TestPricingRule.test_remove_rate_rule_without_item_price`

---

<a id="e-acc-price-tax-299"></a>

### E-ACC-PRICE-TAX-299 · Reset product and scope markers

`state` · trigger `called-by:get_pricing_rule_for_item, remove_pricing_rule_for_item, remove_pricing_rules` · applies to Pricing Rule · confidence high

An existing non-price rule has a gift or same-item setting and does not waive quantity enforcement. Scope cleanup independently requires mixed or alternate targeting. Mark the supplied item for removal for same-item gifts, otherwise mark the explicit gift. For mixed or alternate rules return normalized alternate or main scope and comma-joined target values. After all rules, even none, empty the pricing references and set the removal marker.

**Conditions**

- An existing non-price rule has a gift or same-item setting and does not waive quantity enforcement. Scope cleanup independently requires mixed or alternate targeting.

**Steps**

1. Mark the supplied item for removal for same-item gifts, otherwise mark the explicit gift.
2. For mixed or alternate rules return normalized alternate or main scope and comma-joined target values.
3. After all rules, even none, empty the pricing references and set the removal marker.

**Edge cases**

- `remove_free_item`, `apply_on` and `applied_on_items` hold one value each, so when several reset rules set them the last rule wins.

**Evidence** [pricing_rule.py L867–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L867-L872) `reset_pricing_rule_details`; [pricing_rule.py L881–900](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L881-L900) `reset_pricing_rule_details`

**Tests cited** `TestPricingRule.test_pricing_rule_for_product_discount_on_same_item`, `TestPricingRule.test_dont_enforce_free_item_qty`

---

<a id="e-acc-price-tax-300"></a>

### E-ACC-PRICE-TAX-300 · Unit suggestions for a pricing scope

`integration` · trigger `api:erpnext.accounts.doctype.pricing_rule.pricing_rule.get_item_uoms` · applies to Pricing Rule · confidence high

The unit search for a pricing row first finds items the user is allowed to list: the item with exactly that name when `apply_on` is Item Code, and otherwise the items whose own scope field equals the chosen `value` exactly. Choosing a parent item group therefore does not include items of its child groups. When no item is found the search returns an empty list. Otherwise it returns the distinct units from the unit conversion rows of those items whose unit starts with the typed text. The conversion rows are read without a further permission check, no disabled-item filter is applied, and no offset or page limit is applied to this query.

**Conditions**

- The search request passes the framework input sanitation for search calls.
- The unit search is run for a scope (`apply_on`) and a chosen `value`.

**Steps**

1. Build the item filter: the name equals `value` for Item Code, otherwise the field named after the scope equals `value`.
2. List the matching items with the permissions of the user, and return an empty list when there are none.
3. Return the distinct units of those items that start with the typed text.

**Edge cases**

- A parent group whose items all sit in child groups returns an empty list.

**Porting notes**

- The typed text is placed in a prefix pattern, so pattern wildcard characters in it are not treated literally by this code.

**Open questions**

- Whether the framework escapes wildcard characters before this function receives the text was not established.

**Evidence** [pricing_rule.py L1025–1043](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L1025-L1043) `get_item_uoms`

---

<a id="e-acc-price-tax-301"></a>

### E-ACC-PRICE-TAX-301 · Enabled-rule shortcut

`integration` · trigger `called-by:get_pricing_rules` · applies to Pricing Rule · confidence high

A lookup begins for the requested trading direction. Cache whether an enabled rule exists separately for buying and selling. For unknown directions test the cached count of all rules instead. Return without querying scopes when the test fails. In that case the selection returns nothing, so every rule previously recorded on the row is then treated as removed by the caller.

**Conditions**

- A lookup begins for the requested trading direction.

**Steps**

1. Cache whether an enabled rule exists separately for buying and selling.
2. For unknown directions test the cached count of all rules instead.
3. Return without querying scopes when the test fails.

**Porting notes**

- Invalidate negative cache results on rule creation or activation.

**Evidence** [utils.py L40–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L40-L49) `has_enabled_pricing_rules`; [utils.py L52–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L52-L57) `get_pricing_rules`; [pricing_rule.py L527–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L527-L531) `get_pricing_rule_for_item`

**Tests cited** `TestPricingRule.test_buying_lookup_runs_no_rule_query_when_only_selling_rules_exist`, `TestPricingRule.test_buying_rule_made_after_a_buying_lookup_applies`

---

<a id="e-acc-price-tax-302"></a>

### E-ACC-PRICE-TAX-302 · Scope search and stopping

`integration` · trigger `called-by:select_pricing_rules` · applies to Pricing Rule · confidence high

The existence test passed. A coupon rule needs a matching cached coupon link. Try Item Code, Item Group and Brand in order. Filter coupon mismatches and expressions before appending each batch. Continue if the first accumulated rule has priority enabled or all accumulated rules permit stacking. Otherwise stop at the first nonempty accumulation. Return an empty list if none survived.

**Conditions**

- The existence test passed. A coupon rule needs a matching cached coupon link.

**Steps**

1. Try Item Code, Item Group and Brand in order.
2. Filter coupon mismatches and expressions before appending each batch.
3. Continue if the first accumulated rule has priority enabled or all accumulated rules permit stacking.
4. Otherwise stop at the first nonempty accumulation.
5. Return an empty list if none survived.

**Evidence** [utils.py L59–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L59-L80) `get_pricing_rules`; [utils.py L214–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L214-L219) `apply_multiple_pricing_rules`

**Tests cited** `TestPricingRule.test_condition_filters_item_rule_before_group_rule_selection`, `TestPricingRule.test_pricing_rules_with_and_without_apply_multiple`

---

<a id="e-acc-price-tax-303"></a>

### E-ACC-PRICE-TAX-303 · Stacking order

`integration` · trigger `called-by:select_pricing_rules` · applies to Pricing Rule · confidence high

If every candidate permits stacking, the pricing routine tests each rule independently. It assigns a priority of one when the priority is missing or zero and retains only results that permit stacking. It orders the groups by ascending integer priority, preserving encounter order within each group. If any candidate disallows stacking, the routine filters the entire batch together and returns the winner in a list. An unsuccessful search returns an empty list.

**Conditions**

- Every candidate must enable stacking for independent processing.

**Steps**

1. If every candidate permits stacking, the pricing routine tests each rule independently.
2. It assigns a priority of one when the priority is missing or zero and retains only results that permit stacking.
3. It orders the groups by ascending integer priority, preserving encounter order within each group.
4. If any candidate disallows stacking, the routine filters the entire batch together and returns the winner in a list.
5. An unsuccessful search returns an empty list.

**Evidence** [utils.py L82–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L82-L94) `get_pricing_rules`; [utils.py L97–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L97-L114) `sorted_by_priority`; [utils.py L214–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L214-L219) `apply_multiple_pricing_rules`

**Tests cited** `TestPricingRule.test_multiple_pricing_rules`, `TestPricingRule.test_multiple_pricing_rules_with_apply_discount_on_discounted_rate`, `TestPricingRule.test_priority_of_multiple_pricing_rules`, `TestPricingRule.test_pricing_rules_with_and_without_apply_multiple`, `TestPricingRule.test_multiple_pricing_rules_with_min_qty`

---

<a id="e-acc-price-tax-304"></a>

### E-ACC-PRICE-TAX-304 · Expression eligibility

`integration` · trigger `called-by:get_pricing_rules and the transaction-level pricing pass` · applies to Pricing Rule · confidence medium

A document is supplied and the rule has a condition. Evaluate the expression in the framework’s restricted evaluator with document data as locals. Keep truthy results and discard false results or evaluation exceptions silently. Unconditional rules and all rules without document context pass.

**Conditions**

- A document is supplied and the rule has a condition.

**Steps**

1. Evaluate the expression in the framework’s restricted evaluator with document data as locals.
2. Keep truthy results and discard false results or evaluation exceptions silently.
3. Unconditional rules and all rules without document context pass.

**Open questions**

- Which additional constructs does the installed restricted compiler reject beyond the explicit checks in [E-ACC-PRICE-TAX-498](/kb/rules/e-acc-price-tax-5/#e-acc-price-tax-498)?

**Evidence** [utils.py L117–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L117-L132) `filter_pricing_rule_based_on_condition`

**Tests cited** `TestPricingRule.test_condition_filters_item_rule_before_group_rule_selection`, `TestPricingRule.test_pricing_rule_for_condition`, `TestPricingRule.test_pricing_rule_for_transaction_with_condition`

---

<a id="e-acc-price-tax-305"></a>

### E-ACC-PRICE-TAX-305 · Scope query prerequisites

`validation` · trigger `called-by:get_pricing_rules` · applies to Pricing Rule · confidence high

A missing value for the requested pricing scope returns no candidates immediately. With a value present, the lookup accepts only buying or selling as the direction used to select the rule column. Any other direction stops the lookup with a transaction type error.

**Conditions**

- The lookup checks the scope value before validating transaction direction.

**Refused when**

- Any other direction stops the lookup with an invalid transaction type failure.

**Evidence** [utils.py L135–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L135-L150) `_get_pricing_rules`

**Tests cited** `TestPricingRule.test_pricing_rule_query_rejects_unknown_transaction_type`

---

<a id="e-acc-price-tax-306"></a>

### E-ACC-PRICE-TAX-306 · Item scope alternatives

`integration` · trigger `called-by:get_pricing_rules` · applies to Pricing Rule · confidence high

A populated scope is being queried. Unit restrictions apply only when a unit is supplied. Match exact code or brand, or the item group hierarchy excluding blanks. Direct code and group matches accept the requested unit or blank. Brand has no unit filter. Fetch the cached template only if `variant_of` is absent. An exact template hit or a matching alternate field with non-null alternate selector qualifies separately without that unit test.

**Conditions**

- A populated scope is being queried. Unit restrictions apply only when a unit is supplied.

**Steps**

1. Match exact code or brand, or the item group hierarchy excluding blanks.
2. Direct code and group matches accept the requested unit or blank.
3. Brand has no unit filter.
4. Fetch the cached template only if `variant_of` is absent.
5. An exact template hit or a matching alternate field with non-null alternate selector qualifies separately without that unit test.

**Evidence** [utils.py L148–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L148-L170) `_get_pricing_rules`; [utils.py L186–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L186-L191) `_get_pricing_rules`

**Tests cited** `TestPricingRule.test_pricing_rule_for_variants`, `TestPricingRule.test_item_price_with_blank_uom_pricing_rule`, `TestPricingRule.test_item_price_with_selling_uom_pricing_rule`, `TestPricingRule.test_item_group_price_with_blank_uom_pricing_rule`, `TestPricingRule.test_item_group_price_with_selling_uom_pricing_rule`

---

<a id="e-acc-price-tax-307"></a>

### E-ACC-PRICE-TAX-307 · Candidate query order

`integration` · trigger `called-by:get_pricing_rules` · applies to Pricing Rule · confidence high

A scope alternative matches a joined child row and the parent is enabled for the requested direction. Apply other context and warehouse restrictions. Normalize a missing list to null and accept rule lists equal to the supplied list or blank, including stored null. Return parent fields plus child scope and unit, ordered by stored priority descending and then name descending. No distinct reduction is requested.

**Conditions**

- A scope alternative matches a joined child row and the parent is enabled for the requested direction.

**Steps**

1. Apply other context and warehouse restrictions.
2. Normalize a missing list to null and accept rule lists equal to the supplied list or blank, including stored null.
3. Return parent fields plus child scope and unit, ordered by stored priority descending and then name descending.
4. No distinct reduction is requested.

**Evidence** [utils.py L172–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L172-L211) `_get_pricing_rules`

**Tests cited** `TestPricingRule.test_pricing_rule_for_discount`, `TestPricingRule.test_pricing_rule_for_different_currency`

---

<a id="e-acc-price-tax-308"></a>

### E-ACC-PRICE-TAX-308 · Scope ancestry cache

`integration` · trigger `called-by:get_other_conditions, _get_pricing_rules` · applies to Pricing Rule · confidence high

The normalized tree field is populated and a cached condition is unavailable. Cache conditions by tree type and supplied value. On a miss read the nested-set bounds and include all nodes with left bound at most the supplied left and right bound at least the supplied right. A hit returns immediately.

**Conditions**

- The normalized tree field is populated and a cached condition is unavailable.

**Steps**

1. Cache conditions by tree type and supplied value.
2. On a miss read the nested-set bounds and include all nodes with left bound at most the supplied left and right bound at least the supplied right.
3. A hit returns immediately.

**Refused when**

- If bounds cannot be unpacked due to a type error, reject the supplied tree value as invalid.

**Porting notes**

- Neither table nor blank policy is in the cache key.

**Evidence** [utils.py L222–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L222-L241) `_get_tree_conditions`

**Tests cited** `TestPricingRule.test_parent_item_group_uom_rate_rule_on_submit`

---

<a id="e-acc-price-tax-309"></a>

### E-ACC-PRICE-TAX-309 · Tree root and blank matching

`integration` · trigger `called-by:get_other_conditions, _get_pricing_rules` · applies to Pricing Rule · confidence high

The tree condition was not cached. Root addition applies only to Customer Group, Item Group and Territory. Append the first group with unset parent found ignoring permissions for those types. For nonempty ancestry add blank if allowed, compare stored null as blank and cache the condition. For absent input require blank only when blanks are allowed. Otherwise return no restriction.

**Conditions**

- The tree condition was not cached. Root addition applies only to Customer Group, Item Group and Territory.

**Steps**

1. Append the first group with unset parent found ignoring permissions for those types.
2. For nonempty ancestry add blank if allowed, compare stored null as blank and cache the condition.
3. For absent input require blank only when blanks are allowed.
4. Otherwise return no restriction.

**Evidence** [utils.py L243–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L243-L268) `_get_tree_conditions`

**Tests cited** `TestPricingRule.test_unset_group_condition`

---

<a id="e-acc-price-tax-310"></a>

### E-ACC-PRICE-TAX-310 · Shared party constraints

`integration` · trigger `called-by:_get_pricing_rules, apply_pricing_rule_on_transaction, get_transaction_pricing_rules` · applies to Pricing Rule · confidence high

The lookup considers company, customer, supplier, campaign, sales partner and party trees. Prefer campaign over `utm_campaign`. For each scalar accept its supplied value or a blank rule field, and require blank for absent input. Treat null as blank. Add available tree filters for customer group, territory and supplier group.

**Conditions**

- The lookup considers company, customer, supplier, campaign, sales partner and party trees.

**Steps**

1. Prefer campaign over `utm_campaign`.
2. For each scalar accept its supplied value or a blank rule field, and require blank for absent input.
3. Treat null as blank.
4. Add available tree filters for customer group, territory and supplier group.

**Evidence** [utils.py L271–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L271-L288) `get_other_conditions`

**Tests cited** `TestPricingRule.test_campaign_pricing_rule_applies_to_transaction_utm_campaign`, `TestPricingRule.test_unset_group_condition`

---

<a id="e-acc-price-tax-311"></a>

### E-ACC-PRICE-TAX-311 · Shared date and direction constraints

`integration` · trigger `called-by:_get_pricing_rules, apply_pricing_rule_on_transaction, get_transaction_pricing_rules` · applies to Pricing Rule · confidence high

Apply date limits only with a resolved date. Direction always follows document type here. Prefer transaction date, then posting date, then the stored posting date by document type and name. Use inclusive validity with missing start and end replaced by 2000-01-01 and 2500-12-31 respectively. Require selling for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice and their Item types. Require buying otherwise.

**Conditions**

- Apply date limits only with a resolved date. Direction always follows document type here.

**Steps**

1. Prefer transaction date, then posting date, then the stored posting date by document type and name.
2. Use inclusive validity with missing start and end replaced by 2000-01-01 and 2500-12-31 respectively.
3. Require selling for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice and their Item types.
4. Require buying otherwise.

**Edge cases**

- An Opportunity is treated as selling when the trading direction is set but is not in this selling list, so item rule lookup for it requires a rule with both `selling` and `buying` enabled.

**Evidence** [utils.py L289–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L289-L315) `get_other_conditions`; [utils.py L193–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L193-L200) `_get_pricing_rules`; [pricing_rule.py L1009–1010](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L1009-L1010) `set_transaction_type`

**Tests cited** `TestPricingRule.test_campaign_pricing_rule_applies_to_transaction_utm_campaign`

---

<a id="e-acc-price-tax-312"></a>

### E-ACC-PRICE-TAX-312 · First candidate determines measurement

`calculation` · trigger `called-by:get_pricing_rules and sorted_by_priority (filter_pricing_rules)` · applies to Pricing Rule · confidence high

A nonempty candidate or list is supplied. Mixed and alternate handling require a document. Wrap single candidates and retain an original copy. Start from stock quantity and list price times transaction quantity. For a mixed first candidate with document use basket totals and attach scope values to every candidate. Otherwise add cumulative figures when enabled. For a nonmixed alternate target with a document use the other-item filter instead of standard band testing. The first candidate alone decides which measurement is used, and the resulting totals are applied to every candidate in the list. Without mixing or accumulation the quantity and amount are those of the current row only, not a sum over other rows.

**Conditions**

- A nonempty candidate or list is supplied. Mixed and alternate handling require a document.

**Steps**

1. Wrap single candidates and retain an original copy.
2. Start from stock quantity and list price times transaction quantity.
3. For a mixed first candidate with document use basket totals and attach scope values to every candidate.
4. Otherwise add cumulative figures when enabled.
5. For a nonmixed alternate target with a document use the other-item filter instead of standard band testing.

**Edge cases**

- For a mixed rule that also targets another scope, `apply_rule_on_other_items` is overwritten here with the primary scope values returned by the mixed calculation.

**Formula**

Initial amount = `price_list_rate` × `qty`.

**Evidence** [utils.py L318–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L318-L344) `filter_pricing_rules`; [utils.py L496–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L496-L498) `get_qty_and_rate_for_mixed_conditions`

**Tests cited** `TestPricingRule.test_mixed_conditions_for_item_group`, `TestPricingRule.test_pricing_rule_for_stock_qty`, `TestPricingRule.test_cumulative_pricing_rule`, `TestPricingRule.test_pricing_rule_for_other_items_cond_with_amount`

---

<a id="e-acc-price-tax-313"></a>

### E-ACC-PRICE-TAX-313 · Near-limit suggestion

`calculation` · trigger `called-by:get_pricing_rules and sorted_by_priority (filter_pricing_rules)` · applies to Pricing Rule · confidence high

Band filtering left no winners and an original candidate has a truthy threshold percentage. Check minimum quantity, minimum amount, maximum quantity and maximum amount in that order. For a truthy limit accept a strict shortfall below minimum or strict excess above maximum within inclusive tolerance. Last qualifying field wins. Display purchase wording for buying, sale otherwise, with target quantity or currency-formatted amount, item and scheme. Return the first candidate’s successful suggestion and item code without applying a benefit.

**Conditions**

- Band filtering left no winners and an original candidate has a truthy threshold percentage.

**Steps**

1. Check minimum quantity, minimum amount, maximum quantity and maximum amount in that order.
2. For a truthy limit accept a strict shortfall below minimum or strict excess above maximum within inclusive tolerance.
3. Last qualifying field wins.
4. Display purchase wording for buying, sale otherwise, with target quantity or currency-formatted amount, item and scheme.
5. Return the first candidate’s successful suggestion and item code without applying a benefit.

**Edge cases**

- The suggestion compares against the stored limits without converting them by the rule's unit of measure, unlike the eligibility test.

**Formula**

Tolerance = integer truncation of limit × `threshold_percentage` × 0.01.

**Evidence** [utils.py L346–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L346-L356) `filter_pricing_rules`; [utils.py L397–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L397-L432) `validate_quantity_and_amount_for_suggestion`

---

<a id="e-acc-price-tax-314"></a>

### E-ACC-PRICE-TAX-314 · Currency and priority reduction

`integration` · trigger `called-by:get_pricing_rules and sorted_by_priority (filter_pricing_rules)` · applies to Pricing Rule · confidence high

Only surviving candidates participate. Currency preference needs multiple candidates. Attach the supplied template only to item-code matches, clearing it otherwise. With several candidates, prefer exact currency matches when any exist, retaining all on no match. Then keep only those at maximum integer priority if that maximum is nonzero.

**Conditions**

- Only surviving candidates participate. Currency preference needs multiple candidates.

**Steps**

1. Attach the supplied template only to item-code matches, clearing it otherwise.
2. With several candidates, prefer exact currency matches when any exist, retaining all on no match.
3. Then keep only those at maximum integer priority if that maximum is nonzero.

**Evidence** [utils.py L358–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L358-L375) `filter_pricing_rules`

**Tests cited** `TestPricingRule.test_pricing_rule_for_variants`, `TestPricingRule.test_pricing_rule_for_different_currency`, `TestPricingRule.test_priority_of_multiple_pricing_rules`

---

<a id="e-acc-price-tax-315"></a>

### E-ACC-PRICE-TAX-315 · Final price conflict

`validation` · trigger `called-by:get_pricing_rules and sorted_by_priority (filter_pricing_rules)` · applies to Pricing Rule · confidence high

Multiple rules remain. Price list preference requires all modes to be Discount Percentage. Prefer exact price list matches if any in the percentage-only case. Return the first survivor for shopping carts or a sole winner. With no survivors return no rule. Outside the shopping cart a remaining tie blocks pricing, lists names and asks for distinct priorities.

**Conditions**

- Multiple rules remain. Price list preference requires all modes to be Discount Percentage.

**Steps**

1. Prefer exact price list matches if any in the percentage-only case.
2. Return the first survivor for shopping carts or a sole winner.
3. With no survivors return no rule.

**Refused when**

- Outside the shopping cart a remaining tie blocks pricing, lists names and asks for distinct priorities.

**Edge cases**

- The candidate query returns one entry per matching child row, so a rule matched through its alternate scope that has several primary rows can appear several times and then tie with itself.

**Open questions**

- The self-tie follows from the query and this check; it was not executed or found in a test.

**Evidence** [utils.py L376–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L376-L394) `filter_pricing_rules`; [utils.py L178–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L178-L191) `_get_pricing_rules`

**Tests cited** `TestPricingRule.test_pricing_rule_for_discount`, `TestPricingRule.test_pricing_rules_with_and_without_apply_multiple`

---

<a id="e-acc-price-tax-316"></a>

### E-ACC-PRICE-TAX-316 · Unit-sensitive quantity limits

`calculation` · trigger `called-by:filter_pricing_rules, get_qty_and_rate_for_other_item, apply_pricing_rule_on_transaction, get_transaction_pricing_rules` · applies to Pricing Rule · confidence high

A candidate is tested against the supplied stock quantity. A rule unit triggers factor lookup. Round quantity and each scaled bound independently to nine decimal places. Use the rule item and unit conversion or one. Require quantity at least the scaled minimum and at most the scaled maximum when maximum is truthy.

**Conditions**

- A candidate is tested against the supplied stock quantity. A rule unit triggers factor lookup.

**Steps**

1. Round quantity and each scaled bound independently to nine decimal places.
2. Use the rule item and unit conversion or one.
3. Require quantity at least the scaled minimum and at most the scaled maximum when maximum is truthy.

**Edge cases**

- Only candidates matched through item code rows carry an `item_code`; for item group, brand or transaction rules the factor lookup gets no item and yields one, so their limits are not unit scaled.

**Formula**

Scaled limit = `flt`(quantity limit × `conversion_factor`, 9).

**Evidence** [utils.py L435–453](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L435-L453) `filter_pricing_rules_for_qty_amount`; [get_item_details.py L1883–1886](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1886) `<module>`; [utils.py L186–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L186-L188) `_get_pricing_rules`

**Tests cited** `TestPricingRule.test_pricing_rule_for_stock_qty`, `TestPricingRule.test_pricing_rule_min_qty_with_conversion_factor_float_precision`, `TestPricingRule.test_pricing_rule_max_qty_in_rule_uom_with_conversion_factor_float_precision`, `TestPricingRule.test_price_list_applies_min_qty_pricing_rule_with_conversion_factor_float_precision`, `TestPricingRule.test_multiple_pricing_rules_with_min_qty`

---

<a id="e-acc-price-tax-317"></a>

### E-ACC-PRICE-TAX-317 · Amount bounds after quantity

`calculation` · trigger `called-by:filter_pricing_rules, get_qty_and_rate_for_other_item, apply_pricing_rule_on_transaction, get_transaction_pricing_rules` · applies to Pricing Rule · confidence high

The quantity passed. Matching units reset the factor only with row arguments. Round the input amount and scaled amount limits independently to nine decimals. Use one for equal rule and transaction units with arguments, otherwise retain the quantity factor. Require the minimum inclusively and the maximum inclusively only when truthy. Keep passing candidates in order.

**Conditions**

- The quantity passed. Matching units reset the factor only with row arguments.

**Steps**

1. Round the input amount and scaled amount limits independently to nine decimals.
2. Use one for equal rule and transaction units with arguments, otherwise retain the quantity factor.
3. Require the minimum inclusively and the maximum inclusively only when truthy.
4. Keep passing candidates in order.

**Formula**

Scaled amount bound = `flt`(amount limit × `conversion_factor`, 9).

**Evidence** [utils.py L435–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L435-L447) `filter_pricing_rules_for_qty_amount`; [utils.py L454–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L454-L469) `filter_pricing_rules_for_qty_amount`

**Tests cited** `TestPricingRule.test_pricing_rule_min_amount_with_conversion_factor_float_precision`, `TestPricingRule.test_min_amount_rule_applied_on_insert`

---

<a id="e-acc-price-tax-318"></a>

### E-ACC-PRICE-TAX-318 · Unit conversion source

`defaulting` · trigger `called-by:filter_pricing_rules_for_qty_amount, get_product_discount_rule` · applies to Pricing Rule · confidence high

A factor is requested for eligibility or gift setup. Use one for missing item, unknown item or stock unit. Otherwise search the item and any variant template with the same stock unit and requested conversion unit, ordering by has-variants ascending and taking one. Without a row consult the general unit conversion. Default a falsy factor to one.

**Conditions**

- A factor is requested for eligibility or gift setup.

**Steps**

1. Use one for missing item, unknown item or stock unit.
2. Otherwise search the item and any variant template with the same stock unit and requested conversion unit, ordering by has-variants ascending and taking one.
3. Without a row consult the general unit conversion.
4. Default a falsy factor to one.

**Evidence** [utils.py L446–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L446-L447) `filter_pricing_rules_for_qty_amount`; [utils.py L900–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L900-L903) `get_product_discount_rule`; [get_item_details.py L1883–1911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1883-L1911) `get_conversion_factor`; [get_item_details.py L1915–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1915-L1915) `get_conversion_factor`

**Tests cited** `TestPricingRule.test_pricing_rule_max_qty_in_rule_uom_with_conversion_factor_float_precision`

---

<a id="e-acc-price-tax-319"></a>

### E-ACC-PRICE-TAX-319 · Uniform rule fields

`validation` · trigger `called-by:none found in the searched applications` · applies to Pricing Rule · confidence high

The caller provides at least one rule and a field sequence. Compare the ordered field values of each subsequent rule against the first. Return false at the first mismatch and true otherwise, including for a single rule.

**Conditions**

- The caller provides at least one rule and a field sequence.

**Porting notes**

- No caller of this helper was found, so it does not influence any selection in the searched code.

**Evidence** [utils.py L472–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L472-L480) `if_all_rules_same`

---

<a id="e-acc-price-tax-320"></a>

### E-ACC-PRICE-TAX-320 · Ordered internal preference

`integration` · trigger `called-by:none found in the searched applications` · applies to Pricing Rule · confidence high

The caller supplies an ordered set of fields. For each truthy argument in that order select exact matches from the original rules. Stop at the first nonempty subset and return it. If none match return the original rules.

**Conditions**

- The caller supplies an ordered set of fields.

**Steps**

1. For each truthy argument in that order select exact matches from the original rules.
2. Stop at the first nonempty subset and return it.
3. If none match return the original rules.

**Porting notes**

- No caller of this helper was found, so it does not influence any selection in the searched code.

**Evidence** [utils.py L483–493](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L483-L493) `apply_internal_priority`

---

<a id="e-acc-price-tax-321"></a>

### E-ACC-PRICE-TAX-321 · Mixed basket values

`calculation` · trigger `called-by:filter_pricing_rules` · applies to Pricing Rule · confidence high

There are scope values and item rows. Include only nonfree matching rows when mixing is enabled. Use the row’s scope or argument fallback. Identify the priced row by supplied child name or, without it, item code. Value it at argument quantity times argument list rate. Value others at their own numeric quantity times their own list rate or argument rate. For each use first truthy numeric row stock quantity, argument stock quantity or argument quantity.

**Conditions**

- There are scope values and item rows. Include only nonfree matching rows when mixing is enabled.

**Steps**

1. Use the row’s scope or argument fallback.
2. Identify the priced row by supplied child name or, without it, item code.
3. Value it at argument quantity times argument list rate.
4. Value others at their own numeric quantity times their own list rate or argument rate.
5. For each use first truthy numeric row stock quantity, argument stock quantity or argument quantity.

**Formula**

Basket amount = sum of included row values. Basket quantity = sum of fallback-adjusted stock quantities.

**Evidence** [utils.py L496–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L496-L513) `get_qty_and_rate_for_mixed_conditions`; [utils.py L524–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L524-L528) `is_row_being_priced`

**Tests cited** `TestPricingRule.test_mixed_conditions_for_item_group`, `TestPricingRule.test_mixed_conditions_does_not_count_free_item`, `TestPricingRule.test_mixed_conditions_with_same_item_in_two_rows`, `TestPricingRule.test_mixed_conditions_values_unnamed_rows_at_their_own_amount`

---

<a id="e-acc-price-tax-322"></a>

### E-ACC-PRICE-TAX-322 · Cumulative basket supplement

`calculation` · trigger `called-by:filter_pricing_rules` · applies to Pricing Rule · confidence high

Scope values and document rows exist, the rule accumulates and historical quantity is truthy. Sum historical quantities and amounts across all returned keys separately. Add both only if the historical quantity sum is nonzero. Return totals and scope values even without history.

**Conditions**

- Scope values and document rows exist, the rule accumulates and historical quantity is truthy.

**Steps**

1. Sum historical quantities and amounts across all returned keys separately.
2. Add both only if the historical quantity sum is nonzero.
3. Return totals and scope values even without history.

**Formula**

Combined totals = basket totals + historical totals when historical quantity is nonzero.

**Evidence** [utils.py L496–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L496-L502) `get_qty_and_rate_for_mixed_conditions`; [utils.py L514–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L514-L521) `get_qty_and_rate_for_mixed_conditions`; [utils.py L557–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L557-L559) `get_qty_amount_data_for_cumulative`

**Tests cited** `TestPricingRule.test_cumulative_pricing_rule`

---

<a id="e-acc-price-tax-323"></a>

### E-ACC-PRICE-TAX-323 · Alternate item qualification

`calculation` · trigger `called-by:filter_pricing_rules` · applies to Pricing Rule · confidence high

The first rule targets another item without mixing and a document is available. Collect primary values, expanding item groups. For each matching row with nonzero quantity, compute stock quantity and value, then filter the remaining candidates using that row. On the first success attach alternate targets to the first candidate and return the survivors. Failed rows narrow the list for subsequent rows. There is no explicit free-row exclusion.

**Conditions**

- The first rule targets another item without mixing and a document is available.

**Steps**

1. Collect primary values, expanding item groups.
2. For each matching row with nonzero quantity, compute stock quantity and value, then filter the remaining candidates using that row.
3. On the first success attach alternate targets to the first candidate and return the survivors.
4. Failed rows narrow the list for subsequent rows.
5. There is no explicit free-row exclusion.

**Edge cases**

- Each row is tested alone, without summing rows or adding history.
- The amount multiplies the stock quantity by a per-transaction-unit price, so it is overstated for a row whose conversion factor exceeds one.

**Formula**

Stock quantity = quantity × (conversion factor or one). Amount = stock quantity × (numeric list rate or numeric row rate).

**Evidence** [utils.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L27-L27) `<module>`; [utils.py L531–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L531-L554) `get_qty_and_rate_for_other_item`

**Tests cited** `TestPricingRule.test_pricing_rule_for_other_items_cond_with_amount`

---

<a id="e-acc-price-tax-324"></a>

### E-ACC-PRICE-TAX-324 · Request-scoped cumulative lookup

`integration` · trigger `called-by:filter_pricing_rules` · applies to Pricing Rule · confidence high

The current row has a truthy normalized scope value. Batch the current and all populated document row values. Request totals keyed by rule, parent type or document type, company, sorted unique values, document name and stringified modification timestamp. Return only the current value’s pair or two zeros. Missing current value returns zeros immediately.

**Conditions**

- The current row has a truthy normalized scope value.

**Steps**

1. Batch the current and all populated document row values.
2. Request totals keyed by rule, parent type or document type, company, sorted unique values, document name and stringified modification timestamp.
3. Return only the current value’s pair or two zeros.
4. Missing current value returns zeros immediately.

**Porting notes**

- Request caching depends on all arguments, including modification time.

**Evidence** [utils.py L562–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L562-L570) `get_cumulative_qty_and_amount_for_row`; [utils.py L573–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L573-L581) `get_cumulative_totals`; [utils.py L584–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L584-L586) `get_cumulative_qty_and_amount`

**Tests cited** `TestPricingRule.test_cumulative_pricing_rule_counts_only_the_customers_sales`, `TestPricingRule.test_cumulative_totals_are_read_once_per_document`

---

<a id="e-acc-price-tax-325"></a>

### E-ACC-PRICE-TAX-325 · Submitted history totals

`calculation` · trigger `called-by:get_cumulative_qty_and_amount` · applies to Pricing Rule · confidence high

Join child items to submitted parents of the chosen transaction type over rule validity. Apply company, warehouse and scope restrictions when specified. Use transaction date when present in metadata, otherwise posting date. Restrict warehouse to itself and descendants ignoring permissions. Apply party conditions and group by normalized scope. Return floating sums of stock quantity and stored amount. Neither transaction identity nor modification time excludes rows from the query.

**Conditions**

- Join child items to submitted parents of the chosen transaction type over rule validity. Apply company, warehouse and scope restrictions when specified.

**Steps**

1. Use transaction date when present in metadata, otherwise posting date.
2. Restrict warehouse to itself and descendants ignoring permissions.
3. Apply party conditions and group by normalized scope.
4. Return floating sums of stock quantity and stored amount.
5. Neither transaction identity nor modification time excludes rows from the query.

**Edge cases**

- The full rule validity window is used even on a backdated transaction.

**Formula**

Per key totals = sum of `stock_qty` and sum of `amount`.

**Evidence** [utils.py L584–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L584-L614) `get_cumulative_qty_and_amount`; [warehouse.py L360–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/warehouse/warehouse.py#L360-L364) `get_child_warehouses`

**Tests cited** `TestPricingRule.test_cumulative_pricing_rule`, `TestPricingRule.test_cumulative_pricing_rule_counts_only_the_customers_sales`, `TestPricingRule.test_cumulative_totals_are_read_once_per_document`

---

<a id="e-acc-price-tax-326"></a>

### E-ACC-PRICE-TAX-326 · Historical party scope

`integration` · trigger `called-by:get_cumulative_qty_and_amount` · applies to Pricing Rule · confidence high

The rule specifies applicability and the parent metadata supports the mapped field. Map customer, customer group, territory, sales partner, supplier and supplier group to their normalized fields. Map campaign to `utm_campaign` and quotation customer to `party_name`. Require membership in the selected value plus descendants for customer group, supplier group and territory, ignoring permissions and caching by request. Otherwise use the exact value. Skip missing dimensions or unsupported fields.

**Conditions**

- The rule specifies applicability and the parent metadata supports the mapped field.

**Steps**

1. Map customer, customer group, territory, sales partner, supplier and supplier group to their normalized fields.
2. Map campaign to `utm_campaign` and quotation customer to `party_name`.
3. Require membership in the selected value plus descendants for customer group, supplier group and territory, ignoring permissions and caching by request.
4. Otherwise use the exact value.
5. Skip missing dimensions or unsupported fields.

**Evidence** [utils.py L29–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L29-L37) `<module>`; [utils.py L617–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L617-L629) `filter_cumulative_query_by_applicable_for`; [utils.py L633–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L633-L637) `get_applicable_for_values`

**Tests cited** `TestPricingRule.test_cumulative_pricing_rule_counts_only_the_customers_sales`, `TestPricingRule.test_cumulative_totals_are_read_once_per_document`

---

<a id="e-acc-price-tax-327"></a>

### E-ACC-PRICE-TAX-327 · Header pricing candidates

`integration` · trigger `validate` · applies to Pricing Rule · confidence high

The document is not a Material Request and does not set `ignore_pricing_rule`. Rules must be enabled and scoped to Transaction. Apply shared context filters and require an unrestricted list or the selling list, falling back to buying then blank. Save original grand total and previous rule ownership. Filter by total quantity and total, then expression. Remove unmatched gifts before applying benefits. No priority order is requested.

**Conditions**

- The document is not a Material Request and does not set `ignore_pricing_rule`. Rules must be enabled and scoped to Transaction.

**Steps**

1. Apply shared context filters and require an unrestricted list or the selling list, falling back to buying then blank.
2. Save original grand total and previous rule ownership.
3. Filter by total quantity and total, then expression.
4. Remove unmatched gifts before applying benefits.
5. No priority order is requested.

**Evidence** [utils.py L640–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L640-L665) `apply_pricing_rule_on_transaction`; [accounts_controller.py L397–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L397-L398) `AccountsController.validate`

**Tests cited** `TestPricingRule.test_pricing_rule_for_transaction`, `TestPricingRule.test_pricing_rule_for_transaction_with_condition`, `TestPricingRule.test_transaction_rule_for_another_price_list_is_not_applied`

---

<a id="e-acc-price-tax-328"></a>

### E-ACC-PRICE-TAX-328 · Header price eligibility

`validation` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

A Price candidate must either be unrestricted by coupon or match the document coupon’s linked rule. Try additional percentage before amount, skipping zero rule values. For a validation-only rule with a non-null current value below the rule value issue an advisory and skip that field. Equal, higher or null current values still enter assignment.

**Conditions**

- A Price candidate must either be unrestricted by coupon or match the document coupon’s linked rule.

**Steps**

1. Try additional percentage before amount, skipping zero rule values.
2. For a validation-only rule with a non-null current value below the rule value issue an advisory and skip that field.
3. Equal, higher or null current values still enter assignment.

**Edge cases**

- The advisory does not block the invoice.

**Evidence** [utils.py L667–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L667-L686) `apply_pricing_rule_on_transaction`; [utils.py L724–728](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L724-L728) `is_coupon_of_pricing_rule`

**Tests cited** `TestPricingRule.test_coupon_transaction_discount_without_tracking`, `TestPricingRule.test_coupon_based_transaction_rule_keeps_manual_discount`

---

<a id="e-acc-price-tax-329"></a>

### E-ACC-PRICE-TAX-329 · Assign header benefits

`state` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

The price rule passes coupon checks and the truthy benefit field passes its validation gate. Set the discount basis if specified, overwrite the corresponding header value and record the field and rule. A coupon success stops further fields. If a prior rule owned the discount and anything was set, zero the other unset fields. Recalculate taxes and totals for the processed price rule even without assignment. A successful coupon ends the candidate loop. Candidates are processed in the order returned by the query, with no priority or conflict check and no currency comparison, so a later rule overwrites an earlier one.

**Conditions**

- The price rule passes coupon checks and the truthy benefit field passes its validation gate.

**Steps**

1. Set the discount basis if specified, overwrite the corresponding header value and record the field and rule.
2. A coupon success stops further fields.
3. If a prior rule owned the discount and anything was set, zero the other unset fields.
4. Recalculate taxes and totals for the processed price rule even without assignment.
5. A successful coupon ends the candidate loop.

**Edge cases**

- A fixed `discount_amount` from a rule in another currency is written to the document unconverted.

**Evidence** [utils.py L667–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L667-L680) `apply_pricing_rule_on_transaction`; [utils.py L687–706](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L687-L706) `apply_pricing_rule_on_transaction`; [utils.py L645–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L645-L665) `apply_pricing_rule_on_transaction`

**Tests cited** `TestPricingRule.test_transaction_discount_replaced_by_another_pricing_rule`, `TestPricingRule.test_coupon_based_transaction_rule_keeps_manual_discount`

---

<a id="e-acc-price-tax-330"></a>

### E-ACC-PRICE-TAX-330 · Transaction gifts

`state` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

The current candidate is Product. Prepare gift data using the document type and no item arguments, merge gifts, fill missing values and recalculate taxes and totals. This branch has no price-branch coupon check or applied-name append. Neither `coupon_code_based` nor `validate_applied_rule` is checked for a Product candidate, so a coupon gift or a validation-only gift is added automatically when the quantity, amount and condition tests pass.

**Conditions**

- The current candidate is Product.

**Evidence** [utils.py L707–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L707-L712) `apply_pricing_rule_on_transaction`; [utils.py L660–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L660-L668) `apply_pricing_rule_on_transaction`; [utils.py L669–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L669-L669) `apply_pricing_rule_on_transaction`; [utils.py L682–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L682-L682) `apply_pricing_rule_on_transaction`

**Tests cited** `TestPricingRule.test_pricing_rule_for_transaction`, `TestPricingRule.test_pricing_rule_for_transaction_with_condition`, `TestPricingRule.test_saved_recursive_product_rule_on_transaction_does_not_break_invoice`

---

<a id="e-acc-price-tax-331"></a>

### E-ACC-PRICE-TAX-331 · Header reconciliation

`state` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

A prior tracked discount is owned only when unchanged by the user. Schedule validation requires a numeric grand total difference. If no price rule applied, remove the unchanged rule-owned discount. Always replace transaction tracking with applied names. Revalidate all document schedules only when final and initial grand totals differ.

**Conditions**

- A prior tracked discount is owned only when unchanged by the user. Schedule validation requires a numeric grand total difference.

**Steps**

1. If no price rule applied, remove the unchanged rule-owned discount.
2. Always replace transaction tracking with applied names.
3. Revalidate all document schedules only when final and initial grand totals differ.

**Evidence** [utils.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L656-L659) `apply_pricing_rule_on_transaction`; [utils.py L714–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L714-L721) `apply_pricing_rule_on_transaction`

**Tests cited** `TestPricingRule.test_transaction_discount_removed_when_pricing_rule_is_not_applicable`, `TestPricingRule.test_payment_schedule_updated_on_transaction_discount_removal`, `TestPricingRule.test_manual_transaction_discount_retained_with_expired_pricing_rule`

---

<a id="e-acc-price-tax-332"></a>

### E-ACC-PRICE-TAX-332 · Header tracking recovery

`integration` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

A document may have a previous saved version. Union nonempty rule names with neither item nor child reference from both current and previous tables. Return that set immediately if populated, if no prior document or prior coupon exists, if coupon is unchanged or if the old document ignored rules.

**Conditions**

- A document may have a previous saved version.

**Evidence** [utils.py L731–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L731-L748) `get_transaction_pricing_rules`

**Tests cited** `TestPricingRule.test_coupon_transaction_discount_without_tracking`, `TestPricingRule.test_transaction_discount_replaced_by_another_pricing_rule`

---

<a id="e-acc-price-tax-333"></a>

### E-ACC-PRICE-TAX-333 · Infer untracked coupon benefit

`integration` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

Tracking is empty, a saved coupon changed or disappeared and the prior document did not ignore rules. Look up the old coupon’s enabled transaction Price rule marked for coupon use. Apply shared conditions, quantity and amount and expression tests to the saved document. Prefer a truthy percentage over amount. Recover the name only when discount is nonzero, basis agrees and saved field equals the discount rounded to that field’s precision. Otherwise leave the set empty.

**Conditions**

- Tracking is empty, a saved coupon changed or disappeared and the prior document did not ignore rules.

**Steps**

1. Look up the old coupon’s enabled transaction Price rule marked for coupon use.
2. Apply shared conditions, quantity and amount and expression tests to the saved document.
3. Prefer a truthy percentage over amount.
4. Recover the name only when discount is nonzero, basis agrees and saved field equals the discount rounded to that field’s precision.
5. Otherwise leave the set empty.

**Evidence** [utils.py L740–772](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L740-L772) `get_transaction_pricing_rules`

**Tests cited** `TestPricingRule.test_coupon_transaction_discount_without_tracking`

---

<a id="e-acc-price-tax-334"></a>

### E-ACC-PRICE-TAX-334 · Rewrite transaction tracking

`state` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

The document has the pricing rules field. Keep only rows with item or child references. Append one applied row per distinct supplied name in first occurrence order. Skip unsupported documents.

**Conditions**

- The document has the pricing rules field.

**Steps**

1. Keep only rows with item or child references.
2. Append one applied row per distinct supplied name in first occurrence order.
3. Skip unsupported documents.

**Evidence** [utils.py L775–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L775-L785) `set_transaction_pricing_rules`

**Tests cited** `TestPricingRule.test_transaction_discount_replaced_by_another_pricing_rule`

---

<a id="e-acc-price-tax-335"></a>

### E-ACC-PRICE-TAX-335 · Manual discount detection

`validation` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

A saved document exists. Treat any numeric percentage change as manual. With unchanged percentage compare numeric amounts only when current percentage is falsy. New documents return false.

**Conditions**

- A saved document exists.

**Steps**

1. Treat any numeric percentage change as manual.
2. With unchanged percentage compare numeric amounts only when current percentage is falsy.
3. New documents return false.

**Evidence** [utils.py L788–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L788-L799) `is_transaction_discount_changed`

**Tests cited** `TestPricingRule.test_manual_transaction_discount_retained_with_expired_pricing_rule`, `TestPricingRule.test_coupon_based_transaction_rule_keeps_manual_discount`

---

<a id="e-acc-price-tax-336"></a>

### E-ACC-PRICE-TAX-336 · Clear expired header discount

`state` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

At least one existing percentage or amount converts to nonzero and removal was requested. Zero both fields and recalculate taxes and totals. Show an orange removal notice with links sorted by rule name. When both fields are already zero do nothing.

**Conditions**

- At least one existing percentage or amount converts to nonzero and removal was requested.

**Steps**

1. Zero both fields and recalculate taxes and totals.
2. Show an orange removal notice with links sorted by rule name.
3. When both fields are already zero do nothing.

**Evidence** [utils.py L802–817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L802-L817) `remove_transaction_discount`

**Tests cited** `TestPricingRule.test_transaction_discount_removed_when_pricing_rule_is_not_applicable`, `TestPricingRule.test_payment_schedule_updated_on_transaction_discount_removal`

---

<a id="e-acc-price-tax-337"></a>

### E-ACC-PRICE-TAX-337 · Prune obsolete transaction gifts

`state` · trigger `validate of transactions, through apply_pricing_rule_on_transaction (guards in E-ACC-PRICE-TAX-327)` · applies to Pricing Rule · confidence high

Free rows have rule references outside the matched set. Query only unmatched names whose rule scope is Transaction. Remove free rows tied to those names while retaining item-rule gifts and untracked rows. Skip the query if all references match.

**Conditions**

- Free rows have rule references outside the matched set.

**Steps**

1. Query only unmatched names whose rule scope is Transaction.
2. Remove free rows tied to those names while retaining item-rule gifts and untracked rows.
3. Skip the query if all references match.

**Evidence** [utils.py L820–836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L820-L836) `remove_free_item`

**Tests cited** `TestPricingRule.test_free_item_of_unmatched_transaction_rule_is_removed`, `TestPricingRule.test_unmatched_transaction_rule_keeps_free_item_of_item_rule`

---

<a id="e-acc-price-tax-338"></a>

### E-ACC-PRICE-TAX-338 · Read saved pricing identifiers

`integration` · trigger `called-by:pricing selection and reset, set_missing_item_details, the validation-only price warning and the item rate calculation` · applies to Pricing Rule · confidence high

The pricing reference may be empty, serialized or comma separated. Return an empty list for a falsy reference. Decode JSON only when the first character is an opening square bracket. Otherwise split at commas without stripping whitespace.

**Conditions**

- The pricing reference may be empty, serialized or comma separated.

**Steps**

1. Return an empty list for a falsy reference.
2. Decode JSON only when the first character is an opening square bracket.
3. Otherwise split at commas without stripping whitespace.

**Evidence** [utils.py L839–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L839-L846) `get_applied_pricing_rules`

**Tests cited** `TestPricingRule.test_typed_rate_stays_when_no_pricing_rule_is_applied`

---

<a id="e-acc-price-tax-339"></a>

### E-ACC-PRICE-TAX-339 · Gift defaults

`defaulting` · trigger `called-by:get_pricing_rule_for_item, apply_pricing_rule_on_transaction` · applies to Pricing Rule · confidence high

A product discount is evaluated. Same-item substitution requires nontransaction scope. Start with the explicit gift. For same-item use the result item code or argument code. Default falsy free quantity to one. Transaction rules keep the explicit gift.

**Conditions**

- A product discount is evaluated. Same-item substitution requires nontransaction scope.

**Steps**

1. Start with the explicit gift.
2. For same-item use the result item code or argument code.
3. Default falsy free quantity to one.
4. Transaction rules keep the explicit gift.

**Refused when**

- When no gift code results, stop and identify the rule that needs a gift.

**Evidence** [utils.py L849–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L849-L861) `get_product_discount_rule`

**Tests cited** `TestPricingRule.test_pricing_rule_for_product_discount_on_same_item`, `TestPricingRule.test_pricing_rule_for_product_discount_on_different_item`, `TestPricingRule.test_saved_recursive_product_rule_on_transaction_does_not_break_invoice`

---

<a id="e-acc-price-tax-340"></a>

### E-ACC-PRICE-TAX-340 · Recursive gift quantity

`calculation` · trigger `called-by:get_pricing_rule_for_item, apply_pricing_rule_on_transaction` · applies to Pricing Rule · confidence high

The rule is recursive and nontransactional. Scaling requires positive net quantity. Sum quantities of nonfree rows matching both argument item and pricing references, then subtract the recursion offset. For positive remainder multiply the base gift by the remainder divided by the interval, flooring the interval count first only when rounding is enabled. Add one base gift if the nonzero offset equals minimum quantity. Otherwise a nonpositive remainder leaves the initial gift intact. Suppress a zero final gift.

**Conditions**

- The rule is recursive and nontransactional. Scaling requires positive net quantity.

**Steps**

1. Sum quantities of nonfree rows matching both argument item and pricing references, then subtract the recursion offset.
2. For positive remainder multiply the base gift by the remainder divided by the interval, flooring the interval count first only when rounding is enabled.
3. Add one base gift if the nonzero offset equals minimum quantity.
4. Otherwise a nonpositive remainder leaves the initial gift intact.
5. Suppress a zero final gift.

**Edge cases**

- For item group or brand rules only rows with the same `item_code` as the current row are summed.
- This path reads the document's item rows, so it needs a document to be supplied.

**Formula**

Unrounded quantity = remainder × base gift ÷ interval. Rounded quantity = floor(remainder ÷ interval) × base gift, before the offset bonus.

**Evidence** [utils.py L861–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L861-L884) `get_product_discount_rule`

**Tests cited** `TestPricingRule.test_pricing_rule_for_product_free_item_rounded_qty_and_recursion`, `TestPricingRule.test_pricing_rule_for_product_free_item_round_free_qty`, `TestPricingRule.test_free_qty_with_apply_recursion_over`, `TestPricingRule.test_free_qty_with_apply_recursion_over_below_min_qty`, `TestPricingRule.test_saved_recursive_product_rule_on_transaction_does_not_break_invoice`

---

<a id="e-acc-price-tax-341"></a>

### E-ACC-PRICE-TAX-341 · Gift line payload

`defaulting` · trigger `called-by:get_pricing_rule_for_item, apply_pricing_rule_on_transaction` · applies to Pricing Rule · confidence high

Calculated gift quantity is truthy. Mark the row free and set item, quantity, rule name and both rate fields from gift price or zero. Copy cached item name, description and stock unit. Prefer configured gift unit to stock unit and look up its factor with default one. Purchase orders get schedule date and sales orders delivery date from the document or today when no document exists. Append to the result gifts.

**Conditions**

- Calculated gift quantity is truthy.

**Steps**

1. Mark the row free and set item, quantity, rule name and both rate fields from gift price or zero.
2. Copy cached item name, description and stock unit.
3. Prefer configured gift unit to stock unit and look up its factor with default one.
4. Purchase orders get schedule date and sales orders delivery date from the document or today when no document exists.
5. Append to the result gifts.

**Edge cases**

- `free_item_rate` is copied as a plain number, without converting it to the document currency.

**Evidence** [utils.py L886–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L886-L911) `get_product_discount_rule`

**Tests cited** `TestPricingRule.test_pricing_rule_for_product_discount_on_same_item`, `TestPricingRule.test_pricing_rule_for_product_discount_on_different_item`, `TestPricingRule.test_pricing_rule_for_transaction`

---

<a id="e-acc-price-tax-342"></a>

### E-ACC-PRICE-TAX-342 · Merge gifts by item and rule

`state` · trigger `called-by:apply_pricing_rule_on_items, apply_pricing_rule_on_transaction` · applies to Pricing Rule · confidence high

Gift data is present. Appending a missing gift requires a new document or enforced quantity. Key incoming gifts by item and rule, keeping the last payload per pair. Update the first matching existing free row while preserving name text and description, then consume the pair. Append remaining entries unless an existing document’s rule waives enforcement. Leave unmatched existing rows alone. Existing free rows are overwritten even on a saved document whose rule does not enforce the gift quantity; `dont_enforce_free_item_qty` only prevents re-adding a missing row.

**Conditions**

- Gift data is present. Appending a missing gift requires a new document or enforced quantity.

**Steps**

1. Key incoming gifts by item and rule, keeping the last payload per pair.
2. Update the first matching existing free row while preserving name text and description, then consume the pair.
3. Append remaining entries unless an existing document’s rule waives enforcement.
4. Leave unmatched existing rows alone.

**Evidence** [utils.py L914–933](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L914-L933) `apply_pricing_rule_for_free_items`

**Tests cited** `TestPricingRule.test_dont_enforce_free_item_qty`

---

<a id="e-acc-price-tax-343"></a>

### E-ACC-PRICE-TAX-343 · Scope expansion

`integration` · trigger `called-by:get_pricing_rule_for_item, reset_pricing_rule_details, get_qty_and_rate_for_mixed_conditions, get_qty_and_rate_for_other_item` · applies to Pricing Rule · confidence high

Alternate lookup requires both a configured alternate scope and the caller’s other-items flag. For alternate lookup return the single normalized alternate field value. Otherwise collect primary child values and expand item groups to themselves and descendants using inclusive nested-set bounds. Deduplicate without preserving order.

**Conditions**

- Alternate lookup requires both a configured alternate scope and the caller’s other-items flag.

**Steps**

1. For alternate lookup return the single normalized alternate field value.
2. Otherwise collect primary child values and expand item groups to themselves and descendants using inclusive nested-set bounds.
3. Deduplicate without preserving order.

**Evidence** [utils.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L27-L27) `<module>`; [utils.py L936–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L936-L952) `get_pricing_rule_items`; [item_group.py L77–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L77-L87) `get_child_item_groups`

**Tests cited** `TestPricingRule.test_mixed_conditions_for_item_group`, `TestPricingRule.test_pricing_rule_for_other_items_cond_with_amount`

---

<a id="e-acc-price-tax-344"></a>

### E-ACC-PRICE-TAX-344 · Gift card customer match

`validation` · trigger `validate of Quotation, Sales Order, Sales Invoice and POS Invoice` · applies to Coupon Code · confidence high

The loaded coupon is a Gift Card. Compare the stored customer with the supplied one exactly. Promotional coupons bypass customer matching. Refuse a different customer as ineligible for the gift card.

**Conditions**

- The loaded coupon is a Gift Card.

**Refused when**

- Refuse a different customer as ineligible for the gift card.

**Evidence** [utils.py L955–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L955-L958) `validate_coupon_code`

**Tests cited** `TestCouponCode.test_gift_card_customer`

---

<a id="e-acc-price-tax-345"></a>

### E-ACC-PRICE-TAX-345 · Redemption validity today

`validation` · trigger `validate of Quotation, Sales Order, Sales Invoice and POS Invoice` · applies to Coupon Code · confidence high

Each date check requires its endpoint and capacity checking requires a truthy maximum. Compare with today, independent of transaction posting date. Accept both boundary days. Check start, then expiry, then availability. A zero maximum imposes no use limit.

**Conditions**

- Each date check requires its endpoint and capacity checking requires a truthy maximum.

**Steps**

1. Compare with today, independent of transaction posting date.
2. Accept both boundary days.
3. Check start, then expiry, then availability.
4. A zero maximum imposes no use limit.

**Refused when**

- Refuse a future start because redemption has not opened.
- Refuse an end before today because the coupon has expired.
- Refuse usage at or above a truthy maximum because no uses remain.

**Evidence** [utils.py L960–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L960-L965) `validate_coupon_code`

**Tests cited** `TestCouponCode.test_quotation_coupon_validity`, `TestCouponCode.test_coupon_without_max_use`

---

<a id="e-acc-price-tax-346"></a>

### E-ACC-PRICE-TAX-346 · Consume one use

`state` · trigger `on_submit of Sales Order, Sales Invoice and POS Invoice` · applies to Coupon Code · confidence high

When the coupon operation is `used`, the system increments its stored usage by one if the maximum is unset or the current count is strictly below it. The save bypasses permission checks. At or above a nonzero maximum, the operation fails and reports the coupon code and current count without incrementing it.

**Conditions**

- The loaded coupon is truthy and operation is `used`.

**Steps**

1. When the coupon operation is `used`, the system increments its stored usage by one if the maximum is unset or the current count is strictly below it.
2. The save bypasses permission checks.
3. At or above a nonzero maximum, the operation fails and reports the coupon code and current count without incrementing it.

**Refused when**

- Reject exhaustion and identify the code and number already used.

**Edge cases**

- Saving the coupon runs the Coupon Code's own validation again (see [E-ACC-PRICE-TAX-134](/kb/rules/e-acc-price-tax-2/#e-acc-price-tax-134) and the related coupon rules).

**Porting notes**

- The read and increment have no explicit row lock here.
- The coupon update reads a document and saves a revised count. The routine does not request a row lock or an atomic conditional increment.

**Evidence** [utils.py L968–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L968-L983) `update_coupon_code_count`; [pos_invoice.py L271–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L271-L271) `POSInvoice.on_submit`

**Tests cited** `TestCouponCode.test_sales_order_with_coupon_code`, `TestCouponCode.test_invoice_from_order_consumes_coupon_once`, `TestCouponCode.test_coupon_without_max_use`

---

<a id="e-acc-price-tax-347"></a>

### E-ACC-PRICE-TAX-347 · Restore coupon capacity

`state` · trigger `on_cancel of Sales Order, Sales Invoice and POS Invoice` · applies to Coupon Code · confidence high

Operation is `cancelled` and stored usage is positive. Decrement usage by one and save ignoring permissions. Leave zero or negative usage unchanged. Other unrecognized operations also leave the count intact.

**Conditions**

- Operation is `cancelled` and stored usage is positive.

**Steps**

1. Decrement usage by one and save ignoring permissions.
2. Leave zero or negative usage unchanged.
3. Other unrecognized operations also leave the count intact.

**Porting notes**

- The coupon update reads a document and saves a revised count. The routine does not request a row lock or an atomic conditional increment.

**Evidence** [utils.py L968–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L968-L971) `update_coupon_code_count`; [utils.py L984–987](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L984-L987) `update_coupon_code_count`; [pos_invoice.py L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L317-L317) `POSInvoice.on_cancel`

**Tests cited** `TestCouponCode.test_invoice_from_order_consumes_coupon_once`, `TestCouponCode.test_order_without_coupon_does_not_exempt_invoice`, `TestCouponCode.test_credit_note_does_not_consume_coupon_again`

---

<a id="e-acc-price-tax-348"></a>

### E-ACC-PRICE-TAX-348 · Coupon validation callers

`integration` · trigger `validate` · applies to Quotation, Sales Order, Sales Invoice · confidence high

A coupon is linked and for invoices the use-count predicate is true. Validate quotations using the customer resolved from party type and name. Orders and eligible invoices pass the document customer. Without a qualifying coupon skip validation. A POS Invoice validates the coupon with its customer under the same use-count predicate. A Sales Order validates whenever it has a coupon, with no use-count predicate.

**Conditions**

- A coupon is linked and for invoices the use-count predicate is true.

**Steps**

1. Validate quotations using the customer resolved from party type and name.
2. Orders and eligible invoices pass the document customer.
3. Without a qualifying coupon skip validation.

**Evidence** [utils.py L955–956](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L955-L956) `validate_coupon_code`; [sales_order.py L315–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L315-L316) `SalesOrder.validate`; [quotation.py L155–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L155-L157) `Quotation.validate`; [sales_invoice.py L382–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L382-L383) `SalesInvoice.validate`; [pos_invoice.py L240–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L240-L241) `POSInvoice.validate`

**Tests cited** `TestCouponCode.test_gift_card_customer`, `TestCouponCode.test_quotation_coupon_validity`, `TestCouponCode.test_sales_order_with_coupon_code`, `TestCouponCode.test_invoice_from_order_consumes_coupon_once`

---

<a id="e-acc-price-tax-349"></a>

### E-ACC-PRICE-TAX-349 · Count order and invoice events

`integration` · trigger `on_submit` · applies to Sales Order, Sales Invoice · confidence high

A coupon is present and for invoices the usage predicate passes. Sales orders and eligible sales invoices request consumption on submission and restoration on cancellation. Ineligible invoices skip both requests. POS Invoices follow the same submit and cancel requests under the same predicate. Quotations never consume a use.

**Conditions**

- A coupon is present and for invoices the usage predicate passes.

**Edge cases**

- [E-ACC-PRICE-TAX-350](/kb/rules/e-acc-price-tax-3/#e-acc-price-tax-350) specifies which invoices are exempt on both events.

**Evidence** [utils.py L968–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L968-L971) `update_coupon_code_count`; [sales_order.py L614–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L614-L617) `SalesOrder.on_submit`; [sales_order.py L657–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L657-L660) `SalesOrder.on_cancel`; [sales_invoice.py L636–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L636-L637) `SalesInvoice.on_submit`; [sales_invoice.py L769–770](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L769-L770) `SalesInvoice.on_cancel`; [pos_invoice.py L268–271](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L268-L271) `POSInvoice.on_submit`; [pos_invoice.py L314–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pos_invoice/pos_invoice.py#L314-L317) `POSInvoice.on_cancel`

**Tests cited** `TestCouponCode.test_sales_order_with_coupon_code`, `TestCouponCode.test_invoice_from_order_consumes_coupon_once`, `TestCouponCode.test_credit_note_does_not_consume_coupon_again`, `TestCouponCode.test_multiple_coupons_for_one_pricing_rule`

---

<a id="e-acc-price-tax-350"></a>

### E-ACC-PRICE-TAX-350 · Invoice duplicate-use exemption

`validation` · trigger `validate` · applies to Quotation, Sales Order, Sales Invoice · confidence high

A coupon-bearing invoice is evaluated for validation, submission or cancellation. Exclude returns, debit notes and consolidated Sales Invoices. Otherwise count empty invoices or any missing order or detail reference. For fully referenced rows match each detail to its submitted order with identical coupon, customer and company. Count the invoice if any detail does not map to the claimed order. Fully matched partial invoices are exempt.

**Conditions**

- A coupon-bearing invoice is evaluated for validation, submission or cancellation.

**Steps**

1. Exclude returns, debit notes and consolidated Sales Invoices.
2. Otherwise count empty invoices or any missing order or detail reference.
3. For fully referenced rows match each detail to its submitted order with identical coupon, customer and company.
4. Count the invoice if any detail does not map to the claimed order.
5. Fully matched partial invoices are exempt.

**Evidence** [utils.py L968–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L968-L971) `update_coupon_code_count`; [sales_invoice.py L2805–2836](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2805-L2836) `SalesInvoice.counts_coupon_use`

**Tests cited** `TestCouponCode.test_invoice_from_order_consumes_coupon_once`, `TestCouponCode.test_partial_invoices_do_not_consume_coupon_again`, `TestCouponCode.test_new_invoice_items_cannot_reuse_exhausted_order_coupon`, `TestCouponCode.test_mismatched_order_detail_cannot_reuse_exhausted_coupon`, `TestCouponCode.test_mixed_orders_cannot_reuse_exhausted_coupon`, `TestCouponCode.test_order_without_coupon_does_not_exempt_invoice`

---

<a id="e-acc-price-tax-351"></a>

### E-ACC-PRICE-TAX-351 · Invoice point award

`calculation` · trigger `on_submit` · applies to Sales Invoice, Loyalty Point Entry · confidence high

The invoice has a loyalty program, is neither a return nor consolidated, and leaves `dont_create_loyalty_points` off. The posting date must be on or after the program start and no later than any end date. Deduct integer-converted redemption value from floating grand total. Include expired entries when selecting the tier with that current amount at posting. Deduct the absolute sum of submitted linked return totals for earning only. Divide by the tier factor or one, truncating toward zero.

**Conditions**

- The invoice has a loyalty program, is neither a return nor consolidated, and leaves `dont_create_loyalty_points` off. The posting date must be on or after the program start and no later than any end date.

**Steps**

1. Deduct integer-converted redemption value from floating grand total.
2. Include expired entries when selecting the tier with that current amount at posting.
3. Deduct the absolute sum of submitted linked return totals for earning only.
4. Divide by the tier factor or one, truncating toward zero.

**Formula**

Points = truncate((grand total − truncate(redemption) − absolute returned total) ÷ effective collection factor).

**Evidence** [loyalty_program.py L89–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L89-L106) `get_loyalty_program_details_with_points`; [sales_invoice.py L639–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L639-L646) `SalesInvoice.on_submit`; [sales_invoice.py L2673–2691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2673-L2691) `SalesInvoice.make_loyalty_point_entry`; [sales_invoice.py L2750–2760](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2750-L2760) `SalesInvoice.get_returned_amount`; [data.py L1183–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1183-L1192) `cint`

**Tests cited** `TestLoyaltyProgram.test_loyalty_points_earned_single_tier`, `TestLoyaltyProgram.test_loyalty_points_earned_multiple_tier`, `TestLoyaltyProgram.test_sales_invoice_return`, `TestLoyaltyPointEntry.test_add_loyalty_points`

---

<a id="e-acc-price-tax-352"></a>

### E-ACC-PRICE-TAX-352 · Save earning and customer tier

`state` · trigger `called-by:make_loyalty_point_entry` · applies to Sales Invoice, Loyalty Point Entry · confidence high

Program details exist and posting falls in the inclusive program period. Save the earning with company, customer, invoice identity, program, selected tier, points, eligible spending and posting date, bypassing permissions. Expiry is posting plus the duration in days or 9999-12-31 for falsy duration. Refresh the customer tier directly from a fresh program balance including expired entries without an explicit cutoff.

**Conditions**

- Program details exist and posting falls in the inclusive program period.

**Steps**

1. Save the earning with company, customer, invoice identity, program, selected tier, points, eligible spending and posting date, bypassing permissions.
2. Expiry is posting plus the duration in days or 9999-12-31 for falsy duration.
3. Refresh the customer tier directly from a fresh program balance including expired entries without an explicit cutoff.

**Evidence** [loyalty_program.py L89–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L89-L106) `get_loyalty_program_details_with_points`; [sales_invoice.py L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L95-L95) `<module>`; [sales_invoice.py L2685–2712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2685-L2712) `SalesInvoice.make_loyalty_point_entry`; [sales_invoice.py L2740–2748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2740-L2748) `SalesInvoice.set_loyalty_program_tier`

**Tests cited** `TestLoyaltyProgram.test_loyalty_points_earned_single_tier`, `TestLoyaltyProgram.test_loyalty_points_earned_multiple_tier`, `TestLoyaltyProgram.test_points_never_expire_when_expiry_duration_is_zero`, `TestLoyaltyPointEntry.test_add_loyalty_points`

---

<a id="e-acc-price-tax-353"></a>

### E-ACC-PRICE-TAX-353 · Spend point lots

`state` · trigger `on_submit` · applies to Sales Invoice, Loyalty Point Entry · confidence high

Redemption is enabled on a nonconsolidated invoice with points. Process positive lots by expiry from the posting cutoff, skipping this invoice. Subtract the signed sum of prior negative redemptions from each lot and take the lesser of that result and remaining demand. Save negative points per lot without permission checks, referencing the lot with its tier and expiry and this invoice’s identity, grand total and posting date. Reduce demand and stop below one point.

**Conditions**

- Redemption is enabled on a nonconsolidated invoice with points.

**Steps**

1. Process positive lots by expiry from the posting cutoff, skipping this invoice.
2. Subtract the signed sum of prior negative redemptions from each lot and take the lesser of that result and remaining demand.
3. Save negative points per lot without permission checks, referencing the lot with its tier and expiry and this invoice’s identity, grand total and posting date.
4. Reduce demand and stop below one point.

**Edge cases**

- Subtracting a negative redemption increases computed availability. Preserve that sign when checking compatibility.
- If the lots run out before the requested points are covered, no error is raised here and the remainder is simply not recorded.

**Formula**

Redeemed points per lot = min(positive lot points − signed sum of prior redemptions, points still requested). The entry records the negative of that quantity.

**Evidence** [loyalty_point_entry.py L38–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L38-L52) `get_loyalty_point_entries`; [loyalty_point_entry.py L55–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_point_entry/loyalty_point_entry.py#L55-L66) `get_redemption_details`; [sales_invoice.py L651–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L651-L652) `SalesInvoice.on_submit`; [sales_invoice.py L2763–2803](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2763-L2803) `SalesInvoice.apply_loyalty_points`

**Tests cited** `TestLoyaltyPointEntry.test_redeem_loyalty_points`, `TestLoyaltyProgram.test_loyalty_points_earned_single_tier`

---

<a id="e-acc-price-tax-354"></a>

### E-ACC-PRICE-TAX-354 · Cancel or rebuild earned points

`state` · trigger `on_cancel` · applies to Sales Invoice, Loyalty Point Entry · confidence high

A nonconsolidated invoice has a program. Returns also require an original invoice. On ordinary cancellation remove invoice point entries. Both submission and cancellation of a linked return delete and recreate earnings on the original invoice. Deletion skips empty results and checks redemptions against only the first entry found. Otherwise delete all entries by invoice name and refresh the customer tier.

**Conditions**

- A nonconsolidated invoice has a program. Returns also require an original invoice.

**Steps**

1. On ordinary cancellation remove invoice point entries.
2. Both submission and cancellation of a linked return delete and recreate earnings on the original invoice.
3. Deletion skips empty results and checks redemptions against only the first entry found.
4. Otherwise delete all entries by invoice name and refresh the customer tier.

**Refused when**

- If the first entry was redeemed, block deletion and identify the redeeming invoices to cancel first.

**Porting notes**

- The first redemption check has no explicit sort. The bulk deletion uses invoice name alone.

**Evidence** [loyalty_program.py L89–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L89-L106) `get_loyalty_program_details_with_points`; [sales_invoice.py L647–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L647-L650) `SalesInvoice.on_submit`; [sales_invoice.py L775–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L775-L780) `SalesInvoice.on_cancel`; [sales_invoice.py L2715–2738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2715-L2738) `SalesInvoice.delete_loyalty_point_entry`

**Tests cited** `TestLoyaltyProgram.test_cancel_sales_invoice`, `TestLoyaltyProgram.test_sales_invoice_return`

---

<a id="e-acc-price-tax-355"></a>

### E-ACC-PRICE-TAX-355 · Invoice redemption posting

`posting` · trigger `on_submit` · applies to Sales Invoice, Loyalty Point Entry · confidence high

Redemption is enabled and its point count converts to a nonzero integer. Credit customer receivables against the invoice or return original, using invoice cost center. Debit the redemption account using invoice cost center or redemption cost center. Supply the same loyalty value in ordinary and transaction currency fields. Submit without merging, deferring outstanding update. Cancellation invokes voucher reversal.

**Conditions**

- Redemption is enabled and its point count converts to a nonzero integer.

**Steps**

1. Credit customer receivables against the invoice or return original, using invoice cost center.
2. Debit the redemption account using invoice cost center or redemption cost center.
3. Supply the same loyalty value in ordinary and transaction currency fields.
4. Submit without merging, deferring outstanding update.
5. Cancellation invokes voucher reversal.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Loyalty redemption expense | Customer receivable | The invoice loyalty amount is used in both ordinary and transaction currency fields. | The invoice cancels its general ledger entries. |

**Evidence** [loyalty_program.py L200–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/loyalty_program/loyalty_program.py#L200-L208) `validate_loyalty_points`; [sales_invoice.py L608–608](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L608-L608) `SalesInvoice.on_submit`; [sales_invoice.py L759–759](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L759-L759) `SalesInvoice.on_cancel`; [sales_invoice.py L1968–2004](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L1968-L2004) `SalesInvoice.make_gl_entries`; [sales_invoice.py L2029–2029](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2029-L2029) `SalesInvoice.get_gl_entries`; [sales_invoice.py L2342–2374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2342-L2374) `SalesInvoice.make_loyalty_point_redemption_gle`

**Tests cited** `TestLoyaltyProgram.test_loyalty_points_earned_single_tier`

---

<a id="e-acc-price-tax-356"></a>

### E-ACC-PRICE-TAX-356 · General unit fallback

`calculation` · trigger `called-by:filter_pricing_rules, get_qty_and_rate_for_other_item, apply_pricing_rule_on_transaction, get_transaction_pricing_rules` · applies to Pricing Rule · confidence high

A unit-specific lookup lacks a conversion record. Return one for equal units. Prefer a positive direct factor, then the reciprocal of a positive reverse factor. Otherwise try two positive same-category factors sharing a source, then sharing a destination, choosing the first pair in name order. Round reciprocal and indirect results to conversion value precision. A missing or falsy result becomes one in the pricing lookup.

**Conditions**

- A unit-specific lookup lacks a conversion record.

**Steps**

1. Return one for equal units.
2. Prefer a positive direct factor, then the reciprocal of a positive reverse factor.
3. Otherwise try two positive same-category factors sharing a source, then sharing a destination, choosing the first pair in name order.
4. Round reciprocal and indirect results to conversion value precision.
5. A missing or falsy result becomes one in the pricing lookup.

**Formula**

Shared source ratio = factor to stock ÷ factor to requested unit. Shared target ratio = factor from requested unit ÷ factor from stock.

**Evidence** [utils.py L446–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L446-L447) `filter_pricing_rules_for_qty_amount`; [get_item_details.py L1907–1911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1907-L1911) `get_conversion_factor`; [get_item_details.py L1915–1915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1915-L1915) `get_conversion_factor`; [item.py L1772–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1839) `get_uom_conv_factor`

**Tests cited** `TestPricingRule.test_pricing_rule_max_qty_in_rule_uom_with_conversion_factor_float_precision`

---

<a id="e-acc-price-tax-357"></a>

### E-ACC-PRICE-TAX-357 · Restored price currency

`calculation` · trigger `called-by:get_pricing_rule_for_item` · applies to Pricing Rule · confidence high

The stock price lookup has currency context and finds a price for the item or, on a null result, its template. Resolve missing list currency and exchange data and validate rates when metadata provides currency. Load missing unit dependency from the list. Request item-price insertion when price is absent or updates are enabled. A null result returns without assigning a rate. For buying with a zero converted result and noninternal supplier, use last purchase details unless disabled, recording whether they include an amount discount.

**Conditions**

- The stock price lookup has currency context and finds a price for the item or, on a null result, its template.

**Steps**

1. Resolve missing list currency and exchange data and validate rates when metadata provides currency.
2. Load missing unit dependency from the list.
3. Request item-price insertion when price is absent or updates are enabled.
4. A null result returns without assigning a rate.
5. For buying with a zero converted result and noninternal supplier, use last purchase details unless disabled, recording whether they include an amount discount.

**Settings**

- Stock Settings `update_existing_price_list_rate` requests item-price maintenance even with a match.
- Buying Settings `disable_last_purchase_rate` stops the purchase fallback.

**Formula**

List result = numeric item price × `plc_conversion_rate` ÷ `conversion_rate`.

**Evidence** [pricing_rule.py L538–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L538-L554) `get_pricing_rule_for_item`; [get_item_details.py L1292–1352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1292-L1352) `<module>`

**Tests cited** `TestCouponCode.test_replace_rate_coupon`, `TestPricingRule.test_remove_rate_rule_without_item_price`

---

<a id="e-acc-price-tax-358"></a>

### E-ACC-PRICE-TAX-358 · Item price recovery inputs

`integration` · trigger `called-by:get_pricing_rule_for_item` · applies to Pricing Rule · confidence high

The stock list lookup is requested after dropping a rate override. Search with item, list, customer, supplier, unit, transaction date and batch. With prices and truthy desired quantity select packing-compatible data, preferring an available stock-unit party price over general data. With no initial rows retry ignoring party only if requested and try stock unit if still empty and different. Use the first price, multiplying by conversion factor default one only for a different unit with a falsy dependency flag. When prices exist but the requested quantity is zero or missing, no price is returned at all; likewise when no price fits the packing unit and no fitting party price is found.

**Conditions**

- The stock list lookup is requested after dropping a rate override.

**Steps**

1. Search with item, list, customer, supplier, unit, transaction date and batch.
2. With prices and truthy desired quantity select packing-compatible data, preferring an available stock-unit party price over general data.
3. With no initial rows retry ignoring party only if requested and try stock unit if still empty and different.
4. Use the first price, multiplying by conversion factor default one only for a different unit with a falsy dependency flag.

**Evidence** [pricing_rule.py L538–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L538-L544) `get_pricing_rule_for_item`; [get_item_details.py L1611–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1611-L1658) `get_price_list_rate_for`; [get_item_details.py L1632–1658](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1632-L1658) `<module>`; [get_item_details.py L1691–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1691-L1699) `<module>`

**Tests cited** `TestPricingRule.test_remove_rate_rule_without_item_price`

---

<a id="e-acc-price-tax-359"></a>

### E-ACC-PRICE-TAX-359 · Rate period order

`validation` · trigger `validate` · applies to Tax Withholding Category · confidence high

Each withholding rate row is checked before accounts and thresholds. Convert both dates and require the start to be strictly earlier than the end. Group accepted rows by the string form of withholding group. Equal or reversed dates block the row. The diagnostic describes the ordering in the opposite direction to the comparison.

**Conditions**

- Each withholding rate row is checked before accounts and thresholds.

**Refused when**

- Equal or reversed dates block the row. The diagnostic describes the ordering in the opposite direction to the comparison.

**Evidence** [tax_withholding_category.py L40–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L40-L44) `TaxWithholdingCategory.validate`; [tax_withholding_category.py L46–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L46-L51) `TaxWithholdingCategory.validate_dates`

**Tests cited** `TestTaxWithholdingCategory.test_tds_withholding_group_different_rates`

---

<a id="e-acc-price-tax-360"></a>

### E-ACC-PRICE-TAX-360 · Grouped rate overlaps

`validation` · trigger `validate` · applies to Tax Withholding Category · confidence high

Only rates in the same string-normalized group are compared. Sort each group by start date. Compare each start to the immediately preceding end. Equality passes and groups do not constrain one another. An earlier start blocks saving and identifies the row and group, using a default label for blank.

**Conditions**

- Only rates in the same string-normalized group are compared.

**Steps**

1. Sort each group by start date.
2. Compare each start to the immediately preceding end.
3. Equality passes and groups do not constrain one another.

**Refused when**

- An earlier start blocks saving and identifies the row and group, using a default label for blank.

**Evidence** [tax_withholding_category.py L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_category/tax_withholding_category.py#L51-L66) `TaxWithholdingCategory.validate_dates`

**Tests cited** `TestTaxWithholdingCategory.test_null_and_empty_tax_withholding_group_are_equivalent`

---
