---
title: "E-STK-RCPT-DLV: rules 713 to 832"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 7 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 7 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-713"></a>

### E-STK-RCPT-DLV-713 · Purchase Receipt · Currency fields from base_total

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Currency` field type to `base_total`, `base_net_total`, `total`, `net_total`, `base_taxes_and_charges_added`, `base_taxes_and_charges_deducted`, `base_total_taxes_and_charges`, `taxes_and_charges_added`, `taxes_and_charges_deducted`, `total_taxes_and_charges`, `base_discount_amount`, `discount_amount`. For `base_total`, `base_net_total`, `base_taxes_and_charges_added`, `base_taxes_and_charges_deducted`, `base_total_taxes_and_charges`, `base_discount_amount`, the currency reference is `Company:company:default_currency`. For `total`, `net_total`, `taxes_and_charges_added`, `taxes_and_charges_deducted`, `total_taxes_and_charges`, `discount_amount`, the currency reference is `currency`.

**Conditions**

- For `base_total`, `base_net_total`, `base_taxes_and_charges_added`, `base_taxes_and_charges_deducted`, `base_total_taxes_and_charges`, `base_discount_amount`, the currency reference is `Company:company:default_currency`.
- For `total`, `net_total`, `taxes_and_charges_added`, `taxes_and_charges_deducted`, `total_taxes_and_charges`, `discount_amount`, the currency reference is `currency`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L562–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L562-L582) `<module>`; [purchase_receipt.json L587–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L587-L603) `<module>`; [purchase_receipt.json L679–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L679-L708) `<module>`; [purchase_receipt.json L715–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L715-L742) `<module>`; [purchase_receipt.json L757–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L757-L764) `<module>`; [purchase_receipt.json L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L775-L781) `<module>`

---

<a id="e-stk-rcpt-dlv-714"></a>

### E-STK-RCPT-DLV-714 · Purchase Receipt · Currency fields from base_grand_total

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Currency` field type to `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, `grand_total`, `rounding_adjustment`, `rounded_total`. For `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, the currency reference is `Company:company:default_currency`. For `grand_total`, `rounding_adjustment`, `rounded_total`, the currency reference is `currency`.

**Conditions**

- For `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, the currency reference is `Company:company:default_currency`.
- For `grand_total`, `rounding_adjustment`, `rounded_total`, the currency reference is `currency`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L782–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L782-L801) `<module>`; [purchase_receipt.json L812–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L812-L821) `<module>`; [purchase_receipt.json L826–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L826-L855) `<module>`

---

<a id="e-stk-rcpt-dlv-715"></a>

### E-STK-RCPT-DLV-715 · Purchase Receipt · Percent fields from per_billed

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Percent` field type to `per_billed`, `per_returned`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L943–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L943-L951) `<module>`; [purchase_receipt.json L1117–1126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1117-L1126) `<module>`

---

<a id="e-stk-rcpt-dlv-716"></a>

### E-STK-RCPT-DLV-716 · Purchase Receipt · reqd from naming_series

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt requires a value for `naming_series`, `supplier`, `posting_date`, `posting_time`, `company`, `currency`, `conversion_rate`, `items`, `base_net_total`, `status`.

**Conditions**

- The field definition for Purchase Receipt requires a value for `naming_series`, `supplier`, `posting_date`, `posting_time`, `company`, `currency`, `conversion_rate`, `items`, `base_net_total`, `status`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L178–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L178-L203) `<module>`; [purchase_receipt.json L227–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L227-L253) `<module>`; [purchase_receipt.json L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L263-L276) `<module>`; [purchase_receipt.json L369–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L369-L390) `<module>`; [purchase_receipt.json L498–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L498-L507) `<module>`; [purchase_receipt.json L570–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L570-L582) `<module>`; [purchase_receipt.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L904) `<module>`

---

<a id="e-stk-rcpt-dlv-717"></a>

### E-STK-RCPT-DLV-717 · Purchase Receipt · read_only from supplier_name

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt marks these fields as read-only by default, `supplier_name`, `is_return`, `return_against`, `address_display`, `contact_display`, `contact_mobile`, `contact_email`, `shipping_address_display`, `use_transaction_date_exchange_rate`, `price_list_currency`, `is_subcontracted`, `pricing_rules`, `raw_material_details`, `total_qty`, `base_total`, `base_net_total`, `total`, `net_total`.

**Conditions**

- The field definition for Purchase Receipt marks these fields as read-only by default, `supplier_name`, `is_return`, `return_against`, `address_display`, `contact_display`, `contact_mobile`, `contact_email`, `shipping_address_display`, `use_transaction_date_exchange_rate`, `price_list_currency`, `is_subcontracted`, `pricing_rules`, `raw_material_details`, `total_qty`, `base_total`, `base_net_total`, `total`, `net_total`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L204-L213) `<module>`; [purchase_receipt.json L277–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L277-L296) `<module>`; [purchase_receipt.json L316–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L316-L342) `<module>`; [purchase_receipt.json L354–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L354-L360) `<module>`; [purchase_receipt.json L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L391-L398) `<module>`; [purchase_receipt.json L413–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L413-L421) `<module>`; [purchase_receipt.json L467–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L467-L476) `<module>`; [purchase_receipt.json L514–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L514-L520) `<module>`; [purchase_receipt.json L530–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L530-L540) `<module>`; [purchase_receipt.json L556–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L556-L582) `<module>`; [purchase_receipt.json L587–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L587-L603) `<module>`

---

<a id="e-stk-rcpt-dlv-718"></a>

### E-STK-RCPT-DLV-718 · Purchase Receipt · read_only from total_net_weight

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt marks these fields as read-only by default, `total_net_weight`, `other_charges_calculation`, `base_taxes_and_charges_added`, `base_taxes_and_charges_deducted`, `base_total_taxes_and_charges`, `taxes_and_charges_added`, `taxes_and_charges_deducted`, `total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_in_words`, `base_rounded_total`, `grand_total`, `rounding_adjustment`, `rounded_total`, `in_words`, `status`.

**Conditions**

- The field definition for Purchase Receipt marks these fields as read-only by default, `total_net_weight`, `other_charges_calculation`, `base_taxes_and_charges_added`, `base_taxes_and_charges_deducted`, `base_total_taxes_and_charges`, `taxes_and_charges_added`, `taxes_and_charges_deducted`, `total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_in_words`, `base_rounded_total`, `grand_total`, `rounding_adjustment`, `rounded_total`, `in_words`, `status`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L604–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L604-L611) `<module>`; [purchase_receipt.json L664–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L664-L672) `<module>`; [purchase_receipt.json L679–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L679-L708) `<module>`; [purchase_receipt.json L715–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L715-L742) `<module>`; [purchase_receipt.json L757–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L757-L764) `<module>`; [purchase_receipt.json L782–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L782-L821) `<module>`; [purchase_receipt.json L826–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L826-L865) `<module>`; [purchase_receipt.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L904) `<module>`

---

<a id="e-stk-rcpt-dlv-719"></a>

### E-STK-RCPT-DLV-719 · Purchase Receipt · read_only from amended_from

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt marks these fields as read-only by default, `amended_from`, `per_billed`, `auto_repeat`, `language`, `is_internal_supplier`, `inter_company_reference`, `billing_address_display`, `per_returned`, `represents_company`, `is_old_subcontracting_flow`, `subcontracting_receipt`, `dispatch_address_display`.

**Conditions**

- The field definition for Purchase Receipt marks these fields as read-only by default, `amended_from`, `per_billed`, `auto_repeat`, `language`, `is_internal_supplier`, `inter_company_reference`, `billing_address_display`, `per_returned`, `represents_company`, `is_old_subcontracting_flow`, `subcontracting_receipt`, `dispatch_address_display`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L905–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L905-L919) `<module>`; [purchase_receipt.json L943–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L943-L951) `<module>`; [purchase_receipt.json L957–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L957-L965) `<module>`; [purchase_receipt.json L992–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L992-L997) `<module>`; [purchase_receipt.json L1075–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1075-L1092) `<module>`; [purchase_receipt.json L1105–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1105-L1110) `<module>`; [purchase_receipt.json L1117–1126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1117-L1126) `<module>`; [purchase_receipt.json L1135–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1135-L1143) `<module>`; [purchase_receipt.json L1160–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1160-L1167) `<module>`; [purchase_receipt.json L1252–1260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1252-L1260) `<module>`; [purchase_receipt.json L1268–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1268-L1274) `<module>`

---

<a id="e-stk-rcpt-dlv-720"></a>

### E-STK-RCPT-DLV-720 · Purchase Receipt · no_copy from naming_series

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt excludes these fields from copying, `naming_series`, `posting_date`, `posting_time`, `is_return`, `return_against`, `use_transaction_date_exchange_rate`, `rejected_warehouse`, `supplier_warehouse`, `supplied_items`, `other_charges_calculation`, `base_rounding_adjustment`, `rounding_adjustment`, `rounded_total`, `status`, `amended_from`, `per_billed`, `auto_repeat`, `select_print_heading`.

**Conditions**

- The field definition for Purchase Receipt excludes these fields from copying, `naming_series`, `posting_date`, `posting_time`, `is_return`, `return_against`, `use_transaction_date_exchange_rate`, `rejected_warehouse`, `supplier_warehouse`, `supplied_items`, `other_charges_calculation`, `base_rounding_adjustment`, `rounding_adjustment`, `rounded_total`, `status`, `amended_from`, `per_billed`, `auto_repeat`, `select_print_heading`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L178–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L178-L189) `<module>`; [purchase_receipt.json L227–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L227-L253) `<module>`; [purchase_receipt.json L277–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L277-L296) `<module>`; [purchase_receipt.json L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L391-L398) `<module>`; [purchase_receipt.json L452–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L452-L462) `<module>`; [purchase_receipt.json L477–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L477-L490) `<module>`; [purchase_receipt.json L541–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L541-L550) `<module>`; [purchase_receipt.json L664–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L664-L672) `<module>`; [purchase_receipt.json L792–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L792-L801) `<module>`; [purchase_receipt.json L836–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L836-L855) `<module>`; [purchase_receipt.json L888–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L919) `<module>`; [purchase_receipt.json L943–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L943-L951) `<module>`; [purchase_receipt.json L957–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L957-L965) `<module>`; [purchase_receipt.json L980–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L980-L991) `<module>`

---

<a id="e-stk-rcpt-dlv-721"></a>

### E-STK-RCPT-DLV-721 · Purchase Receipt · no_copy from lr_no

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt excludes these fields from copying, `lr_no`, `lr_date`, `inter_company_reference`, `per_returned`, `item_wise_tax_details`, `title`.

**Conditions**

- The field definition for Purchase Receipt excludes these fields from copying, `lr_no`, `lr_date`, `inter_company_reference`, `per_returned`, `item_wise_tax_details`, `title`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1055–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1055-L1074) `<module>`; [purchase_receipt.json L1083–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1083-L1092) `<module>`; [purchase_receipt.json L1117–1126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1117-L1126) `<module>`; [purchase_receipt.json L1282–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1282-L1289) `<module>`; [purchase_receipt.json L1305–1312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1305-L1312) `<module>`

---

<a id="e-stk-rcpt-dlv-722"></a>

### E-STK-RCPT-DLV-722 · Purchase Receipt · hidden from amended_from

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt hides these fields by default, `amended_from`, `range`, `other_details`, `is_old_subcontracting_flow`, `item_wise_tax_details`.

**Conditions**

- The field definition for Purchase Receipt hides these fields by default, `amended_from`, `range`, `other_details`, `is_old_subcontracting_flow`, `item_wise_tax_details`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L905–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L905-L928) `<module>`; [purchase_receipt.json L1010–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1010-L1020) `<module>`; [purchase_receipt.json L1160–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1160-L1167) `<module>`; [purchase_receipt.json L1282–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1282-L1289) `<module>`

---

<a id="e-stk-rcpt-dlv-723"></a>

### E-STK-RCPT-DLV-723 · Purchase Receipt · allow_on_submit from letter_head

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt permits changes after submission to `letter_head`, `select_print_heading`, `group_same_items`, `title`.

**Conditions**

- The field definition for Purchase Receipt permits changes after submission to `letter_head`, `select_print_heading`, `group_same_items`, `title`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L972–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L972-L991) `<module>`; [purchase_receipt.json L998–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L998-L1005) `<module>`; [purchase_receipt.json L1305–1312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1305-L1312) `<module>`

---

<a id="e-stk-rcpt-dlv-724"></a>

### E-STK-RCPT-DLV-724 · Purchase Receipt · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt permits initial assignment only for `naming_series`.

**Conditions**

- The field definition for Purchase Receipt permits initial assignment only for `naming_series`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L178–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L178-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-725"></a>

### E-STK-RCPT-DLV-725 · Purchase Receipt · ignore_user_permissions from rejected_warehouse

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt marks these fields to ignore user permission filtering, `rejected_warehouse`, `supplier_warehouse`, `amended_from`, `set_from_warehouse`, `represents_company`.

**Conditions**

- The field definition for Purchase Receipt marks these fields to ignore user permission filtering, `rejected_warehouse`, `supplier_warehouse`, `amended_from`, `set_from_warehouse`, `represents_company`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L452–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L452-L462) `<module>`; [purchase_receipt.json L477–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L477-L490) `<module>`; [purchase_receipt.json L905–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L905-L919) `<module>`; [purchase_receipt.json L1127–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1127-L1143) `<module>`

---

<a id="e-stk-rcpt-dlv-726"></a>

### E-STK-RCPT-DLV-726 · Purchase Receipt · is_virtual from last_scanned_warehouse

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt declares these fields virtual, `last_scanned_warehouse`.

**Conditions**

- The field definition for Purchase Receipt declares these fields virtual, `last_scanned_warehouse`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1275–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1275-L1281) `<module>`

---

<a id="e-stk-rcpt-dlv-727"></a>

### E-STK-RCPT-DLV-727 · Purchase Receipt · remember_last_selected_value from company

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt remembers the last selection for `company`.

**Conditions**

- The field definition for Purchase Receipt remembers the last selection for `company`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L263-L276) `<module>`

---

<a id="e-stk-rcpt-dlv-728"></a>

### E-STK-RCPT-DLV-728 · Purchase Receipt · permission level for ignore_pricing_rule

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

When constructing the Purchase Receipt form, use the permission level `1` for `ignore_pricing_rule`.

**Conditions**

- When constructing the Purchase Receipt form, use the permission level `1` for `ignore_pricing_rule`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L430–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L430-L437) `<module>`

---

<a id="e-stk-rcpt-dlv-729"></a>

### E-STK-RCPT-DLV-729 · Purchase Receipt · declared decimal precision for conversion_rate

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

When constructing the Purchase Receipt form, use the declared decimal precision `9` for `conversion_rate`, `plc_conversion_rate`.

**Conditions**

- When constructing the Purchase Receipt form, use the declared decimal precision `9` for `conversion_rate`, `plc_conversion_rate`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L380-L390) `<module>`; [purchase_receipt.json L422–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L422-L429) `<module>`

---

<a id="e-stk-rcpt-dlv-730"></a>

### E-STK-RCPT-DLV-730 · Purchase Receipt · initial default for posting_date

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When constructing the Purchase Receipt form, use the initial default `Today` for `posting_date`.

**Conditions**

- When constructing the Purchase Receipt form, use the initial default `Today` for `posting_date`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L227–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L227-L240) `<module>`

---

<a id="e-stk-rcpt-dlv-731"></a>

### E-STK-RCPT-DLV-731 · Purchase Receipt · initial default for posting_time

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When constructing the Purchase Receipt form, use the initial default `Now` for `posting_time`.

**Conditions**

- When constructing the Purchase Receipt form, use the initial default `Now` for `posting_time`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L241–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L241-L253) `<module>`

---

<a id="e-stk-rcpt-dlv-732"></a>

### E-STK-RCPT-DLV-732 · Purchase Receipt · initial default for set_posting_time

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When constructing the Purchase Receipt form, use the initial default `0` for `set_posting_time`, `is_return`, `use_transaction_date_exchange_rate`, `ignore_pricing_rule`, `is_subcontracted`, `disable_rounded_total`, `group_same_items`, `is_internal_supplier`, `apply_putaway_rule`, `is_old_subcontracting_flow`.

**Conditions**

- When constructing the Purchase Receipt form, use the initial default `0` for `set_posting_time`, `is_return`, `use_transaction_date_exchange_rate`, `ignore_pricing_rule`, `is_subcontracted`, `disable_rounded_total`, `group_same_items`, `is_internal_supplier`, `apply_putaway_rule`, `is_old_subcontracting_flow`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L254–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L254-L262) `<module>`; [purchase_receipt.json L277–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L277-L285) `<module>`; [purchase_receipt.json L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L391-L398) `<module>`; [purchase_receipt.json L430–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L430-L437) `<module>`; [purchase_receipt.json L467–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L467-L476) `<module>`; [purchase_receipt.json L866–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L866-L871) `<module>`; [purchase_receipt.json L998–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L998-L1005) `<module>`; [purchase_receipt.json L1075–1082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1075-L1082) `<module>`; [purchase_receipt.json L1111–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1111-L1116) `<module>`; [purchase_receipt.json L1160–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1160-L1167) `<module>`

---

<a id="e-stk-rcpt-dlv-733"></a>

### E-STK-RCPT-DLV-733 · Purchase Receipt · initial default for apply_discount_on

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When constructing the Purchase Receipt form, use the initial default `Grand Total` for `apply_discount_on`.

**Conditions**

- When constructing the Purchase Receipt form, use the initial default `Grand Total` for `apply_discount_on`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L749–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L749-L756) `<module>`

---

<a id="e-stk-rcpt-dlv-734"></a>

### E-STK-RCPT-DLV-734 · Purchase Receipt · initial default for status

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When constructing the Purchase Receipt form, use the initial default `Draft` for `status`.

**Conditions**

- When constructing the Purchase Receipt form, use the initial default `Draft` for `status`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L904) `<module>`

---

<a id="e-stk-rcpt-dlv-735"></a>

### E-STK-RCPT-DLV-735 · Purchase Receipt · field length for base_in_words

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

When constructing the Purchase Receipt form, use the field length `240` for `base_in_words`, `in_words`.

**Conditions**

- When constructing the Purchase Receipt form, use the field length `240` for `base_in_words`, `in_words`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L802–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L802-L811) `<module>`; [purchase_receipt.json L856–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L856-L865) `<module>`

---

<a id="e-stk-rcpt-dlv-736"></a>

### E-STK-RCPT-DLV-736 · Purchase Receipt · linked defaults for supplier_name

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When fetching linked values on Purchase Receipt, use these field mappings. Populate `supplier_name` from `supplier.supplier_name`. Populate `is_internal_supplier` from `supplier.is_internal_supplier`. Populate `represents_company` from `supplier.represents_company`.

**Conditions**

- When fetching linked values on Purchase Receipt, use these field mappings.

**Steps**

1. When fetching linked values on Purchase Receipt, use these field mappings.
2. Populate `supplier_name` from `supplier.supplier_name`.
3. Populate `is_internal_supplier` from `supplier.is_internal_supplier`.
4. Populate `represents_company` from `supplier.represents_company`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L204-L213) `<module>`; [purchase_receipt.json L1075–1082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1075-L1082) `<module>`; [purchase_receipt.json L1135–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1135-L1143) `<module>`

---

<a id="e-stk-rcpt-dlv-737"></a>

### E-STK-RCPT-DLV-737 · Purchase Receipt · depends_on for supplier_name

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `supplier_name` when the field `supplier` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `supplier_name` when the field `supplier` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L204-L213) `<module>`

---

<a id="e-stk-rcpt-dlv-738"></a>

### E-STK-RCPT-DLV-738 · Purchase Receipt · depends_on for set_posting_time

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `set_posting_time` when the field `docstatus` equals `0`. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `set_posting_time` when the field `docstatus` equals `0`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L254–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L254-L262) `<module>`

---

<a id="e-stk-rcpt-dlv-739"></a>

### E-STK-RCPT-DLV-739 · Purchase Receipt · depends_on for return_against

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `return_against` when the field `is_return` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `return_against` when the field `is_return` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L286–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L286-L296) `<module>`

---

<a id="e-stk-rcpt-dlv-740"></a>

### E-STK-RCPT-DLV-740 · Purchase Receipt · depends_on for price_list_currency

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `price_list_currency`, `plc_conversion_rate` when the field `buying_price_list` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `price_list_currency`, `plc_conversion_rate` when the field `buying_price_list` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L413–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L413-L429) `<module>`

---

<a id="e-stk-rcpt-dlv-741"></a>

### E-STK-RCPT-DLV-741 · Purchase Receipt · depends_on for supplier_warehouse

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `supplier_warehouse` when the field `is_subcontracted` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `supplier_warehouse` when the field `is_subcontracted` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L477–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L477-L490) `<module>`

---

<a id="e-stk-rcpt-dlv-742"></a>

### E-STK-RCPT-DLV-742 · Purchase Receipt · depends_on for get_current_stock

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `get_current_stock` when the field `supplied_items` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `get_current_stock` when the field `supplied_items` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L521–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L521-L529) `<module>`

---

<a id="e-stk-rcpt-dlv-743"></a>

### E-STK-RCPT-DLV-743 · Purchase Receipt · depends_on for total_net_weight

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `total_net_weight` when the field `total_net_weight` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `total_net_weight` when the field `total_net_weight` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L604–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L604-L611) `<module>`

---

<a id="e-stk-rcpt-dlv-744"></a>

### E-STK-RCPT-DLV-744 · Purchase Receipt · depends_on for base_rounding_adjustment

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `base_rounding_adjustment`, `rounding_adjustment`, `rounded_total` when the field `disable_rounded_total` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `base_rounding_adjustment`, `rounding_adjustment`, `rounded_total` when the field `disable_rounded_total` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L792–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L792-L801) `<module>`; [purchase_receipt.json L836–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L836-L855) `<module>`

---

<a id="e-stk-rcpt-dlv-745"></a>

### E-STK-RCPT-DLV-745 · Purchase Receipt · depends_on for per_returned

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `per_returned` when the field `__islocal` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `per_returned` when the field `__islocal` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1117–1126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1117-L1126) `<module>`

---

<a id="e-stk-rcpt-dlv-746"></a>

### E-STK-RCPT-DLV-746 · Purchase Receipt · depends_on for set_from_warehouse

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `set_from_warehouse` when the field `is_internal_supplier` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `set_from_warehouse` when the field `is_internal_supplier` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1127–1134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1127-L1134) `<module>`

---

<a id="e-stk-rcpt-dlv-747"></a>

### E-STK-RCPT-DLV-747 · Purchase Receipt · depends_on for named_place

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `named_place` when the field `incoterm` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `named_place` when the field `incoterm` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1246–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1246-L1251) `<module>`

---

<a id="e-stk-rcpt-dlv-748"></a>

### E-STK-RCPT-DLV-748 · Purchase Receipt · depends_on for subcontracting_receipt

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `subcontracting_receipt` when the field `subcontracting_receipt` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `subcontracting_receipt` when the field `subcontracting_receipt` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1252–1260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1252-L1260) `<module>`

---

<a id="e-stk-rcpt-dlv-749"></a>

### E-STK-RCPT-DLV-749 · Purchase Receipt · depends_on for last_scanned_warehouse

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `last_scanned_warehouse` when the field `last_scanned_warehouse` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, show `last_scanned_warehouse` when the field `last_scanned_warehouse` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1275–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1275-L1281) `<module>`

---

<a id="e-stk-rcpt-dlv-750"></a>

### E-STK-RCPT-DLV-750 · Purchase Receipt · read_only_depends_on for currency

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, make read-only `currency` when the field `inter_company_reference` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, make read-only `currency` when the field `inter_company_reference` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L369–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L369-L379) `<module>`

---

<a id="e-stk-rcpt-dlv-751"></a>

### E-STK-RCPT-DLV-751 · Purchase Receipt · collapsible_depends_on for currency_and_price_list

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, apply the collapse condition to `currency_and_price_list` when the field `currency` is truthy and the field `currency` differs from `erpnext.`get_currency`(doc.company)`. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, apply the collapse condition to `currency_and_price_list` when the field `currency` is truthy and the field `currency` differs from `erpnext.`get_currency`(doc.company)`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L361–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L361-L368) `<module>`

---

<a id="e-stk-rcpt-dlv-752"></a>

### E-STK-RCPT-DLV-752 · Purchase Receipt · collapsible_depends_on for raw_material_details

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, apply the collapse condition to `raw_material_details` when the field `supplied_items` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, apply the collapse condition to `raw_material_details` when the field `supplied_items` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L530–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L530-L540) `<module>`

---

<a id="e-stk-rcpt-dlv-753"></a>

### E-STK-RCPT-DLV-753 · Purchase Receipt · collapsible_depends_on for transporter_info

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, apply the collapse condition to `transporter_info` when the field `transporter_name` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt form, apply the collapse condition to `transporter_info` when the field `transporter_name` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1034–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1034-L1041) `<module>`

---

<a id="e-stk-rcpt-dlv-754"></a>

### E-STK-RCPT-DLV-754 · Purchase Receipt Item · identity and lifecycle

`naming` · trigger `before_insert` · applies to Purchase Receipt Item · confidence high

Purchase Receipt Item is a child table. It has no independent submission stage. Generate a random hash for the name. The configured sort is `creation` in descending order.

**Conditions**

- Generate a random hash for the name.

**Edge cases**

- It has no independent submission stage.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L4-L6) `<module>`; [purchase_receipt_item.json L1174–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1174-L1174) `<module>`; [purchase_receipt_item.json L1179–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1179-L1180) `<module>`; [purchase_receipt_item.json L1185–1186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1185-L1186) `<module>`

---

<a id="e-stk-rcpt-dlv-755"></a>

### E-STK-RCPT-DLV-755 · Purchase Receipt Item · Data fields from barcode

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Data` field type to `barcode`, `supplier_part_no`, `item_name`, `purchase_order_item`, `material_request_item`, `manufacturer_part_no`, `purchase_receipt_item`, `delivery_note_item`, `delivery_note_packed_item`, `purchase_invoice_item`, `sales_order_item`, `subcontracting_receipt_item`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L141–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L141-L145) `<module>`; [purchase_receipt_item.json L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L165-L171) `<module>`; [purchase_receipt_item.json L176–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L176-L184) `<module>`; [purchase_receipt_item.json L616–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L616-L629) `<module>`; [purchase_receipt_item.json L780–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L780-L787) `<module>`; [purchase_receipt_item.json L820–824](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L820-L824) `<module>`; [purchase_receipt_item.json L852–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L852-L861) `<module>`; [purchase_receipt_item.json L913–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L913-L930) `<module>`; [purchase_receipt_item.json L981–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L981-L990) `<module>`; [purchase_receipt_item.json L1101–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1101-L1121) `<module>`

---

<a id="e-stk-rcpt-dlv-756"></a>

### E-STK-RCPT-DLV-756 · Purchase Receipt Item · Link fields from item_code

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Link` field type to `item_code`, `uom`, `stock_uom`, `weight_uom`, `warehouse`, `rejected_warehouse`, `quality_inspection`, `purchase_order`, `item_tax_template`, `project`, `cost_center`, `bom`. For `item_code`, the linked document type is `Item`. For `uom`, `stock_uom`, `weight_uom`, the linked document type is `UOM`. For `warehouse`, `rejected_warehouse`, the linked document type is `Warehouse`. For `quality_inspection`, the linked document type is `Quality Inspection`. For `purchase_order`, the linked document type is `Purchase Order`. For `item_tax_template`, the linked document type is `Item Tax Template`. For `project`, the linked document type is `Project`. For `cost_center`, the linked document type is `Cost Center`. For `bom`, the linked document type is `BOM`.

**Conditions**

- For `item_code`, the linked document type is `Item`.
- For `uom`, `stock_uom`, `weight_uom`, the linked document type is `UOM`.
- For `warehouse`, `rejected_warehouse`, the linked document type is `Warehouse`.
- For `quality_inspection`, the linked document type is `Quality Inspection`.
- For `purchase_order`, the linked document type is `Purchase Order`.
- For `item_tax_template`, the linked document type is `Item Tax Template`.
- For `project`, the linked document type is `Project`.
- For `cost_center`, the linked document type is `Cost Center`.
- For `bom`, the linked document type is `BOM`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L150–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L150-L164) `<module>`; [purchase_receipt_item.json L263–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L263-L287) `<module>`; [purchase_receipt_item.json L492–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L492-L497) `<module>`; [purchase_receipt_item.json L503–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L503-L538) `<module>`; [purchase_receipt_item.json L553–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L553-L565) `<module>`; [purchase_receipt_item.json L593–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L593-L615) `<module>`; [purchase_receipt_item.json L642–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L642-L652) `<module>`

---

<a id="e-stk-rcpt-dlv-757"></a>

### E-STK-RCPT-DLV-757 · Purchase Receipt Item · Link fields from brand

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Link` field type to `brand`, `item_group`, `material_request`, `expense_account`, `manufacturer`, `asset_location`, `asset_category`, `from_warehouse`, `putaway_rule`, `purchase_invoice`, `product_bundle`, `provisional_expense_account`. For `brand`, the linked document type is `Brand`. For `item_group`, the linked document type is `Item Group`. For `material_request`, the linked document type is `Material Request`. For `expense_account`, `provisional_expense_account`, the linked document type is `Account`. For `manufacturer`, the linked document type is `Manufacturer`. For `asset_location`, the linked document type is `Location`. For `asset_category`, the linked document type is `Asset Category`. For `from_warehouse`, the linked document type is `Warehouse`. For `putaway_rule`, the linked document type is `Putaway Rule`. For `purchase_invoice`, the linked document type is `Purchase Invoice`. For `product_bundle`, the linked document type is `Product Bundle`.

**Conditions**

- For `brand`, the linked document type is `Brand`.
- For `item_group`, the linked document type is `Item Group`.
- For `material_request`, the linked document type is `Material Request`.
- For `expense_account`, `provisional_expense_account`, the linked document type is `Account`.
- For `manufacturer`, the linked document type is `Manufacturer`.
- For `asset_location`, the linked document type is `Location`.
- For `asset_category`, the linked document type is `Asset Category`.
- For `from_warehouse`, the linked document type is `Warehouse`.
- For `putaway_rule`, the linked document type is `Putaway Rule`.
- For `purchase_invoice`, the linked document type is `Purchase Invoice`.
- For `product_bundle`, the linked document type is `Product Bundle`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L681–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L681-L703) `<module>`; [purchase_receipt_item.json L773–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L773-L779) `<module>`; [purchase_receipt_item.json L788–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L788-L794) `<module>`; [purchase_receipt_item.json L810–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L810-L815) `<module>`; [purchase_receipt_item.json L825–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L825-L851) `<module>`; [purchase_receipt_item.json L867–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L867-L875) `<module>`; [purchase_receipt_item.json L974–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L974-L980) `<module>`; [purchase_receipt_item.json L991–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L991-L1003) `<module>`

---

<a id="e-stk-rcpt-dlv-758"></a>

### E-STK-RCPT-DLV-758 · Purchase Receipt Item · Link fields from serial_and_batch_bundle

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Link` field type to `serial_and_batch_bundle`, `batch_no`, `rejected_serial_and_batch_bundle`, `wip_composite_asset`, `sales_order`. For `serial_and_batch_bundle`, `rejected_serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`. For `batch_no`, the linked document type is `Batch`. For `wip_composite_asset`, the linked document type is `Asset`. For `sales_order`, the linked document type is `Sales Order`.

**Conditions**

- For `serial_and_batch_bundle`, `rejected_serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`.
- For `batch_no`, the linked document type is `Batch`.
- For `wip_composite_asset`, the linked document type is `Asset`.
- For `sales_order`, the linked document type is `Sales Order`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1021–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1021-L1030) `<module>`; [purchase_receipt_item.json L1048–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1048-L1063) `<module>`; [purchase_receipt_item.json L1085–1100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1085-L1100) `<module>`

---

<a id="e-stk-rcpt-dlv-759"></a>

### E-STK-RCPT-DLV-759 · Purchase Receipt Item · Text Editor fields from description

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Text Editor` field type to `description`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L191–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L191-L199) `<module>`

---

<a id="e-stk-rcpt-dlv-760"></a>

### E-STK-RCPT-DLV-760 · Purchase Receipt Item · Attach fields from image

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Attach` field type to `image`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L200–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L200-L206) `<module>`

---

<a id="e-stk-rcpt-dlv-761"></a>

### E-STK-RCPT-DLV-761 · Purchase Receipt Item · Float fields from received_qty

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Float` field type to `received_qty`, `qty`, `rejected_qty`, `conversion_factor`, `weight_per_unit`, `total_weight`, `stock_qty`, `returned_qty`, `received_stock_qty`, `margin_rate_or_amount`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L219–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L257) `<module>`; [purchase_receipt_item.json L288–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L288-L300) `<module>`; [purchase_receipt_item.json L475–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L475-L487) `<module>`; [purchase_receipt_item.json L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L575-L587) `<module>`; [purchase_receipt_item.json L885–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L885-L902) `<module>`; [purchase_receipt_item.json L946–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L946-L952) `<module>`

---

<a id="e-stk-rcpt-dlv-762"></a>

### E-STK-RCPT-DLV-762 · Purchase Receipt Item · Check fields from retain_sample

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Check` field type to `retain_sample`, `is_free_item`, `is_fixed_asset`, `allow_zero_valuation_rate`, `include_exploded_items`, `page_break`, `has_item_scanned`, `use_serial_batch_fields`, `return_qty_from_rejected_warehouse`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L301–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L301-L308) `<module>`; [purchase_receipt_item.json L420–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L420-L427) `<module>`; [purchase_receipt_item.json L543–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L552) `<module>`; [purchase_receipt_item.json L634–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L634-L641) `<module>`; [purchase_receipt_item.json L653–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L653-L661) `<module>`; [purchase_receipt_item.json L759–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L759-L768) `<module>`; [purchase_receipt_item.json L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1013-L1020) `<module>`; [purchase_receipt_item.json L1122–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1122-L1135) `<module>`

---

<a id="e-stk-rcpt-dlv-763"></a>

### E-STK-RCPT-DLV-763 · Purchase Receipt Item · Int fields from sample_quantity

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Int` field type to `sample_quantity`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L309–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L309-L315) `<module>`

---

<a id="e-stk-rcpt-dlv-764"></a>

### E-STK-RCPT-DLV-764 · Purchase Receipt Item · Currency fields from price_list_rate

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Currency` field type to `price_list_rate`, `discount_amount`, `base_price_list_rate`, `rate`, `amount`, `base_rate`, `base_amount`, `net_rate`, `net_amount`, `base_net_rate`, `base_net_amount`, `billed_amt`. For `price_list_rate`, `discount_amount`, `rate`, `amount`, `net_rate`, `net_amount`, `billed_amt`, the currency reference is `currency`. For `base_price_list_rate`, `base_rate`, `base_amount`, `base_net_rate`, `base_net_amount`, the currency reference is `Company:company:default_currency`.

**Conditions**

- For `price_list_rate`, `discount_amount`, `rate`, `amount`, `net_rate`, `net_amount`, `billed_amt`, the currency reference is `currency`.
- For `base_price_list_rate`, `base_rate`, `base_amount`, `base_net_rate`, `base_net_amount`, the currency reference is `Company:company:default_currency`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L321–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L321-L327) `<module>`; [purchase_receipt_item.json L335–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L335-L342) `<module>`; [purchase_receipt_item.json L347–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L347-L354) `<module>`; [purchase_receipt_item.json L359–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L359-L382) `<module>`; [purchase_receipt_item.json L387–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L387-L411) `<module>`; [purchase_receipt_item.json L432–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L432-L448) `<module>`; [purchase_receipt_item.json L453–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L453-L468) `<module>`; [purchase_receipt_item.json L662–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L662-L670) `<module>`

---

<a id="e-stk-rcpt-dlv-765"></a>

### E-STK-RCPT-DLV-765 · Purchase Receipt Item · Currency fields from landed_cost_voucher_amount

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Currency` field type to `landed_cost_voucher_amount`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `stock_uom_rate`, `rate_with_margin`, `base_rate_with_margin`, `sales_incoming_rate`, `distributed_discount_amount`, `mapped_additional_discount_amount`, `amount_difference_with_purchase_invoice`. For `landed_cost_voucher_amount`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `base_rate_with_margin`, `sales_incoming_rate`, the currency reference is `Company:company:default_currency`. For `stock_uom_rate`, `rate_with_margin`, `distributed_discount_amount`, `mapped_additional_discount_amount`, the currency reference is `currency`.

**Conditions**

- For `landed_cost_voucher_amount`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `base_rate_with_margin`, `sales_incoming_rate`, the currency reference is `Company:company:default_currency`.
- For `stock_uom_rate`, `rate_with_margin`, `distributed_discount_amount`, `mapped_additional_discount_amount`, the currency reference is `currency`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L671–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L671-L680) `<module>`; [purchase_receipt_item.json L704–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L704-L746) `<module>`; [purchase_receipt_item.json L903–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L903-L912) `<module>`; [purchase_receipt_item.json L953–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L953-L961) `<module>`; [purchase_receipt_item.json L966–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L966-L973) `<module>`; [purchase_receipt_item.json L1136–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1136-L1171) `<module>`

---

<a id="e-stk-rcpt-dlv-766"></a>

### E-STK-RCPT-DLV-766 · Purchase Receipt Item · Percent fields from discount_percentage

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Percent` field type to `discount_percentage`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L328–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L328-L334) `<module>`

---

<a id="e-stk-rcpt-dlv-767"></a>

### E-STK-RCPT-DLV-767 · Purchase Receipt Item · Small Text fields from pricing_rules

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Small Text` field type to `pricing_rules`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L412–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L412-L419) `<module>`

---

<a id="e-stk-rcpt-dlv-768"></a>

### E-STK-RCPT-DLV-768 · Purchase Receipt Item · Date fields from schedule_date

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Date` field type to `schedule_date`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L566–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L566-L574) `<module>`

---

<a id="e-stk-rcpt-dlv-769"></a>

### E-STK-RCPT-DLV-769 · Purchase Receipt Item · Code fields from item_tax_rate

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Code` field type to `item_tax_rate`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L747–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L747-L758) `<module>`

---

<a id="e-stk-rcpt-dlv-770"></a>

### E-STK-RCPT-DLV-770 · Purchase Receipt Item · choices for margin_type

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item form lists these choices for `margin_type` in order, a blank choice, `Percentage`, `Amount`.

**Conditions**

- The Purchase Receipt Item form lists these choices for `margin_type` in order, a blank choice, `Percentage`, `Amount`.

**Edge cases**

- The Purchase Receipt Item form lists these choices for `margin_type` in order, a blank choice, `Percentage`, `Amount`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L938–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L938-L945) `<module>`

---

<a id="e-stk-rcpt-dlv-771"></a>

### E-STK-RCPT-DLV-771 · Purchase Receipt Item · Text fields from serial_no

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Text` field type to `serial_no`, `rejected_serial_no`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1037–1047](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1037-L1047) `<module>`

---

<a id="e-stk-rcpt-dlv-772"></a>

### E-STK-RCPT-DLV-772 · Purchase Receipt Item · reqd from item_code

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item requires a value for `item_code`, `item_name`, `received_qty`, `uom`, `stock_uom`, `conversion_factor`, `base_rate`.

**Conditions**

- The field definition for Purchase Receipt Item requires a value for `item_code`, `item_name`, `received_qty`, `uom`, `stock_uom`, `conversion_factor`, `base_rate`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L150–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L150-L164) `<module>`; [purchase_receipt_item.json L176–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L176-L184) `<module>`; [purchase_receipt_item.json L219–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L233) `<module>`; [purchase_receipt_item.json L263–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L263-L300) `<module>`; [purchase_receipt_item.json L387–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L387-L399) `<module>`

---

<a id="e-stk-rcpt-dlv-773"></a>

### E-STK-RCPT-DLV-773 · Purchase Receipt Item · read_only from supplier_part_no

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item marks these fields as read-only by default, `supplier_part_no`, `received_qty`, `stock_uom`, `retain_sample`, `base_price_list_rate`, `amount`, `base_rate`, `base_amount`, `pricing_rules`, `is_free_item`, `net_rate`, `net_amount`, `base_net_rate`, `base_net_amount`, `total_weight`, `is_fixed_asset`, `purchase_order`, `schedule_date`.

**Conditions**

- The field definition for Purchase Receipt Item marks these fields as read-only by default, `supplier_part_no`, `received_qty`, `stock_uom`, `retain_sample`, `base_price_list_rate`, `amount`, `base_rate`, `base_amount`, `pricing_rules`, `is_free_item`, `net_rate`, `net_amount`, `base_net_rate`, `base_net_amount`, `total_weight`, `is_fixed_asset`, `purchase_order`, `schedule_date`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L165-L171) `<module>`; [purchase_receipt_item.json L219–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L233) `<module>`; [purchase_receipt_item.json L274–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L274-L287) `<module>`; [purchase_receipt_item.json L301–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L301-L308) `<module>`; [purchase_receipt_item.json L347–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L347-L354) `<module>`; [purchase_receipt_item.json L373–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L373-L382) `<module>`; [purchase_receipt_item.json L387–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L387-L427) `<module>`; [purchase_receipt_item.json L432–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L432-L448) `<module>`; [purchase_receipt_item.json L453–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L453-L468) `<module>`; [purchase_receipt_item.json L481–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L481-L487) `<module>`; [purchase_receipt_item.json L543–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L574) `<module>`

---

<a id="e-stk-rcpt-dlv-774"></a>

### E-STK-RCPT-DLV-774 · Purchase Receipt Item · read_only from stock_qty

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item marks these fields as read-only by default, `stock_qty`, `purchase_order_item`, `bom`, `include_exploded_items`, `billed_amt`, `landed_cost_voucher_amount`, `brand`, `item_group`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `item_tax_rate`, `material_request`, `material_request_item`, `asset_category`, `purchase_receipt_item`, `putaway_rule`, `returned_qty`.

**Conditions**

- The field definition for Purchase Receipt Item marks these fields as read-only by default, `stock_qty`, `purchase_order_item`, `bom`, `include_exploded_items`, `billed_amt`, `landed_cost_voucher_amount`, `brand`, `item_group`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `item_tax_rate`, `material_request`, `material_request_item`, `asset_category`, `purchase_receipt_item`, `putaway_rule`, `returned_qty`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L575-L587) `<module>`; [purchase_receipt_item.json L616–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L616-L629) `<module>`; [purchase_receipt_item.json L642–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L642-L758) `<module>`; [purchase_receipt_item.json L773–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L773-L787) `<module>`; [purchase_receipt_item.json L833–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L833-L842) `<module>`; [purchase_receipt_item.json L852–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L852-L861) `<module>`; [purchase_receipt_item.json L867–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L867-L875) `<module>`; [purchase_receipt_item.json L885–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L885-L893) `<module>`

---

<a id="e-stk-rcpt-dlv-775"></a>

### E-STK-RCPT-DLV-775 · Purchase Receipt Item · read_only from received_stock_qty

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item marks these fields as read-only by default, `received_stock_qty`, `stock_uom_rate`, `delivery_note_item`, `delivery_note_packed_item`, `rate_with_margin`, `purchase_invoice`, `purchase_invoice_item`, `product_bundle`, `has_item_scanned`, `sales_order`, `sales_order_item`, `subcontracting_receipt_item`, `return_qty_from_rejected_warehouse`, `mapped_additional_discount_amount`, `amount_difference_with_purchase_invoice`.

**Conditions**

- The field definition for Purchase Receipt Item marks these fields as read-only by default, `received_stock_qty`, `stock_uom_rate`, `delivery_note_item`, `delivery_note_packed_item`, `rate_with_margin`, `purchase_invoice`, `purchase_invoice_item`, `product_bundle`, `has_item_scanned`, `sales_order`, `sales_order_item`, `subcontracting_receipt_item`, `return_qty_from_rejected_warehouse`, `mapped_additional_discount_amount`, `amount_difference_with_purchase_invoice`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L894–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L894-L930) `<module>`; [purchase_receipt_item.json L953–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L953-L961) `<module>`; [purchase_receipt_item.json L974–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L974-L997) `<module>`; [purchase_receipt_item.json L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1013-L1020) `<module>`; [purchase_receipt_item.json L1091–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1091-L1121) `<module>`; [purchase_receipt_item.json L1129–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1129-L1135) `<module>`; [purchase_receipt_item.json L1153–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1153-L1171) `<module>`

---

<a id="e-stk-rcpt-dlv-776"></a>

### E-STK-RCPT-DLV-776 · Purchase Receipt Item · no_copy from received_qty

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item excludes these fields from copying, `received_qty`, `rejected_warehouse`, `quality_inspection`, `is_fixed_asset`, `purchase_order`, `stock_qty`, `purchase_order_item`, `allow_zero_valuation_rate`, `bom`, `billed_amt`, `landed_cost_voucher_amount`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `purchase_receipt_item`, `putaway_rule`, `returned_qty`, `received_stock_qty`.

**Conditions**

- The field definition for Purchase Receipt Item excludes these fields from copying, `received_qty`, `rejected_warehouse`, `quality_inspection`, `is_fixed_asset`, `purchase_order`, `stock_qty`, `purchase_order_item`, `allow_zero_valuation_rate`, `bom`, `billed_amt`, `landed_cost_voucher_amount`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `purchase_receipt_item`, `putaway_rule`, `returned_qty`, `received_stock_qty`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L219–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L233) `<module>`; [purchase_receipt_item.json L516–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L516-L538) `<module>`; [purchase_receipt_item.json L543–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L565) `<module>`; [purchase_receipt_item.json L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L575-L587) `<module>`; [purchase_receipt_item.json L616–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L616-L629) `<module>`; [purchase_receipt_item.json L634–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L634-L652) `<module>`; [purchase_receipt_item.json L662–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L662-L680) `<module>`; [purchase_receipt_item.json L704–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L704-L746) `<module>`; [purchase_receipt_item.json L852–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L852-L861) `<module>`; [purchase_receipt_item.json L867–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L867-L875) `<module>`; [purchase_receipt_item.json L885–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L885-L902) `<module>`

---

<a id="e-stk-rcpt-dlv-777"></a>

### E-STK-RCPT-DLV-777 · Purchase Receipt Item · no_copy from stock_uom_rate

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item excludes these fields from copying, `stock_uom_rate`, `delivery_note_item`, `delivery_note_packed_item`, `purchase_invoice_item`, `serial_and_batch_bundle`, `serial_no`, `rejected_serial_and_batch_bundle`, `sales_order`, `sales_order_item`, `subcontracting_receipt_item`, `sales_incoming_rate`, `amount_difference_with_purchase_invoice`.

**Conditions**

- The field definition for Purchase Receipt Item excludes these fields from copying, `stock_uom_rate`, `delivery_note_item`, `delivery_note_packed_item`, `purchase_invoice_item`, `serial_and_batch_bundle`, `serial_no`, `rejected_serial_and_batch_bundle`, `sales_order`, `sales_order_item`, `subcontracting_receipt_item`, `sales_incoming_rate`, `amount_difference_with_purchase_invoice`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L903–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L903-L930) `<module>`; [purchase_receipt_item.json L981–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L981-L990) `<module>`; [purchase_receipt_item.json L1021–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1021-L1030) `<module>`; [purchase_receipt_item.json L1037–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1037-L1042) `<module>`; [purchase_receipt_item.json L1055–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1055-L1063) `<module>`; [purchase_receipt_item.json L1091–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1091-L1121) `<module>`; [purchase_receipt_item.json L1136–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1136-L1145) `<module>`; [purchase_receipt_item.json L1164–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1164-L1171) `<module>`

---

<a id="e-stk-rcpt-dlv-778"></a>

### E-STK-RCPT-DLV-778 · Purchase Receipt Item · hidden from supplier_part_no

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item hides these fields by default, `supplier_part_no`, `image`, `pricing_rules`, `is_fixed_asset`, `purchase_order_item`, `brand`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `item_tax_rate`, `material_request_item`, `from_warehouse`, `purchase_receipt_item`, `purchase_invoice_item`, `sales_order_item`, `subcontracting_receipt_item`, `sales_incoming_rate`.

**Conditions**

- The field definition for Purchase Receipt Item hides these fields by default, `supplier_part_no`, `image`, `pricing_rules`, `is_fixed_asset`, `purchase_order_item`, `brand`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `item_tax_rate`, `material_request_item`, `from_warehouse`, `purchase_receipt_item`, `purchase_invoice_item`, `sales_order_item`, `subcontracting_receipt_item`, `sales_incoming_rate`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L165-L171) `<module>`; [purchase_receipt_item.json L200–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L200-L206) `<module>`; [purchase_receipt_item.json L412–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L412-L419) `<module>`; [purchase_receipt_item.json L543–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L552) `<module>`; [purchase_receipt_item.json L616–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L616-L629) `<module>`; [purchase_receipt_item.json L681–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L681-L692) `<module>`; [purchase_receipt_item.json L704–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L704-L758) `<module>`; [purchase_receipt_item.json L780–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L780-L787) `<module>`; [purchase_receipt_item.json L843–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L843-L861) `<module>`; [purchase_receipt_item.json L981–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L981-L990) `<module>`; [purchase_receipt_item.json L1101–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1101-L1121) `<module>`; [purchase_receipt_item.json L1136–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1136-L1145) `<module>`

---

<a id="e-stk-rcpt-dlv-779"></a>

### E-STK-RCPT-DLV-779 · Purchase Receipt Item · allow_on_submit from landed_cost_voucher_amount

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item permits changes after submission to `landed_cost_voucher_amount`, `valuation_rate`, `page_break`.

**Conditions**

- The field definition for Purchase Receipt Item permits changes after submission to `landed_cost_voucher_amount`, `valuation_rate`, `page_break`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L671–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L671-L680) `<module>`; [purchase_receipt_item.json L732–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L732-L746) `<module>`; [purchase_receipt_item.json L759–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L759-L768) `<module>`

---

<a id="e-stk-rcpt-dlv-780"></a>

### E-STK-RCPT-DLV-780 · Purchase Receipt Item · ignore_user_permissions from from_warehouse

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item marks these fields to ignore user permission filtering, `from_warehouse`.

**Conditions**

- The field definition for Purchase Receipt Item marks these fields to ignore user permission filtering, `from_warehouse`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L843–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L843-L851) `<module>`

---

<a id="e-stk-rcpt-dlv-781"></a>

### E-STK-RCPT-DLV-781 · Purchase Receipt Item · declared decimal precision for conversion_factor

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

When constructing the Purchase Receipt Item form, use the declared decimal precision `9` for `conversion_factor`, `mapped_additional_discount_amount`.

**Conditions**

- When constructing the Purchase Receipt Item form, use the declared decimal precision `9` for `conversion_factor`, `mapped_additional_discount_amount`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L288–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L288-L300) `<module>`; [purchase_receipt_item.json L1153–1163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1153-L1163) `<module>`

---

<a id="e-stk-rcpt-dlv-782"></a>

### E-STK-RCPT-DLV-782 · Purchase Receipt Item · initial default for received_qty

`defaulting` · trigger `client` · applies to Purchase Receipt Item · confidence high

When constructing the Purchase Receipt Item form, use the initial default `0` for `received_qty`, `retain_sample`, `is_free_item`, `is_fixed_asset`, `allow_zero_valuation_rate`, `include_exploded_items`, `page_break`, `has_item_scanned`, `use_serial_batch_fields`, `return_qty_from_rejected_warehouse`, `mapped_additional_discount_amount`.

**Conditions**

- When constructing the Purchase Receipt Item form, use the initial default `0` for `received_qty`, `retain_sample`, `is_free_item`, `is_fixed_asset`, `allow_zero_valuation_rate`, `include_exploded_items`, `page_break`, `has_item_scanned`, `use_serial_batch_fields`, `return_qty_from_rejected_warehouse`, `mapped_additional_discount_amount`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L219–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L233) `<module>`; [purchase_receipt_item.json L301–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L301-L308) `<module>`; [purchase_receipt_item.json L420–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L420-L427) `<module>`; [purchase_receipt_item.json L543–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L552) `<module>`; [purchase_receipt_item.json L634–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L634-L641) `<module>`; [purchase_receipt_item.json L653–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L653-L661) `<module>`; [purchase_receipt_item.json L759–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L759-L768) `<module>`; [purchase_receipt_item.json L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1013-L1020) `<module>`; [purchase_receipt_item.json L1122–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1122-L1135) `<module>`; [purchase_receipt_item.json L1153–1163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1153-L1163) `<module>`

---

<a id="e-stk-rcpt-dlv-783"></a>

### E-STK-RCPT-DLV-783 · Purchase Receipt Item · initial default for cost_center

`defaulting` · trigger `client` · applies to Purchase Receipt Item · confidence high

When constructing the Purchase Receipt Item form, use the initial default `:Company` for `cost_center`.

**Conditions**

- When constructing the Purchase Receipt Item form, use the initial default `:Company` for `cost_center`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L607–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L607-L615) `<module>`

---

<a id="e-stk-rcpt-dlv-784"></a>

### E-STK-RCPT-DLV-784 · Purchase Receipt Item · linked defaults for image

`defaulting` · trigger `client` · applies to Purchase Receipt Item · confidence high

When fetching linked values on Purchase Receipt Item, use these field mappings. Populate `image` from `item_code.image`. Populate `retain_sample` from `item_code.retain_sample`. Populate `sample_quantity` from `item_code.sample_quantity`. Populate `brand` from `item_code.brand`. Populate `item_group` from `item_code.item_group`. Populate `asset_category` from `item_code.asset_category`.

**Conditions**

- When fetching linked values on Purchase Receipt Item, use these field mappings.

**Steps**

1. When fetching linked values on Purchase Receipt Item, use these field mappings.
2. Populate `image` from `item_code.image`.
3. Populate `retain_sample` from `item_code.retain_sample`.
4. Populate `sample_quantity` from `item_code.sample_quantity`.
5. Populate `brand` from `item_code.brand`.
6. Populate `item_group` from `item_code.item_group`.
7. Populate `asset_category` from `item_code.asset_category`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L200–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L200-L206) `<module>`; [purchase_receipt_item.json L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L301-L315) `<module>`; [purchase_receipt_item.json L681–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L681-L703) `<module>`; [purchase_receipt_item.json L833–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L833-L842) `<module>`

---

<a id="e-stk-rcpt-dlv-785"></a>

### E-STK-RCPT-DLV-785 · Purchase Receipt Item · depends_on for stock_uom

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `stock_uom`, `conversion_factor`, `stock_qty`, `received_stock_qty` when the field `uom` differs from `stock_uom`. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `stock_uom`, `conversion_factor`, `stock_qty`, `received_stock_qty` when the field `uom` differs from `stock_uom`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L274–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L274-L300) `<module>`; [purchase_receipt_item.json L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L575-L587) `<module>`; [purchase_receipt_item.json L894–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L894-L902) `<module>`

---

<a id="e-stk-rcpt-dlv-786"></a>

### E-STK-RCPT-DLV-786 · Purchase Receipt Item · depends_on for sample_quantity

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `sample_quantity` when the field `retain_sample` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `sample_quantity` when the field `retain_sample` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L309–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L309-L315) `<module>`

---

<a id="e-stk-rcpt-dlv-787"></a>

### E-STK-RCPT-DLV-787 · Purchase Receipt Item · depends_on for discount_percentage

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `discount_percentage`, `discount_amount`, `margin_type` when the field `price_list_rate` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `discount_percentage`, `discount_amount`, `margin_type` when the field `price_list_rate` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L328–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L328-L342) `<module>`; [purchase_receipt_item.json L938–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L938-L945) `<module>`

---

<a id="e-stk-rcpt-dlv-788"></a>

### E-STK-RCPT-DLV-788 · Purchase Receipt Item · depends_on for quality_inspection

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `quality_inspection` when the field `__islocal` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `quality_inspection` when the field `__islocal` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L528–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L528-L538) `<module>`

---

<a id="e-stk-rcpt-dlv-789"></a>

### E-STK-RCPT-DLV-789 · Purchase Receipt Item · depends_on for cost_center

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `cost_center` when the parent company's perpetual inventory switch is enabled. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `cost_center` when the parent company's perpetual inventory switch is enabled.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L607–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L607-L615) `<module>`

---

<a id="e-stk-rcpt-dlv-790"></a>

### E-STK-RCPT-DLV-790 · Purchase Receipt Item · depends_on for bom

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `bom`, `subcontract_bom_section` when the parent field `is_old_subcontracting_flow` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `bom`, `subcontract_bom_section` when the parent field `is_old_subcontracting_flow` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L642–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L642-L652) `<module>`; [purchase_receipt_item.json L1031–1036](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1031-L1036) `<module>`

---

<a id="e-stk-rcpt-dlv-791"></a>

### E-STK-RCPT-DLV-791 · Purchase Receipt Item · depends_on for include_exploded_items

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `include_exploded_items` when the parent field `is_subcontracted` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `include_exploded_items` when the parent field `is_subcontracted` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L653–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L653-L661) `<module>`

---

<a id="e-stk-rcpt-dlv-792"></a>

### E-STK-RCPT-DLV-792 · Purchase Receipt Item · depends_on for asset_location

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `asset_location`, `asset_category` when the field `is_fixed_asset` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `asset_location`, `asset_category` when the field `is_fixed_asset` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L825–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L825-L842) `<module>`

---

<a id="e-stk-rcpt-dlv-793"></a>

### E-STK-RCPT-DLV-793 · Purchase Receipt Item · depends_on for from_warehouse

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `from_warehouse` when the parent field `is_internal_supplier` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `from_warehouse` when the parent field `is_internal_supplier` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L843–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L843-L851) `<module>`

---

<a id="e-stk-rcpt-dlv-794"></a>

### E-STK-RCPT-DLV-794 · Purchase Receipt Item · depends_on for returned_qty

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `returned_qty` when the field `returned_qty` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `returned_qty` when the field `returned_qty` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L885–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L885-L893) `<module>`

---

<a id="e-stk-rcpt-dlv-795"></a>

### E-STK-RCPT-DLV-795 · Purchase Receipt Item · depends_on for stock_uom_rate

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `stock_uom_rate` when the field `uom` differs from `stock_uom`. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `stock_uom_rate` when the field `uom` differs from `stock_uom`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L903–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L903-L912) `<module>`

---

<a id="e-stk-rcpt-dlv-796"></a>

### E-STK-RCPT-DLV-796 · Purchase Receipt Item · depends_on for margin_rate_or_amount

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `margin_rate_or_amount` when the field `margin_type` is truthy and the field `price_list_rate` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `margin_rate_or_amount` when the field `margin_type` is truthy and the field `price_list_rate` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L946–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L946-L952) `<module>`

---

<a id="e-stk-rcpt-dlv-797"></a>

### E-STK-RCPT-DLV-797 · Purchase Receipt Item · depends_on for rate_with_margin

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `rate_with_margin`, `base_rate_with_margin` when the field `margin_type` is truthy and the field `price_list_rate` is truthy and the field `margin_rate_or_amount` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `rate_with_margin`, `base_rate_with_margin` when the field `margin_type` is truthy and the field `price_list_rate` is truthy and the field `margin_rate_or_amount` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L953–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L953-L961) `<module>`; [purchase_receipt_item.json L966–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L966-L973) `<module>`

---

<a id="e-stk-rcpt-dlv-798"></a>

### E-STK-RCPT-DLV-798 · Purchase Receipt Item · depends_on for has_item_scanned

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `has_item_scanned` when the field `barcode` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `has_item_scanned` when the field `barcode` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1013-L1020) `<module>`

---

<a id="e-stk-rcpt-dlv-799"></a>

### E-STK-RCPT-DLV-799 · Purchase Receipt Item · depends_on for serial_and_batch_bundle

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `serial_and_batch_bundle`, `rejected_serial_and_batch_bundle` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `serial_and_batch_bundle`, `rejected_serial_and_batch_bundle` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1021–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1021-L1030) `<module>`; [purchase_receipt_item.json L1055–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1055-L1063) `<module>`

---

<a id="e-stk-rcpt-dlv-800"></a>

### E-STK-RCPT-DLV-800 · Purchase Receipt Item · depends_on for add_serial_batch_for_rejected_qty

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `add_serial_batch_for_rejected_qty`, `add_serial_batch_bundle` when the field `use_serial_batch_fields` strictly equals `0` and the parent field `docstatus` equals `0`. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `add_serial_batch_for_rejected_qty`, `add_serial_batch_bundle` when the field `use_serial_batch_fields` strictly equals `0` and the parent field `docstatus` equals `0`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1064–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1064-L1069) `<module>`; [purchase_receipt_item.json L1079–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1079-L1084) `<module>`

---

<a id="e-stk-rcpt-dlv-801"></a>

### E-STK-RCPT-DLV-801 · Purchase Receipt Item · depends_on for section_break_3vxt

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `section_break_3vxt` when the field `use_serial_batch_fields` strictly equals `1`. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, show `section_break_3vxt` when the field `use_serial_batch_fields` strictly equals `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1070–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1070-L1074) `<module>`

---

<a id="e-stk-rcpt-dlv-802"></a>

### E-STK-RCPT-DLV-802 · Purchase Receipt Item · read_only_depends_on for bom

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, make read-only `bom` when the parent field `is_old_subcontracting_flow` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, make read-only `bom` when the parent field `is_old_subcontracting_flow` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L642–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L642-L652) `<module>`

---

<a id="e-stk-rcpt-dlv-803"></a>

### E-STK-RCPT-DLV-803 · Purchase Receipt Item · collapsible_depends_on for discount_and_margin_section

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, apply the collapse condition to `discount_and_margin_section` when the field `margin_type` is truthy or the field `discount_amount` is truthy or the field `distributed_discount_amount` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Purchase Receipt Item form, apply the collapse condition to `discount_and_margin_section` when the field `margin_type` is truthy or the field `discount_amount` is truthy or the field `distributed_discount_amount` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L931–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L931-L937) `<module>`

---

<a id="e-stk-rcpt-dlv-804"></a>

### E-STK-RCPT-DLV-804 · Quality Inspection · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection · confidence high

Quality Inspection is an independent document. It supports submission. Use the selected naming series. The configured sort is `creation` in ascending order.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L3-L3) `<module>`; [quality_inspection.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L6-L6) `<module>`; [quality_inspection.json L282–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L282-L282) `<module>`; [quality_inspection.json L287–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L287-L288) `<module>`; [quality_inspection.json L349–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L349-L350) `<module>`

---

<a id="e-stk-rcpt-dlv-805"></a>

### E-STK-RCPT-DLV-805 · Quality Inspection · role grants for Quality Manager

`permission` · trigger `called-by:has_permission` · applies to Quality Inspection · confidence high

At permission level 0, the Quality Inspection definition grants `amend`, `cancel`, `create`, `delete`, `email`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Quality Manager.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L290–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L290-L345) `<module>`

---

<a id="e-stk-rcpt-dlv-806"></a>

### E-STK-RCPT-DLV-806 · Quality Inspection · role grants for Accounts Manager, Accounts User, Delivery Manager, Delivery User, Manufacturing Manager, Manufacturing User, Purchase User, Sales User, Stock Manager, Stock User

`permission` · trigger `called-by:has_permission` · applies to Quality Inspection · confidence high

At permission level 0, the Quality Inspection definition grants `select` to the following roles. The roles are Accounts Manager, Accounts User, Delivery Manager, Delivery User, Manufacturing Manager, Manufacturing User, Purchase User, Sales User, Stock Manager, Stock User.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L290–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L290-L345) `<module>`

---

<a id="e-stk-rcpt-dlv-807"></a>

### E-STK-RCPT-DLV-807 · Quality Inspection · choices for naming_series

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection form lists these choices for `naming_series` in order, `MAT-QA-.YYYY.-`.

**Conditions**

- The Quality Inspection form lists these choices for `naming_series` in order, `MAT-QA-.YYYY.-`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L44–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L44-L52) `<module>`

---

<a id="e-stk-rcpt-dlv-808"></a>

### E-STK-RCPT-DLV-808 · Quality Inspection · choices for inspection_type

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection form lists these choices for `inspection_type` in order, a blank choice, `Incoming`, `Outgoing`, `In Process`.

**Conditions**

- The Quality Inspection form lists these choices for `inspection_type` in order, a blank choice, `Incoming`, `Outgoing`, `In Process`.

**Edge cases**

- The Quality Inspection form lists these choices for `inspection_type` in order, a blank choice, `Incoming`, `Outgoing`, `In Process`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L68–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L68-L78) `<module>`

---

<a id="e-stk-rcpt-dlv-809"></a>

### E-STK-RCPT-DLV-809 · Quality Inspection · choices for reference_type

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection form lists these choices for `reference_type` in order, a blank choice, `Purchase Receipt`, `Purchase Invoice`, `Subcontracting Receipt`, `Delivery Note`, `Sales Invoice`, `Stock Entry`, `Job Card`.

**Conditions**

- The Quality Inspection form lists these choices for `reference_type` in order, a blank choice, `Purchase Receipt`, `Purchase Invoice`, `Subcontracting Receipt`, `Delivery Note`, `Sales Invoice`, `Stock Entry`, `Job Card`.

**Edge cases**

- The Quality Inspection form lists these choices for `reference_type` in order, a blank choice, `Purchase Receipt`, `Purchase Invoice`, `Subcontracting Receipt`, `Delivery Note`, `Sales Invoice`, `Stock Entry`, `Job Card`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L79-L85) `<module>`

---

<a id="e-stk-rcpt-dlv-810"></a>

### E-STK-RCPT-DLV-810 · Quality Inspection · choices for status

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection form lists these choices for `status` in order, a blank choice, `Accepted`, `Rejected`, `Cancelled`.

**Conditions**

- The Quality Inspection form lists these choices for `status` in order, a blank choice, `Accepted`, `Rejected`, `Cancelled`.

**Edge cases**

- The Quality Inspection form lists these choices for `status` in order, a blank choice, `Accepted`, `Rejected`, `Cancelled`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L235–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L235-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-811"></a>

### E-STK-RCPT-DLV-811 · Quality Inspection · Date fields from report_date

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Date` field type to `report_date`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L53–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L53-L63) `<module>`

---

<a id="e-stk-rcpt-dlv-812"></a>

### E-STK-RCPT-DLV-812 · Quality Inspection · Dynamic Link fields from reference_name

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Dynamic Link` field type to `reference_name`. For `reference_name`, the field holding the target type is `reference_type`.

**Conditions**

- For `reference_name`, the field holding the target type is `reference_type`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L86–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L86-L97) `<module>`

---

<a id="e-stk-rcpt-dlv-813"></a>

### E-STK-RCPT-DLV-813 · Quality Inspection · Link fields from item_code

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Link` field type to `item_code`, `item_serial_no`, `batch_no`, `inspected_by`, `bom_no`, `amended_from`, `quality_inspection_template`, `company`, `letter_head`. For `item_code`, the linked document type is `Item`. For `item_serial_no`, the linked document type is `Serial No`. For `batch_no`, the linked document type is `Batch`. For `inspected_by`, the linked document type is `User`. For `bom_no`, the linked document type is `BOM`. For `amended_from`, the linked document type is `Quality Inspection`. For `quality_inspection_template`, the linked document type is `Quality Inspection Template`. For `company`, the linked document type is `Company`. For `letter_head`, the linked document type is `Letter Head`.

**Conditions**

- For `item_code`, the linked document type is `Item`.
- For `item_serial_no`, the linked document type is `Serial No`.
- For `batch_no`, the linked document type is `Batch`.
- For `inspected_by`, the linked document type is `User`.
- For `bom_no`, the linked document type is `BOM`.
- For `amended_from`, the linked document type is `Quality Inspection`.
- For `quality_inspection_template`, the linked document type is `Quality Inspection Template`.
- For `company`, the linked document type is `Company`.
- For `letter_head`, the linked document type is `Letter Head`.

**Edge cases**

- For `item_serial_no`, the linked document type is `Serial No`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L102–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L102-L130) `<module>`; [quality_inspection.json L167–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L167-L176) `<module>`; [quality_inspection.json L184–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L184-L190) `<module>`; [quality_inspection.json L203–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L203-L214) `<module>`; [quality_inspection.json L221–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L221-L226) `<module>`; [quality_inspection.json L258–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L258-L263) `<module>`; [quality_inspection.json L269–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L269-L277) `<module>`

---

<a id="e-stk-rcpt-dlv-814"></a>

### E-STK-RCPT-DLV-814 · Quality Inspection · Float fields from sample_size

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Float` field type to `sample_size`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L131–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L131-L139) `<module>`

---

<a id="e-stk-rcpt-dlv-815"></a>

### E-STK-RCPT-DLV-815 · Quality Inspection · Data fields from item_name

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Data` field type to `item_name`, `verified_by`, `child_row_reference`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L146–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L146-L153) `<module>`; [quality_inspection.json L177–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L177-L183) `<module>`; [quality_inspection.json L249–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L249-L257) `<module>`

---

<a id="e-stk-rcpt-dlv-816"></a>

### E-STK-RCPT-DLV-816 · Quality Inspection · Small Text fields from description

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Small Text` field type to `description`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L154–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L154-L162) `<module>`

---

<a id="e-stk-rcpt-dlv-817"></a>

### E-STK-RCPT-DLV-817 · Quality Inspection · Text fields from remarks

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Text` field type to `remarks`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L195–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L195-L202) `<module>`

---

<a id="e-stk-rcpt-dlv-818"></a>

### E-STK-RCPT-DLV-818 · Quality Inspection · Table fields from readings

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Table` field type to `readings`. For `readings`, the child document type is `Quality Inspection Reading`.

**Conditions**

- For `readings`, the child document type is `Quality Inspection Reading`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L227–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L227-L234) `<module>`

---

<a id="e-stk-rcpt-dlv-819"></a>

### E-STK-RCPT-DLV-819 · Quality Inspection · Check fields from manual_inspection

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Check` field type to `manual_inspection`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L243–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L243-L248) `<module>`

---

<a id="e-stk-rcpt-dlv-820"></a>

### E-STK-RCPT-DLV-820 · Quality Inspection · reqd from naming_series

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection requires a value for `naming_series`, `report_date`, `inspection_type`, `reference_type`, `reference_name`, `item_code`, `sample_size`, `inspected_by`, `status`.

**Conditions**

- The field definition for Quality Inspection requires a value for `naming_series`, `report_date`, `inspection_type`, `reference_type`, `reference_name`, `item_code`, `sample_size`, `inspected_by`, `status`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L44–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L44-L63) `<module>`; [quality_inspection.json L68–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L68-L97) `<module>`; [quality_inspection.json L102–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L102-L114) `<module>`; [quality_inspection.json L131–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L131-L139) `<module>`; [quality_inspection.json L167–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L167-L176) `<module>`; [quality_inspection.json L235–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L235-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-821"></a>

### E-STK-RCPT-DLV-821 · Quality Inspection · read_only from item_name

`data-model` · trigger `client` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection marks these fields as read-only by default, `item_name`, `bom_no`, `amended_from`, `child_row_reference`.

**Conditions**

- The field definition for Quality Inspection marks these fields as read-only by default, `item_name`, `bom_no`, `amended_from`, `child_row_reference`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L146–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L146-L153) `<module>`; [quality_inspection.json L184–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L184-L190) `<module>`; [quality_inspection.json L203–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L203-L214) `<module>`; [quality_inspection.json L249–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L249-L257) `<module>`

---

<a id="e-stk-rcpt-dlv-822"></a>

### E-STK-RCPT-DLV-822 · Quality Inspection · no_copy from naming_series

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection excludes these fields from copying, `naming_series`, `remarks`, `amended_from`, `child_row_reference`.

**Conditions**

- The field definition for Quality Inspection excludes these fields from copying, `naming_series`, `remarks`, `amended_from`, `child_row_reference`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L44–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L44-L52) `<module>`; [quality_inspection.json L195–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L195-L214) `<module>`; [quality_inspection.json L249–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L249-L257) `<module>`

---

<a id="e-stk-rcpt-dlv-823"></a>

### E-STK-RCPT-DLV-823 · Quality Inspection · hidden from child_row_reference

`data-model` · trigger `client` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection hides these fields by default, `child_row_reference`.

**Conditions**

- The field definition for Quality Inspection hides these fields by default, `child_row_reference`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L249–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L249-L257) `<module>`

---

<a id="e-stk-rcpt-dlv-824"></a>

### E-STK-RCPT-DLV-824 · Quality Inspection · allow_on_submit from letter_head

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection permits changes after submission to `letter_head`.

**Conditions**

- The field definition for Quality Inspection permits changes after submission to `letter_head`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L269–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L269-L277) `<module>`

---

<a id="e-stk-rcpt-dlv-825"></a>

### E-STK-RCPT-DLV-825 · Quality Inspection · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection permits initial assignment only for `naming_series`.

**Conditions**

- The field definition for Quality Inspection permits initial assignment only for `naming_series`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L44–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L44-L52) `<module>`

---

<a id="e-stk-rcpt-dlv-826"></a>

### E-STK-RCPT-DLV-826 · Quality Inspection · ignore_user_permissions from amended_from

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection marks these fields to ignore user permission filtering, `amended_from`.

**Conditions**

- The field definition for Quality Inspection marks these fields to ignore user permission filtering, `amended_from`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L203–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L203-L214) `<module>`

---

<a id="e-stk-rcpt-dlv-827"></a>

### E-STK-RCPT-DLV-827 · Quality Inspection · initial default for report_date

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When constructing the Quality Inspection form, use the initial default `Today` for `report_date`.

**Conditions**

- When constructing the Quality Inspection form, use the initial default `Today` for `report_date`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L53–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L53-L63) `<module>`

---

<a id="e-stk-rcpt-dlv-828"></a>

### E-STK-RCPT-DLV-828 · Quality Inspection · initial default for sample_size

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When constructing the Quality Inspection form, use the initial default `1` for `sample_size`.

**Conditions**

- When constructing the Quality Inspection form, use the initial default `1` for `sample_size`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L131–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L131-L139) `<module>`

---

<a id="e-stk-rcpt-dlv-829"></a>

### E-STK-RCPT-DLV-829 · Quality Inspection · initial default for inspected_by

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When constructing the Quality Inspection form, use the initial default `user` for `inspected_by`.

**Conditions**

- When constructing the Quality Inspection form, use the initial default `user` for `inspected_by`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L167–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L167-L176) `<module>`

---

<a id="e-stk-rcpt-dlv-830"></a>

### E-STK-RCPT-DLV-830 · Quality Inspection · initial default for status

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When constructing the Quality Inspection form, use the initial default `Accepted` for `status`.

**Conditions**

- When constructing the Quality Inspection form, use the initial default `Accepted` for `status`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L235–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L235-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-831"></a>

### E-STK-RCPT-DLV-831 · Quality Inspection · initial default for manual_inspection

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When constructing the Quality Inspection form, use the initial default `0` for `manual_inspection`.

**Conditions**

- When constructing the Quality Inspection form, use the initial default `0` for `manual_inspection`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L243–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L243-L248) `<module>`

---

<a id="e-stk-rcpt-dlv-832"></a>

### E-STK-RCPT-DLV-832 · Quality Inspection · linked defaults for item_name

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When fetching linked values on Quality Inspection, use these field mappings. Populate `item_name` from `item_code.item_name`. Populate `description` from `item_code.description`.

**Conditions**

- When fetching linked values on Quality Inspection, use these field mappings.

**Steps**

1. When fetching linked values on Quality Inspection, use these field mappings.
2. Populate `item_name` from `item_code.item_name`.
3. Populate `description` from `item_code.description`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L146–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L146-L162) `<module>`

---
