---
title: "E-STK-RCPT-DLV: rules 787 to 906"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 8 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 8 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-787"></a>

### E-STK-RCPT-DLV-787 · Purchase Receipt Item · depends_on for discount_percentage

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `discount_percentage`, `discount_amount`, `margin_type` when the field `price_list_rate` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L328–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L328-L342) `<module>`; [purchase_receipt_item.json L938–945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L938-L945) `<module>`

---

<a id="e-stk-rcpt-dlv-788"></a>

### E-STK-RCPT-DLV-788 · Purchase Receipt Item · depends_on for quality_inspection

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `quality_inspection` when the field `__islocal` is falsy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L528–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L528-L538) `<module>`

---

<a id="e-stk-rcpt-dlv-789"></a>

### E-STK-RCPT-DLV-789 · Purchase Receipt Item · depends_on for cost_center

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `cost_center` when the parent company's perpetual inventory switch is enabled. Otherwise the condition is not met. The switch is the company's `enable_perpetual_inventory` as cached in the browser; when the company is missing or not cached the condition is false.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L607–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L607-L615) `<module>`; [utils.js L135–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L135-L142) `<module>`

---

<a id="e-stk-rcpt-dlv-790"></a>

### E-STK-RCPT-DLV-790 · Purchase Receipt Item · depends_on for bom

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `bom`, `subcontract_bom_section` when the parent field `is_old_subcontracting_flow` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L642–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L642-L652) `<module>`; [purchase_receipt_item.json L1031–1036](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1031-L1036) `<module>`

---

<a id="e-stk-rcpt-dlv-791"></a>

### E-STK-RCPT-DLV-791 · Purchase Receipt Item · depends_on for include_exploded_items

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `include_exploded_items` when the parent field `is_subcontracted` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L653–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L653-L661) `<module>`

---

<a id="e-stk-rcpt-dlv-792"></a>

### E-STK-RCPT-DLV-792 · Purchase Receipt Item · depends_on for asset_location

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `asset_location`, `asset_category` when the field `is_fixed_asset` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L825–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L825-L842) `<module>`

---

<a id="e-stk-rcpt-dlv-793"></a>

### E-STK-RCPT-DLV-793 · Purchase Receipt Item · depends_on for from_warehouse

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `from_warehouse` when the parent field `is_internal_supplier` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L843–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L843-L851) `<module>`

---

<a id="e-stk-rcpt-dlv-794"></a>

### E-STK-RCPT-DLV-794 · Purchase Receipt Item · depends_on for returned_qty

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `returned_qty` when the field `returned_qty` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L885–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L885-L893) `<module>`

---

<a id="e-stk-rcpt-dlv-795"></a>

### E-STK-RCPT-DLV-795 · Purchase Receipt Item · depends_on for stock_uom_rate

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `stock_uom_rate` when the field `uom` differs from `stock_uom`. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L903–912](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L903-L912) `<module>`

---

<a id="e-stk-rcpt-dlv-796"></a>

### E-STK-RCPT-DLV-796 · Purchase Receipt Item · depends_on for margin_rate_or_amount

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `margin_rate_or_amount` when the field `margin_type` is truthy and the field `price_list_rate` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L946–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L946-L952) `<module>`

---

<a id="e-stk-rcpt-dlv-797"></a>

### E-STK-RCPT-DLV-797 · Purchase Receipt Item · depends_on for rate_with_margin

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `rate_with_margin`, `base_rate_with_margin` when the field `margin_type` is truthy and the field `price_list_rate` is truthy and the field `margin_rate_or_amount` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L953–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L953-L961) `<module>`; [purchase_receipt_item.json L966–973](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L966-L973) `<module>`

---

<a id="e-stk-rcpt-dlv-798"></a>

### E-STK-RCPT-DLV-798 · Purchase Receipt Item · depends_on for has_item_scanned

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `has_item_scanned` when the field `barcode` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1013-L1020) `<module>`

---

<a id="e-stk-rcpt-dlv-799"></a>

### E-STK-RCPT-DLV-799 · Purchase Receipt Item · depends_on for serial_and_batch_bundle

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `serial_and_batch_bundle`, `rejected_serial_and_batch_bundle` when the field `use_serial_batch_fields` strictly equals `0` or the field `docstatus` strictly equals `1`. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1021–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1021-L1030) `<module>`; [purchase_receipt_item.json L1055–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1055-L1063) `<module>`

---

<a id="e-stk-rcpt-dlv-800"></a>

### E-STK-RCPT-DLV-800 · Purchase Receipt Item · depends_on for add_serial_batch_for_rejected_qty

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `add_serial_batch_for_rejected_qty`, `add_serial_batch_bundle` when the field `use_serial_batch_fields` strictly equals `0` and the parent field `docstatus` equals `0`. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1064–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1064-L1069) `<module>`; [purchase_receipt_item.json L1079–1084](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1079-L1084) `<module>`

---

<a id="e-stk-rcpt-dlv-801"></a>

### E-STK-RCPT-DLV-801 · Purchase Receipt Item · depends_on for section_break_3vxt

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `section_break_3vxt` when the field `use_serial_batch_fields` strictly equals `1`. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1070–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1070-L1074) `<module>`

---

<a id="e-stk-rcpt-dlv-802"></a>

### E-STK-RCPT-DLV-802 · Purchase Receipt Item · read_only_depends_on for bom

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, make read-only `bom` when the parent field `is_old_subcontracting_flow` is falsy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L642–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L642-L652) `<module>`

---

<a id="e-stk-rcpt-dlv-803"></a>

### E-STK-RCPT-DLV-803 · Purchase Receipt Item · collapsible_depends_on for discount_and_margin_section

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item definition attaches a collapsible-section expression to `discount_and_margin_section`. The expression is true when the field `margin_type` is truthy or the field `discount_amount` is truthy or the field `distributed_discount_amount` is truthy, and false otherwise. The framework uses it to decide how the section is first shown.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L931–937](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L931-L937) `<module>`

---

<a id="e-stk-rcpt-dlv-804"></a>

### E-STK-RCPT-DLV-804 · Quality Inspection · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection · confidence high

Quality Inspection is a standalone document that can be submitted. Its name comes from the series chosen in `naming_series`. Link searches also look at `item_code`, `report_date`, `reference_name`. Lists are ordered by `creation` ascending.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L287–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L287-L287) `<module>`; [quality_inspection.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L6-L6) `<module>`; [quality_inspection.json L282–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L282-L282) `<module>`; [quality_inspection.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L3-L3) `<module>`; [quality_inspection.json L288–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L288-L288) `<module>`; [quality_inspection.json L347–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L347-L347) `<module>`; [quality_inspection.json L349–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L349-L349) `<module>`; [quality_inspection.json L350–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L350-L350) `<module>`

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

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L44–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L44-L52) `<module>`

---

<a id="e-stk-rcpt-dlv-808"></a>

### E-STK-RCPT-DLV-808 · Quality Inspection · choices for inspection_type

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection form lists these choices for `inspection_type` in order, a blank choice, `Incoming`, `Outgoing`, `In Process`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L68–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L68-L78) `<module>`

---

<a id="e-stk-rcpt-dlv-809"></a>

### E-STK-RCPT-DLV-809 · Quality Inspection · choices for reference_type

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection form lists these choices for `reference_type` in order, a blank choice, `Purchase Receipt`, `Purchase Invoice`, `Subcontracting Receipt`, `Delivery Note`, `Sales Invoice`, `Stock Entry`, `Job Card`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L79-L85) `<module>`

---

<a id="e-stk-rcpt-dlv-810"></a>

### E-STK-RCPT-DLV-810 · Quality Inspection · choices for status

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection form lists these choices for `status` in order, a blank choice, `Accepted`, `Rejected`, `Cancelled`.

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

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L86–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L86-L97) `<module>`

---

<a id="e-stk-rcpt-dlv-813"></a>

### E-STK-RCPT-DLV-813 · Quality Inspection · Link fields from item_code

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The Quality Inspection schema assigns the `Link` field type to `item_code`, `item_serial_no`, `batch_no`, `inspected_by`, `bom_no`, `amended_from`, `quality_inspection_template`, `company`, `letter_head`. For `item_code`, the linked document type is `Item`. For `item_serial_no`, the linked document type is `Serial No`. For `batch_no`, the linked document type is `Batch`. For `inspected_by`, the linked document type is `User`. For `bom_no`, the linked document type is `BOM`. For `amended_from`, the linked document type is `Quality Inspection`. For `quality_inspection_template`, the linked document type is `Quality Inspection Template`. For `company`, the linked document type is `Company`. For `letter_head`, the linked document type is `Letter Head`.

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

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L44–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L44-L63) `<module>`; [quality_inspection.json L68–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L68-L97) `<module>`; [quality_inspection.json L102–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L102-L114) `<module>`; [quality_inspection.json L131–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L131-L139) `<module>`; [quality_inspection.json L167–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L167-L176) `<module>`; [quality_inspection.json L235–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L235-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-821"></a>

### E-STK-RCPT-DLV-821 · Quality Inspection · read_only from item_name

`data-model` · trigger `client` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection marks these fields as read-only by default, `item_name`, `bom_no`, `amended_from`, `child_row_reference`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L146–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L146-L153) `<module>`; [quality_inspection.json L184–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L184-L190) `<module>`; [quality_inspection.json L203–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L203-L214) `<module>`; [quality_inspection.json L249–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L249-L257) `<module>`

---

<a id="e-stk-rcpt-dlv-822"></a>

### E-STK-RCPT-DLV-822 · Quality Inspection · no_copy from naming_series

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection excludes these fields from copying, `naming_series`, `remarks`, `amended_from`, `child_row_reference`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L44–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L44-L52) `<module>`; [quality_inspection.json L195–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L195-L214) `<module>`; [quality_inspection.json L249–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L249-L257) `<module>`

---

<a id="e-stk-rcpt-dlv-823"></a>

### E-STK-RCPT-DLV-823 · Quality Inspection · hidden from child_row_reference

`data-model` · trigger `client` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection hides these fields by default, `child_row_reference`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L249–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L249-L257) `<module>`

---

<a id="e-stk-rcpt-dlv-824"></a>

### E-STK-RCPT-DLV-824 · Quality Inspection · allow_on_submit from letter_head

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection permits changes after submission to `letter_head`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L269–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L269-L277) `<module>`

---

<a id="e-stk-rcpt-dlv-825"></a>

### E-STK-RCPT-DLV-825 · Quality Inspection · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection permits initial assignment only for `naming_series`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L44–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L44-L52) `<module>`

---

<a id="e-stk-rcpt-dlv-826"></a>

### E-STK-RCPT-DLV-826 · Quality Inspection · ignore_user_permissions from amended_from

`data-model` · trigger `validate` · applies to Quality Inspection · confidence high

The field definition for Quality Inspection marks these fields to ignore user permission filtering, `amended_from`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L203–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L203-L214) `<module>`

---

<a id="e-stk-rcpt-dlv-827"></a>

### E-STK-RCPT-DLV-827 · Quality Inspection · initial default for report_date

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

The Quality Inspection definition sets the initial default `Today` for `report_date`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L53–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L53-L63) `<module>`

---

<a id="e-stk-rcpt-dlv-828"></a>

### E-STK-RCPT-DLV-828 · Quality Inspection · initial default for sample_size

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

The Quality Inspection definition sets the initial default `1` for `sample_size`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L131–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L131-L139) `<module>`

---

<a id="e-stk-rcpt-dlv-829"></a>

### E-STK-RCPT-DLV-829 · Quality Inspection · initial default for inspected_by

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

The Quality Inspection definition sets the initial default `user` for `inspected_by`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L167–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L167-L176) `<module>`

---

<a id="e-stk-rcpt-dlv-830"></a>

### E-STK-RCPT-DLV-830 · Quality Inspection · initial default for status

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

The Quality Inspection definition sets the initial default `Accepted` for `status`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L235–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L235-L242) `<module>`

---

<a id="e-stk-rcpt-dlv-831"></a>

### E-STK-RCPT-DLV-831 · Quality Inspection · initial default for manual_inspection

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

The Quality Inspection definition sets the initial default `0` for `manual_inspection`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L243–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L243-L248) `<module>`

---

<a id="e-stk-rcpt-dlv-832"></a>

### E-STK-RCPT-DLV-832 · Quality Inspection · linked defaults for item_name

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When fetching linked values on Quality Inspection, use these field mappings. Populate `item_name` from `item_code.item_name`. Populate `description` from `item_code.description`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L146–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L146-L162) `<module>`

---

<a id="e-stk-rcpt-dlv-833"></a>

### E-STK-RCPT-DLV-833 · Quality Inspection · linked defaults for letter_head

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When fetching linked values on Quality Inspection, fill only empty destinations. Populate `letter_head` from `company.default_letter_head`.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L269–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L269-L277) `<module>`

---

<a id="e-stk-rcpt-dlv-834"></a>

### E-STK-RCPT-DLV-834 · Quality Inspection Parameter · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection Parameter · confidence high

Quality Inspection Parameter is a standalone master record without submission; it is not a tree. Its name is the value of `parameter`. Changes to records are tracked; records may be renamed; quick entry is enabled. Lists are ordered by `creation` descending.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L43-L43) `<module>`; [quality_inspection_parameter.json L7–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L7-L7) `<module>`; [quality_inspection_parameter.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L4-L4) `<module>`; [quality_inspection_parameter.json L99–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L99-L99) `<module>`; [quality_inspection_parameter.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L3-L3) `<module>`; [quality_inspection_parameter.json L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L95-L95) `<module>`; [quality_inspection_parameter.json L96–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L96-L96) `<module>`; [quality_inspection_parameter.json L97–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L97-L97) `<module>`

---

<a id="e-stk-rcpt-dlv-835"></a>

### E-STK-RCPT-DLV-835 · Quality Inspection Parameter · role grants for System Manager, Stock User, Quality Manager, Manufacturing User

`permission` · trigger `called-by:has_permission` · applies to Quality Inspection Parameter · confidence high

At permission level 0, the Quality Inspection Parameter definition grants `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `write` to the following roles. The roles are System Manager, Stock User, Quality Manager, Manufacturing User.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L45–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L45-L94) `<module>`

---

<a id="e-stk-rcpt-dlv-836"></a>

### E-STK-RCPT-DLV-836 · Quality Inspection Parameter · Data fields from parameter

`data-model` · trigger `validate` · applies to Quality Inspection Parameter · confidence high

The Quality Inspection Parameter schema assigns the `Data` field type to `parameter`.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L16-L23) `<module>`

---

<a id="e-stk-rcpt-dlv-837"></a>

### E-STK-RCPT-DLV-837 · Quality Inspection Parameter · Text Editor fields from description

`data-model` · trigger `validate` · applies to Quality Inspection Parameter · confidence high

The Quality Inspection Parameter schema assigns the `Text Editor` field type to `description`.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L24–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L24-L28) `<module>`

---

<a id="e-stk-rcpt-dlv-838"></a>

### E-STK-RCPT-DLV-838 · Quality Inspection Parameter · Link fields from parameter_group

`data-model` · trigger `validate` · applies to Quality Inspection Parameter · confidence high

The Quality Inspection Parameter schema assigns the `Link` field type to `parameter_group`. For `parameter_group`, the linked document type is `Quality Inspection Parameter Group`.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L29-L35) `<module>`

---

<a id="e-stk-rcpt-dlv-839"></a>

### E-STK-RCPT-DLV-839 · Quality Inspection Parameter · reqd from parameter

`data-model` · trigger `validate` · applies to Quality Inspection Parameter · confidence high

The field definition for Quality Inspection Parameter requires a value for `parameter`.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L16-L23) `<module>`

---

<a id="e-stk-rcpt-dlv-840"></a>

### E-STK-RCPT-DLV-840 · Quality Inspection Parameter · unique from parameter

`data-model` · trigger `validate` · applies to Quality Inspection Parameter · confidence high

The field definition for Quality Inspection Parameter requires unique values for `parameter`.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L16-L23) `<module>`

---

<a id="e-stk-rcpt-dlv-841"></a>

### E-STK-RCPT-DLV-841 · Quality Inspection Parameter Group · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection Parameter Group · confidence high

Quality Inspection Parameter Group is a standalone master record without submission; it is not a tree. Its name is the value of `group_name`. Changes to records are tracked; quick entry is enabled. Lists are ordered by `creation` descending.

**Evidence** [quality_inspection_parameter_group.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.py#L9-L9) `<module>`; [quality_inspection_parameter_group.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L28-L28) `<module>`; [quality_inspection_parameter_group.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L6-L6) `<module>`; [quality_inspection_parameter_group.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L3-L3) `<module>`; [quality_inspection_parameter_group.json L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L84-L84) `<module>`; [quality_inspection_parameter_group.json L80–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L80-L80) `<module>`; [quality_inspection_parameter_group.json L81–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L81-L81) `<module>`; [quality_inspection_parameter_group.json L82–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L82-L82) `<module>`

---

<a id="e-stk-rcpt-dlv-842"></a>

### E-STK-RCPT-DLV-842 · Quality Inspection Parameter Group · role grants for System Manager, Stock User, Quality Manager, Manufacturing User

`permission` · trigger `called-by:has_permission` · applies to Quality Inspection Parameter Group · confidence high

At permission level 0, the Quality Inspection Parameter Group definition grants `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `write` to the following roles. The roles are System Manager, Stock User, Quality Manager, Manufacturing User.

**Evidence** [quality_inspection_parameter_group.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.py#L9-L9) `<module>`; [quality_inspection_parameter_group.json L30–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L30-L79) `<module>`

---

<a id="e-stk-rcpt-dlv-843"></a>

### E-STK-RCPT-DLV-843 · Quality Inspection Parameter Group · Data fields from group_name

`data-model` · trigger `validate` · applies to Quality Inspection Parameter Group · confidence high

The Quality Inspection Parameter Group schema assigns the `Data` field type to `group_name`.

**Evidence** [quality_inspection_parameter_group.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.py#L9-L9) `<module>`; [quality_inspection_parameter_group.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L13-L20) `<module>`

---

<a id="e-stk-rcpt-dlv-844"></a>

### E-STK-RCPT-DLV-844 · Quality Inspection Parameter Group · reqd from group_name

`data-model` · trigger `validate` · applies to Quality Inspection Parameter Group · confidence high

The field definition for Quality Inspection Parameter Group requires a value for `group_name`.

**Evidence** [quality_inspection_parameter_group.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.py#L9-L9) `<module>`; [quality_inspection_parameter_group.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L13-L20) `<module>`

---

<a id="e-stk-rcpt-dlv-845"></a>

### E-STK-RCPT-DLV-845 · Quality Inspection Parameter Group · unique from group_name

`data-model` · trigger `validate` · applies to Quality Inspection Parameter Group · confidence high

The field definition for Quality Inspection Parameter Group requires unique values for `group_name`.

**Evidence** [quality_inspection_parameter_group.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.py#L9-L9) `<module>`; [quality_inspection_parameter_group.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L13-L20) `<module>`

---

<a id="e-stk-rcpt-dlv-846"></a>

### E-STK-RCPT-DLV-846 · Quality Inspection Reading · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection Reading · confidence high

Quality Inspection Reading is a child table; its rows live only inside a parent document and it has no submission of its own. Its name is a random hash. Changes to records are tracked. Lists are ordered by `creation` descending.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L230–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L230-L230) `<module>`; [quality_inspection_reading.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L5-L5) `<module>`; [quality_inspection_reading.json L225–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L225-L225) `<module>`; [quality_inspection_reading.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L3-L3) `<module>`; [quality_inspection_reading.json L236–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L236-L236) `<module>`; [quality_inspection_reading.json L233–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L233-L233) `<module>`; [quality_inspection_reading.json L234–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L234-L234) `<module>`

---

<a id="e-stk-rcpt-dlv-847"></a>

### E-STK-RCPT-DLV-847 · Quality Inspection Reading · Link fields from specification

`data-model` · trigger `validate` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading schema assigns the `Link` field type to `specification`, `parameter_group`. For `specification`, the linked document type is `Quality Inspection Parameter`. For `parameter_group`, the linked document type is `Quality Inspection Parameter Group`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L37–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L37-L47) `<module>`; [quality_inspection_reading.json L215–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L215-L222) `<module>`

---

<a id="e-stk-rcpt-dlv-848"></a>

### E-STK-RCPT-DLV-848 · Quality Inspection Reading · Data fields from value

`data-model` · trigger `validate` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading schema assigns the `Data` field type to `value`, `reading_1`, `reading_2`, `reading_3`, `reading_4`, `reading_5`, `reading_6`, `reading_7`, `reading_8`, `reading_9`, `reading_10`, `reading_value`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L48–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L48-L130) `<module>`; [quality_inspection_reading.json L187–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L187-L194) `<module>`

---

<a id="e-stk-rcpt-dlv-849"></a>

### E-STK-RCPT-DLV-849 · Quality Inspection Reading · choices for status

`data-model` · trigger `validate` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading form lists these choices for `status` in order, a blank choice, `Accepted`, `Rejected`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L131–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L131-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-850"></a>

### E-STK-RCPT-DLV-850 · Quality Inspection Reading · Code fields from acceptance_formula

`data-model` · trigger `validate` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading schema assigns the `Code` field type to `acceptance_formula`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L152-L158) `<module>`

---

<a id="e-stk-rcpt-dlv-851"></a>

### E-STK-RCPT-DLV-851 · Quality Inspection Reading · Check fields from formula_based_criteria

`data-model` · trigger `validate` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading schema assigns the `Check` field type to `formula_based_criteria`, `manual_inspection`, `numeric`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L167-L172) `<module>`; [quality_inspection_reading.json L201–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L201-L214) `<module>`

---

<a id="e-stk-rcpt-dlv-852"></a>

### E-STK-RCPT-DLV-852 · Quality Inspection Reading · Float fields from min_value

`data-model` · trigger `validate` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading schema assigns the `Float` field type to `min_value`, `max_value`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L173–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L173-L186) `<module>`

---

<a id="e-stk-rcpt-dlv-853"></a>

### E-STK-RCPT-DLV-853 · Quality Inspection Reading · reqd from specification

`data-model` · trigger `validate` · applies to Quality Inspection Reading · confidence high

The field definition for Quality Inspection Reading requires a value for `specification`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L37–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L37-L47) `<module>`

---

<a id="e-stk-rcpt-dlv-854"></a>

### E-STK-RCPT-DLV-854 · Quality Inspection Reading · read_only from parameter_group

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

The field definition for Quality Inspection Reading marks these fields as read-only by default, `parameter_group`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L215–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L215-L222) `<module>`

---

<a id="e-stk-rcpt-dlv-855"></a>

### E-STK-RCPT-DLV-855 · Quality Inspection Reading · initial default for status

`defaulting` · trigger `client` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading definition sets the initial default `Accepted` for `status`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L131–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L131-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-856"></a>

### E-STK-RCPT-DLV-856 · Quality Inspection Reading · initial default for formula_based_criteria

`defaulting` · trigger `client` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading definition sets the initial default `0` for `formula_based_criteria`, `manual_inspection`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L167-L172) `<module>`; [quality_inspection_reading.json L201–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L201-L207) `<module>`

---

<a id="e-stk-rcpt-dlv-857"></a>

### E-STK-RCPT-DLV-857 · Quality Inspection Reading · initial default for numeric

`defaulting` · trigger `client` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading definition sets the initial default `1` for `numeric`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L208–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L208-L214) `<module>`

---

<a id="e-stk-rcpt-dlv-858"></a>

### E-STK-RCPT-DLV-858 · Quality Inspection Reading · linked defaults for parameter_group

`defaulting` · trigger `client` · applies to Quality Inspection Reading · confidence high

When fetching linked values on Quality Inspection Reading, use these field mappings. Populate `parameter_group` from `specification.parameter_group`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L215–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L215-L222) `<module>`

---

<a id="e-stk-rcpt-dlv-859"></a>

### E-STK-RCPT-DLV-859 · Quality Inspection Reading · depends_on for value

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `value` when the field `formula_based_criteria` is falsy and the field `numeric` is falsy. Otherwise the condition is not met.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L48-L56) `<module>`

---

<a id="e-stk-rcpt-dlv-860"></a>

### E-STK-RCPT-DLV-860 · Quality Inspection Reading · depends_on for section_break_3

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `section_break_3`, `reading_value` when the field `numeric` is falsy. Otherwise the condition is not met.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L142–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L142-L147) `<module>`; [quality_inspection_reading.json L187–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L187-L194) `<module>`

---

<a id="e-stk-rcpt-dlv-861"></a>

### E-STK-RCPT-DLV-861 · Quality Inspection Reading · depends_on for acceptance_formula

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `acceptance_formula` when the field `formula_based_criteria` is truthy. Otherwise the condition is not met.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L152-L158) `<module>`

---

<a id="e-stk-rcpt-dlv-862"></a>

### E-STK-RCPT-DLV-862 · Quality Inspection Reading · depends_on for min_value

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `min_value`, `max_value` when the field `formula_based_criteria` is falsy and the field `numeric` is truthy. Otherwise the condition is not met.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L173–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L173-L186) `<module>`

---

<a id="e-stk-rcpt-dlv-863"></a>

### E-STK-RCPT-DLV-863 · Quality Inspection Reading · depends_on for section_break_14

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `section_break_14` when the field `numeric` is truthy. Otherwise the condition is not met.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L195–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L195-L200) `<module>`

---

<a id="e-stk-rcpt-dlv-864"></a>

### E-STK-RCPT-DLV-864 · Quality Inspection Template · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection Template · confidence high

Quality Inspection Template is a standalone master record without submission; it is not a tree. Its name is the value of `quality_inspection_template_name`. Changes to records are tracked; records may be imported; records may be renamed. The form links back to Quality Inspection records through `quality_inspection_template`. Lists are ordered by `creation` descending.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L43-L43) `<module>`; [quality_inspection_template.json L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L8-L8) `<module>`; [quality_inspection_template.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L5-L5) `<module>`; [quality_inspection_template.json L98–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L98-L98) `<module>`; [quality_inspection_template.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L3-L3) `<module>`; [quality_inspection_template.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L4-L4) `<module>`; [quality_inspection_template.json L33–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L33-L39) `<module>`; [quality_inspection_template.json L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L95-L95) `<module>`; [quality_inspection_template.json L96–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L96-L96) `<module>`

---

<a id="e-stk-rcpt-dlv-865"></a>

### E-STK-RCPT-DLV-865 · Quality Inspection Template · role grants for System Manager, Stock User, Quality Manager, Manufacturing User

`permission` · trigger `called-by:has_permission` · applies to Quality Inspection Template · confidence high

At permission level 0, the Quality Inspection Template definition grants `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `write` to the following roles. The roles are System Manager, Stock User, Quality Manager, Manufacturing User.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L45–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L45-L94) `<module>`

---

<a id="e-stk-rcpt-dlv-866"></a>

### E-STK-RCPT-DLV-866 · Quality Inspection Template · Data fields from quality_inspection_template_name

`data-model` · trigger `validate` · applies to Quality Inspection Template · confidence high

The Quality Inspection Template schema assigns the `Data` field type to `quality_inspection_template_name`.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L16-L23) `<module>`

---

<a id="e-stk-rcpt-dlv-867"></a>

### E-STK-RCPT-DLV-867 · Quality Inspection Template · Table fields from item_quality_inspection_parameter

`data-model` · trigger `validate` · applies to Quality Inspection Template · confidence high

The Quality Inspection Template schema assigns the `Table` field type to `item_quality_inspection_parameter`. For `item_quality_inspection_parameter`, the child document type is `Item Quality Inspection Parameter`.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L24–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L24-L30) `<module>`

---

<a id="e-stk-rcpt-dlv-868"></a>

### E-STK-RCPT-DLV-868 · Quality Inspection Template · reqd from quality_inspection_template_name

`data-model` · trigger `validate` · applies to Quality Inspection Template · confidence high

The field definition for Quality Inspection Template requires a value for `quality_inspection_template_name`, `item_quality_inspection_parameter`.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L16–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L16-L30) `<module>`

---

<a id="e-stk-rcpt-dlv-869"></a>

### E-STK-RCPT-DLV-869 · Quality Inspection Template · unique from quality_inspection_template_name

`data-model` · trigger `validate` · applies to Quality Inspection Template · confidence high

The field definition for Quality Inspection Template requires unique values for `quality_inspection_template_name`.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L16-L23) `<module>`

---

<a id="e-stk-rcpt-dlv-870"></a>

### E-STK-RCPT-DLV-870 · Shipment · identity and lifecycle

`naming` · trigger `before_insert` · applies to Shipment · confidence high

Shipment is a standalone document that can be submitted. Its name follows the pattern `SHIPMENT-.#####`. Changes to records are tracked. Lists are ordered by `creation` descending.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L450–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L450-L450) `<module>`; [shipment.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L6-L6) `<module>`; [shipment.json L445–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L445-L445) `<module>`; [shipment.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L3-L3) `<module>`; [shipment.json L451–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L451-L451) `<module>`; [shipment.json L487–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L487-L487) `<module>`; [shipment.json L484–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L484-L484) `<module>`; [shipment.json L485–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L485-L485) `<module>`

---

<a id="e-stk-rcpt-dlv-871"></a>

### E-STK-RCPT-DLV-871 · Shipment · role grants for Stock Manager, System Manager

`permission` · trigger `called-by:has_permission` · applies to Shipment · confidence high

At permission level 0, the Shipment definition grants `cancel`, `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `submit`, `write` to the following roles. The roles are Stock Manager, System Manager.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L453–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L453-L482) `<module>`

---

<a id="e-stk-rcpt-dlv-872"></a>

### E-STK-RCPT-DLV-872 · Shipment · choices for pickup_from_type

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `pickup_from_type` in order, `Company`, `Customer`, `Supplier`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L74-L80) `<module>`

---

<a id="e-stk-rcpt-dlv-873"></a>

### E-STK-RCPT-DLV-873 · Shipment · choices for delivery_to_type

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `delivery_to_type` in order, `Company`, `Customer`, `Supplier`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L152-L158) `<module>`

---

<a id="e-stk-rcpt-dlv-874"></a>

### E-STK-RCPT-DLV-874 · Shipment · choices for pallets

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `pallets` in order, `No`, `Yes`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L254–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L254-L260) `<module>`

---

<a id="e-stk-rcpt-dlv-875"></a>

### E-STK-RCPT-DLV-875 · Shipment · choices for shipment_type

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `shipment_type` in order, `Goods`, `Documents`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L296-L302) `<module>`

---

<a id="e-stk-rcpt-dlv-876"></a>

### E-STK-RCPT-DLV-876 · Shipment · choices for pickup_type

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `pickup_type` in order, `Pickup`, `Self delivery`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L303–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L303-L309) `<module>`

---

<a id="e-stk-rcpt-dlv-877"></a>

### E-STK-RCPT-DLV-877 · Shipment · choices for status

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `status` in order, `Draft`, `Submitted`, `Booked`, `Cancelled`, `Completed`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L347–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L347-L355) `<module>`

---

<a id="e-stk-rcpt-dlv-878"></a>

### E-STK-RCPT-DLV-878 · Shipment · choices for tracking_status

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `tracking_status` in order, a blank choice, `In Progress`, `Delivered`, `Returned`, `Lost`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L386–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L386-L394) `<module>`

---

<a id="e-stk-rcpt-dlv-879"></a>

### E-STK-RCPT-DLV-879 · Shipment · Link fields from pickup_company

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Link` field type to `pickup_company`, `pickup_customer`, `pickup_supplier`, `pickup_address_name`, `pickup_contact_name`, `delivery_company`, `delivery_customer`, `delivery_supplier`, `delivery_address_name`, `delivery_contact_name`, `parcel_template`, `amended_from`. For `pickup_company`, `delivery_company`, the linked document type is `Company`. For `pickup_customer`, `delivery_customer`, the linked document type is `Customer`. For `pickup_supplier`, `delivery_supplier`, the linked document type is `Supplier`. For `pickup_address_name`, `delivery_address_name`, the linked document type is `Address`. For `pickup_contact_name`, `delivery_contact_name`, the linked document type is `Contact`. For `parcel_template`, the linked document type is `Shipment Parcel Template`. For `amended_from`, the linked document type is `Shipment`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L81–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L81-L101) `<module>`; [shipment.json L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L110-L117) `<module>`; [shipment.json L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L123-L130) `<module>`; [shipment.json L159–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L159-L179) `<module>`; [shipment.json L188–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L188-L195) `<module>`; [shipment.json L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L201-L208) `<module>`; [shipment.json L233–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L233-L238) `<module>`; [shipment.json L403–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L403-L412) `<module>`

---

<a id="e-stk-rcpt-dlv-880"></a>

### E-STK-RCPT-DLV-880 · Shipment · Link fields from incoterm

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Link` field type to `incoterm`, `pickup_contact_person`. For `incoterm`, the linked document type is `Incoterm`. For `pickup_contact_person`, the linked document type is `User`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L417–422](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L417-L422) `<module>`; [shipment.json L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L429-L436) `<module>`

---

<a id="e-stk-rcpt-dlv-881"></a>

### E-STK-RCPT-DLV-881 · Shipment · Data fields from pickup

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Data` field type to `pickup`, `pickup_contact_email`, `delivery_to`, `delivery_contact_email`, `service_provider`, `shipment_id`, `carrier`, `carrier_service`, `awb_number`, `tracking_status_info`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L102–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L102-L109) `<module>`; [shipment.json L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L131-L137) `<module>`; [shipment.json L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L180-L187) `<module>`; [shipment.json L209–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L209-L215) `<module>`; [shipment.json L325–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L325-L338) `<module>`; [shipment.json L365–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L365-L385) `<module>`; [shipment.json L395–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L395-L402) `<module>`

---

<a id="e-stk-rcpt-dlv-882"></a>

### E-STK-RCPT-DLV-882 · Shipment · Text Editor fields from pickup_address

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Text Editor` field type to `pickup_address`, `pickup_contact`, `delivery_address`, `delivery_contact`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L118–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L118-L122) `<module>`; [shipment.json L138–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L138-L142) `<module>`; [shipment.json L196–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L196-L200) `<module>`; [shipment.json L216–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L216-L221) `<module>`

---

<a id="e-stk-rcpt-dlv-883"></a>

### E-STK-RCPT-DLV-883 · Shipment · Table fields from shipment_parcel

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Table` field type to `shipment_parcel`, `shipment_delivery_note`. For `shipment_parcel`, the child document type is `Shipment Parcel`. For `shipment_delivery_note`, the child document type is `Shipment Delivery Note`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L227–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L227-L232) `<module>`; [shipment.json L423–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L423-L428) `<module>`

---

<a id="e-stk-rcpt-dlv-884"></a>

### E-STK-RCPT-DLV-884 · Shipment · Currency fields from value_of_goods

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Currency` field type to `value_of_goods`, `shipment_amount`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L261–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L261-L267) `<module>`; [shipment.json L339–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L339-L346) `<module>`

---

<a id="e-stk-rcpt-dlv-885"></a>

### E-STK-RCPT-DLV-885 · Shipment · Date fields from pickup_date

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Date` field type to `pickup_date`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L268–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L268-L275) `<module>`

---

<a id="e-stk-rcpt-dlv-886"></a>

### E-STK-RCPT-DLV-886 · Shipment · Time fields from pickup_from

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Time` field type to `pickup_from`, `pickup_to`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L276–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L276-L291) `<module>`

---

<a id="e-stk-rcpt-dlv-887"></a>

### E-STK-RCPT-DLV-887 · Shipment · Small Text fields from description_of_content

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Small Text` field type to `description_of_content`, `tracking_url`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L310–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L310-L315) `<module>`; [shipment.json L356–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L356-L364) `<module>`

---

<a id="e-stk-rcpt-dlv-888"></a>

### E-STK-RCPT-DLV-888 · Shipment · Float fields from total_weight

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Float` field type to `total_weight`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L437–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L437-L442) `<module>`

---

<a id="e-stk-rcpt-dlv-889"></a>

### E-STK-RCPT-DLV-889 · Shipment · reqd from pickup_address_name

`data-model` · trigger `validate` · applies to Shipment · confidence high

The field definition for Shipment requires a value for `pickup_address_name`, `delivery_address_name`, `value_of_goods`, `pickup_date`, `pickup_from`, `pickup_to`, `description_of_content`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L110-L117) `<module>`; [shipment.json L188–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L188-L195) `<module>`; [shipment.json L261–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L261-L291) `<module>`; [shipment.json L310–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L310-L315) `<module>`

---

<a id="e-stk-rcpt-dlv-890"></a>

### E-STK-RCPT-DLV-890 · Shipment · read_only from pickup

`data-model` · trigger `client` · applies to Shipment · confidence high

The field definition for Shipment marks these fields as read-only by default, `pickup`, `pickup_address`, `pickup_contact_email`, `pickup_contact`, `delivery_to`, `delivery_address`, `delivery_contact_email`, `delivery_contact`, `status`, `tracking_url`, `tracking_status_info`, `amended_from`, `total_weight`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L102–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L102-L109) `<module>`; [shipment.json L118–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L118-L122) `<module>`; [shipment.json L131–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L131-L142) `<module>`; [shipment.json L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L180-L187) `<module>`; [shipment.json L196–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L196-L200) `<module>`; [shipment.json L209–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L209-L221) `<module>`; [shipment.json L347–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L347-L364) `<module>`; [shipment.json L395–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L395-L412) `<module>`; [shipment.json L437–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L437-L442) `<module>`

---

<a id="e-stk-rcpt-dlv-891"></a>

### E-STK-RCPT-DLV-891 · Shipment · no_copy from service_provider

`data-model` · trigger `validate` · applies to Shipment · confidence high

The field definition for Shipment excludes these fields from copying, `service_provider`, `shipment_id`, `shipment_amount`, `status`, `tracking_url`, `carrier`, `carrier_service`, `awb_number`, `tracking_status`, `tracking_status_info`, `amended_from`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L325–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L325-L412) `<module>`

---

<a id="e-stk-rcpt-dlv-892"></a>

### E-STK-RCPT-DLV-892 · Shipment · hidden from pickup

`data-model` · trigger `client` · applies to Shipment · confidence high

The field definition for Shipment hides these fields by default, `pickup`, `pickup_contact_email`, `delivery_to`, `delivery_contact_email`, `tracking_url`, `amended_from`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L102–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L102-L109) `<module>`; [shipment.json L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L131-L137) `<module>`; [shipment.json L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L180-L187) `<module>`; [shipment.json L209–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L209-L215) `<module>`; [shipment.json L356–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L356-L364) `<module>`; [shipment.json L403–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L403-L412) `<module>`

---

<a id="e-stk-rcpt-dlv-893"></a>

### E-STK-RCPT-DLV-893 · Shipment · allow_on_submit from pickup_date

`data-model` · trigger `validate` · applies to Shipment · confidence high

The field definition for Shipment permits changes after submission to `pickup_date`, `pickup_from`, `pickup_to`, `tracking_status`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L268–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L268-L291) `<module>`; [shipment.json L386–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L386-L394) `<module>`

---

<a id="e-stk-rcpt-dlv-894"></a>

### E-STK-RCPT-DLV-894 · Shipment · declared decimal precision for value_of_goods

`data-model` · trigger `client` · applies to Shipment · confidence high

The Shipment definition sets the declared decimal precision `2` for `value_of_goods`, `shipment_amount`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L261–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L261-L267) `<module>`; [shipment.json L339–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L339-L346) `<module>`

---

<a id="e-stk-rcpt-dlv-895"></a>

### E-STK-RCPT-DLV-895 · Shipment · initial default for pickup_from_type

`defaulting` · trigger `client` · applies to Shipment · confidence high

The Shipment definition sets the initial default `Company` for `pickup_from_type`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L74-L80) `<module>`

---

<a id="e-stk-rcpt-dlv-896"></a>

### E-STK-RCPT-DLV-896 · Shipment · initial default for delivery_to_type

`defaulting` · trigger `client` · applies to Shipment · confidence high

The Shipment definition sets the initial default `Customer` for `delivery_to_type`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L152-L158) `<module>`

---

<a id="e-stk-rcpt-dlv-897"></a>

### E-STK-RCPT-DLV-897 · Shipment · initial default for pallets

`defaulting` · trigger `client` · applies to Shipment · confidence high

The Shipment definition sets the initial default `No` for `pallets`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L254–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L254-L260) `<module>`

---

<a id="e-stk-rcpt-dlv-898"></a>

### E-STK-RCPT-DLV-898 · Shipment · initial default for pickup_from

`defaulting` · trigger `client` · applies to Shipment · confidence high

The Shipment definition sets the initial default `09:00` for `pickup_from`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L276–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L276-L283) `<module>`

---

<a id="e-stk-rcpt-dlv-899"></a>

### E-STK-RCPT-DLV-899 · Shipment · initial default for pickup_to

`defaulting` · trigger `client` · applies to Shipment · confidence high

The Shipment definition sets the initial default `17:00` for `pickup_to`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L284–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L284-L291) `<module>`

---

<a id="e-stk-rcpt-dlv-900"></a>

### E-STK-RCPT-DLV-900 · Shipment · initial default for shipment_type

`defaulting` · trigger `client` · applies to Shipment · confidence high

The Shipment definition sets the initial default `Goods` for `shipment_type`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L296-L302) `<module>`

---

<a id="e-stk-rcpt-dlv-901"></a>

### E-STK-RCPT-DLV-901 · Shipment · initial default for pickup_type

`defaulting` · trigger `client` · applies to Shipment · confidence high

The Shipment definition sets the initial default `Pickup` for `pickup_type`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L303–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L303-L309) `<module>`

---

<a id="e-stk-rcpt-dlv-902"></a>

### E-STK-RCPT-DLV-902 · Shipment · depends_on for pickup_company

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_company` when the field `pickup_from_type` equals `Company`. Otherwise the condition is not met.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L81-L87) `<module>`

---

<a id="e-stk-rcpt-dlv-903"></a>

### E-STK-RCPT-DLV-903 · Shipment · depends_on for pickup_customer

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_customer` when the field `pickup_from_type` equals `Customer`. Otherwise the condition is not met.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L88–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L88-L94) `<module>`

---

<a id="e-stk-rcpt-dlv-904"></a>

### E-STK-RCPT-DLV-904 · Shipment · depends_on for pickup_supplier

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_supplier` when the field `pickup_from_type` equals `Supplier`. Otherwise the condition is not met.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L95-L101) `<module>`

---

<a id="e-stk-rcpt-dlv-905"></a>

### E-STK-RCPT-DLV-905 · Shipment · depends_on for pickup_address_name

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_address_name` when the field `pickup_customer` is truthy or the field `pickup_supplier` is truthy or the field `pickup_from_type` equals `Company`. Otherwise the condition is not met.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L110-L117) `<module>`

---

<a id="e-stk-rcpt-dlv-906"></a>

### E-STK-RCPT-DLV-906 · Shipment · depends_on for pickup_contact_name

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_contact_name` when the field `pickup_customer` is truthy or the field `pickup_supplier` is truthy or the field `pickup_from_type` is strictly unequal to `Company`. Otherwise the condition is not met.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L123-L130) `<module>`

---
