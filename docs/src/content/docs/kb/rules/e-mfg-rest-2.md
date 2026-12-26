---
title: "E-MFG-REST: rules 124 to 243"
description: "Rule catalogue for Remaining manufacturing documents and reports, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Remaining manufacturing documents and reports](/kb/manufacturing/e-mfg-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-rest-124"></a>

### E-MFG-REST-124 · From date may not follow To date

`validation` · trigger `validate` · applies to Blanket Order · confidence high

The order is refused when `from_date` is later than `to_date`; equal dates are accepted.

**Refused when**

- Refused when the From date is after the To date.

**Evidence** [blanket_order.py L238–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L238-L240) `BlanketOrder.validate_dates`

---

<a id="e-mfg-rest-125"></a>

### E-MFG-REST-125 · Party required and opposite party cleared

`validation` · trigger `validate` · applies to Blanket Order · confidence high

A Selling order requires `customer` and a Purchasing order requires `supplier`, otherwise a mandatory field error is raised. The other party field and its name field (`supplier` and `supplier_name`, or `customer` and `customer_name`) are then emptied.

**Refused when**

- Refused when the party field required by the order type is empty.

**Evidence** [blanket_order.py L136–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L136-L148) `BlanketOrder.validate_party`; [blanket_order_pricing.py L18–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L18-L37) `<module>`; [blanket_order.py L38–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L38-L70) `BlanketOrder`

---

<a id="e-mfg-rest-126"></a>

### E-MFG-REST-126 · Duplicate items are refused

`validation` · trigger `validate` · applies to Blanket Order · confidence high

Each `item_code` may appear in only one row of a Blanket Order.

**Refused when**

- Refused when an item is added more than once.

**Evidence** [blanket_order.py L279–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L279-L284) `BlanketOrder.validate_duplicate_items`

---

<a id="e-mfg-rest-127"></a>

### E-MFG-REST-127 · Negative quantities are refused

`validation` · trigger `validate` · applies to Blanket Order · confidence high

A row whose `qty` is below 0 is refused; zero or empty quantity is accepted.

**Refused when**

- Refused when a row quantity is negative, naming the row.

**Evidence** [blanket_order.py L313–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L313-L316) `BlanketOrder.validate_item_qty`

---

<a id="e-mfg-rest-128"></a>

### E-MFG-REST-128 · Party item codes copied onto rows

`defaulting` · trigger `validate` · applies to Blanket Order · confidence high

For a Selling order the other party's item code comes from Item Customer Detail rows of the listed items whose `customer_name` equals the order customer (`ref_code`). For any other type it comes from Item Supplier rows for the supplier (`supplier_part_no`). When no codes are found nothing changes; when some are found every row is overwritten, rows without a match becoming empty.

**Edge cases**

- When several reference rows match the same item and party, the rows are read in the default order of the child records and the last one read supplies the code.

**Evidence** [blanket_order.py L242–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L242-L253) `BlanketOrder.set_party_item_code`; [blanket_order.py L255–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L255-L265) `BlanketOrder.get_customer_items_ref`; [blanket_order.py L267–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L267-L277) `BlanketOrder.get_supplier_items_ref`; [blanket_order.py L267–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L267-L277) `BlanketOrder.get_supplier_items_ref`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-129"></a>

### E-MFG-REST-129 · Base rates recomputed on save

`calculation` · trigger `validate` · applies to Blanket Order · confidence high

On every save with a type, each row has `price_list_rate` and `rate` rounded to their field precision, and `base_price_list_rate` and `base_rate` set to the rounded value times the header `conversion_rate`, rounded to the base field precision.

**Edge cases**

- An empty `rate` or `price_list_rate` is converted to 0 and written back, so a row without a rate is saved with rate 0.

**Formula**

rate = round(rate); base_rate = round(rate * conversion_rate)

**Evidence** [blanket_order.py L318–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L318-L319) `BlanketOrder.set_base_rates`; [blanket_order_pricing.py L173–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L173-L178) `set_base_rates`; [blanket_order_pricing.py L181–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L181-L185) `get_rate_and_base_amount`; [blanket_order_pricing.py L108–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L108-L113) `clear_price_list`; [blanket_order_pricing.py L181–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L181-L185) `get_rate_and_base_amount`

---

<a id="e-mfg-rest-130"></a>

### E-MFG-REST-130 · Default currency of a Blanket Order

`defaulting` · trigger `before_validate` · applies to Blanket Order · confidence high

An entered `currency` is kept. Otherwise it is the party's `default_currency` (Customer for Selling, Supplier for Purchasing), or else the company's default currency.

**Evidence** [blanket_order.py L213–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L213-L221) `BlanketOrder.set_currency`; [blanket_order_pricing.py L18–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L18-L37) `<module>`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

---

<a id="e-mfg-rest-131"></a>

### E-MFG-REST-131 · Conversion rate of a Blanket Order

`calculation` · trigger `before_validate` · applies to Blanket Order · confidence high

When the order currency equals the company currency, `conversion_rate` is forced to 1.0. Otherwise an entered rate is kept, and an empty one is looked up from the order currency to the company currency as at `from_date`, for selling or buying according to the type. The rate is then validated as mandatory and rounded to the field precision.

**Refused when**

- Refused when no conversion rate is available, since it is mandatory.

**Evidence** [blanket_order.py L223–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L223-L236) `BlanketOrder.set_conversion_rate`; [blanket_order_pricing.py L53–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L53-L60) `get_exchange_rate_to_company`; [accounts_controller.py L3962–3972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3962-L3972) `validate_conversion_rate`

---

<a id="e-mfg-rest-132"></a>

### E-MFG-REST-132 · Exchange rate lookup used by Blanket Orders

`integration` · trigger `called-by:get_exchange_rate_to_company` · applies to Currency Exchange · confidence medium

The lookup returns 1 for equal currencies and refuses an unknown currency or an invalid date. It takes the newest stored rate dated on or before the date, preferring on the same date a record meant only for the requested side and then the greatest record name; unless Accounts Settings `allow_stale` is on, the record must also be dated after the date minus `stale_days`. Without one it uses the inverse of a non-zero stored rate of the opposite direction with selling and buying swapped. If none exists it returns 0 when Currency Exchange Settings is disabled, then tries a pegged currency rate if allowed, and otherwise a cached or external provider rate; only a system user may trigger an external fetch. A failed fetch is logged, shows a message asking for a manual Currency Exchange record and returns 0.

**Refused when**

- Refused for an unknown currency.
- Refused for an invalid transaction date.
- Refused when a user who is not a system user would need an external fetch.

**Porting notes**

- A fetched rate is cached for 21600 seconds; the request timeout defaults to 10 seconds.

**Evidence** [utils.py L101–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L101-L180) `get_exchange_rate`; [blanket_order_pricing.py L53–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L53-L60) `get_exchange_rate_to_company`; [utils.py L66–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L66-L97) `get_stored_exchange_rate`; [utils.py L199–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L199-L210) `get_exchange_rate`; [utils.py L186–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L186-L188) `get_exchange_rate`

---

<a id="e-mfg-rest-133"></a>

### E-MFG-REST-133 · Price list selection and checks

`validation` · trigger `before_validate` · applies to Blanket Order · confidence high

The price list of the opposite side is emptied. The order's own price list is defaulted only when it is empty and the document is new or a default was requested. Without a price list the price list currency and rates are cleared. A chosen list must exist and be `enabled` and must be flagged for the order's side (selling or buying).

**Steps**

1. Empty the opposite price list field.
2. Default the price list if allowed.
3. Clear rates and stop when there is none.
4. Check the list.

**Refused when**

- Refused when the price list is disabled or does not exist.
- Refused when the price list is not enabled for the order type.

**Evidence** [blanket_order_pricing.py L63–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L63-L88) `set_price_list`; [blanket_order_pricing.py L108–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L108-L113) `clear_price_list`; [blanket_order_pricing.py L18–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L18-L37) `<module>`

---

<a id="e-mfg-rest-134"></a>

### E-MFG-REST-134 · Price list currency and exchange rate

`calculation` · trigger `before_validate` · applies to Blanket Order · confidence high

`price_list_currency` is taken from the price list. `plc_conversion_rate` is 1.0 when that currency is the company currency and equals `conversion_rate` when it is the order currency. Otherwise it is looked up only when the price list currency changed, no rate exists or a forced refresh was requested; an existing rate is kept. It is then validated as mandatory and rounded to its precision.

**Evidence** [blanket_order_pricing.py L89–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L89-L105) `set_price_list`

---

<a id="e-mfg-rest-135"></a>

### E-MFG-REST-135 · Clearing the price list zeroes price list rates

`state` · trigger `before_validate` · applies to Blanket Order · confidence high

With no price list, `price_list_currency` becomes empty, `plc_conversion_rate` 0 and every row's `price_list_rate` and `base_price_list_rate` 0. The typed `rate` is not touched.

**Evidence** [blanket_order_pricing.py L108–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L108-L113) `clear_price_list`

---

<a id="e-mfg-rest-136"></a>

### E-MFG-REST-136 · Default price list of a Blanket Order

`defaulting` · trigger `before_validate` · applies to Blanket Order · confidence high

The default is the party's own enabled default price list; for a customer without one, the enabled default of the customer group. When neither applies, or there is no party, the Selling Settings `selling_price_list` or Buying Settings `buying_price_list` is used.

**Refused when**

- Refused when the defaulted price list is disabled or does not exist.
- Refused when the defaulted price list is not flagged for the side of the order.

**Edge cases**

- The Settings fallback is not tested for being enabled or for its side at this point; the price list check that follows refuses the save if it is disabled or of the wrong side.

**Evidence** [blanket_order_pricing.py L116–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L116-L125) `get_default_price_list`; [blanket_order_pricing.py L18–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L18-L37) `<module>`; [party.py L417–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L417-L428) `get_default_price_list`; [blanket_order_pricing.py L76–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L76-L87) `set_price_list`

---

<a id="e-mfg-rest-137"></a>

### E-MFG-REST-137 · Price list rates refreshed per row

`calculation` · trigger `called-by:apply_price_list` · applies to Blanket Order · confidence high

Rows without an `item_code` are ignored, and a row name limits the work to that row. Without a price list, price list rates are returned as 0. Otherwise the stock unit price of each item is converted as price list rate times `plc_conversion_rate` divided by `conversion_rate`, and the company currency value derived from it. The row `rate` is replaced only when a reset is requested or the row rate is zero. A row with no usable price returns zero price list rates and keeps its rate. The replaced `rate` is the converted price before rounding, rounded to the precision of `rate`, and `base_rate` is that rounded value times `conversion_rate`, rounded to its own precision.

**Formula**

price_list_rate = round(item_price * plc_conversion_rate / conversion_rate)

**Evidence** [blanket_order_pricing.py L128–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L128-L170) `get_price_list_rates`; [blanket_order_pricing.py L181–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L181-L185) `get_rate_and_base_amount`

---

<a id="e-mfg-rest-138"></a>

### E-MFG-REST-138 · Packing unit restriction on price list rates

`validation` · trigger `called-by:get_price_list_rates` · applies to Blanket Order · confidence high

An Item Price is used only if it has no `packing_unit` or the row quantity (taken as 1 when empty or zero) is an exact multiple of it.

**Edge cases**

- Only the single top ranked price of the item is tested: when its packing unit does not fit, no other price is tried and the price list rates are 0.

**Evidence** [blanket_order_pricing.py L146–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L146-L155) `get_price_list_rates`; [blanket_order_pricing.py L156–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L156-L157) `get_price_list_rates`

---

<a id="e-mfg-rest-139"></a>

### E-MFG-REST-139 · Which item price is chosen

`calculation` · trigger `called-by:get_price_list_rates` · applies to Blanket Order · confidence medium

Candidate prices are those of the price list for the item with no unit or the stock unit, no batch, valid on the order `from_date`, and either specific to the party or with neither customer nor supplier. A party-specific price ranks first, then the latest `valid_from`, and the top one per item is used. Among prices equal on party and `valid_from`, one for the stock unit is ranked above one without a unit. A missing `valid_from` counts as 2000-01-01 and a missing `valid_upto` as 2500-12-31, both bounds inclusive.

**Open questions**

- With a party-specific price and an empty batch context the batch filter matches only prices without a batch.

**Evidence** [blanket_order_pricing.py L138–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L138-L145) `get_price_list_rates`; [get_item_details.py L1499–1532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1499-L1532) `get_item_prices_for_stock_uom`; [get_item_details.py L1541–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1541-L1585) `_get_item_price_query`; [get_item_details.py L1575–1585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1575-L1585) `_order_item_prices`; [get_item_details.py L1566–1570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1566-L1570) `_get_item_price_query`

---

<a id="e-mfg-rest-140"></a>

### E-MFG-REST-140 · Price refresh service for the Blanket Order form

`integration` · trigger `api:erpnext.manufacturing.doctype.blanket_order.blanket_order.apply_price_list` · applies to Blanket Order · confidence high

The whitelisted method rebuilds the unsaved order from the posted values, checks read permission and party select permission, and optionally resets values: `reset_party_values` empties currency, conversion rates and both price lists; otherwise `reset_conversion_rate` and `reset_plc_conversion_rate` zero the respective rate. It then sets currency, conversion rate and price list (defaulting and forcing exchange rate refresh as requested) and returns the header currency fields and row rates. Nothing is saved. Select permission is checked for both a posted `customer` and a posted `supplier` that exist. A reset of party values or `reset_rate` also overwrites rates the user typed. The method does not test that an order type is set.

**Evidence** [blanket_order.py L322–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L322-L338) `apply_price_list`; [blanket_order_pricing.py L188–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L188-L233) `apply_price_list`; [pricing_rule.py L940–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L940-L944) `validate_pricing_parties`; [blanket_order_pricing.py L232–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L232-L232) `apply_price_list`

---

<a id="e-mfg-rest-141"></a>

### E-MFG-REST-141 · Effective base rate of an order row priced from a Blanket Order

`calculation` · trigger `called-by:calculate_taxes_and_totals item rate calculation; called-by:set_item_rate_and_discounts` · applies to Sales Order, Quotation, Purchase Order · confidence high

On a Sales Order, Quotation or Purchase Order row with a non-zero `blanket_order_rate`, the base rate from which margin and discount are applied is that rate times the row `conversion_factor` (1 when empty), rounded to the `price_list_rate` precision; otherwise it is the price list rate. The totals calculation uses the plain `price_list_rate` instead when pricing rules apply to the row. The step that applies fetched item details to a row always uses the effective rate.

**Evidence** [blanket_order_pricing.py L40–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L40-L46) `get_effective_base_rate`; [blanket_order_pricing.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L16-L16) `<module>`; [taxes_and_totals.py L214–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L214-L222) `calculate_taxes_and_totals.calculate_item_rate`; [transaction_base.py L668–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L668-L670) `TransactionBase.set_item_rate_and_discounts`

---

<a id="e-mfg-rest-142"></a>

### E-MFG-REST-142 · Order type configuration accessor

`data-model` · trigger `called-by:pricing` · applies to Blanket Order · confidence high

Each order type (Selling or Purchasing) selects its party field, price list field, settings record and exchange rate direction from a fixed table; any other type has no entry and fails.

**Evidence** [blanket_order_pricing.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L49-L50) `get_order_type_config`; [blanket_order_pricing.py L18–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L18-L37) `<module>`

---

<a id="e-mfg-rest-143"></a>

### E-MFG-REST-143 · Orders can only be made for matching types

`validation` · trigger `api:erpnext.manufacturing.doctype.blanket_order.blanket_order.make_order` · applies to Blanket Order · confidence high

Making an order requires read permission on the Blanket Order. The requested document type must be allowed for the order type: Sales Order or Quotation for Selling, Purchase Order for Purchasing.

**Refused when**

- Refused when the requested document type cannot be made from this order type.

**Evidence** [blanket_order.py L341–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L341-L350) `make_order`; [blanket_order.py L26–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L26-L29) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-144"></a>

### E-MFG-REST-144 · Mapping a Blanket Order into an order

`automation` · trigger `api:erpnext.manufacturing.doctype.blanket_order.blanket_order.make_order` · applies to Blanket Order · confidence high

The new document copies the header fields of the same name except `naming_series` and fields marked not to be copied. A Quotation gets `quotation_to` Customer and `party_name` from the order customer. Rows are included when their `qty` is zero (open-ended) or exceeds `ordered_qty`; fields of the same name are copied, so the row keeps the blanket `rate`, and in addition that rate is written to `blanket_order_rate` and the Blanket Order name to `blanket_order`. A Purchase Order also has its missing values filled. The result is returned unsaved.

**Refused when**

- Refused when the requested document type is not allowed for the order type (the allowed types are stated in [E-MFG-REST-143](/kb/rules/e-mfg-rest-2/#e-mfg-rest-143)).

**Edge cases**

- The method tests neither that the Blanket Order is submitted nor its validity dates; the form buttons that call it are the only place where such conditions are applied.

**Evidence** [blanket_order.py L352–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L352-L355) `make_order.update_doc`; [blanket_order.py L367–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L367-L391) `make_order`; [mapper.py L192–230](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L230) `map_fields`; [blanket_order.py L343–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L343-L350) `make_order`

---

<a id="e-mfg-rest-145"></a>

### E-MFG-REST-145 · Quantity and item details on a mapped order row

`calculation` · trigger `api:erpnext.manufacturing.doctype.blanket_order.blanket_order.make_order` · applies to Blanket Order · confidence high

On each mapped row the quantity is the blanket `qty` minus `ordered_qty`, set to 0 when that is negative. The item name and description are taken again from the Item, the unit is set to the item's stock unit and `against_blanket_order` is set to 1.

**Edge cases**

- An open-ended row (blanket quantity zero) is mapped with quantity 0.
- The function does not set a conversion factor itself.

**Formula**

target_qty = max(qty - ordered_qty, 0)

**Evidence** [blanket_order.py L357–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L357-L365) `make_order.update_item`; [item.py L1720–1730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1720-L1730) `get_item_defaults`

---

<a id="e-mfg-rest-146"></a>

### E-MFG-REST-146 · Unticked rows lose their blanket order link

`defaulting` · trigger `before_validate` · applies to Sales Order, Quotation, Purchase Order · confidence high

Before validating a Sales Order, Quotation or Purchase Order, each row without `against_blanket_order` has `blanket_order` and `blanket_order_rate` emptied.

**Evidence** [blanket_order.py L394–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L394-L398) `clear_unticked_blanket_orders`; [sales_order.py L293–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L293-L293) `SalesOrder.before_validate`; [quotation.py L142–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L142-L145) `Quotation.before_validate`; [purchase_order.py L214–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L214-L216) `PurchaseOrder.before_validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-147"></a>

### E-MFG-REST-147 · Orders are checked against their Blanket Orders

`validation` · trigger `validate` · applies to Sales Order, Quotation, Purchase Order · confidence high

On validation of a supported order, ticked rows with a blanket order are totalled per blanket order and item in stock units (`qty` times `conversion_factor`, 1 when empty). Each blanket order, taken in name order and locked for update, checks that the order matches it, checks the remaining allowance (not for a Quotation) and compares rates. Other document types return at once.

**Edge cases**

- This check does not itself test that the Blanket Order is submitted, that it belongs to the order company, or that the order date is inside its validity dates.

**Porting notes**

- The row lock serialises concurrent orders against the same Blanket Order.

**Evidence** [blanket_order.py L401–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L401-L417) `validate_against_blanket_order`; [sales_order.py L308–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L308-L308) `SalesOrder.validate`; [blanket_order.py L412–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L412-L417) `validate_against_blanket_order`; [quotation.py L160–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L160-L160) `Quotation.validate`; [purchase_order.py L235–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L235-L235) `PurchaseOrder.validate`

---

<a id="e-mfg-rest-148"></a>

### E-MFG-REST-148 · Order type, party and currency must match

`validation` · trigger `validate` · applies to Sales Order, Quotation, Purchase Order · confidence high

The Blanket Order type must be the one for the document (Selling for Sales Order and Quotation, Purchasing for Purchase Order). The party must equal the order's `customer`, `party_name` or `supplier`; for a Quotation the party name is first resolved to a customer. The `currency` must be the same. The items are then checked. For a Quotation to a Customer the party name is the customer; for a Lead, Prospect or CRM Deal it is the Customer linked through `lead_name`, `prospect_name` or `crm_deal`; with no such customer, or another kind of party, the comparison fails and the order is refused.

**Refused when**

- Refused when the Blanket Order type does not suit the document.
- Refused when the party differs.
- Refused when the currency differs.

**Evidence** [blanket_order.py L150–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L150-L182) `BlanketOrder.validate_order_matches`; [blanket_order.py L31–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L31-L35) `<module>`; [quotation.py L684–695](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/quotation/quotation.py#L684-L695) `get_existing_customer_name`

---

<a id="e-mfg-rest-149"></a>

### E-MFG-REST-149 · Linked rows must use a Blanket Order item

`validation` · trigger `validate` · applies to Sales Order, Quotation, Purchase Order · confidence high

Every order row that names this blanket order must have an item listed on it.

**Refused when**

- Refused when a linked row item is not in the Blanket Order, naming the row.

**Evidence** [blanket_order.py L184–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L184-L192) `BlanketOrder.validate_order_items`

---

<a id="e-mfg-rest-150"></a>

### E-MFG-REST-150 · Quantity allowance of a Blanket Order

`validation` · trigger `validate` · applies to Sales Order, Purchase Order · confidence high

The allowance percentage is `blanket_order_allowance` from Selling Settings for a Sales Order and Buying Settings otherwise. For each listed item being ordered, the allowed quantity is `qty` plus `qty` times allowance divided by 100, minus `ordered_qty`, rounded to the `qty` precision. The order is refused when the requested stock quantity exceeds it. A row with zero `qty` has no limit, and items not on the blanket order are ignored.

**Settings**

- Selling Settings or Buying Settings `blanket_order_allowance`

**Refused when**

- Refused when more is ordered than the remaining allowed quantity.

**Formula**

allowed = round(qty + qty * allowance / 100 - ordered_qty)

**Evidence** [blanket_order.py L116–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L116-L134) `BlanketOrder.validate_qty_can_be_ordered`

---

<a id="e-mfg-rest-151"></a>

### E-MFG-REST-151 · Differing rate only warns

`validation` · trigger `validate` · applies to Sales Order, Quotation, Purchase Order · confidence high

Each linked row receives `blanket_order_rate` from the blanket order row. When the row rate, rounded to its precision, differs from that rate times `conversion_factor` (1 when empty), an orange warning is shown; the order is not refused and its rate is not changed.

**Evidence** [blanket_order.py L194–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L194-L211) `BlanketOrder.set_order_rates`

---

<a id="e-mfg-rest-152"></a>

### E-MFG-REST-152 · Reopening a closed order re-checks the allowance

`validation` · trigger `called-by:SalesOrder.update_status, PurchaseOrder.update_status, including the bulk close or reopen actions` · applies to Sales Order, Purchase Order · confidence high

When a Closed Sales Order or Purchase Order is reopened, the pending quantity of each row that is not closed and names a `blanket_order` (whether or not `against_blanket_order` is ticked) is computed as `qty` minus `delivered_qty` (Sales Order) or `received_qty` (Purchase Order), times `conversion_factor` (1 when empty), not below 0. The totals per blanket order and item are checked against the allowance, taking blanket orders in name order under a row lock. The check runs before the new status is written.

**Evidence** [blanket_order.py L420–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L420-L436) `validate_reopen_against_blanket_order`; [blanket_order.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L24-L24) `<module>`; [sales_order.py L706–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L706-L718) `SalesOrder.update_status`; [purchase_order.py L558–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L558-L560) `PurchaseOrder.update_status`; [sales_order.py L1284–1293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1284-L1293) `close_or_unclose_sales_orders`; [purchase_order.py L873–882](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L873-L882) `close_or_unclose_purchase_orders`

---

<a id="e-mfg-rest-153"></a>

### E-MFG-REST-153 · Editing items of a submitted order re-checks the allowance

`validation` · trigger `called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order · confidence medium

When the items of a submitted Sales Order or Purchase Order are updated, each existing row with a `blanket_order` and `against_blanket_order` contributes its new stock quantity minus its old `stock_qty`, summed per blanket order and item. The new quantity is the posted `qty` times the posted `conversion_factor` (else the row one, else 1), rounded to the `stock_qty` precision; a removed row counts as 0, and a posted row without an `item_code` is skipped. Only a positive net change is checked against the allowance, under a lock on each blanket order in key order.

**Refused when**

- Refused when the increase exceeds the remaining allowed quantity.

**Edge cases**

- Rows newly added by the update have no existing row and are not counted by this check.
- Reductions are not checked.

**Evidence** [accounts_controller.py L4752–4778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4752-L4778) `validate_blanket_order_changes`; [blanket_order.py L116–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L116-L134) `BlanketOrder.validate_qty_can_be_ordered`; [accounts_controller.py L5210–5210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5210-L5210) `update_child_qty_rate`

---

<a id="e-mfg-rest-154"></a>

### E-MFG-REST-154 · Ordered quantity of a Blanket Order

`calculation` · trigger `called-by:update_blanket_order` · applies to Blanket Order · confidence high

`ordered_qty` per item is the sum over rows of submitted Sales Orders (Selling) or Purchase Orders (Purchasing) naming this blanket order: the row `stock_qty`, or for a Stopped or Closed order only the delivered or received quantity times `conversion_factor`. It is written directly to every blanket order row, 0 when nothing is found.

**Porting notes**

- Values are written straight to rows without running document validation.

**Evidence** [blanket_order.py L286–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L286-L311) `BlanketOrder.update_ordered_qty`; [blanket_order.py L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L24-L24) `<module>`

---

<a id="e-mfg-rest-155"></a>

### E-MFG-REST-155 · When ordered quantity is refreshed by orders

`automation` · trigger `on_submit, on_cancel, called-by:update_status, called-by:update_child_qty_rate` · applies to Sales Order, Purchase Order, Blanket Order · confidence medium

Submitting, cancelling or changing the status of a Sales Order or Purchase Order, including the bulk close and reopen actions, recalculates `ordered_qty` on every blanket order named on its rows, ticked or not, each locked and processed in name order. Updating the items of a submitted order does the same and also covers the blanket orders of removed rows.

**Evidence** [blanket_order.py L286–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L286-L288) `BlanketOrder.update_ordered_qty`; [stock_controller.py L2162–2166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2162-L2166) `StockController.update_blanket_order`; [sales_order.py L611–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L611-L611) `SalesOrder.on_submit`; [sales_order.py L653–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L653-L653) `SalesOrder.on_cancel`; [sales_order.py L729–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L729-L729) `SalesOrder.update_status`; [purchase_order.py L569–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L569-L569) `PurchaseOrder.update_status`; [purchase_order.py L593–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L593-L593) `PurchaseOrder.on_submit`; [purchase_order.py L634–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L634-L634) `PurchaseOrder.on_cancel`; [accounts_controller.py L5468–5470](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5468-L5470) `update_child_qty_rate`; [sales_order.py L1294–1294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L1294-L1294) `close_or_unclose_sales_orders`; [purchase_order.py L883–883](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L883-L883) `close_or_unclose_purchase_orders`

---

<a id="e-mfg-rest-156"></a>

### E-MFG-REST-156 · Deliveries and receipts refresh closed-order quantities

`automation` · trigger `called-by:StatusUpdater.update_qty` · applies to Blanket Order, Sales Order, Purchase Order · confidence high

After any transaction runs its status updaters, those that write `delivered_qty` or `received_qty` on Sales Order Item or Purchase Order Item rows are collected. The order rows linked from the transaction rows are looked up, and each blanket order they name is locked and has its `ordered_qty` recalculated, in name order. Updaters for other targets are ignored.

**Evidence** [blanket_order.py L439–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L439-L463) `refresh_blanket_orders_of_fulfilled_rows`; [status_updater.py L651–655](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L651-L655) `StatusUpdater.update_qty`

---

<a id="e-mfg-rest-157"></a>

### E-MFG-REST-157 · Blanket Order dashboard links

`report` · trigger `client` · applies to Blanket Order · confidence high

The Blanket Order dashboard links Purchase Orders, Sales Orders and Quotations through their `blanket_order` field.

**Evidence** [blanket_order_dashboard.py L1–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_dashboard.py#L1-L5) `get_data`

---

<a id="e-mfg-rest-158"></a>

### E-MFG-REST-158 · Downtime duration and time order

`calculation` · trigger `validate` · applies to Downtime Entry · confidence high

When both `from_time` and `to_time` are set, `to_time` must be later than `from_time`. `downtime` is then the difference in hours times 60, giving minutes, and the overlap check runs. With either missing nothing is checked.

**Refused when**

- Refused when the To Time is not after the From Time.

**Formula**

downtime = hours between from_time and to_time * 60

**Evidence** [downtime_entry.py L39–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.py#L39-L45) `DowntimeEntry.validate`

---

<a id="e-mfg-rest-159"></a>

### E-MFG-REST-159 · Downtime entries of a workstation may not overlap

`validation` · trigger `validate` · applies to Downtime Entry · confidence high

The Workstation record is locked, then another Downtime Entry of the same `workstation` whose `from_time` is before this `to_time` and whose `to_time` is after this `from_time` blocks the save. Entries that only touch at an end point do not overlap.

**Refused when**

- Refused when the interval overlaps an existing downtime of the workstation.

**Porting notes**

- The workstation row lock serialises concurrent entries.

**Evidence** [downtime_entry.py L47–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.py#L47-L69) `DowntimeEntry.validate_overlap`

---

<a id="e-mfg-rest-160"></a>

### E-MFG-REST-160 · Operations cannot be disabled while BOMs use them

`validation` · trigger `validate` · applies to Manufacturing Settings · confidence high

Turning `enable_operations_and_job_cards` off is refused if any BOM with `with_operations` and `docstatus` below 2 exists. No check is made when the setting is on or unchanged.

**Refused when**

- Refused when BOMs with operations exist.

**Evidence** [manufacturing_settings.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L46-L47) `ManufacturingSettings.validate`; [manufacturing_settings.py L52–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L52-L63) `ManufacturingSettings.validate_operations_and_job_cards`

---

<a id="e-mfg-rest-161"></a>

### E-MFG-REST-161 · Settings change clears the boot cache

`automation` · trigger `on_update` · applies to Manufacturing Settings · confidence high

When `enable_operations_and_job_cards` changed, the cached boot information is deleted immediately and again after the database commit.

**Evidence** [manufacturing_settings.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L49-L50) `ManufacturingSettings.on_update`; [manufacturing_settings.py L65–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L65-L68) `ManufacturingSettings.clear_boot_cache`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-162"></a>

### E-MFG-REST-162 · Settings are normalised before saving

`defaulting` · trigger `before_save` · applies to Manufacturing Settings · confidence high

If the backflush basis is not BOM, `validate_components_quantities_per_bom` is switched off. `capacity_planning_for_days` that is empty or zero becomes 30.

**Edge cases**

- A non-zero number of planning days is kept as it is, including a negative one.

**Evidence** [manufacturing_settings.py L70–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L70-L74) `ManufacturingSettings.before_save`; [manufacturing_settings.py L76–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L76-L78) `ManufacturingSettings.reset_values`; [manufacturing_settings.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L11-L11) `<module>`; [manufacturing_settings.py L72–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L72-L74) `ManufacturingSettings.before_save`

---

<a id="e-mfg-rest-163"></a>

### E-MFG-REST-163 · Gap between operations and planning horizon readers

`defaulting` · trigger `called-by:JobCard scheduling, WorkOrder capacity planning` · applies to Manufacturing Settings · confidence high

The gap between operations is `mins_between_operations` minutes, 0 when empty. The planning horizon is `capacity_planning_for_days`, or 30 when empty or zero.

**Evidence** [manufacturing_settings.py L81–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L81-L84) `get_mins_between_operations`; [manufacturing_settings.py L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L87-L91) `get_capacity_planning_days`; [manufacturing_settings.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L11-L11) `<module>`

---

<a id="e-mfg-rest-164"></a>

### E-MFG-REST-164 · Material consumption switch query

`integration` · trigger `api:erpnext.manufacturing.doctype.manufacturing_settings.manufacturing_settings.is_material_consumption_enabled` · applies to Manufacturing Settings · confidence high

The whitelisted method returns `material_consumption` as 0 or 1 and caches it for the current request.

**Evidence** [manufacturing_settings.py L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L94-L101) `is_material_consumption_enabled`

---

<a id="e-mfg-rest-165"></a>

### E-MFG-REST-165 · Operation description default and totals

`calculation` · trigger `validate` · applies to Operation · confidence high

An empty `description` becomes the operation name. Sub operations are checked, then `total_operation_time` is the sum of `time_in_mins` of the `sub_operations` rows, 0 without rows.

**Formula**

total_operation_time = sum(time_in_mins)

**Evidence** [operation.py L31–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.py#L31-L36) `Operation.validate`; [operation.py L53–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.py#L53-L57) `Operation.set_total_time`

---

<a id="e-mfg-rest-166"></a>

### E-MFG-REST-166 · Sub operations must be unique and not self

`validation` · trigger `validate` · applies to Operation · confidence high

A sub operation may be listed only once and an Operation may not be its own sub operation.

**Refused when**

- Refused when a sub operation is repeated.
- Refused when the operation lists itself.

**Evidence** [operation.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.py#L38-L51) `Operation.duplicate_sub_operation`

---

<a id="e-mfg-rest-167"></a>

### E-MFG-REST-167 · Operation dashboard links

`report` · trigger `client` · applies to Operation · confidence high

The Operation dashboard shows BOM, Work Order and Job Card records linked by `operation`.

**Evidence** [operation_dashboard.py L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation_dashboard.py#L4-L8) `get_data`

---

<a id="e-mfg-rest-168"></a>

### E-MFG-REST-168 · Plant Floor warehouse must be a leaf of the company

`validation` · trigger `validate` · applies to Plant Floor · confidence high

A set `warehouse` must not be a group warehouse, and when `company` is set the warehouse must belong to it.

**Refused when**

- Refused when the warehouse is a group warehouse.
- Refused when the warehouse belongs to another company.

**Evidence** [plant_floor.py L25–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L25-L26) `PlantFloor.validate`; [plant_floor.py L28–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L28-L43) `PlantFloor.validate_warehouse`

---

<a id="e-mfg-rest-169"></a>

### E-MFG-REST-169 · Stock Entry draft from the Plant Floor

`automation` · trigger `api:erpnext.manufacturing.doctype.plant_floor.plant_floor.PlantFloor.make_stock_entry` · applies to Plant Floor · confidence high

The method accepts the values as a mapping or JSON text and builds an unsaved Stock Entry with company, source and target warehouses, `purpose` and stock entry type both equal to the given purpose, current posting date and time and one item row, then fills missing values and returns it.

**Evidence** [plant_floor.py L45–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L45-L69) `PlantFloor.make_stock_entry`

---

<a id="e-mfg-rest-170"></a>

### E-MFG-REST-170 · Item row of the Plant Floor Stock Entry

`defaulting` · trigger `called-by:make_stock_entry` · applies to Plant Floor · confidence high

The row takes the item's name, stock unit, group and description, the requested `qty`, `uom` equal to the stock unit with `conversion_factor` 1, `s_warehouse` from the source and `t_warehouse` from the target.

**Edge cases**

- When `item_code` is missing or names no item, the lookup returns nothing and the call fails with a programming error instead of a message.

**Evidence** [plant_floor.py L71–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L71-L86) `PlantFloor.get_item_details`; [plant_floor.py L72–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L72-L75) `PlantFloor.get_item_details`

---

<a id="e-mfg-rest-171"></a>

### E-MFG-REST-171 · Permissions and paging of the floor stock summary

`permission` · trigger `api:erpnext.manufacturing.doctype.plant_floor.plant_floor.get_stock_summary` · applies to Plant Floor · confidence high

The caller needs permission on the warehouse, and on the item and item group when these filters are given. Bins of the warehouse are returned 20 at a time from offset `start`, highest `actual_qty` first.

**Evidence** [plant_floor.py L89–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L89-L99) `get_stock_summary`; [plant_floor.py L139–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L139-L143) `get_stock_details`

---

<a id="e-mfg-rest-172"></a>

### E-MFG-REST-172 · Filters of the floor stock query

`report` · trigger `called-by:get_stock_summary` · applies to Plant Floor · confidence high

The query joins Bin to Item for the warehouse and returns actual, projected, reserved, production reserved, subcontracting reserved, production plan reserved and reserved stock quantities with item name, group and image. An item filter matches exactly and an item group filter includes all groups inside its tree range.

**Edge cases**

- No test is made on quantities or on the item being enabled: bins holding zero and disabled items are listed too.

**Evidence** [plant_floor.py L118–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L118-L159) `get_stock_details`; [plant_floor.py L122–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L122-L144) `get_stock_details`

---

<a id="e-mfg-rest-173"></a>

### E-MFG-REST-173 · Derived figures of the floor stock summary

`calculation` · trigger `called-by:get_stock_summary` · applies to Plant Floor · confidence high

For each row, `actual_or_pending` is projected plus reserved, production reserved and subcontracting reserved quantity, `total_reserved` is the sum of the three reserved figures, and `pending_qty` is `actual_or_pending` minus `actual_qty` when positive, else 0. `max_count` is the running maximum across the rows so far of these figures and the actual quantity. Production plan reserved and reserved stock quantities are not part of any of these figures. Each row also gets a link to its item, and `max_count` only spans the rows of the page returned.

**Formula**

pending_qty = max(actual_or_pending - actual_qty, 0)

**Evidence** [plant_floor.py L101–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L101-L115) `get_stock_summary`; [plant_floor.py L140–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L140-L141) `get_stock_details`

---

<a id="e-mfg-rest-174"></a>

### E-MFG-REST-174 · Routing recalculates on validate and update

`automation` · trigger `validate` · applies to Routing · confidence high

Validating a Routing computes the operating cost of every row and then the sequence numbers. After the record has been written, the operating costs are computed once more; that second pass changes only the document in memory and the function writes nothing to the database.

**Evidence** [routing.py L27–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L27-L29) `Routing.validate`; [routing.py L31–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L31-L32) `Routing.on_update`

---

<a id="e-mfg-rest-175"></a>

### E-MFG-REST-175 · Routing operating cost

`calculation` · trigger `validate` · applies to Routing · confidence high

After hour rates are resolved, each row `operating_cost` is `hour_rate` times `time_in_mins` divided by 60, rounded to the field precision; missing values count as 0.

**Formula**

operating_cost = round(hour_rate * time_in_mins / 60)

**Evidence** [routing.py L34–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L34-L40) `Routing.calculate_operating_cost`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-176"></a>

### E-MFG-REST-176 · Which rows take the workstation hour rate

`defaulting` · trigger `validate` · applies to Routing · confidence high

A row takes the workstation's `hour_rate` when its own rate is empty or zero, or when its workstation changed since the last save while the rate stayed the same. A rate the user changed is kept. Rows without a workstation are unaffected.

**Edge cases**

- A row that names only a workstation type receives no rate from the type. An empty or zero rate is replaced even by a workstation rate of zero.

**Evidence** [routing.py L42–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L42-L58) `Routing.set_workstation_hour_rates`; [routing.py L60–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L60-L72) `Routing.get_rows_without_workstation_rate`; [routing.py L42–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L42-L58) `Routing.set_workstation_hour_rates`

---

<a id="e-mfg-rest-177"></a>

### E-MFG-REST-177 · Routing sequence numbers

`validation` · trigger `validate` · applies to Routing · confidence high

A row without `sequence_id` gets the previous value plus 1. A row whose number is lower than the previous row's is refused; equal numbers are allowed.

**Refused when**

- Refused when a sequence id is smaller than that of the previous row.

**Edge cases**

- The first row without a number gets 1. Numbers are compared as integers, and a first row with any number is accepted.

**Evidence** [routing.py L74–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L74-L86) `Routing.set_routing_id`; [routing.py L74–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L74-L86) `Routing.set_routing_id`

---

<a id="e-mfg-rest-178"></a>

### E-MFG-REST-178 · Operation search within Routings and BOMs

`permission` · trigger `api:erpnext.manufacturing.doctype.routing.routing.get_operations` · applies to Routing, BOM · confidence high

The search returns operation names from BOM Operation rows matching the typed text. With a `routing` filter, a missing routing gives nothing and the user needs select or read permission on it. Without it, rows are limited to the Routings and BOMs the user may list; with none the result is empty. Paging follows `start` and `page_len`; duplicates are not removed.

**Refused when**

- Refused when the user may not access the named Routing.

**Evidence** [routing.py L89–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L89-L124) `get_operations`

---

<a id="e-mfg-rest-179"></a>

### E-MFG-REST-179 · Routing dashboard link

`report` · trigger `client` · applies to Routing · confidence high

The Routing dashboard links BOMs through their `routing` field.

**Evidence** [routing_dashboard.py L1–2](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing_dashboard.py#L1-L2) `get_data`

---

<a id="e-mfg-rest-180"></a>

### E-MFG-REST-180 · Default holiday list on new workstations

`defaulting` · trigger `before_insert` · applies to Workstation · confidence high

A new workstation whose `holiday_list` is not set at all takes the default holiday list.

**Evidence** [workstation.py L70–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L70-L72) `Workstation.before_insert`

---

<a id="e-mfg-rest-181"></a>

### E-MFG-REST-181 · Which holiday list is the default

`defaulting` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_default_holiday_list` · applies to Workstation · confidence high

The default holiday list is `default_holiday_list` of the given company, or else of the user's default company. A given company that does not exist, or that the user may not read at document type level, gives an empty list.

**Evidence** [workstation.py L406–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L406-L418) `get_default_holiday_list`

---

<a id="e-mfg-rest-182"></a>

### E-MFG-REST-182 · Operating component must be unique on a workstation

`validation` · trigger `validate` · applies to Workstation · confidence high

Each `operating_component` may appear only once in `workstation_costs`.

**Refused when**

- Refused when an operating component is repeated.

**Evidence** [workstation.py L74–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L74-L75) `Workstation.validate`; [workstation.py L77–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L77-L87) `Workstation.validate_duplicate_operating_component`

---

<a id="e-mfg-rest-183"></a>

### E-MFG-REST-183 · Derivations before saving a workstation

`automation` · trigger `before_save` · applies to Workstation · confidence high

Before saving, a changed `workstation_type` reloads the costs from the type, then the hour rate and total working hours are computed, and a disabled workstation gets status Off. On a new workstation the type counts as changed, so cost rows entered by the user are replaced whenever the type has cost rows of its own.

**Edge cases**

- Re-enabling a disabled workstation does not restore an earlier status; the status stays Off until changed.

**Evidence** [workstation.py L89–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L89-L95) `Workstation.before_save`; [workstation.py L97–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L97-L99) `Workstation.disabled_workstation`; [document.py L958–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L958-L961) `Document.has_value_changed`; [workstation.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L135-L136) `Workstation._set_data_based_on_workstation_type`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-184"></a>

### E-MFG-REST-184 · Working hours of a workstation

`calculation` · trigger `before_save` · applies to Workstation · confidence high

Each working hour row is checked, its `hours` set to the difference between end and start time rounded to the field precision, and `total_working_hours` is the sum of hours of enabled rows only.

**Edge cases**

- The start before end test is called for every row, ahead of the test that both times are present, so a row with a missing time is not skipped by it.

**Formula**

total_working_hours = sum(hours where enabled)

**Evidence** [workstation.py L101–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L101-L109) `Workstation.set_total_working_hours`; [workstation.py L103–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L103-L108) `Workstation.set_total_working_hours`

---

<a id="e-mfg-rest-185"></a>

### E-MFG-REST-185 · Start time must precede end time

`validation` · trigger `before_save` · applies to Workstation · confidence high

A working hour row whose start time is equal to or later than its end time is refused, so shifts cannot cross midnight.

**Refused when**

- Refused when Start Time is not before End Time, naming the row.

**Edge cases**

- The test applies to disabled rows as well.

**Evidence** [workstation.py L111–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L111-L113) `Workstation.validate_working_hours`; [workstation.py L103–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L103-L108) `Workstation.set_total_working_hours`

---

<a id="e-mfg-rest-186"></a>

### E-MFG-REST-186 · Workstation hour rate

`calculation` · trigger `before_save` · applies to Workstation · confidence high

`hour_rate` is the sum of the non-empty `operating_cost` values of the `workstation_costs` rows.

**Edge cases**

- The sum is not rounded here; a workstation without cost amounts gets an `hour_rate` of 0, replacing any typed value.

**Formula**

hour_rate = sum(operating_cost)

**Evidence** [workstation.py L115–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L115-L119) `Workstation.set_hour_rate`; [workstation.py L116–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L116-L119) `Workstation.set_hour_rate`

---

<a id="e-mfg-rest-187"></a>

### E-MFG-REST-187 · Copying costs from the workstation type

`defaulting` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.Workstation.set_data_based_on_workstation_type` · applies to Workstation · confidence high

With a `workstation_type`, the type's Workstation Cost rows (component, cost and row order) replace the workstation's cost rows. If the type has no rows, existing rows are kept. The callable form requires write permission. The call changes only the document in hand and saves nothing; the form calls it when `workstation_type` is changed.

**Refused when**

- Refused without write permission on the workstation.

**Evidence** [workstation.py L121–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L121-L124) `Workstation.set_data_based_on_workstation_type`; [workstation.py L126–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L126-L146) `Workstation._set_data_based_on_workstation_type`; [workstation.js L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L42-L50) `<module>`

---

<a id="e-mfg-rest-188"></a>

### E-MFG-REST-188 · After update checks and propagation

`automation` · trigger `on_update` · applies to Workstation · confidence high

After saving, working hour overlaps are checked and then BOM Operation rates are updated.

**Edge cases**

- Both steps run on every save, whether or not working hours or the rate changed; a refused overlap undoes the save together with the request.

**Evidence** [workstation.py L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L148-L150) `Workstation.on_update`; [workstation.py L148–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L148-L150) `Workstation.on_update`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-189"></a>

### E-MFG-REST-189 · Working hour slots may not overlap

`validation` · trigger `on_update` · applies to Workstation · confidence high

For each enabled slot, another enabled slot of the same workstation that starts before it ends and ends after it starts is refused. Disabled slots are ignored.

**Refused when**

- Refused when timings of two rows conflict, naming them.

**Evidence** [workstation.py L152–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L152-L176) `Workstation.validate_overlap_for_operation_timings`

---

<a id="e-mfg-rest-190"></a>

### E-MFG-REST-190 · Hour rate pushed into routing operations

`automation` · trigger `on_update` · applies to Workstation · confidence high

For every parent of type Routing that has BOM Operation rows on this workstation, the rows for the workstation get the new `hour_rate` and `operating_cost` equal to rate times `time_in_mins` divided by 60, by direct update without rounding, whether or not the user had overridden the rate. BOM rows are not selected by this query as a parent type.

**Edge cases**

- Only the hour rate and operating cost columns are written; no company currency columns of the row are updated.

**Porting notes**

- The type name is written in lower case in the query and relies on case insensitive comparison.
- The second update is not restricted by parent type.

**Evidence** [workstation.py L178–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L178-L191) `Workstation.update_bom_operation`; [workstation.py L186–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L186-L190) `Workstation.update_bom_operation`

---

<a id="e-mfg-rest-191"></a>

### E-MFG-REST-191 · Moving a schedule date off a holiday

`calculation` · trigger `called-by:JobCard.adjust_start_date_for_holiday` · applies to Workstation · confidence high

Without a `holiday_list`, or when `allow_production_on_holidays` is set, the date is unchanged. Otherwise, while the date is in the holiday list, one day is added.

**Evidence** [workstation.py L193–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L193-L204) `Workstation.validate_workstation_holiday`; [issue.py L585–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/doctype/issue/issue.py#L585-L588) `get_holidays`; [job_card.py L878–888](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L878-L888) `JobCard.adjust_start_date_for_holiday`

---

<a id="e-mfg-rest-192"></a>

### E-MFG-REST-192 · Starting a job from the workstation

`state` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.Workstation.start_job` · applies to Workstation · confidence high

A POST call adds a time log with the given `from_time` and `employee` to a draft Job Card of this workstation and saves it. Write permission on the Job Card is required. The card must be a draft (`docstatus` 0) and belong to this workstation.

**Refused when**

- The user lacks the required permission on the Job Card.
- The Job Card is not a draft.
- The Job Card belongs to another workstation.

**Evidence** [workstation.py L206–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L206-L212) `Workstation.start_job`; [workstation.py L229–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L229-L245) `Workstation.get_open_job_card`

---

<a id="e-mfg-rest-193"></a>

### E-MFG-REST-193 · Completing and submitting a job

`state` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.Workstation.complete_job` · applies to Workstation · confidence high

A POST call requiring submit permission closes every time log without `to_time` at the given time. The first of them receives the whole quantity and the rest 0. The Job Card is saved and submitted. The card must be a draft (`docstatus` 0) and belong to this workstation.

**Refused when**

- The user lacks the required permission on the Job Card.
- The Job Card is not a draft.
- The Job Card belongs to another workstation.

**Edge cases**

- With no open time log the given quantity is not recorded.

**Evidence** [workstation.py L214–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L214-L227) `Workstation.complete_job`; [workstation.py L229–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L229-L245) `Workstation.get_open_job_card`

---

<a id="e-mfg-rest-194"></a>

### E-MFG-REST-194 · The Job Card must be a draft of this workstation

`validation` · trigger `called-by:Workstation.start_job (write permission), Workstation.complete_job (submit permission)` · applies to Workstation · confidence high

The Job Card must pass the permission check, have `docstatus` 0 and belong to this workstation.

**Refused when**

- Refused without the required permission.
- Refused when the Job Card is not a draft.
- Refused when the Job Card is for another workstation.

**Evidence** [workstation.py L229–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L229-L243) `Workstation.get_open_job_card`; [workstation.py L208–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L208-L208) `Workstation.start_job`; [workstation.py L216–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L216-L216) `Workstation.complete_job`

---

<a id="e-mfg-rest-195"></a>

### E-MFG-REST-195 · Job cards listed on the workstation dashboard

`report` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_job_cards` · applies to Workstation, Job Card · confidence high

With read permission on Job Card, up to 10 of the workstation's Job Cards are returned that are not subcontracted, have `docstatus` below 2 and are not Completed or Stopped, ordered by expected start and end date. Without the permission nothing is returned.

**Evidence** [workstation.py L246–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L246-L282) `get_job_cards`

---

<a id="e-mfg-rest-196"></a>

### E-MFG-REST-196 · Derived fields of dashboard job cards

`calculation` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_job_cards` · applies to Workstation, Job Card · confidence high

Status Open is renamed Not Started before the colour is chosen. The finished good unit comes from `finished_good` or else `production_item`. `make_material_request` is true when `for_quantity` exceeds `transferred_qty` or Manufacturing Settings `job_card_excess_transfer` is on. Time logs, links and the current user's employee are attached.

**Evidence** [workstation.py L284–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L284-L314) `get_job_cards`

---

<a id="e-mfg-rest-197"></a>

### E-MFG-REST-197 · Job card status colour

`data-model` · trigger `called-by:get_job_cards` · applies to Job Card · confidence high

Pending and Submitted are blue, In Process yellow, Open gray, Closed green and Work In Progress orange; any other status, including Not Started, is blue.

**Edge cases**

- A job card with status Open reaches this function as Not Started, so the gray entry is not used by the dashboard list.

**Evidence** [workstation.py L317–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L317-L327) `get_status_color`; [workstation.py L291–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L291-L297) `get_job_cards`

---

<a id="e-mfg-rest-198"></a>

### E-MFG-REST-198 · Raw materials of a Job Card

`validation` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_raw_materials` · applies to Job Card · confidence high

The caller needs read permission on the Job Card. Its item rows are returned; when there are none, the request is refused.

**Refused when**

- Refused without read permission on the Job Card.
- Refused when the Job Card has no raw materials.

**Evidence** [workstation.py L330–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L330-L353) `get_raw_materials`

---

<a id="e-mfg-rest-199"></a>

### E-MFG-REST-199 · Availability of Job Card materials

`calculation` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_raw_materials` · applies to Job Card · confidence high

Each row is checked in its `source_warehouse`, or in the work in progress warehouse when both `skip_material_transfer` and `backflush_from_wip_warehouse` are set. `stock_qty` is the Bin actual quantity there (0 without a Bin). A row is available when transfer is skipped and that stock covers `required_qty`; failing that, and also when transfer is not skipped, it is available when `transferred_qty` covers `required_qty`.

**Evidence** [workstation.py L355–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L355-L380) `get_raw_materials`

---

<a id="e-mfg-rest-200"></a>

### E-MFG-REST-200 · Time logs grouped per Job Card

`report` · trigger `called-by:get_job_cards` · applies to Job Card · confidence high

Time logs of the listed cards are read with employee, times and minutes, ordered by card and row number, and grouped per card.

**Evidence** [workstation.py L383–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L383-L403) `get_time_logs`

---

<a id="e-mfg-rest-201"></a>

### E-MFG-REST-201 · Operating window checks for a scheduled operation

`validation` · trigger `no production caller found` · applies to Workstation · confidence high

Only when both times are given: unless `allow_production_on_holidays` is set, holidays are checked, and unless `allow_overtime` is set, the working hours are checked.

**Settings**

- Manufacturing Settings `allow_production_on_holidays` and `allow_overtime`

**Open questions**

- No production caller of this check was found in the checkout; only tests call it.

**Evidence** [workstation.py L421–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L421-L427) `check_if_within_operating_hours`

---

<a id="e-mfg-rest-202"></a>

### E-MFG-REST-202 · Operation must fit into one working slot

`validation` · trigger `called-by:check_if_within_operating_hours` · applies to Workstation · confidence high

A workstation without working hours accepts anything. Otherwise at least one slot with start and end time must be as long as the operation; enabled status and the time of day are not considered.

**Refused when**

- Refused when the operation is longer than every working slot, asking to split it.

**Edge cases**

- When the workstation has working hour rows but none with both a start and an end time, the operation is refused.

**Open questions**

- No production caller of this check was found in the checkout; only tests call it.

**Evidence** [workstation.py L430–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L430-L450) `is_within_operating_hours`; [workstation.py L434–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L434-L450) `is_within_operating_hours`

**Tests cited** `TestWorkstation.test_validate_timings`

---

<a id="e-mfg-rest-203"></a>

### E-MFG-REST-203 · Operations may not span holidays

`validation` · trigger `called-by:check_if_within_operating_hours` · applies to Workstation · confidence high

With a holiday list, any holiday from the start date to the end date inclusive refuses the schedule and lists the dates.

**Refused when**

- Refused when the workstation is closed on one of the dates.

**Open questions**

- No production caller of this check was found in the checkout; only tests call it.

**Evidence** [workstation.py L453–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L453-L472) `check_workstation_for_holiday`

**Tests cited** `TestWorkstation.test_validate_timings`

---

<a id="e-mfg-rest-204"></a>

### E-MFG-REST-204 · Plant floor visualisation data

`report` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_workstations` · applies to Workstation, Plant Floor · confidence high

Read permission on Workstation is required, and without a plant floor nothing is returned. Enabled workstations of the floor are listed, optionally filtered by name, type and status, using the user's list permissions, ordered by creation, type and name.

**Refused when**

- Refused without read permission on Workstation.

**Evidence** [workstation.py L475–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L475-L507) `get_workstations`

---

<a id="e-mfg-rest-205"></a>

### E-MFG-REST-205 · Presentation values of floor workstations

`report` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.get_workstations` · applies to Workstation · confidence high

Each workstation gets a colour by status (red when the status is unknown or blank), links, and the on image when in Production or the off image with an off style otherwise. The colours are green for Production, gray for Off and Idle, red for Problem, yellow for Maintenance and blue for Setup.

**Evidence** [workstation.py L510–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L510-L522) `get_workstations`; [workstation.py L525–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L525-L533) `get_color_map`

---

<a id="e-mfg-rest-206"></a>

### E-MFG-REST-206 · Running a Job Card action from the dashboard

`permission` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.update_job_card` · applies to Job Card · confidence high

Only `start_timer`, `pause_job`, `resume_job` and `complete_job_card` may be run. Write permission on the Job Card is required. Employees given as JSON text are parsed and a text quantity is converted to a number before the method runs.

**Refused when**

- Refused for any other method name.
- Refused without write permission on the Job Card.

**Evidence** [workstation.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L536-L543) `<module>`; [workstation.py L546–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L546-L567) `update_job_card`

---

<a id="e-mfg-rest-207"></a>

### E-MFG-REST-207 · Checking a scanned Job Card

`validation` · trigger `api:erpnext.manufacturing.doctype.workstation.workstation.validate_job_card` · applies to Job Card · confidence high

With read permission, the Job Card's current status must equal the expected one; the planned quantity `for_quantity` is returned.

**Refused when**

- Refused when starting a card that is not Open.
- Refused when completing a card that is not in the expected state.
- Refused without read permission.

**Evidence** [workstation.py L570–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L570-L591) `validate_job_card`

---

<a id="e-mfg-rest-208"></a>

### E-MFG-REST-208 · Workstation dashboard links

`report` · trigger `client` · applies to Workstation · confidence high

The Workstation dashboard links BOM, Routing, Operation, Work Order and Job Card records and disables creating them from there.

**Evidence** [workstation_dashboard.py L4–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation_dashboard.py#L4-L24) `get_data`

---

<a id="e-mfg-rest-209"></a>

### E-MFG-REST-209 · One expense account per company

`validation` · trigger `validate` · applies to Workstation Operating Component · confidence high

Each company may appear in only one row of the `accounts` table of an operating component; rows are checked in order and the first repeated company stops the save.

**Refused when**

- Refused when a company is repeated, naming the row.

**Evidence** [workstation_operating_component.py L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.py#L26-L28) `WorkstationOperatingComponent.validate`; [workstation_operating_component.py L30–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.py#L30-L39) `WorkstationOperatingComponent.validate_duplicate_company`

---

<a id="e-mfg-rest-210"></a>

### E-MFG-REST-210 · Expense account must be a ledger of the company

`validation` · trigger `validate` · applies to Workstation Operating Component · confidence high

Each entered `expense_account` must be a non-group account with `root_type` Expense belonging to the row company. Rows without an account, or naming one that is not found, are skipped.

**Refused when**

- Refused when the account is a group, not an expense account or of another company.

**Edge cases**

- Whether the account is disabled is not tested.

**Evidence** [workstation_operating_component.py L41–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.py#L41-L65) `WorkstationOperatingComponent.validate_accounts`; [workstation_operating_component.py L49–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.py#L49-L60) `WorkstationOperatingComponent.validate_accounts`

---

<a id="e-mfg-rest-211"></a>

### E-MFG-REST-211 · Unique components on a workstation type

`validation` · trigger `validate` · applies to Workstation Type · confidence high

Each `operating_component` may appear only once in the cost rows of a Workstation Type.

**Refused when**

- Refused when an operating component is repeated.

**Evidence** [workstation_type.py L27–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L27-L28) `WorkstationType.validate`; [workstation_type.py L30–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L30-L40) `WorkstationType.validate_duplicate_operating_component`

---

<a id="e-mfg-rest-212"></a>

### E-MFG-REST-212 · Workstation type hour rate

`calculation` · trigger `before_save` · applies to Workstation Type · confidence high

`hour_rate` is the sum of the non-empty `operating_cost` values of the type's cost rows.

**Edge cases**

- Without cost rows the rate is set to 0; the sum is not rounded here.

**Formula**

hour_rate = sum(operating_cost)

**Evidence** [workstation_type.py L42–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L42-L43) `WorkstationType.before_save`; [workstation_type.py L45–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L45-L50) `WorkstationType.set_hour_rate`; [workstation_type.py L46–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L46-L50) `WorkstationType.set_hour_rate`

---

<a id="e-mfg-rest-213"></a>

### E-MFG-REST-213 · Changed type costs are pushed to unchanged workstations

`automation` · trigger `on_update` · applies to Workstation Type · confidence high

On an update (not on first save) where the map of component to cost changed, every workstation of the type whose costs still equal the type's old costs has its cost rows replaced by the new ones and is saved. Workstations with their own costs are left alone. Each such workstation is saved as the current user, so its own permission check and save validations run and a refusal there fails the type save.

**Edge cases**

- When the type had no costs before, the workstations that have no cost rows match and receive the new ones.
- A change that leaves the map of component to cost the same, such as reordering rows, changes nothing.

**Evidence** [workstation_type.py L52–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L52-L53) `WorkstationType.on_update`; [workstation_type.py L55–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L55-L72) `WorkstationType.update_workstation_costs`; [workstation_type.py L86–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L86-L92) `WorkstationType.get_workstations_with_costs`

**Tests cited** `TestWorkstationType.test_type_cost_change_reaches_its_workstations`

---

<a id="e-mfg-rest-214"></a>

### E-MFG-REST-214 · How workstations still following the type are found

`calculation` · trigger `called-by:update_workstation_costs` · applies to Workstation Type · confidence high

All workstations of the type are read with their cost rows, including disabled ones and those without rows, and compared as maps of component to numeric cost.

**Evidence** [workstation_type.py L74–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L74-L92) `WorkstationType.get_workstations_with_costs`; [workstation_type.py L95–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L95-L96) `get_cost_map`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-215"></a>

### E-MFG-REST-215 · Enabled workstations of a type

`report` · trigger `called-by:JobCard scheduling of an operation that names only a workstation type` · applies to Workstation Type · confidence high

The helper returns the names of enabled workstations (`disabled` 0) of a type, oldest first by creation.

**Evidence** [workstation_type.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L99-L104) `get_workstations`

**Tests cited** `TestWorkstationType.test_disabled_workstation_not_picked_for_type_only_operation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-216"></a>

### E-MFG-REST-216 · Receipt notification adds no context

`integration` · trigger `called-by:notification` · applies to Material Request · confidence high

The Material Request receipt notification adds nothing to the message context.

**Evidence** [material_request_receipt_notification.py L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/notification/material_request_receipt_notification/material_request_receipt_notification.py#L1-L3) `get_context`

---

<a id="e-mfg-rest-217"></a>

### E-MFG-REST-217 · BOM browser tree access

`permission` · trigger `api:erpnext.manufacturing.page.bom_browser.bom_browser.get_bom_tree` · applies to BOM · confidence high

A GET call for a BOM refuses an unknown name or a user without read permission on it, then returns the whole tree.

**Refused when**

- Refused when the BOM does not exist.
- Refused without read permission on the BOM.

**Evidence** [bom_browser.py L50–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L50-L61) `get_bom_tree`

---

<a id="e-mfg-rest-218"></a>

### E-MFG-REST-218 · BOM browser result

`report` · trigger `called-by:get_bom_tree` · applies to BOM · confidence high

The result holds the root BOM with its actual stock, the company currency, the nested component rows, each loaded BOM's item name, quantity and unit, the operations per BOM and whether stock is shown. A root that cannot be listed is refused.

**Refused when**

- Refused when the user may not read the root BOM.

**Evidence** [bom_browser.py L67–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L67-L71) `BOMTree.__init__`; [bom_browser.py L73–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L73-L94) `BOMTree.as_dict`

---

<a id="e-mfg-rest-219"></a>

### E-MFG-REST-219 · BOM browser loads sub BOMs level by level

`calculation` · trigger `called-by:as_dict` · applies to BOM · confidence high

Component rows are read, ordered by parent and row number, for readable BOMs of the current level; their sub BOMs not yet seen form the next level. Unreadable sub BOMs stay closed. Operations of those BOMs are read in the same way. No filter on the status or active flag of a sub BOM is applied.

**Evidence** [bom_browser.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L96-L114) `BOMTree.load`; [bom_browser.py L116–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L116-L134) `BOMTree.load_boms`

---

<a id="e-mfg-rest-220"></a>

### E-MFG-REST-220 · BOM browser nesting and cycle guard

`calculation` · trigger `called-by:as_dict` · applies to BOM · confidence high

Each component node carries the parent BOM quantity and unit and the item's stock. It is expanded only when its sub BOM was loaded and is not already among its ancestors. Quantities are per parent BOM quantity and are not multiplied down the levels.

**Edge cases**

- Any row naming a loaded sub BOM is expanded, whatever its `do_not_explode` or `is_phantom_item` flags.

**Evidence** [bom_browser.py L136–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L136-L151) `BOMTree.get_children`; [bom_browser.py L147–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L147-L148) `BOMTree.get_children`; [bom_browser.py L30–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L30-L31) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-221"></a>

### E-MFG-REST-221 · BOM browser stock figures

`calculation` · trigger `called-by:as_dict` · applies to BOM · confidence high

Without read permission on Bin no stock is shown. Otherwise the actual quantity of each item is summed over the non-group warehouses of the root BOM's company, applying user permissions.

**Edge cases**

- An item with no Bin in those warehouses shows 0, and so does every item when the company has no such warehouse.

**Evidence** [bom_browser.py L153–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L153-L174) `BOMTree.get_stock`; [bom_browser.py L163–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L163-L164) `BOMTree.get_stock`; [bom_browser.py L144–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L144-L144) `BOMTree.get_children`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-222"></a>

### E-MFG-REST-222 · BOM Explorer execution and columns

`report` · trigger `report:BOM Explorer` · applies to BOM Explorer report · confidence high

The report explodes the BOM given in the filter. Columns are item code, item name, BOM, phantom flag, quantity, unit, BOM level and description.

**Edge cases**

- The report itself makes no permission or status check on the chosen BOM or its sub BOMs.

**Evidence** [bom_explorer.py L9–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_explorer/bom_explorer.py#L9-L13) `execute`; [bom_explorer.py L16–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_explorer/bom_explorer.py#L16-L17) `get_data`; [bom_explorer.py L63–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_explorer/bom_explorer.py#L63-L84) `get_columns`; [bom_explorer.py L21–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_explorer/bom_explorer.py#L21-L37) `get_exploded_items`

---

<a id="e-mfg-rest-223"></a>

### E-MFG-REST-223 · BOM Explorer recursive quantities

`calculation` · trigger `report:BOM Explorer` · applies to BOM Explorer report · confidence high

Rows of a BOM are listed in row order, depth first, each with its level. The quantity shown is the row `qty` times the accumulated factor (1 at the top). For a sub BOM the factor becomes the previous factor times `stock_qty` divided by the sub BOM quantity. No status filter or cycle guard is applied.

**Formula**

shown quantity = qty * factor; factor for the sub BOM = factor * stock_qty / sub BOM quantity

**Evidence** [bom_explorer.py L20–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_explorer/bom_explorer.py#L20-L60) `get_exploded_items`

**Tests cited** `TestBOMExplorer.test_nested_bom_normalizes_and_accumulates_qty`

---

<a id="e-mfg-rest-224"></a>

### E-MFG-REST-224 · BOM operations listing filters

`report` · trigger `report:BOM Operations Time` · applies to BOM Operations Time report · confidence high

Operations of submitted, active BOMs are joined to their BOM, optionally narrowed by produced item, a list of BOMs and workstation.

**Edge cases**

- The query adds no user permission filter and no sort order.

**Evidence** [bom_operations_time.py L10–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.py#L10-L13) `execute`; [bom_operations_time.py L47–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.py#L47-L78) `get_filtered_data`; [bom_operations_time.py L51–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.py#L51-L78) `get_filtered_data`

---

<a id="e-mfg-rest-225"></a>

### E-MFG-REST-225 · BOM operations rows

`report` · trigger `report:BOM Operations Time` · applies to BOM Operations Time report · confidence high

Rows are grouped by BOM in first-seen order. The first row of a BOM shows its item, name and unit; later rows show only operation, workstation and `time_in_mins` with blank header fields. Every row carries the sub-assembly count.

**Evidence** [bom_operations_time.py L16–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.py#L16-L44) `get_data`; [bom_operations_time.py L105–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.py#L105-L106) `get_args`

---

<a id="e-mfg-rest-226"></a>

### E-MFG-REST-226 · Sub-assembly BOM count

`calculation` · trigger `report:BOM Operations Time` · applies to BOM Operations Time report · confidence high

`used_as_subassembly_items` is the number of distinct submitted, active parent BOMs that use the BOM as a component sub BOM, 0 when none.

**Evidence** [bom_operations_time.py L81–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.py#L81-L102) `get_bom_count`; [bom_operations_time.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.py#L41-L41) `get_data`

**Tests cited** `TestBOMOperationsTime.test_sub_assembly_bom_count_on_every_row`

---

<a id="e-mfg-rest-227"></a>

### E-MFG-REST-227 · BOM operations columns

`report` · trigger `report:BOM Operations Time` · applies to BOM Operations Time report · confidence high

Columns are BOM, item code, item name, unit, operation, workstation, time in minutes and sub-assembly BOM count.

**Evidence** [bom_operations_time.py L109–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.py#L109-L142) `get_columns`

---

<a id="e-mfg-rest-228"></a>

### E-MFG-REST-228 · BOM Stock Analysis chooses its mode

`report` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

With a non-zero `qty_to_make` the report compares requirement with stock; otherwise it shows how many finished items the stock can produce.

**Evidence** [bom_stock_analysis.py L14–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L14-L23) `execute`

---

<a id="e-mfg-rest-229"></a>

### E-MFG-REST-229 · BOM Stock Analysis display formatting

`report` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Quantities are shown as text with 2 decimals and no currency; rates with 2 decimals in the global default `currency`.

**Evidence** [bom_stock_analysis.py L26–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L26-L28) `fmt_qty`; [bom_stock_analysis.py L31–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L31-L34) `fmt_rate`

---

<a id="e-mfg-rest-230"></a>

### E-MFG-REST-230 · BOM Stock Analysis requirement and difference

`calculation` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

For each component, the per unit quantity is used when above 0, else 0. Required quantity is `qty_to_make` times that figure and the difference is actual stock minus required. The last purchase rate is shown, 0 when none, together with the manufacturers and part numbers joined into one text.

**Formula**

required_qty = qty_to_make * qty_per_unit; difference_qty = actual_qty - required_qty

**Evidence** [bom_stock_analysis.py L37–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L37-L69) `get_data_with_qty_to_make`

---

<a id="e-mfg-rest-231"></a>

### E-MFG-REST-231 · BOM Stock Analysis maximum producible with a target

`calculation` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

The producible count is the smallest whole number of units any component with a non-zero per unit quantity supports, 0 when there are no components. A blank row and then a bold Maximum Producible Items row carrying the count in `description` are appended.

**Edge cases**

- When components exist but all have a zero per unit quantity the minimum has no input and the report fails.
- A component with negative stock gives a negative count, which then is the minimum.

**Evidence** [bom_stock_analysis.py L71–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L71-L100) `get_data_with_qty_to_make`; [bom_stock_analysis.py L337–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L337-L338) `get_producible_qty`; [bom_stock_analysis.py L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L47-L47) `get_data_with_qty_to_make`

---

<a id="e-mfg-rest-232"></a>

### E-MFG-REST-232 · BOM Stock Analysis columns with a target

`report` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Columns are item, description, source BOM, manufacturer, manufacturer part number, quantity per unit, available, required, difference and last purchase rate.

**Evidence** [bom_stock_analysis.py L103–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L103-L131) `get_columns_with_qty_to_make`

---

<a id="e-mfg-rest-233"></a>

### E-MFG-REST-233 · BOM Stock Analysis without a target

`calculation` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Each component shows quantity per unit and available stock. Its producible count is computed only when the per unit quantity is above 0. The final bold row gives the minimum of those counts, 0 when there are none.

**Evidence** [bom_stock_analysis.py L134–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L134-L166) `get_data_without_qty_to_make`; [bom_stock_analysis.py L325–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L325-L334) `get_producible_fg_items`

---

<a id="e-mfg-rest-234"></a>

### E-MFG-REST-234 · BOM Stock Analysis columns without a target

`report` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Columns are item, description, source BOM, quantity per unit and available quantity.

**Evidence** [bom_stock_analysis.py L169–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L169-L182) `get_columns_without_qty_to_make`

---

<a id="e-mfg-rest-235"></a>

### E-MFG-REST-235 · Producible quantity rounding

`calculation` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Producible units are available quantity divided by quantity per unit, first rounded to 9 decimals and then rounded down.

**Formula**

producible = floor(round(available / per_unit, 9))

**Evidence** [bom_stock_analysis.py L337–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L337-L338) `get_producible_qty`

---

<a id="e-mfg-rest-236"></a>

### E-MFG-REST-236 · Component last purchase rates

`report` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

The rate shown is the `last_purchase_rate` stored on each component Item.

**Evidence** [bom_stock_analysis.py L185–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L185-L196) `batch_fetch_purchase_rates`

---

<a id="e-mfg-rest-237"></a>

### E-MFG-REST-237 · Stock considered by BOM Stock Analysis

`calculation` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Available stock is the Bin `actual_qty` summed per item. With a `warehouse` filter it covers that warehouse and everything inside its tree range. Without one it covers the warehouses of the company of the top BOM that the user is permitted to see.

**Edge cases**

- A selected warehouse is not checked against the user permissions or the company; if the warehouse record is not found the name is matched exactly.

**Evidence** [bom_stock_analysis.py L199–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L199-L232) `get_stock_qty_by_item`; [bom_stock_analysis.py L235–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L235-L239) `get_permitted_warehouses`; [bom_stock_analysis.py L208–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L208-L226) `get_stock_qty_by_item`

**Tests cited** `TestBOMStockAnalysis.test_stock_without_warehouse_is_limited_to_permitted_company_warehouses`

---

<a id="e-mfg-rest-238"></a>

### E-MFG-REST-238 · BOM components and quantity per unit

`calculation` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Components come from BOM Explosion Item when `show_exploded_view` is set, else from BOM Item. They are grouped by item, their `stock_qty` summed and divided by the BOM `quantity` (1 when empty or zero). Items without stock show 0. Exploded data is returned as is; direct items have phantom components expanded.

**Edge cases**

- Grouping is by item only, so for an item on several rows the description, `bom_no` and `is_phantom_item` come from one of them, not a defined one. The BOM filtered on is not checked for permission or status.

**Formula**

qty_per_unit = sum(stock_qty) / bom_quantity

**Evidence** [bom_stock_analysis.py L242–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L242-L272) `get_bom_data`; [bom_stock_analysis.py L259–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L259-L265) `get_bom_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-239"></a>

### E-MFG-REST-239 · Phantom components are expanded

`calculation` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Each component flagged `is_phantom_item` is replaced, in place, by the components of its sub BOM, recursively, their per unit quantity multiplied by the phantom row's. Stock is still taken from the top BOM company's warehouses.

**Edge cases**

- There is no guard against a BOM that contains itself.

**Evidence** [bom_stock_analysis.py L275–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L275-L297) `explode_phantom_boms`; [bom_stock_analysis.py L284–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L284-L286) `explode_phantom_boms`

**Tests cited** `TestBOMStockAnalysis.test_default_view_explodes_phantom_boms`

---

<a id="e-mfg-rest-240"></a>

### E-MFG-REST-240 · Duplicate items are merged after phantom expansion

`calculation` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

Only when something was expanded, rows of the same item are merged by adding the per unit quantities; the first row's other values are kept.

**Evidence** [bom_stock_analysis.py L297–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L297-L297) `explode_phantom_boms`; [bom_stock_analysis.py L300–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L300-L310) `merge_rows_by_item`

---

<a id="e-mfg-rest-241"></a>

### E-MFG-REST-241 · Manufacturer details per item

`report` · trigger `report:BOM Stock Analysis` · applies to BOM Stock Analysis report · confidence high

All Item Manufacturer records are collected per item: the list of manufacturers and the list of part numbers.

**Evidence** [bom_stock_analysis.py L313–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.py#L313-L322) `get_manufacturer_records`

---

<a id="e-mfg-rest-242"></a>

### E-MFG-REST-242 · BOM Variance Report columns

`report` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

Columns are work order, BOM No (only when no `bom_no` filter), finished good, ordered quantity, produced quantity, raw material, required quantity and consumed quantity.

**Evidence** [bom_variance_report.py L15–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L15-L19) `execute`; [bom_variance_report.py L22–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L22-L69) `get_columns`

---

<a id="e-mfg-rest-243"></a>

### E-MFG-REST-243 · Work orders in the variance report

`report` · trigger `report:BOM Variance Report` · applies to BOM Variance Report · confidence high

Only submitted Work Orders with `produced_qty` above 0 that the user may read are listed. A `work_order` filter selects one; otherwise a `bom_no` filter selects those of that BOM.

**Evidence** [bom_variance_report.py L72–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L72-L82) `get_data`; [bom_variance_report.py L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.py#L108-L114) `get_work_order_query`

---
