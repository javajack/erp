---
title: "E-SUBCON: rules 001 to 120"
description: "Rule catalogue for Subcontracting, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [Subcontracting](/kb/inventory/e-subcon/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-subcon-001"></a>

### E-SUBCON-001 · Subcontracting BOM fields from is_active to finished_good_uom

`data-model` · trigger `validate` · applies to Subcontracting BOM · confidence high

The Subcontracting BOM definition declares these fields. `is_active` is a yes/no flag; it is defaulting to on (1). `finished_good` is a link to Item; it is mandatory, settable only once. `finished_good_qty` is a decimal number; it is mandatory, not allowed to be negative, defaulting to 1. `finished_good_bom` is a link to BOM; it is mandatory, filled from `finished_good.default_bom` only when empty. `service_item` is a link to Item; it is mandatory. `service_item_qty` is a decimal number; it is mandatory, not allowed to be negative, defaulting to 1. `service_item_uom` is a link to UOM; it is mandatory, filled from `service_item.stock_uom` only when empty. `conversion_factor` is a decimal number; it is read-only, kept to 9 decimals. `finished_good_uom` is a link to UOM; it is read-only, filled from `finished_good.stock_uom`.

**Evidence** [subcontracting_bom.json L27–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.json#L27-L125) `<module>`; [subcontracting_bom.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L13-L13) `<module>`

---

<a id="e-subcon-002"></a>

### E-SUBCON-002 · Subcontracting BOM document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting BOM · confidence high

Subcontracting BOM is a standalone document type. It is not submittable. Record names follow the pattern `format:SB-{####}`. Changes are tracked as versions. Records may be renamed. It is editable directly in a grid. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_bom.json L3–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.json#L3-L138) `<module>`; [subcontracting_bom.json L198–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.json#L198-L201) `<module>`; [subcontracting_bom.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L13-L13) `<module>`

---

<a id="e-subcon-003"></a>

### E-SUBCON-003 · Subcontracting BOM role permissions

`permission` · trigger `validate` · applies to Subcontracting BOM · confidence high

The Subcontracting BOM definition grants these rights by role. System Manager: create, delete, email, export, print, read, report, share, write; Purchase Manager: create, delete, email, export, print, read, report, share, write; Manufacturing Manager: create, delete, email, export, print, read, report, share, write; Purchase User: read, report; Stock Manager: read, report; Stock User: read, report; Manufacturing User: read, report. Roles not listed get no rights from the definition.

**Evidence** [subcontracting_bom.json L140–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.json#L140-L197) `<module>`; [subcontracting_bom.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L13-L13) `<module>`

---

<a id="e-subcon-004"></a>

### E-SUBCON-004 · Subcontracting Inward Order fields from title to status

`data-model` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

The Subcontracting Inward Order definition declares these fields. `title` is a short text; it is not copied to duplicates, editable after submission. `naming_series` is a selection among SCI-ORD-.YYYY.-; it is mandatory, not copied to duplicates, settable only once. `sales_order` is a link to Sales Order; it is mandatory. `customer` is a link to Customer; it is mandatory, read-only. `customer_name` is a short text; it is mandatory, read-only, filled from `customer.customer_name`. `company` is a link to Company; it is mandatory. `transaction_date` is a date; it is mandatory, defaulting to Today, filled from `sales_order.transaction_date` only when empty. `amended_from` is a link to Subcontracting Inward Order; it is read-only, not copied to duplicates. `items` is a child table of Subcontracting Inward Order Item rows; it is mandatory, shown only when `sales_order` is set. `service_items` is a child table of Subcontracting Inward Order Service Item rows; it is mandatory, read-only. `received_items` is a child table of Subcontracting Inward Order Received Item rows; it is read-only, not copied to duplicates. `status` is a selection among Draft, Open, Ongoing, Produced, Delivered, Returned, Cancelled, Closed; it is mandatory, read-only, not copied to duplicates, defaulting to Draft. `company` is prefilled with the value last selected, and `amended_from` ignores user permissions.

**Evidence** [subcontracting_inward_order.json L45–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L45-L187) `<module>`; [subcontracting_inward_order.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L19-L19) `<module>`; [subcontracting_inward_order.json L99–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L99-L108) `<module>`; [subcontracting_inward_order.json L120–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L120-L129) `<module>`

---

<a id="e-subcon-005"></a>

### E-SUBCON-005 · Subcontracting Inward Order fields from per_delivered to secondary_items

`data-model` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

The Subcontracting Inward Order definition declares these fields. `per_delivered` is a percentage; it is read-only, not copied to duplicates, shown only after the record is first saved. `per_produced` is a percentage; it is read-only, not copied to duplicates, shown only after the record is first saved. `per_process_loss` is a percentage; it is read-only, not copied to duplicates, shown only after the record is first saved. `set_delivery_warehouse` is a link to Warehouse; it is not copied to duplicates. `customer_warehouse` is a link to Warehouse; it is mandatory. `per_returned` is a percentage; it is read-only, not copied to duplicates. `per_raw_material_returned` is a percentage; it is read-only, not copied to duplicates. `per_raw_material_received` is a percentage; it is read-only, not copied to duplicates, shown only after the record is first saved. `currency` is a link to Currency; it is read-only, hidden, filled from `customer.default_currency`. `secondary_items` is a child table of Subcontracting Inward Order Secondary Item rows; it is not copied to duplicates.

**Evidence** [subcontracting_inward_order.json L192–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L192-L301) `<module>`; [subcontracting_inward_order.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L19-L19) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-006"></a>

### E-SUBCON-006 · Subcontracting Inward Order: conditional section raw_materials_received_section

`data-model` · trigger `client` · applies to Subcontracting Inward Order · confidence high

The section or tab `raw_materials_received_section` of Subcontracting Inward Order is shown only when `received_items` has rows. The section can also be collapsed or expanded on the form according to whether `received_items` has rows.

**Evidence** [subcontracting_inward_order.json L153–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L153-L160) `<module>`; [subcontracting_inward_order.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L19-L19) `<module>`; [subcontracting_inward_order.json L153–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L153-L160) `<module>`

---

<a id="e-subcon-007"></a>

### E-SUBCON-007 · Subcontracting Inward Order: conditional section scrap_items_generated_section

`data-model` · trigger `client` · applies to Subcontracting Inward Order · confidence high

The section or tab `scrap_items_generated_section` of Subcontracting Inward Order is shown only when `secondary_items` has rows.

**Evidence** [subcontracting_inward_order.json L252–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L252-L257) `<module>`; [subcontracting_inward_order.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L19-L19) `<module>`

---

<a id="e-subcon-008"></a>

### E-SUBCON-008 · Subcontracting Inward Order document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

Subcontracting Inward Order is a standalone document type. It is submittable: records go from draft to submitted and can then be cancelled. Record names come from the series chosen in `naming_series`. Its title is taken from `customer_name`. Link searches also use `status`, `transaction_date`, `customer`. Activity is also shown on the record in `customer`. Changes are tracked as versions. Records may be bulk imported. It can repeat automatically. Lists sort by `creation` descending by default. Records are included in global search by name.

**Evidence** [subcontracting_inward_order.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L3-L5) `<module>`; [subcontracting_inward_order.json L306–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L306-L372) `<module>`; [subcontracting_inward_order.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L19-L19) `<module>`; [subcontracting_inward_order.json L366–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L366-L366) `<module>`

---

<a id="e-subcon-009"></a>

### E-SUBCON-009 · Subcontracting Inward Order role permissions

`permission` · trigger `validate` · applies to Subcontracting Inward Order · confidence high

The Subcontracting Inward Order definition grants these rights by role. Stock User: email, export, print, read, report, share; Sales Manager: cancel, create, delete, email, export, print, read, report, share, submit, write; Sales User: cancel, create, delete, email, export, print, read, report, share, submit, write; Sales Manager (permission level 1): email, export, print, read, report, share, write. Roles not listed get no rights from the definition. No field of the definition is at permission level 1, so the level 1 grant opens no additional field.

**Evidence** [subcontracting_inward_order.json L314–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L314-L363) `<module>`; [subcontracting_inward_order.py L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L19-L19) `<module>`

---

<a id="e-subcon-010"></a>

### E-SUBCON-010 · Subcontracting Inward Order Item fields from item_code to produced_qty

`data-model` · trigger `validate` · applies to Subcontracting Inward Order Item · confidence high

The Subcontracting Inward Order Item definition declares these fields. `item_code` is a link to Item; it is mandatory, read-only. `item_name` is a short text; it is mandatory, read-only, filled from `item_code.item_name` only when empty. `qty` is a decimal number; it is mandatory, not allowed to be negative, defaulting to 1. `stock_uom` is a link to UOM; it is mandatory, read-only. `conversion_factor` is a decimal number; it is read-only, hidden, defaulting to 1, kept to 9 decimals. `bom` is a link to BOM; it is mandatory, filled from `item_code.default_bom` only when empty, shown only when `item_code` is set. `include_exploded_items` is a yes/no flag; it is defaulting to off (0). `delivered_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0. `returned_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0. `sales_order_item` is a short text; it is read-only, hidden, not copied to duplicates. `subcontracting_conversion_factor` is a decimal number; it is read-only, hidden. `produced_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0.

**Evidence** [subcontracting_inward_order_item.json L29–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.json#L29-L159) `<module>`; [subcontracting_inward_order_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.py#L9-L9) `<module>`

---

<a id="e-subcon-011"></a>

### E-SUBCON-011 · Subcontracting Inward Order Item fields from process_loss_qty to delivery_warehouse

`data-model` · trigger `validate` · applies to Subcontracting Inward Order Item · confidence high

The Subcontracting Inward Order Item definition declares these fields. `process_loss_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0. `delivery_warehouse` is a link to Warehouse; it is mandatory, not copied to duplicates.

**Evidence** [subcontracting_inward_order_item.json L160–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.json#L160-L183) `<module>`; [subcontracting_inward_order_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.py#L9-L9) `<module>`

---

<a id="e-subcon-012"></a>

### E-SUBCON-012 · Subcontracting Inward Order Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Inward Order Item · confidence high

Subcontracting Inward Order Item is a child table that exists only as rows of a parent document. Row names are random hashes. Its title is taken from `item_code`. Link searches also use `item_name`. Changes are tracked as versions. It has a quick entry form. It is editable directly in a grid. Lists sort by `creation` descending by default. Links to a row show its title field.

**Evidence** [subcontracting_inward_order_item.json L3–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.json#L3-L7) `<module>`; [subcontracting_inward_order_item.json L188–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.json#L188-L205) `<module>`; [subcontracting_inward_order_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.py#L9-L9) `<module>`; [subcontracting_inward_order_item.json L200–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_item/subcontracting_inward_order_item.json#L200-L200) `<module>`

---

<a id="e-subcon-013"></a>

### E-SUBCON-013 · Subcontracting Inward Order Received Item fields from main_item_code to warehouse

`data-model` · trigger `validate` · applies to Subcontracting Inward Order Received Item · confidence high

The Subcontracting Inward Order Received Item definition declares these fields. `main_item_code` is a link to Item; it is mandatory, read-only. `rm_item_code` is a link to Item; it is mandatory, read-only. `stock_uom` is a link to UOM; it is mandatory, read-only. `bom_detail_no` is a short text; it is read-only. `reference_name` is a short text; it is mandatory, read-only. `required_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0, shown only when `required_qty` is non-zero. `received_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0, shown when `is_customer_provided_item` is on. `consumed_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0. `returned_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0, shown when `is_customer_provided_item` is on. `work_order_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0, shown unless the row is an additional item that is not customer provided (`is_customer_provided_item` off and `is_additional_item` on). `is_customer_provided_item` is a yes/no flag; it is mandatory, read-only, defaulting to off (0). `warehouse` is a link to Warehouse; it is read-only, not copied to duplicates.

**Evidence** [subcontracting_inward_order_received_item.json L30–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.json#L30-L158) `<module>`; [subcontracting_inward_order_received_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.py#L8-L8) `<module>`

---

<a id="e-subcon-014"></a>

### E-SUBCON-014 · Subcontracting Inward Order Received Item fields from billed_qty to rate

`data-model` · trigger `validate` · applies to Subcontracting Inward Order Received Item · confidence high

The Subcontracting Inward Order Received Item definition declares these fields. `billed_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0, shown when `is_customer_provided_item` is off. `is_additional_item` is a yes/no flag; it is read-only, defaulting to off (0). `rate` is a money amount in the company `default_currency`; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0, mandatory when `is_customer_provided_item` is on, read-only when `is_customer_provided_item` is on.

**Evidence** [subcontracting_inward_order_received_item.json L159–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.json#L159-L192) `<module>`; [subcontracting_inward_order_received_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.py#L8-L8) `<module>`

---

<a id="e-subcon-015"></a>

### E-SUBCON-015 · Subcontracting Inward Order Received Item: conditional section section_break_yhve

`data-model` · trigger `client` · applies to Subcontracting Inward Order Received Item · confidence high

The section or tab `section_break_yhve` of Subcontracting Inward Order Received Item is shown when `is_customer_provided_item` is on. The section holds the field `rate`, so the rate is visible only for customer provided material.

**Evidence** [subcontracting_inward_order_received_item.json L176–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.json#L176-L180) `<module>`; [subcontracting_inward_order_received_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.py#L8-L8) `<module>`; [subcontracting_inward_order_received_item.json L7–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.json#L7-L28) `<module>`; [subcontracting_inward_order_received_item.json L176–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.json#L176-L180) `<module>`; [subcontracting_inward_order_received_item.json L181–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.json#L181-L192) `<module>`

---

<a id="e-subcon-016"></a>

### E-SUBCON-016 · Subcontracting Inward Order Received Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Inward Order Received Item · confidence high

Subcontracting Inward Order Received Item is a child table that exists only as rows of a parent document. It is editable directly in a grid. The form toolbar is hidden. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_inward_order_received_item.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.json#L5-L5) `<module>`; [subcontracting_inward_order_received_item.json L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.json#L195-L207) `<module>`; [subcontracting_inward_order_received_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_received_item/subcontracting_inward_order_received_item.py#L8-L8) `<module>`

---

<a id="e-subcon-017"></a>

### E-SUBCON-017 · Subcontracting Inward Order Secondary Item fields from item_code to secondary_item_type

`data-model` · trigger `validate` · applies to Subcontracting Inward Order Secondary Item · confidence high

The Subcontracting Inward Order Secondary Item definition declares these fields. `item_code` is a link to Item; it is mandatory, read-only. `stock_uom` is a link to UOM; it is mandatory, read-only. `reference_name` is a short text; it is mandatory, read-only. `produced_qty` is a decimal number; it is mandatory, not allowed to be negative, defaulting to 0. `delivered_qty` is a decimal number; it is mandatory, not allowed to be negative, defaulting to 0. `fg_item_code` is a link to Item; it is mandatory, read-only. `warehouse` is a link to Warehouse; it is mandatory, read-only. `secondary_item_type` is a selection among Co-Product, By-Product, Scrap, Additional Finished Good; it is mandatory, read-only, not copied to duplicates.

**Evidence** [subcontracting_inward_order_secondary_item.json L24–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_secondary_item/subcontracting_inward_order_secondary_item.json#L24-L107) `<module>`; [subcontracting_inward_order_secondary_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_secondary_item/subcontracting_inward_order_secondary_item.py#L8-L8) `<module>`

---

<a id="e-subcon-018"></a>

### E-SUBCON-018 · Subcontracting Inward Order Secondary Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Inward Order Secondary Item · confidence high

Subcontracting Inward Order Secondary Item is a child table that exists only as rows of a parent document. Records may be renamed. It is editable directly in a grid. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_inward_order_secondary_item.json L3–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_secondary_item/subcontracting_inward_order_secondary_item.json#L3-L125) `<module>`; [subcontracting_inward_order_secondary_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_secondary_item/subcontracting_inward_order_secondary_item.py#L8-L8) `<module>`

---

<a id="e-subcon-019"></a>

### E-SUBCON-019 · Subcontracting Inward Order Service Item fields from item_code to uom

`data-model` · trigger `validate` · applies to Subcontracting Inward Order Service Item · confidence high

The Subcontracting Inward Order Service Item definition declares these fields. `item_code` is a link to Item; it is mandatory. `item_name` is a short text; it is mandatory, filled from `item_code.item_name`. `qty` is a decimal number; it is mandatory. `rate` is a money amount in the currency held in `currency`; it is mandatory, filled from `item_code.standard_rate` only when empty. `amount` is a money amount in the currency held in `currency`; it is mandatory, read-only. `fg_item` is a link to Item; it is mandatory. `fg_item_qty` is a decimal number; it is mandatory, defaulting to 1. `sales_order_item` is a short text; it is read-only, hidden. `uom` is a link to UOM; it is mandatory, read-only. The row definition itself has no field called `currency`, which `rate` and `amount` name as their currency.

**Open questions**

- Which currency the framework resolves for rate and amount when the row has no field named currency (the parent has a hidden currency field) is not shown by this code.

**Evidence** [subcontracting_inward_order_service_item.json L25–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_service_item/subcontracting_inward_order_service_item.json#L25-L128) `<module>`; [subcontracting_inward_order_service_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_service_item/subcontracting_inward_order_service_item.py#L8-L8) `<module>`; [subcontracting_inward_order_service_item.json L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_service_item/subcontracting_inward_order_service_item.json#L8-L23) `<module>`

---

<a id="e-subcon-020"></a>

### E-SUBCON-020 · Subcontracting Inward Order Service Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Inward Order Service Item · confidence high

Subcontracting Inward Order Service Item is a child table that exists only as rows of a parent document. Row names are random hashes. Link searches also use `item_name`. It has a quick entry form. It is editable directly in a grid. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_inward_order_service_item.json L3–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_service_item/subcontracting_inward_order_service_item.json#L3-L145) `<module>`; [subcontracting_inward_order_service_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order_service_item/subcontracting_inward_order_service_item.py#L8-L8) `<module>`

---

<a id="e-subcon-021"></a>

### E-SUBCON-021 · Subcontracting Order fields from title to address_display

`data-model` · trigger `validate` · applies to Subcontracting Order · confidence high

The Subcontracting Order definition declares these fields. `title` is a short text; it is not copied to duplicates, editable after submission. `naming_series` is a selection among SC-ORD-.YYYY.-; it is mandatory, not copied to duplicates, settable only once. `purchase_order` is a link to Purchase Order; it is mandatory. `supplier` is a link to Supplier; it is mandatory. `supplier_name` is a short text; it is mandatory, read-only, filled from `supplier.supplier_name`. `supplier_warehouse` is a link to Warehouse; it is mandatory, shown only when `supplier` is set. `company` is a link to Company; it is mandatory. `transaction_date` is a date; it is mandatory, defaulting to Today, filled from `purchase_order.transaction_date` only when empty. `schedule_date` is a date; it is read-only, editable after submission, filled from `purchase_order.schedule_date` only when empty. `amended_from` is a link to Subcontracting Order; it is read-only, not copied to duplicates. `supplier_address` is a link to Address; it is filled from `supplier.supplier_primary_address` only when empty. `address_display` is a formatted text; it is read-only. `company` is prefilled with the value last selected, and `amended_from` ignores user permissions.

**Evidence** [subcontracting_order.json L72–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L72-L192) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`; [subcontracting_order.json L133–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L133-L142) `<module>`; [subcontracting_order.json L163–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L163-L172) `<module>`

---

<a id="e-subcon-022"></a>

### E-SUBCON-022 · Subcontracting Order fields from contact_person to total

`data-model` · trigger `validate` · applies to Subcontracting Order · confidence high

The Subcontracting Order definition declares these fields. `contact_person` is a link to Contact; it is filled from `supplier.supplier_primary_contact` only when empty. `contact_display` is a text; it is read-only. `contact_mobile` is a text; it is read-only. `contact_email` is a text; it is read-only. `shipping_address` is a link to Address. `shipping_address_display` is a formatted text; it is read-only. `billing_address` is a link to Address. `billing_address_display` is a formatted text; it is read-only. `set_warehouse` is a link to Warehouse; it is shown only when `purchase_order` is set. `items` is a child table of Subcontracting Order Item rows; it is mandatory, shown only when `purchase_order` is set. `total_qty` is a decimal number; it is read-only, shown only when `purchase_order` is set. `total` is a money amount in the company `default_currency`; it is read-only, shown only when `purchase_order` is set.

**Evidence** [subcontracting_order.json L193–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L193-L302) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`

---

<a id="e-subcon-023"></a>

### E-SUBCON-023 · Subcontracting Order fields from service_items to project

`data-model` · trigger `validate` · applies to Subcontracting Order · confidence high

The Subcontracting Order definition declares these fields. `service_items` is a child table of Subcontracting Order Service Item rows; it is mandatory, read-only. `set_reserve_warehouse` is a link to Warehouse; it is shown only when `supplied_items` has rows. `supplied_items` is a child table of Subcontracting Order Supplied Item rows; it is read-only, not copied to duplicates. `additional_costs` is a child table of Landed Cost Taxes and Charges rows. `total_additional_costs` is a money amount in the company `default_currency`; it is read-only. `status` is a selection among Draft, Open, Partially Received, Completed, Material Transferred, Partial Material Transferred, Cancelled, Closed; it is mandatory, read-only, not copied to duplicates, defaulting to Draft. `per_received` is a percentage; it is read-only, not copied to duplicates, shown only after the record is first saved. `select_print_heading` is a link to Print Heading; it is not copied to duplicates, editable after submission. `letter_head` is a link to Letter Head; it is editable after submission. `distribute_additional_costs_based_on` is a selection among Qty, Amount; it is defaulting to Qty. `cost_center` is a link to Cost Center. `project` is a link to Project.

**Evidence** [subcontracting_order.json L310–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L310-L455) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`

---

<a id="e-subcon-024"></a>

### E-SUBCON-024 · Subcontracting Order fields from supplier_currency to production_plan

`data-model` · trigger `validate` · applies to Subcontracting Order · confidence high

The Subcontracting Order definition declares these fields. `supplier_currency` is a link to Currency; it is read-only, hidden, not copied to duplicates, filled from `purchase_order.currency`. `conversion_rate` is a decimal number; it is read-only, hidden, not copied to duplicates, defaulting to 1, filled from `purchase_order.conversion_rate`, kept to 9 decimals. `reserve_stock` is a yes/no flag; it is not copied to duplicates, defaulting to off (0). `production_plan` is a short text; it is read-only, hidden, not copied to duplicates. Changes of `reserve_stock` are shown on the record timeline.

**Evidence** [subcontracting_order.json L467–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L467-L503) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`; [subcontracting_order.json L488–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L488-L495) `<module>`

---

<a id="e-subcon-025"></a>

### E-SUBCON-025 · Subcontracting Order: conditional section service_items_section

`data-model` · trigger `client` · applies to Subcontracting Order · confidence high

The section or tab `service_items_section` of Subcontracting Order is shown only when `purchase_order` is set. The section holds the table `service_items`.

**Evidence** [subcontracting_order.json L303–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L303-L309) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`; [subcontracting_order.json L11–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L11-L70) `<module>`

---

<a id="e-subcon-026"></a>

### E-SUBCON-026 · Subcontracting Order: conditional section raw_materials_supplied_section

`data-model` · trigger `client` · applies to Subcontracting Order · confidence high

The section or tab `raw_materials_supplied_section` of Subcontracting Order is shown only when `supplied_items` has rows. The section holds `set_reserve_warehouse`, the `reserve_stock` flag and `supplied_items`, so on the form `reserve_stock` cannot be ticked while there are no supplied rows. It can also be collapsed according to `supplied_items`.

**Evidence** [subcontracting_order.json L318–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L318-L325) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`; [subcontracting_order.json L11–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L11-L70) `<module>`; [subcontracting_order.json L318–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L318-L325) `<module>`; [subcontracting_order.json L488–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L488-L495) `<module>`

---

<a id="e-subcon-027"></a>

### E-SUBCON-027 · Subcontracting Order: conditional section tab_additional_costs

`data-model` · trigger `client` · applies to Subcontracting Order · confidence high

The section or tab `tab_additional_costs` of Subcontracting Order is shown while draft or when `total_additional_costs` is non-zero. The tab holds `distribute_additional_costs_based_on`, `additional_costs` and `total_additional_costs`.

**Evidence** [subcontracting_order.json L343–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L343-L348) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`; [subcontracting_order.json L11–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L11-L70) `<module>`

---

<a id="e-subcon-028"></a>

### E-SUBCON-028 · Subcontracting Order document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Order · confidence high

Subcontracting Order is a standalone document type. It is submittable: records go from draft to submitted and can then be cancelled. Record names come from the series chosen in `naming_series`. Its title is taken from `supplier_name`. Link searches also use `status`, `transaction_date`, `supplier`. Activity is also shown on the record in `supplier`. Changes are tracked as versions. Records may be bulk imported. It can repeat automatically. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_order.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L3-L5) `<module>`; [subcontracting_order.json L506–563](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L506-L563) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`

---

<a id="e-subcon-029"></a>

### E-SUBCON-029 · Subcontracting Order role permissions

`permission` · trigger `validate` · applies to Subcontracting Order · confidence high

The Subcontracting Order definition grants these rights by role. Stock User: read, report; Purchase Manager: amend, cancel, create, delete, email, print, read, report, share, submit, write; Purchase User: amend, cancel, create, delete, email, print, read, report, share, submit, write; Purchase Manager (permission level 1): read, write. Roles not listed get no rights from the definition. No field of the definition is at permission level 1, so the level 1 grant opens no additional field.

**Evidence** [subcontracting_order.json L514–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L514-L554) `<module>`; [subcontracting_order.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L28-L28) `<module>`

---

<a id="e-subcon-030"></a>

### E-SUBCON-030 · Subcontracting Order Item fields from item_code to amount

`data-model` · trigger `validate` · applies to Subcontracting Order Item · confidence high

The Subcontracting Order Item definition declares these fields. `item_code` is a link to Item; it is mandatory, read-only. `item_name` is a short text; it is mandatory, filled from `item_code.item_name` only when empty. `schedule_date` is a date; it is read-only. `expected_delivery_date` is a date; it is editable after submission. `description` is a formatted text; it is filled from `item_code.description` only when empty. `image` is a attachment; it is hidden, filled from `item_code.image`. `image_view` is a image display. `qty` is a decimal number; it is mandatory, not allowed to be negative, defaulting to 1. `stock_uom` is a link to UOM; it is mandatory, read-only. `conversion_factor` is a decimal number; it is read-only, hidden, defaulting to 1, kept to 9 decimals. `rate` is a money amount in the company `default_currency`; it is mandatory, read-only, filled from `item_code.standard_rate` only when empty. `amount` is a money amount in the company `default_currency`; it is mandatory, read-only.

**Evidence** [subcontracting_order_item.json L63–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.json#L63-L211) `<module>`; [subcontracting_order_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.py#L8-L8) `<module>`

---

<a id="e-subcon-031"></a>

### E-SUBCON-031 · Subcontracting Order Item fields from warehouse to returned_qty

`data-model` · trigger `validate` · applies to Subcontracting Order Item · confidence high

The Subcontracting Order Item definition declares these fields. `warehouse` is a link to Warehouse; it is mandatory. `expense_account` is a link to Account. `manufacturer` is a link to Manufacturer. `manufacturer_part_no` is a short text. `bom` is a link to BOM; it is mandatory, filled from `item_code.default_bom` only when empty, shown only when `item_code` is set. `include_exploded_items` is a yes/no flag; it is defaulting to off (0). `service_cost_per_qty` is a money amount in the company `default_currency`; it is mandatory, read-only. `additional_cost_per_qty` is a money amount in the company `default_currency`; it is read-only, defaulting to 0. `rm_cost_per_qty` is a money amount in the company `default_currency`; it is read-only, not copied to duplicates. `page_break` is a yes/no flag; it is not copied to duplicates, editable after submission, defaulting to off (0). `received_qty` is a decimal number; it is read-only, not copied to duplicates, shown only when `received_qty` is non-zero. `returned_qty` is a decimal number; it is read-only, not copied to duplicates, shown only when `returned_qty` is non-zero.

**Evidence** [subcontracting_order_item.json L217–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.json#L217-L328) `<module>`; [subcontracting_order_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.py#L8-L8) `<module>`

---

<a id="e-subcon-032"></a>

### E-SUBCON-032 · Subcontracting Order Item fields from cost_center to production_plan_sub_assembly_item

`data-model` · trigger `validate` · applies to Subcontracting Order Item · confidence high

The Subcontracting Order Item definition declares these fields. `cost_center` is a link to Cost Center. `project` is a link to Project. `material_request` is a link to Material Request; it is read-only, not copied to duplicates. `material_request_item` is a short text; it is read-only, not copied to duplicates. `purchase_order_item` is a short text; it is read-only, hidden, not copied to duplicates. `job_card` is a link to Job Card; it is read-only. `subcontracting_conversion_factor` is a decimal number; it is read-only, hidden. `production_plan_sub_assembly_item` is a short text; it is read-only, hidden, not copied to duplicates.

**Evidence** [subcontracting_order_item.json L335–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.json#L335-L423) `<module>`; [subcontracting_order_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.py#L8-L8) `<module>`

---

<a id="e-subcon-033"></a>

### E-SUBCON-033 · Subcontracting Order Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Order Item · confidence high

Subcontracting Order Item is a child table that exists only as rows of a parent document. Row names are random hashes. Link searches also use `item_name`. Changes are tracked as versions. It has a quick entry form. It is editable directly in a grid. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_order_item.json L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.json#L4-L8) `<module>`; [subcontracting_order_item.json L428–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.json#L428-L443) `<module>`; [subcontracting_order_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_item/subcontracting_order_item.py#L8-L8) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-034"></a>

### E-SUBCON-034 · Subcontracting Order Service Item fields from item_code to material_request_item

`data-model` · trigger `validate` · applies to Subcontracting Order Service Item · confidence high

The Subcontracting Order Service Item definition declares these fields. `item_code` is a link to Item; it is mandatory. `item_name` is a short text; it is mandatory, filled from `item_code.item_name`. `qty` is a decimal number; it is mandatory. `rate` is a money amount in the currency held in `supplier_currency`; it is mandatory, filled from `item_code.standard_rate` only when empty. `amount` is a money amount in the currency held in `supplier_currency`; it is mandatory, read-only. `base_rate` is a money amount in the company `default_currency`; it is read-only. `base_amount` is a money amount in the company `default_currency`; it is read-only. `fg_item` is a link to Item; it is mandatory. `fg_item_qty` is a decimal number; it is mandatory, defaulting to 1. `purchase_order_item` is a short text; it is read-only, hidden, not copied to duplicates. `material_request` is a link to Material Request; it is read-only, not copied to duplicates. `material_request_item` is a short text; it is read-only, not copied to duplicates. The row definition itself has no field called `supplier_currency`; the parent order has one.

**Open questions**

- That the framework takes supplier_currency from the parent order is not shown by the definition.

**Evidence** [subcontracting_order_service_item.json L31–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_service_item/subcontracting_order_service_item.json#L31-L172) `<module>`; [subcontracting_order_service_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_service_item/subcontracting_order_service_item.py#L8-L8) `<module>`; [subcontracting_order_service_item.json L8–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_service_item/subcontracting_order_service_item.json#L8-L29) `<module>`; [subcontracting_order.json L467–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.json#L467-L476) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-035"></a>

### E-SUBCON-035 · Subcontracting Order Service Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Order Service Item · confidence high

Subcontracting Order Service Item is a child table that exists only as rows of a parent document. Row names are random hashes. Link searches also use `item_name`. It has a quick entry form. It is editable directly in a grid. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_order_service_item.json L3–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_service_item/subcontracting_order_service_item.json#L3-L6) `<module>`; [subcontracting_order_service_item.json L174–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_service_item/subcontracting_order_service_item.json#L174-L187) `<module>`; [subcontracting_order_service_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_service_item/subcontracting_order_service_item.py#L8-L8) `<module>`

---

<a id="e-subcon-036"></a>

### E-SUBCON-036 · Subcontracting Order Supplied Item fields from main_item_code to consumed_qty

`data-model` · trigger `validate` · applies to Subcontracting Order Supplied Item · confidence high

The Subcontracting Order Supplied Item definition declares these fields. `main_item_code` is a link to Item; it is read-only. `rm_item_code` is a link to Item; it is read-only. `stock_uom` is a link to UOM; it is read-only. `conversion_factor` is a decimal number; it is read-only, hidden, defaulting to 1, kept to 9 decimals. `reserve_warehouse` is a link to Warehouse. `bom_detail_no` is a short text; it is read-only. `reference_name` is a short text; it is read-only. `rate` is a money amount in the company `default_currency`. `amount` is a money amount in the company `default_currency`; it is read-only. `required_qty` is a decimal number; it is read-only. `supplied_qty` is a decimal number; it is read-only, not copied to duplicates. `consumed_qty` is a decimal number; it is read-only, not copied to duplicates.

**Evidence** [subcontracting_order_supplied_item.json L31–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_supplied_item/subcontracting_order_supplied_item.json#L31-L148) `<module>`; [subcontracting_order_supplied_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_supplied_item/subcontracting_order_supplied_item.py#L8-L8) `<module>`

---

<a id="e-subcon-037"></a>

### E-SUBCON-037 · Subcontracting Order Supplied Item fields from returned_qty to stock_reserved_qty

`data-model` · trigger `validate` · applies to Subcontracting Order Supplied Item · confidence high

The Subcontracting Order Supplied Item definition declares these fields. `returned_qty` is a decimal number; it is read-only, not copied to duplicates. `total_supplied_qty` is a decimal number; it is read-only, hidden, not copied to duplicates. `stock_reserved_qty` is a decimal number; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0, shown only when the parent order has `reserve_stock` on.

**Evidence** [subcontracting_order_supplied_item.json L149–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_supplied_item/subcontracting_order_supplied_item.json#L149-L175) `<module>`; [subcontracting_order_supplied_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_supplied_item/subcontracting_order_supplied_item.py#L8-L8) `<module>`

---

<a id="e-subcon-038"></a>

### E-SUBCON-038 · Subcontracting Order Supplied Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Order Supplied Item · confidence high

Subcontracting Order Supplied Item is a child table that exists only as rows of a parent document. It is editable directly in a grid. The form toolbar is hidden. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_order_supplied_item.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_supplied_item/subcontracting_order_supplied_item.json#L5-L5) `<module>`; [subcontracting_order_supplied_item.json L177–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_supplied_item/subcontracting_order_supplied_item.json#L177-L188) `<module>`; [subcontracting_order_supplied_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order_supplied_item/subcontracting_order_supplied_item.py#L8-L8) `<module>`

---

<a id="e-subcon-039"></a>

### E-SUBCON-039 · Subcontracting Receipt fields from title to contact_mobile

`data-model` · trigger `validate` · applies to Subcontracting Receipt · confidence high

The Subcontracting Receipt definition declares these fields. `title` is a short text; it is not copied to duplicates, editable after submission. `naming_series` is a selection among MAT-SCR-.YYYY.-, MAT-SCR-RET-.YYYY.-; it is mandatory, not copied to duplicates, settable only once. `supplier` is a link to Supplier; it is mandatory. `supplier_name` is a short text; it is read-only, filled from `supplier.supplier_name`, shown only when `supplier` is set. `posting_date` is a date; it is mandatory, not copied to duplicates, defaulting to Today, read-only while `set_posting_time` is off. `posting_time` is a time; it is mandatory, not copied to duplicates, defaulting to Now, read-only while `set_posting_time` is off. `company` is a link to Company; it is mandatory. `supplier_address` is a link to Address. `contact_person` is a link to Contact. `address_display` is a formatted text; it is read-only. `contact_display` is a text; it is read-only. `contact_mobile` is a text; it is read-only. `company` is prefilled with the value last selected.

**Evidence** [subcontracting_receipt.json L93–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L93-L216) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`; [subcontracting_receipt.json L166–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L166-L177) `<module>`

---

<a id="e-subcon-040"></a>

### E-SUBCON-040 · Subcontracting Receipt fields from contact_email to in_words

`data-model` · trigger `validate` · applies to Subcontracting Receipt · confidence high

The Subcontracting Receipt definition declares these fields. `contact_email` is a text; it is read-only. `shipping_address` is a link to Address. `shipping_address_display` is a formatted text; it is read-only. `set_warehouse` is a link to Warehouse. `rejected_warehouse` is a link to Warehouse; it is not copied to duplicates, shown only when the document is not a return (`is_return` off). `supplier_warehouse` is a link to Warehouse; it is not copied to duplicates, read-only when `is_return` is on. `items` is a child table of Subcontracting Receipt Item rows; it is mandatory. `get_current_stock` is a action button; it is shown only on a saved draft (`docstatus` 0) with `supplied_items`. `supplied_items` is a child table of Subcontracting Receipt Supplied Item rows; it is not copied to duplicates. `total_qty` is a decimal number; it is read-only. `total` is a money amount in the company `default_currency`; it is read-only. `in_words` is a short text; it is read-only. `rejected_warehouse` ignores user permissions. The `get_current_stock` button calls the server method of that name (see [E-SUBCON-301](/kb/rules/e-subcon-3/#e-subcon-301)).

**Evidence** [subcontracting_receipt.json L217–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L217-L354) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`; [subcontracting_receipt.json L255–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L255-L265) `<module>`; [subcontracting_receipt.json L294–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L294-L301) `<module>`

---

<a id="e-subcon-041"></a>

### E-SUBCON-041 · Subcontracting Receipt fields from bill_no to remarks

`data-model` · trigger `validate` · applies to Subcontracting Receipt · confidence high

The Subcontracting Receipt definition declares these fields. `bill_no` is a short text; it is hidden. `bill_date` is a date; it is hidden. `status` is a selection among blank, Draft, Completed, Return, Return Issued, Cancelled, Closed; it is mandatory, read-only, not copied to duplicates, defaulting to Draft. `amended_from` is a link to Subcontracting Receipt; it is read-only, hidden, not copied to duplicates. `range` is a short text; it is hidden. `auto_repeat` is a link to Auto Repeat; it is read-only, not copied to duplicates. `letter_head` is a link to Letter Head; it is editable after submission. `select_print_heading` is a link to Print Heading; it is not copied to duplicates, editable after submission. `language` is a short text; it is read-only. `other_details` is a display-only block; it is hidden. `instructions` is a text. `remarks` is a text. `amended_from` ignores user permissions.

**Evidence** [subcontracting_receipt.json L355–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L355-L487) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`; [subcontracting_receipt.json L391–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L391-L403) `<module>`

---

<a id="e-subcon-042"></a>

### E-SUBCON-042 · Subcontracting Receipt fields from transporter_name to distribute_additional_costs_based_on

`data-model` · trigger `validate` · applies to Subcontracting Receipt · confidence high

The Subcontracting Receipt definition declares these fields. `transporter_name` is a short text. `lr_no` is a short text; it is not copied to duplicates. `lr_date` is a date; it is not copied to duplicates. `billing_address` is a link to Address. `billing_address_display` is a formatted text; it is read-only. `represents_company` is a link to Company; it is read-only, filled from `supplier.represents_company`. `is_return` is a yes/no flag; it is read-only, not copied to duplicates, defaulting to off (0). `return_against` is a link to Subcontracting Receipt; it is read-only, not copied to duplicates, shown only when `is_return` is on. `per_returned` is a percentage; it is read-only, not copied to duplicates, shown only on a saved record that is not a return (`is_return` 0). `cost_center` is a link to Cost Center. `project` is a link to Project. `distribute_additional_costs_based_on` is a selection among Qty, Amount; it is defaulting to Qty. `represents_company` ignores user permissions.

**Evidence** [subcontracting_receipt.json L496–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L496-L611) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`; [subcontracting_receipt.json L535–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L535-L543) `<module>`

---

<a id="e-subcon-043"></a>

### E-SUBCON-043 · Subcontracting Receipt fields from additional_costs to get_secondary_items

`data-model` · trigger `validate` · applies to Subcontracting Receipt · confidence high

The Subcontracting Receipt definition declares these fields. `additional_costs` is a child table of Landed Cost Taxes and Charges rows. `total_additional_costs` is a money amount in the company `default_currency`; it is read-only. `set_posting_time` is a yes/no flag; it is defaulting to off (0), shown only while draft (`docstatus` 0). `supplier_delivery_note` is a short text. `reset_raw_materials_table` is a action button. `get_secondary_items` is a action button; it is shown only on a saved draft (`docstatus` 0).

**Evidence** [subcontracting_receipt.json L612–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L612-L677) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`

---

<a id="e-subcon-044"></a>

### E-SUBCON-044 · Subcontracting Receipt: conditional section raw_material_details

`data-model` · trigger `client` · applies to Subcontracting Receipt · confidence high

The section or tab `raw_material_details` of Subcontracting Receipt is shown only when `supplied_items` has rows. The section holds `supplied_items`, is marked read-only and can be collapsed according to `supplied_items`.

**Evidence** [subcontracting_receipt.json L302–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L302-L313) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`; [subcontracting_receipt.json L10–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L10-L91) `<module>`; [subcontracting_receipt.json L302–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L302-L313) `<module>`

---

<a id="e-subcon-045"></a>

### E-SUBCON-045 · Subcontracting Receipt: conditional section tab_additional_costs

`data-model` · trigger `client` · applies to Subcontracting Receipt · confidence high

The section or tab `tab_additional_costs` of Subcontracting Receipt is shown while draft or when `total_additional_costs` is non-zero. The tab holds `distribute_additional_costs_based_on`, `additional_costs` and `total_additional_costs`.

**Evidence** [subcontracting_receipt.json L599–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L599-L604) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`; [subcontracting_receipt.json L10–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L10-L91) `<module>`

---

<a id="e-subcon-046"></a>

### E-SUBCON-046 · Subcontracting Receipt document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Receipt · confidence high

Subcontracting Receipt is a standalone document type. It is submittable: records go from draft to submitted and can then be cancelled. Record names come from the series chosen in `naming_series`. Its title is taken from `supplier_name`. Link searches also use `status`, `posting_date`, `supplier`. Activity is also shown on the record in `supplier`. Changes are tracked as versions. Users are not offered a direct create action (`in_create`). It is editable directly in a grid. Lists sort by `creation` descending by default.

**Evidence** [subcontracting_receipt.json L3–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L3-L8) `<module>`; [subcontracting_receipt.json L680–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L680-L752) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`

---

<a id="e-subcon-047"></a>

### E-SUBCON-047 · Subcontracting Receipt role permissions

`permission` · trigger `validate` · applies to Subcontracting Receipt · confidence high

The Subcontracting Receipt definition grants these rights by role. Stock Manager: amend, cancel, create, delete, email, print, read, report, share, submit, write; Stock User: amend, cancel, create, delete, email, print, read, report, share, submit, write; Purchase User: amend, cancel, create, delete, email, print, read, report, share, submit, write; Accounts User: read, report; Stock Manager (permission level 1): read, write. Roles not listed get no rights from the definition. No field of the definition is at permission level 1, so the level 1 grant opens no additional field.

**Evidence** [subcontracting_receipt.json L689–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L689-L743) `<module>`; [subcontracting_receipt.py L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L35-L35) `<module>`

---

<a id="e-subcon-048"></a>

### E-SUBCON-048 · Subcontracting Receipt Item fields from item_code to rate

`data-model` · trigger `validate` · applies to Subcontracting Receipt Item · confidence high

The Subcontracting Receipt Item definition declares these fields. `item_code` is a link to Item; it is mandatory. `item_name` is a short text; it is filled from `item_code.item_name` only when empty. `description` is a formatted text; it is filled from `item_code.description` only when empty. `image` is a attachment; it is hidden, filled from `item_code.image`. `image_view` is a image display. `received_qty` is a decimal number; it is mandatory, read-only, not copied to duplicates, defaulting to 0. `qty` is a decimal number; it is not copied to duplicates, read-only when `secondary_item_type` or `valuation_type` is set. `rejected_qty` is a decimal number; it is not copied to duplicates, shown only when the receipt is not a return (`is_return`) and neither `secondary_item_type` nor `valuation_type` is set, read-only when `secondary_item_type` or `valuation_type` is set. `stock_uom` is a link to UOM; it is mandatory, read-only, filled from `item_code.stock_uom`. `conversion_factor` is a decimal number; it is read-only, hidden, defaulting to 1, kept to 9 decimals. `rate` is a money amount in the company `default_currency`; it is not allowed to be negative, read-only unless `valuation_type` is Manual.

**Evidence** [subcontracting_receipt_item.json L86–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L86-L227) `<module>`; [subcontracting_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.py#L8-L8) `<module>`

---

<a id="e-subcon-049"></a>

### E-SUBCON-049 · Subcontracting Receipt Item fields from amount to batch_no

`data-model` · trigger `validate` · applies to Subcontracting Receipt Item · confidence high

The Subcontracting Receipt Item definition declares these fields. `amount` is a money amount in the company `default_currency`; it is read-only. `rm_cost_per_qty` is a money amount in the company `default_currency`; it is read-only, not copied to duplicates, defaulting to 0, shown only when neither `secondary_item_type` nor `valuation_type` is set. `service_cost_per_qty` is a money amount in the company `default_currency`; it is mandatory, read-only, defaulting to 0, shown only when neither `secondary_item_type` nor `valuation_type` is set. `additional_cost_per_qty` is a money amount in the company `default_currency`; it is read-only, defaulting to 0, shown only when neither `secondary_item_type` nor `valuation_type` is set. `warehouse` is a link to Warehouse. `rejected_warehouse` is a link to Warehouse; it is not copied to duplicates, shown only when the receipt is not a return (`is_return`) and neither `secondary_item_type` nor `valuation_type` is set. `return_qty_from_rejected_warehouse` is a yes/no flag; it is read-only, defaulting to off (0). `quality_inspection` is a link to Quality Inspection; it is not copied to duplicates, shown only on a saved row with neither `secondary_item_type` nor `valuation_type` set. `subcontracting_order` is a link to Subcontracting Order; it is read-only, not copied to duplicates. `schedule_date` is a date; it is read-only. `serial_no` is a text; it is not copied to duplicates, shown when the row is not a fixed asset (`is_fixed_asset`) and `use_serial_batch_fields` is on. `batch_no` is a link to Batch; it is not copied to duplicates, shown when the row is not a fixed asset (`is_fixed_asset`) and `use_serial_batch_fields` is on. `rejected_warehouse` ignores user permissions.

**Evidence** [subcontracting_receipt_item.json L228–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L228-L355) `<module>`; [subcontracting_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.py#L8-L8) `<module>`; [subcontracting_receipt_item.json L285–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L285-L296) `<module>`

---

<a id="e-subcon-050"></a>

### E-SUBCON-050 · Subcontracting Receipt Item fields from rejected_serial_no to page_break

`data-model` · trigger `validate` · applies to Subcontracting Receipt Item · confidence high

The Subcontracting Receipt Item definition declares these fields. `rejected_serial_no` is a text; it is not copied to duplicates, shown only when the receipt is not a return (`is_return`). `subcontracting_order_item` is a short text; it is read-only, hidden, not copied to duplicates. `bom` is a link to BOM; it is not copied to duplicates, read-only when `secondary_item_type` or `valuation_type` is set. `brand` is a link to Brand; it is read-only, hidden, filled from `item_code.brand`. `rm_supp_cost` is a money amount in the company `default_currency`; it is read-only, hidden, not copied to duplicates. `expense_account` is a link to Account. `manufacturer` is a link to Manufacturer. `manufacturer_part_no` is a short text. `subcontracting_receipt_item` is a short text; it is read-only, hidden, not copied to duplicates. `project` is a link to Project. `cost_center` is a link to Cost Center; it is defaulting to :Company, shown only when perpetual inventory (`is_perpetual_inventory_enabled`) is on for the company. `page_break` is a yes/no flag; it is editable after submission, defaulting to off (0). `rejected_serial_no` sits in the section `section_break_jshh`, so it is visible only when `use_serial_batch_fields` is also on.

**Evidence** [subcontracting_receipt_item.json L356–489](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L356-L489) `<module>`; [subcontracting_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.py#L8-L8) `<module>`; [subcontracting_receipt_item.json L10–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L10-L84) `<module>`; [subcontracting_receipt_item.json L564–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L564-L568) `<module>`

---

<a id="e-subcon-051"></a>

### E-SUBCON-051 · Subcontracting Receipt Item fields from returned_qty to landed_cost_voucher_amount

`data-model` · trigger `validate` · applies to Subcontracting Receipt Item · confidence high

The Subcontracting Receipt Item definition declares these fields. `returned_qty` is a decimal number; it is read-only, not copied to duplicates, defaulting to 0, shown only when `returned_qty` is non-zero. `serial_and_batch_bundle` is a link to Serial and Batch Bundle; it is not copied to duplicates, shown when `use_serial_batch_fields` is off or the document is submitted (`docstatus` 1). `rejected_serial_and_batch_bundle` is a link to Serial and Batch Bundle; it is not copied to duplicates, shown when `use_serial_batch_fields` is off or submitted (`docstatus` 1), and neither `secondary_item_type` nor `valuation_type` is set. `reference_name` is a short text; it is read-only, hidden, not copied to duplicates. `purchase_order_item` is a short text; it is read-only, hidden, not copied to duplicates. `purchase_order` is a link to Purchase Order; it is read-only, hidden, not copied to duplicates. `include_exploded_items` is a yes/no flag; it is defaulting to off (0), shown only when `bom` is set. `use_serial_batch_fields` is a yes/no flag; it is defaulting to off (0). `add_serial_batch_bundle` is a action button; it is shown when `use_serial_batch_fields` is off. `add_serial_batch_for_rejected_qty` is a action button; it is shown when `use_serial_batch_fields` is off and neither `secondary_item_type` nor `valuation_type` is set. `job_card` is a link to Job Card; it is read-only. `landed_cost_voucher_amount` is a money amount; it is read-only, not copied to duplicates, shown only when neither `secondary_item_type` nor `valuation_type` is set.

**Evidence** [subcontracting_receipt_item.json L490–600](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L490-L600) `<module>`; [subcontracting_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.py#L8-L8) `<module>`

---

<a id="e-subcon-052"></a>

### E-SUBCON-052 · Subcontracting Receipt Item fields from service_expense_account to process_loss_qty

`data-model` · trigger `validate` · applies to Subcontracting Receipt Item · confidence high

The Subcontracting Receipt Item definition declares these fields. `service_expense_account` is a link to Account. `secondary_item_type` is a selection among blank, Co-Product, By-Product, Scrap, Additional Finished Good; it is read-only, not copied to duplicates. `secondary_items_cost_per_qty` is a money amount in the company `default_currency`; it is read-only, not copied to duplicates, not allowed to be negative, defaulting to 0, shown only when neither `secondary_item_type` nor `valuation_type` is set. `valuation_type` is a selection among blank, Valuation Rate, % of Component Cost, Manual; it is read-only, shown only when `valuation_type` is set. `bom_secondary_item` is a short text; it is read-only, hidden. `process_loss_qty` is a decimal number; it is not allowed to be negative, defaulting to 0.

**Evidence** [subcontracting_receipt_item.json L605–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L605-L652) `<module>`; [subcontracting_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.py#L8-L8) `<module>`

---

<a id="e-subcon-053"></a>

### E-SUBCON-053 · Subcontracting Receipt Item: conditional section section_break_jshh

`data-model` · trigger `client` · applies to Subcontracting Receipt Item · confidence high

The section or tab `section_break_jshh` of Subcontracting Receipt Item is shown when `use_serial_batch_fields` is on. The section holds `serial_no`, `rejected_serial_no` and `batch_no`.

**Evidence** [subcontracting_receipt_item.json L564–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L564-L568) `<module>`; [subcontracting_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.py#L8-L8) `<module>`; [subcontracting_receipt_item.json L10–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L10-L84) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-054"></a>

### E-SUBCON-054 · Subcontracting Receipt Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Receipt Item · confidence high

Subcontracting Receipt Item is a child table that exists only as rows of a parent document. Row names are random hashes. It has a quick entry form. It is editable directly in a grid. Lists sort by `modified` descending by default.

**Evidence** [subcontracting_receipt_item.json L4–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L4-L8) `<module>`; [subcontracting_receipt_item.json L656–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.json#L656-L668) `<module>`; [subcontracting_receipt_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_item/subcontracting_receipt_item.py#L8-L8) `<module>`

---

<a id="e-subcon-055"></a>

### E-SUBCON-055 · Subcontracting Receipt Supplied Item fields from main_item_code to current_stock

`data-model` · trigger `validate` · applies to Subcontracting Receipt Supplied Item · confidence high

The Subcontracting Receipt Supplied Item definition declares these fields. `main_item_code` is a link to Item; it is read-only. `rm_item_code` is a link to Item; it is read-only. `description` is a formatted text; it is read-only. `batch_no` is a link to Batch; it is not copied to duplicates, shown when `use_serial_batch_fields` is on. `serial_no` is a long text; it is not copied to duplicates, shown when `use_serial_batch_fields` is on. `required_qty` is a decimal number; it is read-only. `consumed_qty` is a decimal number; it is mandatory, read-only. `stock_uom` is a link to UOM; it is read-only. `rate` is a money amount in the company `default_currency`; it is read-only. `amount` is a money amount in the company `default_currency`; it is read-only. `conversion_factor` is a decimal number; it is read-only, hidden, defaulting to 1, kept to 9 decimals. `current_stock` is a decimal number; it is read-only.

**Evidence** [subcontracting_receipt_supplied_item.json L43–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.json#L43-L143) `<module>`; [subcontracting_receipt_supplied_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.py#L8-L8) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-056"></a>

### E-SUBCON-056 · Subcontracting Receipt Supplied Item fields from reference_name to cost_center

`data-model` · trigger `validate` · applies to Subcontracting Receipt Supplied Item · confidence high

The Subcontracting Receipt Supplied Item definition declares these fields. `reference_name` is a short text; it is read-only, hidden. `bom_detail_no` is a short text; it is read-only, hidden. `item_name` is a short text; it is read-only. `subcontracting_order` is a link to Subcontracting Order; it is read-only, hidden, not copied to duplicates. `available_qty_for_consumption` is a decimal number; it is read-only, defaulting to 0. `serial_and_batch_bundle` is a link to Serial and Batch Bundle; it is not copied to duplicates, shown when `use_serial_batch_fields` is off or the document is submitted (`docstatus` 1). `use_serial_batch_fields` is a yes/no flag; it is defaulting to off (0). `add_serial_batch_bundle` is a action button; it is shown when `use_serial_batch_fields` is off. `expense_account` is a link to Account. `cost_center` is a link to Cost Center; it is shown only when perpetual inventory (`is_perpetual_inventory_enabled`) is on for the company.

**Evidence** [subcontracting_receipt_supplied_item.json L144–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.json#L144-L263) `<module>`; [subcontracting_receipt_supplied_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.py#L8-L8) `<module>`

---

<a id="e-subcon-057"></a>

### E-SUBCON-057 · Subcontracting Receipt Supplied Item: conditional section section_break_zwnh

`data-model` · trigger `client` · applies to Subcontracting Receipt Supplied Item · confidence high

The section or tab `section_break_zwnh` of Subcontracting Receipt Supplied Item is shown when `use_serial_batch_fields` is on.

**Evidence** [subcontracting_receipt_supplied_item.json L225–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.json#L225-L229) `<module>`; [subcontracting_receipt_supplied_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.py#L8-L8) `<module>`

---

<a id="e-subcon-058"></a>

### E-SUBCON-058 · Subcontracting Receipt Supplied Item document behaviour and naming

`naming` · trigger `validate` · applies to Subcontracting Receipt Supplied Item · confidence high

Subcontracting Receipt Supplied Item is a child table that exists only as rows of a parent document. Row names are sequential numbers (`Autoincrement`). Changes are tracked as versions. It is editable directly in a grid. Lists sort by `modified` descending by default.

**Evidence** [subcontracting_receipt_supplied_item.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.json#L5-L5) `<module>`; [subcontracting_receipt_supplied_item.json L266–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.json#L266-L279) `<module>`; [subcontracting_receipt_supplied_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt_supplied_item/subcontracting_receipt_supplied_item.py#L8-L8) `<module>`

---

<a id="e-subcon-059"></a>

### E-SUBCON-059 · Order line quantity change recalculates line and service line

`calculation` · trigger `client` · applies to Subcontracting Order · confidence high

When the quantity of an order line changes, its `amount` becomes `qty` times `rate`. The service line with the same `purchase_order_item` gets `qty` equal to the line quantity times `subcontracting_conversion_factor`, `fg_item_qty` equal to the line quantity, and `amount` equal to that service quantity times the service `rate`. No rounding is applied by the script; without a matching service line only the line amount changes.

**Formula**

service qty = qty * subcontracting_conversion_factor

**Evidence** [subcontracting_order.js L8–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L8-L35) `<module>`

---

<a id="e-subcon-060"></a>

### E-SUBCON-060 · Removing an order line removes its service line

`automation` · trigger `client` · applies to Subcontracting Order · confidence high

Before an order line is removed, the service line sharing its `purchase_order_item` is deleted. Order lines cannot be added by hand in the grid.

**Evidence** [subcontracting_order.js L36–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L36-L48) `<module>`; [subcontracting_order.js L8–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L8-L11) `<module>`

---

<a id="e-subcon-061"></a>

### E-SUBCON-061 · Order line colour

`report` · trigger `client` · applies to Subcontracting Order · confidence high

On the order form a line is green when `qty` is not greater than `received_qty`, otherwise orange.

**Evidence** [subcontracting_order.js L50–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L50-L50) `<module>`

---

<a id="e-subcon-062"></a>

### E-SUBCON-062 · Order form pickers for warehouses and purchase order

`validation` · trigger `client` · applies to Subcontracting Order · confidence high

The supplier warehouse and default and line warehouses offer only non-group warehouses of the company. The reserve warehouse additionally excludes the supplier warehouse. The source purchase order picker offers only submitted, subcontracted orders of the current flow (`is_old_subcontracting_flow` 0).

**Evidence** [subcontracting_order.js L52–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L52-L69) `<module>`; [subcontracting_order.js L87–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L87-L101) `<module>`; [subcontracting_order.js L121–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L121-L129) `<module>`

---

<a id="e-subcon-063"></a>

### E-SUBCON-063 · Order form pickers for accounts, cost centre, BOM and addresses

`defaulting` · trigger `client` · applies to Subcontracting Order · confidence high

Cost centres are limited to the company, the line expense account uses the expense account search for the company, and the line `bom` picker uses the finished good BOM search for the line item. Contact, supplier address, billing and shipping address pickers use the shared queries. On each refresh the form declares the supplier as the dynamic link party, which the contact and supplier address queries use; the billing and shipping address pickers use the company address query.

**Evidence** [subcontracting_order.js L71–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L71-L85) `<module>`; [subcontracting_order.js L103–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L103-L119) `<module>`; [subcontracting_order.js L132–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L132-L141) `<module>`; [subcontracting_order.js L132–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L132-L141) `<module>`; [subcontracting_order.js L166–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L166-L166) `<module>`

---

<a id="e-subcon-064"></a>

### E-SUBCON-064 · Order date default and source selection

`defaulting` · trigger `client` · applies to Subcontracting Order · confidence high

A form without `transaction_date` gets today. Changing `purchase_order` empties service, item and supplied tables and, when set, maps the purchase order into the form through `make_subcontracting_order`.

**Evidence** [subcontracting_order.js L143–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L143-L163) `<module>`

---

<a id="e-subcon-065"></a>

### E-SUBCON-065 · Order close and re-open buttons

`state` · trigger `client` · applies to Subcontracting Order · confidence high

On a submitted order, a user with submit permission sees Re-open when the status is Closed, otherwise Close while `per_received` rounded to 2 decimals is below 100. Both call `update_subcontracting_order_status` and reload.

**Evidence** [subcontracting_order.js L168–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L168-L181) `<module>`; [subcontracting_order.js L461–474](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L461-L474) `<module>`

---

<a id="e-subcon-066"></a>

### E-SUBCON-066 · Stock reservation buttons

`state` · trigger `client` · applies to Subcontracting Order · confidence high

On a submitted order (`docstatus` 1) that reserves stock (`reserve_stock`), for a user who may submit it: Reserve is offered unless Closed and there is unreserved quantity; Unreserve when stock is reserved and the user may cancel reservation entries; Reserved Stock when a supplied row has reserved quantity and the user may read reservation entries. The server sends `unreserved_qty` only when the order reserves stock and at least one supplied row has an unreserved quantity, computed as `required_qty` minus `total_supplied_qty` minus quantity still held by reservations not made from a Stock Entry, rounded to the precision of `required_qty` and kept when above 0. `has_reserved_stock` is likewise sent only when such stock exists. Unreserve and Reserved Stock are not hidden for a Closed order.

**Conditions**

- The order has `docstatus` 1, the user has submit permission and `reserve_stock` is set; otherwise none of these buttons is built.

**Evidence** [subcontracting_order.js L168–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L168-L168) `<module>`; [subcontracting_order.js L183–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L183-L219) `<module>`; [subcontracting_order.py L101–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L101-L120) `SubcontractingOrder.onload`; [subcontracting_order.py L593–623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L593-L623) `SubcontractingOrder.get_unreserved_qty`

---

<a id="e-subcon-067"></a>

### E-SUBCON-067 · Reserving raw material stock from the form

`integration` · trigger `client` · applies to Subcontracting Order · confidence high

The Reserve dialog lists each supplied row with an unreserved quantity, preselected with its `rm_item_code`, `reserve_warehouse` and that quantity, which the user may change. The selected rows are sent to `reserve_raw_materials`; selecting none only shows a message.

**Evidence** [subcontracting_order.js L286–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L286-L310) `<module>`; [subcontracting_order.js L313–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L313-L328) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-068"></a>

### E-SUBCON-068 · Releasing reserved stock from the form

`integration` · trigger `client` · applies to Subcontracting Order · confidence high

The Unreserve dialog is filled from the reservation entries of the order, keeping those with a held quantity above 0. With none a message is shown. Selected entries are sent to `cancel_stock_reservation_entries` and the order reloads. The held quantity of an entry is `reserved_qty` minus `delivered_qty`, `transferred_qty` and `consumed_qty`. Confirming with no entry selected only shows a message.

**Evidence** [subcontracting_order.js L385–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L385-L407) `<module>`; [subcontracting_order.js L410–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L410-L442) `<module>`; [stock_reservation.js L280–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L280-L284) `<module>`

---

<a id="e-subcon-069"></a>

### E-SUBCON-069 · Viewing reserved stock

`report` · trigger `client` · applies to Subcontracting Order · confidence high

The Reserved Stock report opens filtered on the company, voucher type and number, from the order date to the latest modification date among the order lines.

**Evidence** [subcontracting_order.js L445–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L445-L459) `<module>`

---

<a id="e-subcon-070"></a>

### E-SUBCON-070 · Choosing lines to receive after over-transfer

`automation` · trigger `client` · applies to Subcontracting Order · confidence high

When any supplied row has `supplied_qty` above `required_qty` and the raw material consumption basis is BOM, making a receipt first opens a selection of order lines with a default quantity of `qty` minus `received_qty` (empty when not positive). Every chosen line needs a non-zero quantity, then the receipt is mapped with those lines. Otherwise the receipt is mapped directly. The selection is built from the supplied rows, one entry per referenced order line and preselected, so an order line without supplied rows is not offered. Negative quantities pass the check, and proceeding with no line selected sends an empty list.

**Refused when**

- A selected line has no quantity.

**Evidence** [subcontracting_order.js L476–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L476-L503) `<module>`; [subcontracting_order.js L571–587](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L571-L587) `<module>`

---

<a id="e-subcon-071"></a>

### E-SUBCON-071 · Returning unused components

`automation` · trigger `client` · applies to Subcontracting Order · confidence high

Unless the order is Closed, supplied rows with `total_supplied_qty` above 0 and different from `consumed_qty` enable Return of Components, which maps a return through `get_materials_from_supplier` for those rows. The script runs on every refresh and does not test the document status; it relies on `total_supplied_qty` being above 0.

**Evidence** [subcontracting_order.js L593–622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L593-L622) `<module>`

---

<a id="e-subcon-072"></a>

### E-SUBCON-072 · Receipt and transfer buttons on the order

`state` · trigger `client` · applies to Subcontracting Order · confidence high

On a submitted order that is not Closed, Subcontracting Receipt is offered while `per_received` is below 100 plus the over delivery and receipt allowance. Material to Supplier is offered then as well if raw material remains to send. Transfer is the primary group while received is below 100 and material remains, else Create. The allowance is the Stock Settings `over_delivery_receipt_allowance` sent with the document, and the comparison is strict.

**Evidence** [subcontracting_order.js L644–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L644-L669) `<module>`; [subcontracting_order.py L106–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L106-L109) `SubcontractingOrder.onload`

---

<a id="e-subcon-073"></a>

### E-SUBCON-073 · When raw material remains to be sent

`calculation` · trigger `client` · applies to Subcontracting Order · confidence high

Material remains when for any supplied row the required quantity increased by the over transfer allowance percentage exceeds `supplied_qty` minus `returned_qty`. The percentage is the Buying Settings `over_transfer_allowance` sent with the document.

**Formula**

required_qty * (1 + over_transfer_allowance / 100) &gt; supplied_qty - returned_qty

**Evidence** [subcontracting_order.js L692–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L692-L698) `<module>`; [subcontracting_order.py L102–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L102-L105) `SubcontractingOrder.onload`

---

<a id="e-subcon-074"></a>

### E-SUBCON-074 · Default warehouses flow to order rows

`defaulting` · trigger `client` · applies to Subcontracting Order · confidence high

A new line takes the order `set_warehouse`. Changing `set_warehouse` or `set_reserve_warehouse` autofills the line warehouses or the supplied row reserve warehouses. The autofill writes the value into every row of the table only when a warehouse is given and the table has rows; clearing the header field leaves the rows unchanged.

**Evidence** [subcontracting_order.js L672–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L672-L690) `<module>`; [transaction.js L3453–3461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3453-L3461) `<module>`

---

<a id="e-subcon-075"></a>

### E-SUBCON-075 · Creating receipt and material transfer documents

`integration` · trigger `client` · applies to Subcontracting Order · confidence high

The receipt is created through `make_subcontracting_receipt` with the chosen lines or an empty list, and the transfer through `make_rm_stock_entry` for the order; both open the new unsaved document. Changing the company sets `letter_head` to the company `default_letter_head` when it has one, and otherwise leaves it unchanged.

**Evidence** [subcontracting_order.js L700–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L700-L723) `<module>`; [subcontracting_order.js L589–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L589-L591) `<module>`; [utils.js L583–591](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L583-L591) `<module>`

---

<a id="e-subcon-076"></a>

### E-SUBCON-076 · Receipt form grid and cancellation settings

`data-model` · trigger `client` · applies to Subcontracting Receipt · confidence high

Cancel All ignores Serial and Batch Bundle. Supplied rows can only be sorted, not added, item rows cannot be added by hand, and after submission the form reloads.

**Evidence** [subcontracting_receipt.js L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L9-L28) `<module>`; [subcontracting_receipt.js L171–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L171-L171) `<module>`

---

<a id="e-subcon-077"></a>

### E-SUBCON-077 · Receipt ledger views and purchase receipt button

`integration` · trigger `client` · applies to Subcontracting Receipt · confidence high

A submitted receipt offers the Stock Ledger and General Ledger views for its voucher number, and, when `is_return` is 0, creation of a Purchase Receipt through `make_purchase_receipt`. Both ledger views are filtered on the voucher number, the company, and dates from `posting_date` to the date of last modification; the General Ledger view is grouped by voucher, consolidated.

**Evidence** [subcontracting_receipt.js L34–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L34-L80) `<module>`

---

<a id="e-subcon-078"></a>

### E-SUBCON-078 · Return creation from a receipt

`automation` · trigger `client` · applies to Subcontracting Receipt · confidence high

A submitted non-return receipt with `per_returned` below 100 offers Subcontract Return. When there is rejected quantity to return, the user is asked (default yes) whether to return from the rejected warehouse, which calls the rejected-warehouse return method; otherwise the standard return is mapped.

**Evidence** [subcontracting_receipt.js L82–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L82-L131) `<module>`

---

<a id="e-subcon-079"></a>

### E-SUBCON-079 · Pulling items from subcontracting orders

`integration` · trigger `client` · applies to Subcontracting Receipt · confidence high

A draft receipt can pull from submitted orders of the company and supplier that are not Closed and have `per_received` below 100. A supplier must be chosen first. The filter on `per_received` is strictly below 100, so an order already received in full is not offered even if an over-receipt allowance would permit more.

**Refused when**

- No supplier is selected.

**Evidence** [subcontracting_receipt.js L133–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L133-L160) `<module>`

---

<a id="e-subcon-080"></a>

### E-SUBCON-080 · Consumed quantity editability and draft helpers

`defaulting` · trigger `client` · applies to Subcontracting Receipt · confidence high

On a draft, `consumed_qty` of supplied rows is read-only when the consumption basis is BOM. Quality inspection actions are set up for a saved, non-return receipt that is draft or allows inspection after submission. On a saved, non-return receipt that is a draft or has `allow_to_make_qc_after_submission`, the shared controller offers Create Quality Inspection(s) to users who may create a Quality Inspection. It limits the row `quality_inspection` picker to records with `docstatus` below 2, the inspection type Incoming, this document, the row item and the row, and prefills those values when a new inspection is made from a saved document. The `allow_to_make_qc_after_submission` value is the Stock Settings `allow_to_make_quality_inspection_after_purchase_or_delivery`, sent only for submitted receipts.

**Evidence** [subcontracting_receipt.js L162–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L162-L166) `<module>`; [subcontracting_receipt.js L329–338](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L329-L338) `<module>`; [transaction.js L426–498](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L426-L498) `<module>`; [transaction.js L3212–3219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3212-L3219) `<module>`; [subcontracting_receipt.py L126–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L126-L141) `SubcontractingReceipt.onload`

---

<a id="e-subcon-081"></a>

### E-SUBCON-081 · Fetching secondary items

`integration` · trigger `client` · applies to Subcontracting Receipt · confidence high

The secondary items button is shown only on a saved draft receipt (`docstatus` 0). It calls `get_secondary_items` on the receipt with rate recalculation and refreshes the form.

**Evidence** [subcontracting_receipt.js L182–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L182-L198) `<module>`; [subcontracting_receipt.json L671–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L671-L677) `<module>`

---

<a id="e-subcon-082"></a>

### E-SUBCON-082 · Receipt warehouse and account pickers

`validation` · trigger `client` · applies to Subcontracting Receipt · confidence high

Accepted, rejected and supplier warehouses (header and rows) offer only non-group warehouses of the company; cost centres are limited to the company and the line expense account uses the expense account search. Header warehouses autofill the rows. The supplier is declared as the dynamic link party, the contact and supplier address pickers use the shared contact and address queries, and billing and shipping address use the company address query. The autofill from a header warehouse writes every item row only when a value is given.

**Evidence** [subcontracting_receipt.js L200–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L200-L272) `<module>`; [subcontracting_receipt.js L174–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L174-L180) `<module>`; [subcontracting_receipt.js L562–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L562-L565) `<module>`; [subcontracting_receipt.js L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L31-L31) `<module>`; [subcontracting_receipt.js L210–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L210-L217) `<module>`; [transaction.js L3453–3461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/controllers/transaction.js#L3453-L3461) `<module>`

---

<a id="e-subcon-083"></a>

### E-SUBCON-083 · Receipt batch and bundle pickers

`validation` · trigger `client` · applies to Subcontracting Receipt · confidence high

Line batches are limited to the item. Bundle pickers require the item (raw material item for supplied rows), the voucher type, this voucher or none, and not cancelled. Raw material batches are searched in the supplier warehouse.

**Evidence** [subcontracting_receipt.js L274–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L274-L314) `<module>`; [subcontracting_receipt.js L317–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L317-L327) `<module>`

---

<a id="e-subcon-084"></a>

### E-SUBCON-084 · New batch and bundle records are prefilled

`defaulting` · trigger `client` · applies to Subcontracting Receipt · confidence high

Creating a new record from a receipt field prefills values: a new batch from an item row gets the row item; a new serial and batch bundle from an item row (accepted or rejected) gets the row item and the voucher type; one from a supplied row gets `rm_item_code` and the voucher type. The batch field of supplied rows gets no prefill.

**Evidence** [subcontracting_receipt.js L340–379](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L340-L379) `<module>`

---

<a id="e-subcon-085"></a>

### E-SUBCON-085 · Resetting the raw material table

`automation` · trigger `client` · applies to Subcontracting Receipt · confidence high

Reset clears `supplied_items`, sets the posting time to now unless `set_posting_time` is on, calls `reset_raw_materials` and then saves.

**Evidence** [subcontracting_receipt.js L381–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L381-L398) `<module>`

---

<a id="e-subcon-086"></a>

### E-SUBCON-086 · Server recalculation after receipt edits

`calculation` · trigger `client` · applies to Subcontracting Receipt · confidence high

Changing a line item, quantity, rejected or process loss quantity or rate, removing lines, changing consumed quantity, or changing or removing additional costs calls the server `set_missing_values` and refreshes. Changing `expense_account` of an additional cost row does not call the server; it only sets the account currency (see [E-SUBCON-300](/kb/rules/e-subcon-3/#e-subcon-300)). Changing `item_code` of a row also triggers the call.

**Evidence** [subcontracting_receipt.js L401–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L401-L435) `<module>`; [subcontracting_receipt.js L448–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L448-L450) `<module>`; [subcontracting_receipt.js L522–525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L522-L525) `<module>`; [subcontracting_receipt.js L567–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L567-L575) `<module>`

---

<a id="e-subcon-087"></a>

### E-SUBCON-087 · Removing a finished good line

`automation` · trigger `client` · applies to Subcontracting Receipt · confidence high

Removing a line also removes supplied rows whose `reference_name` is that line and any item rows (secondary items) that reference it.

**Evidence** [subcontracting_receipt.js L437–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L437-L446) `<module>`

---

<a id="e-subcon-088"></a>

### E-SUBCON-088 · Serial and batch selection for accepted quantity

`calculation` · trigger `client` · applies to Subcontracting Receipt · confidence high

For an item tracked by batch or serial number, the selector direction is Inward when `qty` is above 0 and Outward otherwise. The chosen bundle is linked, bundle mode is used, and `qty` becomes the absolute total divided by `conversion_factor` (1 when empty), negated for returns; a chosen warehouse is copied. The `conversion_factor` is first rounded to its field precision.

**Formula**

qty = ±|bundle total| / conversion_factor

**Evidence** [subcontracting_receipt.js L452–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L452-L484) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-089"></a>

### E-SUBCON-089 · Serial and batch selection for rejected quantity

`calculation` · trigger `client` · applies to Subcontracting Receipt · confidence high

For an item tracked by batch or serial number, the selector direction is Inward when `rejected_qty` is above 0 and Outward otherwise. The chosen bundle is linked, bundle mode is used, and `rejected_qty` becomes the absolute total divided by `conversion_factor` (1 when empty), negated for returns; a warehouse returned by the selector is written to `rejected_warehouse`.

**Formula**

rejected_qty = ±|bundle total| / conversion_factor

**Evidence** [subcontracting_receipt.js L486–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L486-L519) `<module>`

---

<a id="e-subcon-090"></a>

### E-SUBCON-090 · Serial and batch selection for consumed material

`calculation` · trigger `client` · applies to Subcontracting Receipt · confidence high

For a tracked raw material the selector works on the supplier warehouse, Outward when the consumed quantity is above 0 and Inward otherwise, and sets `consumed_qty` to the absolute bundle total divided by `conversion_factor` (1 when empty), negated for returns.

**Evidence** [subcontracting_receipt.js L527–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.js#L527-L558) `<module>`

---

<a id="e-subcon-091"></a>

### E-SUBCON-091 · Inward order line quantity change

`calculation` · trigger `client` · applies to Subcontracting Inward Order · confidence high

Changing a line quantity writes it to `fg_item_qty` of the service line at the same position, and sets the service `qty` to the line quantity times the sales order line `qty` divided by its `fg_item_qty`, rounded to the service quantity precision. This script does not recompute the service row amount.

**Formula**

service qty = qty * SO line qty / SO line fg_item_qty

**Evidence** [subcontracting_inward_order.js L6–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L6-L22) `<module>`

---

<a id="e-subcon-092"></a>

### E-SUBCON-092 · Inward order rows stay paired

`automation` · trigger `client` · applies to Subcontracting Inward Order · confidence high

Order lines cannot be added by hand, and removing a line removes the service line at the same position.

**Evidence** [subcontracting_inward_order.js L23–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L23-L28) `<module>`; [subcontracting_inward_order.js L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L33-L33) `<module>`

---

<a id="e-subcon-093"></a>

### E-SUBCON-093 · Inward order pickers

`validation` · trigger `client` · applies to Subcontracting Inward Order · confidence high

The customer warehouse must be an enabled, non-group, non-rejected warehouse of the company belonging to the customer. Delivery warehouses must be such warehouses with no customer. Sales orders offered are submitted and subcontracted, and BOMs must be active. The `bom` picker is not restricted to the row item.

**Evidence** [subcontracting_inward_order.js L35–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L35-L86) `<module>`

---

<a id="e-subcon-094"></a>

### E-SUBCON-094 · Inward order source and default delivery warehouse

`defaulting` · trigger `client` · applies to Subcontracting Inward Order · confidence high

Changing the default delivery warehouse writes it to every line. Changing `sales_order` empties service, item and received tables and maps the sales order through `make_subcontracting_inward_order`. `secondary_items` is not cleared by the change of sales order.

**Evidence** [subcontracting_inward_order.js L89–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L89-L114) `<module>`; [subcontracting_inward_order.json L295–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.json#L295-L301) `<module>`

---

<a id="e-subcon-095"></a>

### E-SUBCON-095 · Inward order close and re-open

`state` · trigger `client` · applies to Subcontracting Inward Order · confidence high

On a submitted order, a user with submit permission sees Re-open when Closed and Close otherwise, which call `update_subcontracting_inward_order_status` and reload.

**Evidence** [subcontracting_inward_order.js L117–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L117-L132) `<module>`; [subcontracting_inward_order.js L192–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L192-L205) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-096"></a>

### E-SUBCON-096 · Inward order material actions

`state` · trigger `client` · applies to Subcontracting Inward Order · confidence high

The buttons described here are built only for a submitted order (`docstatus` 1) whose status is not Closed; a draft or cancelled order offers none of them. If any customer provided material has `received_qty` minus `work_order_qty` minus `returned_qty` above 0, returning raw materials is offered, plus Work Order while `per_produced` is below 100. Receiving material from the customer is offered while `per_produced` is below 100. These buttons are not tied to submit permission.

**Conditions**

- The order has `docstatus` 1 and its `status` is not Closed.

**Evidence** [subcontracting_inward_order.js L133–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L133-L160) `<module>`; [subcontracting_inward_order.js L116–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L116-L133) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-subcon-097"></a>

### E-SUBCON-097 · Inward order delivery and return actions

`state` · trigger `client` · applies to Subcontracting Inward Order · confidence high

These actions are built only for a submitted order (`docstatus` 1) whose status is not Closed. Delivery is offered once `per_produced` is above 0 while `per_delivered` is below 100, or when overproduced delivery is allowed and a line has produced more than delivered. Finished goods return is offered when `per_delivered` is above 0 and `per_returned` below 100. The highlighted group is Receive while `per_produced` is below 100; otherwise Create while `per_delivered` is below 100; otherwise Return while `per_returned` is below 100; otherwise none is set.

**Conditions**

- The order has `docstatus` 1 and its `status` is not Closed.

**Evidence** [subcontracting_inward_order.js L161–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L161-L186) `<module>`; [subcontracting_inward_order.js L116–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L116-L133) `<module>`

---

<a id="e-subcon-098"></a>

### E-SUBCON-098 · Inward order document creation calls

`integration` · trigger `client` · applies to Subcontracting Inward Order · confidence high

The actions call `make_work_order`, `make_rm_stock_entry_inward`, `make_rm_return`, `make_subcontracting_delivery` and `make_subcontracting_return` on the order; the work order call reloads the order and the others open the returned draft.

**Evidence** [subcontracting_inward_order.js L207–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.js#L207-L265) `<module>`

---

<a id="e-subcon-099"></a>

### E-SUBCON-099 · Subcontracting BOM pickers

`validation` · trigger `client` · applies to Subcontracting BOM · confidence high

The finished good picker offers subcontracted items, the BOM picker the BOMs of the chosen finished good, and the service item picker only enabled non-stock items (`is_stock_item` 0). The finished good query offers stock items (`is_stock_item` 1) flagged `is_sub_contracted_item` that have a default BOM or whose template has one.

**Evidence** [subcontracting_bom.js L9–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.js#L9-L32) `<module>`; [queries.py L374–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L374-L391) `subcontracted_item_query`

---

<a id="e-subcon-100"></a>

### E-SUBCON-100 · Order list status colours

`report` · trigger `client` · applies to Subcontracting Order · confidence high

List colours: Draft red, Open orange, Partially Received yellow, Completed and Closed green, Partial Material Transferred purple, Material Transferred blue, Cancelled red.

**Evidence** [subcontracting_order_list.js L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order_list.js#L4-L22) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-101"></a>

### E-SUBCON-101 · Receipt list status colours

`report` · trigger `client` · applies to Subcontracting Receipt · confidence high

List colours: Draft red, Return and Return Issued grey, Completed green; other statuses have none.

**Evidence** [subcontracting_receipt_list.js L4–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt_list.js#L4-L18) `<module>`

---

<a id="e-subcon-102"></a>

### E-SUBCON-102 · Inward order list status colours

`report` · trigger `client` · applies to Subcontracting Inward Order · confidence high

List colours: Draft and Cancelled red, Open orange, Ongoing yellow, Produced blue, Delivered green, Returned and Closed grey.

**Evidence** [subcontracting_inward_order_list.js L4–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order_list.js#L4-L22) `<module>`

---

<a id="e-subcon-103"></a>

### E-SUBCON-103 · Common filters of the inward subcontracting reports

`report` · trigger `report:Subcontracted Items To Be Delivered, report:Subcontracted Raw Materials To Be Received` · applies to Subcontracting Inward Order · confidence high

The inward reports require a company (user default) and a date range defaulted from one month before today to today, with an optional customer. Items To Be Delivered and Raw Materials To Be Received use exactly these. The company, from date and to date are mandatory. The summary report adds its own order filter ([E-SUBCON-104](/kb/rules/e-subcon-1/#e-subcon-104)).

**Evidence** [subcontracting_inward_report_filters.js L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/subcontracting_inward_report_filters.js#L1-L32) `<module>`; [subcontracted_items_to_be_delivered.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_items_to_be_delivered/subcontracted_items_to_be_delivered.js#L1-L3) `<module>`; [subcontracted_raw_materials_to_be_received.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracted_raw_materials_to_be_received/subcontracted_raw_materials_to_be_received.js#L1-L3) `<module>`; [subcontracting_inward_order_summary.js L1–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracting_inward_order_summary/subcontracting_inward_order_summary.js#L1-L3) `<module>`

---

<a id="e-subcon-104"></a>

### E-SUBCON-104 · Order filter of the inward order summary

`report` · trigger `report:Subcontracting Inward Order Summary` · applies to Subcontracting Inward Order · confidence high

The summary adds an optional inward order filter offering submitted orders of the company dated within the range and, when chosen, of the customer.

**Evidence** [subcontracting_inward_order_summary.js L1–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/report/subcontracting_inward_order_summary/subcontracting_inward_order_summary.js#L1-L28) `<module>`

---

<a id="e-subcon-105"></a>

### E-SUBCON-105 · Fields returned by subcontracting BOM lookups

`data-model` · trigger `called-by:subcontracting BOM lookups` · applies to Subcontracting BOM · confidence high

Lookups of subcontracting BOMs return `finished_good`, `finished_good_qty`, `finished_good_uom`, `service_item`, `service_item_qty`, `service_item_uom` and `conversion_factor`. These are the field list that the lookups by finished good and by service item read from Subcontracting BOM.

**Evidence** [subcontracting_bom.py L143–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L143-L151) `<module>`; [subcontracting_bom.py L233–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L233-L242) `get_subcontracting_boms_for_service_item`

---

<a id="e-subcon-106"></a>

### E-SUBCON-106 · Charge types calculated from a previous row

`data-model` · trigger `called-by:get_tax_terms` · applies to Subcontracting Receipt · confidence high

The tax charge types treated as depending on another row are On Previous Row Amount and On Previous Row Total. The constant is consulted when order taxes are compared for combining orders ([E-SUBCON-293](/kb/rules/e-subcon-3/#e-subcon-293)).

**Evidence** [subcontracting_receipt.py L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L32-L32) `<module>`; [subcontracting_receipt.py L2079–2083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L2079-L2083) `get_tax_terms`

---

<a id="e-subcon-107"></a>

### E-SUBCON-107 · Subcontracting BOM validation sequence and derived factor

`validation` · trigger `validate, before_save` · applies to Subcontracting BOM · confidence high

Saving checks the finished good, its BOM, the service item, the quantities and active uniqueness, in that order. Before saving, `conversion_factor` is set to `service_item_qty` divided by `finished_good_qty`, without rounding in this step.

**Formula**

conversion_factor = service_item_qty / finished_good_qty

**Evidence** [subcontracting_bom.py L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L33-L41) `SubcontractingBOM.validate`; [subcontracting_bom.py L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L107-L108) `SubcontractingBOM.set_conversion_factor`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-108"></a>

### E-SUBCON-108 · Finished good must be an enabled, subcontracted stock item with a BOM

`validation` · trigger `validate` · applies to Subcontracting BOM · confidence high

The `finished_good` item is checked in this order: it must not be `disabled`, it must be a stock item (`is_stock_item`), it must have a `default_bom` on the item or one found by the default BOM lookup (an active, default, submitted BOM of the item, or failing that of its template `variant_of`), and it must be flagged `is_sub_contracted_item`.

**Refused when**

- The finished good is disabled.
- The finished good is not a stock item.
- The finished good has no default BOM.
- The finished good is not a subcontracted item.

**Evidence** [subcontracting_bom.py L43–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L43-L61) `SubcontractingBOM.validate_finished_good`; [get_item_details.py L2129–2143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2129-L2143) `get_default_bom`

---

<a id="e-subcon-109"></a>

### E-SUBCON-109 · Finished good BOM must belong to the item or its template

`validation` · trigger `validate` · applies to Subcontracting BOM · confidence high

The BOM in `finished_good_bom` must be built for the finished good or for the template it is a variant of. While the record has `is_active` on, that BOM must also be active and submitted (`docstatus` 1).

**Refused when**

- The BOM does not belong to the item.
- The BOM is not both active and submitted.

**Evidence** [subcontracting_bom.py L63–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L63-L76) `SubcontractingBOM.validate_finished_good_bom`; [subcontracting_bom.py L122–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L122-L125) `get_applicable_bom_items`

---

<a id="e-subcon-110"></a>

### E-SUBCON-110 · Service item must be an enabled non-stock item

`validation` · trigger `validate` · applies to Subcontracting BOM · confidence high

The `service_item` must not be disabled and must not be a stock item.

**Refused when**

- The service item is disabled.
- The service item is a stock item.

**Evidence** [subcontracting_bom.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L78-L88) `SubcontractingBOM.validate_service_item`

---

<a id="e-subcon-111"></a>

### E-SUBCON-111 · Subcontracting BOM quantities must be positive

`validation` · trigger `validate` · applies to Subcontracting BOM · confidence high

Both `finished_good_qty` and `service_item_qty` must be greater than zero; a missing value counts as zero.

**Refused when**

- A quantity is zero or negative.

**Evidence** [subcontracting_bom.py L90–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L90-L93) `SubcontractingBOM.validate_quantities`

---

<a id="e-subcon-112"></a>

### E-SUBCON-112 · One active Subcontracting BOM per finished good

`validation` · trigger `validate` · applies to Subcontracting BOM · confidence high

An active record is refused when another active Subcontracting BOM exists for the same finished good. Inactive records are not checked.

**Refused when**

- Another active Subcontracting BOM exists for the finished good.

**Evidence** [subcontracting_bom.py L95–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L95-L105) `SubcontractingBOM.validate_is_active`

---

<a id="e-subcon-113"></a>

### E-SUBCON-113 · BOM chosen for a subcontracted finished good

`defaulting` · trigger `populate_items_table of subcontracting orders and inward orders` · applies to Subcontracting BOM, Subcontracting Inward Order, Subcontracting Order · confidence high

The BOM is the `finished_good_bom` of the active Subcontracting BOM for the item; failing that the `default_bom` of the item, and failing that the default BOM of its template (`variant_of`). The default BOM of a template is its active, default and submitted BOM. When none of the three sources gives a BOM, the order line gets no BOM.

**Evidence** [subcontracting_bom.py L111–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L111-L119) `get_finished_good_bom`; [subcontracting_inward_order.py L260–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L260-L260) `SubcontractingInwardOrder.populate_items_table`; [subcontracting_order.py L402–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.py#L402-L402) `SubcontractingOrder.populate_items_table`; [get_item_details.py L2129–2143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L2129-L2143) `get_default_bom`

---

<a id="e-subcon-114"></a>

### E-SUBCON-114 · BOM search for a finished good

`validation` · trigger `api:finished_good_bom_query (the finished good BOM picker on the Subcontracting BOM and Subcontracting Order forms)` · applies to Subcontracting BOM, Subcontracting Order · confidence high

`finished_good_bom_query` is callable from the client. It takes `finished_good` out of the filters, and when that value is missing or is not text it returns an empty list. Otherwise the general BOM search runs restricted to BOMs of the finished good and of its template, with the typed text, search field, start, page length and remaining filters passed on. The search lists only submitted (`docstatus` 1) and active (`is_active` 1) BOMs that match the typed text, under the user record restrictions, ordered by where the text occurs in the name, then `idx` descending, then name, 20 per page by default. Other filters sent by the caller, such as the company from the order line picker, stay in force.

**Evidence** [subcontracting_bom.py L128–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L128-L140) `finished_good_bom_query`; [subcontracting_bom.js L9–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.js#L9-L32) `<module>`; [subcontracting_order.js L103–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_order/subcontracting_order.js#L103-L119) `<module>`; [queries.py L396–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/queries.py#L396-L423) `bom`; [subcontracting_bom.py L122–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L122-L125) `get_applicable_bom_items`

---

<a id="e-subcon-115"></a>

### E-SUBCON-115 · Lookups require order read access

`permission` · trigger `get_subcontracting_boms_for_finished_goods, get_subcontracting_boms_for_service_item` · applies to Subcontracting BOM · confidence high

The Subcontracting BOM lookups are refused unless the user may read Purchase Order or Sales Order. The same check applies when server code calls the lookups, for example while a Purchase Order, a Material Request or a Job Card builds subcontracting rows.

**Refused when**

- Permission error when neither order type is readable.

**Edge cases**

- A user who can create the calling document but cannot read either order type is refused.

**Evidence** [subcontracting_bom.py L154–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L154-L157) `check_order_read_permission`; [subcontracting_bom.py L213–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L213-L215) `get_subcontracting_boms_for_finished_goods`; [subcontracting_bom.py L233–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L233-L235) `get_subcontracting_boms_for_service_item`; [purchase_order.py L796–798](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L796-L798) `<module>`; [material_request.py L757–757](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L757-L757) `<module>`; [job_card.py L2534–2534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2534-L2534) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-116"></a>

### E-SUBCON-116 · Active Subcontracting BOM lookup by finished good

`integration` · trigger `whitelisted call from purchase and sales order forms, material request, job card` · applies to Subcontracting BOM · confidence high

For one finished good the active record is returned; for a list, a map keyed by finished good. Nothing supplied or nothing found gives an empty result.

**Evidence** [subcontracting_bom.py L212–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L212-L230) `get_subcontracting_boms_for_finished_goods`

---

<a id="e-subcon-117"></a>

### E-SUBCON-117 · Active Subcontracting BOM lookup by service item

`integration` · trigger `whitelisted call from purchase and sales order forms` · applies to Subcontracting BOM · confidence high

All active records using the service item are returned keyed by finished good, so two records for one finished good would leave only one. No service item or no match gives an empty map. Saving a second active record for the same finished good is refused, so the collision does not arise through normal saves.

**Evidence** [subcontracting_bom.py L233–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L233-L243) `get_subcontracting_boms_for_service_item`; [subcontracting_bom.py L88–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L88-L98) `SubcontractingBOM.validate_is_active`

---

<a id="e-subcon-118"></a>

### E-SUBCON-118 · Which order rows are kept at the BOM ratio

`validation` · trigger `before_validate of Purchase Order and Sales Order (sync_service_and_finished_good_qty)` · applies to Purchase Order, Sales Order · confidence high

Only a subcontracted document (`is_subcontracted`) is touched, and only rows having both `fg_item` and `item_code`. A row is adjusted when an active Subcontracting BOM exists for its finished good and the row item is that record service item. A row with no `uom` and no `qty` takes the service item unit; rows in any other unit are left alone.

**Evidence** [subcontracting_bom.py L160–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L160-L185) `sync_service_and_finished_good_qty`; [purchase_order.py L212–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L212-L213) `PurchaseOrder.before_validate`; [sales_order.py L289–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/sales_order/sales_order.py#L289-L290) `SalesOrder.before_validate`

---

<a id="e-subcon-119"></a>

### E-SUBCON-119 · Which of service qty and finished good qty drives the other

`calculation` · trigger `called-by:sync_service_and_finished_good_qty (before_validate of Purchase Order and Sales Order)` · applies to Purchase Order, Sales Order, Subcontracting BOM · confidence high

Both quantities are first rounded to their field precision. For a saved row, a change of `qty` or `fg_item_qty` against the last saved values at that precision is detected, and a changed finished good with unchanged service qty also counts as a finished good change. For a new row, a supplied `qty` and a non-zero `fg_item_qty` count as changes. Only when exactly one side changed is the other recomputed: service qty = finished good qty times `service_item_qty` / `finished_good_qty`, or the inverse. When both or neither changed, both are kept. The recomputed quantity is rounded to the precision of the field being written. On a new row where both a quantity is supplied and the finished good quantity is non-zero, neither is changed.

**Formula**

qty = fg_item_qty * service_item_qty / finished_good_qty (or fg_item_qty = qty * finished_good_qty / service_item_qty)

**Evidence** [subcontracting_bom.py L188–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L188-L205) `sync_row_qty`; [subcontracting_bom.py L208–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_bom/subcontracting_bom.py#L208-L210) `has_qty_changed`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-subcon-120"></a>

### E-SUBCON-120 · Inward order load flag for overproduced delivery

`defaulting` · trigger `onload` · applies to Subcontracting Inward Order · confidence high

Loading the form passes the Selling Settings value `allow_delivery_of_overproduced_qty` to the screen.

**Evidence** [subcontracting_inward_order.py L69–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_inward_order/subcontracting_inward_order.py#L69-L73) `SubcontractingInwardOrder.onload`

---
