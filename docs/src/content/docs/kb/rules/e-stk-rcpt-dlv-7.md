---
title: "E-STK-RCPT-DLV: rules 667 to 786"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 7 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 7 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-667"></a>

### E-STK-RCPT-DLV-667 · Packed Item · mandatory_depends_on for warehouse

`data-model` · trigger `client` · applies to Packed Item · confidence high

On the Packed Item form, require `warehouse` when the field `reserve_stock` is truthy. Otherwise the condition is not met.

**Evidence** [packed_item.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L25-L25) `<module>`; [packed_item.json L96–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.json#L96-L104) `<module>`

---

<a id="e-stk-rcpt-dlv-668"></a>

### E-STK-RCPT-DLV-668 · Packing Slip · identity and lifecycle

`naming` · trigger `before_insert` · applies to Packing Slip · confidence high

Packing Slip is a standalone document that can be submitted. Its name follows the pattern `MAT-PAC-.YYYY.-.#####`. Records may be imported. Link searches also look at `delivery_note`. Lists are ordered by `creation` descending.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L183–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L183-L183) `<module>`; [packing_slip.json L7–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L7-L7) `<module>`; [packing_slip.json L178–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L178-L178) `<module>`; [packing_slip.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L4-L4) `<module>`; [packing_slip.json L184–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L184-L184) `<module>`; [packing_slip.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L3-L3) `<module>`; [packing_slip.json L258–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L258-L258) `<module>`; [packing_slip.json L260–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L260-L260) `<module>`; [packing_slip.json L261–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L261-L261) `<module>`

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

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L44–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L44-L53) `<module>`; [packing_slip.json L122–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L122-L129) `<module>`; [packing_slip.json L141–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L141-L147) `<module>`; [packing_slip.json L153–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L153-L160) `<module>`; [packing_slip.json L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L165-L174) `<module>`

---

<a id="e-stk-rcpt-dlv-671"></a>

### E-STK-RCPT-DLV-671 · Packing Slip · choices for naming_series

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The Packing Slip form lists these choices for `naming_series` in order, `MAT-PAC-.YYYY.-`.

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

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L44–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L44-L53) `<module>`; [packing_slip.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L58-L66) `<module>`; [packing_slip.json L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L75-L84) `<module>`; [packing_slip.json L102–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L102-L108) `<module>`

---

<a id="e-stk-rcpt-dlv-676"></a>

### E-STK-RCPT-DLV-676 · Packing Slip · read_only from net_weight_pkg

`data-model` · trigger `client` · applies to Packing Slip · confidence high

The field definition for Packing Slip marks these fields as read-only by default, `net_weight_pkg`, `net_weight_uom`, `amended_from`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L114–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L114-L129) `<module>`; [packing_slip.json L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L165-L174) `<module>`

---

<a id="e-stk-rcpt-dlv-677"></a>

### E-STK-RCPT-DLV-677 · Packing Slip · no_copy from from_case_no

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip excludes these fields from copying, `from_case_no`, `to_case_no`, `net_weight_pkg`, `net_weight_uom`, `gross_weight_pkg`, `gross_weight_uom`, `amended_from`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L75-L84) `<module>`; [packing_slip.json L89–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L89-L97) `<module>`; [packing_slip.json L114–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L114-L129) `<module>`; [packing_slip.json L134–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L134-L147) `<module>`; [packing_slip.json L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L165-L174) `<module>`

---

<a id="e-stk-rcpt-dlv-678"></a>

### E-STK-RCPT-DLV-678 · Packing Slip · allow_on_submit from letter_head

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip permits changes after submission to `letter_head`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L153–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L153-L160) `<module>`

---

<a id="e-stk-rcpt-dlv-679"></a>

### E-STK-RCPT-DLV-679 · Packing Slip · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip permits initial assignment only for `naming_series`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L58-L66) `<module>`

---

<a id="e-stk-rcpt-dlv-680"></a>

### E-STK-RCPT-DLV-680 · Packing Slip · ignore_user_permissions from amended_from

`data-model` · trigger `validate` · applies to Packing Slip · confidence high

The field definition for Packing Slip marks these fields to ignore user permission filtering, `amended_from`.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [packing_slip.json L165–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.json#L165-L174) `<module>`

---

<a id="e-stk-rcpt-dlv-681"></a>

### E-STK-RCPT-DLV-681 · Packing Slip Item · identity and lifecycle

`naming` · trigger `before_insert` · applies to Packing Slip Item · confidence high

Packing Slip Item is a child table; its rows live only inside a parent document and it has no submission of its own. Its name is a random hash. Changes to records are tracked. Lists are ordered by `creation` descending.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L145–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L145-L145) `<module>`; [packing_slip_item.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L5-L5) `<module>`; [packing_slip_item.json L140–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L140-L140) `<module>`; [packing_slip_item.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L3-L3) `<module>`; [packing_slip_item.json L146–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L146-L146) `<module>`; [packing_slip_item.json L153–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L153-L153) `<module>`; [packing_slip_item.json L150–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L150-L150) `<module>`; [packing_slip_item.json L151–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L151-L151) `<module>`

---

<a id="e-stk-rcpt-dlv-682"></a>

### E-STK-RCPT-DLV-682 · Packing Slip Item · Link fields from item_code

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The Packing Slip Item schema assigns the `Link` field type to `item_code`, `batch_no`, `stock_uom`, `weight_uom`. For `item_code`, the linked document type is `Item`. For `batch_no`, the linked document type is `Batch`. For `stock_uom`, `weight_uom`, the linked document type is `UOM`.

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

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L27–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L27-L37) `<module>`; [packing_slip_item.json L75–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L75-L83) `<module>`

---

<a id="e-stk-rcpt-dlv-688"></a>

### E-STK-RCPT-DLV-688 · Packing Slip Item · read_only from item_name

`data-model` · trigger `client` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item marks these fields as read-only by default, `item_name`, `stock_uom`, `dn_detail`, `pi_detail`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L42–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L42-L52) `<module>`; [packing_slip_item.json L96–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L96-L104) `<module>`; [packing_slip_item.json L121–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L121-L137) `<module>`

---

<a id="e-stk-rcpt-dlv-689"></a>

### E-STK-RCPT-DLV-689 · Packing Slip Item · no_copy from dn_detail

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item excludes these fields from copying, `dn_detail`, `pi_detail`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L121–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L121-L137) `<module>`

---

<a id="e-stk-rcpt-dlv-690"></a>

### E-STK-RCPT-DLV-690 · Packing Slip Item · hidden from dn_detail

`data-model` · trigger `client` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item hides these fields by default, `dn_detail`, `pi_detail`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L121–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L121-L137) `<module>`

---

<a id="e-stk-rcpt-dlv-691"></a>

### E-STK-RCPT-DLV-691 · Packing Slip Item · allow_on_submit from page_break

`data-model` · trigger `validate` · applies to Packing Slip Item · confidence high

The field definition for Packing Slip Item permits changes after submission to `page_break`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L113–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L113-L120) `<module>`

---

<a id="e-stk-rcpt-dlv-692"></a>

### E-STK-RCPT-DLV-692 · Packing Slip Item · initial default for page_break

`defaulting` · trigger `client` · applies to Packing Slip Item · confidence high

The Packing Slip Item definition sets the initial default `0` for `page_break`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L113–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L113-L120) `<module>`

---

<a id="e-stk-rcpt-dlv-693"></a>

### E-STK-RCPT-DLV-693 · Packing Slip Item · linked defaults for item_name

`defaulting` · trigger `client` · applies to Packing Slip Item · confidence high

When fetching linked values on Packing Slip Item, fill only empty destinations. Populate `item_name` from `item_code.item_name`.

**Evidence** [packing_slip_item.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.py#L10-L10) `<module>`; [packing_slip_item.json L42–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip_item/packing_slip_item.json#L42-L52) `<module>`

---

<a id="e-stk-rcpt-dlv-694"></a>

### E-STK-RCPT-DLV-694 · Purchase Receipt · identity and lifecycle

`naming` · trigger `before_insert` · applies to Purchase Receipt · confidence high

Purchase Receipt is a standalone document that can be submitted. Its name comes from the series chosen in `naming_series`. Changes to records are tracked; records may be imported; automatic repetition is allowed. The record title is `supplier_name`. Link searches also look at `status`, `posting_date`, `supplier`. Its activity is also shown on the timeline of the record in `supplier`. Lists are ordered by `creation` descending.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1323–1323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1323-L1323) `<module>`; [purchase_receipt.json L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L8-L8) `<module>`; [purchase_receipt.json L1317–1317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1317-L1317) `<module>`; [purchase_receipt.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L5-L5) `<module>`; [purchase_receipt.json L1324–1324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1324-L1324) `<module>`; [purchase_receipt.json L1401–1401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1401-L1401) `<module>`; [purchase_receipt.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L4-L4) `<module>`; [purchase_receipt.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L3-L3) `<module>`; [purchase_receipt.json L1400–1400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1400-L1400) `<module>`; [purchase_receipt.json L1394–1394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1394-L1394) `<module>`; [purchase_receipt.json L1399–1399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1399-L1399) `<module>`; [purchase_receipt.json L1396–1396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1396-L1396) `<module>`; [purchase_receipt.json L1397–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1397-L1397) `<module>`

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

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L178–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L178-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-700"></a>

### E-STK-RCPT-DLV-700 · Purchase Receipt · choices for apply_discount_on

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt form lists these choices for `apply_discount_on` in order, a blank choice, `Grand Total`, `Net Total`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L749–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L749-L756) `<module>`

---

<a id="e-stk-rcpt-dlv-701"></a>

### E-STK-RCPT-DLV-701 · Purchase Receipt · choices for status

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt form lists these choices for `status` in order, a blank choice, `Draft`, `Partly Billed`, `To Bill`, `Completed`, `Return`, `Return Issued`, `Cancelled`, `Closed`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L904) `<module>`

---

<a id="e-stk-rcpt-dlv-702"></a>

### E-STK-RCPT-DLV-702 · Purchase Receipt · Link fields from supplier

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Link` field type to `supplier`, `company`, `return_against`, `supplier_address`, `contact_person`, `shipping_address`, `currency`, `buying_price_list`, `price_list_currency`, `set_warehouse`, `rejected_warehouse`, `supplier_warehouse`. For `supplier`, the linked document type is `Supplier`. For `company`, the linked document type is `Company`. For `return_against`, the linked document type is `Purchase Receipt`. For `supplier_address`, `shipping_address`, the linked document type is `Address`. For `contact_person`, the linked document type is `Contact`. For `currency`, `price_list_currency`, the linked document type is `Currency`. For `buying_price_list`, the linked document type is `Price List`. For `set_warehouse`, `rejected_warehouse`, `supplier_warehouse`, the linked document type is `Warehouse`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L190–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L190-L203) `<module>`; [purchase_receipt.json L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L263-L276) `<module>`; [purchase_receipt.json L286–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L286-L296) `<module>`; [purchase_receipt.json L302–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L302-L315) `<module>`; [purchase_receipt.json L347–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L347-L353) `<module>`; [purchase_receipt.json L369–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L369-L379) `<module>`; [purchase_receipt.json L406–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L406-L421) `<module>`; [purchase_receipt.json L444–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L444-L462) `<module>`; [purchase_receipt.json L477–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L477-L490) `<module>`

---

<a id="e-stk-rcpt-dlv-703"></a>

### E-STK-RCPT-DLV-703 · Purchase Receipt · Link fields from tax_category

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Link` field type to `tax_category`, `shipping_rule`, `taxes_and_charges`, `tc_name`, `amended_from`, `project`, `auto_repeat`, `letter_head`, `select_print_heading`, `inter_company_reference`, `billing_address`, `set_from_warehouse`. For `tax_category`, the linked document type is `Tax Category`. For `shipping_rule`, the linked document type is `Shipping Rule`. For `taxes_and_charges`, the linked document type is `Purchase Taxes and Charges Template`. For `tc_name`, the linked document type is `Terms and Conditions`. For `amended_from`, the linked document type is `Purchase Receipt`. For `project`, the linked document type is `Project`. For `auto_repeat`, the linked document type is `Auto Repeat`. For `letter_head`, the linked document type is `Letter Head`. For `select_print_heading`, the linked document type is `Print Heading`. For `inter_company_reference`, the linked document type is `Delivery Note`. For `billing_address`, the linked document type is `Address`. For `set_from_warehouse`, the linked document type is `Warehouse`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L619–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L619-L625) `<module>`; [purchase_receipt.json L630–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L630-L635) `<module>`; [purchase_receipt.json L641–649](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L641-L649) `<module>`; [purchase_receipt.json L872–880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L872-L880) `<module>`; [purchase_receipt.json L905–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L905-L919) `<module>`; [purchase_receipt.json L937–942](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L937-L942) `<module>`; [purchase_receipt.json L957–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L957-L965) `<module>`; [purchase_receipt.json L972–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L972-L991) `<module>`; [purchase_receipt.json L1083–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1083-L1092) `<module>`; [purchase_receipt.json L1099–1104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1099-L1104) `<module>`; [purchase_receipt.json L1127–1134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1127-L1134) `<module>`

---

<a id="e-stk-rcpt-dlv-704"></a>

### E-STK-RCPT-DLV-704 · Purchase Receipt · Link fields from represents_company

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Link` field type to `represents_company`, `cost_center`, `incoterm`, `subcontracting_receipt`, `dispatch_address`. For `represents_company`, the linked document type is `Company`. For `cost_center`, the linked document type is `Cost Center`. For `incoterm`, the linked document type is `Incoterm`. For `subcontracting_receipt`, the linked document type is `Subcontracting Receipt`. For `dispatch_address`, the linked document type is `Address`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1135–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1135-L1143) `<module>`; [purchase_receipt.json L1150–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1150-L1155) `<module>`; [purchase_receipt.json L1240–1245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1240-L1245) `<module>`; [purchase_receipt.json L1252–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1252-L1267) `<module>`

---

<a id="e-stk-rcpt-dlv-705"></a>

### E-STK-RCPT-DLV-705 · Purchase Receipt · Data fields from supplier_name

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Data` field type to `supplier_name`, `supplier_delivery_note`, `base_in_words`, `in_words`, `range`, `language`, `transporter_name`, `lr_no`, `scan_barcode`, `named_place`, `last_scanned_warehouse`, `title`. For `scan_barcode`, the field option is `Barcode`.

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

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L498–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L498-L507) `<module>`; [purchase_receipt.json L514–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L514-L520) `<module>`; [purchase_receipt.json L541–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L541-L550) `<module>`; [purchase_receipt.json L650–657](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L650-L657) `<module>`; [purchase_receipt.json L1282–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1282-L1289) `<module>`

---

<a id="e-stk-rcpt-dlv-713"></a>

### E-STK-RCPT-DLV-713 · Purchase Receipt · Currency fields from base_total

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Currency` field type to `base_total`, `base_net_total`, `total`, `net_total`, `base_taxes_and_charges_added`, `base_taxes_and_charges_deducted`, `base_total_taxes_and_charges`, `taxes_and_charges_added`, `taxes_and_charges_deducted`, `total_taxes_and_charges`, `base_discount_amount`, `discount_amount`. For `base_total`, `base_net_total`, `base_taxes_and_charges_added`, `base_taxes_and_charges_deducted`, `base_total_taxes_and_charges`, `base_discount_amount`, the currency reference is `Company:company:default_currency`. For `total`, `net_total`, `taxes_and_charges_added`, `taxes_and_charges_deducted`, `total_taxes_and_charges`, `discount_amount`, the currency reference is `currency`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L562–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L562-L582) `<module>`; [purchase_receipt.json L587–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L587-L603) `<module>`; [purchase_receipt.json L679–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L679-L708) `<module>`; [purchase_receipt.json L715–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L715-L742) `<module>`; [purchase_receipt.json L757–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L757-L764) `<module>`; [purchase_receipt.json L775–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L775-L781) `<module>`

---

<a id="e-stk-rcpt-dlv-714"></a>

### E-STK-RCPT-DLV-714 · Purchase Receipt · Currency fields from base_grand_total

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The Purchase Receipt schema assigns the `Currency` field type to `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, `grand_total`, `rounding_adjustment`, `rounded_total`. For `base_grand_total`, `base_rounding_adjustment`, `base_rounded_total`, the currency reference is `Company:company:default_currency`. For `grand_total`, `rounding_adjustment`, `rounded_total`, the currency reference is `currency`.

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

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L178–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L178-L203) `<module>`; [purchase_receipt.json L227–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L227-L253) `<module>`; [purchase_receipt.json L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L263-L276) `<module>`; [purchase_receipt.json L369–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L369-L390) `<module>`; [purchase_receipt.json L498–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L498-L507) `<module>`; [purchase_receipt.json L570–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L570-L582) `<module>`; [purchase_receipt.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L904) `<module>`

---

<a id="e-stk-rcpt-dlv-717"></a>

### E-STK-RCPT-DLV-717 · Purchase Receipt · read_only from supplier_name

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt marks these fields as read-only by default, `supplier_name`, `is_return`, `return_against`, `address_display`, `contact_display`, `contact_mobile`, `contact_email`, `shipping_address_display`, `use_transaction_date_exchange_rate`, `price_list_currency`, `is_subcontracted`, `pricing_rules`, `raw_material_details`, `total_qty`, `base_total`, `base_net_total`, `total`, `net_total`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L204-L213) `<module>`; [purchase_receipt.json L277–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L277-L296) `<module>`; [purchase_receipt.json L316–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L316-L342) `<module>`; [purchase_receipt.json L354–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L354-L360) `<module>`; [purchase_receipt.json L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L391-L398) `<module>`; [purchase_receipt.json L413–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L413-L421) `<module>`; [purchase_receipt.json L467–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L467-L476) `<module>`; [purchase_receipt.json L514–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L514-L520) `<module>`; [purchase_receipt.json L530–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L530-L540) `<module>`; [purchase_receipt.json L556–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L556-L582) `<module>`; [purchase_receipt.json L587–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L587-L603) `<module>`

---

<a id="e-stk-rcpt-dlv-718"></a>

### E-STK-RCPT-DLV-718 · Purchase Receipt · read_only from total_net_weight

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt marks these fields as read-only by default, `total_net_weight`, `other_charges_calculation`, `base_taxes_and_charges_added`, `base_taxes_and_charges_deducted`, `base_total_taxes_and_charges`, `taxes_and_charges_added`, `taxes_and_charges_deducted`, `total_taxes_and_charges`, `base_discount_amount`, `base_grand_total`, `base_rounding_adjustment`, `base_in_words`, `base_rounded_total`, `grand_total`, `rounding_adjustment`, `rounded_total`, `in_words`, `status`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L604–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L604-L611) `<module>`; [purchase_receipt.json L664–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L664-L672) `<module>`; [purchase_receipt.json L679–708](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L679-L708) `<module>`; [purchase_receipt.json L715–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L715-L742) `<module>`; [purchase_receipt.json L757–764](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L757-L764) `<module>`; [purchase_receipt.json L782–821](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L782-L821) `<module>`; [purchase_receipt.json L826–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L826-L865) `<module>`; [purchase_receipt.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L904) `<module>`

---

<a id="e-stk-rcpt-dlv-719"></a>

### E-STK-RCPT-DLV-719 · Purchase Receipt · read_only from amended_from

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt marks these fields as read-only by default, `amended_from`, `per_billed`, `auto_repeat`, `language`, `is_internal_supplier`, `inter_company_reference`, `billing_address_display`, `per_returned`, `represents_company`, `is_old_subcontracting_flow`, `subcontracting_receipt`, `dispatch_address_display`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L905–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L905-L919) `<module>`; [purchase_receipt.json L943–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L943-L951) `<module>`; [purchase_receipt.json L957–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L957-L965) `<module>`; [purchase_receipt.json L992–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L992-L997) `<module>`; [purchase_receipt.json L1075–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1075-L1092) `<module>`; [purchase_receipt.json L1105–1110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1105-L1110) `<module>`; [purchase_receipt.json L1117–1126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1117-L1126) `<module>`; [purchase_receipt.json L1135–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1135-L1143) `<module>`; [purchase_receipt.json L1160–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1160-L1167) `<module>`; [purchase_receipt.json L1252–1260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1252-L1260) `<module>`; [purchase_receipt.json L1268–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1268-L1274) `<module>`

---

<a id="e-stk-rcpt-dlv-720"></a>

### E-STK-RCPT-DLV-720 · Purchase Receipt · no_copy from naming_series

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt excludes these fields from copying, `naming_series`, `posting_date`, `posting_time`, `is_return`, `return_against`, `use_transaction_date_exchange_rate`, `rejected_warehouse`, `supplier_warehouse`, `supplied_items`, `other_charges_calculation`, `base_rounding_adjustment`, `rounding_adjustment`, `rounded_total`, `status`, `amended_from`, `per_billed`, `auto_repeat`, `select_print_heading`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L178–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L178-L189) `<module>`; [purchase_receipt.json L227–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L227-L253) `<module>`; [purchase_receipt.json L277–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L277-L296) `<module>`; [purchase_receipt.json L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L391-L398) `<module>`; [purchase_receipt.json L452–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L452-L462) `<module>`; [purchase_receipt.json L477–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L477-L490) `<module>`; [purchase_receipt.json L541–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L541-L550) `<module>`; [purchase_receipt.json L664–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L664-L672) `<module>`; [purchase_receipt.json L792–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L792-L801) `<module>`; [purchase_receipt.json L836–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L836-L855) `<module>`; [purchase_receipt.json L888–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L919) `<module>`; [purchase_receipt.json L943–951](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L943-L951) `<module>`; [purchase_receipt.json L957–965](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L957-L965) `<module>`; [purchase_receipt.json L980–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L980-L991) `<module>`

---

<a id="e-stk-rcpt-dlv-721"></a>

### E-STK-RCPT-DLV-721 · Purchase Receipt · no_copy from lr_no

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt excludes these fields from copying, `lr_no`, `lr_date`, `inter_company_reference`, `per_returned`, `item_wise_tax_details`, `title`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1055–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1055-L1074) `<module>`; [purchase_receipt.json L1083–1092](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1083-L1092) `<module>`; [purchase_receipt.json L1117–1126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1117-L1126) `<module>`; [purchase_receipt.json L1282–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1282-L1289) `<module>`; [purchase_receipt.json L1305–1312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1305-L1312) `<module>`

---

<a id="e-stk-rcpt-dlv-722"></a>

### E-STK-RCPT-DLV-722 · Purchase Receipt · hidden from amended_from

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt hides these fields by default, `amended_from`, `range`, `other_details`, `is_old_subcontracting_flow`, `item_wise_tax_details`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L905–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L905-L928) `<module>`; [purchase_receipt.json L1010–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1010-L1020) `<module>`; [purchase_receipt.json L1160–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1160-L1167) `<module>`; [purchase_receipt.json L1282–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1282-L1289) `<module>`

---

<a id="e-stk-rcpt-dlv-723"></a>

### E-STK-RCPT-DLV-723 · Purchase Receipt · allow_on_submit from letter_head

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt permits changes after submission to `letter_head`, `select_print_heading`, `group_same_items`, `title`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L972–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L972-L991) `<module>`; [purchase_receipt.json L998–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L998-L1005) `<module>`; [purchase_receipt.json L1305–1312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1305-L1312) `<module>`

---

<a id="e-stk-rcpt-dlv-724"></a>

### E-STK-RCPT-DLV-724 · Purchase Receipt · set_only_once from naming_series

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt permits initial assignment only for `naming_series`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L178–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L178-L189) `<module>`

---

<a id="e-stk-rcpt-dlv-725"></a>

### E-STK-RCPT-DLV-725 · Purchase Receipt · ignore_user_permissions from rejected_warehouse

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt marks these fields to ignore user permission filtering, `rejected_warehouse`, `supplier_warehouse`, `amended_from`, `set_from_warehouse`, `represents_company`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L452–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L452-L462) `<module>`; [purchase_receipt.json L477–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L477-L490) `<module>`; [purchase_receipt.json L905–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L905-L919) `<module>`; [purchase_receipt.json L1127–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1127-L1143) `<module>`

---

<a id="e-stk-rcpt-dlv-726"></a>

### E-STK-RCPT-DLV-726 · Purchase Receipt · is_virtual from last_scanned_warehouse

`data-model` · trigger `validate` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt declares these fields virtual, `last_scanned_warehouse`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1275–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1275-L1281) `<module>`

---

<a id="e-stk-rcpt-dlv-727"></a>

### E-STK-RCPT-DLV-727 · Purchase Receipt · remember_last_selected_value from company

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The field definition for Purchase Receipt remembers the last selection for `company`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L263-L276) `<module>`

---

<a id="e-stk-rcpt-dlv-728"></a>

### E-STK-RCPT-DLV-728 · Purchase Receipt · permission level for ignore_pricing_rule

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition sets the permission level `1` for `ignore_pricing_rule`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L430–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L430-L437) `<module>`

---

<a id="e-stk-rcpt-dlv-729"></a>

### E-STK-RCPT-DLV-729 · Purchase Receipt · declared decimal precision for conversion_rate

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition sets the declared decimal precision `9` for `conversion_rate`, `plc_conversion_rate`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L380–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L380-L390) `<module>`; [purchase_receipt.json L422–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L422-L429) `<module>`

---

<a id="e-stk-rcpt-dlv-730"></a>

### E-STK-RCPT-DLV-730 · Purchase Receipt · initial default for posting_date

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition sets the initial default `Today` for `posting_date`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L227–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L227-L240) `<module>`

---

<a id="e-stk-rcpt-dlv-731"></a>

### E-STK-RCPT-DLV-731 · Purchase Receipt · initial default for posting_time

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition sets the initial default `Now` for `posting_time`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L241–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L241-L253) `<module>`

---

<a id="e-stk-rcpt-dlv-732"></a>

### E-STK-RCPT-DLV-732 · Purchase Receipt · initial default for set_posting_time

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition sets the initial default `0` for `set_posting_time`, `is_return`, `use_transaction_date_exchange_rate`, `ignore_pricing_rule`, `is_subcontracted`, `disable_rounded_total`, `group_same_items`, `is_internal_supplier`, `apply_putaway_rule`, `is_old_subcontracting_flow`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L254–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L254-L262) `<module>`; [purchase_receipt.json L277–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L277-L285) `<module>`; [purchase_receipt.json L391–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L391-L398) `<module>`; [purchase_receipt.json L430–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L430-L437) `<module>`; [purchase_receipt.json L467–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L467-L476) `<module>`; [purchase_receipt.json L866–871](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L866-L871) `<module>`; [purchase_receipt.json L998–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L998-L1005) `<module>`; [purchase_receipt.json L1075–1082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1075-L1082) `<module>`; [purchase_receipt.json L1111–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1111-L1116) `<module>`; [purchase_receipt.json L1160–1167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1160-L1167) `<module>`

---

<a id="e-stk-rcpt-dlv-733"></a>

### E-STK-RCPT-DLV-733 · Purchase Receipt · initial default for apply_discount_on

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition sets the initial default `Grand Total` for `apply_discount_on`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L749–756](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L749-L756) `<module>`

---

<a id="e-stk-rcpt-dlv-734"></a>

### E-STK-RCPT-DLV-734 · Purchase Receipt · initial default for status

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition sets the initial default `Draft` for `status`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L888–904](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L888-L904) `<module>`

---

<a id="e-stk-rcpt-dlv-735"></a>

### E-STK-RCPT-DLV-735 · Purchase Receipt · field length for base_in_words

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition sets the field length `240` for `base_in_words`, `in_words`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L802–811](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L802-L811) `<module>`; [purchase_receipt.json L856–865](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L856-L865) `<module>`

---

<a id="e-stk-rcpt-dlv-736"></a>

### E-STK-RCPT-DLV-736 · Purchase Receipt · linked defaults for supplier_name

`defaulting` · trigger `client` · applies to Purchase Receipt · confidence high

When fetching linked values on Purchase Receipt, use these field mappings. Populate `supplier_name` from `supplier.supplier_name`. Populate `is_internal_supplier` from `supplier.is_internal_supplier`. Populate `represents_company` from `supplier.represents_company`.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L204-L213) `<module>`; [purchase_receipt.json L1075–1082](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1075-L1082) `<module>`; [purchase_receipt.json L1135–1143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1135-L1143) `<module>`

---

<a id="e-stk-rcpt-dlv-737"></a>

### E-STK-RCPT-DLV-737 · Purchase Receipt · depends_on for supplier_name

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `supplier_name` when the field `supplier` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L204–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L204-L213) `<module>`

---

<a id="e-stk-rcpt-dlv-738"></a>

### E-STK-RCPT-DLV-738 · Purchase Receipt · depends_on for set_posting_time

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `set_posting_time` when the field `docstatus` equals `0`. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L254–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L254-L262) `<module>`

---

<a id="e-stk-rcpt-dlv-739"></a>

### E-STK-RCPT-DLV-739 · Purchase Receipt · depends_on for return_against

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `return_against` when the field `is_return` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L286–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L286-L296) `<module>`

---

<a id="e-stk-rcpt-dlv-740"></a>

### E-STK-RCPT-DLV-740 · Purchase Receipt · depends_on for price_list_currency

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `price_list_currency`, `plc_conversion_rate` when the field `buying_price_list` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L413–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L413-L429) `<module>`

---

<a id="e-stk-rcpt-dlv-741"></a>

### E-STK-RCPT-DLV-741 · Purchase Receipt · depends_on for supplier_warehouse

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `supplier_warehouse` when the field `is_subcontracted` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L477–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L477-L490) `<module>`

---

<a id="e-stk-rcpt-dlv-742"></a>

### E-STK-RCPT-DLV-742 · Purchase Receipt · depends_on for get_current_stock

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `get_current_stock` when the field `supplied_items` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L521–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L521-L529) `<module>`

---

<a id="e-stk-rcpt-dlv-743"></a>

### E-STK-RCPT-DLV-743 · Purchase Receipt · depends_on for total_net_weight

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `total_net_weight` when the field `total_net_weight` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L604–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L604-L611) `<module>`

---

<a id="e-stk-rcpt-dlv-744"></a>

### E-STK-RCPT-DLV-744 · Purchase Receipt · depends_on for base_rounding_adjustment

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `base_rounding_adjustment`, `rounding_adjustment`, `rounded_total` when the field `disable_rounded_total` is falsy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L792–801](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L792-L801) `<module>`; [purchase_receipt.json L836–855](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L836-L855) `<module>`

---

<a id="e-stk-rcpt-dlv-745"></a>

### E-STK-RCPT-DLV-745 · Purchase Receipt · depends_on for per_returned

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `per_returned` when the field `__islocal` is falsy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1117–1126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1117-L1126) `<module>`

---

<a id="e-stk-rcpt-dlv-746"></a>

### E-STK-RCPT-DLV-746 · Purchase Receipt · depends_on for set_from_warehouse

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `set_from_warehouse` when the field `is_internal_supplier` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1127–1134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1127-L1134) `<module>`

---

<a id="e-stk-rcpt-dlv-747"></a>

### E-STK-RCPT-DLV-747 · Purchase Receipt · depends_on for named_place

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `named_place` when the field `incoterm` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1246–1251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1246-L1251) `<module>`

---

<a id="e-stk-rcpt-dlv-748"></a>

### E-STK-RCPT-DLV-748 · Purchase Receipt · depends_on for subcontracting_receipt

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `subcontracting_receipt` when the field `subcontracting_receipt` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1252–1260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1252-L1260) `<module>`

---

<a id="e-stk-rcpt-dlv-749"></a>

### E-STK-RCPT-DLV-749 · Purchase Receipt · depends_on for last_scanned_warehouse

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, show `last_scanned_warehouse` when the field `last_scanned_warehouse` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1275–1281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1275-L1281) `<module>`

---

<a id="e-stk-rcpt-dlv-750"></a>

### E-STK-RCPT-DLV-750 · Purchase Receipt · read_only_depends_on for currency

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

On the Purchase Receipt form, make read-only `currency` when the field `inter_company_reference` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L369–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L369-L379) `<module>`

---

<a id="e-stk-rcpt-dlv-751"></a>

### E-STK-RCPT-DLV-751 · Purchase Receipt · collapsible_depends_on for currency_and_price_list

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition attaches a collapsible-section expression to `currency_and_price_list`. The expression is true when the field `currency` is truthy and the field `currency` differs from `erpnext.get_currency(doc.company)`, and false otherwise. The framework uses it to decide how the section is first shown. That helper returns the company's `default_currency`, or the system default currency when the company record has none or no company is known.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L361–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L361-L368) `<module>`; [utils.js L8–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L8-L13) `<module>`

---

<a id="e-stk-rcpt-dlv-752"></a>

### E-STK-RCPT-DLV-752 · Purchase Receipt · collapsible_depends_on for raw_material_details

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition attaches a collapsible-section expression to `raw_material_details`. The expression is true when the field `supplied_items` is truthy, and false otherwise. The framework uses it to decide how the section is first shown.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L530–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L530-L540) `<module>`

---

<a id="e-stk-rcpt-dlv-753"></a>

### E-STK-RCPT-DLV-753 · Purchase Receipt · collapsible_depends_on for transporter_info

`data-model` · trigger `client` · applies to Purchase Receipt · confidence high

The Purchase Receipt definition attaches a collapsible-section expression to `transporter_info`. The expression is true when the field `transporter_name` is truthy, and false otherwise. The framework uses it to decide how the section is first shown.

**Open questions**

- How the framework applies a true or false collapsible-section expression is not part of these sources.

**Evidence** [purchase_receipt.py L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L43-L43) `<module>`; [purchase_receipt.json L1034–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1034-L1041) `<module>`

---

<a id="e-stk-rcpt-dlv-754"></a>

### E-STK-RCPT-DLV-754 · Purchase Receipt Item · identity and lifecycle

`naming` · trigger `before_insert` · applies to Purchase Receipt Item · confidence high

Purchase Receipt Item is a child table; its rows live only inside a parent document and it has no submission of its own. Its name is a random hash. Quick entry is enabled. Lists are ordered by `creation` descending.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L1179–1179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1179-L1179) `<module>`; [purchase_receipt_item.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L6-L6) `<module>`; [purchase_receipt_item.json L1174–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1174-L1174) `<module>`; [purchase_receipt_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L4-L4) `<module>`; [purchase_receipt_item.json L1180–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1180-L1180) `<module>`; [purchase_receipt_item.json L1183–1183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1183-L1183) `<module>`; [purchase_receipt_item.json L1185–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1185-L1185) `<module>`; [purchase_receipt_item.json L1186–1186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1186-L1186) `<module>`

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

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L150–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L150-L164) `<module>`; [purchase_receipt_item.json L263–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L263-L287) `<module>`; [purchase_receipt_item.json L492–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L492-L497) `<module>`; [purchase_receipt_item.json L503–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L503-L538) `<module>`; [purchase_receipt_item.json L553–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L553-L565) `<module>`; [purchase_receipt_item.json L593–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L593-L615) `<module>`; [purchase_receipt_item.json L642–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L642-L652) `<module>`

---

<a id="e-stk-rcpt-dlv-757"></a>

### E-STK-RCPT-DLV-757 · Purchase Receipt Item · Link fields from brand

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Link` field type to `brand`, `item_group`, `material_request`, `expense_account`, `manufacturer`, `asset_location`, `asset_category`, `from_warehouse`, `putaway_rule`, `purchase_invoice`, `product_bundle`, `provisional_expense_account`. For `brand`, the linked document type is `Brand`. For `item_group`, the linked document type is `Item Group`. For `material_request`, the linked document type is `Material Request`. For `expense_account`, `provisional_expense_account`, the linked document type is `Account`. For `manufacturer`, the linked document type is `Manufacturer`. For `asset_location`, the linked document type is `Location`. For `asset_category`, the linked document type is `Asset Category`. For `from_warehouse`, the linked document type is `Warehouse`. For `putaway_rule`, the linked document type is `Putaway Rule`. For `purchase_invoice`, the linked document type is `Purchase Invoice`. For `product_bundle`, the linked document type is `Product Bundle`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L681–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L681-L703) `<module>`; [purchase_receipt_item.json L773–779](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L773-L779) `<module>`; [purchase_receipt_item.json L788–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L788-L794) `<module>`; [purchase_receipt_item.json L810–815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L810-L815) `<module>`; [purchase_receipt_item.json L825–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L825-L851) `<module>`; [purchase_receipt_item.json L867–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L867-L875) `<module>`; [purchase_receipt_item.json L974–980](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L974-L980) `<module>`; [purchase_receipt_item.json L991–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L991-L1003) `<module>`

---

<a id="e-stk-rcpt-dlv-758"></a>

### E-STK-RCPT-DLV-758 · Purchase Receipt Item · Link fields from serial_and_batch_bundle

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Link` field type to `serial_and_batch_bundle`, `batch_no`, `rejected_serial_and_batch_bundle`, `wip_composite_asset`, `sales_order`. For `serial_and_batch_bundle`, `rejected_serial_and_batch_bundle`, the linked document type is `Serial and Batch Bundle`. For `batch_no`, the linked document type is `Batch`. For `wip_composite_asset`, the linked document type is `Asset`. For `sales_order`, the linked document type is `Sales Order`.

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

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L321–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L321-L327) `<module>`; [purchase_receipt_item.json L335–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L335-L342) `<module>`; [purchase_receipt_item.json L347–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L347-L354) `<module>`; [purchase_receipt_item.json L359–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L359-L382) `<module>`; [purchase_receipt_item.json L387–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L387-L411) `<module>`; [purchase_receipt_item.json L432–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L432-L448) `<module>`; [purchase_receipt_item.json L453–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L453-L468) `<module>`; [purchase_receipt_item.json L662–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L662-L670) `<module>`

---

<a id="e-stk-rcpt-dlv-765"></a>

### E-STK-RCPT-DLV-765 · Purchase Receipt Item · Currency fields from landed_cost_voucher_amount

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item schema assigns the `Currency` field type to `landed_cost_voucher_amount`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `stock_uom_rate`, `rate_with_margin`, `base_rate_with_margin`, `sales_incoming_rate`, `distributed_discount_amount`, `mapped_additional_discount_amount`, `amount_difference_with_purchase_invoice`. For `landed_cost_voucher_amount`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `base_rate_with_margin`, `sales_incoming_rate`, the currency reference is `Company:company:default_currency`. For `stock_uom_rate`, `rate_with_margin`, `distributed_discount_amount`, `mapped_additional_discount_amount`, the currency reference is `currency`.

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

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L150–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L150-L164) `<module>`; [purchase_receipt_item.json L176–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L176-L184) `<module>`; [purchase_receipt_item.json L219–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L233) `<module>`; [purchase_receipt_item.json L263–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L263-L300) `<module>`; [purchase_receipt_item.json L387–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L387-L399) `<module>`

---

<a id="e-stk-rcpt-dlv-773"></a>

### E-STK-RCPT-DLV-773 · Purchase Receipt Item · read_only from supplier_part_no

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item marks these fields as read-only by default, `supplier_part_no`, `received_qty`, `stock_uom`, `retain_sample`, `base_price_list_rate`, `amount`, `base_rate`, `base_amount`, `pricing_rules`, `is_free_item`, `net_rate`, `net_amount`, `base_net_rate`, `base_net_amount`, `total_weight`, `is_fixed_asset`, `purchase_order`, `schedule_date`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L165-L171) `<module>`; [purchase_receipt_item.json L219–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L233) `<module>`; [purchase_receipt_item.json L274–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L274-L287) `<module>`; [purchase_receipt_item.json L301–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L301-L308) `<module>`; [purchase_receipt_item.json L347–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L347-L354) `<module>`; [purchase_receipt_item.json L373–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L373-L382) `<module>`; [purchase_receipt_item.json L387–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L387-L427) `<module>`; [purchase_receipt_item.json L432–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L432-L448) `<module>`; [purchase_receipt_item.json L453–468](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L453-L468) `<module>`; [purchase_receipt_item.json L481–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L481-L487) `<module>`; [purchase_receipt_item.json L543–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L574) `<module>`

---

<a id="e-stk-rcpt-dlv-774"></a>

### E-STK-RCPT-DLV-774 · Purchase Receipt Item · read_only from stock_qty

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item marks these fields as read-only by default, `stock_qty`, `purchase_order_item`, `bom`, `include_exploded_items`, `billed_amt`, `landed_cost_voucher_amount`, `brand`, `item_group`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `item_tax_rate`, `material_request`, `material_request_item`, `asset_category`, `purchase_receipt_item`, `putaway_rule`, `returned_qty`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L575-L587) `<module>`; [purchase_receipt_item.json L616–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L616-L629) `<module>`; [purchase_receipt_item.json L642–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L642-L758) `<module>`; [purchase_receipt_item.json L773–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L773-L787) `<module>`; [purchase_receipt_item.json L833–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L833-L842) `<module>`; [purchase_receipt_item.json L852–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L852-L861) `<module>`; [purchase_receipt_item.json L867–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L867-L875) `<module>`; [purchase_receipt_item.json L885–893](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L885-L893) `<module>`

---

<a id="e-stk-rcpt-dlv-775"></a>

### E-STK-RCPT-DLV-775 · Purchase Receipt Item · read_only from received_stock_qty

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item marks these fields as read-only by default, `received_stock_qty`, `stock_uom_rate`, `delivery_note_item`, `delivery_note_packed_item`, `rate_with_margin`, `purchase_invoice`, `purchase_invoice_item`, `product_bundle`, `has_item_scanned`, `sales_order`, `sales_order_item`, `subcontracting_receipt_item`, `return_qty_from_rejected_warehouse`, `mapped_additional_discount_amount`, `amount_difference_with_purchase_invoice`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L894–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L894-L930) `<module>`; [purchase_receipt_item.json L953–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L953-L961) `<module>`; [purchase_receipt_item.json L974–997](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L974-L997) `<module>`; [purchase_receipt_item.json L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1013-L1020) `<module>`; [purchase_receipt_item.json L1091–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1091-L1121) `<module>`; [purchase_receipt_item.json L1129–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1129-L1135) `<module>`; [purchase_receipt_item.json L1153–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1153-L1171) `<module>`

---

<a id="e-stk-rcpt-dlv-776"></a>

### E-STK-RCPT-DLV-776 · Purchase Receipt Item · no_copy from received_qty

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item excludes these fields from copying, `received_qty`, `rejected_warehouse`, `quality_inspection`, `is_fixed_asset`, `purchase_order`, `stock_qty`, `purchase_order_item`, `allow_zero_valuation_rate`, `bom`, `billed_amt`, `landed_cost_voucher_amount`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `purchase_receipt_item`, `putaway_rule`, `returned_qty`, `received_stock_qty`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L219–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L233) `<module>`; [purchase_receipt_item.json L516–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L516-L538) `<module>`; [purchase_receipt_item.json L543–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L565) `<module>`; [purchase_receipt_item.json L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L575-L587) `<module>`; [purchase_receipt_item.json L616–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L616-L629) `<module>`; [purchase_receipt_item.json L634–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L634-L652) `<module>`; [purchase_receipt_item.json L662–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L662-L680) `<module>`; [purchase_receipt_item.json L704–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L704-L746) `<module>`; [purchase_receipt_item.json L852–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L852-L861) `<module>`; [purchase_receipt_item.json L867–875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L867-L875) `<module>`; [purchase_receipt_item.json L885–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L885-L902) `<module>`

---

<a id="e-stk-rcpt-dlv-777"></a>

### E-STK-RCPT-DLV-777 · Purchase Receipt Item · no_copy from stock_uom_rate

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item excludes these fields from copying, `stock_uom_rate`, `delivery_note_item`, `delivery_note_packed_item`, `purchase_invoice_item`, `serial_and_batch_bundle`, `serial_no`, `rejected_serial_and_batch_bundle`, `sales_order`, `sales_order_item`, `subcontracting_receipt_item`, `sales_incoming_rate`, `amount_difference_with_purchase_invoice`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L903–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L903-L930) `<module>`; [purchase_receipt_item.json L981–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L981-L990) `<module>`; [purchase_receipt_item.json L1021–1030](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1021-L1030) `<module>`; [purchase_receipt_item.json L1037–1042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1037-L1042) `<module>`; [purchase_receipt_item.json L1055–1063](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1055-L1063) `<module>`; [purchase_receipt_item.json L1091–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1091-L1121) `<module>`; [purchase_receipt_item.json L1136–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1136-L1145) `<module>`; [purchase_receipt_item.json L1164–1171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1164-L1171) `<module>`

---

<a id="e-stk-rcpt-dlv-778"></a>

### E-STK-RCPT-DLV-778 · Purchase Receipt Item · hidden from supplier_part_no

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item hides these fields by default, `supplier_part_no`, `image`, `pricing_rules`, `is_fixed_asset`, `purchase_order_item`, `brand`, `rm_supp_cost`, `item_tax_amount`, `valuation_rate`, `item_tax_rate`, `material_request_item`, `from_warehouse`, `purchase_receipt_item`, `purchase_invoice_item`, `sales_order_item`, `subcontracting_receipt_item`, `sales_incoming_rate`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L165–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L165-L171) `<module>`; [purchase_receipt_item.json L200–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L200-L206) `<module>`; [purchase_receipt_item.json L412–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L412-L419) `<module>`; [purchase_receipt_item.json L543–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L552) `<module>`; [purchase_receipt_item.json L616–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L616-L629) `<module>`; [purchase_receipt_item.json L681–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L681-L692) `<module>`; [purchase_receipt_item.json L704–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L704-L758) `<module>`; [purchase_receipt_item.json L780–787](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L780-L787) `<module>`; [purchase_receipt_item.json L843–861](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L843-L861) `<module>`; [purchase_receipt_item.json L981–990](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L981-L990) `<module>`; [purchase_receipt_item.json L1101–1121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1101-L1121) `<module>`; [purchase_receipt_item.json L1136–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1136-L1145) `<module>`

---

<a id="e-stk-rcpt-dlv-779"></a>

### E-STK-RCPT-DLV-779 · Purchase Receipt Item · allow_on_submit from landed_cost_voucher_amount

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item permits changes after submission to `landed_cost_voucher_amount`, `valuation_rate`, `page_break`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L671–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L671-L680) `<module>`; [purchase_receipt_item.json L732–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L732-L746) `<module>`; [purchase_receipt_item.json L759–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L759-L768) `<module>`

---

<a id="e-stk-rcpt-dlv-780"></a>

### E-STK-RCPT-DLV-780 · Purchase Receipt Item · ignore_user_permissions from from_warehouse

`data-model` · trigger `validate` · applies to Purchase Receipt Item · confidence high

The field definition for Purchase Receipt Item marks these fields to ignore user permission filtering, `from_warehouse`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L843–851](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L843-L851) `<module>`

---

<a id="e-stk-rcpt-dlv-781"></a>

### E-STK-RCPT-DLV-781 · Purchase Receipt Item · declared decimal precision for conversion_factor

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item definition sets the declared decimal precision `9` for `conversion_factor`, `mapped_additional_discount_amount`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L288–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L288-L300) `<module>`; [purchase_receipt_item.json L1153–1163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1153-L1163) `<module>`

---

<a id="e-stk-rcpt-dlv-782"></a>

### E-STK-RCPT-DLV-782 · Purchase Receipt Item · initial default for received_qty

`defaulting` · trigger `client` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item definition sets the initial default `0` for `received_qty`, `retain_sample`, `is_free_item`, `is_fixed_asset`, `allow_zero_valuation_rate`, `include_exploded_items`, `page_break`, `has_item_scanned`, `use_serial_batch_fields`, `return_qty_from_rejected_warehouse`, `mapped_additional_discount_amount`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L219–233](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L219-L233) `<module>`; [purchase_receipt_item.json L301–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L301-L308) `<module>`; [purchase_receipt_item.json L420–427](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L420-L427) `<module>`; [purchase_receipt_item.json L543–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L543-L552) `<module>`; [purchase_receipt_item.json L634–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L634-L641) `<module>`; [purchase_receipt_item.json L653–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L653-L661) `<module>`; [purchase_receipt_item.json L759–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L759-L768) `<module>`; [purchase_receipt_item.json L1013–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1013-L1020) `<module>`; [purchase_receipt_item.json L1122–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1122-L1135) `<module>`; [purchase_receipt_item.json L1153–1163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L1153-L1163) `<module>`

---

<a id="e-stk-rcpt-dlv-783"></a>

### E-STK-RCPT-DLV-783 · Purchase Receipt Item · initial default for cost_center

`defaulting` · trigger `client` · applies to Purchase Receipt Item · confidence high

The Purchase Receipt Item definition sets the initial default `:Company` for `cost_center`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L607–615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L607-L615) `<module>`

---

<a id="e-stk-rcpt-dlv-784"></a>

### E-STK-RCPT-DLV-784 · Purchase Receipt Item · linked defaults for image

`defaulting` · trigger `client` · applies to Purchase Receipt Item · confidence high

When fetching linked values on Purchase Receipt Item, use these field mappings. Populate `image` from `item_code.image`. Populate `retain_sample` from `item_code.retain_sample`. Populate `sample_quantity` from `item_code.sample_quantity`. Populate `brand` from `item_code.brand`. Populate `item_group` from `item_code.item_group`. Populate `asset_category` from `item_code.asset_category`.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L200–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L200-L206) `<module>`; [purchase_receipt_item.json L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L301-L315) `<module>`; [purchase_receipt_item.json L681–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L681-L703) `<module>`; [purchase_receipt_item.json L833–842](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L833-L842) `<module>`

---

<a id="e-stk-rcpt-dlv-785"></a>

### E-STK-RCPT-DLV-785 · Purchase Receipt Item · depends_on for stock_uom

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `stock_uom`, `conversion_factor`, `stock_qty`, `received_stock_qty` when the field `uom` differs from `stock_uom`. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L274–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L274-L300) `<module>`; [purchase_receipt_item.json L575–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L575-L587) `<module>`; [purchase_receipt_item.json L894–902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L894-L902) `<module>`

---

<a id="e-stk-rcpt-dlv-786"></a>

### E-STK-RCPT-DLV-786 · Purchase Receipt Item · depends_on for sample_quantity

`data-model` · trigger `client` · applies to Purchase Receipt Item · confidence high

On the Purchase Receipt Item form, show `sample_quantity` when the field `retain_sample` is truthy. Otherwise the condition is not met.

**Evidence** [purchase_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.py#L8-L8) `<module>`; [purchase_receipt_item.json L309–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt_item/purchase_receipt_item.json#L309-L315) `<module>`

---
