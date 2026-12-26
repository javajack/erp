---
title: "E-MFG-REST: rules 001 to 123"
description: "Rule catalogue for Remaining manufacturing documents and reports, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Remaining manufacturing documents and reports](/kb/manufacturing/e-mfg-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-rest-001"></a>

### E-MFG-REST-001 · Blanket Order naming and document nature

`naming` · trigger `validate` · applies to Blanket Order · confidence high

A Blanket Order is an agreement to buy or sell items at a fixed price over a period. Its name comes from the `naming_series` field, which is mandatory and offers the single series `MFG-BLR-.YYYY.-`. The document is submittable, keeps a change history (`track_changes`), allows quick entry, and is searched by `blanket_order_type` and `to_date`. A read-only, non-copied `amended_from` link records the cancelled order it amends.

**Evidence** [blanket_order.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L3-L5) `<module>`; [blanket_order.json L39–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L39-L45) `<module>`; [blanket_order.json L180–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L180-L188) `<module>`; [blanket_order.json L219–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L219-L219) `<module>`; [blanket_order.json L225–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L225-L225) `<module>`; [blanket_order.json L267–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L267-L268) `<module>`; [blanket_order.json L272–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L272-L272) `<module>`; [blanket_order.py L38–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L38-L70) `BlanketOrder`

---

<a id="e-mfg-rest-002"></a>

### E-MFG-REST-002 · Blanket Order type and party fields

`data-model` · trigger `validate` · applies to Blanket Order · confidence high

`blanket_order_type` is mandatory and is either Selling or Purchasing (blank until chosen). For Selling the form shows `customer` and the read-only `customer_name` fetched from the customer. For Purchasing it shows `supplier` and the read-only `supplier_name` fetched from the supplier. The definition itself does not mark `customer` or `supplier` as mandatory.

**Evidence** [blanket_order.json L46–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L46-L83) `<module>`; [blanket_order.py L38–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L38-L70) `BlanketOrder`

---

<a id="e-mfg-rest-003"></a>

### E-MFG-REST-003 · Blanket Order validity, company and order reference

`data-model` · trigger `validate` · applies to Blanket Order · confidence high

`from_date`, `to_date` and `company` are mandatory. Only `to_date` may be changed after submission, so the validity period can be extended or shortened on a submitted order. `order_no` holds the party's order number, and `order_date` is shown only when `order_no` is filled.

**Evidence** [blanket_order.json L88–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L88-L108) `<module>`; [blanket_order.json L205–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L205-L215) `<module>`; [blanket_order.py L38–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L38-L70) `BlanketOrder`

---

<a id="e-mfg-rest-004"></a>

### E-MFG-REST-004 · Blanket Order currency and price list fields

`data-model` · trigger `validate` · applies to Blanket Order · confidence high

`currency` is mandatory. `conversion_rate` (document currency to company currency) is mandatory and kept with precision 9. Selling orders show `selling_price_list` and Purchasing orders show `buying_price_list`. `price_list_currency` is read-only, and `plc_conversion_rate` (price list currency to company currency) has precision 9. The currency and price list section is collapsible, and its expression for this is true when `currency` is set and differs from the company currency.

**Evidence** [blanket_order.json L116–123](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L116-L123) `<module>`; [blanket_order.json L128–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L128-L168) `<module>`; [blanket_order.py L38–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L38-L70) `BlanketOrder`; [blanket_order.json L110–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L110-L116) `<module>`

---

<a id="e-mfg-rest-005"></a>

### E-MFG-REST-005 · Blanket Order items and terms

`data-model` · trigger `validate` · applies to Blanket Order · confidence high

The `items` table of Blanket Order Item rows is mandatory. Terms are held as an optional link `tc_name` to Terms and Conditions and an editable text `terms`.

**Evidence** [blanket_order.json L173–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L173-L179) `<module>`; [blanket_order.json L194–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L194-L204) `<module>`; [blanket_order.py L38–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L38-L70) `BlanketOrder`

---

<a id="e-mfg-rest-006"></a>

### E-MFG-REST-006 · Blanket Order permissions

`permission` · trigger `validate` · applies to Blanket Order · confidence medium

System Manager has full rights on Blanket Order, including create, read, write, delete, submit, cancel, report, export, email, print and share. Maintenance Manager, Maintenance User, Purchase Manager, Purchase User, Sales Manager and Sales User are given only the select right, which lets them pick a Blanket Order in a link field without opening or editing it. No role is given the amend right.

**Evidence** [blanket_order.json L228–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.json#L228-L265) `<module>`; [blanket_order.py L38–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L38-L70) `BlanketOrder`

---

<a id="e-mfg-rest-007"></a>

### E-MFG-REST-007 · Blanket Order Item identity fields

`data-model` · trigger `validate` · applies to Blanket Order Item · confidence high

Blanket Order Item is a child table row with change tracking and quick entry. `item_code` (link to Item) is mandatory and `item_name` is fetched from it. `party_item_code`, the other party's code for the item, is read-only, and `terms_and_conditions` is free text.

**Evidence** [blanket_order_item.json L22–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order_item/blanket_order_item.json#L22-L36) `<module>`; [blanket_order_item.json L92–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order_item/blanket_order_item.json#L92-L104) `<module>`; [blanket_order_item.json L112–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order_item/blanket_order_item.json#L112-L112) `<module>`; [blanket_order_item.json L116–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order_item/blanket_order_item.json#L116-L116) `<module>`; [blanket_order_item.py L8–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order_item/blanket_order_item.py#L8-L30) `BlanketOrderItem`

---

<a id="e-mfg-rest-008"></a>

### E-MFG-REST-008 · Blanket Order Item quantity and price fields

`data-model` · trigger `validate` · applies to Blanket Order Item · confidence high

`qty` is an optional decimal. `price_list_rate` (document currency) and `base_price_list_rate` (company currency) are read-only. `rate` (document currency) is mandatory and editable, while `base_rate` (company currency) is mandatory and read-only. `ordered_qty` is read-only and is not copied to amendments or duplicates.

**Evidence** [blanket_order_item.json L41–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order_item/blanket_order_item.json#L41-L87) `<module>`; [blanket_order_item.py L8–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order_item/blanket_order_item.py#L8-L30) `BlanketOrderItem`

---

<a id="e-mfg-rest-009"></a>

### E-MFG-REST-009 · Downtime Entry record and naming

`data-model` · trigger `validate` · applies to Downtime Entry · confidence high

A Downtime Entry records the time a workstation stood idle and why. It is not submittable, is named from `naming_series` (mandatory, series `DT-`), uses `workstation` as its title, allows import and quick entry and tracks changes. `workstation` and `operator` (an Employee) are mandatory, `stop_reason` is a mandatory choice and `remarks` is optional. The reasons offered are Excessive machine set up time, Unplanned machine maintenance, On-machine press checks, Machine operator errors, Machine malfunction, Electricity down and Other.

**Evidence** [downtime_entry.json L3–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L3-L6) `<module>`; [downtime_entry.json L25–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L25-L32) `<module>`; [downtime_entry.json L51–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L51-L58) `<module>`; [downtime_entry.json L71–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L71-L77) `<module>`; [downtime_entry.json L82–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L82-L93) `<module>`; [downtime_entry.json L140–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L140-L140) `<module>`; [downtime_entry.json L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L144-L145) `<module>`; [downtime_entry.py L11–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.py#L11-L37) `DowntimeEntry`

---

<a id="e-mfg-rest-010"></a>

### E-MFG-REST-010 · Downtime Entry time fields

`data-model` · trigger `validate` · applies to Downtime Entry · confidence high

`from_time` and `to_time` are mandatory date and time values. `downtime`, in minutes, is read-only on the form, so it is never typed by the user; how it is computed belongs to the server rules of the document.

**Evidence** [downtime_entry.json L33–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L33-L46) `<module>`; [downtime_entry.json L64–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L64-L70) `<module>`; [downtime_entry.py L11–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.py#L11-L37) `DowntimeEntry`

---

<a id="e-mfg-rest-011"></a>

### E-MFG-REST-011 · Downtime Entry permissions

`permission` · trigger `validate` · applies to Downtime Entry · confidence high

System Manager, Manufacturing User and Manufacturing Manager each may create, read, write, delete, report, export, email, print and share Downtime Entries.

**Evidence** [downtime_entry.json L103–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.json#L103-L138) `<module>`; [downtime_entry.py L11–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/downtime_entry/downtime_entry.py#L11-L37) `DowntimeEntry`

---

<a id="e-mfg-rest-012"></a>

### E-MFG-REST-012 · Manufacturing Settings is a single record

`permission` · trigger `validate` · applies to Manufacturing Settings · confidence high

Manufacturing Settings is a single settings record with change tracking. Only the Manufacturing Manager role is listed, with create, read, write and share rights.

**Evidence** [manufacturing_settings.json L273–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L273-L273) `<module>`; [manufacturing_settings.json L281–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L281-L287) `<module>`; [manufacturing_settings.json L293–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L293-L293) `<module>`; [manufacturing_settings.py L14–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L14-L44) `ManufacturingSettings`

---

<a id="e-mfg-rest-013"></a>

### E-MFG-REST-013 · Settings: material consumption and backflush

`data-model` · trigger `validate` · applies to Manufacturing Settings · confidence high

`material_consumption` (default off) allows materials to be consumed without immediately manufacturing finished goods against a Work Order. `get_rm_cost_from_consumption_entry` (default off) is shown only when `material_consumption` is on. `backflush_raw_materials_based_on` chooses BOM (default) or Material Transferred for Manufacture. `validate_components_quantities_per_bom` (default off) is shown only when the backflush choice is BOM.

**Settings**

- Manufacturing Settings `material_consumption`, `backflush_raw_materials_based_on` and dependants

**Evidence** [manufacturing_settings.json L108–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L108-L121) `<module>`; [manufacturing_settings.json L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L191-L197) `<module>`; [manufacturing_settings.json L212–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L212-L218) `<module>`; [manufacturing_settings.py L14–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L14-L44) `ManufacturingSettings`

---

<a id="e-mfg-rest-014"></a>

### E-MFG-REST-014 · Settings: over production and completion

`data-model` · trigger `validate` · applies to Manufacturing Settings · confidence high

`overproduction_percentage_for_sales_order` and `overproduction_percentage_for_work_order` are percentages with no default in the definition. `complete_work_order_based_on` decides what counts towards completing a Work Order: Manufactured Qty plus Process Loss Qty (default) or Manufactured Qty alone. `transfer_extra_materials_percentage` lets users transfer additional material from stores to the work in progress warehouse.

**Evidence** [manufacturing_settings.json L90–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L90-L107) `<module>`; [manufacturing_settings.json L235–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L235-L240) `<module>`; [manufacturing_settings.py L14–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L14-L44) `ManufacturingSettings`

---

<a id="e-mfg-rest-015"></a>

### E-MFG-REST-015 · Settings: operations and job cards

`data-model` · trigger `validate` · applies to Manufacturing Settings · confidence high

`enable_operations_and_job_cards` (default off) allows operations in a BOM, for which Work Orders create Job Cards; the job card section is shown only when it is on. Further switches, all off by default, are `add_corrective_operation_cost_in_finished_good_valuation`, `enforce_time_logs` (every Job Card time log must have From Time and To Time) and `job_card_excess_transfer` (raw material may be transferred after the required quantity is met).

**Evidence** [manufacturing_settings.json L169–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L169-L174) `<module>`; [manufacturing_settings.json L184–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L184-L190) `<module>`; [manufacturing_settings.json L219–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L219-L225) `<module>`; [manufacturing_settings.json L255–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L255-L268) `<module>`; [manufacturing_settings.py L14–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L14-L44) `ManufacturingSettings`

---

<a id="e-mfg-rest-016"></a>

### E-MFG-REST-016 · Settings: capacity planning

`data-model` · trigger `validate` · applies to Manufacturing Settings · confidence high

The capacity planning section is shown only when `enable_operations_and_job_cards` is on. `disable_capacity_planning` defaults to off. While it is off the form also shows `allow_overtime` (default off, plan outside workstation working hours), `allow_production_on_holidays` (default off), `capacity_planning_for_days` (default 30, how far ahead operations are planned) and `mins_between_operations` (default 10 minutes).

**Evidence** [manufacturing_settings.json L48–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L48-L69) `<module>`; [manufacturing_settings.json L74–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L74-L89) `<module>`; [manufacturing_settings.json L129–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L129-L134) `<module>`; [manufacturing_settings.py L14–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L14-L44) `ManufacturingSettings`

---

<a id="e-mfg-rest-017"></a>

### E-MFG-REST-017 · Settings: BOM cost, Work Order editing and serial creation

`data-model` · trigger `validate` · applies to Manufacturing Settings · confidence high

Four switches default to off. `update_bom_costs_automatically` lets the scheduler refresh BOM cost from the latest valuation, price list or last purchase rates of raw materials. `allow_editing_of_items_and_quantities_in_work_order` lets users change raw materials and quantities of a Work Order, which are then not reset from the BOM. `set_op_cost_and_secondary_items_from_sub_assemblies` includes sub-assembly costs and secondary items in the finished goods of a multi-level Work Order without job cards. `make_serial_no_batch_from_work_order` creates serial numbers or batches for the finished good when a Work Order is submitted.

**Evidence** [manufacturing_settings.json L122–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L122-L128) `<module>`; [manufacturing_settings.json L162–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L162-L168) `<module>`; [manufacturing_settings.json L241–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L241-L254) `<module>`; [manufacturing_settings.py L14–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L14-L44) `ManufacturingSettings`

---

<a id="e-mfg-rest-018"></a>

### E-MFG-REST-018 · Material Request Plan Item: item, warehouses and request type

`data-model` · trigger `validate` · applies to Material Request Plan Item · confidence high

Material Request Plan Item is a Production Plan child row. `item_code` and `warehouse` are mandatory, and `item_name`, `description` and `schedule_date` are optional. `material_request_type` is blank or one of Purchase, Material Transfer, Material Issue, Manufacture, Subcontracting and Customer Provided. `from_warehouse` is shown only for Material Transfer. `uom` and `conversion_factor` (precision 9) are read-only.

**Evidence** [material_request_plan_item.json L42–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L42-L75) `<module>`; [material_request_plan_item.json L141–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L141-L160) `<module>`; [material_request_plan_item.json L192–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L192-L205) `<module>`; [material_request_plan_item.json L268–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L268-L268) `<module>`; [material_request_plan_item.json L281–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L281-L281) `<module>`; [material_request_plan_item.py L8–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.py#L8-L51) `MaterialRequestPlanItem`

---

<a id="e-mfg-rest-019"></a>

### E-MFG-REST-019 · Material Request Plan Item: quantities

`data-model` · trigger `validate` · applies to Material Request Plan Item · confidence high

`quantity` is the only mandatory quantity and is not copied. The following are read-only: `required_bom_qty`, `projected_qty`, `actual_qty` (default 0), `requested_qty` (default 0, may change after submission), `ordered_qty`, `reserved_qty_for_production`, `stock_reserved_qty`, `min_order_qty` and `safety_stock`, the last fetched from the item. Besides `quantity`, the fields `actual_qty`, `requested_qty`, `ordered_qty`, `reserved_qty_for_production`, `required_bom_qty`, `stock_reserved_qty` and `safety_stock` are also not copied to duplicates or amendments.

**Evidence** [material_request_plan_item.json L80–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L80-L112) `<module>`; [material_request_plan_item.json L126–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L126-L134) `<module>`; [material_request_plan_item.json L161–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L161-L191) `<module>`; [material_request_plan_item.json L223–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L223-L229) `<module>`; [material_request_plan_item.py L8–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.py#L8-L51) `MaterialRequestPlanItem`

---

<a id="e-mfg-rest-020"></a>

### E-MFG-REST-020 · Material Request Plan Item: origin references

`data-model` · trigger `validate` · applies to Material Request Plan Item · confidence high

`sales_order` is read-only. `from_bom` and `main_item_code` are read-only, not copied, shown only when filled, and mandatory when the parent plan has `reserve_stock` set. `sub_assembly_item_reference` is a hidden, read-only, non-copied reference.

**Evidence** [material_request_plan_item.json L119–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L119-L125) `<module>`; [material_request_plan_item.json L230–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L230-L247) `<module>`; [material_request_plan_item.json L252–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.json#L252-L261) `<module>`; [material_request_plan_item.py L8–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/material_request_plan_item/material_request_plan_item.py#L8-L51) `MaterialRequestPlanItem`

---

<a id="e-mfg-rest-021"></a>

### E-MFG-REST-021 · Operation master fields

`data-model` · trigger `validate` · applies to Operation · confidence high

An Operation is a manufacturing step. It is named by the user (autoname Prompt), may be renamed and imported and tracks changes. It holds a default `workstation`, a `description`, a `quality_inspection_template`, the flag `is_corrective_operation` (default off), a `sub_operations` table and the read-only `total_operation_time` in minutes.

**Evidence** [operation.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L3-L5) `<module>`; [operation.json L28–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L28-L36) `<module>`; [operation.json L43–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L43-L49) `<module>`; [operation.json L56–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L56-L67) `<module>`; [operation.json L97–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L97-L108) `<module>`; [operation.json L117–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L117-L117) `<module>`; [operation.json L148–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L148-L148) `<module>`; [operation.py L10–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.py#L10-L29) `Operation`

---

<a id="e-mfg-rest-022"></a>

### E-MFG-REST-022 · Operation batch size setting

`data-model` · trigger `validate` · applies to Operation · confidence high

`create_job_card_based_on_batch_size` defaults to off. `batch_size` is a non-negative whole number, default 1, that is shown and mandatory only when that flag is on.

**Evidence** [operation.json L72–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L72-L86) `<module>`; [operation.py L10–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.py#L10-L29) `Operation`

---

<a id="e-mfg-rest-023"></a>

### E-MFG-REST-023 · Operation permissions

`permission` · trigger `validate` · applies to Operation · confidence high

Manufacturing User and Manufacturing Manager may create, read, write, delete, import, export and share Operations. Only Manufacturing Manager also has the report right.

**Evidence** [operation.json L120–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.json#L120-L140) `<module>`; [operation.py L10–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.py#L10-L29) `Operation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-024"></a>

### E-MFG-REST-024 · Plant Floor master fields

`data-model` · trigger `validate` · applies to Plant Floor · confidence high

A Plant Floor is named after its unique `floor_name` and may be renamed. `company` and `warehouse` can be set only once. The workstations dashboard tab appears once the record is saved, and the stock summary tab only when it is saved and has a warehouse. `floor_name` is unique but not flagged mandatory, and the list view is the default view. The tabs hold the HTML areas `plant_dashboard` and `stock_summary`.

**Evidence** [plant_floor.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.json#L3-L4) `<module>`; [plant_floor.json L24–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.json#L24-L40) `<module>`; [plant_floor.json L50–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.json#L50-L74) `<module>`; [plant_floor.json L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.json#L84-L84) `<module>`; [plant_floor.py L11–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L11-L23) `PlantFloor`; [plant_floor.json L35–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.json#L35-L40) `<module>`; [plant_floor.json L62–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.json#L62-L67) `<module>`; [plant_floor.json L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.json#L6-L6) `<module>`

---

<a id="e-mfg-rest-025"></a>

### E-MFG-REST-025 · Plant Floor permissions

`permission` · trigger `validate` · applies to Plant Floor · confidence high

System Manager may create, read, write, delete, report, export, email, print and share Plant Floors. Manufacturing User has only the select right.

**Evidence** [plant_floor.json L87–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.json#L87-L102) `<module>`; [plant_floor.py L11–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.py#L11-L23) `PlantFloor`

---

<a id="e-mfg-rest-026"></a>

### E-MFG-REST-026 · Production Plan Item: item, BOM and planned quantity

`data-model` · trigger `validate` · applies to Production Plan Item · confidence high

Each Production Plan Item row, with a random name, requires `item_code`, `bom_no`, `planned_qty` (not negative), `stock_uom` (read-only) and `planned_start_date` (default today). `include_exploded_items` defaults to on. `warehouse` is optional, `description` is read-only and `process_loss_percentage` is a read-only percentage that Work Orders include.

**Evidence** [production_plan_item.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L4-L4) `<module>`; [production_plan_item.json L37–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L37-L89) `<module>`; [production_plan_item.json L94–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L94-L109) `<module>`; [production_plan_item.json L146–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L146-L169) `<module>`; [production_plan_item.json L241–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L241-L241) `<module>`; [production_plan_item.json L247–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L247-L247) `<module>`; [production_plan_item.py L8–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.py#L8-L40) `ProductionPlanItem`

---

<a id="e-mfg-rest-027"></a>

### E-MFG-REST-027 · Production Plan Item: progress quantities

`data-model` · trigger `validate` · applies to Production Plan Item · confidence high

`pending_qty` (default 0), `ordered_qty` (default 0) and `produced_qty` (default 0) are read-only progress figures. `produced_qty` is also not copied.

**Evidence** [production_plan_item.json L115–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L115-L141) `<module>`; [production_plan_item.py L8–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.py#L8-L40) `ProductionPlanItem`

---

<a id="e-mfg-rest-028"></a>

### E-MFG-REST-028 · Production Plan Item: source references

`data-model` · trigger `validate` · applies to Production Plan Item · confidence high

A planned row can point to its source: `sales_order` with `sales_order_item` or `sales_order_packed_item`, or `material_request` with `material_request_item`. `product_bundle_item` records the bundle parent, and `item_reference` and `temporary_name` are hidden linking keys. The order, request and bundle links are read-only and the item row keys are hidden. `sales_order_item`, `sales_order_packed_item` and `product_bundle_item` are not copied to duplicates or amendments.

**Evidence** [production_plan_item.json L175–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L175-L199) `<module>`; [production_plan_item.json L204–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.json#L204-L238) `<module>`; [production_plan_item.py L8–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item/production_plan_item.py#L8-L40) `ProductionPlanItem`

---

<a id="e-mfg-rest-029"></a>

### E-MFG-REST-029 · Production Plan Item Reference rows

`data-model` · trigger `validate` · applies to Production Plan Item Reference · confidence high

A Production Plan Item Reference row maps a combined planned item back to its sources. It stores `item_reference`, the `sales_order`, the `sales_order_item` and the `qty` taken from it; none is mandatory in the definition. Changes are tracked.

**Evidence** [production_plan_item_reference.json L14–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item_reference/production_plan_item_reference.json#L14-L38) `<module>`; [production_plan_item_reference.json L42–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item_reference/production_plan_item_reference.json#L42-L42) `<module>`; [production_plan_item_reference.json L54–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item_reference/production_plan_item_reference.json#L54-L54) `<module>`; [production_plan_item_reference.py L9–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_item_reference/production_plan_item_reference.py#L9-L25) `ProductionPlanItemReference`

---

<a id="e-mfg-rest-030"></a>

### E-MFG-REST-030 · Production Plan Material Request rows

`data-model` · trigger `validate` · applies to Production Plan Material Request · confidence high

A Production Plan Material Request row, randomly named, lists a source `material_request` (mandatory) with its read-only `material_request_date`, fetched from the request's transaction date.

**Evidence** [production_plan_material_request.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request/production_plan_material_request.json#L3-L3) `<module>`; [production_plan_material_request.json L14–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request/production_plan_material_request.json#L14-L25) `<module>`; [production_plan_material_request.json L30–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request/production_plan_material_request.json#L30-L43) `<module>`; [production_plan_material_request.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request/production_plan_material_request.py#L8-L22) `ProductionPlanMaterialRequest`

---

<a id="e-mfg-rest-031"></a>

### E-MFG-REST-031 · Production Plan Material Request Warehouse rows

`data-model` · trigger `validate` · applies to Production Plan Material Request Warehouse · confidence high

Each Production Plan Material Request Warehouse row holds one optional `warehouse` link. It lets a plan name several warehouses.

**Evidence** [production_plan_material_request_warehouse.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request_warehouse/production_plan_material_request_warehouse.json#L11-L17) `<module>`; [production_plan_material_request_warehouse.json L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request_warehouse/production_plan_material_request_warehouse.json#L20-L20) `<module>`; [production_plan_material_request_warehouse.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request_warehouse/production_plan_material_request_warehouse.json#L28-L28) `<module>`; [production_plan_material_request_warehouse.json L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request_warehouse/production_plan_material_request_warehouse.json#L32-L32) `<module>`; [production_plan_material_request_warehouse.py L9–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_material_request_warehouse/production_plan_material_request_warehouse.py#L9-L22) `ProductionPlanMaterialRequestWarehouse`

---

<a id="e-mfg-rest-032"></a>

### E-MFG-REST-032 · Production Plan Sales Order rows

`data-model` · trigger `validate` · applies to Production Plan Sales Order · confidence high

A Production Plan Sales Order row, randomly named, requires `sales_order`. `sales_order_date`, `customer` and `grand_total` are read-only copies for display, and `status` is a free data field.

**Evidence** [production_plan_sales_order.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sales_order/production_plan_sales_order.json#L3-L3) `<module>`; [production_plan_sales_order.json L17–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sales_order/production_plan_sales_order.json#L17-L39) `<module>`; [production_plan_sales_order.json L44–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sales_order/production_plan_sales_order.json#L44-L68) `<module>`; [production_plan_sales_order.json L71–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sales_order/production_plan_sales_order.json#L71-L71) `<module>`; [production_plan_sales_order.py L8–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sales_order/production_plan_sales_order.py#L8-L25) `ProductionPlanSalesOrder`

---

<a id="e-mfg-rest-033"></a>

### E-MFG-REST-033 · Sub assembly row: item, BOM and level

`data-model` · trigger `validate` · applies to Production Plan Sub Assembly Item · confidence high

A sub assembly row of a Production Plan shows the read-only `production_item` and `parent_item_code`, the `item_name` (read-only, fetched only if empty), the `bom_no`, the read-only `bom_level`, the whole number `indent`, the finished goods warehouse `fg_warehouse`, and read-only `description`, `uom` and `stock_uom`. Changes are tracked.

**Evidence** [production_plan_sub_assembly_item.json L45–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L45-L52) `<module>`; [production_plan_sub_assembly_item.json L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L90-L96) `<module>`; [production_plan_sub_assembly_item.json L104–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L104-L117) `<module>`; [production_plan_sub_assembly_item.json L124–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L124-L137) `<module>`; [production_plan_sub_assembly_item.json L142–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L142-L167) `<module>`; [production_plan_sub_assembly_item.json L278–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L278-L278) `<module>`; [production_plan_sub_assembly_item.json L291–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L291-L291) `<module>`; [production_plan_sub_assembly_item.py L9–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.py#L9-L47) `ProductionPlanSubAssemblyItem`

---

<a id="e-mfg-rest-034"></a>

### E-MFG-REST-034 · Sub assembly row: manufacturing type and supplier

`data-model` · trigger `validate` · applies to Production Plan Sub Assembly Item · confidence high

`type_of_manufacturing` is In House (default), Subcontract or Material Request. `supplier` is mandatory when the type is Subcontract and `qty` is above 0. The work order details section is shown only for In House. `schedule_date` holds the planned date and time, and `purchase_order` is read-only.

**Evidence** [production_plan_sub_assembly_item.json L57–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L57-L62) `<module>`; [production_plan_sub_assembly_item.json L67–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L67-L81) `<module>`; [production_plan_sub_assembly_item.json L168–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L168-L189) `<module>`; [production_plan_sub_assembly_item.py L9–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.py#L9-L47) `ProductionPlanSubAssemblyItem`

---

<a id="e-mfg-rest-035"></a>

### E-MFG-REST-035 · Sub assembly row: quantities

`data-model` · trigger `validate` · applies to Production Plan Sub Assembly Item · confidence high

`required_qty` is editable. Read-only figures are `qty`, `actual_qty`, `projected_qty`, `ordered_qty`, `received_qty` (may change after submission), `wo_produced_qty`, `stock_reserved_qty` and the percentage `process_loss_percentage`. `projected_qty`, `actual_qty`, `ordered_qty`, `received_qty` and `stock_reserved_qty` are not copied.

**Evidence** [production_plan_sub_assembly_item.json L67–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L67-L74) `<module>`; [production_plan_sub_assembly_item.json L82–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L82-L89) `<module>`; [production_plan_sub_assembly_item.json L195–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L195-L202) `<module>`; [production_plan_sub_assembly_item.json L207–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L207-L235) `<module>`; [production_plan_sub_assembly_item.json L241–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L241-L255) `<module>`; [production_plan_sub_assembly_item.py L9–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.py#L9-L47) `ProductionPlanSubAssemblyItem`

---

<a id="e-mfg-rest-036"></a>

### E-MFG-REST-036 · Sub assembly row: source links

`data-model` · trigger `validate` · applies to Production Plan Sub Assembly Item · confidence high

`production_plan_item` is a hidden, read-only key to the planned item row. `sales_order` is read-only, and `sales_order_item` is hidden and not copied.

**Evidence** [production_plan_sub_assembly_item.json L97–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L97-L103) `<module>`; [production_plan_sub_assembly_item.json L260–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.json#L260-L274) `<module>`; [production_plan_sub_assembly_item.py L9–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/production_plan_sub_assembly_item/production_plan_sub_assembly_item.py#L9-L47) `ProductionPlanSubAssemblyItem`

---

<a id="e-mfg-rest-037"></a>

### E-MFG-REST-037 · Routing master

`data-model` · trigger `validate` · applies to Routing · confidence high

A Routing is a named order of operations. It is named by the unique `routing_name`, holds an `operations` table of BOM Operation rows and tracks changes with quick entry. The `disabled` flag (default off) is shown only after the record is saved.

**Evidence** [routing.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.json#L3-L5) `<module>`; [routing.json L16–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.json#L16-L34) `<module>`; [routing.json L69–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.json#L69-L69) `<module>`; [routing.json L73–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.json#L73-L73) `<module>`; [routing.py L11–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L11-L25) `Routing`

---

<a id="e-mfg-rest-038"></a>

### E-MFG-REST-038 · Routing permissions

`permission` · trigger `validate` · applies to Routing · confidence high

Manufacturing Manager and Manufacturing User may create, read, write, delete, report, export, email, print and share Routings.

**Evidence** [routing.json L44–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.json#L44-L67) `<module>`; [routing.py L11–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.py#L11-L25) `Routing`

---

<a id="e-mfg-rest-039"></a>

### E-MFG-REST-039 · Sub Operation rows

`data-model` · trigger `validate` · applies to Sub Operation · confidence high

A Sub Operation row of an Operation requires the linked `operation`, has `time_in_mins` (non-negative, default 0, in minutes) and an optional `description`. Changes are tracked.

**Evidence** [sub_operation.json L14–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sub_operation/sub_operation.json#L14-L30) `<module>`; [sub_operation.json L35–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sub_operation/sub_operation.json#L35-L39) `<module>`; [sub_operation.json L42–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sub_operation/sub_operation.json#L42-L42) `<module>`; [sub_operation.json L55–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sub_operation/sub_operation.json#L55-L55) `<module>`; [sub_operation.py L9–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/sub_operation/sub_operation.py#L9-L24) `SubOperation`

---

<a id="e-mfg-rest-040"></a>

### E-MFG-REST-040 · Workstation identity and links

`data-model` · trigger `validate` · applies to Workstation · confidence high

A Workstation is a machine or place where operations are done. It is named by the unique mandatory `workstation_name`, may be renamed and imported, and tracks changes. It can link a `workstation_type`, a `plant_floor`, a `warehouse` and a `holiday_list`, and has a `description`. The dashboard tab appears once the record is saved. The dashboard tab holds the HTML area `workstation_dashboard`.

**Evidence** [workstation.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L3-L5) `<module>`; [workstation.json L45–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L45-L63) `<module>`; [workstation.json L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L90-L96) `<module>`; [workstation.json L116–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L116-L124) `<module>`; [workstation.json L129–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L129-L134) `<module>`; [workstation.json L170–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L170-L176) `<module>`; [workstation.json L182–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L182-L187) `<module>`; [workstation.json L199–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L199-L203) `<module>`; [workstation.json L236–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L236-L236) `<module>`; [workstation.json L257–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L257-L257) `<module>`; [workstation.py L39–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L39-L68) `Workstation`; [workstation.json L198–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L198-L203) `<module>`

---

<a id="e-mfg-rest-041"></a>

### E-MFG-REST-041 · Workstation capacity and status

`data-model` · trigger `validate` · applies to Workstation · confidence high

`production_capacity` is a mandatory non-negative whole number, default 1, giving how many job cards can run in parallel. `status` is blank or one of Production, Off, Idle, Problem, Maintenance and Setup. `on_status_image` and `off_status_image` are images, and `disabled` defaults to off.

**Evidence** [workstation.json L97–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L97-L105) `<module>`; [workstation.json L149–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L149-L155) `<module>`; [workstation.json L160–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L160-L169) `<module>`; [workstation.json L209–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L209-L214) `<module>`; [workstation.py L39–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L39-L68) `Workstation`

---

<a id="e-mfg-rest-042"></a>

### E-MFG-REST-042 · Workstation costs and working hours

`data-model` · trigger `validate` · applies to Workstation · confidence high

`workstation_costs` is a table of Workstation Cost rows and `hour_rate` (cost per hour) is read-only, so it is derived rather than typed. `working_hours` is a table of Workstation Working Hour rows and `total_working_hours` is a decimal.

**Evidence** [workstation.json L70–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L70-L78) `<module>`; [workstation.json L84–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L84-L89) `<module>`; [workstation.json L177–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L177-L181) `<module>`; [workstation.json L220–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L220-L225) `<module>`; [workstation.py L39–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L39-L68) `Workstation`

---

<a id="e-mfg-rest-043"></a>

### E-MFG-REST-043 · Workstation permissions

`permission` · trigger `validate` · applies to Workstation · confidence high

Only Manufacturing User is listed, with create, read, write, delete, report, email, print and share rights on Workstation.

**Evidence** [workstation.json L239–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.json#L239-L249) `<module>`; [workstation.py L39–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L39-L68) `Workstation`

---

<a id="e-mfg-rest-044"></a>

### E-MFG-REST-044 · Workstation Cost rows

`data-model` · trigger `validate` · applies to Workstation Cost · confidence high

A Workstation Cost row requires `operating_component` (a Workstation Operating Component) and `operating_cost`, a currency amount.

**Evidence** [workstation_cost.json L13–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_cost/workstation_cost.json#L13-L27) `<module>`; [workstation_cost.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_cost/workstation_cost.json#L31-L31) `<module>`; [workstation_cost.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_cost/workstation_cost.py#L8-L22) `WorkstationCost`

---

<a id="e-mfg-rest-045"></a>

### E-MFG-REST-045 · Workstation Operating Component master

`data-model` · trigger `validate` · applies to Workstation Operating Component · confidence high

A Workstation Operating Component is named by its unique mandatory `component_name`, may be renamed and has an `accounts` table of per-company expense accounts.

**Evidence** [workstation_operating_component.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.json#L3-L4) `<module>`; [workstation_operating_component.json L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.json#L14-L21) `<module>`; [workstation_operating_component.json L26–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.json#L26-L31) `<module>`; [workstation_operating_component.json L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.json#L41-L41) `<module>`; [workstation_operating_component.py L9–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.py#L9-L24) `WorkstationOperatingComponent`

---

<a id="e-mfg-rest-046"></a>

### E-MFG-REST-046 · Workstation Operating Component permissions

`permission` · trigger `validate` · applies to Workstation Operating Component · confidence high

System Manager, Manufacturing User and Manufacturing Manager may create, read, write, delete, report, export, email, print and share operating components.

**Evidence** [workstation_operating_component.json L44–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.json#L44-L79) `<module>`; [workstation_operating_component.py L9–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.py#L9-L24) `WorkstationOperatingComponent`

---

<a id="e-mfg-rest-047"></a>

### E-MFG-REST-047 · Operating component account rows

`data-model` · trigger `validate` · applies to Workstation Operating Component Account · confidence high

Each account row requires a `company` and has an optional `expense_account` (link to Account).

**Evidence** [workstation_operating_component_account.json L13–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component_account/workstation_operating_component_account.json#L13-L27) `<module>`; [workstation_operating_component_account.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component_account/workstation_operating_component_account.json#L31-L31) `<module>`; [workstation_operating_component_account.py L8–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component_account/workstation_operating_component_account.py#L8-L22) `WorkstationOperatingComponentAccount`

---

<a id="e-mfg-rest-048"></a>

### E-MFG-REST-048 · Workstation Type master

`data-model` · trigger `validate` · applies to Workstation Type · confidence high

A Workstation Type is a kind of workstation with its costs. It is named by the unique mandatory `workstation_type`, may be renamed and imported, tracks changes and holds a `description`, a `workstation_costs` table and a read-only `hour_rate` per hour.

**Evidence** [workstation_type.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.json#L3-L5) `<module>`; [workstation_type.json L23–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.json#L23-L50) `<module>`; [workstation_type.json L66–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.json#L66-L71) `<module>`; [workstation_type.json L100–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.json#L100-L100) `<module>`; [workstation_type.py L10–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L10-L25) `WorkstationType`

---

<a id="e-mfg-rest-049"></a>

### E-MFG-REST-049 · Workstation Type permissions

`permission` · trigger `validate` · applies to Workstation Type · confidence high

Only Manufacturing User is listed for Workstation Type, with create, read, write, delete, report, email, print and share rights.

**Evidence** [workstation_type.json L82–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.json#L82-L92) `<module>`; [workstation_type.py L10–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_type/workstation_type.py#L10-L25) `WorkstationType`

---

<a id="e-mfg-rest-050"></a>

### E-MFG-REST-050 · Workstation Working Hour rows

`data-model` · trigger `validate` · applies to Workstation Working Hour · confidence high

A working hour row requires `start_time` and `end_time`, has a read-only `hours` figure and an `enabled` flag that defaults to on.

**Evidence** [workstation_working_hour.json L15–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_working_hour/workstation_working_hour.json#L15-L21) `<module>`; [workstation_working_hour.json L26–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_working_hour/workstation_working_hour.json#L26-L47) `<module>`; [workstation_working_hour.py L8–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_working_hour/workstation_working_hour.py#L8-L23) `WorkstationWorkingHour`

---

<a id="e-mfg-rest-051"></a>

### E-MFG-REST-051 · Blanket Order form load: party filter and pricing

`defaulting` · trigger `client` · applies to Blanket Order · confidence high

When a Blanket Order form loads it applies the party type setup. For a new record it also asks the pricing routine to recompute, and tells it to reset the party-derived values only when none of `currency`, `selling_price_list` or `buying_price_list` is already set.

**Evidence** [blanket_order.js L5–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L5-L11) `<module>`

---

<a id="e-mfg-rest-052"></a>

### E-MFG-REST-052 · Blanket Order form fetches and price list filters

`defaulting` · trigger `client` · applies to Blanket Order · confidence high

The form copies `customer_name` from the chosen customer and `supplier_name` from the chosen supplier. The `selling_price_list` picker offers only price lists with `selling` set, and the `buying_price_list` picker only those with `buying` set. The form also declares Purchase Order, Sales Order and Quotation as documents that can be made from the order.

**Evidence** [blanket_order.js L13–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L13-L24) `<module>`

---

<a id="e-mfg-rest-053"></a>

### E-MFG-REST-053 · Create Sales Order or Quotation from a selling Blanket Order

`automation` · trigger `client` · applies to Blanket Order · confidence high

The form offers Create Sales Order and Create Quotation only when a `customer` is set, the order is submitted (`docstatus` 1) and `to_date` is later than today. Both call the server method `make_order` with the target document type.

**Evidence** [blanket_order.js L26–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L26-L57) `<module>`

---

<a id="e-mfg-rest-054"></a>

### E-MFG-REST-054 · Create Purchase Order from a buying Blanket Order

`automation` · trigger `client` · applies to Blanket Order · confidence high

The form offers Create Purchase Order when a `supplier` is set and the order is submitted (`docstatus` 1). It calls `make_order` with Purchase Order. Unlike the selling buttons, this one does not check that `to_date` is still in the future.

**Evidence** [blanket_order.js L26–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L26-L29) `<module>`; [blanket_order.js L59–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L59-L73) `<module>`

---

<a id="e-mfg-rest-055"></a>

### E-MFG-REST-055 · Blanket Order item entry and terms

`defaulting` · trigger `client` · applies to Blanket Order · confidence high

The items grid allows adding several items at once, filling `item_code` and `qty`. When a terms template `tc_name` is chosen, its text is loaded into `terms`.

**Evidence** [blanket_order.js L76–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L76-L86) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-056"></a>

### E-MFG-REST-056 · Blanket Order type decides mandatory party and terms filter

`validation` · trigger `client` · applies to Blanket Order · confidence high

When the order type is Selling the form makes `customer` mandatory, makes `supplier` optional, clears any supplier and offers only terms templates that are selling and not disabled. When it is Purchasing the form makes `supplier` mandatory, makes `customer` optional, clears any customer and offers only buying, enabled templates. This rule exists only in the browser.

**Evidence** [blanket_order.js L88–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L88-L111) `<module>`

---

<a id="e-mfg-rest-057"></a>

### E-MFG-REST-057 · Which Blanket Order edits recompute pricing

`automation` · trigger `client` · applies to Blanket Order · confidence high

A change of `blanket_order_type`, `company`, `customer` or `supplier` recomputes pricing and resets the party-derived values (a type change also reapplies the party setup). A change of `currency` resets the conversion rate and the item rates. A change of `from_date` resets the conversion rate and the price list conversion rate (`reset_plc_conversion_rate`). A change of `selling_price_list` or `buying_price_list` resets the price list conversion rate and item rates. A change of `plc_conversion_rate` recomputes without resetting.

**Evidence** [blanket_order.js L113–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L113-L147) `<module>`; [blanket_order.js L242–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L242-L248) `<module>`

---

<a id="e-mfg-rest-058"></a>

### E-MFG-REST-058 · Changing the conversion rate recomputes base rates

`calculation` · trigger `client` · applies to Blanket Order · confidence high

When `conversion_rate` changes, the form first recalculates `base_rate` on every item row and then runs the pricing routine.

**Evidence** [blanket_order.js L135–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L135-L138) `<module>`; [blanket_order.js L163–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L163-L166) `<module>`

---

<a id="e-mfg-rest-059"></a>

### E-MFG-REST-059 · Item row changes on a Blanket Order

`automation` · trigger `client` · applies to Blanket Order, Blanket Order Item · confidence high

When `item_code` changes on a row, the row `rate` is first set to 0 and pricing is applied to that row with `reset_rate`. When `qty` changes, pricing is applied to that row without resetting the rate. When `rate` is edited, only the company currency rate is recalculated.

**Evidence** [blanket_order.js L149–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L149-L161) `<module>`; [blanket_order.js L250–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L250-L252) `<module>`

---

<a id="e-mfg-rest-060"></a>

### E-MFG-REST-060 · Base rate calculation on Blanket Order rows

`calculation` · trigger `client` · applies to Blanket Order Item · confidence high

The browser first rounds the row `rate` to its field precision, then sets `base_rate` to `rate` times the document `conversion_rate`, rounded to the precision of `base_rate`. Missing values count as 0.

**Formula**

base_rate = round(round(rate) * conversion_rate, precision of base_rate)

**Evidence** [blanket_order.js L261–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L261-L265) `<module>`

---

<a id="e-mfg-rest-061"></a>

### E-MFG-REST-061 · Blanket Order currency labels and column visibility

`data-model` · trigger `client` · applies to Blanket Order · confidence high

`price_list_rate` and `rate` are labelled in the document currency (or the company currency when none), and the base columns in the company currency. The columns `base_price_list_rate` and `base_rate` and the `conversion_rate` field are shown only when document currency and company currency both exist and differ. `plc_conversion_rate` is shown only when `price_list_currency` differs from the company currency. While the base columns are shown, the description of `conversion_rate` shows the pattern of one document currency unit expressed in company currency; otherwise it is empty.

**Evidence** [blanket_order.js L168–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L168-L193) `<module>`

---

<a id="e-mfg-rest-062"></a>

### E-MFG-REST-062 · Server pricing call, queuing and applying results

`automation` · trigger `client` · applies to Blanket Order · confidence high

Pricing is skipped until both `company` and `blanket_order_type` are set. While one call to the server method `apply_price_list` is running, further requests are queued and run one after another afterwards. From the response, only parent values that differ from the current ones (empty values treated alike) are written, then each returned child row is matched by name and updated, and the labels are refreshed. If the call fails, the queued requests are discarded; if it returns nothing, no value or label is changed.

**Porting notes**

- The queue is kept on the form object; queued requests carry the row name and reset flags of the original event.

**Evidence** [blanket_order.js L195–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L195-L240) `<module>`; [blanket_order.js L254–259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.js#L254-L259) `<module>`

---

<a id="e-mfg-rest-063"></a>

### E-MFG-REST-063 · Reload after switching operations and job cards

`automation` · trigger `client` · applies to Manufacturing Settings · confidence high

After Manufacturing Settings is saved, the browser reloads the whole page when `enable_operations_and_job_cards` differs from the value loaded at login.

**Evidence** [manufacturing_settings.js L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.js#L4-L13) `<module>`

---

<a id="e-mfg-rest-064"></a>

### E-MFG-REST-064 · Operation sub operation picker excludes itself

`validation` · trigger `client` · applies to Operation · confidence high

In the `sub_operations` table of an Operation, the operation picker excludes the Operation being edited, so an operation cannot be chosen as its own sub operation in the form.

**Evidence** [operation.js L5–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/operation/operation.js#L5-L14) `<module>`

---

<a id="e-mfg-rest-065"></a>

### E-MFG-REST-065 · Plant Floor: create workstation and read-only save

`automation` · trigger `client` · applies to Plant Floor · confidence high

On a saved Plant Floor the save button is disabled and a Create Workstation button opens quick entry for a new Workstation with `plant_floor` set to this floor and `status` Off; after saving, the workstation dashboard is refreshed.

**Evidence** [plant_floor.js L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L9-L28) `<module>`; [plant_floor.js L45–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L45-L54) `<module>`

---

<a id="e-mfg-rest-066"></a>

### E-MFG-REST-066 · Plant Floor warehouse picker

`validation` · trigger `client` · applies to Plant Floor · confidence high

The `warehouse` picker requires a company to be chosen first, otherwise it is refused with a message, and offers only non-group warehouses of that company.

**Refused when**

- Opening the warehouse picker before a company is chosen is refused, telling the user to select the company first.

**Evidence** [plant_floor.js L30–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L30-L43) `<module>`

---

<a id="e-mfg-rest-067"></a>

### E-MFG-REST-067 · Plant Floor live workstation status

`integration` · trigger `client` · applies to Plant Floor · confidence high

The form shows the visual workstation dashboard for this floor without its own filters, subscribes to Workstation list updates, and reloads the dashboard data when a Workstation update arrives while this form is open.

**Evidence** [plant_floor.js L56–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L56-L84) `<module>`

---

<a id="e-mfg-rest-068"></a>

### E-MFG-REST-068 · Plant Floor stock summary and filters

`report` · trigger `client` · applies to Plant Floor · confidence high

When the floor has a `warehouse`, a stock summary is loaded from `get_stock_summary` for that warehouse starting at offset 0, and reloaded when the Item or Item Group filter changes. The two filters are not combined: a change of one reloads with that filter only and drops the other. Without a `warehouse` no summary is loaded.

**Evidence** [plant_floor.js L86–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L86-L112) `<module>`; [plant_floor.js L123–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L123-L189) `<module>`

---

<a id="e-mfg-rest-069"></a>

### E-MFG-REST-069 · Plant Floor Add Stock and Move Stock

`automation` · trigger `client` · applies to Plant Floor · confidence high

Each summary row offers Add Stock (a Material Receipt) and Move Stock (a Material Transfer). Both ask for a quantity; Move Stock also asks for a target `to_warehouse`, limited to non-group warehouses of the floor company. A missing quantity is refused. For a receipt the floor warehouse is the target; for a transfer it is the source. The values with company, item and purpose are sent to `make_stock_entry`, and the returned document is opened.

**Refused when**

- The action is refused when the quantity is empty or zero.

**Evidence** [plant_floor.js L199–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L199-L262) `<module>`; [plant_floor.js L264–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/plant_floor/plant_floor.js#L264-L315) `<module>`

---

<a id="e-mfg-rest-070"></a>

### E-MFG-REST-070 · Routing form: BOM filter and sequence column

`defaulting` · trigger `client` · applies to Routing · confidence high

In a Routing, the `bom_no` picker of the operations table excludes phantom BOMs (`is_phantom_bom` 0), and the `sequence_id` column is shown in the grid.

**Evidence** [routing.js L5–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.js#L5-L25) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-071"></a>

### E-MFG-REST-071 · Routing operation row auto-fill

`defaulting` · trigger `client` · applies to Routing · confidence high

Choosing an operation on a Routing row copies the Operation's `description` and default `workstation` when they exist and recalculates the operating cost. Choosing a workstation copies its `hour_rate` and recalculates the cost.

**Evidence** [routing.js L36–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.js#L36-L76) `<module>`

---

<a id="e-mfg-rest-072"></a>

### E-MFG-REST-072 · Routing operating cost formula

`calculation` · trigger `client` · applies to Routing · confidence high

The browser computes a row `operating_cost` as `hour_rate` times `time_in_mins` divided by 60, rounded to the precision of `operating_cost`. It runs when the operation time or the hour rate changes.

**Formula**

operating_cost = round(hour_rate * time_in_mins / 60)

**Evidence** [routing.js L27–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.js#L27-L33) `<module>`; [routing.js L78–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/routing/routing.js#L78-L86) `<module>`

---

<a id="e-mfg-rest-073"></a>

### E-MFG-REST-073 · Workstation illustration, default holiday list and type data

`defaulting` · trigger `client` · applies to Workstation · confidence high

The sidebar image is `on_status_image` when `status` is Production and `off_status_image` otherwise, if that image is set. A new Workstation gets the holiday list returned by `get_default_holiday_list`. Choosing a `workstation_type` calls `set_data_based_on_workstation_type` on the server and refreshes the fields.

**Evidence** [workstation.js L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L4-L16) `<module>`; [workstation.js L28–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L28-L53) `<module>`

---

<a id="e-mfg-rest-074"></a>

### E-MFG-REST-074 · Workstation job card dashboard loading and QR scanning

`integration` · trigger `client` · applies to Workstation, Job Card · confidence high

The workstation dashboard loads its job cards from `get_job_cards`. Two scan boxes accept a Job Card code; 300 milliseconds after typing stops, the code is checked with `validate_job_card`, with status Open for Start Job and Work In Progress for Complete Job, and the start or completion flow follows. The box is then cleared.

**Evidence** [workstation.js L92–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L92-L119) `<module>`; [workstation.js L121–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L121-L175) `<module>`; [workstation.js L177–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L177-L188) `<module>`

---

<a id="e-mfg-rest-075"></a>

### E-MFG-REST-075 · Which job card buttons are shown on the dashboard

`state` · trigger `client` · applies to Workstation, Job Card · confidence medium

Each listed card is drawn with Start, Resume, Pause and Complete buttons, and the form script then hides Resume and Pause and disables Complete. The card is actionable only while `for_quantity` plus `process_loss_qty` exceeds `total_completed_qty` and either material transfer is skipped, or `transferred_qty` covers `for_quantity` plus `process_loss_qty`, or there is no `finished_good`. For an actionable card without time logs Start stays; for a paused one Start is hidden and Resume shown; for a running one with `for_quantity` minus `manufactured_qty` above 0, Start is hidden, Pause shown and Complete enabled. The script never hides Start in other cases, so a card that is not actionable, or has time logs and nothing left to manufacture, still shows Start beside a disabled Complete.

**Edge cases**

- The Start button of a card that is not actionable is not disabled by this script; the server rules of the Job Card decide what happens when it is pressed.

**Open questions**

- No style that hides these buttons was found in the application stylesheets searched.

**Evidence** [workstation.js L190–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L190-L221) `<module>`; [workstation_job_card.html L55–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation_job_card.html#L55-L75) `<module>`

---

<a id="e-mfg-rest-076"></a>

### E-MFG-REST-076 · Starting a job from the dashboard

`automation` · trigger `client` · applies to Workstation, Job Card · confidence high

Start asks for a start time (default now) and employees; choosing an employee adds it to a list once. The current user's employee from the first job card is prefilled. The dashboard then calls `update_job_card` with method `start_timer`.

**Evidence** [workstation.js L274–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L274-L290) `<module>`; [workstation.js L317–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L317-L368) `<module>`

---

<a id="e-mfg-rest-077"></a>

### E-MFG-REST-077 · Pause and resume from the dashboard

`automation` · trigger `client` · applies to Workstation, Job Card · confidence high

Pause calls `update_job_card` with `pause_job` and the current system time as end time; Resume calls it with `resume_job` and the current time as start time. After any update the running timers are cleared and the form is reloaded.

**Evidence** [workstation.js L253–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L253-L265) `<module>`; [workstation.js L370–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L370-L392) `<module>`

---

<a id="e-mfg-rest-078"></a>

### E-MFG-REST-078 · Completing a job from the dashboard

`validation` · trigger `client` · applies to Workstation, Job Card · confidence high

Complete asks for the completed quantity, defaulting to the quantity carried by the button. A value of 0 or less is refused. Otherwise `update_job_card` is called with `complete_job_card`, the quantity, the current time as end time and `auto_submit` 1. The quantity carried by the Complete button is the card's whole `for_quantity`, not what is still open; a scanned completion uses the `for_quantity` returned by the card check.

**Refused when**

- A completed quantity that is not above 0 is refused.

**Evidence** [workstation.js L267–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L267-L272) `<module>`; [workstation.js L292–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L292-L315) `<module>`; [workstation_job_card.html L71–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation_job_card.html#L71-L75) `<module>`

---

<a id="e-mfg-rest-079"></a>

### E-MFG-REST-079 · Material transfer from the job card dashboard

`automation` · trigger `client` · applies to Workstation, Job Card · confidence high

Transfer Materials loads the job card's required materials with `get_raw_materials` and shows item, UOM, required, transferred, available quantity and availability, all read-only, with the warehouse and skip-transfer flag of the first row. Confirming calls the Job Card `make_stock_entry` method and opens the resulting document. The Transfer Materials menu entry is offered on every listed card.

**Evidence** [workstation.js L243–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L243-L246) `<module>`; [workstation.js L394–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L394-L440) `<module>`; [workstation.js L442–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L442-L523) `<module>`; [workstation_job_card.html L87–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation_job_card.html#L87-L97) `<module>`

---

<a id="e-mfg-rest-080"></a>

### E-MFG-REST-080 · Job card stopwatch

`calculation` · trigger `client` · applies to Workstation, Job Card · confidence high

For a job card with time logs the elapsed seconds are the sum over logs: a closed log contributes `time_in_mins` (rounded to 2 decimals) times 60, or the difference of its times when minutes are missing; an open log counts from `from_time` to now. The display ticks every second unless the last log has a `to_time` or the job is paused, and shows hours, minutes and seconds padded to two digits.

**Formula**

elapsed = sum over closed logs of (time_in_mins * 60, or to_time - from_time) + sum over open logs of (now - from_time), in seconds

**Evidence** [workstation.js L525–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L525-L536) `<module>`; [workstation.js L563–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L563-L590) `<module>`; [workstation.js L592–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L592-L611) `<module>`

---

<a id="e-mfg-rest-081"></a>

### E-MFG-REST-081 · Workstation list status colours

`data-model` · trigger `client` · applies to Workstation · confidence high

In the list view the status indicator is green for Production, gray for Off and Idle, red for Problem, yellow for Maintenance and blue for Setup.

**Evidence** [workstation_list.js L1–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation_list.js#L1-L14) `<module>`

---

<a id="e-mfg-rest-082"></a>

### E-MFG-REST-082 · Operating component expense account filter

`validation` · trigger `client` · applies to Workstation Operating Component · confidence high

In the accounts table of an operating component, the `expense_account` picker offers only non-group accounts with `root_type` Expense that belong to the company of that row.

**Evidence** [workstation_operating_component.js L4–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation_operating_component/workstation_operating_component.js#L4-L11) `<module>`

---

<a id="e-mfg-rest-083"></a>

### E-MFG-REST-083 · BOM Comparison Tool inputs

`report` · trigger `client` · applies to BOM · confidence high

The BOM Comparison Tool page takes two BOMs; each picker excludes the BOM chosen in the other. Nothing is shown until both are chosen, then `get_bom_diff` is called and the result rendered.

**Evidence** [bom_comparison_tool.js L17–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_comparison_tool/bom_comparison_tool.js#L17-L57) `<module>`; [bom_comparison_tool.js L64–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_comparison_tool/bom_comparison_tool.js#L64-L89) `<module>`

---

<a id="e-mfg-rest-084"></a>

### E-MFG-REST-084 · BOM Comparison Tool display filtering

`report` · trigger `client` · applies to BOM · confidence high

The comparison shows changed header values, changed rows grouped by table and item code, and rows added and removed (showing the list-view columns). A changed value is left out when both sides are equal after treating empty as blank, when the field has no definition, or when the field is hidden. Because any empty value is turned into blank before comparing, a change between zero and blank is also left out.

**Evidence** [bom_comparison_tool.js L121–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_comparison_tool/bom_comparison_tool.js#L121-L157) `<module>`; [bom_comparison_tool.js L174–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_comparison_tool/bom_comparison_tool.js#L174-L216) `<module>`; [bom_comparison_tool.js L219–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_comparison_tool/bom_comparison_tool.js#L219-L231) `<module>`

---

<a id="e-mfg-rest-085"></a>

### E-MFG-REST-085 · Visual Plant Floor page

`integration` · trigger `client` · applies to Plant Floor, Workstation · confidence high

The Visual Plant Floor page shows the plant floor visualisation, and each time the page is shown it subscribes to live updates and renders again.

**Evidence** [visual_plant_floor.js L1–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/visual_plant_floor/visual_plant_floor.js#L1-L18) `<module>`

---

<a id="e-mfg-rest-086"></a>

### E-MFG-REST-086 · BOM Explorer filter

`report` · trigger `client` · applies to BOM Explorer report · confidence high

The BOM Explorer report requires one `bom` filter linking to a BOM.

**Evidence** [bom_explorer.js L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_explorer/bom_explorer.js#L4-L15) `<module>`

---

<a id="e-mfg-rest-087"></a>

### E-MFG-REST-087 · BOM Operations Time filters

`report` · trigger `client` · applies to BOM Operations Time report · confidence high

BOM Operations Time offers `item_code` (stock items only), `bom_id` (multi-select of submitted, active BOMs with operations) and `workstation`. The `bom_id` filter fetches its choices by typed text alone, without passing the submitted, active and with operations conditions.

**Open questions**

- Whether the multi-select control still applies those conditions through its query setting is framework behaviour not present in the repository.

**Evidence** [bom_operations_time.js L4–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_operations_time/bom_operations_time.js#L4-L42) `<module>`

---

<a id="e-mfg-rest-088"></a>

### E-MFG-REST-088 · BOM Stock Analysis filters and highlighting

`report` · trigger `client` · applies to BOM Stock Analysis report · confidence high

BOM Stock Analysis requires a submitted `bom` and offers `warehouse`, `qty_to_make` and `show_exploded_view` (off). A negative `difference_qty` is red and a positive one green. On bold rows the `item` is bold, and the `description` cell, which carries the producible quantity there, is red when `qty_to_make` is set and exceeds it and green otherwise.

**Evidence** [bom_stock_analysis.js L4–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_stock_analysis/bom_stock_analysis.js#L4-L59) `<module>`

---

<a id="e-mfg-rest-089"></a>

### E-MFG-REST-089 · BOM Variance Report filters

`report` · trigger `client` · applies to BOM Variance Report · confidence high

The BOM Variance Report offers `bom_no` and `work_order`; the work order picker uses a server query restricted by the chosen BOM.

**Evidence** [bom_variance_report.js L4–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/bom_variance_report/bom_variance_report.js#L4-L29) `<module>`

---

<a id="e-mfg-rest-090"></a>

### E-MFG-REST-090 · Cost of Poor Quality Report filters

`report` · trigger `client` · applies to Cost of Poor Quality Report · confidence high

The report requires `company` and offers date-time `from_date` (default one month ago) and `to_date` (default now), a submitted corrective Job Card, Work Order, a corrective operation, workstation and production item. Serial No and Batch No filters appear only after an item is chosen and are limited to that item.

**Evidence** [cost_of_poor_quality_report.js L4–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.js#L4-L60) `<module>`; [cost_of_poor_quality_report.js L61–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/cost_of_poor_quality_report/cost_of_poor_quality_report.js#L61-L105) `<module>`

---

<a id="e-mfg-rest-091"></a>

### E-MFG-REST-091 · Downtime Analysis filters

`report` · trigger `client` · applies to Downtime Analysis report · confidence high

Downtime Analysis requires date-time `from_date` (default one month ago) and `to_date` (default now) and offers a `workstation`.

**Evidence** [downtime_analysis.js L4–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/downtime_analysis/downtime_analysis.js#L4-L30) `<module>`

---

<a id="e-mfg-rest-092"></a>

### E-MFG-REST-092 · Exponential Smoothing Forecasting filters

`report` · trigger `client` · applies to Exponential Smoothing Forecasting report · confidence high

All of `company`, `from_date` (default today), `to_date` (default 12 months later), `based_on_document` (Sales Order by default, or Sales Invoice, Delivery Note, Quotation), `based_on_field` (Qty or Amount), `no_of_years` (3, 6 or 9, default 3), `periodicity` (Monthly, Quarterly, Half-Yearly or Yearly, default Yearly) and `smoothing_constant` (0 to 1 in steps of 0.1, default 0.3) are mandatory. `item_code` and `warehouse` (of the company) are optional. Rows labelled Total Quantity are bold.

**Evidence** [exponential_smoothing_forecasting.js L4–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.js#L4-L72) `<module>`; [exponential_smoothing_forecasting.js L73–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/exponential_smoothing_forecasting/exponential_smoothing_forecasting.js#L73-L103) `<module>`

---

<a id="e-mfg-rest-093"></a>

### E-MFG-REST-093 · Job Card Summary filters

`report` · trigger `client` · applies to Job Card Summary report · confidence high

Job Card Summary requires `company`, `fiscal_year` (default current), `from_date` and `to_date` (default the fiscal year bounds; choosing a fiscal year resets them to its start and end). Optional filters are `status` (Open, Work In Progress, Completed, On Hold), work orders, production items, `workstation` and `operation`.

**Evidence** [job_card_summary.js L4–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.js#L4-L48) `<module>`; [job_card_summary.js L49–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/job_card_summary/job_card_summary.js#L49-L87) `<module>`

---

<a id="e-mfg-rest-095"></a>

### E-MFG-REST-095 · MRP report cell display

`report` · trigger `client` · applies to Material Requirements Planning Report · confidence high

Decimal cells of rows without an `item_code` are shown empty, and the table has row check boxes.

**Evidence** [material_requirements_planning_report.js L109–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/material_requirements_planning_report/material_requirements_planning_report.js#L109-L128) `<module>`

---

<a id="e-mfg-rest-097"></a>

### E-MFG-REST-097 · Process Loss Report filters

`report` · trigger `client` · applies to Process Loss Report · confidence high

The report offers `company`, `item`, `work_order`, `from_date` (default start of year) and `to_date` (default today). `company` and both dates are flagged with the `mandatory` property.

**Open questions**

- Whether the form enforces the `mandatory` property.

**Evidence** [process_loss_report.js L4–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/process_loss_report/process_loss_report.js#L4-L44) `<module>`

---

<a id="e-mfg-rest-098"></a>

### E-MFG-REST-098 · Production Analytics filters

`report` · trigger `client` · applies to Production Analytics report · confidence high

Production Analytics requires `company`, `from_date` and `to_date` (default the current fiscal year) and `range` (Weekly, Monthly default, Quarterly, Yearly).

**Evidence** [production_analytics.js L4–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.js#L4-L43) `<module>`

---

<a id="e-mfg-rest-099"></a>

### E-MFG-REST-099 · Production Plan Summary filter and highlighting

`report` · trigger `client` · applies to Production Plan Summary report · confidence high

The report requires a submitted `production_plan`. The item link is red when the row `pending_qty` is above 0 and green otherwise.

**Evidence** [production_plan_summary.js L4–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_plan_summary/production_plan_summary.js#L4-L35) `<module>`

---

<a id="e-mfg-rest-100"></a>

### E-MFG-REST-100 · Production Planning Report filters

`report` · trigger `client` · applies to Production Planning Report · confidence high

The report requires `company` and `based_on` (Sales Order default, Material Request, Work Order). It offers documents of the chosen kind (submitted, of the company), a raw material warehouse and Include Sub-assembly Raw Materials (both hidden for Work Order). `order_by` offers Delivery Date or Total Amount for sales orders, Required Date for material requests and Planned Start Date for work orders. Changing `based_on` replaces the `order_by` choices, sets that input from the choice list and refreshes the report. The `docnames` choices are fetched by typed text alone, although a query for submitted documents of the company is also declared.

**Open questions**

- Which of the two the multi-select control applies is framework behaviour not present in the repository.

**Evidence** [production_planning_report.js L4–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.js#L4-L62) `<module>`; [production_planning_report.js L63–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.js#L63-L92) `<module>`

---

<a id="e-mfg-rest-101"></a>

### E-MFG-REST-101 · Production Planning Report highlighting

`report` · trigger `client` · applies to Production Planning Report · confidence high

The product name is red when `qty_to_manufacture` exceeds `available_qty`, the `production_item` cell is blank on rows without a document `name`, and the raw material name is red when `required_qty` exceeds `allotted_qty`.

**Evidence** [production_planning_report.js L93–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_planning_report/production_planning_report.js#L93-L113) `<module>`

---

<a id="e-mfg-rest-102"></a>

### E-MFG-REST-102 · Quality Inspection Summary filters

`report` · trigger `client` · applies to Quality Inspection Summary report · confidence high

The report requires `from_date` (default 12 months ago) and `to_date` (default today) and offers `status` (Accepted or Rejected), `item_code` and `inspected_by`.

**Evidence** [quality_inspection_summary.js L4–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/quality_inspection_summary/quality_inspection_summary.js#L4-L40) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-103"></a>

### E-MFG-REST-103 · Work Order Consumed Materials filters and highlighting

`report` · trigger `client` · applies to Work Order Consumed Materials report · confidence high

The report requires `company`, `from_date` (default one month ago) and `to_date`. A work order filter offers orders In Process, Completed, Stopped or Closed; the production item filter is hidden once a work order is chosen; `status` offers the same four values; and Excess Materials Consumed is a check box. The raw material name is red when `extra_consumed_qty` is above 0. `to_date` defaults to today and is mandatory.

**Evidence** [work_order_consumed_materials.js L4–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_consumed_materials/work_order_consumed_materials.js#L4-L70) `<module>`

---

<a id="e-mfg-rest-104"></a>

### E-MFG-REST-104 · Work Order Stock Report filter

`report` · trigger `client` · applies to Work Order Stock Report · confidence high

The Work Order Stock Report has a `warehouse` filter linking to Warehouse.

**Evidence** [work_order_stock_report.js L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_stock_report/work_order_stock_report.js#L4-L14) `<module>`

---

<a id="e-mfg-rest-105"></a>

### E-MFG-REST-105 · Work Order Summary filters

`report` · trigger `client` · applies to Work Order Summary report · confidence high

The report requires `company`, `from_date` (default 3 months ago) and `to_date` (default today). It offers `based_on` (Creation Date default, Planned Date, Actual Date), `status`, sales orders, production items, `age` (default 0) and `charts_based_on` (Status default, Age, Quantity). The `status` choices are blank, Not Started, In Process, Completed, Stopped and Closed.

**Evidence** [work_order_summary.js L4–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/work_order_summary/work_order_summary.js#L4-L74) `<module>`

---

<a id="e-mfg-rest-106"></a>

### E-MFG-REST-106 · Blanket Order type mappings

`data-model` · trigger `called-by:module` · applies to Blanket Order · confidence high

A Selling Blanket Order can produce a Sales Order or a Quotation and a Purchasing one a Purchase Order. A Sales Order is matched by `customer`, a Quotation by `party_name` and a Purchase Order by `supplier`. Fulfilment of a Sales Order line is read from `delivered_qty` and of a Purchase Order line from `received_qty`.

**Evidence** [blanket_order.py L24–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L24-L35) `<module>`

---

<a id="e-mfg-rest-107"></a>

### E-MFG-REST-107 · Blanket Order pricing configuration by order type

`data-model` · trigger `called-by:module` · applies to Blanket Order · confidence high

Blanket rates apply to Sales Order, Quotation and Purchase Order. Selling pricing uses the party `customer`, the field `selling_price_list`, the exchange rate kind `for_selling` and Selling Settings. Purchasing uses `supplier`, `buying_price_list`, `for_buying` and Buying Settings. In each case the price list field of the other side is treated as the opposite field.

**Evidence** [blanket_order_pricing.py L16–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L16-L37) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-108"></a>

### E-MFG-REST-108 · Default capacity planning horizon constant

`defaulting` · trigger `before_save of Manufacturing Settings; called-by:get_capacity_planning_days` · applies to Manufacturing Settings · confidence high

The server's default capacity planning horizon is 30 days, the same as the default of `capacity_planning_for_days`. A blank or zero setting is replaced by 30 when the settings are saved, and reading the horizon also falls back to 30.

**Evidence** [manufacturing_settings.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L11-L11) `<module>`; [manufacturing_settings.json L74–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L74-L81) `<module>`; [manufacturing_settings.py L14–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L14-L44) `ManufacturingSettings`; [manufacturing_settings.py L70–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L70-L74) `ManufacturingSettings.before_save`; [manufacturing_settings.py L87–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.py#L87-L91) `get_capacity_planning_days`

---

<a id="e-mfg-rest-109"></a>

### E-MFG-REST-109 · Job card actions allowed from the workstation

`permission` · trigger `called-by:module` · applies to Workstation, Job Card · confidence high

Only the job card operations `start_timer`, `pause_job`, `resume_job` and `complete_job_card` are in the allowed set for the workstation dashboard's update call.

**Evidence** [workstation.py L536–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.py#L536-L543) `<module>`

---

<a id="e-mfg-rest-110"></a>

### E-MFG-REST-110 · BOM browser fields read

`data-model` · trigger `called-by:module` · applies to BOM · confidence high

The BOM browser reads for each BOM its item, quantity, UOM, company, status flags including `is_phantom_bom` and the three base costs; for component lines the item, sub-BOM, phantom and do-not-explode flags, quantities, conversion factor and base rate and amount; and for operations the operation, workstation, `time_in_mins`, `base_hour_rate` and `base_operating_cost`.

**Evidence** [bom_browser.py L10–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/page/bom_browser/bom_browser.py#L10-L47) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-rest-111"></a>

### E-MFG-REST-111 · Production Analytics statuses

`report` · trigger `called-by:module` · applies to Production Analytics report · confidence high

Production Analytics tracks Work Orders under the statuses Not Started, Overdue, Pending, Completed, Closed and Stopped, in that order.

**Evidence** [production_analytics.py L16–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/report/production_analytics/production_analytics.py#L16-L16) `<module>`

---

<a id="e-mfg-rest-113"></a>

### E-MFG-REST-113 · Unused job card status colour mapping

`data-model` · trigger `client` · applies to Workstation, Job Card · confidence high

The dashboard class defines a routine mapping job card status to a background colour (Pending and Submitted blue, In Process yellow, Open gray, Closed green, Work In Progress orange), but nothing calls it, so these colours are not applied.

**Evidence** [workstation.js L538–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/workstation/workstation.js#L538-L561) `<module>`

---

<a id="e-mfg-rest-114"></a>

### E-MFG-REST-114 · Manufacturing dashboard data bundle

`report` · trigger `called-by:dashboard setup` · applies to Manufacturing dashboard · confidence high

The manufacturing dashboard setup returns three groups: the dashboards, their charts and their number cards. The single dashboard is named Manufacturing and places the charts Produced Quantity, Completed Operation, Work Order Analysis, Quality Inspection Analysis, Pending Work Order, Last Month Downtime Analysis (half width) and Work Order Qty Analysis and Job Card Analysis (full width), with cards for monthly total and completed Work Orders, ongoing Job Cards and monthly Quality Inspections.

**Open questions**

- No caller of these definitions was found in the checkout; the framework dashboard sync reads JSON files from the module dashboard, chart and number card folders, so whether these definitions are still used was not established.

**Evidence** [dashboard_fixtures.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L13-L20) `get_data`; [dashboard_fixtures.py L23–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L23-L45) `get_dashboards`

---

<a id="e-mfg-rest-115"></a>

### E-MFG-REST-115 · Quantity and operation trend charts

`report` · trigger `called-by:dashboard setup` · applies to Work Order, Work Order Operation · confidence high

Produced Quantity is a monthly line chart over the last year summing `produced_qty` of Work Orders with `docstatus` 1, dated by the modified time. Completed Operation is a quarterly line chart over the last year summing `completed_qty` of Work Order Operation rows with `docstatus` 1, dated by creation.

**Open questions**

- No caller of these definitions was found in the checkout; the framework dashboard sync reads JSON files from the module dashboard, chart and number card folders, so whether these definitions are still used was not established.

**Evidence** [dashboard_fixtures.py L54–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L54-L88) `get_charts`

---

<a id="e-mfg-rest-116"></a>

### E-MFG-REST-116 · Report based dashboard charts and their company

`report` · trigger `called-by:dashboard setup` · applies to Work Order, Job Card, Quality Inspection · confidence high

The report charts use the default company, or else any non-group company. Work Order Summary supplies three charts grouped by Status (donut), Age (donut) and Quantity (stacked bar). Job Card Summary (stacked bar) is filtered by company, `docstatus` 1 and a Monthly `range`. Quality Inspection Summary (donut) and Downtime Analysis (bar) take no filters.

**Open questions**

- No caller of these definitions was found in the checkout; the framework dashboard sync reads JSON files from the module dashboard, chart and number card folders, so whether these definitions are still used was not established.

**Evidence** [dashboard_fixtures.py L48–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L48-L54) `get_charts`; [dashboard_fixtures.py L89–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L89-L147) `get_charts`; [dashboard_fixtures.py L148–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L148-L178) `get_charts`

---

<a id="e-mfg-rest-117"></a>

### E-MFG-REST-117 · Manufacturing number cards

`report` · trigger `called-by:dashboard setup` · applies to Work Order, Job Card, Quality Inspection · confidence high

Four count cards are defined with weekly percentage statistics. Three count submitted documents created between one month before today and today: all Work Orders, Work Orders with `status` Completed, and Quality Inspections. The ongoing Job Card card counts submitted Job Cards whose `status` is not Completed, without a date limit. The date bounds are fixed when the definitions are built.

**Open questions**

- No caller of these definitions was found in the checkout; the framework dashboard sync reads JSON files from the module dashboard, chart and number card folders, so whether these definitions are still used was not established.

**Evidence** [dashboard_fixtures.py L181–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/dashboard_fixtures.py#L181-L248) `get_number_cards`

---

<a id="e-mfg-rest-118"></a>

### E-MFG-REST-118 · Blanket Order pricing is prepared before validation

`defaulting` · trigger `before_validate` · applies to Blanket Order · confidence high

Before validation, when `blanket_order_type` is set, the Blanket Order sets its currency, then its conversion rate, then its price list and price list rate settings, and finally fills missing row rates. Nothing is done while the type is blank.

**Evidence** [blanket_order.py L72–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L72-L79) `BlanketOrder.before_validate`

---

<a id="e-mfg-rest-119"></a>

### E-MFG-REST-119 · Rows saved without a rate take the price list rate

`defaulting` · trigger `before_validate` · applies to Blanket Order · confidence high

Only rows that have an `item_code` and no `rate` at all (missing or empty, not zero) are filled, and only when the order has the price list of its type. Unless permissions are ignored for the save, the user must first have select permission on the order's party. The rate details computed from the price list are copied into those rows by row name; other rows are untouched.

**Refused when**

- The save is refused when the user lacks select permission on the existing Customer or Supplier of the order.

**Edge cases**

- The price list rates of rows that already carry a rate are not refreshed here. A row for which no usable price exists gets `price_list_rate` 0 and still has no `rate`; the later base rate step writes that empty rate back as 0.

**Evidence** [blanket_order.py L81–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L81-L94) `BlanketOrder.set_missing_rates`; [pricing_rule.py L940–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/pricing_rule.py#L940-L944) `validate_pricing_parties`; [blanket_order_pricing.py L156–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L156-L168) `get_price_list_rates`; [blanket_order_pricing.py L181–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L181-L185) `get_rate_and_base_amount`; [blanket_order_pricing.py L173–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L173-L178) `set_base_rates`

---

<a id="e-mfg-rest-120"></a>

### E-MFG-REST-120 · Blanket Order validation sequence and terms

`validation` · trigger `validate` · applies to Blanket Order · confidence high

A chosen terms template is checked first against the Selling side for a Selling order and the Buying side otherwise. With a blank type nothing else runs. Otherwise the order checks party, dates, duplicate items and quantities, sets party item codes and base rates, clears stale terms, and, when `tc_name` is set and `terms` is empty, renders the template text into `terms`.

**Evidence** [blanket_order.py L96–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L96-L111) `BlanketOrder.validate`

---

<a id="e-mfg-rest-121"></a>

### E-MFG-REST-121 · Terms template must be enabled and applicable

`validation` · trigger `validate` · applies to Blanket Order · confidence high

A terms template is refused when it is disabled, or when a side (selling or buying) is named and the template is not flagged for it. With no template nothing is checked.

**Refused when**

- Refused when the template is disabled.
- Refused when the template is not applicable to the selling or buying side of the order.

**Edge cases**

- While the order type is blank, the template is still checked, against the buying side.

**Evidence** [blanket_order.py L96–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L96-L99) `BlanketOrder.validate`; [terms_and_conditions.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L198) `validate_terms_and_conditions`; [blanket_order.py L96–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L96-L101) `BlanketOrder.validate`

---

<a id="e-mfg-rest-122"></a>

### E-MFG-REST-122 · Stale terms are cleared and re-rendered

`defaulting` · trigger `validate` · applies to Blanket Order · confidence high

When an existing order changes `tc_name` but its `terms` text is still the one saved before, the text is cleared so that the new template is rendered. Rendering requires permission on the template, returns nothing for an empty template, and refuses templates that contain a dot followed by two underscores. The text is rendered only after the user passes the permission check on the template and the template passes the enabled and applicability check again, for the selling side on a Selling order and the buying side otherwise.

**Refused when**

- Rendering is refused for a template containing the forbidden attribute pattern.

**Evidence** [blanket_order.py L109–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L109-L111) `BlanketOrder.validate`; [terms_and_conditions.py L45–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L45-L60) `get_terms_and_conditions`; [terms_and_conditions.py L227–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L227-L232) `clear_stale_terms`; [terms_and_conditions.py L264–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L264-L265) `get_terms_module`

---

<a id="e-mfg-rest-123"></a>

### E-MFG-REST-123 · Validity dates can be re-checked after submission

`validation` · trigger `before_update_after_submit` · applies to Blanket Order · confidence high

When a submitted Blanket Order is changed, only the date order check runs again.

**Evidence** [blanket_order.py L113–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L113-L114) `BlanketOrder.before_update_after_submit`

---
