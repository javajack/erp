---
title: "E-STK-RCPT-DLV: rules 473 to 592"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 5 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-473"></a>

### E-STK-RCPT-DLV-473 · Delivery Note · field length for base_in_words

`data-model` · trigger `client` · applies to Delivery Note · confidence high

When constructing the Delivery Note form, use the field length `240` for `base_in_words`, `in_words`.

**Conditions**

- When constructing the Delivery Note form, use the field length `240` for `base_in_words`, `in_words`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L797–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L797-L809) `<module>`; [delivery_note.json L850–862](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L850-L862) `<module>`

---

<a id="e-stk-rcpt-dlv-474"></a>

### E-STK-RCPT-DLV-474 · Delivery Note · linked defaults for customer_name

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When fetching linked values on Delivery Note, use these field mappings. Populate `customer_name` from `customer.customer_name`. Populate `transporter_name` from `transporter.supplier_name`. Populate `driver_name` from `driver.full_name`. Populate `is_internal_customer` from `customer.is_internal_customer`. Populate `represents_company` from `customer.represents_company`.

**Conditions**

- When fetching linked values on Delivery Note, use these field mappings.

**Steps**

1. When fetching linked values on Delivery Note, use these field mappings.
2. Populate `customer_name` from `customer.customer_name`.
3. Populate `transporter_name` from `transporter.supplier_name`.
4. Populate `driver_name` from `driver.full_name`.
5. Populate `is_internal_customer` from `customer.is_internal_customer`.
6. Populate `represents_company` from `customer.represents_company`.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L203–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L203-L212) `<module>`; [delivery_note.json L930–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L930-L945) `<module>`; [delivery_note.json L1203–1210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1203-L1210) `<module>`; [delivery_note.json L1241–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1241-L1250) `<module>`

---

<a id="e-stk-rcpt-dlv-475"></a>

### E-STK-RCPT-DLV-475 · Delivery Note · linked defaults for language

`defaulting` · trigger `client` · applies to Delivery Note · confidence high

When fetching linked values on Delivery Note, fill only empty destinations. Populate `language` from `customer.language`.

**Conditions**

- When fetching linked values on Delivery Note, fill only empty destinations.

**Steps**

1. When fetching linked values on Delivery Note, fill only empty destinations.
2. Populate `language` from `customer.language`.

**Edge cases**

- When fetching linked values on Delivery Note, fill only empty destinations.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1035–1044](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1035-L1044) `<module>`

---

<a id="e-stk-rcpt-dlv-476"></a>

### E-STK-RCPT-DLV-476 · Delivery Note · depends_on for customer_name

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `customer_name`, `contact_info`, `customer_address` when the field `customer` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `customer_name`, `contact_info`, `customer_address` when the field `customer` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L203–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L203-L212) `<module>`; [delivery_note.json L341–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L341-L347) `<module>`; [delivery_note.json L397–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L397-L404) `<module>`

---

<a id="e-stk-rcpt-dlv-477"></a>

### E-STK-RCPT-DLV-477 · Delivery Note · depends_on for set_posting_time

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `set_posting_time` when the field `docstatus` equals `0`. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `set_posting_time` when the field `docstatus` equals `0`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L272–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L272-L280) `<module>`

---

<a id="e-stk-rcpt-dlv-478"></a>

### E-STK-RCPT-DLV-478 · Delivery Note · depends_on for issue_credit_note

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `issue_credit_note`, `return_against` when the field `is_return` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `issue_credit_note`, `return_against` when the field `is_return` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L290–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L290-L307) `<module>`

---

<a id="e-stk-rcpt-dlv-479"></a>

### E-STK-RCPT-DLV-479 · Delivery Note · depends_on for packing_list

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `packing_list`, `packed_items` when the field `packed_items` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `packing_list`, `packed_items` when the field `packed_items` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L547–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L547-L567) `<module>`

---

<a id="e-stk-rcpt-dlv-480"></a>

### E-STK-RCPT-DLV-480 · Delivery Note · depends_on for total_net_weight

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `total_net_weight` when the field `total_net_weight` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `total_net_weight` when the field `total_net_weight` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L623–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L623-L630) `<module>`

---

<a id="e-stk-rcpt-dlv-481"></a>

### E-STK-RCPT-DLV-481 · Delivery Note · depends_on for base_rounding_adjustment

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `base_rounding_adjustment`, `base_rounded_total`, `rounding_adjustment`, `rounded_total` when the field `disable_rounded_total` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `base_rounding_adjustment`, `base_rounded_total`, `rounding_adjustment`, `rounded_total` when the field `disable_rounded_total` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L774–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L774-L796) `<module>`; [delivery_note.json L827–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L827-L849) `<module>`

---

<a id="e-stk-rcpt-dlv-482"></a>

### E-STK-RCPT-DLV-482 · Delivery Note · depends_on for per_installed

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `per_installed`, `per_returned` when the field `__islocal` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `per_installed`, `per_returned` when the field `__islocal` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1091–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1091-L1101) `<module>`; [delivery_note.json L1218–1227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1218-L1227) `<module>`

---

<a id="e-stk-rcpt-dlv-483"></a>

### E-STK-RCPT-DLV-483 · Delivery Note · depends_on for set_target_warehouse

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `set_target_warehouse` when the field `is_internal_customer` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `set_target_warehouse` when the field `is_internal_customer` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1228–1240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1228-L1240) `<module>`

---

<a id="e-stk-rcpt-dlv-484"></a>

### E-STK-RCPT-DLV-484 · Delivery Note · depends_on for disable_rounded_total

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `disable_rounded_total` when the field `grand_total` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `disable_rounded_total` when the field `grand_total` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1251–1257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1251-L1257) `<module>`

---

<a id="e-stk-rcpt-dlv-485"></a>

### E-STK-RCPT-DLV-485 · Delivery Note · depends_on for dispatch_address

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `dispatch_address` when the field `dispatch_address_name` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `dispatch_address` when the field `dispatch_address_name` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1265–1272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1265-L1272) `<module>`

---

<a id="e-stk-rcpt-dlv-486"></a>

### E-STK-RCPT-DLV-486 · Delivery Note · depends_on for named_place

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `named_place` when the field `incoterm` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `named_place` when the field `incoterm` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1366–1371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1366-L1371) `<module>`

---

<a id="e-stk-rcpt-dlv-487"></a>

### E-STK-RCPT-DLV-487 · Delivery Note · depends_on for last_scanned_warehouse

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, show `last_scanned_warehouse` when the field `last_scanned_warehouse` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, show `last_scanned_warehouse` when the field `last_scanned_warehouse` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1418–1424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1418-L1424) `<module>`

---

<a id="e-stk-rcpt-dlv-488"></a>

### E-STK-RCPT-DLV-488 · Delivery Note · read_only_depends_on for currency

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, make read-only `currency` when the field `inter_company_reference` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, make read-only `currency` when the field `inter_company_reference` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L437–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L437-L447) `<module>`

---

<a id="e-stk-rcpt-dlv-489"></a>

### E-STK-RCPT-DLV-489 · Delivery Note · collapsible_depends_on for currency_and_price_list

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, apply the collapse condition to `currency_and_price_list` when the field `currency` is truthy and the field `currency` differs from `erpnext.`get_currency`(doc.company)`. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, apply the collapse condition to `currency_and_price_list` when the field `currency` is truthy and the field `currency` differs from `erpnext.`get_currency`(doc.company)`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L429-L436) `<module>`

---

<a id="e-stk-rcpt-dlv-490"></a>

### E-STK-RCPT-DLV-490 · Delivery Note · collapsible_depends_on for packing_list

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, apply the collapse condition to `packing_list` when the field `packed_items` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, apply the collapse condition to `packing_list` when the field `packed_items` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L547–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L547-L557) `<module>`

---

<a id="e-stk-rcpt-dlv-491"></a>

### E-STK-RCPT-DLV-491 · Delivery Note · collapsible_depends_on for transporter_info

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, apply the collapse condition to `transporter_info` when the field `transporter` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, apply the collapse condition to `transporter_info` when the field `transporter` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L879–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L879-L887) `<module>`

---

<a id="e-stk-rcpt-dlv-492"></a>

### E-STK-RCPT-DLV-492 · Delivery Note · collapsible_depends_on for sales_team_section_break

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, apply the collapse condition to `sales_team_section_break` when the field `total_commission` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, apply the collapse condition to `sales_team_section_break` when the field `total_commission` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1138–1147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1138-L1147) `<module>`

---

<a id="e-stk-rcpt-dlv-493"></a>

### E-STK-RCPT-DLV-493 · Delivery Note · collapsible_depends_on for section_break1

`data-model` · trigger `client` · applies to Delivery Note · confidence high

On the Delivery Note form, apply the collapse condition to `section_break1` when the field `sales_team` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note form, apply the collapse condition to `section_break1` when the field `sales_team` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [delivery_note.json L1185–1192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1185-L1192) `<module>`

---

<a id="e-stk-rcpt-dlv-494"></a>

### E-STK-RCPT-DLV-494 · Delivery Note Item · identity and lifecycle

`naming` · trigger `before_insert` · applies to Delivery Note Item · confidence high

Delivery Note Item is a child table. It has no independent submission stage. Generate a random hash for the name. The configured sort is `creation` in descending order.

**Conditions**

- Generate a random hash for the name.

**Edge cases**

- It has no independent submission stage.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L4-L6) `<module>`; [delivery_note_item.json L967–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L967-L967) `<module>`; [delivery_note_item.json L972–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L972-L973) `<module>`; [delivery_note_item.json L977–978](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L977-L978) `<module>`

---

<a id="e-stk-rcpt-dlv-495"></a>

### E-STK-RCPT-DLV-495 · Delivery Note Item · Data fields from barcode

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Data` field type to `barcode`, `item_name`, `customer_item_code`, `so_detail`, `si_detail`, `dn_detail`, `pick_list_item`, `purchase_order_item`, `material_request_item`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L121–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L121-L126) `<module>`; [delivery_note_item.json L140–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L140-L150) `<module>`; [delivery_note_item.json L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L155-L162) `<module>`; [delivery_note_item.json L642–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L642-L665) `<module>`; [delivery_note_item.json L732–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L732-L741) `<module>`; [delivery_note_item.json L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L784-L793) `<module>`; [delivery_note_item.json L814–820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L814-L820) `<module>`; [delivery_note_item.json L835–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L835-L839) `<module>`

---

<a id="e-stk-rcpt-dlv-496"></a>

### E-STK-RCPT-DLV-496 · Delivery Note Item · Link fields from item_code

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Link` field type to `item_code`, `stock_uom`, `uom`, `weight_uom`, `warehouse`, `target_warehouse`, `quality_inspection`, `item_group`, `brand`, `expense_account`, `item_tax_template`, `cost_center`. For `item_code`, the linked document type is `Item`. For `stock_uom`, `uom`, `weight_uom`, the linked document type is `UOM`. For `warehouse`, `target_warehouse`, the linked document type is `Warehouse`. For `quality_inspection`, the linked document type is `Quality Inspection`. For `item_group`, the linked document type is `Item Group`. For `brand`, the linked document type is `Brand`. For `expense_account`, the linked document type is `Account`. For `item_tax_template`, the linked document type is `Item Tax Template`. For `cost_center`, the linked document type is `Cost Center`.

**Conditions**

- For `item_code`, the linked document type is `Item`.
- For `stock_uom`, `uom`, `weight_uom`, the linked document type is `UOM`.
- For `warehouse`, `target_warehouse`, the linked document type is `Warehouse`.
- For `quality_inspection`, the linked document type is `Quality Inspection`.
- For `item_group`, the linked document type is `Item Group`.
- For `brand`, the linked document type is `Brand`.
- For `expense_account`, the linked document type is `Account`.
- For `item_tax_template`, the linked document type is `Item Tax Template`.
- For `cost_center`, the linked document type is `Cost Center`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L127–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L127-L139) `<module>`; [delivery_note_item.json L208–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L208-L221) `<module>`; [delivery_note_item.json L226–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L226-L233) `<module>`; [delivery_note_item.json L477–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L477-L482) `<module>`; [delivery_note_item.json L488–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L488-L519) `<module>`; [delivery_note_item.json L550–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L550-L573) `<module>`; [delivery_note_item.json L588–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L588-L613) `<module>`

---

<a id="e-stk-rcpt-dlv-497"></a>

### E-STK-RCPT-DLV-497 · Delivery Note Item · Link fields from against_sales_order

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Link` field type to `against_sales_order`, `against_sales_invoice`, `project`, `purchase_order`, `material_request`, `serial_and_batch_bundle`, `batch_no`, `against_pick_list`. For `against_sales_order`, the linked document type is `Sales Order`. For `against_sales_invoice`, the linked document type is `Sales Invoice`. For `project`, the linked document type is `Project`. For `purchase_order`, the linked document type is `Purchase Order`. For `material_request`, the linked document type is `Material Request`. For `serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`. For `batch_no`, the linked document type is `Batch`. For `against_pick_list`, the linked document type is `Pick List`.

**Conditions**

- For `against_sales_order`, the linked document type is `Sales Order`.
- For `against_sales_invoice`, the linked document type is `Sales Invoice`.
- For `project`, the linked document type is `Project`.
- For `purchase_order`, the linked document type is `Purchase Order`.
- For `material_request`, the linked document type is `Material Request`.
- For `serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`.
- For `batch_no`, the linked document type is `Batch`.
- For `against_pick_list`, the linked document type is `Pick List`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L622–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L622-L641) `<module>`; [delivery_note_item.json L726–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L726-L731) `<module>`; [delivery_note_item.json L801–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L801-L809) `<module>`; [delivery_note_item.json L829–834](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L829-L834) `<module>`; [delivery_note_item.json L864–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L864-L873) `<module>`; [delivery_note_item.json L896–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L896-L903) `<module>`; [delivery_note_item.json L953–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L953-L962) `<module>`

---

<a id="e-stk-rcpt-dlv-498"></a>

### E-STK-RCPT-DLV-498 · Delivery Note Item · Text Editor fields from description

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Text Editor` field type to `description`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L169–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L169-L177) `<module>`

---

<a id="e-stk-rcpt-dlv-499"></a>

### E-STK-RCPT-DLV-499 · Delivery Note Item · Attach fields from image

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Attach` field type to `image`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L178–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L178-L184) `<module>`

---

<a id="e-stk-rcpt-dlv-500"></a>

### E-STK-RCPT-DLV-500 · Delivery Note Item · Float fields from qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Float` field type to `qty`, `conversion_factor`, `stock_qty`, `margin_rate_or_amount`, `discount_percentage`, `weight_per_unit`, `total_weight`, `actual_qty`, `actual_batch_qty`, `installed_qty`, `returned_qty`, `received_qty`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L197–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L197-L207) `<module>`; [delivery_note_item.json L234–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L234-L252) `<module>`; [delivery_note_item.json L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L296-L302) `<module>`; [delivery_note_item.json L316–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L316-L326) `<module>`; [delivery_note_item.json L461–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L461-L471) `<module>`; [delivery_note_item.json L525–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L525-L549) `<module>`; [delivery_note_item.json L666–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L666-L677) `<module>`; [delivery_note_item.json L750–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L750-L757) `<module>`; [delivery_note_item.json L844–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L844-L853) `<module>`

---

<a id="e-stk-rcpt-dlv-501"></a>

### E-STK-RCPT-DLV-501 · Delivery Note Item · Float fields from packed_qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Float` field type to `packed_qty`, `company_total_stock`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L854-L863) `<module>`; [delivery_note_item.json L936–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L936-L944) `<module>`

---

<a id="e-stk-rcpt-dlv-502"></a>

### E-STK-RCPT-DLV-502 · Delivery Note Item · Currency fields from price_list_rate

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Currency` field type to `price_list_rate`, `base_price_list_rate`, `rate_with_margin`, `discount_amount`, `base_rate_with_margin`, `rate`, `amount`, `base_rate`, `base_amount`, `net_rate`, `net_amount`, `base_net_rate`. For `price_list_rate`, `rate_with_margin`, `discount_amount`, `rate`, `amount`, `net_rate`, `net_amount`, the currency reference is `currency`. For `base_price_list_rate`, `base_rate_with_margin`, `base_rate`, `base_amount`, `base_net_rate`, the currency reference is `Company:company:default_currency`.

**Conditions**

- For `price_list_rate`, `rate_with_margin`, `discount_amount`, `rate`, `amount`, `net_rate`, `net_amount`, the currency reference is `currency`.
- For `base_price_list_rate`, `base_rate_with_margin`, `base_rate`, `base_amount`, `base_net_rate`, the currency reference is `Company:company:default_currency`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L257-L280) `<module>`; [delivery_note_item.json L303–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L303-L311) `<module>`; [delivery_note_item.json L327–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L327-L342) `<module>`; [delivery_note_item.json L347–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L347-L370) `<module>`; [delivery_note_item.json L375–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L375-L398) `<module>`; [delivery_note_item.json L419–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L419-L434) `<module>`; [delivery_note_item.json L439–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L439-L446) `<module>`

---

<a id="e-stk-rcpt-dlv-503"></a>

### E-STK-RCPT-DLV-503 · Delivery Note Item · Currency fields from base_net_amount

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Currency` field type to `base_net_amount`, `billed_amt`, `incoming_rate`, `stock_uom_rate`, `distributed_discount_amount`, `mapped_additional_discount_amount`. For `base_net_amount`, `incoming_rate`, the currency reference is `Company:company:default_currency`. For `billed_amt`, `stock_uom_rate`, `distributed_discount_amount`, `mapped_additional_discount_amount`, the currency reference is `currency`.

**Conditions**

- For `base_net_amount`, `incoming_rate`, the currency reference is `Company:company:default_currency`.
- For `billed_amt`, `stock_uom_rate`, `distributed_discount_amount`, `mapped_additional_discount_amount`, the currency reference is `currency`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L447–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L447-L454) `<module>`; [delivery_note_item.json L678–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L678-L686) `<module>`; [delivery_note_item.json L758–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L758-L775) `<module>`; [delivery_note_item.json L919–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L919-L935) `<module>`

---

<a id="e-stk-rcpt-dlv-504"></a>

### E-STK-RCPT-DLV-504 · Delivery Note Item · choices for margin_type

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item form lists these choices for `margin_type` in order, a blank choice, `Percentage`, `Amount`.

**Conditions**

- The Delivery Note Item form lists these choices for `margin_type` in order, a blank choice, `Percentage`, `Amount`.

**Edge cases**

- The Delivery Note Item form lists these choices for `margin_type` in order, a blank choice, `Percentage`, `Amount`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L288–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L288-L295) `<module>`

---

<a id="e-stk-rcpt-dlv-505"></a>

### E-STK-RCPT-DLV-505 · Delivery Note Item · Small Text fields from pricing_rules

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Small Text` field type to `pricing_rules`, `item_tax_rate`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L399-L406) `<module>`; [delivery_note_item.json L574–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L574-L583) `<module>`

---

<a id="e-stk-rcpt-dlv-506"></a>

### E-STK-RCPT-DLV-506 · Delivery Note Item · Check fields from is_free_item

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Check` field type to `is_free_item`, `allow_zero_valuation_rate`, `page_break`, `grant_commission`, `has_item_scanned`, `use_serial_batch_fields`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L407–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L407-L414) `<module>`; [delivery_note_item.json L614–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L614-L621) `<module>`; [delivery_note_item.json L687–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L687-L696) `<module>`; [delivery_note_item.json L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L776-L783) `<module>`; [delivery_note_item.json L821–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L821-L828) `<module>`; [delivery_note_item.json L904–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L904-L909) `<module>`

---

<a id="e-stk-rcpt-dlv-507"></a>

### E-STK-RCPT-DLV-507 · Delivery Note Item · Text fields from serial_no

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The Delivery Note Item schema assigns the `Text` field type to `serial_no`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L890–895](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L890-L895) `<module>`

---

<a id="e-stk-rcpt-dlv-508"></a>

### E-STK-RCPT-DLV-508 · Delivery Note Item · reqd from item_code

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item requires a value for `item_code`, `item_name`, `qty`, `stock_uom`, `uom`, `conversion_factor`.

**Conditions**

- The field definition for Delivery Note Item requires a value for `item_code`, `item_name`, `qty`, `stock_uom`, `uom`, `conversion_factor`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L127–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L127-L150) `<module>`; [delivery_note_item.json L197–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L197-L221) `<module>`; [delivery_note_item.json L226–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L226-L243) `<module>`

---

<a id="e-stk-rcpt-dlv-509"></a>

### E-STK-RCPT-DLV-509 · Delivery Note Item · non_negative from packed_qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item disallows negative input for `packed_qty`.

**Conditions**

- The field definition for Delivery Note Item disallows negative input for `packed_qty`.

**Edge cases**

- The field definition for Delivery Note Item disallows negative input for `packed_qty`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L854-L863) `<module>`

---

<a id="e-stk-rcpt-dlv-510"></a>

### E-STK-RCPT-DLV-510 · Delivery Note Item · read_only from customer_item_code

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item marks these fields as read-only by default, `customer_item_code`, `stock_uom`, `conversion_factor`, `stock_qty`, `price_list_rate`, `base_price_list_rate`, `rate_with_margin`, `base_rate_with_margin`, `amount`, `base_rate`, `base_amount`, `pricing_rules`, `is_free_item`, `net_rate`, `net_amount`, `base_net_rate`, `base_net_amount`, `total_weight`.

**Conditions**

- The field definition for Delivery Note Item marks these fields as read-only by default, `customer_item_code`, `stock_uom`, `conversion_factor`, `stock_qty`, `price_list_rate`, `base_price_list_rate`, `rate_with_margin`, `base_rate_with_margin`, `amount`, `base_rate`, `base_amount`, `pricing_rules`, `is_free_item`, `net_rate`, `net_amount`, `base_net_rate`, `base_net_amount`, `total_weight`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L155-L162) `<module>`; [delivery_note_item.json L208–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L208-L221) `<module>`; [delivery_note_item.json L234–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L234-L252) `<module>`; [delivery_note_item.json L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L257-L280) `<module>`; [delivery_note_item.json L303–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L303-L311) `<module>`; [delivery_note_item.json L334–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L334-L342) `<module>`; [delivery_note_item.json L359–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L359-L370) `<module>`; [delivery_note_item.json L375–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L375-L414) `<module>`; [delivery_note_item.json L419–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L419-L434) `<module>`; [delivery_note_item.json L439–454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L439-L454) `<module>`; [delivery_note_item.json L466–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L466-L471) `<module>`

---

<a id="e-stk-rcpt-dlv-511"></a>

### E-STK-RCPT-DLV-511 · Delivery Note Item · read_only from actual_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item marks these fields as read-only by default, `actual_qty`, `actual_batch_qty`, `item_group`, `brand`, `item_tax_rate`, `against_sales_order`, `against_sales_invoice`, `so_detail`, `si_detail`, `installed_qty`, `billed_amt`, `dn_detail`, `returned_qty`, `incoming_rate`, `stock_uom_rate`, `grant_commission`, `pick_list_item`, `purchase_order`.

**Conditions**

- The field definition for Delivery Note Item marks these fields as read-only by default, `actual_qty`, `actual_batch_qty`, `item_group`, `brand`, `item_tax_rate`, `against_sales_order`, `against_sales_invoice`, `so_detail`, `si_detail`, `installed_qty`, `billed_amt`, `dn_detail`, `returned_qty`, `incoming_rate`, `stock_uom_rate`, `grant_commission`, `pick_list_item`, `purchase_order`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L525–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L525-L583) `<module>`; [delivery_note_item.json L622–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L622-L686) `<module>`; [delivery_note_item.json L732–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L732-L741) `<module>`; [delivery_note_item.json L750–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L750-L793) `<module>`; [delivery_note_item.json L801–809](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L801-L809) `<module>`

---

<a id="e-stk-rcpt-dlv-512"></a>

### E-STK-RCPT-DLV-512 · Delivery Note Item · read_only from purchase_order_item

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item marks these fields as read-only by default, `purchase_order_item`, `has_item_scanned`, `received_qty`, `packed_qty`, `mapped_additional_discount_amount`, `company_total_stock`, `against_pick_list`.

**Conditions**

- The field definition for Delivery Note Item marks these fields as read-only by default, `purchase_order_item`, `has_item_scanned`, `received_qty`, `packed_qty`, `mapped_additional_discount_amount`, `company_total_stock`, `against_pick_list`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L814–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L814-L828) `<module>`; [delivery_note_item.json L844–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L844-L863) `<module>`; [delivery_note_item.json L925–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L925-L944) `<module>`; [delivery_note_item.json L953–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L953-L962) `<module>`

---

<a id="e-stk-rcpt-dlv-513"></a>

### E-STK-RCPT-DLV-513 · Delivery Note Item · no_copy from stock_qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item excludes these fields from copying, `stock_qty`, `target_warehouse`, `quality_inspection`, `actual_qty`, `actual_batch_qty`, `expense_account`, `cost_center`, `allow_zero_valuation_rate`, `against_sales_order`, `against_sales_invoice`, `so_detail`, `si_detail`, `installed_qty`, `billed_amt`, `dn_detail`, `returned_qty`, `incoming_rate`, `stock_uom_rate`.

**Conditions**

- The field definition for Delivery Note Item excludes these fields from copying, `stock_qty`, `target_warehouse`, `quality_inspection`, `actual_qty`, `actual_batch_qty`, `expense_account`, `cost_center`, `allow_zero_valuation_rate`, `against_sales_order`, `against_sales_invoice`, `so_detail`, `si_detail`, `installed_qty`, `billed_amt`, `dn_detail`, `returned_qty`, `incoming_rate`, `stock_uom_rate`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L244–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L244-L252) `<module>`; [delivery_note_item.json L500–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L500-L519) `<module>`; [delivery_note_item.json L525–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L525-L549) `<module>`; [delivery_note_item.json L588–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L588-L596) `<module>`; [delivery_note_item.json L604–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L604-L686) `<module>`; [delivery_note_item.json L732–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L732-L741) `<module>`; [delivery_note_item.json L750–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L750-L775) `<module>`

---

<a id="e-stk-rcpt-dlv-514"></a>

### E-STK-RCPT-DLV-514 · Delivery Note Item · no_copy from pick_list_item

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item excludes these fields from copying, `pick_list_item`, `received_qty`, `packed_qty`, `serial_and_batch_bundle`, `company_total_stock`, `against_pick_list`.

**Conditions**

- The field definition for Delivery Note Item excludes these fields from copying, `pick_list_item`, `received_qty`, `packed_qty`, `serial_and_batch_bundle`, `company_total_stock`, `against_pick_list`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L784-L793) `<module>`; [delivery_note_item.json L844–873](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L844-L873) `<module>`; [delivery_note_item.json L936–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L936-L944) `<module>`; [delivery_note_item.json L953–962](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L953-L962) `<module>`

---

<a id="e-stk-rcpt-dlv-515"></a>

### E-STK-RCPT-DLV-515 · Delivery Note Item · hidden from customer_item_code

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item hides these fields by default, `customer_item_code`, `image`, `pricing_rules`, `target_warehouse`, `item_group`, `brand`, `item_tax_rate`, `so_detail`, `si_detail`, `dn_detail`, `pick_list_item`.

**Conditions**

- The field definition for Delivery Note Item hides these fields by default, `customer_item_code`, `image`, `pricing_rules`, `target_warehouse`, `item_group`, `brand`, `item_tax_rate`, `so_detail`, `si_detail`, `dn_detail`, `pick_list_item`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L155-L162) `<module>`; [delivery_note_item.json L178–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L178-L184) `<module>`; [delivery_note_item.json L399–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L399-L406) `<module>`; [delivery_note_item.json L500–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L500-L510) `<module>`; [delivery_note_item.json L550–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L550-L583) `<module>`; [delivery_note_item.json L642–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L642-L665) `<module>`; [delivery_note_item.json L732–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L732-L741) `<module>`; [delivery_note_item.json L784–793](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L784-L793) `<module>`

---

<a id="e-stk-rcpt-dlv-516"></a>

### E-STK-RCPT-DLV-516 · Delivery Note Item · allow_on_submit from actual_qty

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item permits changes after submission to `actual_qty`, `actual_batch_qty`, `page_break`, `company_total_stock`.

**Conditions**

- The field definition for Delivery Note Item permits changes after submission to `actual_qty`, `actual_batch_qty`, `page_break`, `company_total_stock`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L525–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L525-L549) `<module>`; [delivery_note_item.json L687–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L687-L696) `<module>`; [delivery_note_item.json L936–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L936-L944) `<module>`

---

<a id="e-stk-rcpt-dlv-517"></a>

### E-STK-RCPT-DLV-517 · Delivery Note Item · ignore_user_permissions from target_warehouse

`data-model` · trigger `validate` · applies to Delivery Note Item · confidence high

The field definition for Delivery Note Item marks these fields to ignore user permission filtering, `target_warehouse`.

**Conditions**

- The field definition for Delivery Note Item marks these fields to ignore user permission filtering, `target_warehouse`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L500–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L500-L510) `<module>`

---

<a id="e-stk-rcpt-dlv-518"></a>

### E-STK-RCPT-DLV-518 · Delivery Note Item · declared decimal precision for conversion_factor

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

When constructing the Delivery Note Item form, use the declared decimal precision `9` for `conversion_factor`, `mapped_additional_discount_amount`.

**Conditions**

- When constructing the Delivery Note Item form, use the declared decimal precision `9` for `conversion_factor`, `mapped_additional_discount_amount`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L234–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L234-L243) `<module>`; [delivery_note_item.json L925–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L925-L935) `<module>`

---

<a id="e-stk-rcpt-dlv-519"></a>

### E-STK-RCPT-DLV-519 · Delivery Note Item · initial default for is_free_item

`defaulting` · trigger `client` · applies to Delivery Note Item · confidence high

When constructing the Delivery Note Item form, use the initial default `0` for `is_free_item`, `allow_zero_valuation_rate`, `page_break`, `grant_commission`, `has_item_scanned`, `packed_qty`, `use_serial_batch_fields`, `mapped_additional_discount_amount`.

**Conditions**

- When constructing the Delivery Note Item form, use the initial default `0` for `is_free_item`, `allow_zero_valuation_rate`, `page_break`, `grant_commission`, `has_item_scanned`, `packed_qty`, `use_serial_batch_fields`, `mapped_additional_discount_amount`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L407–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L407-L414) `<module>`; [delivery_note_item.json L614–621](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L614-L621) `<module>`; [delivery_note_item.json L687–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L687-L696) `<module>`; [delivery_note_item.json L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L776-L783) `<module>`; [delivery_note_item.json L821–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L821-L828) `<module>`; [delivery_note_item.json L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L854-L863) `<module>`; [delivery_note_item.json L904–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L904-L909) `<module>`; [delivery_note_item.json L925–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L925-L935) `<module>`

---

<a id="e-stk-rcpt-dlv-520"></a>

### E-STK-RCPT-DLV-520 · Delivery Note Item · initial default for cost_center

`defaulting` · trigger `client` · applies to Delivery Note Item · confidence high

When constructing the Delivery Note Item form, use the initial default `:Company` for `cost_center`.

**Conditions**

- When constructing the Delivery Note Item form, use the initial default `:Company` for `cost_center`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L604–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L604-L613) `<module>`

---

<a id="e-stk-rcpt-dlv-521"></a>

### E-STK-RCPT-DLV-521 · Delivery Note Item · linked defaults for image

`defaulting` · trigger `client` · applies to Delivery Note Item · confidence high

When fetching linked values on Delivery Note Item, use these field mappings. Populate `image` from `item_code.image`. Populate `grant_commission` from `item_code.grant_commission`.

**Conditions**

- When fetching linked values on Delivery Note Item, use these field mappings.

**Steps**

1. When fetching linked values on Delivery Note Item, use these field mappings.
2. Populate `image` from `item_code.image`.
3. Populate `grant_commission` from `item_code.grant_commission`.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L178–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L178-L184) `<module>`; [delivery_note_item.json L776–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L776-L783) `<module>`

---

<a id="e-stk-rcpt-dlv-522"></a>

### E-STK-RCPT-DLV-522 · Delivery Note Item · depends_on for stock_uom

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `stock_uom`, `conversion_factor`, `stock_qty` when the field `uom` differs from `stock_uom`. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `stock_uom`, `conversion_factor`, `stock_qty` when the field `uom` differs from `stock_uom`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L208–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L208-L221) `<module>`; [delivery_note_item.json L234–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L234-L252) `<module>`

---

<a id="e-stk-rcpt-dlv-523"></a>

### E-STK-RCPT-DLV-523 · Delivery Note Item · depends_on for margin_type

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `margin_type`, `discount_percentage`, `discount_amount` when the field `price_list_rate` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `margin_type`, `discount_percentage`, `discount_amount` when the field `price_list_rate` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L288–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L288-L295) `<module>`; [delivery_note_item.json L316–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L316-L333) `<module>`

---

<a id="e-stk-rcpt-dlv-524"></a>

### E-STK-RCPT-DLV-524 · Delivery Note Item · depends_on for margin_rate_or_amount

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `margin_rate_or_amount` when the field `margin_type` is truthy and the field `price_list_rate` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `margin_rate_or_amount` when the field `margin_type` is truthy and the field `price_list_rate` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L296-L302) `<module>`

---

<a id="e-stk-rcpt-dlv-525"></a>

### E-STK-RCPT-DLV-525 · Delivery Note Item · depends_on for rate_with_margin

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `rate_with_margin`, `base_rate_with_margin` when the field `margin_type` is truthy and the field `price_list_rate` is truthy and the field `margin_rate_or_amount` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `rate_with_margin`, `base_rate_with_margin` when the field `margin_type` is truthy and the field `price_list_rate` is truthy and the field `margin_rate_or_amount` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L303–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L303-L311) `<module>`; [delivery_note_item.json L334–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L334-L342) `<module>`

---

<a id="e-stk-rcpt-dlv-526"></a>

### E-STK-RCPT-DLV-526 · Delivery Note Item · depends_on for target_warehouse

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `target_warehouse` when the parent field `is_internal_customer` is truthy or the field `target_warehouse` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `target_warehouse` when the parent field `is_internal_customer` is truthy or the field `target_warehouse` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L500–510](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L500-L510) `<module>`

---

<a id="e-stk-rcpt-dlv-527"></a>

### E-STK-RCPT-DLV-527 · Delivery Note Item · depends_on for quality_inspection

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `quality_inspection` when the field `__islocal` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `quality_inspection` when the field `__islocal` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L511–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L511-L519) `<module>`

---

<a id="e-stk-rcpt-dlv-528"></a>

### E-STK-RCPT-DLV-528 · Delivery Note Item · depends_on for actual_batch_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `actual_batch_qty` when the field `batch_no` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `actual_batch_qty` when the field `batch_no` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L538–549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L538-L549) `<module>`

---

<a id="e-stk-rcpt-dlv-529"></a>

### E-STK-RCPT-DLV-529 · Delivery Note Item · depends_on for returned_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `returned_qty` when the field `returned_qty` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `returned_qty` when the field `returned_qty` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L750–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L750-L757) `<module>`

---

<a id="e-stk-rcpt-dlv-530"></a>

### E-STK-RCPT-DLV-530 · Delivery Note Item · depends_on for stock_uom_rate

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `stock_uom_rate` when the field `uom` differs from `stock_uom`. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `stock_uom_rate` when the field `uom` differs from `stock_uom`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L767–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L767-L775) `<module>`

---

<a id="e-stk-rcpt-dlv-531"></a>

### E-STK-RCPT-DLV-531 · Delivery Note Item · depends_on for internal_transfer_section

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `internal_transfer_section` when the parent field `is_internal_customer` equals `1`. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `internal_transfer_section` when the parent field `is_internal_customer` equals `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L794–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L794-L800) `<module>`

---

<a id="e-stk-rcpt-dlv-532"></a>

### E-STK-RCPT-DLV-532 · Delivery Note Item · depends_on for has_item_scanned

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `has_item_scanned` when the field `barcode` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `has_item_scanned` when the field `barcode` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L821–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L821-L828) `<module>`

---

<a id="e-stk-rcpt-dlv-533"></a>

### E-STK-RCPT-DLV-533 · Delivery Note Item · depends_on for received_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `received_qty` when the parent field `is_internal_customer` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `received_qty` when the parent field `is_internal_customer` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L844–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L844-L853) `<module>`

---

<a id="e-stk-rcpt-dlv-534"></a>

### E-STK-RCPT-DLV-534 · Delivery Note Item · depends_on for packed_qty

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `packed_qty` when the field `packed_qty` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `packed_qty` when the field `packed_qty` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L854–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L854-L863) `<module>`

---

<a id="e-stk-rcpt-dlv-535"></a>

### E-STK-RCPT-DLV-535 · Delivery Note Item · depends_on for serial_and_batch_bundle

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `serial_and_batch_bundle`, `pick_serial_and_batch` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `serial_and_batch_bundle`, `pick_serial_and_batch` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L864–879](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L864-L879) `<module>`

---

<a id="e-stk-rcpt-dlv-536"></a>

### E-STK-RCPT-DLV-536 · Delivery Note Item · depends_on for serial_no

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, show `serial_no`, `batch_no`, `section_break_qyjv` when the field `use_serial_batch_fields` strictly equals `1`. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, show `serial_no`, `batch_no`, `section_break_qyjv` when the field `use_serial_batch_fields` strictly equals `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L890–903](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L890-L903) `<module>`; [delivery_note_item.json L910–914](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L910-L914) `<module>`

---

<a id="e-stk-rcpt-dlv-537"></a>

### E-STK-RCPT-DLV-537 · Delivery Note Item · collapsible_depends_on for discount_and_margin

`data-model` · trigger `client` · applies to Delivery Note Item · confidence high

On the Delivery Note Item form, apply the collapse condition to `discount_and_margin` when the field `margin_type` is truthy or the field `discount_amount` is truthy or the field `distributed_discount_amount` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Note Item form, apply the collapse condition to `discount_and_margin` when the field `margin_type` is truthy or the field `discount_amount` is truthy or the field `distributed_discount_amount` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_note_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.py#L8-L8) `<module>`; [delivery_note_item.json L281–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note_item/delivery_note_item.json#L281-L287) `<module>`

---

<a id="e-stk-rcpt-dlv-538"></a>

### E-STK-RCPT-DLV-538 · Delivery Settings · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Delivery Settings · confidence high

Delivery Settings is a singleton. It has no independent submission stage. The definition specifies no naming expression. Track changes to these records. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L4-L4) `<module>`; [delivery_settings.json L56–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L56-L56) `<module>`; [delivery_settings.json L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L61-L61) `<module>`; [delivery_settings.json L77–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L77-L80) `<module>`

---

<a id="e-stk-rcpt-dlv-539"></a>

### E-STK-RCPT-DLV-539 · Delivery Settings · role grants for Delivery Manager

`permission` · trigger `called-by:has_permission` · applies to Delivery Settings · confidence high

At permission level 0, the Delivery Settings definition grants `create`, `delete`, `email`, `print`, `read`, `share`, `write` to the following roles. The roles are Delivery Manager.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L63–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L63-L74) `<module>`

---

<a id="e-stk-rcpt-dlv-540"></a>

### E-STK-RCPT-DLV-540 · Delivery Settings · Link fields from dispatch_template

`data-model` · trigger `validate` · applies to Delivery Settings · confidence high

The Delivery Settings schema assigns the `Link` field type to `dispatch_template`, `dispatch_attachment`. For `dispatch_template`, the linked document type is `Email Template`. For `dispatch_attachment`, the linked document type is `Print Format`.

**Conditions**

- For `dispatch_template`, the linked document type is `Email Template`.
- For `dispatch_attachment`, the linked document type is `Print Format`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L21–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L21-L34) `<module>`

---

<a id="e-stk-rcpt-dlv-541"></a>

### E-STK-RCPT-DLV-541 · Delivery Settings · Check fields from send_with_attachment

`data-model` · trigger `validate` · applies to Delivery Settings · confidence high

The Delivery Settings schema assigns the `Check` field type to `send_with_attachment`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L35-L40) `<module>`

---

<a id="e-stk-rcpt-dlv-542"></a>

### E-STK-RCPT-DLV-542 · Delivery Settings · Int fields from stop_delay

`data-model` · trigger `validate` · applies to Delivery Settings · confidence high

The Delivery Settings schema assigns the `Int` field type to `stop_delay`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L45-L51) `<module>`

---

<a id="e-stk-rcpt-dlv-543"></a>

### E-STK-RCPT-DLV-543 · Delivery Settings · non_negative from stop_delay

`data-model` · trigger `validate` · applies to Delivery Settings · confidence high

The field definition for Delivery Settings disallows negative input for `stop_delay`.

**Conditions**

- The field definition for Delivery Settings disallows negative input for `stop_delay`.

**Edge cases**

- The field definition for Delivery Settings disallows negative input for `stop_delay`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L45–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L45-L51) `<module>`

---

<a id="e-stk-rcpt-dlv-544"></a>

### E-STK-RCPT-DLV-544 · Delivery Settings · initial default for send_with_attachment

`defaulting` · trigger `client` · applies to Delivery Settings · confidence high

When constructing the Delivery Settings form, use the initial default `0` for `send_with_attachment`.

**Conditions**

- When constructing the Delivery Settings form, use the initial default `0` for `send_with_attachment`.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L35-L40) `<module>`

---

<a id="e-stk-rcpt-dlv-545"></a>

### E-STK-RCPT-DLV-545 · Delivery Settings · depends_on for dispatch_attachment

`data-model` · trigger `client` · applies to Delivery Settings · confidence high

On the Delivery Settings form, show `dispatch_attachment` when the field `send_with_attachment` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Settings form, show `dispatch_attachment` when the field `send_with_attachment` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_settings.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.py#L9-L9) `<module>`; [delivery_settings.json L27–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_settings/delivery_settings.json#L27-L34) `<module>`

---

<a id="e-stk-rcpt-dlv-546"></a>

### E-STK-RCPT-DLV-546 · Delivery Stop · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Delivery Stop · confidence high

Delivery Stop is a child table. It has no independent submission stage. The definition specifies no naming expression. Track changes to these records. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L4-L4) `<module>`; [delivery_stop.json L184–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L184-L184) `<module>`; [delivery_stop.json L189–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L189-L189) `<module>`; [delivery_stop.json L193–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L193-L196) `<module>`

---

<a id="e-stk-rcpt-dlv-547"></a>

### E-STK-RCPT-DLV-547 · Delivery Stop · Link fields from customer

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Link` field type to `customer`, `address`, `delivery_note`, `contact`, `uom`. For `customer`, the linked document type is `Customer`. For `address`, the linked document type is `Address`. For `delivery_note`, the linked document type is `Delivery Note`. For `contact`, the linked document type is `Contact`. For `uom`, the linked document type is `UOM`.

**Conditions**

- For `customer`, the linked document type is `Customer`.
- For `address`, the linked document type is `Address`.
- For `delivery_note`, the linked document type is `Delivery Note`.
- For `contact`, the linked document type is `Contact`.
- For `uom`, the linked document type is `UOM`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L34–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L34-L50) `<module>`; [delivery_stop.json L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L83-L92) `<module>`; [delivery_stop.json L108–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L108-L114) `<module>`; [delivery_stop.json L159–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L159-L166) `<module>`

---

<a id="e-stk-rcpt-dlv-548"></a>

### E-STK-RCPT-DLV-548 · Delivery Stop · Check fields from locked

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Check` field type to `locked`, `visited`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L51-L57) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-549"></a>

### E-STK-RCPT-DLV-549 · Delivery Stop · Small Text fields from customer_address

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Small Text` field type to `customer_address`, `customer_contact`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L62–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L62-L67) `<module>`; [delivery_stop.json L125–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L125-L130) `<module>`

---

<a id="e-stk-rcpt-dlv-550"></a>

### E-STK-RCPT-DLV-550 · Delivery Stop · Currency fields from grand_total

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Currency` field type to `grand_total`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L97-L102) `<module>`

---

<a id="e-stk-rcpt-dlv-551"></a>

### E-STK-RCPT-DLV-551 · Delivery Stop · Data fields from email_sent_to

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Data` field type to `email_sent_to`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L115-L120) `<module>`

---

<a id="e-stk-rcpt-dlv-552"></a>

### E-STK-RCPT-DLV-552 · Delivery Stop · Float fields from distance

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Float` field type to `distance`, `lat`, `lng`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L136-L142) `<module>`; [delivery_stop.json L149–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L149-L154) `<module>`; [delivery_stop.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L167-L172) `<module>`

---

<a id="e-stk-rcpt-dlv-553"></a>

### E-STK-RCPT-DLV-553 · Delivery Stop · Datetime fields from estimated_arrival

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Datetime` field type to `estimated_arrival`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L143–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L143-L148) `<module>`

---

<a id="e-stk-rcpt-dlv-554"></a>

### E-STK-RCPT-DLV-554 · Delivery Stop · Text Editor fields from details

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The Delivery Stop schema assigns the `Text Editor` field type to `details`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L178–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L178-L182) `<module>`

---

<a id="e-stk-rcpt-dlv-555"></a>

### E-STK-RCPT-DLV-555 · Delivery Stop · reqd from address

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop requires a value for `address`.

**Conditions**

- The field definition for Delivery Stop requires a value for `address`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L42-L50) `<module>`

---

<a id="e-stk-rcpt-dlv-556"></a>

### E-STK-RCPT-DLV-556 · Delivery Stop · read_only from customer_address

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop marks these fields as read-only by default, `customer_address`, `delivery_note`, `grand_total`, `email_sent_to`, `customer_contact`, `distance`, `uom`.

**Conditions**

- The field definition for Delivery Stop marks these fields as read-only by default, `customer_address`, `delivery_note`, `grand_total`, `email_sent_to`, `customer_contact`, `distance`, `uom`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L62–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L62-L67) `<module>`; [delivery_stop.json L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L83-L92) `<module>`; [delivery_stop.json L97–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L97-L102) `<module>`; [delivery_stop.json L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L115-L120) `<module>`; [delivery_stop.json L125–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L125-L130) `<module>`; [delivery_stop.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L136-L142) `<module>`; [delivery_stop.json L159–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L159-L166) `<module>`

---

<a id="e-stk-rcpt-dlv-557"></a>

### E-STK-RCPT-DLV-557 · Delivery Stop · no_copy from visited

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop excludes these fields from copying, `visited`, `delivery_note`.

**Conditions**

- The field definition for Delivery Stop excludes these fields from copying, `visited`, `delivery_note`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`; [delivery_stop.json L83–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L83-L92) `<module>`

---

<a id="e-stk-rcpt-dlv-558"></a>

### E-STK-RCPT-DLV-558 · Delivery Stop · hidden from lat

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop hides these fields by default, `lat`, `lng`.

**Conditions**

- The field definition for Delivery Stop hides these fields by default, `lat`, `lng`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L149–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L149-L154) `<module>`; [delivery_stop.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L167-L172) `<module>`

---

<a id="e-stk-rcpt-dlv-559"></a>

### E-STK-RCPT-DLV-559 · Delivery Stop · allow_on_submit from visited

`data-model` · trigger `validate` · applies to Delivery Stop · confidence high

The field definition for Delivery Stop permits changes after submission to `visited`.

**Conditions**

- The field definition for Delivery Stop permits changes after submission to `visited`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-560"></a>

### E-STK-RCPT-DLV-560 · Delivery Stop · declared decimal precision for distance

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

When constructing the Delivery Stop form, use the declared decimal precision `2` for `distance`.

**Conditions**

- When constructing the Delivery Stop form, use the declared decimal precision `2` for `distance`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L136-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-561"></a>

### E-STK-RCPT-DLV-561 · Delivery Stop · initial default for locked

`defaulting` · trigger `client` · applies to Delivery Stop · confidence high

When constructing the Delivery Stop form, use the initial default `0` for `locked`, `visited`.

**Conditions**

- When constructing the Delivery Stop form, use the initial default `0` for `locked`, `visited`.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L51–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L51-L57) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-562"></a>

### E-STK-RCPT-DLV-562 · Delivery Stop · depends_on for visited

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

On the Delivery Stop form, show `visited` when the field `docstatus` equals `1`. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Stop form, show `visited` when the field `docstatus` equals `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L68–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L68-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-563"></a>

### E-STK-RCPT-DLV-563 · Delivery Stop · depends_on for uom

`data-model` · trigger `client` · applies to Delivery Stop · confidence high

On the Delivery Stop form, show `uom` when the field `distance` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Stop form, show `uom` when the field `distance` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_stop.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.py#L8-L8) `<module>`; [delivery_stop.json L159–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_stop/delivery_stop.json#L159-L166) `<module>`

---

<a id="e-stk-rcpt-dlv-564"></a>

### E-STK-RCPT-DLV-564 · Delivery Trip · identity and lifecycle

`naming` · trigger `before_insert` · applies to Delivery Trip · confidence high

Delivery Trip is an independent document. It supports submission. Use the selected naming series. The configured sort is `creation` in descending order.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L3-L3) `<module>`; [delivery_trip.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L6-L6) `<module>`; [delivery_trip.json L192–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L192-L192) `<module>`; [delivery_trip.json L197–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L197-L198) `<module>`; [delivery_trip.json L262–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L262-L263) `<module>`

---

<a id="e-stk-rcpt-dlv-565"></a>

### E-STK-RCPT-DLV-565 · Delivery Trip · role grants for Fulfillment User, Stock User, Delivery User, Delivery Manager

`permission` · trigger `called-by:has_permission` · applies to Delivery Trip · confidence high

At permission level 0, the Delivery Trip definition grants `amend`, `cancel`, `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Fulfillment User, Stock User, Delivery User, Delivery Manager.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L200–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L200-L261) `<module>`

---

<a id="e-stk-rcpt-dlv-566"></a>

### E-STK-RCPT-DLV-566 · Delivery Trip · choices for naming_series

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip form lists these choices for `naming_series` in order, `MAT-DT-.YYYY.-`.

**Conditions**

- The Delivery Trip form lists these choices for `naming_series` in order, `MAT-DT-.YYYY.-`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L37–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L37-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-567"></a>

### E-STK-RCPT-DLV-567 · Delivery Trip · choices for status

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip form lists these choices for `status` in order, `Draft`, `Scheduled`, `In Transit`, `Completed`, `Cancelled`.

**Conditions**

- The Delivery Trip form lists these choices for `status` in order, `Draft`, `Scheduled`, `In Transit`, `Completed`, `Cancelled`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L145-L154) `<module>`

---

<a id="e-stk-rcpt-dlv-568"></a>

### E-STK-RCPT-DLV-568 · Delivery Trip · Link fields from company

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Link` field type to `company`, `driver`, `uom`, `vehicle`, `amended_from`, `driver_address`, `employee`. For `company`, the linked document type is `Company`. For `driver`, the linked document type is `Driver`. For `uom`, the linked document type is `UOM`. For `vehicle`, the linked document type is `Vehicle`. For `amended_from`, the linked document type is `Delivery Trip`. For `driver_address`, the linked document type is `Address`. For `employee`, the linked document type is `Employee`.

**Conditions**

- For `company`, the linked document type is `Company`.
- For `driver`, the linked document type is `Driver`.
- For `uom`, the linked document type is `UOM`.
- For `vehicle`, the linked document type is `Vehicle`.
- For `amended_from`, the linked document type is `Delivery Trip`.
- For `driver_address`, the linked document type is `Address`.
- For `employee`, the linked document type is `Employee`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L43–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L43-L49) `<module>`; [delivery_trip.json L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L67-L72) `<module>`; [delivery_trip.json L88–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L88-L95) `<module>`; [delivery_trip.json L100–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L100-L106) `<module>`; [delivery_trip.json L159–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L159-L175) `<module>`; [delivery_trip.json L182–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L182-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-569"></a>

### E-STK-RCPT-DLV-569 · Delivery Trip · Check fields from email_notification_sent

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Check` field type to `email_notification_sent`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L54-L61) `<module>`

---

<a id="e-stk-rcpt-dlv-570"></a>

### E-STK-RCPT-DLV-570 · Delivery Trip · Data fields from driver_name

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Data` field type to `driver_name`, `driver_email`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L73-L80) `<module>`; [delivery_trip.json L176–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L176-L181) `<module>`

---

<a id="e-stk-rcpt-dlv-571"></a>

### E-STK-RCPT-DLV-571 · Delivery Trip · Float fields from total_distance

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Float` field type to `total_distance`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L81-L87) `<module>`

---

<a id="e-stk-rcpt-dlv-572"></a>

### E-STK-RCPT-DLV-572 · Delivery Trip · Datetime fields from departure_time

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Datetime` field type to `departure_time`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L107–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L107-L113) `<module>`

---

<a id="e-stk-rcpt-dlv-573"></a>

### E-STK-RCPT-DLV-573 · Delivery Trip · Table fields from delivery_stops

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The Delivery Trip schema assigns the `Table` field type to `delivery_stops`. For `delivery_stops`, the child document type is `Delivery Stop`.

**Conditions**

- For `delivery_stops`, the child document type is `Delivery Stop`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L119–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L119-L125) `<module>`

---

<a id="e-stk-rcpt-dlv-574"></a>

### E-STK-RCPT-DLV-574 · Delivery Trip · reqd from company

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The field definition for Delivery Trip requires a value for `company`, `vehicle`, `departure_time`, `delivery_stops`.

**Conditions**

- The field definition for Delivery Trip requires a value for `company`, `vehicle`, `departure_time`, `delivery_stops`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L43–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L43-L49) `<module>`; [delivery_trip.json L100–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L100-L113) `<module>`; [delivery_trip.json L119–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L119-L125) `<module>`

---

<a id="e-stk-rcpt-dlv-575"></a>

### E-STK-RCPT-DLV-575 · Delivery Trip · read_only from email_notification_sent

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

The field definition for Delivery Trip marks these fields as read-only by default, `email_notification_sent`, `driver_name`, `total_distance`, `uom`, `status`, `amended_from`, `driver_email`, `employee`.

**Conditions**

- The field definition for Delivery Trip marks these fields as read-only by default, `email_notification_sent`, `driver_name`, `total_distance`, `uom`, `status`, `amended_from`, `driver_email`, `employee`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L54-L61) `<module>`; [delivery_trip.json L73–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L73-L95) `<module>`; [delivery_trip.json L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L145-L154) `<module>`; [delivery_trip.json L159–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L159-L167) `<module>`; [delivery_trip.json L176–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L176-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-576"></a>

### E-STK-RCPT-DLV-576 · Delivery Trip · no_copy from status

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The field definition for Delivery Trip excludes these fields from copying, `status`, `amended_from`.

**Conditions**

- The field definition for Delivery Trip excludes these fields from copying, `status`, `amended_from`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L145–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L145-L154) `<module>`; [delivery_trip.json L159–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L159-L167) `<module>`

---

<a id="e-stk-rcpt-dlv-577"></a>

### E-STK-RCPT-DLV-577 · Delivery Trip · allow_on_submit from email_notification_sent

`data-model` · trigger `validate` · applies to Delivery Trip · confidence high

The field definition for Delivery Trip permits changes after submission to `email_notification_sent`, `section_break_15`.

**Conditions**

- The field definition for Delivery Trip permits changes after submission to `email_notification_sent`, `section_break_15`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L54-L61) `<module>`; [delivery_trip.json L140–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L140-L144) `<module>`

---

<a id="e-stk-rcpt-dlv-578"></a>

### E-STK-RCPT-DLV-578 · Delivery Trip · declared decimal precision for total_distance

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

When constructing the Delivery Trip form, use the declared decimal precision `2` for `total_distance`.

**Conditions**

- When constructing the Delivery Trip form, use the declared decimal precision `2` for `total_distance`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L81-L87) `<module>`

---

<a id="e-stk-rcpt-dlv-579"></a>

### E-STK-RCPT-DLV-579 · Delivery Trip · initial default for email_notification_sent

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

When constructing the Delivery Trip form, use the initial default `0` for `email_notification_sent`.

**Conditions**

- When constructing the Delivery Trip form, use the initial default `0` for `email_notification_sent`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L54–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L54-L61) `<module>`

---

<a id="e-stk-rcpt-dlv-580"></a>

### E-STK-RCPT-DLV-580 · Delivery Trip · linked defaults for driver_name

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

When fetching linked values on Delivery Trip, use these field mappings. Populate `driver_name` from `driver.full_name`. Populate `employee` from `driver.employee`.

**Conditions**

- When fetching linked values on Delivery Trip, use these field mappings.

**Steps**

1. When fetching linked values on Delivery Trip, use these field mappings.
2. Populate `driver_name` from `driver.full_name`.
3. Populate `employee` from `driver.employee`.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L73–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L73-L80) `<module>`; [delivery_trip.json L182–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L182-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-581"></a>

### E-STK-RCPT-DLV-581 · Delivery Trip · linked defaults for driver_address

`defaulting` · trigger `client` · applies to Delivery Trip · confidence high

When fetching linked values on Delivery Trip, fill only empty destinations. Populate `driver_address` from `driver.address`.

**Conditions**

- When fetching linked values on Delivery Trip, fill only empty destinations.

**Steps**

1. When fetching linked values on Delivery Trip, fill only empty destinations.
2. Populate `driver_address` from `driver.address`.

**Edge cases**

- When fetching linked values on Delivery Trip, fill only empty destinations.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L168–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L168-L175) `<module>`

---

<a id="e-stk-rcpt-dlv-582"></a>

### E-STK-RCPT-DLV-582 · Delivery Trip · depends_on for uom

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

On the Delivery Trip form, show `uom` when the field `total_distance` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Trip form, show `uom` when the field `total_distance` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L88–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L88-L95) `<module>`

---

<a id="e-stk-rcpt-dlv-583"></a>

### E-STK-RCPT-DLV-583 · Delivery Trip · depends_on for calculate_arrival_time

`data-model` · trigger `client` · applies to Delivery Trip · confidence high

On the Delivery Trip form, show `calculate_arrival_time`, `optimize_route` when the field `__islocal` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Delivery Trip form, show `calculate_arrival_time`, `optimize_route` when the field `__islocal` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [delivery_trip.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.py#L14-L14) `<module>`; [delivery_trip.json L126–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_trip/delivery_trip.json#L126-L139) `<module>`

---

<a id="e-stk-rcpt-dlv-584"></a>

### E-STK-RCPT-DLV-584 · Landed Cost Item · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Landed Cost Item · confidence high

Landed Cost Item is a child table. It has no independent submission stage. The definition specifies no naming expression. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L4-L4) `<module>`; [landed_cost_item.json L146–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L146-L146) `<module>`; [landed_cost_item.json L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L151-L151) `<module>`; [landed_cost_item.json L155–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L155-L156) `<module>`

---

<a id="e-stk-rcpt-dlv-585"></a>

### E-STK-RCPT-DLV-585 · Landed Cost Item · Link fields from item_code

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Link` field type to `item_code`, `cost_center`. For `item_code`, the linked document type is `Item`. For `cost_center`, the linked document type is `Cost Center`.

**Conditions**

- For `item_code`, the linked document type is `Item`.
- For `cost_center`, the linked document type is `Cost Center`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L26–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L26-L35) `<module>`; [landed_cost_item.json L112–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L112-L117) `<module>`

---

<a id="e-stk-rcpt-dlv-586"></a>

### E-STK-RCPT-DLV-586 · Landed Cost Item · Text Editor fields from description

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Text Editor` field type to `description`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L36–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L36-L46) `<module>`

---

<a id="e-stk-rcpt-dlv-587"></a>

### E-STK-RCPT-DLV-587 · Landed Cost Item · choices for receipt_document_type

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item form lists these choices for `receipt_document_type` in order, `Purchase Invoice`, `Purchase Receipt`, `Stock Entry`, `Subcontracting Receipt`.

**Conditions**

- The Landed Cost Item form lists these choices for `receipt_document_type` in order, `Purchase Invoice`, `Purchase Receipt`, `Stock Entry`, `Subcontracting Receipt`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L47–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L47-L55) `<module>`

---

<a id="e-stk-rcpt-dlv-588"></a>

### E-STK-RCPT-DLV-588 · Landed Cost Item · Dynamic Link fields from receipt_document

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Dynamic Link` field type to `receipt_document`. For `receipt_document`, the field holding the target type is `receipt_document_type`.

**Conditions**

- For `receipt_document`, the field holding the target type is `receipt_document_type`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L56–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L56-L65) `<module>`

---

<a id="e-stk-rcpt-dlv-589"></a>

### E-STK-RCPT-DLV-589 · Landed Cost Item · Float fields from qty

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Float` field type to `qty`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L70–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L70-L76) `<module>`

---

<a id="e-stk-rcpt-dlv-590"></a>

### E-STK-RCPT-DLV-590 · Landed Cost Item · Currency fields from rate

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Currency` field type to `rate`, `amount`, `applicable_charges`. For `rate`, `amount`, `applicable_charges`, the currency reference is `Company:company:default_currency`.

**Conditions**

- For `rate`, `amount`, `applicable_charges`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L77–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L77-L102) `<module>`

---

<a id="e-stk-rcpt-dlv-591"></a>

### E-STK-RCPT-DLV-591 · Landed Cost Item · Data fields from purchase_receipt_item

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Data` field type to `purchase_receipt_item`, `stock_entry_item`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L103-L111) `<module>`; [landed_cost_item.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L136-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-592"></a>

### E-STK-RCPT-DLV-592 · Landed Cost Item · Check fields from is_fixed_asset

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The Landed Cost Item schema assigns the `Check` field type to `is_fixed_asset`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L135) `<module>`

---
