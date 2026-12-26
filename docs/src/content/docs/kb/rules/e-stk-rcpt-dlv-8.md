---
title: "E-STK-RCPT-DLV: rules 833 to 952"
description: "Rule catalogue for Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection, part 8 of 9."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 8 of 9 for [Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection](/kb/inventory/e-stk-rcpt-dlv/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-stk-rcpt-dlv-833"></a>

### E-STK-RCPT-DLV-833 · Quality Inspection · linked defaults for letter_head

`defaulting` · trigger `client` · applies to Quality Inspection · confidence high

When fetching linked values on Quality Inspection, fill only empty destinations. Populate `letter_head` from `company.default_letter_head`.

**Conditions**

- When fetching linked values on Quality Inspection, fill only empty destinations.

**Steps**

1. When fetching linked values on Quality Inspection, fill only empty destinations.
2. Populate `letter_head` from `company.default_letter_head`.

**Edge cases**

- When fetching linked values on Quality Inspection, fill only empty destinations.

**Evidence** [quality_inspection.py L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.py#L26-L26) `<module>`; [quality_inspection.json L269–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection/quality_inspection.json#L269-L277) `<module>`

---

<a id="e-stk-rcpt-dlv-834"></a>

### E-STK-RCPT-DLV-834 · Quality Inspection Parameter · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection Parameter · confidence high

Quality Inspection Parameter is an independent document. It has no independent submission stage. Name each record from `parameter`. The schema permits renaming. Track changes to these records. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L3-L4) `<module>`; [quality_inspection_parameter.json L7–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L7-L7) `<module>`; [quality_inspection_parameter.json L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L43-L43) `<module>`; [quality_inspection_parameter.json L96–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L96-L99) `<module>`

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

**Conditions**

- For `parameter_group`, the linked document type is `Quality Inspection Parameter Group`.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L29–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L29-L35) `<module>`

---

<a id="e-stk-rcpt-dlv-839"></a>

### E-STK-RCPT-DLV-839 · Quality Inspection Parameter · reqd from parameter

`data-model` · trigger `validate` · applies to Quality Inspection Parameter · confidence high

The field definition for Quality Inspection Parameter requires a value for `parameter`.

**Conditions**

- The field definition for Quality Inspection Parameter requires a value for `parameter`.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L16-L23) `<module>`

---

<a id="e-stk-rcpt-dlv-840"></a>

### E-STK-RCPT-DLV-840 · Quality Inspection Parameter · unique from parameter

`data-model` · trigger `validate` · applies to Quality Inspection Parameter · confidence high

The field definition for Quality Inspection Parameter requires unique values for `parameter`.

**Conditions**

- The field definition for Quality Inspection Parameter requires unique values for `parameter`.

**Evidence** [quality_inspection_parameter.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.py#L9-L9) `<module>`; [quality_inspection_parameter.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter/quality_inspection_parameter.json#L16-L23) `<module>`

---

<a id="e-stk-rcpt-dlv-841"></a>

### E-STK-RCPT-DLV-841 · Quality Inspection Parameter Group · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection Parameter Group · confidence high

Quality Inspection Parameter Group is an independent document. It has no independent submission stage. Name each record from `group_name`. Track changes to these records. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.

**Evidence** [quality_inspection_parameter_group.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.py#L9-L9) `<module>`; [quality_inspection_parameter_group.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L3-L3) `<module>`; [quality_inspection_parameter_group.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L6-L6) `<module>`; [quality_inspection_parameter_group.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L28-L28) `<module>`; [quality_inspection_parameter_group.json L81–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L81-L84) `<module>`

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

**Conditions**

- The field definition for Quality Inspection Parameter Group requires a value for `group_name`.

**Evidence** [quality_inspection_parameter_group.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.py#L9-L9) `<module>`; [quality_inspection_parameter_group.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L13-L20) `<module>`

---

<a id="e-stk-rcpt-dlv-845"></a>

### E-STK-RCPT-DLV-845 · Quality Inspection Parameter Group · unique from group_name

`data-model` · trigger `validate` · applies to Quality Inspection Parameter Group · confidence high

The field definition for Quality Inspection Parameter Group requires unique values for `group_name`.

**Conditions**

- The field definition for Quality Inspection Parameter Group requires unique values for `group_name`.

**Evidence** [quality_inspection_parameter_group.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.py#L9-L9) `<module>`; [quality_inspection_parameter_group.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_parameter_group/quality_inspection_parameter_group.json#L13-L20) `<module>`

---

<a id="e-stk-rcpt-dlv-846"></a>

### E-STK-RCPT-DLV-846 · Quality Inspection Reading · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection Reading · confidence high

Quality Inspection Reading is a child table. It has no independent submission stage. Generate a random hash for the name. Track changes to these records. The configured sort is `creation` in descending order.

**Conditions**

- Generate a random hash for the name.

**Edge cases**

- It has no independent submission stage.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L3-L5) `<module>`; [quality_inspection_reading.json L225–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L225-L225) `<module>`; [quality_inspection_reading.json L230–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L230-L230) `<module>`; [quality_inspection_reading.json L233–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L233-L236) `<module>`

---

<a id="e-stk-rcpt-dlv-847"></a>

### E-STK-RCPT-DLV-847 · Quality Inspection Reading · Link fields from specification

`data-model` · trigger `validate` · applies to Quality Inspection Reading · confidence high

The Quality Inspection Reading schema assigns the `Link` field type to `specification`, `parameter_group`. For `specification`, the linked document type is `Quality Inspection Parameter`. For `parameter_group`, the linked document type is `Quality Inspection Parameter Group`.

**Conditions**

- For `specification`, the linked document type is `Quality Inspection Parameter`.
- For `parameter_group`, the linked document type is `Quality Inspection Parameter Group`.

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

**Conditions**

- The Quality Inspection Reading form lists these choices for `status` in order, a blank choice, `Accepted`, `Rejected`.

**Edge cases**

- The Quality Inspection Reading form lists these choices for `status` in order, a blank choice, `Accepted`, `Rejected`.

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

**Conditions**

- The field definition for Quality Inspection Reading requires a value for `specification`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L37–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L37-L47) `<module>`

---

<a id="e-stk-rcpt-dlv-854"></a>

### E-STK-RCPT-DLV-854 · Quality Inspection Reading · read_only from parameter_group

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

The field definition for Quality Inspection Reading marks these fields as read-only by default, `parameter_group`.

**Conditions**

- The field definition for Quality Inspection Reading marks these fields as read-only by default, `parameter_group`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L215–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L215-L222) `<module>`

---

<a id="e-stk-rcpt-dlv-855"></a>

### E-STK-RCPT-DLV-855 · Quality Inspection Reading · initial default for status

`defaulting` · trigger `client` · applies to Quality Inspection Reading · confidence high

When constructing the Quality Inspection Reading form, use the initial default `Accepted` for `status`.

**Conditions**

- When constructing the Quality Inspection Reading form, use the initial default `Accepted` for `status`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L131–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L131-L141) `<module>`

---

<a id="e-stk-rcpt-dlv-856"></a>

### E-STK-RCPT-DLV-856 · Quality Inspection Reading · initial default for formula_based_criteria

`defaulting` · trigger `client` · applies to Quality Inspection Reading · confidence high

When constructing the Quality Inspection Reading form, use the initial default `0` for `formula_based_criteria`, `manual_inspection`.

**Conditions**

- When constructing the Quality Inspection Reading form, use the initial default `0` for `formula_based_criteria`, `manual_inspection`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L167–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L167-L172) `<module>`; [quality_inspection_reading.json L201–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L201-L207) `<module>`

---

<a id="e-stk-rcpt-dlv-857"></a>

### E-STK-RCPT-DLV-857 · Quality Inspection Reading · initial default for numeric

`defaulting` · trigger `client` · applies to Quality Inspection Reading · confidence high

When constructing the Quality Inspection Reading form, use the initial default `1` for `numeric`.

**Conditions**

- When constructing the Quality Inspection Reading form, use the initial default `1` for `numeric`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L208–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L208-L214) `<module>`

---

<a id="e-stk-rcpt-dlv-858"></a>

### E-STK-RCPT-DLV-858 · Quality Inspection Reading · linked defaults for parameter_group

`defaulting` · trigger `client` · applies to Quality Inspection Reading · confidence high

When fetching linked values on Quality Inspection Reading, use these field mappings. Populate `parameter_group` from `specification.parameter_group`.

**Conditions**

- When fetching linked values on Quality Inspection Reading, use these field mappings.

**Steps**

1. When fetching linked values on Quality Inspection Reading, use these field mappings.
2. Populate `parameter_group` from `specification.parameter_group`.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L215–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L215-L222) `<module>`

---

<a id="e-stk-rcpt-dlv-859"></a>

### E-STK-RCPT-DLV-859 · Quality Inspection Reading · depends_on for value

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `value` when the field `formula_based_criteria` is falsy and the field `numeric` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Quality Inspection Reading form, show `value` when the field `formula_based_criteria` is falsy and the field `numeric` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L48-L56) `<module>`

---

<a id="e-stk-rcpt-dlv-860"></a>

### E-STK-RCPT-DLV-860 · Quality Inspection Reading · depends_on for section_break_3

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `section_break_3`, `reading_value` when the field `numeric` is falsy. Otherwise this condition does not apply.

**Conditions**

- On the Quality Inspection Reading form, show `section_break_3`, `reading_value` when the field `numeric` is falsy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L142–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L142-L147) `<module>`; [quality_inspection_reading.json L187–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L187-L194) `<module>`

---

<a id="e-stk-rcpt-dlv-861"></a>

### E-STK-RCPT-DLV-861 · Quality Inspection Reading · depends_on for acceptance_formula

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `acceptance_formula` when the field `formula_based_criteria` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Quality Inspection Reading form, show `acceptance_formula` when the field `formula_based_criteria` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L152-L158) `<module>`

---

<a id="e-stk-rcpt-dlv-862"></a>

### E-STK-RCPT-DLV-862 · Quality Inspection Reading · depends_on for min_value

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `min_value`, `max_value` when the field `formula_based_criteria` is falsy and the field `numeric` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Quality Inspection Reading form, show `min_value`, `max_value` when the field `formula_based_criteria` is falsy and the field `numeric` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L173–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L173-L186) `<module>`

---

<a id="e-stk-rcpt-dlv-863"></a>

### E-STK-RCPT-DLV-863 · Quality Inspection Reading · depends_on for section_break_14

`data-model` · trigger `client` · applies to Quality Inspection Reading · confidence high

On the Quality Inspection Reading form, show `section_break_14` when the field `numeric` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Quality Inspection Reading form, show `section_break_14` when the field `numeric` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [quality_inspection_reading.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.py#L8-L8) `<module>`; [quality_inspection_reading.json L195–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_reading/quality_inspection_reading.json#L195-L200) `<module>`

---

<a id="e-stk-rcpt-dlv-864"></a>

### E-STK-RCPT-DLV-864 · Quality Inspection Template · identity and lifecycle

`naming` · trigger `before_insert` · applies to Quality Inspection Template · confidence high

Quality Inspection Template is an independent document. It has no independent submission stage. Name each record from `quality_inspection_template_name`. The schema permits renaming. Track changes to these records. The schema allows import. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L3-L5) `<module>`; [quality_inspection_template.json L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L8-L8) `<module>`; [quality_inspection_template.json L43–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L43-L43) `<module>`; [quality_inspection_template.json L95–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L95-L98) `<module>`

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

**Conditions**

- For `item_quality_inspection_parameter`, the child document type is `Item Quality Inspection Parameter`.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L24–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L24-L30) `<module>`

---

<a id="e-stk-rcpt-dlv-868"></a>

### E-STK-RCPT-DLV-868 · Quality Inspection Template · reqd from quality_inspection_template_name

`data-model` · trigger `validate` · applies to Quality Inspection Template · confidence high

The field definition for Quality Inspection Template requires a value for `quality_inspection_template_name`, `item_quality_inspection_parameter`.

**Conditions**

- The field definition for Quality Inspection Template requires a value for `quality_inspection_template_name`, `item_quality_inspection_parameter`.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L16–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L16-L30) `<module>`

---

<a id="e-stk-rcpt-dlv-869"></a>

### E-STK-RCPT-DLV-869 · Quality Inspection Template · unique from quality_inspection_template_name

`data-model` · trigger `validate` · applies to Quality Inspection Template · confidence high

The field definition for Quality Inspection Template requires unique values for `quality_inspection_template_name`.

**Conditions**

- The field definition for Quality Inspection Template requires unique values for `quality_inspection_template_name`.

**Evidence** [quality_inspection_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.py#L11-L11) `<module>`; [quality_inspection_template.json L16–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/quality_inspection_template/quality_inspection_template.json#L16-L23) `<module>`

---

<a id="e-stk-rcpt-dlv-870"></a>

### E-STK-RCPT-DLV-870 · Shipment · identity and lifecycle

`naming` · trigger `before_insert` · applies to Shipment · confidence high

Shipment is an independent document. It supports submission. Generate names with the pattern `SHIPMENT-.#####`, using a five-digit counter. Track changes to these records. The configured sort is `creation` in descending order.

**Conditions**

- Generate names with the pattern `SHIPMENT-.#####`, using a five-digit counter.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L3-L3) `<module>`; [shipment.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L6-L6) `<module>`; [shipment.json L445–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L445-L445) `<module>`; [shipment.json L450–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L450-L451) `<module>`; [shipment.json L484–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L484-L487) `<module>`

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

**Conditions**

- The Shipment form lists these choices for `pickup_from_type` in order, `Company`, `Customer`, `Supplier`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L74-L80) `<module>`

---

<a id="e-stk-rcpt-dlv-873"></a>

### E-STK-RCPT-DLV-873 · Shipment · choices for delivery_to_type

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `delivery_to_type` in order, `Company`, `Customer`, `Supplier`.

**Conditions**

- The Shipment form lists these choices for `delivery_to_type` in order, `Company`, `Customer`, `Supplier`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L152-L158) `<module>`

---

<a id="e-stk-rcpt-dlv-874"></a>

### E-STK-RCPT-DLV-874 · Shipment · choices for pallets

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `pallets` in order, `No`, `Yes`.

**Conditions**

- The Shipment form lists these choices for `pallets` in order, `No`, `Yes`.

**Edge cases**

- The Shipment form lists these choices for `pallets` in order, `No`, `Yes`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L254–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L254-L260) `<module>`

---

<a id="e-stk-rcpt-dlv-875"></a>

### E-STK-RCPT-DLV-875 · Shipment · choices for shipment_type

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `shipment_type` in order, `Goods`, `Documents`.

**Conditions**

- The Shipment form lists these choices for `shipment_type` in order, `Goods`, `Documents`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L296-L302) `<module>`

---

<a id="e-stk-rcpt-dlv-876"></a>

### E-STK-RCPT-DLV-876 · Shipment · choices for pickup_type

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `pickup_type` in order, `Pickup`, `Self delivery`.

**Conditions**

- The Shipment form lists these choices for `pickup_type` in order, `Pickup`, `Self delivery`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L303–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L303-L309) `<module>`

---

<a id="e-stk-rcpt-dlv-877"></a>

### E-STK-RCPT-DLV-877 · Shipment · choices for status

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `status` in order, `Draft`, `Submitted`, `Booked`, `Cancelled`, `Completed`.

**Conditions**

- The Shipment form lists these choices for `status` in order, `Draft`, `Submitted`, `Booked`, `Cancelled`, `Completed`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L347–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L347-L355) `<module>`

---

<a id="e-stk-rcpt-dlv-878"></a>

### E-STK-RCPT-DLV-878 · Shipment · choices for tracking_status

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment form lists these choices for `tracking_status` in order, a blank choice, `In Progress`, `Delivered`, `Returned`, `Lost`.

**Conditions**

- The Shipment form lists these choices for `tracking_status` in order, a blank choice, `In Progress`, `Delivered`, `Returned`, `Lost`.

**Edge cases**

- The Shipment form lists these choices for `tracking_status` in order, a blank choice, `In Progress`, `Delivered`, `Returned`, `Lost`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L386–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L386-L394) `<module>`

---

<a id="e-stk-rcpt-dlv-879"></a>

### E-STK-RCPT-DLV-879 · Shipment · Link fields from pickup_company

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Link` field type to `pickup_company`, `pickup_customer`, `pickup_supplier`, `pickup_address_name`, `pickup_contact_name`, `delivery_company`, `delivery_customer`, `delivery_supplier`, `delivery_address_name`, `delivery_contact_name`, `parcel_template`, `amended_from`. For `pickup_company`, `delivery_company`, the linked document type is `Company`. For `pickup_customer`, `delivery_customer`, the linked document type is `Customer`. For `pickup_supplier`, `delivery_supplier`, the linked document type is `Supplier`. For `pickup_address_name`, `delivery_address_name`, the linked document type is `Address`. For `pickup_contact_name`, `delivery_contact_name`, the linked document type is `Contact`. For `parcel_template`, the linked document type is `Shipment Parcel Template`. For `amended_from`, the linked document type is `Shipment`.

**Conditions**

- For `pickup_company`, `delivery_company`, the linked document type is `Company`.
- For `pickup_customer`, `delivery_customer`, the linked document type is `Customer`.
- For `pickup_supplier`, `delivery_supplier`, the linked document type is `Supplier`.
- For `pickup_address_name`, `delivery_address_name`, the linked document type is `Address`.
- For `pickup_contact_name`, `delivery_contact_name`, the linked document type is `Contact`.
- For `parcel_template`, the linked document type is `Shipment Parcel Template`.
- For `amended_from`, the linked document type is `Shipment`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L81–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L81-L101) `<module>`; [shipment.json L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L110-L117) `<module>`; [shipment.json L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L123-L130) `<module>`; [shipment.json L159–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L159-L179) `<module>`; [shipment.json L188–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L188-L195) `<module>`; [shipment.json L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L201-L208) `<module>`; [shipment.json L233–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L233-L238) `<module>`; [shipment.json L403–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L403-L412) `<module>`

---

<a id="e-stk-rcpt-dlv-880"></a>

### E-STK-RCPT-DLV-880 · Shipment · Link fields from incoterm

`data-model` · trigger `validate` · applies to Shipment · confidence high

The Shipment schema assigns the `Link` field type to `incoterm`, `pickup_contact_person`. For `incoterm`, the linked document type is `Incoterm`. For `pickup_contact_person`, the linked document type is `User`.

**Conditions**

- For `incoterm`, the linked document type is `Incoterm`.
- For `pickup_contact_person`, the linked document type is `User`.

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

**Conditions**

- For `shipment_parcel`, the child document type is `Shipment Parcel`.
- For `shipment_delivery_note`, the child document type is `Shipment Delivery Note`.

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

**Conditions**

- The field definition for Shipment requires a value for `pickup_address_name`, `delivery_address_name`, `value_of_goods`, `pickup_date`, `pickup_from`, `pickup_to`, `description_of_content`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L110-L117) `<module>`; [shipment.json L188–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L188-L195) `<module>`; [shipment.json L261–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L261-L291) `<module>`; [shipment.json L310–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L310-L315) `<module>`

---

<a id="e-stk-rcpt-dlv-890"></a>

### E-STK-RCPT-DLV-890 · Shipment · read_only from pickup

`data-model` · trigger `client` · applies to Shipment · confidence high

The field definition for Shipment marks these fields as read-only by default, `pickup`, `pickup_address`, `pickup_contact_email`, `pickup_contact`, `delivery_to`, `delivery_address`, `delivery_contact_email`, `delivery_contact`, `status`, `tracking_url`, `tracking_status_info`, `amended_from`, `total_weight`.

**Conditions**

- The field definition for Shipment marks these fields as read-only by default, `pickup`, `pickup_address`, `pickup_contact_email`, `pickup_contact`, `delivery_to`, `delivery_address`, `delivery_contact_email`, `delivery_contact`, `status`, `tracking_url`, `tracking_status_info`, `amended_from`, `total_weight`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L102–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L102-L109) `<module>`; [shipment.json L118–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L118-L122) `<module>`; [shipment.json L131–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L131-L142) `<module>`; [shipment.json L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L180-L187) `<module>`; [shipment.json L196–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L196-L200) `<module>`; [shipment.json L209–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L209-L221) `<module>`; [shipment.json L347–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L347-L364) `<module>`; [shipment.json L395–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L395-L412) `<module>`; [shipment.json L437–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L437-L442) `<module>`

---

<a id="e-stk-rcpt-dlv-891"></a>

### E-STK-RCPT-DLV-891 · Shipment · no_copy from service_provider

`data-model` · trigger `validate` · applies to Shipment · confidence high

The field definition for Shipment excludes these fields from copying, `service_provider`, `shipment_id`, `shipment_amount`, `status`, `tracking_url`, `carrier`, `carrier_service`, `awb_number`, `tracking_status`, `tracking_status_info`, `amended_from`.

**Conditions**

- The field definition for Shipment excludes these fields from copying, `service_provider`, `shipment_id`, `shipment_amount`, `status`, `tracking_url`, `carrier`, `carrier_service`, `awb_number`, `tracking_status`, `tracking_status_info`, `amended_from`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L325–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L325-L412) `<module>`

---

<a id="e-stk-rcpt-dlv-892"></a>

### E-STK-RCPT-DLV-892 · Shipment · hidden from pickup

`data-model` · trigger `client` · applies to Shipment · confidence high

The field definition for Shipment hides these fields by default, `pickup`, `pickup_contact_email`, `delivery_to`, `delivery_contact_email`, `tracking_url`, `amended_from`.

**Conditions**

- The field definition for Shipment hides these fields by default, `pickup`, `pickup_contact_email`, `delivery_to`, `delivery_contact_email`, `tracking_url`, `amended_from`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L102–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L102-L109) `<module>`; [shipment.json L131–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L131-L137) `<module>`; [shipment.json L180–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L180-L187) `<module>`; [shipment.json L209–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L209-L215) `<module>`; [shipment.json L356–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L356-L364) `<module>`; [shipment.json L403–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L403-L412) `<module>`

---

<a id="e-stk-rcpt-dlv-893"></a>

### E-STK-RCPT-DLV-893 · Shipment · allow_on_submit from pickup_date

`data-model` · trigger `validate` · applies to Shipment · confidence high

The field definition for Shipment permits changes after submission to `pickup_date`, `pickup_from`, `pickup_to`, `tracking_status`.

**Conditions**

- The field definition for Shipment permits changes after submission to `pickup_date`, `pickup_from`, `pickup_to`, `tracking_status`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L268–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L268-L291) `<module>`; [shipment.json L386–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L386-L394) `<module>`

---

<a id="e-stk-rcpt-dlv-894"></a>

### E-STK-RCPT-DLV-894 · Shipment · declared decimal precision for value_of_goods

`data-model` · trigger `client` · applies to Shipment · confidence high

When constructing the Shipment form, use the declared decimal precision `2` for `value_of_goods`, `shipment_amount`.

**Conditions**

- When constructing the Shipment form, use the declared decimal precision `2` for `value_of_goods`, `shipment_amount`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L261–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L261-L267) `<module>`; [shipment.json L339–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L339-L346) `<module>`

---

<a id="e-stk-rcpt-dlv-895"></a>

### E-STK-RCPT-DLV-895 · Shipment · initial default for pickup_from_type

`defaulting` · trigger `client` · applies to Shipment · confidence high

When constructing the Shipment form, use the initial default `Company` for `pickup_from_type`.

**Conditions**

- When constructing the Shipment form, use the initial default `Company` for `pickup_from_type`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L74–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L74-L80) `<module>`

---

<a id="e-stk-rcpt-dlv-896"></a>

### E-STK-RCPT-DLV-896 · Shipment · initial default for delivery_to_type

`defaulting` · trigger `client` · applies to Shipment · confidence high

When constructing the Shipment form, use the initial default `Customer` for `delivery_to_type`.

**Conditions**

- When constructing the Shipment form, use the initial default `Customer` for `delivery_to_type`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L152–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L152-L158) `<module>`

---

<a id="e-stk-rcpt-dlv-897"></a>

### E-STK-RCPT-DLV-897 · Shipment · initial default for pallets

`defaulting` · trigger `client` · applies to Shipment · confidence high

When constructing the Shipment form, use the initial default `No` for `pallets`.

**Conditions**

- When constructing the Shipment form, use the initial default `No` for `pallets`.

**Edge cases**

- When constructing the Shipment form, use the initial default `No` for `pallets`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L254–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L254-L260) `<module>`

---

<a id="e-stk-rcpt-dlv-898"></a>

### E-STK-RCPT-DLV-898 · Shipment · initial default for pickup_from

`defaulting` · trigger `client` · applies to Shipment · confidence high

When constructing the Shipment form, use the initial default `09:00` for `pickup_from`.

**Conditions**

- When constructing the Shipment form, use the initial default `09:00` for `pickup_from`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L276–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L276-L283) `<module>`

---

<a id="e-stk-rcpt-dlv-899"></a>

### E-STK-RCPT-DLV-899 · Shipment · initial default for pickup_to

`defaulting` · trigger `client` · applies to Shipment · confidence high

When constructing the Shipment form, use the initial default `17:00` for `pickup_to`.

**Conditions**

- When constructing the Shipment form, use the initial default `17:00` for `pickup_to`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L284–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L284-L291) `<module>`

---

<a id="e-stk-rcpt-dlv-900"></a>

### E-STK-RCPT-DLV-900 · Shipment · initial default for shipment_type

`defaulting` · trigger `client` · applies to Shipment · confidence high

When constructing the Shipment form, use the initial default `Goods` for `shipment_type`.

**Conditions**

- When constructing the Shipment form, use the initial default `Goods` for `shipment_type`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L296-L302) `<module>`

---

<a id="e-stk-rcpt-dlv-901"></a>

### E-STK-RCPT-DLV-901 · Shipment · initial default for pickup_type

`defaulting` · trigger `client` · applies to Shipment · confidence high

When constructing the Shipment form, use the initial default `Pickup` for `pickup_type`.

**Conditions**

- When constructing the Shipment form, use the initial default `Pickup` for `pickup_type`.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L303–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L303-L309) `<module>`

---

<a id="e-stk-rcpt-dlv-902"></a>

### E-STK-RCPT-DLV-902 · Shipment · depends_on for pickup_company

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_company` when the field `pickup_from_type` equals `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `pickup_company` when the field `pickup_from_type` equals `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L81–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L81-L87) `<module>`

---

<a id="e-stk-rcpt-dlv-903"></a>

### E-STK-RCPT-DLV-903 · Shipment · depends_on for pickup_customer

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_customer` when the field `pickup_from_type` equals `Customer`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `pickup_customer` when the field `pickup_from_type` equals `Customer`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L88–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L88-L94) `<module>`

---

<a id="e-stk-rcpt-dlv-904"></a>

### E-STK-RCPT-DLV-904 · Shipment · depends_on for pickup_supplier

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_supplier` when the field `pickup_from_type` equals `Supplier`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `pickup_supplier` when the field `pickup_from_type` equals `Supplier`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L95–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L95-L101) `<module>`

---

<a id="e-stk-rcpt-dlv-905"></a>

### E-STK-RCPT-DLV-905 · Shipment · depends_on for pickup_address_name

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_address_name` when the field `pickup_customer` is truthy or the field `pickup_supplier` is truthy or the field `pickup_from_type` equals `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `pickup_address_name` when the field `pickup_customer` is truthy or the field `pickup_supplier` is truthy or the field `pickup_from_type` equals `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L110–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L110-L117) `<module>`

---

<a id="e-stk-rcpt-dlv-906"></a>

### E-STK-RCPT-DLV-906 · Shipment · depends_on for pickup_contact_name

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_contact_name` when the field `pickup_customer` is truthy or the field `pickup_supplier` is truthy or the field `pickup_from_type` is strictly unequal to `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `pickup_contact_name` when the field `pickup_customer` is truthy or the field `pickup_supplier` is truthy or the field `pickup_from_type` is strictly unequal to `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L123-L130) `<module>`

---

<a id="e-stk-rcpt-dlv-907"></a>

### E-STK-RCPT-DLV-907 · Shipment · depends_on for delivery_company

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `delivery_company` when the field `delivery_to_type` equals `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `delivery_company` when the field `delivery_to_type` equals `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L159–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L159-L165) `<module>`

---

<a id="e-stk-rcpt-dlv-908"></a>

### E-STK-RCPT-DLV-908 · Shipment · depends_on for delivery_customer

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `delivery_customer` when the field `delivery_to_type` equals `Customer`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `delivery_customer` when the field `delivery_to_type` equals `Customer`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L166–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L166-L172) `<module>`

---

<a id="e-stk-rcpt-dlv-909"></a>

### E-STK-RCPT-DLV-909 · Shipment · depends_on for delivery_supplier

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `delivery_supplier` when the field `delivery_to_type` equals `Supplier`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `delivery_supplier` when the field `delivery_to_type` equals `Supplier`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L173–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L173-L179) `<module>`

---

<a id="e-stk-rcpt-dlv-910"></a>

### E-STK-RCPT-DLV-910 · Shipment · depends_on for delivery_address_name

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `delivery_address_name`, `delivery_contact_name` when the field `delivery_customer` is truthy or the field `delivery_supplier` is truthy or the field `delivery_to_type` equals `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `delivery_address_name`, `delivery_contact_name` when the field `delivery_customer` is truthy or the field `delivery_supplier` is truthy or the field `delivery_to_type` equals `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L188–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L188-L195) `<module>`; [shipment.json L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L201-L208) `<module>`

---

<a id="e-stk-rcpt-dlv-911"></a>

### E-STK-RCPT-DLV-911 · Shipment · depends_on for delivery_contact

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `delivery_contact` when the field `delivery_contact_name` is truthy. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `delivery_contact` when the field `delivery_contact_name` is truthy.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L216–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L216-L221) `<module>`

---

<a id="e-stk-rcpt-dlv-912"></a>

### E-STK-RCPT-DLV-912 · Shipment · depends_on for add_template

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `add_template` when the field `docstatus` is strictly unequal to `1`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `add_template` when the field `docstatus` is strictly unequal to `1`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L239–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L239-L244) `<module>`

---

<a id="e-stk-rcpt-dlv-913"></a>

### E-STK-RCPT-DLV-913 · Shipment · depends_on for pickup_contact_person

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, show `pickup_contact_person` when the field `pickup_from_type` strictly equals `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, show `pickup_contact_person` when the field `pickup_from_type` strictly equals `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L429-L436) `<module>`

---

<a id="e-stk-rcpt-dlv-914"></a>

### E-STK-RCPT-DLV-914 · Shipment · mandatory_depends_on for pickup_contact_name

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, require `pickup_contact_name` when the field `pickup_from_type` is strictly unequal to `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, require `pickup_contact_name` when the field `pickup_from_type` is strictly unequal to `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L123-L130) `<module>`

---

<a id="e-stk-rcpt-dlv-915"></a>

### E-STK-RCPT-DLV-915 · Shipment · mandatory_depends_on for delivery_contact_name

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, require `delivery_contact_name` when the field `delivery_to_type` is strictly unequal to `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, require `delivery_contact_name` when the field `delivery_to_type` is strictly unequal to `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L201-L208) `<module>`

---

<a id="e-stk-rcpt-dlv-916"></a>

### E-STK-RCPT-DLV-916 · Shipment · mandatory_depends_on for pickup_contact_person

`data-model` · trigger `client` · applies to Shipment · confidence high

On the Shipment form, require `pickup_contact_person` when the field `pickup_from_type` strictly equals `Company`. Otherwise this condition does not apply.

**Conditions**

- On the Shipment form, require `pickup_contact_person` when the field `pickup_from_type` strictly equals `Company`.
- Otherwise this condition does not apply.

**Edge cases**

- Otherwise this condition does not apply.

**Evidence** [shipment.py L14–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.py#L14-L14) `<module>`; [shipment.json L429–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment/shipment.json#L429-L436) `<module>`

---

<a id="e-stk-rcpt-dlv-917"></a>

### E-STK-RCPT-DLV-917 · Shipment Delivery Note · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Shipment Delivery Note · confidence high

Shipment Delivery Note is a child table. It has no independent submission stage. The definition specifies no naming expression. Track changes to these records. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [shipment_delivery_note.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.py#L9-L9) `<module>`; [shipment_delivery_note.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.json#L4-L4) `<module>`; [shipment_delivery_note.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.json#L28-L28) `<module>`; [shipment_delivery_note.json L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.json#L33-L33) `<module>`; [shipment_delivery_note.json L37–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.json#L37-L40) `<module>`

---

<a id="e-stk-rcpt-dlv-918"></a>

### E-STK-RCPT-DLV-918 · Shipment Delivery Note · Link fields from delivery_note

`data-model` · trigger `validate` · applies to Shipment Delivery Note · confidence high

The Shipment Delivery Note schema assigns the `Link` field type to `delivery_note`. For `delivery_note`, the linked document type is `Delivery Note`.

**Conditions**

- For `delivery_note`, the linked document type is `Delivery Note`.

**Evidence** [shipment_delivery_note.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.py#L9-L9) `<module>`; [shipment_delivery_note.json L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.json#L12-L19) `<module>`

---

<a id="e-stk-rcpt-dlv-919"></a>

### E-STK-RCPT-DLV-919 · Shipment Delivery Note · Currency fields from grand_total

`data-model` · trigger `validate` · applies to Shipment Delivery Note · confidence high

The Shipment Delivery Note schema assigns the `Currency` field type to `grand_total`.

**Evidence** [shipment_delivery_note.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.py#L9-L9) `<module>`; [shipment_delivery_note.json L20–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.json#L20-L26) `<module>`

---

<a id="e-stk-rcpt-dlv-920"></a>

### E-STK-RCPT-DLV-920 · Shipment Delivery Note · reqd from delivery_note

`data-model` · trigger `validate` · applies to Shipment Delivery Note · confidence high

The field definition for Shipment Delivery Note requires a value for `delivery_note`.

**Conditions**

- The field definition for Shipment Delivery Note requires a value for `delivery_note`.

**Evidence** [shipment_delivery_note.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.py#L9-L9) `<module>`; [shipment_delivery_note.json L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.json#L12-L19) `<module>`

---

<a id="e-stk-rcpt-dlv-921"></a>

### E-STK-RCPT-DLV-921 · Shipment Delivery Note · read_only from grand_total

`data-model` · trigger `client` · applies to Shipment Delivery Note · confidence high

The field definition for Shipment Delivery Note marks these fields as read-only by default, `grand_total`.

**Conditions**

- The field definition for Shipment Delivery Note marks these fields as read-only by default, `grand_total`.

**Evidence** [shipment_delivery_note.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.py#L9-L9) `<module>`; [shipment_delivery_note.json L20–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_delivery_note/shipment_delivery_note.json#L20-L26) `<module>`

---

<a id="e-stk-rcpt-dlv-922"></a>

### E-STK-RCPT-DLV-922 · Shipment Parcel · identity and lifecycle

`data-model` · trigger `before_insert` · applies to Shipment Parcel · confidence high

Shipment Parcel is a child table. It has no independent submission stage. The definition specifies no naming expression. Track changes to these records. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.
- The definition specifies no naming expression.

**Evidence** [shipment_parcel.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.py#L9-L9) `<module>`; [shipment_parcel.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L4-L4) `<module>`; [shipment_parcel.json L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L50-L50) `<module>`; [shipment_parcel.json L55–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L55-L55) `<module>`; [shipment_parcel.json L59–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L59-L62) `<module>`

---

<a id="e-stk-rcpt-dlv-923"></a>

### E-STK-RCPT-DLV-923 · Shipment Parcel · Float fields from length

`data-model` · trigger `validate` · applies to Shipment Parcel · confidence high

The Shipment Parcel schema assigns the `Float` field type to `length`, `width`, `height`, `weight`.

**Evidence** [shipment_parcel.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.py#L9-L9) `<module>`; [shipment_parcel.json L15–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L15-L40) `<module>`

---

<a id="e-stk-rcpt-dlv-924"></a>

### E-STK-RCPT-DLV-924 · Shipment Parcel · Int fields from count

`data-model` · trigger `validate` · applies to Shipment Parcel · confidence high

The Shipment Parcel schema assigns the `Int` field type to `count`.

**Evidence** [shipment_parcel.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.py#L9-L9) `<module>`; [shipment_parcel.json L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L41-L48) `<module>`

---

<a id="e-stk-rcpt-dlv-925"></a>

### E-STK-RCPT-DLV-925 · Shipment Parcel · reqd from weight

`data-model` · trigger `validate` · applies to Shipment Parcel · confidence high

The field definition for Shipment Parcel requires a value for `weight`, `count`.

**Conditions**

- The field definition for Shipment Parcel requires a value for `weight`, `count`.

**Evidence** [shipment_parcel.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.py#L9-L9) `<module>`; [shipment_parcel.json L33–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L33-L48) `<module>`

---

<a id="e-stk-rcpt-dlv-926"></a>

### E-STK-RCPT-DLV-926 · Shipment Parcel · declared decimal precision for weight

`data-model` · trigger `client` · applies to Shipment Parcel · confidence high

When constructing the Shipment Parcel form, use the declared decimal precision `1` for `weight`.

**Conditions**

- When constructing the Shipment Parcel form, use the declared decimal precision `1` for `weight`.

**Evidence** [shipment_parcel.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.py#L9-L9) `<module>`; [shipment_parcel.json L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L33-L40) `<module>`

---

<a id="e-stk-rcpt-dlv-927"></a>

### E-STK-RCPT-DLV-927 · Shipment Parcel · initial default for count

`defaulting` · trigger `client` · applies to Shipment Parcel · confidence high

When constructing the Shipment Parcel form, use the initial default `1` for `count`.

**Conditions**

- When constructing the Shipment Parcel form, use the initial default `1` for `count`.

**Evidence** [shipment_parcel.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.py#L9-L9) `<module>`; [shipment_parcel.json L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel/shipment_parcel.json#L41-L48) `<module>`

---

<a id="e-stk-rcpt-dlv-928"></a>

### E-STK-RCPT-DLV-928 · Shipment Parcel Template · identity and lifecycle

`naming` · trigger `before_insert` · applies to Shipment Parcel Template · confidence high

Shipment Parcel Template is an independent document. It has no independent submission stage. Name each record from `parcel_template_name`. Track changes to these records. The configured sort is `creation` in descending order.

**Edge cases**

- It has no independent submission stage.

**Evidence** [shipment_parcel_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L11-L11) `<module>`; [shipment_parcel_template.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L3-L3) `<module>`; [shipment_parcel_template.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L6-L6) `<module>`; [shipment_parcel_template.json L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L60-L60) `<module>`; [shipment_parcel_template.json L90–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L90-L93) `<module>`

---

<a id="e-stk-rcpt-dlv-929"></a>

### E-STK-RCPT-DLV-929 · Shipment Parcel Template · role grants for System Manager

`permission` · trigger `called-by:has_permission` · applies to Shipment Parcel Template · confidence high

At permission level 0, the Shipment Parcel Template definition grants `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `share`, `write` to the following roles. The roles are System Manager.

**Evidence** [shipment_parcel_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L11-L11) `<module>`; [shipment_parcel_template.json L62–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L62-L88) `<module>`

---

<a id="e-stk-rcpt-dlv-930"></a>

### E-STK-RCPT-DLV-930 · Shipment Parcel Template · role grants for Stock Manager

`permission` · trigger `called-by:has_permission` · applies to Shipment Parcel Template · confidence high

At permission level 0, the Shipment Parcel Template definition grants `create`, `delete`, `email`, `export`, `print`, `read`, `report`, `select`, `share`, `write` to the following roles. The roles are Stock Manager.

**Evidence** [shipment_parcel_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L11-L11) `<module>`; [shipment_parcel_template.json L62–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L62-L88) `<module>`

---

<a id="e-stk-rcpt-dlv-931"></a>

### E-STK-RCPT-DLV-931 · Shipment Parcel Template · Float fields from length

`data-model` · trigger `validate` · applies to Shipment Parcel Template · confidence high

The Shipment Parcel Template schema assigns the `Float` field type to `length`, `width`, `height`, `weight`.

**Evidence** [shipment_parcel_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L11-L11) `<module>`; [shipment_parcel_template.json L17–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L17-L45) `<module>`

---

<a id="e-stk-rcpt-dlv-932"></a>

### E-STK-RCPT-DLV-932 · Shipment Parcel Template · Data fields from parcel_template_name

`data-model` · trigger `validate` · applies to Shipment Parcel Template · confidence high

The Shipment Parcel Template schema assigns the `Data` field type to `parcel_template_name`.

**Evidence** [shipment_parcel_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L11-L11) `<module>`; [shipment_parcel_template.json L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L46-L53) `<module>`

---

<a id="e-stk-rcpt-dlv-933"></a>

### E-STK-RCPT-DLV-933 · Shipment Parcel Template · reqd from length

`data-model` · trigger `validate` · applies to Shipment Parcel Template · confidence high

The field definition for Shipment Parcel Template requires a value for `length`, `width`, `height`, `weight`, `parcel_template_name`.

**Conditions**

- The field definition for Shipment Parcel Template requires a value for `length`, `width`, `height`, `weight`, `parcel_template_name`.

**Evidence** [shipment_parcel_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L11-L11) `<module>`; [shipment_parcel_template.json L17–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L17-L53) `<module>`

---

<a id="e-stk-rcpt-dlv-934"></a>

### E-STK-RCPT-DLV-934 · Shipment Parcel Template · unique from parcel_template_name

`data-model` · trigger `validate` · applies to Shipment Parcel Template · confidence high

The field definition for Shipment Parcel Template requires unique values for `parcel_template_name`.

**Conditions**

- The field definition for Shipment Parcel Template requires unique values for `parcel_template_name`.

**Evidence** [shipment_parcel_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L11-L11) `<module>`; [shipment_parcel_template.json L46–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L46-L53) `<module>`

---

<a id="e-stk-rcpt-dlv-935"></a>

### E-STK-RCPT-DLV-935 · Shipment Parcel Template · declared decimal precision for weight

`data-model` · trigger `client` · applies to Shipment Parcel Template · confidence high

When constructing the Shipment Parcel Template form, use the declared decimal precision `1` for `weight`.

**Conditions**

- When constructing the Shipment Parcel Template form, use the declared decimal precision `1` for `weight`.

**Evidence** [shipment_parcel_template.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.py#L11-L11) `<module>`; [shipment_parcel_template.json L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/shipment_parcel_template/shipment_parcel_template.json#L38-L45) `<module>`

---

<a id="e-stk-rcpt-dlv-936"></a>

### E-STK-RCPT-DLV-936 · Repeated withdrawals

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Delivery Note, Purchase Receipt · confidence high

When checking the queue, load all active negative movements for the voucher type and name. A unique set of item and warehouse pairs with no repetition never requires a queue repost. With any repeated pair, require a repost if any consuming row has `stock_queue` different from the literal empty array string, even on another pair.

**Conditions**

- When checking the queue, load all active negative movements for the voucher type and name.
- A unique set of item and warehouse pairs with no repetition never requires a queue repost.
- With any repeated pair, require a repost if any consuming row has `stock_queue` different from the literal empty array string, even on another pair.

**Steps**

1. When checking the queue, load all active negative movements for the voucher type and name.
2. A unique set of item and warehouse pairs with no repetition never requires a queue repost.
3. With any repeated pair, require a repost if any consuming row has `stock_queue` different from the literal empty array string, even on another pair.

**Edge cases**

- When checking the queue, load all active negative movements for the voucher type and name.
- A unique set of item and warehouse pairs with no repetition never requires a queue repost.
- With any repeated pair, require a repost if any consuming row has `stock_queue` different from the literal empty array string, even on another pair.

**Evidence** [purchase_receipt.py L418–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L418-L418) `PurchaseReceipt.on_submit`; [delivery_note.py L538–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L538-L538) `DeliveryNote.on_submit`; [stock_controller.py L2453–2454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2454) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3076–3102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3076-L3102) `repost_required_for_queue`

---

<a id="e-stk-rcpt-dlv-937"></a>

### E-STK-RCPT-DLV-937 · Later stock movements

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Delivery Note, Purchase Receipt · confidence high

The locking check bypasses the request cache in both directions. Load voucher rows by type and name in creation order including cancellations and stop if empty. For any of their item and warehouse pairs count active rows per pair on other voucher names after the combined posting date and time. Include ties only for creation later than the voucher's earliest ledger creation when known. On MariaDB force the composite item, warehouse, posting timestamp and creation index and lock the results for update. Return the number of groups.

**Conditions**

- Load voucher rows by type and name in creation order including cancellations and stop if empty.
- For any of their item and warehouse pairs count active rows per pair on other voucher names after the combined posting date and time.
- Include ties only for creation later than the voucher's earliest ledger creation when known.
- On MariaDB force the composite item, warehouse, posting timestamp and creation index and lock the results for update.

**Steps**

1. The locking check bypasses the request cache in both directions.
2. Load voucher rows by type and name in creation order including cancellations and stop if empty.
3. For any of their item and warehouse pairs count active rows per pair on other voucher names after the combined posting date and time.
4. Include ties only for creation later than the voucher's earliest ledger creation when known.
5. On MariaDB force the composite item, warehouse, posting timestamp and creation index and lock the results for update.
6. Return the number of groups.

**Edge cases**

- Load voucher rows by type and name in creation order including cancellations and stop if empty.

**Evidence** [purchase_receipt.py L418–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L418-L418) `PurchaseReceipt.on_submit`; [delivery_note.py L538–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L538-L538) `DeliveryNote.on_submit`; [stock_controller.py L2453–2454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2454) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3197–3249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3197-L3249) `future_sle_exists`; [stock_controller.py L3280–3287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3280-L3287) `get_voucher_sle_creation`; [stock_controller.py L3290–3296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3290-L3296) `get_sle_entries_against_voucher`; [stock_controller.py L3299–3312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3299-L3312) `get_conditions_to_validate_future_sle`

---

<a id="e-stk-rcpt-dlv-938"></a>

### E-STK-RCPT-DLV-938 · Transaction repost records

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Delivery Note, Purchase Receipt · confidence high

In voucher mode save and submit a Repost Item Valuation based on Transaction with the supplied voucher context and flags. The fallback for forced submitted documents in item mode with no item requests submits a transaction request with company and posting date and time fetched from the voucher and `repost_only_accounting_ledgers` enabled. Both bypass link and permission checks.

**Conditions**

- In voucher mode save and submit a Repost Item Valuation based on Transaction with the supplied voucher context and flags.
- The fallback for forced submitted documents in item mode with no item requests submits a transaction request with company and posting date and time fetched from the voucher and `repost_only_accounting_ledgers` enabled.

**Steps**

1. In voucher mode save and submit a Repost Item Valuation based on Transaction with the supplied voucher context and flags.
2. The fallback for forced submitted documents in item mode with no item requests submits a transaction request with company and posting date and time fetched from the voucher and `repost_only_accounting_ledgers` enabled.
3. Both bypass link and permission checks.

**Edge cases**

- The fallback for forced submitted documents in item mode with no item requests submits a transaction request with company and posting date and time fetched from the voucher and `repost_only_accounting_ledgers` enabled.

**Evidence** [purchase_receipt.py L418–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L418-L418) `PurchaseReceipt.on_submit`; [delivery_note.py L538–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L538-L538) `DeliveryNote.on_submit`; [stock_controller.py L2453–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2465) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3315–3334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3315-L3334) `create_repost_item_valuation_entry`; [stock_controller.py L3387–3401](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3387-L3401) `create_accounting_repost_entry`

**Tests cited** `TestPurchaseReceipt.test_stock_receipt_cancel_still_queues_voucher_repost`

---

<a id="e-stk-rcpt-dlv-939"></a>

### E-STK-RCPT-DLV-939 · Item repost records

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Delivery Note, Purchase Receipt · confidence high

When item mode applies, group ledger rows for the voucher by item and warehouse ordered by creation without filtering cancellation. Read company and status from the voucher. Visit each pair once. For Standard Cost skip the pair unless a later qualifying Stock Reconciliation exists. Submit an Item and Warehouse valuation request per remaining pair carrying movement date and time, the zero-rate allowance defaulting false, landed cost context and unchanged-entry suppression. Ignore link and permission checks and return the created requests.

**Conditions**

- When item mode applies, group ledger rows for the voucher by item and warehouse ordered by creation without filtering cancellation.
- For Standard Cost skip the pair unless a later qualifying Stock Reconciliation exists.
- Ignore link and permission checks and return the created requests.

**Steps**

1. When item mode applies, group ledger rows for the voucher by item and warehouse ordered by creation without filtering cancellation.
2. Read company and status from the voucher.
3. Visit each pair once.
4. For Standard Cost skip the pair unless a later qualifying Stock Reconciliation exists.
5. Submit an Item and Warehouse valuation request per remaining pair carrying movement date and time, the zero-rate allowance defaulting false, landed cost context and unchanged-entry suppression.
6. Ignore link and permission checks and return the created requests.

**Edge cases**

- For Standard Cost skip the pair unless a later qualifying Stock Reconciliation exists.
- Submit an Item and Warehouse valuation request per remaining pair carrying movement date and time, the zero-rate allowance defaulting false, landed cost context and unchanged-entry suppression.

**Evidence** [purchase_receipt.py L418–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L418-L418) `PurchaseReceipt.on_submit`; [delivery_note.py L538–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L538-L538) `DeliveryNote.on_submit`; [stock_controller.py L2453–2465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2453-L2465) `StockController.repost_future_sle_and_gle`; [stock_controller.py L3337–3384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3337-L3384) `create_item_wise_repost_entries`; [stock_ledger.py L724–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L724-L742) `get_items_to_be_repost`

---

<a id="e-stk-rcpt-dlv-940"></a>

### E-STK-RCPT-DLV-940 · Reconciliation boundary

`automation` · trigger `called-by:StockController.repost_future_sle_and_gle` · applies to Delivery Note, Purchase Receipt · confidence high

For standard cost repost selection take the first active Stock Reconciliation for the same item and warehouse but a different voucher name. Sort by posting timestamp then creation and require a strictly later timestamp or a tie with later creation. With no creation accept an equal timestamp. On MariaDB use the composite time index and lock. If that first reconciliation is batch-specific, repeat restricted to unbatched rows or rows matching a current batch directly or through a reconciliation bundle in that warehouse. Current batches combine a populated direct batch and all populated bundle child batches, so without either only unbatched rows qualify.

**Conditions**

- For standard cost repost selection take the first active Stock Reconciliation for the same item and warehouse but a different voucher name.
- Sort by posting timestamp then creation and require a strictly later timestamp or a tie with later creation.
- With no creation accept an equal timestamp.
- If that first reconciliation is batch-specific, repeat restricted to unbatched rows or rows matching a current batch directly or through a reconciliation bundle in that warehouse.
- Current batches combine a populated direct batch and all populated bundle child batches, so without either only unbatched rows qualify.

**Steps**

1. For standard cost repost selection take the first active Stock Reconciliation for the same item and warehouse but a different voucher name.
2. Sort by posting timestamp then creation and require a strictly later timestamp or a tie with later creation.
3. With no creation accept an equal timestamp.
4. On MariaDB use the composite time index and lock.
5. If that first reconciliation is batch-specific, repeat restricted to unbatched rows or rows matching a current batch directly or through a reconciliation bundle in that warehouse.
6. Current batches combine a populated direct batch and all populated bundle child batches, so without either only unbatched rows qualify.

**Edge cases**

- With no creation accept an equal timestamp.

**Evidence** [purchase_receipt.py L418–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L418-L418) `PurchaseReceipt.on_submit`; [stock_controller.py L3364–3367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L3364-L3367) `create_item_wise_repost_entries`; [stock_ledger.py L3357–3370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3357-L3370) `get_next_reco_datetime_condition`; [stock_ledger.py L3373–3412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3373-L3412) `get_next_stock_reco`; [stock_ledger.py L3415–3416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3415-L3416) `is_batch_reco`; [stock_ledger.py L3419–3436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3419-L3436) `get_balance_setting_reco_condition`; [stock_ledger.py L3439–3450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger.py#L3439-L3450) `get_batches_of_entry`

---

<a id="e-stk-rcpt-dlv-941"></a>

### E-STK-RCPT-DLV-941 · Receipt return pricing lookup

`calculation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

When serial-specific valuation is not disabled, use the original voucher reference supplied or cached from this voucher. Seek `incoming_rate` on a stock ledger entry for that original number, type and item code, adding `purchase_receipt_item` as detail when present. Choose the return warehouse except when only rejected quantity exists, which selects `rejected_warehouse`. Restrict the query by that warehouse only if it occurs on the submitted original detail as accepted or rejected location. No explicit ordering or cancellation filter applies here. Missing price becomes zero.

**Conditions**

- When serial-specific valuation is not disabled, use the original voucher reference supplied or cached from this voucher.
- Seek `incoming_rate` on a stock ledger entry for that original number, type and item code, adding `purchase_receipt_item` as detail when present.
- Choose the return warehouse except when only rejected quantity exists, which selects `rejected_warehouse`.
- Restrict the query by that warehouse only if it occurs on the submitted original detail as accepted or rejected location.

**Steps**

1. When serial-specific valuation is not disabled, use the original voucher reference supplied or cached from this voucher.
2. Seek `incoming_rate` on a stock ledger entry for that original number, type and item code, adding `purchase_receipt_item` as detail when present.
3. Choose the return warehouse except when only rejected quantity exists, which selects `rejected_warehouse`.
4. Restrict the query by that warehouse only if it occurs on the submitted original detail as accepted or rejected location.
5. No explicit ordering or cancellation filter applies here.
6. Missing price becomes zero.

**Edge cases**

- No explicit ordering or cancellation filter applies here.
- Missing price becomes zero.

**Formula**

The outgoing rate is the numeric `incoming_rate` of the selected original movement.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1737–1752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1737-L1752) `BuyingController.update_stock_ledger`; [sales_and_purchase_return.py L1208–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1208-L1235) `get_rate_for_return`; [sales_and_purchase_return.py L1262–1266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1262-L1266) `get_rate_for_return`; [sales_and_purchase_return.py L1292–1299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1292-L1299) `get_rate_for_return`; [sales_and_purchase_return.py L1366–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1366-L1375) `get_return_against_item_fields`; [sales_and_purchase_return.py L1378–1415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1378-L1415) `get_filters`; [sales_and_purchase_return.py L1453–1467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1453-L1467) `get_warehouses_for_return`

**Tests cited** `TestPurchaseReceipt.test_purchase_return_rate_on_repost_ignores_the_rejected_warehouse`

---

<a id="e-stk-rcpt-dlv-942"></a>

### E-STK-RCPT-DLV-942 · Delivered component rate

`calculation` · trigger `called-by:get_rate_for_return` · applies to Packed Item · confidence high

For a linked Delivery Note or Sales Invoice return, use the supplied Packed Item or, without a supplied row, nonzero packed rows matching ledger detail and item plus bundle if populated, otherwise warehouse. Key absolute returned quantity or one by `return_against_packed_item`, with later duplicates replacing earlier entries. Join the referenced components to active original voucher movements by parent, parent detail, code and matching bundle or, for components without bundle, warehouse. With no references or no rates fall back to ordinary movement pricing. Otherwise weight by the returned quantities, counting missing rates as zero.

**Conditions**

- For a linked Delivery Note or Sales Invoice return, use the supplied Packed Item or, without a supplied row, nonzero packed rows matching ledger detail and item plus bundle if populated, otherwise warehouse.
- Key absolute returned quantity or one by `return_against_packed_item`, with later duplicates replacing earlier entries.
- Join the referenced components to active original voucher movements by parent, parent detail, code and matching bundle or, for components without bundle, warehouse.
- With no references or no rates fall back to ordinary movement pricing.
- Otherwise weight by the returned quantities, counting missing rates as zero.

**Steps**

1. For a linked Delivery Note or Sales Invoice return, use the supplied Packed Item or, without a supplied row, nonzero packed rows matching ledger detail and item plus bundle if populated, otherwise warehouse.
2. Key absolute returned quantity or one by `return_against_packed_item`, with later duplicates replacing earlier entries.
3. Join the referenced components to active original voucher movements by parent, parent detail, code and matching bundle or, for components without bundle, warehouse.
4. With no references or no rates fall back to ordinary movement pricing.
5. Otherwise weight by the returned quantities, counting missing rates as zero.

**Edge cases**

- For a linked Delivery Note or Sales Invoice return, use the supplied Packed Item or, without a supplied row, nonzero packed rows matching ledger detail and item plus bundle if populated, otherwise warehouse.
- With no references or no rates fall back to ordinary movement pricing.
- Otherwise weight by the returned quantities, counting missing rates as zero.

**Formula**

Divide the sum of weights times absolute stock value difference per actual unit by total weight. A zero actual quantity gives a null unit price.

**Evidence** [packed_item.py L340–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packed_item/packed_item.py#L340-L344) `get_location_filters`; [sales_and_purchase_return.py L1262–1266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1262-L1266) `get_rate_for_return`; [sales_and_purchase_return.py L1295–1309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1295-L1309) `get_rate_for_returned_packed_item`; [sales_and_purchase_return.py L1312–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1312-L1334) `get_returned_qty_by_delivered_packed_item`; [sales_and_purchase_return.py L1337–1363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/sales_and_purchase_return.py#L1337-L1363) `get_delivered_packed_item_rates`

**Tests cited** `TestPackedItem.test_reposting_packed_items`, `TestPackedItem.test_returning_partial_bundles`

---

<a id="e-stk-rcpt-dlv-943"></a>

### E-STK-RCPT-DLV-943 · Packing company access

`permission` · trigger `called-by:has_permission` · applies to Packing Slip · confidence high

If the supplied or session user has no applicable Company restrictions, this hook imposes none. Otherwise exclude slips linked to delivery notes with populated companies outside the allowed set in both list filters and record checks. Missing or blank links and blank companies pass. For write, submit and cancel of a named saved slip check both the proposed and stored delivery links.

**Conditions**

- If the supplied or session user has no applicable Company restrictions, this hook imposes none.
- Otherwise exclude slips linked to delivery notes with populated companies outside the allowed set in both list filters and record checks.
- For write, submit and cancel of a named saved slip check both the proposed and stored delivery links.

**Refused when**

- A disallowed company on either checked link denies the requested access.

**Edge cases**

- If the supplied or session user has no applicable Company restrictions, this hook imposes none.
- Otherwise exclude slips linked to delivery notes with populated companies outside the allowed set in both list filters and record checks.
- Missing or blank links and blank companies pass.

**Evidence** [packing_slip.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/packing_slip/packing_slip.py#L12-L12) `<module>`; [hooks.py L363–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L363-L363) `<module>`; [hooks.py L384–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L384-L384) `<module>`; [linked_company_permission.py L27–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L27-L47) `<module>`; [linked_company_permission.py L50–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L50-L61) `get_permission_query_conditions`; [linked_company_permission.py L63–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L63-L76) `has_permission`; [linked_company_permission.py L78–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L78-L93) `get_linked_documents`; [linked_company_permission.py L95–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L95-L98) `is_other_company`; [linked_company_permission.py L100–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/linked_company_permission.py#L100-L110) `get_link_criterion`; [company_restriction.py L63–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L63-L69) `get_allowed_companies`

---

<a id="e-stk-rcpt-dlv-944"></a>

### E-STK-RCPT-DLV-944 · Customer shipments portal

`permission` · trigger `called-by:has_website_permission` · applies to Delivery Note · confidence high

The Customer menu route /shipments resolves to Delivery Note. A named route opens the order view with that type and a Shipments parent. Require a Customer or Supplier role for this website permission path. Resolve Portal User parents by user and parent type. For a customer-bearing document without supplier, require a record matching both name and a linked customer. The website check otherwise denies access for this document.

**Conditions**

- A named route opens the order view with that type and a Shipments parent.
- Require a Customer or Supplier role for this website permission path.
- For a customer-bearing document without supplier, require a record matching both name and a linked customer.
- The website check otherwise denies access for this document.

**Refused when**

- No portal role or no matching customer denies this website permission path.

**Edge cases**

- The website check otherwise denies access for this document.

**Evidence** [delivery_note.py L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L29-L29) `<module>`; [hooks.py L223–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L223-L231) `<module>`; [hooks.py L318–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L318-L323) `<module>`; [hooks.py L400–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L400-L400) `<module>`; [website_list_for_contact.py L286–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L286-L305) `get_customers_suppliers`; [website_list_for_contact.py L308–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L308-L316) `get_parents_for_user`; [website_list_for_contact.py L319–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L319-L334) `has_website_permission`; [website_list_for_contact.py L337–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L337-L344) `get_customer_filter`; [website_list_for_contact.py L347–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L347-L351) `get_customer_field_name`

---

<a id="e-stk-rcpt-dlv-945"></a>

### E-STK-RCPT-DLV-945 · Render transaction terms

`defaulting` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

After controller validation, new records lacking both template and terms take the company's selling default for Delivery Note or buying default for Purchase Receipt only when enabled, applicable and readable. Without a readable template leave text alone. If the selected template changed and the saved text still matches, clear that stale text. Only render missing text using the template and current document data. Preserve edited nonempty text.

**Conditions**

- After controller validation, new records lacking both template and terms take the company's selling default for Delivery Note or buying default for Purchase Receipt only when enabled, applicable and readable.
- Without a readable template leave text alone.
- If the selected template changed and the saved text still matches, clear that stale text.
- Only render missing text using the template and current document data.

**Steps**

1. After controller validation, new records lacking both template and terms take the company's selling default for Delivery Note or buying default for Purchase Receipt only when enabled, applicable and readable.
2. Without a readable template leave text alone.
3. If the selected template changed and the saved text still matches, clear that stale text.
4. Only render missing text using the template and current document data.
5. Preserve edited nonempty text.

**Refused when**

- A template or type error while rendering during validation identifies the failing template and cause and stops validation.

**Edge cases**

- Only render missing text using the template and current document data.

**Evidence** [delivery_note.py L314–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L314-L314) `DeliveryNote.validate`; [purchase_receipt.py L287–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L287-L287) `PurchaseReceipt.validate`; [hooks.py L513–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L513-L527) `<module>`; [terms_and_conditions.py L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L201-L213) `get_default_terms`; [terms_and_conditions.py L216–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L216-L224) `set_terms`; [terms_and_conditions.py L227–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L227-L232) `clear_stale_terms`; [terms_and_conditions.py L244–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L244-L263) `get_terms_module`; [accounts_controller.py L915–935](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L915-L935) `AccountsController.set_missing_terms`

---

<a id="e-stk-rcpt-dlv-946"></a>

### E-STK-RCPT-DLV-946 · Posting timestamp

`defaulting` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

When importing or restoring a transaction with a posting date, enable `set_posting_time`. With that flag off overwrite date and time from the same current timestamp down to microseconds. With it on keep the supplied date and check any populated time for parseability. An empty time skips the parse.

**Conditions**

- When importing or restoring a transaction with a posting date, enable `set_posting_time`.
- With that flag off overwrite date and time from the same current timestamp down to microseconds.
- With it on keep the supplied date and check any populated time for parseability.

**Steps**

1. When importing or restoring a transaction with a posting date, enable `set_posting_time`.
2. With that flag off overwrite date and time from the same current timestamp down to microseconds.
3. With it on keep the supplied date and check any populated time for parseability.
4. An empty time skips the parse.

**Refused when**

- A time that raises a value conversion error blocks validation as an invalid posting time.

**Edge cases**

- An empty time skips the parse.

**Evidence** [delivery_note.py L315–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L315-L315) `DeliveryNote.validate`; [purchase_receipt.py L288–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L288-L288) `PurchaseReceipt.validate`; [transaction_base.py L37–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L37-L50) `TransactionBase.validate_posting_time`

---

<a id="e-stk-rcpt-dlv-947"></a>

### E-STK-RCPT-DLV-947 · Previous references

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Collect populated item references per configured source type, deduplicating header and child identifiers for lookup. Fetch the comparison fields by name without a status filter and retain the first result per name. Compare headers once and every referenced line separately, even for repeated identifiers. Ignore null and empty prior values. On returns omit unit and conversion factor. Cast each prior value to the destination field type before requiring equality.

**Conditions**

- Collect populated item references per configured source type, deduplicating header and child identifiers for lookup.
- Fetch the comparison fields by name without a status filter and retain the first result per name.
- Compare headers once and every referenced line separately, even for repeated identifiers.
- Ignore null and empty prior values.
- Cast each prior value to the destination field type before requiring equality.

**Refused when**

- An unresolved reference stops processing and identifies its document type and name.
- A different value stops processing with the field and expected value, including row index for child fields.

**Edge cases**

- Ignore null and empty prior values.

**Evidence** [delivery_note.py L368–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L368-L402) `DeliveryNote.validate_with_previous_doc`; [purchase_receipt.py L345–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L345-L359) `PurchaseReceipt.validate_with_previous_doc`; [transaction_base.py L108–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L122) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L125–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L125-L136) `TransactionBase.validate_with_previous_doc`; [transaction_base.py L138–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L138-L145) `TransactionBase.compare_values`; [transaction_base.py L146–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L146-L155) `TransactionBase.compare_prev_doc_values`; [transaction_base.py L157–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L157-L168) `TransactionBase.get_prev_doc_reference_details`; [document.py L2016–2046](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2016-L2046) `Document.validate_value`

**Tests cited** `TestDeliveryNote.test_sales_order_reference_validation`

---

<a id="e-stk-rcpt-dlv-948"></a>

### E-STK-RCPT-DLV-948 · Source rate tolerance and disclosure

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

Only for nonreturns with the corresponding rate check enabled and outside internal transfers, load referenced detail names, rates and parents by name for each source type. Round the row rate minus source rate to the destination rate precision before taking the absolute value. Differences below 0.01 pass. For Stop collect all mismatches unless the session has the override role. Any other action warns in orange per mismatch. Show both rates only to a user with permission on the parent of the source detail.

**Conditions**

- Only for nonreturns with the corresponding rate check enabled and outside internal transfers, load referenced detail names, rates and parents by name for each source type.
- Round the row rate minus source rate to the destination rate precision before taking the absolute value.
- For Stop collect all mismatches unless the session has the override role.
- Show both rates only to a user with permission on the parent of the source detail.

**Settings**

- Buying Settings and Selling Settings `maintain_same_rate_action` and `role_to_override_stop_action` govern the respective purchase and sale checks. The schema defaults `maintain_same_rate_action` to Stop. The schema declares no explicit default for `role_to_override_stop_action`.

**Refused when**

- Under Stop without the override role, reject all accumulated mismatches together and identify each row and reference.

**Evidence** [delivery_note.py L404–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L404-L413) `DeliveryNote.validate_with_previous_doc`; [purchase_receipt.py L361–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L361-L364) `PurchaseReceipt.validate_with_previous_doc`; [transaction_base.py L170–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L170-L211) `TransactionBase.validate_rate_with_reference_doc`; [transaction_base.py L213–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L213-L219) `TransactionBase.get_rate_mismatch_message`; [transaction_base.py L221–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L221-L227) `TransactionBase.get_reference_rows`; [get_item_details.py L240–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L240-L241) `has_source_doc_permission`; [selling_settings.json L172–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L172-L180) `<module>`; [selling_settings.json L181–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/selling_settings/selling_settings.json#L181-L187) `<module>`; [buying_settings.json L123–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L123-L132) `<module>`; [buying_settings.json L133–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L133-L139) `<module>`

**Tests cited** `TestDeliveryNote.test_maintain_same_rate_for_inter_company_customer`, `TestPurchaseReceipt.test_maintain_same_rate_for_inter_company_supplier`, `TestPurchaseReceipt.test_maintain_same_rate_error_hides_rate_of_unreadable_order`

---

<a id="e-stk-rcpt-dlv-949"></a>

### E-STK-RCPT-DLV-949 · Held or closed orders

`validation` · trigger `validate` · applies to Delivery Note, Purchase Receipt · confidence high

During validation and cancellation skip this order status check on returns. Otherwise read statuses for distinct populated order references from the item table in one query. In first occurrence order collect each Closed or On Hold order once. Missing results do not match either state.

**Conditions**

- During validation and cancellation skip this order status check on returns.
- Otherwise read statuses for distinct populated order references from the item table in one query.

**Refused when**

- Refuse the operation with a combined list of the offending order types, names and statuses when any qualify.

**Edge cases**

- During validation and cancellation skip this order status check on returns.
- Otherwise read statuses for distinct populated order references from the item table in one query.
- Missing results do not match either state.

**Evidence** [delivery_note.py L322–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L322-L322) `DeliveryNote.validate`; [delivery_note.py L544–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L544-L544) `DeliveryNote.on_cancel`; [purchase_receipt.py L302–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L302-L302) `PurchaseReceipt.validate`; [purchase_receipt.py L425–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L425-L425) `PurchaseReceipt.on_cancel`; [selling_controller.py L656–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L656-L659) `SellingController.check_sales_order_on_hold_or_close`; [buying_controller.py L1848–1854](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1848-L1854) `BuyingController.check_purchase_order_on_hold_or_close`; [stock_controller.py L2859–2894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L2859-L2894) `StockController.check_for_on_hold_or_closed_status`

---

<a id="e-stk-rcpt-dlv-950"></a>

### E-STK-RCPT-DLV-950 · Refresh sales order reservations

`automation` · trigger `called-by:SellingController.update_stock_ledger` · applies to Delivery Note · confidence high

Before building stock movements, group delivery details with both `so_detail` and `against_sales_order` by that order and lazily fetch each order. For each eligible order request a reserved quantity refresh for the grouped detail list. A return can pass the Closed check. Rows missing either reference do not enter this refresh.

**Conditions**

- Before building stock movements, group delivery details with both `so_detail` and `against_sales_order` by that order and lazily fetch each order.
- For each eligible order request a reserved quantity refresh for the grouped detail list.

**Steps**

1. Before building stock movements, group delivery details with both `so_detail` and `against_sales_order` by that order and lazily fetch each order.
2. For each eligible order request a reserved quantity refresh for the grouped detail list.
3. A return can pass the Closed check.
4. Rows missing either reference do not enter this refresh.

**Refused when**

- A cancelled sales order or a closed order on an ordinary delivery prevents refreshing its stock and identifies the order.

**Edge cases**

- Rows missing either reference do not enter this refresh.

**Evidence** [delivery_note.py L535–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.py#L535-L535) `DeliveryNote.on_submit`; [selling_controller.py L862–864](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L862-L864) `SellingController.update_stock_ledger`; [selling_controller.py L661–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L661-L682) `SellingController.update_reserved_qty`

**Tests cited** `TestDeliveryNote.test_reserve_qty_on_sales_return`, `TestDeliveryNote.test_dont_reserve_qty_on_sales_return`

---

<a id="e-stk-rcpt-dlv-951"></a>

### E-STK-RCPT-DLV-951 · Refresh purchase commitments

`automation` · trigger `called-by:BuyingController.update_stock_ledger` · applies to Purchase Receipt · confidence high

Before posting stock, group receipt rows with a purchase order by its name and append the supplied order detail even if blank. Load each referenced order lazily and refresh ordered quantities for its collected details. Only for `is_old_subcontracting_flow` also refresh that order's subcontract reservation.

**Conditions**

- Before posting stock, group receipt rows with a purchase order by its name and append the supplied order detail even if blank.
- Load each referenced order lazily and refresh ordered quantities for its collected details.
- Only for `is_old_subcontracting_flow` also refresh that order's subcontract reservation.

**Steps**

1. Before posting stock, group receipt rows with a purchase order by its name and append the supplied order detail even if blank.
2. Load each referenced order lazily and refresh ordered quantities for its collected details.
3. Only for `is_old_subcontracting_flow` also refresh that order's subcontract reservation.

**Refused when**

- Reject a cancelled order on any receipt and a closed order on an ordinary receipt, identifying the affected purchase order.

**Edge cases**

- Before posting stock, group receipt rows with a purchase order by its name and append the supplied order detail even if blank.

**Evidence** [purchase_receipt.py L416–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L416-L416) `PurchaseReceipt.on_submit`; [buying_controller.py L1679–1680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1679-L1680) `BuyingController.update_stock_ledger`; [buying_controller.py L1856–1880](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1856-L1880) `BuyingController.update_ordered_and_reserved_qty`

---

<a id="e-stk-rcpt-dlv-952"></a>

### E-STK-RCPT-DLV-952 · Supplier stock snapshot

`defaulting` · trigger `validate` · applies to Purchase Receipt · confidence high

When a supplier warehouse and supplied materials are both present, require its populated company to match the receipt. For each supplied row look up Bin by raw material code and supplier warehouse and assign the numeric actual balance to `current_stock`. A missing balance becomes zero. Without the warehouse leave the snapshot unchanged.

**Conditions**

- When a supplier warehouse and supplied materials are both present, require its populated company to match the receipt.
- For each supplied row look up Bin by raw material code and supplier warehouse and assign the numeric actual balance to `current_stock`.
- Without the warehouse leave the snapshot unchanged.

**Steps**

1. When a supplier warehouse and supplied materials are both present, require its populated company to match the receipt.
2. For each supplied row look up Bin by raw material code and supplier warehouse and assign the numeric actual balance to `current_stock`.
3. A missing balance becomes zero.
4. Without the warehouse leave the snapshot unchanged.

**Refused when**

- A different warehouse company prevents validation and identifies the warehouse and required company.

**Edge cases**

- A missing balance becomes zero.
- Without the warehouse leave the snapshot unchanged.

**Evidence** [purchase_receipt.py L310–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L310-L310) `PurchaseReceipt.validate`; [subcontracting_controller.py L1934–1946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1934-L1946) `SubcontractingController.get_current_stock`; [utils.py L644–650](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L644-L650) `validate_warehouse_company`

---
