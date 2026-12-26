---
title: "E-STK-RCPT-DLV: rules 593 to 712"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 6 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 6 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-593"></a>

### E-STK-RCPT-DLV-593 · Landed Cost Item · reqd from item_code

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The field definition for Landed Cost Item requires a value for `item_code`, `amount`.

**Conditions**

- The field definition for Landed Cost Item requires a value for `item_code`, `amount`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L26–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L26-L35) `<module>`; [landed_cost_item.json L84–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L84-L94) `<module>`

---

<a id="e-stk-rcpt-dlv-594"></a>

### E-STK-RCPT-DLV-594 · Landed Cost Item · read_only from item_code

`data-model` · trigger `client` · applies to Landed Cost Item · confidence high

The field definition for Landed Cost Item marks these fields as read-only by default, `item_code`, `description`, `receipt_document_type`, `receipt_document`, `qty`, `rate`, `amount`, `purchase_receipt_item`, `is_fixed_asset`, `stock_entry_item`.

**Conditions**

- The field definition for Landed Cost Item marks these fields as read-only by default, `item_code`, `description`, `receipt_document_type`, `receipt_document`, `qty`, `rate`, `amount`, `purchase_receipt_item`, `is_fixed_asset`, `stock_entry_item`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L26–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L26-L65) `<module>`; [landed_cost_item.json L70–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L70-L94) `<module>`; [landed_cost_item.json L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L103-L111) `<module>`; [landed_cost_item.json L127–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-595"></a>

### E-STK-RCPT-DLV-595 · Landed Cost Item · no_copy from receipt_document_type

`data-model` · trigger `validate` · applies to Landed Cost Item · confidence high

The field definition for Landed Cost Item excludes these fields from copying, `receipt_document_type`, `receipt_document`, `purchase_receipt_item`, `stock_entry_item`.

**Conditions**

- The field definition for Landed Cost Item excludes these fields from copying, `receipt_document_type`, `receipt_document`, `purchase_receipt_item`, `stock_entry_item`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L47–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L47-L65) `<module>`; [landed_cost_item.json L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L103-L111) `<module>`; [landed_cost_item.json L136–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L136-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-596"></a>

### E-STK-RCPT-DLV-596 · Landed Cost Item · hidden from purchase_receipt_item

`data-model` · trigger `client` · applies to Landed Cost Item · confidence high

The field definition for Landed Cost Item hides these fields by default, `purchase_receipt_item`, `is_fixed_asset`.

**Conditions**

- The field definition for Landed Cost Item hides these fields by default, `purchase_receipt_item`, `is_fixed_asset`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L103–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L103-L111) `<module>`; [landed_cost_item.json L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-597"></a>

### E-STK-RCPT-DLV-597 · Landed Cost Item · initial default for is_fixed_asset

`defaulting` · trigger `client` · applies to Landed Cost Item · confidence high

When constructing the Landed Cost Item form, use the initial default `0` for `is_fixed_asset`.

**Conditions**

- When constructing the Landed Cost Item form, use the initial default `0` for `is_fixed_asset`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-598"></a>

### E-STK-RCPT-DLV-598 · Landed Cost Item · linked defaults for is_fixed_asset

`defaulting` · trigger `client` · applies to Landed Cost Item · confidence high

When fetching linked values on Landed Cost Item, use these field mappings. Populate `is_fixed_asset` from `item_code.is_fixed_asset`.

**Conditions**

- When fetching linked values on Landed Cost Item, use these field mappings.

**Steps**

1. When fetching linked values on Landed Cost Item, use these field mappings.
2. Populate `is_fixed_asset` from `item_code.is_fixed_asset`.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L127–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L127-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-599"></a>

### E-STK-RCPT-DLV-599 · Landed Cost Item · read_only_depends_on for applicable_charges

`data-model` · trigger `client` · applies to Landed Cost Item · confidence high

On the Landed Cost Item form, make read-only `applicable_charges` when the parent field `distribute_charges_based_on` differs from `Distribute Manually`. Otherwise this condition does not apply.

**Conditions**

- On the Landed Cost Item form, make read-only `applicable_charges` when the parent field `distribute_charges_based_on` differs from `Distribute Manually`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [landed_cost_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.py#L8-L8) `<module>`; [landed_cost_item.json L95–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_item/landed_cost_item.json#L95-L102) `<module>`

---

<a id="e-stk-rcpt-dlv-600"></a>

### E-STK-RCPT-DLV-600 · Landed Cost Purchase Receipt · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Landed Cost Purchase Receipt · confidence high

Landed Cost Purchase Receipt is a child table. It has no independent submission stage. The definition specifies no naming expression. The configured sort is `creation` in ascending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L4-L4) `<module>`; [landed_cost_purchase_receipt.json L67–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L67-L67) `<module>`; [landed_cost_purchase_receipt.json L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L72-L72) `<module>`; [landed_cost_purchase_receipt.json L76–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L76-L77) `<module>`

---

<a id="e-stk-rcpt-dlv-601"></a>

### E-STK-RCPT-DLV-601 · Landed Cost Purchase Receipt · choices for receipt_document_type

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt form lists these choices for `receipt_document_type` in order, a blank choice, `Purchase Invoice`, `Purchase Receipt`, `Stock Entry`, `Subcontracting Receipt`.

**Conditions**

- The Landed Cost Purchase Receipt form lists these choices for `receipt_document_type` in order, a blank choice, `Purchase Invoice`, `Purchase Receipt`, `Stock Entry`, `Subcontracting Receipt`.

**Edge cases**

- The Landed Cost Purchase Receipt form lists these choices for `receipt_document_type` in order, a blank choice, `Purchase Invoice`, `Purchase Receipt`, `Stock Entry`, `Subcontracting Receipt`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L17-L24) `<module>`

---

<a id="e-stk-rcpt-dlv-602"></a>

### E-STK-RCPT-DLV-602 · Landed Cost Purchase Receipt · Dynamic Link fields from receipt_document

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt schema assigns the `Dynamic Link` field type to `receipt_document`. For `receipt_document`, the field holding the target type is `receipt_document_type`.

**Conditions**

- For `receipt_document`, the field holding the target type is `receipt_document_type`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L25–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L25-L36) `<module>`

---

<a id="e-stk-rcpt-dlv-603"></a>

### E-STK-RCPT-DLV-603 · Landed Cost Purchase Receipt · Link fields from supplier

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt schema assigns the `Link` field type to `supplier`. For `supplier`, the linked document type is `Supplier`.

**Conditions**

- For `supplier`, the linked document type is `Supplier`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L37-L44) `<module>`

---

<a id="e-stk-rcpt-dlv-604"></a>

### E-STK-RCPT-DLV-604 · Landed Cost Purchase Receipt · Date fields from posting_date

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt schema assigns the `Date` field type to `posting_date`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L50–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L50-L55) `<module>`

---

<a id="e-stk-rcpt-dlv-605"></a>

### E-STK-RCPT-DLV-605 · Landed Cost Purchase Receipt · Currency fields from grand_total

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The Landed Cost Purchase Receipt schema assigns the `Currency` field type to `grand_total`. For `grand_total`, the currency reference is `Company:company:default_currency`.

**Conditions**

- For `grand_total`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L56–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L56-L63) `<module>`

---

<a id="e-stk-rcpt-dlv-606"></a>

### E-STK-RCPT-DLV-606 · Landed Cost Purchase Receipt · reqd from receipt_document_type

`data-model` · trigger `validate` · applies to Landed Cost Purchase Receipt · confidence high

The field definition for Landed Cost Purchase Receipt requires a value for `receipt_document_type`, `receipt_document`.

**Conditions**

- The field definition for Landed Cost Purchase Receipt requires a value for `receipt_document_type`, `receipt_document`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L17–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L17-L36) `<module>`

---

<a id="e-stk-rcpt-dlv-607"></a>

### E-STK-RCPT-DLV-607 · Landed Cost Purchase Receipt · read_only from supplier

`data-model` · trigger `client` · applies to Landed Cost Purchase Receipt · confidence high

The field definition for Landed Cost Purchase Receipt marks these fields as read-only by default, `supplier`, `posting_date`, `grand_total`.

**Conditions**

- The field definition for Landed Cost Purchase Receipt marks these fields as read-only by default, `supplier`, `posting_date`, `grand_total`.

**Evidence** [landed_cost_purchase_receipt.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.py#L8-L8) `<module>`; [landed_cost_purchase_receipt.json L37–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L37-L44) `<module>`; [landed_cost_purchase_receipt.json L50–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_purchase_receipt/landed_cost_purchase_receipt.json#L50-L63) `<module>`

---

<a id="e-stk-rcpt-dlv-608"></a>

### E-STK-RCPT-DLV-608 · Landed Cost Taxes and Charges · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Landed Cost Taxes and Charges · confidence high

Landed Cost Taxes and Charges is a child table. It has no independent submission stage. The definition specifies no naming expression. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L5-L5) `<module>`; [landed_cost_taxes_and_charges.json L170–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L170-L170) `<module>`; [landed_cost_taxes_and_charges.json L175–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L175-L175) `<module>`; [landed_cost_taxes_and_charges.json L179–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L179-L180) `<module>`

---

<a id="e-stk-rcpt-dlv-609"></a>

### E-STK-RCPT-DLV-609 · Landed Cost Taxes and Charges · Small Text fields from description

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Small Text` field type to `description`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L30-L36) `<module>`

---

<a id="e-stk-rcpt-dlv-610"></a>

### E-STK-RCPT-DLV-610 · Landed Cost Taxes and Charges · Currency fields from amount

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Currency` field type to `amount`, `base_amount`. For `amount`, the currency reference is `account_currency`. For `base_amount`, the currency reference is `Company:company:default_currency`.

**Conditions**

- For `amount`, the currency reference is `account_currency`.
- For `base_amount`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L42-L50) `<module>`; [landed_cost_taxes_and_charges.json L73–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L73-L79) `<module>`

---

<a id="e-stk-rcpt-dlv-611"></a>

### E-STK-RCPT-DLV-611 · Landed Cost Taxes and Charges · Link fields from expense_account

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Link` field type to `expense_account`, `account_currency`, `work_order`, `cost_center`, `project`. For `expense_account`, the linked document type is `Account`. For `account_currency`, the linked document type is `Currency`. For `work_order`, the linked document type is `Work Order`. For `cost_center`, the linked document type is `Cost Center`. For `project`, the linked document type is `Project`.

**Conditions**

- For `expense_account`, the linked document type is `Account`.
- For `account_currency`, the linked document type is `Currency`.
- For `work_order`, the linked document type is `Work Order`.
- For `cost_center`, the linked document type is `Cost Center`.
- For `project`, the linked document type is `Project`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L51–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L51-L66) `<module>`; [landed_cost_taxes_and_charges.json L128–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L128-L136) `<module>`; [landed_cost_taxes_and_charges.json L151–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L151-L156) `<module>`; [landed_cost_taxes_and_charges.json L161–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L161-L166) `<module>`

---

<a id="e-stk-rcpt-dlv-612"></a>

### E-STK-RCPT-DLV-612 · Landed Cost Taxes and Charges · Float fields from exchange_rate

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Float` field type to `exchange_rate`, `qty`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L67-L72) `<module>`; [landed_cost_taxes_and_charges.json L102–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L102-L110) `<module>`

---

<a id="e-stk-rcpt-dlv-613"></a>

### E-STK-RCPT-DLV-613 · Landed Cost Taxes and Charges · Check fields from has_corrective_cost

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Check` field type to `has_corrective_cost`, `has_operating_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L80–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L80-L93) `<module>`

---

<a id="e-stk-rcpt-dlv-614"></a>

### E-STK-RCPT-DLV-614 · Landed Cost Taxes and Charges · Data fields from operation_id

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The Landed Cost Taxes and Charges schema assigns the `Data` field type to `operation_id`, `operating_component`, `item_row`, `subcontracting_order_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L94-L101) `<module>`; [landed_cost_taxes_and_charges.json L111–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L111-L127) `<module>`; [landed_cost_taxes_and_charges.json L137–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L137-L145) `<module>`

---

<a id="e-stk-rcpt-dlv-615"></a>

### E-STK-RCPT-DLV-615 · Landed Cost Taxes and Charges · reqd from description

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges requires a value for `description`, `amount`.

**Conditions**

- The field definition for Landed Cost Taxes and Charges requires a value for `description`, `amount`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L30-L36) `<module>`; [landed_cost_taxes_and_charges.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L42-L50) `<module>`

---

<a id="e-stk-rcpt-dlv-616"></a>

### E-STK-RCPT-DLV-616 · Landed Cost Taxes and Charges · non_negative from qty

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges disallows negative input for `qty`.

**Conditions**

- The field definition for Landed Cost Taxes and Charges disallows negative input for `qty`.

**Edge cases**

- The field definition for Landed Cost Taxes and Charges disallows negative input for `qty`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L102–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L102-L110) `<module>`

---

<a id="e-stk-rcpt-dlv-617"></a>

### E-STK-RCPT-DLV-617 · Landed Cost Taxes and Charges · read_only from account_currency

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges marks these fields as read-only by default, `account_currency`, `base_amount`, `has_corrective_cost`, `has_operating_cost`, `operation_id`, `qty`, `operating_component`, `item_row`, `work_order`, `subcontracting_order_cost`.

**Conditions**

- The field definition for Landed Cost Taxes and Charges marks these fields as read-only by default, `account_currency`, `base_amount`, `has_corrective_cost`, `has_operating_cost`, `operation_id`, `qty`, `operating_component`, `item_row`, `work_order`, `subcontracting_order_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L60–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L60-L66) `<module>`; [landed_cost_taxes_and_charges.json L73–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L73-L145) `<module>`

---

<a id="e-stk-rcpt-dlv-618"></a>

### E-STK-RCPT-DLV-618 · Landed Cost Taxes and Charges · no_copy from operation_id

`data-model` · trigger `validate` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges excludes these fields from copying, `operation_id`, `qty`, `operating_component`, `item_row`.

**Conditions**

- The field definition for Landed Cost Taxes and Charges excludes these fields from copying, `operation_id`, `qty`, `operating_component`, `item_row`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L94–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L94-L127) `<module>`

---

<a id="e-stk-rcpt-dlv-619"></a>

### E-STK-RCPT-DLV-619 · Landed Cost Taxes and Charges · hidden from operation_id

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

The field definition for Landed Cost Taxes and Charges hides these fields by default, `operation_id`, `qty`, `operating_component`, `item_row`, `work_order`, `subcontracting_order_cost`.

**Conditions**

- The field definition for Landed Cost Taxes and Charges hides these fields by default, `operation_id`, `qty`, `operating_component`, `item_row`, `work_order`, `subcontracting_order_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L94–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L94-L145) `<module>`

---

<a id="e-stk-rcpt-dlv-620"></a>

### E-STK-RCPT-DLV-620 · Landed Cost Taxes and Charges · declared decimal precision for exchange_rate

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

When constructing the Landed Cost Taxes and Charges form, use the declared decimal precision `9` for `exchange_rate`.

**Conditions**

- When constructing the Landed Cost Taxes and Charges form, use the declared decimal precision `9` for `exchange_rate`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L67-L72) `<module>`

---

<a id="e-stk-rcpt-dlv-621"></a>

### E-STK-RCPT-DLV-621 · Landed Cost Taxes and Charges · initial default for has_corrective_cost

`defaulting` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

When constructing the Landed Cost Taxes and Charges form, use the initial default `0` for `has_corrective_cost`, `has_operating_cost`.

**Conditions**

- When constructing the Landed Cost Taxes and Charges form, use the initial default `0` for `has_corrective_cost`, `has_operating_cost`.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L80–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L80-L93) `<module>`

---

<a id="e-stk-rcpt-dlv-622"></a>

### E-STK-RCPT-DLV-622 · Landed Cost Taxes and Charges · depends_on for expense_account

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

On the Landed Cost Taxes and Charges form, show `expense_account` when the parent company's perpetual inventory switch is enabled. Otherwise this condition does not apply.

**Conditions**

- On the Landed Cost Taxes and Charges form, show `expense_account` when the parent company's perpetual inventory switch is enabled.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L51–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L51-L59) `<module>`

---

<a id="e-stk-rcpt-dlv-623"></a>

### E-STK-RCPT-DLV-623 · Landed Cost Taxes and Charges · read_only_depends_on for amount

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

On the Landed Cost Taxes and Charges form, make read-only `amount` when the field `subcontracting_order_cost` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Landed Cost Taxes and Charges form, make read-only `amount` when the field `subcontracting_order_cost` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L42–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L42-L50) `<module>`

---

<a id="e-stk-rcpt-dlv-624"></a>

### E-STK-RCPT-DLV-624 · Landed Cost Taxes and Charges · mandatory_depends_on for expense_account

`data-model` · trigger `client` · applies to Landed Cost Taxes and Charges · confidence high

On the Landed Cost Taxes and Charges form, require `expense_account` when the parent company's perpetual inventory switch is enabled. Otherwise this condition does not apply.

**Conditions**

- On the Landed Cost Taxes and Charges form, require `expense_account` when the parent company's perpetual inventory switch is enabled.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [landed_cost_taxes_and_charges.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.py#L8-L8) `<module>`; [landed_cost_taxes_and_charges.json L51–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_taxes_and_charges/landed_cost_taxes_and_charges.json#L51-L59) `<module>`

---

<a id="e-stk-rcpt-dlv-625"></a>

### E-STK-RCPT-DLV-625 · Landed Cost Vendor Invoice · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Landed Cost Vendor Invoice · confidence high

Landed Cost Vendor Invoice is a child table. It has no independent submission stage. The definition specifies no naming expression. The schema permits renaming. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [landed_cost_vendor_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.py#L8-L8) `<module>`; [landed_cost_vendor_invoice.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L3-L5) `<module>`; [landed_cost_vendor_invoice.json L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L32-L32) `<module>`; [landed_cost_vendor_invoice.json L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L37-L37) `<module>`; [landed_cost_vendor_invoice.json L41–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L41-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-626"></a>

### E-STK-RCPT-DLV-626 · Landed Cost Vendor Invoice · Link fields from vendor_invoice

`data-model` · trigger `validate` · applies to Landed Cost Vendor Invoice · confidence high

The Landed Cost Vendor Invoice schema assigns the `Link` field type to `vendor_invoice`. For `vendor_invoice`, the linked document type is `Purchase Invoice`.

**Conditions**

- For `vendor_invoice`, the linked document type is `Purchase Invoice`.

**Evidence** [landed_cost_vendor_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.py#L8-L8) `<module>`; [landed_cost_vendor_invoice.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L13-L20) `<module>`

---

<a id="e-stk-rcpt-dlv-627"></a>

### E-STK-RCPT-DLV-627 · Landed Cost Vendor Invoice · Currency fields from amount

`data-model` · trigger `validate` · applies to Landed Cost Vendor Invoice · confidence high

The Landed Cost Vendor Invoice schema assigns the `Currency` field type to `amount`. For `amount`, the currency reference is `Company:company:default_currency`.

**Conditions**

- For `amount`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_vendor_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.py#L8-L8) `<module>`; [landed_cost_vendor_invoice.json L21–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L21-L28) `<module>`

---

<a id="e-stk-rcpt-dlv-628"></a>

### E-STK-RCPT-DLV-628 · Landed Cost Vendor Invoice · read_only from amount

`data-model` · trigger `client` · applies to Landed Cost Vendor Invoice · confidence high

The field definition for Landed Cost Vendor Invoice marks these fields as read-only by default, `amount`.

**Conditions**

- The field definition for Landed Cost Vendor Invoice marks these fields as read-only by default, `amount`.

**Evidence** [landed_cost_vendor_invoice.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.py#L8-L8) `<module>`; [landed_cost_vendor_invoice.json L21–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_vendor_invoice/landed_cost_vendor_invoice.json#L21-L28) `<module>`

---

<a id="e-stk-rcpt-dlv-629"></a>

### E-STK-RCPT-DLV-629 · Landed Cost Voucher · identity and lifecycle

`naming` · trigger `before_insert` · applies to Landed Cost Voucher · confidence high

Landed Cost Voucher is an independent document. It supports submission. Use the selected naming series. The configured sort is `creation` in descending order.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L3-L3) `<module>`; [landed_cost_voucher.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L6-L6) `<module>`; [landed_cost_voucher.json L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L166-L166) `<module>`; [landed_cost_voucher.json L171–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L171-L172) `<module>`; [landed_cost_voucher.json L191–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L191-L192) `<module>`

---

<a id="e-stk-rcpt-dlv-630"></a>

### E-STK-RCPT-DLV-630 · Landed Cost Voucher · role grants for Stock Manager

`permission` · trigger `called-by:has_permission` · applies to Landed Cost Voucher · confidence high

At permission level 0, the Landed Cost Voucher definition grants `amend`, `cancel`, `create`, `delete`, `export`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Stock Manager.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L174–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L174-L188) `<module>`

---

<a id="e-stk-rcpt-dlv-631"></a>

### E-STK-RCPT-DLV-631 · Landed Cost Voucher · choices for naming_series

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher form lists these choices for `naming_series` in order, `MAT-LCV-.YYYY.-`.

**Conditions**

- The Landed Cost Voucher form lists these choices for `naming_series` in order, `MAT-LCV-.YYYY.-`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L33–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L33-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-632"></a>

### E-STK-RCPT-DLV-632 · Landed Cost Voucher · choices for distribute_charges_based_on

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher form lists these choices for `distribute_charges_based_on` in order, `Qty`, `Amount`, `Distribute Manually`.

**Conditions**

- The Landed Cost Voucher form lists these choices for `distribute_charges_based_on` in order, `Qty`, `Amount`, `Distribute Manually`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L106-L112) `<module>`

---

<a id="e-stk-rcpt-dlv-633"></a>

### E-STK-RCPT-DLV-633 · Landed Cost Voucher · Link fields from company

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher schema assigns the `Link` field type to `company`, `amended_from`. For `company`, the linked document type is `Company`. For `amended_from`, the linked document type is `Landed Cost Voucher`.

**Conditions**

- For `company`, the linked document type is `Company`.
- For `amended_from`, the linked document type is `Landed Cost Voucher`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L43–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L43-L52) `<module>`; [landed_cost_voucher.json L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L113-L121) `<module>`

---

<a id="e-stk-rcpt-dlv-634"></a>

### E-STK-RCPT-DLV-634 · Landed Cost Voucher · Table fields from purchase_receipts

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher schema assigns the `Table` field type to `purchase_receipts`, `items`, `taxes`, `vendor_invoices`. For `purchase_receipts`, the child document type is `Landed Cost Purchase Receipt`. For `items`, the child document type is `Landed Cost Item`. For `taxes`, the child document type is `Landed Cost Taxes and Charges`. For `vendor_invoices`, the child document type is `Landed Cost Vendor Invoice`.

**Conditions**

- For `purchase_receipts`, the child document type is `Landed Cost Purchase Receipt`.
- For `items`, the child document type is `Landed Cost Item`.
- For `taxes`, the child document type is `Landed Cost Taxes and Charges`.
- For `vendor_invoices`, the child document type is `Landed Cost Vendor Invoice`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L53–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L53-L59) `<module>`; [landed_cost_voucher.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L70-L77) `<module>`; [landed_cost_voucher.json L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L83-L89) `<module>`; [landed_cost_voucher.json L147–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L147-L152) `<module>`

---

<a id="e-stk-rcpt-dlv-635"></a>

### E-STK-RCPT-DLV-635 · Landed Cost Voucher · Currency fields from total_taxes_and_charges

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher schema assigns the `Currency` field type to `total_taxes_and_charges`, `total_vendor_invoices_cost`. For `total_taxes_and_charges`, `total_vendor_invoices_cost`, the currency reference is `Company:company:default_currency`.

**Conditions**

- For `total_taxes_and_charges`, `total_vendor_invoices_cost`, the currency reference is `Company:company:default_currency`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L94-L101) `<module>`; [landed_cost_voucher.json L153–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L153-L161) `<module>`

---

<a id="e-stk-rcpt-dlv-636"></a>

### E-STK-RCPT-DLV-636 · Landed Cost Voucher · Date fields from posting_date

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The Landed Cost Voucher schema assigns the `Date` field type to `posting_date`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L135-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-637"></a>

### E-STK-RCPT-DLV-637 · Landed Cost Voucher · reqd from naming_series

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher requires a value for `naming_series`, `company`, `purchase_receipts`, `items`, `taxes`, `total_taxes_and_charges`, `distribute_charges_based_on`, `posting_date`.

**Conditions**

- The field definition for Landed Cost Voucher requires a value for `naming_series`, `company`, `purchase_receipts`, `items`, `taxes`, `total_taxes_and_charges`, `distribute_charges_based_on`, `posting_date`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L33–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L33-L59) `<module>`; [landed_cost_voucher.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L70-L77) `<module>`; [landed_cost_voucher.json L83–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L83-L89) `<module>`; [landed_cost_voucher.json L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L94-L101) `<module>`; [landed_cost_voucher.json L106–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L106-L112) `<module>`; [landed_cost_voucher.json L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L135-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-638"></a>

### E-STK-RCPT-DLV-638 · Landed Cost Voucher · read_only from total_taxes_and_charges

`data-model` · trigger `client` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher marks these fields as read-only by default, `total_taxes_and_charges`, `amended_from`, `total_vendor_invoices_cost`.

**Conditions**

- The field definition for Landed Cost Voucher marks these fields as read-only by default, `total_taxes_and_charges`, `amended_from`, `total_vendor_invoices_cost`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L94–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L94-L101) `<module>`; [landed_cost_voucher.json L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L113-L121) `<module>`; [landed_cost_voucher.json L153–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L153-L161) `<module>`

---

<a id="e-stk-rcpt-dlv-639"></a>

### E-STK-RCPT-DLV-639 · Landed Cost Voucher · no_copy from naming_series

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher excludes these fields from copying, `naming_series`, `items`, `amended_from`, `total_vendor_invoices_cost`.

**Conditions**

- The field definition for Landed Cost Voucher excludes these fields from copying, `naming_series`, `items`, `amended_from`, `total_vendor_invoices_cost`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L33–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L33-L42) `<module>`; [landed_cost_voucher.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L70-L77) `<module>`; [landed_cost_voucher.json L113–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L113-L121) `<module>`; [landed_cost_voucher.json L153–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L153-L161) `<module>`

---

<a id="e-stk-rcpt-dlv-640"></a>

### E-STK-RCPT-DLV-640 · Landed Cost Voucher · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher permits initial assignment only for `naming_series`.

**Conditions**

- The field definition for Landed Cost Voucher permits initial assignment only for `naming_series`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L33–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L33-L42) `<module>`

---

<a id="e-stk-rcpt-dlv-641"></a>

### E-STK-RCPT-DLV-641 · Landed Cost Voucher · remember_last_selected_value from company

`data-model` · trigger `client` · applies to Landed Cost Voucher · confidence high

The field definition for Landed Cost Voucher remembers the last selection for `company`.

**Conditions**

- The field definition for Landed Cost Voucher remembers the last selection for `company`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L43–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L43-L52) `<module>`

---

<a id="e-stk-rcpt-dlv-642"></a>

### E-STK-RCPT-DLV-642 · Landed Cost Voucher · initial default for posting_date

`defaulting` · trigger `client` · applies to Landed Cost Voucher · confidence high

When constructing the Landed Cost Voucher form, use the initial default `Today` for `posting_date`.

**Conditions**

- When constructing the Landed Cost Voucher form, use the initial default `Today` for `posting_date`.

**Evidence** [landed_cost_voucher.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L20-L20) `<module>`; [landed_cost_voucher.json L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.json#L135-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-643"></a>

### E-STK-RCPT-DLV-643 · Packed Item · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Packed Item · confidence high

Packed Item is a child table. It has no independent submission stage. The definition specifies no naming expression. Track changes to these records. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L4-L4) `<module>`; [packed_item.json L361–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L361-L361) `<module>`; [packed_item.json L366–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L366-L366) `<module>`; [packed_item.json L370–373](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L370-L373) `<module>`

---

<a id="e-stk-rcpt-dlv-644"></a>

### E-STK-RCPT-DLV-644 · Packed Item · Link fields from parent_item

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Link` field type to `parent_item`, `item_code`, `warehouse`, `target_warehouse`, `batch_no`, `uom`, `serial_and_batch_bundle`. For `parent_item`, `item_code`, the linked document type is `Item`. For `warehouse`, `target_warehouse`, the linked document type is `Warehouse`. For `batch_no`, the linked document type is `Batch`. For `uom`, the linked document type is `UOM`. For `serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`.

**Conditions**

- For `parent_item`, `item_code`, the linked document type is `Item`.
- For `warehouse`, `target_warehouse`, the linked document type is `Warehouse`.
- For `batch_no`, the linked document type is `Batch`.
- For `uom`, the linked document type is `UOM`.
- For `serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L50–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L50-L69) `<module>`; [packed_item.json L96–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L96-L111) `<module>`; [packed_item.json L140–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L140-L145) `<module>`; [packed_item.json L174–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L174-L182) `<module>`; [packed_item.json L302–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L302-L310) `<module>`

---

<a id="e-stk-rcpt-dlv-645"></a>

### E-STK-RCPT-DLV-645 · Packed Item · Data fields from item_name

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Data` field type to `item_name`, `prevdoc_doctype`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L70–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L70-L77) `<module>`; [packed_item.json L193–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L193-L233) `<module>`

---

<a id="e-stk-rcpt-dlv-646"></a>

### E-STK-RCPT-DLV-646 · Packed Item · Text Editor fields from description

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Text Editor` field type to `description`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L82–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L82-L91) `<module>`

---

<a id="e-stk-rcpt-dlv-647"></a>

### E-STK-RCPT-DLV-647 · Packed Item · Float fields from qty

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Float` field type to `qty`, `actual_qty`, `projected_qty`, `actual_batch_qty`, `conversion_factor`, `ordered_qty`, `picked_qty`, `packed_qty`, `received_qty`, `requested_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L116-L124) `<module>`; [packed_item.json L150–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L169) `<module>`; [packed_item.json L234–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L234-L242) `<module>`; [packed_item.json L251–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L251-L256) `<module>`; [packed_item.json L266–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L266-L301) `<module>`; [packed_item.json L339–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L339-L347) `<module>`

---

<a id="e-stk-rcpt-dlv-648"></a>

### E-STK-RCPT-DLV-648 · Packed Item · Text fields from serial_no

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Text` field type to `serial_no`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L130–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L130-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-649"></a>

### E-STK-RCPT-DLV-649 · Packed Item · Check fields from page_break

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Check` field type to `page_break`, `use_serial_batch_fields`, `delivered_by_supplier`, `reserve_stock`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L183–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L183-L192) `<module>`; [packed_item.json L317–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L317-L322) `<module>`; [packed_item.json L332–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L332-L338) `<module>`; [packed_item.json L348–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L348-L357) `<module>`

---

<a id="e-stk-rcpt-dlv-650"></a>

### E-STK-RCPT-DLV-650 · Packed Item · Currency fields from incoming_rate

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The Packed Item schema assigns the `Currency` field type to `incoming_rate`, `rate`. For `rate`, the currency reference is `currency`.

**Conditions**

- For `rate`, the currency reference is `currency`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L243–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L243-L250) `<module>`; [packed_item.json L257–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L257-L265) `<module>`

---

<a id="e-stk-rcpt-dlv-651"></a>

### E-STK-RCPT-DLV-651 · Packed Item · non_negative from packed_qty

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The field definition for Packed Item disallows negative input for `packed_qty`, `received_qty`, `requested_qty`.

**Conditions**

- The field definition for Packed Item disallows negative input for `packed_qty`, `received_qty`, `requested_qty`.

**Edge cases**

- The field definition for Packed Item disallows negative input for `packed_qty`, `received_qty`, `requested_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L281–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L281-L301) `<module>`; [packed_item.json L339–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L339-L347) `<module>`

---

<a id="e-stk-rcpt-dlv-652"></a>

### E-STK-RCPT-DLV-652 · Packed Item · read_only from parent_item

`data-model` · trigger `client` · applies to Packed Item · confidence high

The field definition for Packed Item marks these fields as read-only by default, `parent_item`, `item_code`, `item_name`, `qty`, `actual_qty`, `projected_qty`, `uom`, `page_break`, `prevdoc_doctype`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`, `actual_batch_qty`, `incoming_rate`, `rate`, `ordered_qty`, `picked_qty`, `packed_qty`.

**Conditions**

- The field definition for Packed Item marks these fields as read-only by default, `parent_item`, `item_code`, `item_name`, `qty`, `actual_qty`, `projected_qty`, `uom`, `page_break`, `prevdoc_doctype`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`, `actual_batch_qty`, `incoming_rate`, `rate`, `ordered_qty`, `picked_qty`, `packed_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L50–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L50-L77) `<module>`; [packed_item.json L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L116-L124) `<module>`; [packed_item.json L150–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L169) `<module>`; [packed_item.json L174–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L174-L250) `<module>`; [packed_item.json L257–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L257-L290) `<module>`

---

<a id="e-stk-rcpt-dlv-653"></a>

### E-STK-RCPT-DLV-653 · Packed Item · read_only from received_qty

`data-model` · trigger `client` · applies to Packed Item · confidence high

The field definition for Packed Item marks these fields as read-only by default, `received_qty`, `delivered_by_supplier`, `requested_qty`.

**Conditions**

- The field definition for Packed Item marks these fields as read-only by default, `received_qty`, `delivered_by_supplier`, `requested_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L291–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L291-L301) `<module>`; [packed_item.json L332–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L332-L347) `<module>`

---

<a id="e-stk-rcpt-dlv-654"></a>

### E-STK-RCPT-DLV-654 · Packed Item · no_copy from actual_qty

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The field definition for Packed Item excludes these fields from copying, `actual_qty`, `projected_qty`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`, `actual_batch_qty`, `incoming_rate`, `ordered_qty`, `picked_qty`, `packed_qty`, `received_qty`, `serial_and_batch_bundle`, `reserve_stock`.

**Conditions**

- The field definition for Packed Item excludes these fields from copying, `actual_qty`, `projected_qty`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`, `actual_batch_qty`, `incoming_rate`, `ordered_qty`, `picked_qty`, `packed_qty`, `received_qty`, `serial_and_batch_bundle`, `reserve_stock`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L150–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L169) `<module>`; [packed_item.json L203–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L203-L250) `<module>`; [packed_item.json L266–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L266-L310) `<module>`; [packed_item.json L348–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L348-L357) `<module>`

---

<a id="e-stk-rcpt-dlv-655"></a>

### E-STK-RCPT-DLV-655 · Packed Item · hidden from prevdoc_doctype

`data-model` · trigger `client` · applies to Packed Item · confidence high

The field definition for Packed Item hides these fields by default, `prevdoc_doctype`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`.

**Conditions**

- The field definition for Packed Item hides these fields by default, `prevdoc_doctype`, `parent_detail_docname`, `sales_order_packed_item`, `return_against_packed_item`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L193–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L193-L233) `<module>`

---

<a id="e-stk-rcpt-dlv-656"></a>

### E-STK-RCPT-DLV-656 · Packed Item · allow_on_submit from actual_qty

`data-model` · trigger `validate` · applies to Packed Item · confidence high

The field definition for Packed Item permits changes after submission to `actual_qty`, `projected_qty`, `page_break`, `ordered_qty`.

**Conditions**

- The field definition for Packed Item permits changes after submission to `actual_qty`, `projected_qty`, `page_break`, `ordered_qty`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L150–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L150-L169) `<module>`; [packed_item.json L183–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L183-L192) `<module>`; [packed_item.json L266–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L266-L273) `<module>`

---

<a id="e-stk-rcpt-dlv-657"></a>

### E-STK-RCPT-DLV-657 · Packed Item · declared decimal precision for conversion_factor

`data-model` · trigger `client` · applies to Packed Item · confidence high

When constructing the Packed Item form, use the declared decimal precision `9` for `conversion_factor`.

**Conditions**

- When constructing the Packed Item form, use the declared decimal precision `9` for `conversion_factor`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L251–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L251-L256) `<module>`

---

<a id="e-stk-rcpt-dlv-658"></a>

### E-STK-RCPT-DLV-658 · Packed Item · initial default for page_break

`defaulting` · trigger `client` · applies to Packed Item · confidence high

When constructing the Packed Item form, use the initial default `0` for `page_break`, `packed_qty`, `received_qty`, `use_serial_batch_fields`, `delivered_by_supplier`, `requested_qty`, `reserve_stock`.

**Conditions**

- When constructing the Packed Item form, use the initial default `0` for `page_break`, `packed_qty`, `received_qty`, `use_serial_batch_fields`, `delivered_by_supplier`, `requested_qty`, `reserve_stock`.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L183–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L183-L192) `<module>`; [packed_item.json L281–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L281-L301) `<module>`; [packed_item.json L317–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L317-L322) `<module>`; [packed_item.json L332–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L332-L357) `<module>`

---

<a id="e-stk-rcpt-dlv-659"></a>

### E-STK-RCPT-DLV-659 · Packed Item · depends_on for section_break_9

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `section_break_9` when the parent type is neither Sales Order nor Quotation. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, show `section_break_9` when the parent type is neither Sales Order nor Quotation.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L125–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L125-L129) `<module>`

---

<a id="e-stk-rcpt-dlv-660"></a>

### E-STK-RCPT-DLV-660 · Packed Item · depends_on for serial_no

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `serial_no` when the field `use_serial_batch_fields` strictly equals `1`. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, show `serial_no` when the field `use_serial_batch_fields` strictly equals `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L130–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L130-L135) `<module>`

---

<a id="e-stk-rcpt-dlv-661"></a>

### E-STK-RCPT-DLV-661 · Packed Item · depends_on for actual_batch_qty

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `actual_batch_qty` when the field `batch_no` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, show `actual_batch_qty` when the field `batch_no` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L234–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L234-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-662"></a>

### E-STK-RCPT-DLV-662 · Packed Item · depends_on for packed_qty

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `packed_qty` when the field `packed_qty` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, show `packed_qty` when the field `packed_qty` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L281–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L281-L290) `<module>`

---

<a id="e-stk-rcpt-dlv-663"></a>

### E-STK-RCPT-DLV-663 · Packed Item · depends_on for received_qty

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `received_qty` when the field `received_qty` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, show `received_qty` when the field `received_qty` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L291–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L291-L301) `<module>`

---

<a id="e-stk-rcpt-dlv-664"></a>

### E-STK-RCPT-DLV-664 · Packed Item · depends_on for serial_and_batch_bundle

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `serial_and_batch_bundle`, `pick_serial_and_batch` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, show `serial_and_batch_bundle`, `pick_serial_and_batch` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L302–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L302-L316) `<module>`

---

<a id="e-stk-rcpt-dlv-665"></a>

### E-STK-RCPT-DLV-665 · Packed Item · depends_on for section_break_bgys

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `section_break_bgys` when the field `use_serial_batch_fields` strictly equals `1` and the parent type is neither Sales Order nor Quotation. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, show `section_break_bgys` when the field `use_serial_batch_fields` strictly equals `1` and the parent type is neither Sales Order nor Quotation.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L323–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L323-L327) `<module>`

---

<a id="e-stk-rcpt-dlv-666"></a>

### E-STK-RCPT-DLV-666 · Packed Item · depends_on for reserve_stock

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, show `reserve_stock` when the parent field `reserve_stock` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, show `reserve_stock` when the parent field `reserve_stock` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L348–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L348-L357) `<module>`

---

<a id="e-stk-rcpt-dlv-667"></a>

### E-STK-RCPT-DLV-667 · Packed Item · mandatory_depends_on for warehouse

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, require `warehouse` when the field `reserve_stock` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Packed Item form, require `warehouse` when the field `reserve_stock` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L96–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L96-L104) `<module>`

---

<a id="e-stk-rcpt-dlv-668"></a>

### E-STK-RCPT-DLV-668 · Packing Slip · identity and lifecycle

`naming` · trigger `before_insert` · applies to Packing Slip · confidence high

Packing Slip is an independent document. It supports submission. Generate names with the pattern `MAT-PAC-.YYYY.-.#####`, using a five-digit counter and the year. The schema allows import. The configured sort is `creation` in descending order.

**Conditions**

- Generate names with the pattern `MAT-PAC-.YYYY.-.#####`, using a five-digit counter and the year.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L3-L4) `<module>`; [packing_slip.json L7–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L7-L7) `<module>`; [packing_slip.json L178–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L178-L178) `<module>`; [packing_slip.json L183–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L183-L184) `<module>`; [packing_slip.json L260–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L260-L261) `<module>`

---

<a id="e-stk-rcpt-dlv-669"></a>

### E-STK-RCPT-DLV-669 · Packing Slip · role grants for Stock User, Sales User, Item Manager, Stock Manager, Sales Manager

`permission` · trigger `called-by:has_permission` · applies to Packing Slip · confidence high

At permission level 0, the Packing Slip definition grants `amend`, `cancel`, `create`, `delete`, `email`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Stock User, Sales User, Item Manager, Stock Manager, Sales Manager.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L186–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L186-L257) `<module>`

---

<a id="e-stk-rcpt-dlv-670"></a>

### E-STK-RCPT-DLV-670 · Packing Slip · Link fields from delivery_note

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The Packing Slip schema assigns the `Link` field type to `delivery_note`, `net_weight_uom`, `gross_weight_uom`, `letter_head`, `amended_from`. For `delivery_note`, the linked document type is `Delivery Note`. For `net_weight_uom`, `gross_weight_uom`, the linked document type is `UOM`. For `letter_head`, the linked document type is `Letter Head`. For `amended_from`, the linked document type is `Packing Slip`.

**Conditions**

- For `delivery_note`, the linked document type is `Delivery Note`.
- For `net_weight_uom`, `gross_weight_uom`, the linked document type is `UOM`.
- For `letter_head`, the linked document type is `Letter Head`.
- For `amended_from`, the linked document type is `Packing Slip`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L44–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L44-L53) `<module>`; [packing_slip.json L122–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L122-L129) `<module>`; [packing_slip.json L141–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L141-L147) `<module>`; [packing_slip.json L153–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L153-L160) `<module>`; [packing_slip.json L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L165-L174) `<module>`

---

<a id="e-stk-rcpt-dlv-671"></a>

### E-STK-RCPT-DLV-671 · Packing Slip · choices for naming_series

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The Packing Slip form lists these choices for `naming_series` in order, `MAT-PAC-.YYYY.-`.

**Conditions**

- The Packing Slip form lists these choices for `naming_series` in order, `MAT-PAC-.YYYY.-`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L58-L66) `<module>`

---

<a id="e-stk-rcpt-dlv-672"></a>

### E-STK-RCPT-DLV-672 · Packing Slip · Int fields from from_case_no

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The Packing Slip schema assigns the `Int` field type to `from_case_no`, `to_case_no`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L75-L84) `<module>`; [packing_slip.json L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L89-L97) `<module>`

---

<a id="e-stk-rcpt-dlv-673"></a>

### E-STK-RCPT-DLV-673 · Packing Slip · Table fields from items

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The Packing Slip schema assigns the `Table` field type to `items`. For `items`, the child document type is `Packing Slip Item`.

**Conditions**

- For `items`, the child document type is `Packing Slip Item`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L102–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L102-L108) `<module>`

---

<a id="e-stk-rcpt-dlv-674"></a>

### E-STK-RCPT-DLV-674 · Packing Slip · Float fields from net_weight_pkg

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The Packing Slip schema assigns the `Float` field type to `net_weight_pkg`, `gross_weight_pkg`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L114–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L114-L121) `<module>`; [packing_slip.json L134–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L134-L140) `<module>`

---

<a id="e-stk-rcpt-dlv-675"></a>

### E-STK-RCPT-DLV-675 · Packing Slip · reqd from delivery_note

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip requires a value for `delivery_note`, `naming_series`, `from_case_no`, `items`.

**Conditions**

- The field definition for Packing Slip requires a value for `delivery_note`, `naming_series`, `from_case_no`, `items`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L44–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L44-L53) `<module>`; [packing_slip.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L58-L66) `<module>`; [packing_slip.json L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L75-L84) `<module>`; [packing_slip.json L102–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L102-L108) `<module>`

---

<a id="e-stk-rcpt-dlv-676"></a>

### E-STK-RCPT-DLV-676 · Packing Slip · read_only from net_weight_pkg

`data-model` · trigger `client` · applies to Packing Slip · confidence high

The field definition for Packing Slip marks these fields as read-only by default, `net_weight_pkg`, `net_weight_uom`, `amended_from`.

**Conditions**

- The field definition for Packing Slip marks these fields as read-only by default, `net_weight_pkg`, `net_weight_uom`, `amended_from`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L114–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L114-L129) `<module>`; [packing_slip.json L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L165-L174) `<module>`

---

<a id="e-stk-rcpt-dlv-677"></a>

### E-STK-RCPT-DLV-677 · Packing Slip · no_copy from from_case_no

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip excludes these fields from copying, `from_case_no`, `to_case_no`, `net_weight_pkg`, `net_weight_uom`, `gross_weight_pkg`, `gross_weight_uom`, `amended_from`.

**Conditions**

- The field definition for Packing Slip excludes these fields from copying, `from_case_no`, `to_case_no`, `net_weight_pkg`, `net_weight_uom`, `gross_weight_pkg`, `gross_weight_uom`, `amended_from`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L75-L84) `<module>`; [packing_slip.json L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L89-L97) `<module>`; [packing_slip.json L114–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L114-L129) `<module>`; [packing_slip.json L134–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L134-L147) `<module>`; [packing_slip.json L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L165-L174) `<module>`

---

<a id="e-stk-rcpt-dlv-678"></a>

### E-STK-RCPT-DLV-678 · Packing Slip · allow_on_submit from letter_head

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip permits changes after submission to `letter_head`.

**Conditions**

- The field definition for Packing Slip permits changes after submission to `letter_head`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L153–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L153-L160) `<module>`

---

<a id="e-stk-rcpt-dlv-679"></a>

### E-STK-RCPT-DLV-679 · Packing Slip · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip permits initial assignment only for `naming_series`.

**Conditions**

- The field definition for Packing Slip permits initial assignment only for `naming_series`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L58-L66) `<module>`

---

<a id="e-stk-rcpt-dlv-680"></a>

### E-STK-RCPT-DLV-680 · Packing Slip · ignore_user_permissions from amended_from

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip marks these fields to ignore user permission filtering, `amended_from`.

**Conditions**

- The field definition for Packing Slip marks these fields to ignore user permission filtering, `amended_from`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L165-L174) `<module>`

---

<a id="e-stk-rcpt-dlv-681"></a>

### E-STK-RCPT-DLV-681 · Packing Slip Item · identity and lifecycle

`naming` · trigger `before_insert` · applies to Packing Slip Item · confidence high

Packing Slip Item is a child table. It has no independent submission stage. Generate a random hash for the name. Track changes to these records. The configured sort is `creation` in descending order.

**Conditions**

- Generate a random hash for the name.

**Edge cases**

- It has no independent submission stage.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L3-L5) `<module>`; [packing_slip_item.json L140–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L140-L140) `<module>`; [packing_slip_item.json L145–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L145-L146) `<module>`; [packing_slip_item.json L150–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L150-L153) `<module>`

---

<a id="e-stk-rcpt-dlv-682"></a>

### E-STK-RCPT-DLV-682 · Packing Slip Item · Link fields from item_code

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The Packing Slip Item schema assigns the `Link` field type to `item_code`, `batch_no`, `stock_uom`, `weight_uom`. For `item_code`, the linked document type is `Item`. For `batch_no`, the linked document type is `Batch`. For `stock_uom`, `weight_uom`, the linked document type is `UOM`.

**Conditions**

- For `item_code`, the linked document type is `Item`.
- For `batch_no`, the linked document type is `Batch`.
- For `stock_uom`, `weight_uom`, the linked document type is `UOM`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L27–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L27-L37) `<module>`; [packing_slip_item.json L53–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L53-L58) `<module>`; [packing_slip_item.json L96–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L96-L112) `<module>`

---

<a id="e-stk-rcpt-dlv-683"></a>

### E-STK-RCPT-DLV-683 · Packing Slip Item · Data fields from item_name

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The Packing Slip Item schema assigns the `Data` field type to `item_name`, `dn_detail`, `pi_detail`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L42–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L42-L52) `<module>`; [packing_slip_item.json L121–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L121-L137) `<module>`

---

<a id="e-stk-rcpt-dlv-684"></a>

### E-STK-RCPT-DLV-684 · Packing Slip Item · Text Editor fields from description

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The Packing Slip Item schema assigns the `Text Editor` field type to `description`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L65–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L65-L69) `<module>`

---

<a id="e-stk-rcpt-dlv-685"></a>

### E-STK-RCPT-DLV-685 · Packing Slip Item · Float fields from qty

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The Packing Slip Item schema assigns the `Float` field type to `qty`, `net_weight`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L75–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L75-L91) `<module>`

---

<a id="e-stk-rcpt-dlv-686"></a>

### E-STK-RCPT-DLV-686 · Packing Slip Item · Check fields from page_break

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The Packing Slip Item schema assigns the `Check` field type to `page_break`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L113–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L113-L120) `<module>`

---

<a id="e-stk-rcpt-dlv-687"></a>

### E-STK-RCPT-DLV-687 · Packing Slip Item · reqd from item_code

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item requires a value for `item_code`, `qty`.

**Conditions**

- The field definition for Packing Slip Item requires a value for `item_code`, `qty`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L27–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L27-L37) `<module>`; [packing_slip_item.json L75–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L75-L83) `<module>`

---

<a id="e-stk-rcpt-dlv-688"></a>

### E-STK-RCPT-DLV-688 · Packing Slip Item · read_only from item_name

`data-model` · trigger `client` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item marks these fields as read-only by default, `item_name`, `stock_uom`, `dn_detail`, `pi_detail`.

**Conditions**

- The field definition for Packing Slip Item marks these fields as read-only by default, `item_name`, `stock_uom`, `dn_detail`, `pi_detail`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L42–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L42-L52) `<module>`; [packing_slip_item.json L96–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L96-L104) `<module>`; [packing_slip_item.json L121–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L121-L137) `<module>`

---

<a id="e-stk-rcpt-dlv-689"></a>

### E-STK-RCPT-DLV-689 · Packing Slip Item · no_copy from dn_detail

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item excludes these fields from copying, `dn_detail`, `pi_detail`.

**Conditions**

- The field definition for Packing Slip Item excludes these fields from copying, `dn_detail`, `pi_detail`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L121–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L121-L137) `<module>`

---

<a id="e-stk-rcpt-dlv-690"></a>

### E-STK-RCPT-DLV-690 · Packing Slip Item · hidden from dn_detail

`data-model` · trigger `client` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item hides these fields by default, `dn_detail`, `pi_detail`.

**Conditions**

- The field definition for Packing Slip Item hides these fields by default, `dn_detail`, `pi_detail`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L121–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L121-L137) `<module>`

---

<a id="e-stk-rcpt-dlv-691"></a>

### E-STK-RCPT-DLV-691 · Packing Slip Item · allow_on_submit from page_break

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item permits changes after submission to `page_break`.

**Conditions**

- The field definition for Packing Slip Item permits changes after submission to `page_break`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L113–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L113-L120) `<module>`

---

<a id="e-stk-rcpt-dlv-692"></a>

### E-STK-RCPT-DLV-692 · Packing Slip Item · initial default for page_break

`defaulting` · trigger `client` · applies to Packing Slip Item · confidence high

When constructing the Packing Slip Item form, use the initial default `0` for `page_break`.

**Conditions**

- When constructing the Packing Slip Item form, use the initial default `0` for `page_break`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L113–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L113-L120) `<module>`

---

<a id="e-stk-rcpt-dlv-693"></a>

### E-STK-RCPT-DLV-693 · Packing Slip Item · linked defaults for item_name

`defaulting` · trigger `client` · applies to Packing Slip Item · confidence high

When fetching linked values on Packing Slip Item, fill only empty destinations. Populate `item_name` from `item_code.item_name`.

**Conditions**

- When fetching linked values on Packing Slip Item, fill only empty destinations.

**Steps**

1. When fetching linked values on Packing Slip Item, fill only empty destinations.
2. Populate `item_name` from `item_code.item_name`.

**Edge cases**

- When fetching linked values on Packing Slip Item, fill only empty destinations.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L42–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L42-L52) `<module>`

---

<a id="e-stk-rcpt-dlv-694"></a>

### E-STK-RCPT-DLV-694 · Purchase Receipt · identity and lifecycle

`naming` · trigger `before_insert` · applies to Purchase Receipt · confidence high

Purchase Receipt is an independent document. It supports submission. Use the selected naming series. Track changes to these records. The schema allows import. The configured sort is `creation` in descending order.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L4-L5) `<module>`; [purchase_receipt.json L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L8-L8) `<module>`; [purchase_receipt.json L1317–1317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1317-L1317) `<module>`; [purchase_receipt.json L1323–1324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1323-L1324) `<module>`; [purchase_receipt.json L1396–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1396-L1397) `<module>`; [purchase_receipt.json L1401–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1401-L1401) `<module>`

---

<a id="e-stk-rcpt-dlv-695"></a>

### E-STK-RCPT-DLV-695 · Purchase Receipt · role grants for Stock Manager, Stock User, Purchase User

`permission` · trigger `called-by:has_permission` · applies to Purchase Receipt · confidence high

At permission level 0, the Purchase Receipt definition grants `amend`, `cancel`, `create`, `delete`, `email`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Stock Manager, Stock User, Purchase User.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1326–1392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1326-L1392) `<module>`

---

<a id="e-stk-rcpt-dlv-696"></a>

### E-STK-RCPT-DLV-696 · Purchase Receipt · role grants for Accounts User

`permission` · trigger `called-by:has_permission` · applies to Purchase Receipt · confidence high

At permission level 0, the Purchase Receipt definition grants `read`, `report` to the following roles. The roles are Accounts User.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1326–1392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1326-L1392) `<module>`

---

<a id="e-stk-rcpt-dlv-697"></a>

### E-STK-RCPT-DLV-697 · Purchase Receipt · role grants for Stock Manager

`permission` · trigger `called-by:has_permission` · applies to Purchase Receipt · confidence high

At permission level 1, the Purchase Receipt definition grants `read`, `write` to the following roles. The roles are Stock Manager.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1326–1392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1326-L1392) `<module>`

---

<a id="e-stk-rcpt-dlv-698"></a>

### E-STK-RCPT-DLV-698 · Purchase Receipt · role grants for Delivery Manager, Delivery User, Quality Manager

`permission` · trigger `called-by:has_permission` · applies to Purchase Receipt · confidence high

At permission level 0, the Purchase Receipt definition grants `select` to the following roles. The roles are Delivery Manager, Delivery User, Quality Manager.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1326–1392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1326-L1392) `<module>`

---

<a id="e-stk-rcpt-dlv-699"></a>

### E-STK-RCPT-DLV-699 · Purchase Receipt · choices for naming_series

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt form lists these choices for `naming_series` in order, `MAT-PRE-.YYYY.-`, `MAT-PR-RET-.YYYY.-`.

**Conditions**

- The Purchase Receipt form lists these choices for `naming_series` in order, `MAT-PRE-.YYYY.-`, `MAT-PR-RET-.YYYY.-`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L178–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L178-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-700"></a>

### E-STK-RCPT-DLV-700 · Purchase Receipt · choices for apply_discount_on

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt form lists these choices for `apply_discount_on` in order, a blank choice, `Grand Total`, `Net Total`.

**Conditions**

- The Purchase Receipt form lists these choices for `apply_discount_on` in order, a blank choice, `Grand Total`, `Net Total`.

**Edge cases**

- The Purchase Receipt form lists these choices for `apply_discount_on` in order, a blank choice, `Grand Total`, `Net Total`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L749–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L749-L756) `<module>`

---

<a id="e-stk-rcpt-dlv-701"></a>

### E-STK-RCPT-DLV-701 · Purchase Receipt · choices for status

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt form lists these choices for `status` in order, a blank choice, `Draft`, `Partly Billed`, `To Bill`, `Completed`, `Return`, `Return Issued`, `Cancelled`, `Closed`.

**Conditions**

- The Purchase Receipt form lists these choices for `status` in order, a blank choice, `Draft`, `Partly Billed`, `To Bill`, `Completed`, `Return`, `Return Issued`, `Cancelled`, `Closed`.

**Edge cases**

- The Purchase Receipt form lists these choices for `status` in order, a blank choice, `Draft`, `Partly Billed`, `To Bill`, `Completed`, `Return`, `Return Issued`, `Cancelled`, `Closed`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L904) `<module>`

---

<a id="e-stk-rcpt-dlv-702"></a>

### E-STK-RCPT-DLV-702 · Purchase Receipt · Link fields from supplier

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Link` field type to `supplier`, `company`, `return_against`, `supplier_address`, `contact_person`, `shipping_address`, `currency`, `buying_price_list`, `price_list_currency`, `set_warehouse`, `rejected_warehouse`, `supplier_warehouse`. For `supplier`, the linked document type is `Supplier`. For `company`, the linked document type is `Company`. For `return_against`, the linked document type is `Purchase Receipt`. For `supplier_address`, `shipping_address`, the linked document type is `Address`. For `contact_person`, the linked document type is `Contact`. For `currency`, `price_list_currency`, the linked document type is `Currency`. For `buying_price_list`, the linked document type is `Price List`. For `set_warehouse`, `rejected_warehouse`, `supplier_warehouse`, the linked document type is `Warehouse`.

**Conditions**

- For `supplier`, the linked document type is `Supplier`.
- For `company`, the linked document type is `Company`.
- For `return_against`, the linked document type is `Purchase Receipt`.
- For `supplier_address`, `shipping_address`, the linked document type is `Address`.
- For `contact_person`, the linked document type is `Contact`.
- For `currency`, `price_list_currency`, the linked document type is `Currency`.
- For `buying_price_list`, the linked document type is `Price List`.
- For `set_warehouse`, `rejected_warehouse`, `supplier_warehouse`, the linked document type is `Warehouse`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L190–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L190-L203) `<module>`; [purchase_receipt.json L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L263-L276) `<module>`; [purchase_receipt.json L286–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L286-L296) `<module>`; [purchase_receipt.json L302–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L302-L315) `<module>`; [purchase_receipt.json L347–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L347-L353) `<module>`; [purchase_receipt.json L369–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L369-L379) `<module>`; [purchase_receipt.json L406–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L406-L421) `<module>`; [purchase_receipt.json L444–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L444-L462) `<module>`; [purchase_receipt.json L477–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L477-L490) `<module>`

---

<a id="e-stk-rcpt-dlv-703"></a>

### E-STK-RCPT-DLV-703 · Purchase Receipt · Link fields from tax_category

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Link` field type to `tax_category`, `shipping_rule`, `taxes_and_charges`, `tc_name`, `amended_from`, `project`, `auto_repeat`, `letter_head`, `select_print_heading`, `inter_company_reference`, `billing_address`, `set_from_warehouse`. For `tax_category`, the linked document type is `Tax Category`. For `shipping_rule`, the linked document type is `Shipping Rule`. For `taxes_and_charges`, the linked document type is `Purchase Taxes and Charges Template`. For `tc_name`, the linked document type is `Terms and Conditions`. For `amended_from`, the linked document type is `Purchase Receipt`. For `project`, the linked document type is `Project`. For `auto_repeat`, the linked document type is `Auto Repeat`. For `letter_head`, the linked document type is `Letter Head`. For `select_print_heading`, the linked document type is `Print Heading`. For `inter_company_reference`, the linked document type is `Delivery Note`. For `billing_address`, the linked document type is `Address`. For `set_from_warehouse`, the linked document type is `Warehouse`.

**Conditions**

- For `tax_category`, the linked document type is `Tax Category`.
- For `shipping_rule`, the linked document type is `Shipping Rule`.
- For `taxes_and_charges`, the linked document type is `Purchase Taxes and Charges Template`.
- For `tc_name`, the linked document type is `Terms and Conditions`.
- For `amended_from`, the linked document type is `Purchase Receipt`.
- For `project`, the linked document type is `Project`.
- For `auto_repeat`, the linked document type is `Auto Repeat`.
- For `letter_head`, the linked document type is `Letter Head`.
- For `select_print_heading`, the linked document type is `Print Heading`.
- For `inter_company_reference`, the linked document type is `Delivery Note`.
- For `billing_address`, the linked document type is `Address`.
- For `set_from_warehouse`, the linked document type is `Warehouse`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L619–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L619-L625) `<module>`; [purchase_receipt.json L630–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L630-L635) `<module>`; [purchase_receipt.json L641–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L641-L649) `<module>`; [purchase_receipt.json L872–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L872-L880) `<module>`; [purchase_receipt.json L905–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L905-L919) `<module>`; [purchase_receipt.json L937–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L937-L942) `<module>`; [purchase_receipt.json L957–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L957-L965) `<module>`; [purchase_receipt.json L972–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L972-L991) `<module>`; [purchase_receipt.json L1083–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1083-L1092) `<module>`; [purchase_receipt.json L1099–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1099-L1104) `<module>`; [purchase_receipt.json L1127–1134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1127-L1134) `<module>`

---

<a id="e-stk-rcpt-dlv-704"></a>

### E-STK-RCPT-DLV-704 · Purchase Receipt · Link fields from represents_company

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Link` field type to `represents_company`, `cost_center`, `incoterm`, `subcontracting_receipt`, `dispatch_address`. For `represents_company`, the linked document type is `Company`. For `cost_center`, the linked document type is `Cost Center`. For `incoterm`, the linked document type is `Incoterm`. For `subcontracting_receipt`, the linked document type is `Subcontracting Receipt`. For `dispatch_address`, the linked document type is `Address`.

**Conditions**

- For `represents_company`, the linked document type is `Company`.
- For `cost_center`, the linked document type is `Cost Center`.
- For `incoterm`, the linked document type is `Incoterm`.
- For `subcontracting_receipt`, the linked document type is `Subcontracting Receipt`.
- For `dispatch_address`, the linked document type is `Address`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1135–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1135-L1143) `<module>`; [purchase_receipt.json L1150–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1150-L1155) `<module>`; [purchase_receipt.json L1240–1245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1240-L1245) `<module>`; [purchase_receipt.json L1252–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1252-L1267) `<module>`

---

<a id="e-stk-rcpt-dlv-705"></a>

### E-STK-RCPT-DLV-705 · Purchase Receipt · Data fields from supplier_name

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Data` field type to `supplier_name`, `supplier_delivery_note`, `base_in_words`, `in_words`, `range`, `language`, `transporter_name`, `lr_no`, `scan_barcode`, `named_place`, `last_scanned_warehouse`, `title`. For `scan_barcode`, the field option is `Barcode`.

**Conditions**

- For `scan_barcode`, the field option is `Barcode`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L204–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L204-L219) `<module>`; [purchase_receipt.json L802–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L802-L811) `<module>`; [purchase_receipt.json L856–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L856-L865) `<module>`; [purchase_receipt.json L920–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L920-L928) `<module>`; [purchase_receipt.json L992–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L992-L997) `<module>`; [purchase_receipt.json L1042–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1042-L1048) `<module>`; [purchase_receipt.json L1055–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1055-L1064) `<module>`; [purchase_receipt.json L1093–1098](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1093-L1098) `<module>`; [purchase_receipt.json L1246–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1246-L1251) `<module>`; [purchase_receipt.json L1275–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1275-L1281) `<module>`; [purchase_receipt.json L1305–1312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1305-L1312) `<module>`

---

<a id="e-stk-rcpt-dlv-706"></a>

### E-STK-RCPT-DLV-706 · Purchase Receipt · Date fields from posting_date

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Date` field type to `posting_date`, `lr_date`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L227–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L227-L240) `<module>`; [purchase_receipt.json L1065–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1065-L1074) `<module>`

---

<a id="e-stk-rcpt-dlv-707"></a>

### E-STK-RCPT-DLV-707 · Purchase Receipt · Time fields from posting_time

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Time` field type to `posting_time`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L241–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L241-L253) `<module>`

---

<a id="e-stk-rcpt-dlv-708"></a>

### E-STK-RCPT-DLV-708 · Purchase Receipt · Check fields from set_posting_time

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Check` field type to `set_posting_time`, `is_return`, `use_transaction_date_exchange_rate`, `ignore_pricing_rule`, `is_subcontracted`, `disable_rounded_total`, `group_same_items`, `is_internal_supplier`, `apply_putaway_rule`, `is_old_subcontracting_flow`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L254–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L254-L262) `<module>`; [purchase_receipt.json L277–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L277-L285) `<module>`; [purchase_receipt.json L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L391-L398) `<module>`; [purchase_receipt.json L430–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L430-L437) `<module>`; [purchase_receipt.json L467–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L467-L476) `<module>`; [purchase_receipt.json L866–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L866-L871) `<module>`; [purchase_receipt.json L998–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L998-L1005) `<module>`; [purchase_receipt.json L1075–1082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1075-L1082) `<module>`; [purchase_receipt.json L1111–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1111-L1116) `<module>`; [purchase_receipt.json L1160–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1160-L1167) `<module>`

---

<a id="e-stk-rcpt-dlv-709"></a>

### E-STK-RCPT-DLV-709 · Purchase Receipt · Text Editor fields from address_display

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Text Editor` field type to `address_display`, `shipping_address_display`, `other_charges_calculation`, `terms`, `billing_address_display`, `dispatch_address_display`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L316–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L316-L321) `<module>`; [purchase_receipt.json L354–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L354-L360) `<module>`; [purchase_receipt.json L664–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L664-L672) `<module>`; [purchase_receipt.json L881–887](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L881-L887) `<module>`; [purchase_receipt.json L1105–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1105-L1110) `<module>`; [purchase_receipt.json L1268–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1268-L1274) `<module>`

---

<a id="e-stk-rcpt-dlv-710"></a>

### E-STK-RCPT-DLV-710 · Purchase Receipt · Small Text fields from contact_display

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Small Text` field type to `contact_display`, `contact_mobile`, `contact_email`, `instructions`, `remarks`. For `contact_mobile`, the field option is `Phone`. For `contact_email`, the field option is `Email`.

**Conditions**

- For `contact_mobile`, the field option is `Phone`.
- For `contact_email`, the field option is `Email`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L322–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L322-L342) `<module>`; [purchase_receipt.json L1021–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1021-L1033) `<module>`

---

<a id="e-stk-rcpt-dlv-711"></a>

### E-STK-RCPT-DLV-711 · Purchase Receipt · Float fields from conversion_rate

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Float` field type to `conversion_rate`, `plc_conversion_rate`, `total_qty`, `total_net_weight`, `additional_discount_percentage`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L380-L390) `<module>`; [purchase_receipt.json L422–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L422-L429) `<module>`; [purchase_receipt.json L556–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L556-L561) `<module>`; [purchase_receipt.json L604–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L604-L611) `<module>`; [purchase_receipt.json L769–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L769-L774) `<module>`

---

<a id="e-stk-rcpt-dlv-712"></a>

### E-STK-RCPT-DLV-712 · Purchase Receipt · Table fields from items

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Table` field type to `items`, `pricing_rules`, `supplied_items`, `taxes`, `item_wise_tax_details`. For `items`, the child document type is `Purchase Receipt Item`. For `pricing_rules`, the child document type is `Pricing Rule Detail`. For `supplied_items`, the child document type is `Purchase Receipt Item Supplied`. For `taxes`, the child document type is `Purchase Taxes and Charges`. For `item_wise_tax_details`, the child document type is `Item Wise Tax Detail`.

**Conditions**

- For `items`, the child document type is `Purchase Receipt Item`.
- For `pricing_rules`, the child document type is `Pricing Rule Detail`.
- For `supplied_items`, the child document type is `Purchase Receipt Item Supplied`.
- For `taxes`, the child document type is `Purchase Taxes and Charges`.
- For `item_wise_tax_details`, the child document type is `Item Wise Tax Detail`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L498–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L498-L507) `<module>`; [purchase_receipt.json L514–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L514-L520) `<module>`; [purchase_receipt.json L541–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L541-L550) `<module>`; [purchase_receipt.json L650–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L650-L657) `<module>`; [purchase_receipt.json L1282–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1282-L1289) `<module>`

---
