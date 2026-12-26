---
title: "E-MFG-WO: rules 001 to 120"
description: "Rule catalogue for Work orders and job cards, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Work orders and job cards](/kb/manufacturing/e-mfg-wo/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-mfg-wo-001"></a>

### E-MFG-WO-001 · Work order identity and status

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `naming_series` is a choice among MFG-WO-.YYYY.- (mandatory; not copied to duplicates or amendments; fixed once saved). `status` is a choice among an empty value, Draft, Submitted, Not Started, In Process, Stock Reserved, Stock Partially Reserved, Completed, Stopped, Closed, Cancelled (mandatory; read-only; not copied to duplicates or amendments; default Draft; shown only when the record has been saved). `amended_from` is a link to Work Order (read-only; not copied to duplicates or amendments). `company` is a link to Company (mandatory). The form remembers the last chosen `company` as the next default (`remember_last_selected_value`).

**Evidence** [work_order.json L112–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L112-L135) `<module>`; [work_order.json L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L207-L216) `<module>`; [work_order.json L498–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L498-L508) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`; [work_order.json L207–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L207-L216) `<module>`

---

<a id="e-mfg-wo-002"></a>

### E-MFG-WO-002 · Work order item and BOM selection

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `production_item` is a link to Item (mandatory). `item_name` is short text (read-only; shown only when a production item is chosen; copied from `item_name` of the record in `production_item` only when empty). `image` is an image attachment (read-only; hidden; copied from `image` of the record in `production_item`). `bom_no` is a link to BOM (mandatory). `use_multi_level_bom` is a yes/no flag (default 1; read-only when the order is linked to a subcontracting inward order). `allow_alternative_item` is a yes/no flag (default 0; shown only when the order is not linked to a subcontracting inward order). `description` is free text (read-only). `stock_uom` is a link to UOM (read-only; copied from `stock_uom` of the record in `production_item` only when empty). `product_bundle_item` is a link to Item (read-only; not copied to duplicates or amendments).

**Evidence** [work_order.json L136–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L136-L193) `<module>`; [work_order.json L426–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L426-L442) `<module>`; [work_order.json L489–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L489-L497) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-003"></a>

### E-MFG-WO-003 · Work order quantities

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `qty` is a decimal number (mandatory; default 1.0). `material_transferred_for_manufacturing` is a decimal number (read-only; not copied to duplicates or amendments; default 0; shown only when the order is submitted, material transfer is not skipped and semi-finished goods are not tracked). `additional_transferred_qty` is a decimal number (read-only; not copied to duplicates or amendments; default 0; shown only when the order is submitted and material transfer is not skipped). `produced_qty` is a decimal number (read-only; not copied to duplicates or amendments; default 0; shown only when the order is submitted). `process_loss_qty` is a decimal number (read-only; not copied to duplicates or amendments; not negative; shown only when the process loss quantity is non-zero). `disassembled_qty` is a decimal number (read-only; not copied to duplicates or amendments; shown only when the order is submitted). `max_producible_qty` is a decimal number (read-only; hidden; not copied to duplicates or amendments; not negative). `lead_time` is a decimal number (read-only).

**Evidence** [work_order.json L217–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L217-L246) `<module>`; [work_order.json L528–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L528-L534) `<module>`; [work_order.json L585–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L585-L593) `<module>`; [work_order.json L638–645](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L638-L645) `<module>`; [work_order.json L653–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L653-L661) `<module>`; [work_order.json L679–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L679-L687) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-004"></a>

### E-MFG-WO-004 · Work order transfer and completion options

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `skip_transfer` is a yes/no flag (default 0). `from_wip_warehouse` is a yes/no flag (default 0; shown only when material transfer is skipped and there is no subcontracting inward order). `transfer_material_against` is a choice among an empty value, Work Order, Job Card (shown only when the order has operations and does not track semi-finished goods; copied from `transfer_material_against` of the record in `bom_no` only when empty). `track_semi_finished_goods` is a yes/no flag (read-only; hidden; default 0; copied from `track_semi_finished_goods` of the record in `bom_no`). `complete_work_order_based_on` is a choice among Manufactured Qty + Process Loss Qty, Manufactured Qty (read-only; not copied to duplicates or amendments; shown only when the field has a value). `reserve_stock` is a yes/no flag (default 0; read-only when a subcontracting inward order is linked). `update_consumed_material_cost_in_project` is a yes/no flag (default 1).

**Evidence** [work_order.json L194–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L194-L200) `<module>`; [work_order.json L263–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L263-L269) `<module>`; [work_order.json L364–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L364-L372) `<module>`; [work_order.json L513–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L513-L518) `<module>`; [work_order.json L612–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L612-L637) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-005"></a>

### E-MFG-WO-005 · Work order warehouses

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `source_warehouse` is a link to Warehouse (read-only when the order is linked to a subcontracting inward order). `wip_warehouse` is a link to Warehouse (shown only when it is not the case that transfer is skipped on a subcontracting inward order; mandatory when material transfer is not skipped, or consumption is from the WIP warehouse). `fg_warehouse` is a link to Warehouse (read-only when a subcontracting inward order is linked). `scrap_warehouse` is a link to Warehouse. The pickers of `source_warehouse`, `wip_warehouse`, `fg_warehouse` and `scrap_warehouse` each offers only enabled warehouses that are not group warehouses (a filter declared on the field): `disabled` is 0 and `is_group` is 0.

**Evidence** [work_order.json L276–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L276-L302) `<module>`; [work_order.json L519–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L519-L527) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`; [work_order.json L519–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L519-L527) `<module>`; [work_order.json L276–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L276-L285) `<module>`; [work_order.json L286–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L286-L294) `<module>`; [work_order.json L295–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L295-L302) `<module>`

---

<a id="e-mfg-wo-006"></a>

### E-MFG-WO-006 · Work order source documents

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `sales_order` is a link to Sales Order (shown only when the order is not linked to a subcontracting inward order). `sales_order_item` is short text (read-only; hidden). `project` is a link to Project. `material_request` is a link to Material Request (read-only; shown only when the order is not linked to a subcontracting inward order). `material_request_item` is short text (read-only; hidden). `production_plan` is a link to Production Plan (read-only; not copied to duplicates or amendments). `production_plan_item` is short text (read-only; not copied to duplicates or amendments). `production_plan_sub_assembly_item` is short text (read-only; hidden; not copied to duplicates or amendments). `mps` is a link to Master Production Schedule (read-only). `subcontracting_inward_order` is a link to Subcontracting Inward Order (read-only; shown only when a subcontracting inward order is linked). `subcontracting_inward_order_item` is short text (read-only; hidden; not copied to duplicates or amendments).

**Evidence** [work_order.json L247–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L247-L262) `<module>`; [work_order.json L448–488](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L448-L488) `<module>`; [work_order.json L576–584](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L576-L584) `<module>`; [work_order.json L646–652](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L646-L652) `<module>`; [work_order.json L662–678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L662-L678) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-007"></a>

### E-MFG-WO-007 · Work order dates

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `planned_start_date` is a date and time (mandatory; editable after submission; default now). `planned_end_date` is a date and time (editable after submission; not copied to duplicates or amendments; read-only when the order has operations). `actual_start_date` is a date and time (editable after submission; read-only when the order has operations). `actual_end_date` is a date and time (editable after submission; read-only when the order has operations). `expected_delivery_date` is a date (editable after submission).

**Evidence** [work_order.json L316–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L316-L330) `<module>`; [work_order.json L335–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L335-L355) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-008"></a>

### E-MFG-WO-008 · Work order operating cost fields

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `planned_operating_cost` is a money amount (read-only). `actual_operating_cost` is a money amount (read-only; not copied to duplicates or amendments). `additional_operating_cost` is a money amount (not copied to duplicates or amendments). `corrective_operation_cost` is a money amount (read-only; editable after submission; not copied to duplicates or amendments). `total_operating_cost` is a money amount (read-only; not copied to duplicates or amendments). The money fields are in the default currency of the company.

**Evidence** [work_order.json L385–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L385-L406) `<module>`; [work_order.json L411–418](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L411-L418) `<module>`; [work_order.json L565–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L565-L575) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-009"></a>

### E-MFG-WO-009 · Work order serial and batch settings

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `has_serial_no` is a yes/no flag (read-only; default 0; copied from `has_serial_no` of the record in `production_item`). `has_batch_no` is a yes/no flag (read-only; default 0; copied from `has_batch_no` of the record in `production_item`). `batch_size` is a decimal number (default 0; shown only when the item has batches).

**Evidence** [work_order.json L542–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L542-L564) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-010"></a>

### E-MFG-WO-010 · Work order child tables

`data-model` · trigger `validate` · applies to Work Order · confidence high

On Work Order: `required_items` is a child table of Work Order Item (not copied to duplicates or amendments). `operations` is a child table of Work Order Operation. `non_stock_items` is a child table of Work Order Additional Item (read-only; virtual (not stored)). `secondary_items` is a child table of Work Order Additional Item (read-only; virtual (not stored)).

**Evidence** [work_order.json L303–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L303-L309) `<module>`; [work_order.json L373–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L373-L378) `<module>`; [work_order.json L722–729](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L722-L729) `<module>`; [work_order.json L734–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L734-L741) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-011"></a>

### E-MFG-WO-011 · Required item identity

`data-model` · trigger `validate` · applies to Work Order Item · confidence high

On Work Order Item: `item_code` is a link to Item. `item_name` is short text (read-only). `description` is long text (read-only). `operation` is a link to Operation. `operation_row_id` is a whole number (read-only). `stock_uom` is a link to UOM (read-only; copied from `stock_uom` of the record in `item_code`). `rate` is a money amount (read-only). `amount` is a money amount (read-only).

**Evidence** [work_order_item.json L40–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L40-L53) `<module>`; [work_order_item.json L68–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L68-L79) `<module>`; [work_order_item.json L153–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L153-L164) `<module>`; [work_order_item.json L181–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L181-L194) `<module>`; [work_order_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.py#L9-L9) `WorkOrderItem`

---

<a id="e-mfg-wo-012"></a>

### E-MFG-WO-012 · Required item quantities

`data-model` · trigger `validate` · applies to Work Order Item · confidence high

On Work Order Item: `required_qty` is a decimal number. `transferred_qty` is a decimal number (read-only; shown only when the order does not skip material transfer). `requested_qty` is a decimal number (read-only; not copied to duplicates or amendments; shown only when the order does not skip material transfer). `picked_qty` is a decimal number (read-only; not copied to duplicates or amendments; shown only when the order does not skip material transfer). `consumed_qty` is a decimal number (read-only; shown only when the order does not skip material transfer). `returned_qty` is a decimal number (read-only). `subcontracted_qty` is a decimal number (read-only; not copied to duplicates or amendments; not negative). `stock_reserved_qty` is a decimal number (read-only; not copied to duplicates or amendments).

**Evidence** [work_order_item.json L85–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L85-L114) `<module>`; [work_order_item.json L132–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L132-L140) `<module>`; [work_order_item.json L165–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L165-L180) `<module>`; [work_order_item.json L203–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L203-L210) `<module>`; [work_order_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.py#L9-L9) `WorkOrderItem`

---

<a id="e-mfg-wo-013"></a>

### E-MFG-WO-013 · Required item sourcing and flags

`data-model` · trigger `validate` · applies to Work Order Item · confidence high

On Work Order Item: `source_warehouse` is a link to Warehouse (read-only when the order has a subcontracting inward order and the row is a customer provided item). `available_qty_at_source_warehouse` is a decimal number (read-only). `available_qty_at_wip_warehouse` is a decimal number (read-only). `allow_alternative_item` is a yes/no flag (default 0; shown only when the order has no subcontracting inward order). `include_item_in_manufacturing` is a yes/no flag (default 0). `is_additional_item` is a yes/no flag (read-only; not copied to duplicates or amendments; default 0). `voucher_detail_reference` is short text (read-only; not copied to duplicates or amendments; shown only when the row is an additional item). `is_customer_provided_item` is a yes/no flag (read-only; default 0; copied from `is_customer_provided_item` of the record in `item_code`). The `source_warehouse` picker offers only enabled warehouses that are not group warehouses (a filter declared on the field) (`disabled` 0 and `is_group` 0), and user permission restrictions are not applied to this field (`ignore_user_permissions`).

**Evidence** [work_order_item.json L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L54-L63) `<module>`; [work_order_item.json L115–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L115-L127) `<module>`; [work_order_item.json L141–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L141-L152) `<module>`; [work_order_item.json L211–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L211-L234) `<module>`; [work_order_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.py#L9-L9) `WorkOrderItem`; [work_order_item.json L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L54-L63) `<module>`

---

<a id="e-mfg-wo-014"></a>

### E-MFG-WO-014 · Operation definition and status

`data-model` · trigger `validate` · applies to Work Order Operation · confidence high

On Work Order Operation: `operation` is a link to Operation (mandatory). `bom` is a link to BOM (not copied to duplicates or amendments). `bom_operation` is short text (read-only; hidden). `description` is rich text. `sequence_id` is a whole number (not negative). `status` is a choice among Pending, Work in Progress, Completed (not copied to duplicates or amendments; default Pending). `workstation` is a link to Workstation. `workstation_type` is a link to Workstation Type. `batch_size` is a decimal number (not negative; default 1). `quality_inspection_required` is a yes/no flag (default 0).

**Evidence** [work_order_operation.json L55–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L55-L89) `<module>`; [work_order_operation.json L98–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L98-L116) `<module>`; [work_order_operation.json L208–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L208-L221) `<module>`; [work_order_operation.json L230–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L230-L235) `<module>`; [work_order_operation.json L320–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L320-L325) `<module>`; [work_order_operation.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.py#L8-L8) `WorkOrderOperation`

---

<a id="e-mfg-wo-015"></a>

### E-MFG-WO-015 · Operation quantities, times and cost

`data-model` · trigger `validate` · applies to Work Order Operation · confidence high

On Work Order Operation: `completed_qty` is a decimal number (not copied to duplicates or amendments). `process_loss_qty` is a decimal number (read-only; not copied to duplicates or amendments). `pending_qty` is a decimal number (read-only; not copied to duplicates or amendments). `time_in_mins` is a decimal number (mandatory). `planned_start_time` is a date and time (read-only; not copied to duplicates or amendments). `planned_end_time` is a date and time (read-only; not copied to duplicates or amendments). `actual_start_time` is a date and time (read-only; not copied to duplicates or amendments). `actual_end_time` is a date and time (read-only; not copied to duplicates or amendments). `actual_operation_time` is a decimal number (read-only; not copied to duplicates or amendments). `hour_rate` is a decimal number (read-only). `planned_operating_cost` is a money amount (read-only). `actual_operating_cost` is a money amount (read-only; not copied to duplicates or amendments).

**Evidence** [work_order_operation.json L90–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L90-L97) `<module>`; [work_order_operation.json L122–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L122-L135) `<module>`; [work_order_operation.json L140–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L140-L165) `<module>`; [work_order_operation.json L171–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L171-L186) `<module>`; [work_order_operation.json L191–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L191-L207) `<module>`; [work_order_operation.json L236–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L236-L243) `<module>`; [work_order_operation.json L326–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L326-L332) `<module>`; [work_order_operation.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.py#L8-L8) `WorkOrderOperation`

---

<a id="e-mfg-wo-016"></a>

### E-MFG-WO-016 · Operation semi-finished goods fields

`data-model` · trigger `validate` · applies to Work Order Operation · confidence high

On Work Order Operation: `bom_no` is a link to BOM (read-only). `finished_good` is a link to Item (read-only). `output_qty` is a decimal number (read-only; not negative). `wip_warehouse` is a link to Warehouse. `fg_warehouse` is a link to Warehouse. `source_warehouse` is a link to Warehouse. `is_subcontracted` is a yes/no flag (read-only; default 0). `skip_material_transfer` is a yes/no flag (read-only; default 0). `backflush_from_wip_warehouse` is a yes/no flag (read-only; default 0).

**Evidence** [work_order_operation.json L249–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L249-L255) `<module>`; [work_order_operation.json L260–319](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L260-L319) `<module>`; [work_order_operation.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.py#L8-L8) `WorkOrderOperation`

---

<a id="e-mfg-wo-017"></a>

### E-MFG-WO-017 · Virtual cost and secondary item rows

`data-model` · trigger `validate` · applies to Work Order Additional Item · confidence high

On Work Order Additional Item: `item_code` is a link to Item. `type` is short text. `qty` is a decimal number. `uom` is a link to UOM. `amount` is a money amount. `rate` is a money amount. The record type is virtual: its rows are not stored in a table of their own.

**Evidence** [work_order_additional_item.json L18–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_additional_item/work_order_additional_item.json#L18-L30) `<module>`; [work_order_additional_item.json L35–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_additional_item/work_order_additional_item.json#L35-L59) `<module>`; [work_order_additional_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_additional_item/work_order_additional_item.py#L8-L8) `WorkOrderAdditionalItem`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-018"></a>

### E-MFG-WO-018 · Job card identity and status

`data-model` · trigger `validate` · applies to Job Card · confidence high

On Job Card: `naming_series` is a choice among PO-JOB.##### (mandatory; not copied to duplicates or amendments; default PO-JOB.#####). `status` is a choice among Open, Work In Progress, Partially Transferred, Material Transferred, On Hold, Submitted, To Manufacture, Cancelled, Completed (read-only; editable after submission; not copied to duplicates or amendments; default Open). `amended_from` is a link to Job Card (read-only; not copied to duplicates or amendments). `company` is a link to Company (mandatory). `posting_date` is a date (default Today). `remarks` is free text. `barcode` is a barcode (read-only).

**Evidence** [job_card.json L144–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L144-L156) `<module>`; [job_card.json L258–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L258-L262) `<module>`; [job_card.json L267–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L267-L294) `<module>`; [job_card.json L313–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L313-L318) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`

---

<a id="e-mfg-wo-019"></a>

### E-MFG-WO-019 · Job card work order and operation links

`data-model` · trigger `validate` · applies to Job Card · confidence high

On Job Card: `work_order` is a link to Work Order (mandatory). `operation` is a link to Operation (mandatory). `operation_id` is short text (read-only; hidden). `operation_row_id` is a whole number. `sequence_id` is a whole number (read-only). `workstation` is a link to Workstation (mandatory). `workstation_type` is a link to Workstation Type. `production_item` is a link to Item (read-only; shown only when no finished good is set; copied from `production_item` of the record in `work_order`). `item_name` is a display value (read-only; copied from `item_name` of the record in `production_item` only when empty). `bom_no` is a link to BOM (read-only; shown only when no finished good is set; copied from `bom_no` of the record in `work_order`). `project` is a link to Project.

**Evidence** [job_card.json L104–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L104-L139) `<module>`; [job_card.json L229–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L229-L235) `<module>`; [job_card.json L252–257](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L252-L257) `<module>`; [job_card.json L304–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L304-L312) `<module>`; [job_card.json L319–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L319-L333) `<module>`; [job_card.json L425–430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L425-L430) `<module>`; [job_card.json L523–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L523-L527) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`

---

<a id="e-mfg-wo-020"></a>

### E-MFG-WO-020 · Job card quantities

`data-model` · trigger `validate` · applies to Job Card · confidence high

On Job Card: `for_quantity` is a decimal number. `total_completed_qty` is a decimal number (read-only; editable after submission; not negative; default 0; shown only when the job card is not subcontracted). `process_loss_qty` is a decimal number (read-only; shown only when the process loss quantity is non-zero). `pending_qty` is a decimal number (not negative). `manufactured_qty` is a decimal number (read-only; shown only when a finished good is set). `transferred_qty` is a decimal number (read-only; default 0; shown only when the component table has rows). `requested_qty` is a decimal number (read-only; default 0; shown only when the job card is not corrective). `stock_uom` is a link to UOM (read-only).

**Evidence** [job_card.json L157–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L157-L170) `<module>`; [job_card.json L192–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L192-L202) `<module>`; [job_card.json L236–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L236-L251) `<module>`; [job_card.json L450–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L450-L456) `<module>`; [job_card.json L568–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L568-L574) `<module>`; [job_card.json L646–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L646-L651) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`

---

<a id="e-mfg-wo-021"></a>

### E-MFG-WO-021 · Job card timing fields

`data-model` · trigger `validate` · applies to Job Card · confidence high

On Job Card: `time_logs` is a child table of Job Card Time Log. `total_time_in_mins` is a decimal number (read-only). `time_required` is a decimal number. `expected_start_date` is a date and time. `expected_end_date` is a date and time. `actual_start_date` is a date and time (read-only). `actual_end_date` is a date and time (read-only). `scheduled_time_logs` is a child table of Job Card Scheduled Time (read-only). `employee` is a multi-select list stored in Job Card Time Log (read-only; editable after submission). `is_paused` is a yes/no flag (read-only; hidden; default 0).

**Evidence** [job_card.json L179–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L179-L185) `<module>`; [job_card.json L207–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L207-L212) `<module>`; [job_card.json L395–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L395-L402) `<module>`; [job_card.json L431–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L431-L440) `<module>`; [job_card.json L473–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L473-L496) `<module>`; [job_card.json L589–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L589-L596) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`

---

<a id="e-mfg-wo-022"></a>

### E-MFG-WO-022 · Job card warehouses and material options

`data-model` · trigger `validate` · applies to Job Card · confidence high

On Job Card: `wip_warehouse` is a link to Warehouse (mandatory when no finished good is set, or material transfer is not skipped, or transfer is skipped while consumption is taken from the WIP warehouse). `source_warehouse` is a link to Warehouse. `target_warehouse` is a link to Warehouse (shown only when semi-finished goods are tracked; mandatory when semi-finished goods are tracked). `items` is a child table of Job Card Item. `skip_material_transfer` is a yes/no flag (default 0; shown only when a finished good is set). `backflush_from_wip_warehouse` is a yes/no flag (default 0; shown only when a finished good is set and material transfer is skipped). The pickers of `source_warehouse`, `wip_warehouse` and `target_warehouse` each offers only enabled warehouses that are not group warehouses (a filter declared on the field) (`disabled` 0 and `is_group` 0).

**Evidence** [job_card.json L171–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L171-L178) `<module>`; [job_card.json L217–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L217-L222) `<module>`; [job_card.json L514–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L514-L522) `<module>`; [job_card.json L528–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L528-L534) `<module>`; [job_card.json L575–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L575-L588) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`; [job_card.json L528–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L528-L534) `<module>`; [job_card.json L171–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L171-L178) `<module>`; [job_card.json L514–522](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L514-L522) `<module>`

---

<a id="e-mfg-wo-023"></a>

### E-MFG-WO-023 · Job card semi-finished goods and subcontracting fields

`data-model` · trigger `validate` · applies to Job Card · confidence high

On Job Card: `finished_good` is a link to Item (read-only). `semi_fg_bom` is a link to BOM (read-only). `track_semi_finished_goods` is a yes/no flag (read-only; hidden; default 0; shown only when the job card is not corrective; copied from `track_semi_finished_goods` of the record in `work_order`). `is_subcontracted` is a yes/no flag (read-only; default 0; shown only when the job card is not corrective). `secondary_items` is a child table of Job Card Secondary Item (not copied to duplicates or amendments). `sub_operations` is a child table of Job Card Operation (read-only).

**Evidence** [job_card.json L342–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L342-L349) `<module>`; [job_card.json L506–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L506-L513) `<module>`; [job_card.json L540–554](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L540-L554) `<module>`; [job_card.json L597–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L597-L607) `<module>`; [job_card.json L626–633](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L626-L633) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`

---

<a id="e-mfg-wo-024"></a>

### E-MFG-WO-024 · Job card quality, traceability and corrective fields

`data-model` · trigger `validate` · applies to Job Card · confidence high

On Job Card: `quality_inspection` is a link to Quality Inspection (not copied to duplicates or amendments; shown only when the record has been saved). `quality_inspection_template` is a link to Quality Inspection Template (copied from `quality_inspection_template` of the record in `operation`). `serial_no` is free text (read-only; hidden). `batch_no` is a link to Batch (read-only; hidden). `serial_and_batch_bundle` is a link to Serial and Batch Bundle (read-only; not copied to duplicates or amendments). `is_corrective_job_card` is a yes/no flag (read-only; default 0). `for_job_card` is a link to Job Card (read-only). `for_operation` is a link to Operation (copied from `operation` of the record in `for_job_card` only when empty). `hour_rate` is a money amount (shown only when the job card is corrective).

**Evidence** [job_card.json L334–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L334-L341) `<module>`; [job_card.json L356–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L356-L361) `<module>`; [job_card.json L369–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L369-L375) `<module>`; [job_card.json L380–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L380-L394) `<module>`; [job_card.json L403–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L403-L424) `<module>`; [job_card.json L441–449](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L441-L449) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`

---

<a id="e-mfg-wo-025"></a>

### E-MFG-WO-025 · Job card component row

`data-model` · trigger `validate` · applies to Job Card Item · confidence high

On Job Card Item: `item_code` is a link to Item (mandatory). `source_warehouse` is a link to Warehouse. `uom` is a link to UOM. `item_name` is short text (read-only). `description` is long text (read-only). `required_qty` is a decimal number. `allow_alternative_item` is a yes/no flag (default 0). `item_group` is a link to Item Group (read-only; copied from `item_group` of the record in `item_code`). `stock_uom` is a link to UOM (copied from `stock_uom` of the record in `item_code`). `transferred_qty` is a decimal number (read-only; not copied to duplicates or amendments). `consumed_qty` is a decimal number (read-only; not copied to duplicates or amendments). The `source_warehouse` picker offers only enabled warehouses that are not group warehouses (a filter declared on the field) (`disabled` 0 and `is_group` 0), and user permission restrictions are not applied to this field (`ignore_user_permissions`).

**Evidence** [job_card_item.json L25–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.json#L25-L47) `<module>`; [job_card_item.json L52–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.json#L52-L63) `<module>`; [job_card_item.json L69–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.json#L69-L74) `<module>`; [job_card_item.json L79–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.json#L79-L114) `<module>`; [job_card_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.py#L8-L8) `JobCardItem`; [job_card_item.json L33–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.json#L33-L41) `<module>`

---

<a id="e-mfg-wo-026"></a>

### E-MFG-WO-026 · Job card sub-operation row

`data-model` · trigger `validate` · applies to Job Card Operation · confidence high

On Job Card Operation: `status` is a choice among Complete, Pause, Pending, Work In Progress (read-only; default Pending). `completed_time` is short text (read-only). `sub_operation` is a link to Operation (read-only). `completed_qty` is a decimal number (read-only). `process_loss_qty` is a decimal number (read-only; not negative).

**Evidence** [job_card_operation.json L15–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_operation/job_card_operation.json#L15-L53) `<module>`; [job_card_operation.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_operation/job_card_operation.py#L9-L9) `JobCardOperation`

---

<a id="e-mfg-wo-027"></a>

### E-MFG-WO-027 · Scheduled time row

`data-model` · trigger `validate` · applies to Job Card Scheduled Time · confidence high

On Job Card Scheduled Time: `from_time` is a date and time. `to_time` is a date and time. `time_in_mins` is a decimal number.

**Evidence** [job_card_scheduled_time.json L14–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_scheduled_time/job_card_scheduled_time.json#L14-L32) `<module>`; [job_card_scheduled_time.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_scheduled_time/job_card_scheduled_time.py#L8-L8) `JobCardScheduledTime`

---

<a id="e-mfg-wo-028"></a>

### E-MFG-WO-028 · Job card secondary item row

`data-model` · trigger `validate` · applies to Job Card Secondary Item · confidence high

On Job Card Secondary Item: `item_code` is a link to Item (mandatory). `item_name` is short text (copied from `item_name` of the record in `item_code`). `description` is free text (read-only; copied from `description` of the record in `item_code`). `stock_qty` is a decimal number (mandatory; not negative). `stock_uom` is a link to UOM (read-only; copied from `stock_uom` of the record in `item_code`). `secondary_item_type` is a choice among Co-Product, By-Product, Scrap, Additional Finished Good (mandatory). `bom_secondary_item` is short text (read-only; hidden).

**Evidence** [job_card_secondary_item.json L20–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.json#L20-L34) `<module>`; [job_card_secondary_item.json L39–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.json#L39-L45) `<module>`; [job_card_secondary_item.json L51–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.json#L51-L58) `<module>`; [job_card_secondary_item.json L63–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.json#L63-L85) `<module>`; [job_card_secondary_item.py L7–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.py#L7-L7) `JobCardSecondaryItem`

---

<a id="e-mfg-wo-029"></a>

### E-MFG-WO-029 · Job card time log row

`data-model` · trigger `validate` · applies to Job Card Time Log · confidence high

On Job Card Time Log: `from_time` is a date and time. `to_time` is a date and time. `time_in_mins` is a decimal number. `completed_qty` is a decimal number (not negative; default 0). `process_loss_qty` is a decimal number (read-only; not negative; default 0). `employee` is a link to Employee. `operation` is a link to Operation (not copied to duplicates or amendments). The `employee` picker offers only employees whose `status` is Active (a filter declared on the field).

**Evidence** [job_card_time_log.json L18–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_time_log/job_card_time_log.json#L18-L31) `<module>`; [job_card_time_log.json L36–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_time_log/job_card_time_log.json#L36-L74) `<module>`; [job_card_time_log.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_time_log/job_card_time_log.py#L8-L8) `JobCardTimeLog`; [job_card_time_log.json L58–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_time_log/job_card_time_log.json#L58-L66) `<module>`

---

<a id="e-mfg-wo-030"></a>

### E-MFG-WO-030 · Work order document settings

`naming` · trigger `validate` · applies to Work Order · confidence high

Work Order is a submittable document named from its naming series field (`naming_series:`), with the series `MFG-WO-.YYYY.-` offered. `production_item` is its title field. It allows bulk edit and data import, tracks changes and records who has seen it, and lists default to `creation` ascending. It declares `parent_work_order` as its tree parent field, although the field list holds no field of that name.

**Open questions**

- Where the tree parent field named in the definition is stored was not established from this file.

**Evidence** [work_order.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L3-L5) `<module>`; [work_order.json L781–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L781-L788) `<module>`; [work_order.json L815–820](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L815-L820) `<module>`; [work_order.json L112–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L112-L121) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-031"></a>

### E-MFG-WO-031 · Job card document settings

`naming` · trigger `validate` · applies to Job Card · confidence high

Job Card is a submittable document named from its naming series (`PO-JOB.#####` by default), titled by `operation`, with change tracking and bulk edit. Lists default to `creation` descending.

**Evidence** [job_card.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L3-L4) `<module>`; [job_card.json L685–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L685-L691) `<module>`; [job_card.json L742–746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L742-L746) `<module>`; [job_card.json L286–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L286-L294) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`

---

<a id="e-mfg-wo-032"></a>

### E-MFG-WO-032 · Work order role permissions

`permission` · trigger `validate` · applies to Work Order · confidence high

Manufacturing User may read, write, create, submit, cancel, amend, delete, import, export, print, email, share and report on Work Order. Stock User may only read it and run reports. The definition grants no other role any right, including Manufacturing Manager.

**Evidence** [work_order.json L790–812](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.json#L790-L812) `<module>`; [work_order.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L119-L119) `WorkOrder`

---

<a id="e-mfg-wo-033"></a>

### E-MFG-WO-033 · Job card role permissions

`permission` · trigger `validate` · applies to Job Card · confidence high

System Manager, Manufacturing User and Manufacturing Manager each may read, write, create, submit, cancel, amend, delete, export, print, email, share and report on Job Card. No other role is granted rights by the definition.

**Evidence** [job_card.json L693–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.json#L693-L739) `<module>`; [job_card.py L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L66-L66) `JobCard`

---

<a id="e-mfg-wo-034"></a>

### E-MFG-WO-034 · Job Card Item table settings

`data-model` · trigger `validate` · applies to Job Card Item · confidence high

Job Card Item is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. Its default sort is `creation` descending. Changes are tracked (`track_changes`).

**Evidence** [job_card_item.json L117–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.json#L117-L117) `<module>`; [job_card_item.json L127–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.json#L127-L128) `<module>`; [job_card_item.json L130–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.json#L130-L130) `<module>`; [job_card_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_item/job_card_item.py#L8-L8) `JobCardItem`

---

<a id="e-mfg-wo-035"></a>

### E-MFG-WO-035 · Job Card Operation table settings

`data-model` · trigger `validate` · applies to Job Card Operation · confidence high

Job Card Operation is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. Its default sort is `creation` descending. Changes are tracked (`track_changes`).

**Evidence** [job_card_operation.json L56–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_operation/job_card_operation.json#L56-L56) `<module>`; [job_card_operation.json L66–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_operation/job_card_operation.json#L66-L67) `<module>`; [job_card_operation.json L69–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_operation/job_card_operation.json#L69-L69) `<module>`; [job_card_operation.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_operation/job_card_operation.py#L9-L9) `JobCardOperation`

---

<a id="e-mfg-wo-036"></a>

### E-MFG-WO-036 · Job Card Scheduled Time table settings

`data-model` · trigger `validate` · applies to Job Card Scheduled Time · confidence high

Job Card Scheduled Time is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. Its default sort is `creation` descending.

**Evidence** [job_card_scheduled_time.json L35–35](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_scheduled_time/job_card_scheduled_time.json#L35-L35) `<module>`; [job_card_scheduled_time.json L43–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_scheduled_time/job_card_scheduled_time.json#L43-L44) `<module>`; [job_card_scheduled_time.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_scheduled_time/job_card_scheduled_time.py#L8-L8) `JobCardScheduledTime`

---

<a id="e-mfg-wo-037"></a>

### E-MFG-WO-037 · Job Card Secondary Item table settings

`data-model` · trigger `validate` · applies to Job Card Secondary Item · confidence high

Job Card Secondary Item is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. Its default sort is `creation` descending. Changes are tracked (`track_changes`).

**Evidence** [job_card_secondary_item.json L88–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.json#L88-L88) `<module>`; [job_card_secondary_item.json L98–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.json#L98-L99) `<module>`; [job_card_secondary_item.json L101–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.json#L101-L101) `<module>`; [job_card_secondary_item.py L7–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_secondary_item/job_card_secondary_item.py#L7-L7) `JobCardSecondaryItem`

---

<a id="e-mfg-wo-038"></a>

### E-MFG-WO-038 · Job Card Time Log table settings

`data-model` · trigger `validate` · applies to Job Card Time Log · confidence high

Job Card Time Log is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. Its default sort is `creation` ascending. Changes are tracked (`track_changes`).

**Evidence** [job_card_time_log.json L78–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_time_log/job_card_time_log.json#L78-L78) `<module>`; [job_card_time_log.json L88–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_time_log/job_card_time_log.json#L88-L89) `<module>`; [job_card_time_log.json L91–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_time_log/job_card_time_log.json#L91-L91) `<module>`; [job_card_time_log.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card_time_log/job_card_time_log.py#L8-L8) `JobCardTimeLog`

---

<a id="e-mfg-wo-039"></a>

### E-MFG-WO-039 · Work Order Additional Item table settings

`data-model` · trigger `validate` · applies to Work Order Additional Item · confidence high

Work Order Additional Item is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. Its default sort is `creation` descending. It is additionally marked virtual (`is_virtual`).

**Evidence** [work_order_additional_item.json L64–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_additional_item/work_order_additional_item.json#L64-L64) `<module>`; [work_order_additional_item.json L74–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_additional_item/work_order_additional_item.json#L74-L75) `<module>`; [work_order_additional_item.json L63–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_additional_item/work_order_additional_item.json#L63-L63) `<module>`; [work_order_additional_item.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_additional_item/work_order_additional_item.py#L8-L8) `WorkOrderAdditionalItem`

---

<a id="e-mfg-wo-040"></a>

### E-MFG-WO-040 · Work Order Item table settings

`data-model` · trigger `validate` · applies to Work Order Item · confidence high

Work Order Item is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. Its default sort is `creation` descending. Changes are tracked (`track_changes`).

**Evidence** [work_order_item.json L237–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L237-L237) `<module>`; [work_order_item.json L247–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L247-L248) `<module>`; [work_order_item.json L250–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.json#L250-L250) `<module>`; [work_order_item.py L9–9](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.py#L9-L9) `WorkOrderItem`

---

<a id="e-mfg-wo-041"></a>

### E-MFG-WO-041 · Work Order Operation table settings

`data-model` · trigger `validate` · applies to Work Order Operation · confidence high

Work Order Operation is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. Its default sort is `creation` descending. Changes are tracked (`track_changes`).

**Evidence** [work_order_operation.json L336–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L336-L336) `<module>`; [work_order_operation.json L345–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L345-L346) `<module>`; [work_order_operation.json L348–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.json#L348-L348) `<module>`; [work_order_operation.py L8–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_operation/work_order_operation.py#L8-L8) `WorkOrderOperation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-042"></a>

### E-MFG-WO-042 · Named refusal types of work orders and job cards

`data-model` · trigger `called-by:validations` · applies to Work Order, Job Card · confidence high

The job card module defines distinct validation error types for time overlap (`OverlapError`), operation sequence, cancellation and over transfer. The work order module defines them for over production, capacity, stock over production, operation too long, item with variants and serial number quantity. Each is a validation error; the rules that raise them state when.

**Evidence** [job_card.py L50–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L50-L63) `<module>`; [work_order.py L83–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L83-L104) `<module>`

---

<a id="e-mfg-wo-043"></a>

### E-MFG-WO-043 · Shared constants of work orders and job cards

`data-model` · trigger `called-by:functions of the package` · applies to Work Order, Job Card, Stock Entry · confidence high

Work orders in status Closed or Stopped count as closed for job cards. A running time log is treated as ending on 31 December 9999. Consumption entries are those with purpose Manufacture or Material Consumption for Manufacture. The work order's job card list searches `name`, `operation`, `workstation` and `status` and returns at most 100 rows per page.

**Evidence** [job_card.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L46-L47) `<module>`; [work_order.py L61–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L61-L61) `<module>`; [timer.py L29–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/timer.py#L29-L31) `<module>`

---

<a id="e-mfg-wo-044"></a>

### E-MFG-WO-044 · Field sets copied by the work order module

`data-model` · trigger `called-by:functions of the package` · applies to Work Order, BOM, Sales Order · confidence high

When Sales Order item rows are read, the fields taken include item, stock quantity, reserved quantity, warehouse, parent order, delivered quantity and conversion factor; packed item rows give item, quantity, warehouse and parent. The operation fields carried from a work order into a BOM are `operation`, `workstation`, `workstation_type`, `description`, `hour_rate`, `sequence_id`, `batch_size` and `quality_inspection_required`. The Sales Order item fields also include the row name and the parent type, and the packed item fields the row name and the parent type.

**Evidence** [work_order.py L62–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L62-L80) `<module>`; [work_order.py L107–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L107-L116) `<module>`

---

<a id="e-mfg-wo-045"></a>

### E-MFG-WO-045 · Virtual rows are never stored

`data-model` · trigger `called-by:framework` · applies to Work Order Additional Item · confidence high

The virtual Work Order Additional Item type implements list, count, statistics, insert, load, update and delete as operations that do nothing, so its rows are only ever those the parent supplies in memory.

**Evidence** [work_order_additional_item.py L8–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_additional_item/work_order_additional_item.py#L8-L51) `<module>`

---

<a id="e-mfg-wo-046"></a>

### E-MFG-WO-046 · Linked document dashboards

`report` · trigger `client` · applies to Work Order, Job Card · confidence high

The Work Order dashboard links Stock Entry, Job Card, Pick List, Serial No, Batch, Material Request and Stock Reservation Entry by `work_order` (Batch by `reference_name`, reservations by `voucher_no`). The Job Card dashboard links Material Request, Stock Entry, Purchase Order, Subcontracting Order and Quality Inspection by `job_card` (inspections by `reference_name`).

**Evidence** [work_order_dashboard.py L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order_dashboard.py#L4-L16) `get_data`; [job_card_dashboard.py L4–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card_dashboard.py#L4-L13) `get_data`

---

<a id="e-mfg-wo-047"></a>

### E-MFG-WO-047 · Database index on required items

`data-model` · trigger `called-by:framework` · applies to Work Order Item · confidence high

The Work Order Item table carries an index over `item_code` and `source_warehouse`.

**Evidence** [work_order_item.py L50–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order_item/work_order_item.py#L50-L51) `on_doctype_update`

---

<a id="e-mfg-wo-048"></a>

### E-MFG-WO-048 · Job card form filters

`validation` · trigger `client` · applies to Job Card · confidence high

The job card form offers only operations of the chosen work order (server query `get_operations`), work orders not Cancelled, Closed or Stopped, enabled items for secondary rows, sub operations of this card in time logs, Active employees of the company, warehouses of the company, and serial and batch bundles of the production item for this card that are not cancelled. Sub operation indicators are red when Pending, green when Complete and orange otherwise. The quality inspection picker of the card uses the inspection search filtered to the finished good, else the production item, with the card as the reference. A new serial and batch bundle opened from the card is pre-filled with the production item, the `wip_warehouse` and the card document type.

**Evidence** [job_card.js L5–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L5-L54) `<module>`; [job_card.js L84–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L84-L88) `<module>`; [job_card.js L203–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L203-L210) `<module>`; [job_card.js L231–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L231-L238) `<module>`

---

<a id="e-mfg-wo-049"></a>

### E-MFG-WO-049 · Entering a pending quantity

`calculation` · trigger `client` · applies to Job Card · confidence high

Changing `pending_qty` on the job card form checks it in this order. When `total_completed_qty` is 0 or less, the value is reset to 0 and the change is refused. When the value is negative it is refused, and the form does not reset it. When it exceeds the remainder, which is `for_quantity` minus `total_completed_qty`, it is reset to 0 and refused. Otherwise `process_loss_qty` is replaced by the remainder minus the pending quantity, not below 0, whatever loss was recorded before. No rounding is applied.

**Refused when**

- A pending quantity is entered before any completion.
- The pending quantity is negative.
- It exceeds the remaining quantity.

**Formula**

process_loss_qty = max(for_quantity - total_completed_qty - pending_qty, 0)

**Evidence** [job_card.js L56–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L56-L82) `<module>`

---

<a id="e-mfg-wo-050"></a>

### E-MFG-WO-050 · Quantity changes on the job card form

`calculation` · trigger `client` · applies to Job Card, Job Card Time Log · confidence high

Editing `for_quantity` calls the server to rebuild the component rows. Clearing a time log's completed quantity zeroes its minutes and end time. A completed quantity edit re-sums `total_completed_qty` from the logs and, when that is non-zero and below `for_quantity`, sets `process_loss_qty` to the difference at quantity precision. Choosing a header `source_warehouse` copies it to every component row.

**Edge cases**

- When the completed total is zero or reaches `for_quantity`, the form leaves the previous `process_loss_qty` as it is.

**Evidence** [job_card.js L1064–1071](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1064-L1071) `<module>`; [job_card.js L1103–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1103-L1141) `<module>`

---

<a id="e-mfg-wo-051"></a>

### E-MFG-WO-051 · Choosing the operation row

`defaulting` · trigger `client` · applies to Job Card · confidence high

Changing the operation clears `operation_id`. With a work order, the matching work order operation rows are fetched; a single row is selected automatically and, when the operation appears several times, the user must pick the row. A reply for a selection that has since changed is ignored.

**Evidence** [job_card.js L735–777](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L735-L777) `<module>`

---

<a id="e-mfg-wo-052"></a>

### E-MFG-WO-052 · Read-only and hidden states of the form

`state` · trigger `client` · applies to Job Card · confidence high

A submitted card locks employees and time logs and their completed quantity and minutes; a submitted or cancelled one locks `pending_qty`. A subcontracted card labels the WIP warehouse as supplier warehouse. `for_quantity` is locked once a stock entry exists. Component rows are hidden when the work order transfers material against the Work Order and the card has no `operation_row_id`. A card of a closed work order cannot be saved and gets no actions.

**Evidence** [job_card.js L90–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L90-L99) `<module>`; [job_card.js L174–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L174-L196) `<module>`; [job_card.js L223–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L223-L229) `<module>`

---

<a id="e-mfg-wo-053"></a>

### E-MFG-WO-053 · Subcontracted job card

`integration` · trigger `client` · applies to Job Card, Purchase Order · confidence high

A subcontracted card shows only, when submitted and `for_quantity` exceeds `manufactured_qty`, a button that builds a subcontracting purchase order; no timer or stock buttons are set up.

**Evidence** [job_card.js L181–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L181-L184) `<module>`; [job_card.js L637–651](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L637-L651) `<module>`

---

<a id="e-mfg-wo-054"></a>

### E-MFG-WO-054 · Material buttons on a job card

`state` · trigger `client` · applies to Job Card, Material Request, Stock Entry · confidence high

For a saved, not cancelled card that does not skip material transfer: a Material Request button appears when some row has less transferred than required and `requested_qty` is below `for_quantity`; a Material Transfer button when some row is under-transferred; both also whenever excess transfer is allowed. Return Components appears on a draft card when some row has more transferred than consumed.

**Evidence** [job_card.js L242–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L242-L280) `<module>`

---

<a id="e-mfg-wo-055"></a>

### E-MFG-WO-055 · Move materials with shortage check

`validation` · trigger `client` · applies to Job Card, Material Request · confidence high

Move Materials asks the server for shortages. With none, the transfer entry is opened; otherwise a dialog lists item, source warehouse, quantity to move, stock and shortage, and offers either a material request for the missing quantity only (`only_shortage`) or continuing to the transfer.

**Evidence** [job_card.js L350–413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L350-L413) `<module>`; [job_card.js L1074–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1074-L1101) `<module>`

---

<a id="e-mfg-wo-056"></a>

### E-MFG-WO-056 · Job steps and submit gating

`state` · trigger `client` · applies to Job Card · confidence high

The steps are Move Materials (only when the card has components, does not skip transfer and is not corrective; done when nothing is under-transferred), Start Job (any time log), Complete Job and Submit. Complete Job is done when a last log exists, has an end time if time logs are enforced, and either `for_quantity` is zero or completed plus process loss plus pending reaches it at quantity precision. On a saved, unchanged draft the Submit action is removed until all earlier steps are done.

**Formula**

accounted = total_completed_qty + process_loss_qty + pending_qty &gt;= for_quantity

**Evidence** [job_card.js L290–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L290-L333) `<module>`

---

<a id="e-mfg-wo-057"></a>

### E-MFG-WO-057 · Start, pause, resume and complete buttons

`state` · trigger `client` · applies to Job Card · confidence high

On a saved draft, when `for_quantity` exceeds completed plus process loss: if materials are not ready (transfer not skipped, not corrective, some row under-transferred) only Move Materials is offered. Otherwise Start is offered when there are no time logs, or a pending or sub operation cycle has ended, and the card is not paused; else Resume when paused; else Pause and Complete while the quantity not yet made is above 0. The quantity not yet made is `for_quantity` minus the sum of process loss and `manufactured_qty`, using `total_completed_qty` when `manufactured_qty` is zero. The action panel is drawn only for a saved draft card.

**Evidence** [job_card.js L802–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L802-L909) `<module>`; [job_card.js L802–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L802-L818) `<module>`; [job_card.js L860–863](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L860-L863) `<module>`

---

<a id="e-mfg-wo-058"></a>

### E-MFG-WO-058 · Starting, pausing and resuming from the form

`integration` · trigger `client` · applies to Job Card, Employee · confidence high

Start uses the card's employees or, when it has none, prompts for Active employees, then calls `start_timer` with the current system time. Resume calls `resume_job` and Pause calls `pause_job` with that time.

**Evidence** [job_card.js L943–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L943-L999) `<module>`; [job_card.js L653–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L653-L662) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-059"></a>

### E-MFG-WO-059 · Elapsed time display

`calculation` · trigger `client` · applies to Job Card · confidence high

Elapsed time is the length of the union of all time log intervals, so overlapping logs of several employees count once, and a log with no end runs to the current system time. The display refreshes every second only while the last time log row has no end time and the card is neither On Hold nor paused. It is shown only on a draft card.

**Evidence** [job_card.js L1001–1054](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1001-L1054) `<module>`; [job_card.js L845–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L845-L852) `<module>`; [job_card.js L845–852](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L845-L852) `<module>`; [job_card.js L1013–1015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1013-L1015) `<module>`

---

<a id="e-mfg-wo-060"></a>

### E-MFG-WO-060 · Completion dialog quantities

`calculation` · trigger `client` · applies to Job Card · confidence high

Complete Job asks for the cycle quantity (default: pending quantity when set, else `for_quantity` minus completed and process loss), completed, pending and process loss quantities. The default completed quantity is limited by the server's `max_completable_qty` (not below 0) when one is supplied. Changing the cycle quantity recomputes completed and pending and zeroes process loss. Editing completed or process loss sets pending to the remainder; editing pending sets process loss to it. The default pending quantity of the cycle is `for_quantity` minus `total_completed_qty` minus `process_loss_qty` at quantity precision, replaced by the card `pending_qty` when that is above 0.

**Formula**

for_quantity = completed + pending + process_loss

**Evidence** [job_card.js L419–447](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L419-L447) `<module>`; [job_card.js L485–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L485-L500) `<module>`; [job_card.js L1157–1164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1157-L1164) `<module>`

---

<a id="e-mfg-wo-061"></a>

### E-MFG-WO-061 · Completion dialog refusals

`validation` · trigger `client` · applies to Job Card · confidence high

In the completion dialog, a negative remainder (cycle quantity minus the other two entered quantities) is handled by the edited field. For completed quantity: when the overproduction percentage is above 0 and no process loss is entered, pending is set to 0 and the value is kept; otherwise completed is capped to the cycle quantity minus process loss and a refusal is shown. For pending quantity: it is accepted silently only when overproduction is allowed and the entered pending quantity is zero; otherwise pending is reset to 0 and refused, the message naming the larger of cycle quantity minus completed and 0. For process loss: a zero or empty loss is accepted silently whatever the settings; otherwise loss is reset to 0 and refused. Submitting the dialog refuses only a negative completed quantity; negative pending or loss quantities are not checked by the browser.

**Refused when**

- Completed quantity is too large.
- Pending quantity is too large.
- Process loss quantity is too large.
- Completed quantity is negative.

**Evidence** [job_card.js L452–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L452-L482) `<module>`; [job_card.js L503–526](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L503-L526) `<module>`; [job_card.js L541–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L541-L567) `<module>`; [job_card.js L609–614](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L609-L614) `<module>`; [job_card.js L1153–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1153-L1155) `<module>`

---

<a id="e-mfg-wo-062"></a>

### E-MFG-WO-062 · Completion dialog sub operation and end time

`state` · trigger `client` · applies to Job Card · confidence high

With sub operations on the card, the completion dialog requires one, offered from those whose completed quantity is below `for_quantity` minus process loss. An End Time field, defaulting to the current system time, is shown when the card has no sub operations, when no time log has an end time, or when the last log has none; it is omitted only when the card has sub operations and its last time log already has an end. The dialog calls `complete_job_card` with the completed quantity, cycle quantity, pending quantity, process loss, end time and sub operation, and reloads the card.

**Evidence** [job_card.js L574–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L574-L607) `<module>`; [job_card.js L615–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L615-L634) `<module>`; [job_card.js L1144–1151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L1144-L1151) `<module>`; [job_card.js L594–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L594-L607) `<module>`

---

<a id="e-mfg-wo-063"></a>

### E-MFG-WO-063 · Record Output for semi-finished goods

`posting` · trigger `client` · applies to Job Card, Stock Entry · confidence high

When no timer is running, a submitted, not subcontracted card that tracks semi-finished goods, has materials moved or skips transfer, and has manufactured plus process loss below `for_quantity` minus pending, offers Record Output. It asks whether to submit the Stock Entry or keep it as draft and calls `make_stock_entry_for_semi_fg_item` with `auto_submit` accordingly.

**Evidence** [job_card.js L101–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L101-L162) `<module>`; [job_card.js L214–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L214-L216) `<module>`

---

<a id="e-mfg-wo-064"></a>

### E-MFG-WO-064 · Creating a corrective job card

`integration` · trigger `client` · applies to Job Card, Operation · confidence high

A submitted card that is neither corrective nor for a finished good offers Corrective Job Card. The user picks a corrective operation and the operation being corrected (the card's operation or one of its sub operations), and the new card returned by the server is opened.

**Evidence** [job_card.js L200–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L200-L202) `<module>`; [job_card.js L679–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L679-L733) `<module>`

---

<a id="e-mfg-wo-065"></a>

### E-MFG-WO-065 · Quality inspection from a job card

`defaulting` · trigger `client` · applies to Job Card, Quality Inspection · confidence high

A new inspection from the card is pre-filled as In Process, referencing the card, with the finished good or else production item, serial number, batch and inspection template.

**Evidence** [job_card.js L204–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L204-L210) `<module>`; [job_card.js L664–677](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L664-L677) `<module>`

---

<a id="e-mfg-wo-066"></a>

### E-MFG-WO-066 · Job card list and calendar views

`report` · trigger `client` · applies to Job Card · confidence high

The list shows drafts with their status, coloured by status (Work In Progress orange, Completed green, Cancelled red, Material Transferred blue, Partially Transferred yellow, Open red, others blue; empty means Open). The calendar uses the time log times through `get_job_details` with an employee filter; the Gantt view uses expected start and end dates.

**Evidence** [job_card_list.js L1–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card_list.js#L1-L19) `<module>`; [job_card_calendar.js L1–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card_calendar.js#L1-L32) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-067"></a>

### E-MFG-WO-067 · Work order form filters

`validation` · trigger `client` · applies to Work Order · confidence high

The form limits warehouses to the company, sales orders, when a production item is set, to those returned by `query_sales_order` for that item (a first filter excluding Closed and On Hold orders is declared but replaced by this second registration, so it never applies, and with no production item the list is not filtered), BOMs to the production item (with a message asking for the item first), production items to stock items, projects to those not Completed or Cancelled, and row operations to those of the BOM. Operation indicators are green when Completed and orange otherwise. The non-stock items grid hides the secondary item type column and the secondary items grid hides the rate column.

**Evidence** [work_order.js L12–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L12-L85) `<module>`; [work_order.js L28–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L28-L34) `<module>`; [work_order.js L75–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L75-L85) `<module>`; [work_order.js L86–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L86-L92) `<module>`; [form.js L2038–2050](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/form.js#L2038-L2050) `<module>`

---

<a id="e-mfg-wo-068"></a>

### E-MFG-WO-068 · Work order defaults on a new form

`defaulting` · trigger `client` · applies to Work Order, Company · confidence high

A new order gets status Draft, empty actual dates, and, when a company is set and no WIP warehouse is chosen, the default WIP and scrap warehouses of that company. The project follows the sales order. When the BOM requires a scrap warehouse the field becomes mandatory. The default warehouses are fetched again when the company changes, only while the WIP warehouse is empty, and a reply for a company that has since changed is ignored.

**Evidence** [work_order.js L105–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L105-L132) `<module>`; [work_order.js L1059–1077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1059-L1077) `<module>`; [work_order.js L143–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L143-L145) `<module>`; [work_order.js L1059–1077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1059-L1077) `<module>`

---

<a id="e-mfg-wo-069"></a>

### E-MFG-WO-069 · Choosing the production item and BOM

`defaulting` · trigger `client` · applies to Work Order, Item, BOM · confidence high

Choosing the item clears the sales order and fills description, stock unit, project, BOM, alternative item flag, transfer basis and item name from the server. A BOM change clears the source warehouse unless the order is from a subcontracting inward order and reloads items and operations; so do changes of quantity and, with a BOM, of the multi level option. A project change re-runs the item lookup only when no BOM is set. Both the item lookup and the reload from the BOM mark the scrap warehouse as mandatory when the server answers that it is required.

**Evidence** [work_order.js L614–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L614-L691) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-070"></a>

### E-MFG-WO-070 · Submit requirements set by the browser

`validation` · trigger `client` · applies to Work Order · confidence high

Before submission the browser makes the source warehouse of every required item mandatory, and `transfer_material_against` mandatory when there are operations. The finished goods warehouse is mandatory unless transfer is skipped or semi-finished goods are tracked. The multi level BOM option is disabled for semi-finished goods tracking.

**Evidence** [work_order.js L693–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L693-L696) `<module>`; [work_order.js L294–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L294-L297) `<module>`; [work_order.js L188–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L188-L188) `<module>`

---

<a id="e-mfg-wo-071"></a>

### E-MFG-WO-071 · Required item row entry

`defaulting` · trigger `client` · applies to Work Order Item · confidence high

Choosing a row item fills name, description, alternative and include flags, a required quantity of 1 when empty and the default warehouse (the order's source warehouse for customer provided items of a subcontracting inward order). Choosing a source warehouse fetches its current stock into `available_qty_at_source_warehouse`; doing so before an item is refused.

**Refused when**

- A source warehouse is chosen before the item code.

**Evidence** [work_order.js L714–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L714-L771) `<module>`

---

<a id="e-mfg-wo-072"></a>

### E-MFG-WO-072 · Browser operating cost

`calculation` · trigger `client` · applies to Work Order, Work Order Operation · confidence high

Changing an operation's workstation copies its hour rate. Planned cost of each operation is hour rate times minutes over 60, rounded to 2 decimals, and their sum is `planned_operating_cost`. Total cost is additional operating cost plus actual operating cost, or planned cost when actual is zero.

**Formula**

planned = round(hour_rate * time_in_mins / 60, 2); total = additional + (actual or planned)

**Evidence** [work_order.js L773–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L773-L795) `<module>`; [work_order.js L1036–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1036-L1057) `<module>`; [work_order.js L698–701](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L698-L701) `<module>`

---

<a id="e-mfg-wo-073"></a>

### E-MFG-WO-073 · Editing required items and optional controls

`state` · trigger `client` · applies to Work Order · confidence high

Rows of required items can be added, removed or have item and quantity edited only when the server says `allow_editing_items`. The reserve stock box shows only when stock reservation is enabled. The operations table is hidden when empty. A draft with alternative items allowed and at least one eligible row offers Alternate Item.

**Evidence** [work_order.js L156–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L156-L181) `<module>`; [work_order.js L252–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L252-L278) `<module>`

---

<a id="e-mfg-wo-074"></a>

### E-MFG-WO-074 · Status buttons

`state` · trigger `client` · applies to Work Order · confidence high

A submitted order not Closed or Completed offers Close (after a confirmation that it cannot be resumed) and Stop unless already Stopped, when it offers Re-open instead. Close calls `close_work_order`; Stop and Re-open call `stop_unstop` with Stopped or Resumed.

**Evidence** [work_order.js L810–839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L810-L839) `<module>`; [work_order.js L1396–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1396-L1413) `<module>`

---

<a id="e-mfg-wo-075"></a>

### E-MFG-WO-075 · Start, material request and pick list buttons

`state` · trigger `client` · applies to Work Order, Stock Entry, Material Request, Pick List · confidence high

Without semi-finished goods tracking, when transfer is neither skipped nor done against job cards: if some required item has less transferred than required times target over order quantity and the order is not Stopped, Start, Material Request and Create Pick List are offered. Otherwise, when a transfer extra percentage is set and target plus that percentage of `qty` exceeds the transferred quantity, Additional Material Transfer is offered for that allowance minus transferred and additional transferred, if positive. The additional transfer test compares the allowed quantity with the transferred quantity first, and this branch is not limited by status, so a Stopped order with nothing left to transfer can still show it. The resulting entry is flagged `is_additional_transfer_entry`.

**Formula**

allowed = target + percentage / 100 * qty; extra = allowed - (material_transferred_for_manufacturing + additional_transferred_qty)

**Evidence** [work_order.js L841–922](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L841-L922) `<module>`; [work_order.js L893–910](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L893-L910) `<module>`

---

<a id="e-mfg-wo-076"></a>

### E-MFG-WO-076 · Material consumption button

`state` · trigger `client` · applies to Work Order, Stock Entry · confidence high

For a not Stopped order without semi-finished goods tracking and with `material_consumption` enabled, once material is transferred or transfer is skipped, a Material Consumption button appears if some row's transferred (else required) quantity exceeds its consumed quantity. It creates a consumption entry for the transferred minus produced quantity when backflush is by transferred material and transfer is not skipped, else order quantity minus produced.

**Evidence** [work_order.js L924–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L924-L955) `<module>`; [work_order.js L1370–1394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1370-L1394) `<module>`

---

<a id="e-mfg-wo-077"></a>

### E-MFG-WO-077 · Finish button

`state` · trigger `client` · applies to Work Order, Stock Entry · confidence high

The Finish button is offered only on a submitted order that is not Closed, Completed or Stopped and does not track semi-finished goods. Without `skip_transfer` it needs material transferred above 0: it appears when transferred minus produced minus process loss, at quantity precision, is positive, highlighted once transferred reaches `qty`; otherwise it appears when the overproduction percentage is above 0 and produced is below `qty` plus that percentage of `qty`. With `skip_transfer` it appears while produced is below `qty`.

**Evidence** [work_order.js L957–1000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L957-L1000) `<module>`

---

<a id="e-mfg-wo-078"></a>

### E-MFG-WO-078 · Target and maximum quantities

`calculation` · trigger `client` · applies to Work Order · confidence high

The target quantity is `qty`, plus process loss when completion is based on Manufactured Qty only. The maximum transferable quantity is target minus produced when transfer is skipped; otherwise transferred minus produced for manufacture and target minus transferred for transfer. For disassembly it is produced minus disassembled. The transferable maximum for manufacture and transfer is rounded to quantity precision; the disassembly figure is not rounded.

**Evidence** [work_order.js L1079–1102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1079-L1102) `<module>`

---

<a id="e-mfg-wo-079"></a>

### E-MFG-WO-079 · Maximum requestable quantity

`calculation` · trigger `client` · applies to Work Order, Work Order Item · confidence high

Per item, required quantities are summed; covered is requested plus picked quantity (taken from the first row of the item) plus all transferred quantities. The largest uncovered share of required times the target ratio is converted to order quantity and rounded up at quantity precision. If nothing is left, a message says everything has been transferred, requested or picked.

**Formula**

factor = max over items of (required * target / qty - covered) / required; max = ceil(factor * qty)

**Evidence** [work_order.js L1113–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1113-L1135) `<module>`; [work_order.js L1326–1368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1326-L1368) `<module>`

---

<a id="e-mfg-wo-080"></a>

### E-MFG-WO-080 · Quantity prompt and its limits

`validation` · trigger `client` · applies to Work Order, Stock Entry · confidence high

The prompted maximum is the transferable maximum (less process loss, not below 0, for manufacture). Without a supplied quantity an allowance of `qty` times a percentage is added: the transfer extra percentage, else overproduction, for transfers; overproduction otherwise. The entry must be above 0, not above the allowed quantity, and above the pending operation process loss. For manufacture the recorded process loss is subtracted from the maximum even when the caller supplies it. The prompt defaults to the maximum, or to the allowed quantity when the maximum is zero.

**Refused when**

- The quantity is not above zero.
- It exceeds the allowed maximum.
- It does not exceed the pending process loss.

**Evidence** [work_order.js L1192–1213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1192-L1213) `<module>`; [work_order.js L1255–1282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1255-L1282) `<module>`

---

<a id="e-mfg-wo-081"></a>

### E-MFG-WO-081 · Pending operation process loss

`calculation` · trigger `client` · applies to Work Order · confidence high

With operations, the pending process loss is the server's `upstream_process_loss` minus the order's `process_loss_qty`, not below 0, at quantity precision. The prompt then shows it and the finished good quantity as entered minus that loss, not below 0.

**Evidence** [work_order.js L1104–1111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1104-L1111) `<module>`; [work_order.js L1215–1252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1215-L1252) `<module>`

---

<a id="e-mfg-wo-082"></a>

### E-MFG-WO-082 · Creating stock entries from the order

`integration` · trigger `client` · applies to Work Order, Stock Entry · confidence high

A given quantity, or a material transfer with nothing left in quantity terms, calls `make_stock_entry` directly with that quantity (0 if none); otherwise the user is prompted first. The resulting draft entry is opened.

**Evidence** [work_order.js L1290–1324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1290-L1324) `<module>`

---

<a id="e-mfg-wo-083"></a>

### E-MFG-WO-083 · Disassembly from the order

`validation` · trigger `client` · applies to Work Order, Stock Entry · confidence high

A submitted Closed or Completed order with produced above disassembled offers Disassemble. The prompt defaults to produced minus disassembled; choosing a source manufacture entry replaces this with that entry's available quantity. A quantity of 0 or less is refused; otherwise a Disassemble stock entry is requested. The source entry picker is limited to submitted Manufacture entries of this order.

**Refused when**

- The disassemble quantity is zero or less.

**Evidence** [work_order.js L224–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L224-L236) `<module>`; [work_order.js L475–496](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L475-L496) `<module>`; [work_order.js L1137–1180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1137-L1180) `<module>`; [work_order.js L1137–1155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1137-L1155) `<module>`

---

<a id="e-mfg-wo-084"></a>

### E-MFG-WO-084 · Returning unused components

`posting` · trigger `client` · applies to Work Order, Stock Entry · confidence high

A submitted Closed or Completed order offers Return Components when, summed per item, transferred minus consumed is positive at the transferred quantity precision. It opens the return entry built by `make_stock_return_entry`.

**Evidence** [work_order.js L299–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L299-L334) `<module>`

---

<a id="e-mfg-wo-085"></a>

### E-MFG-WO-085 · Creating job cards from the order

`integration` · trigger `client` · applies to Work Order, Job Card · confidence high

The button shows when the server allows it on a submitted order with operations that is neither Closed nor Completed. The dialog lists, preselected, each operation whose target minus completed and process loss is positive, with that as editable quantity; at least one must be selected before `make_job_card` is called.

**Refused when**

- No operation is selected.

**Evidence** [work_order.js L197–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L197-L208) `<module>`; [work_order.js L336–432](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L336-L432) `<module>`; [work_order.js L433–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L433-L459) `<module>`

---

<a id="e-mfg-wo-086"></a>

### E-MFG-WO-086 · Operation target quantity

`calculation` · trigger `client` · applies to Work Order, Work Order Operation · confidence high

An operation's quantity is its `output_qty` when semi-finished goods are tracked and it is non-zero, else the order quantity; a server value in `operation_target_qty` for the row overrides it.

**Evidence** [work_order.js L798–808](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L798-L808) `<module>`

---

<a id="e-mfg-wo-087"></a>

### E-MFG-WO-087 · Make BOM button

`integration` · trigger `client` · applies to Work Order, BOM · confidence high

A Completed order whose backflush basis is material transferred offers creating a BOM from the order through `make_bom`.

**Evidence** [work_order.js L212–221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L212-L221) `<module>`; [work_order.js L462–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L462-L473) `<module>`

---

<a id="e-mfg-wo-088"></a>

### E-MFG-WO-088 · Progress bars

`report` · trigger `client` · applies to Work Order · confidence high

Items progress shows produced minus disassembled over `qty` (a bar of exactly zero width is widened to 0.5 percent), then, unless transfer is skipped, transferred minus produced minus process loss as in progress (to return or returned once Closed), then process loss and disassembled quantities. Operation progress groups operations by status, each contributing completed plus process loss over its target, capped at 1. The in-progress bar does not subtract disassembled quantity, is narrowed by the 0.5 percent added to the first bar, and is shown as 99.5 percent wide when it would exceed 100. On a Closed order it reads returned when any required item has a returned quantity, else to return.

**Evidence** [work_order.js L498–570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L498-L570) `<module>`; [work_order.js L572–611](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L572-L611) `<module>`

---

<a id="e-mfg-wo-089"></a>

### E-MFG-WO-089 · Stock reservation buttons

`state` · trigger `client` · applies to Work Order, Stock Reservation Entry · confidence high

A submitted order with `reserve_stock` offers Reserve when not Closed or Completed, some item has unreserved quantity and transfer is skipped or incomplete; Unreserve when some row has reserved quantity; and Reserved Stock to view reservations. The unreserved quantity of a row is `required_qty` minus `subcontracted_qty` minus the larger of reserved plus consumed quantity and transferred quantity, at the precision of `required_qty`.

**Evidence** [work_order.js L280–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L280-L292) `<module>`; [work_order.js L1006–1033](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1006-L1033) `<module>`; [stock_reservation.js L189–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/stock_reservation.js#L189-L200) `<module>`

---

<a id="e-mfg-wo-090"></a>

### E-MFG-WO-090 · Linked document tabs

`report` · trigger `client` · applies to Work Order, Job Card, Material Request, Stock Entry · confidence high

Lists of job cards, material requests and stock entries of the order, newest first, are loaded per tab once the order is saved. Creating a material request from the list is offered only for a submitted order not Closed, Completed or Stopped, without semi-finished goods tracking, not skipping transfer or transferring against job cards, with some item under-transferred.

**Evidence** [work_order.js L1498–1508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1498-L1508) `<module>`; [work_order.js L1591–1602](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1591-L1602) `<module>`; [work_order.js L1649–1723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1649-L1723) `<module>`

---

<a id="e-mfg-wo-091"></a>

### E-MFG-WO-091 · Job card timer actions in the order's list

`integration` · trigger `client` · applies to Work Order, Job Card · confidence high

Each job card row offers the server's timer action (pause also offers Complete, which opens the card). Actions of one card do not run concurrently. Start uses the row's employees or prompts for them; start, pause and resume go through `update_job_card` with the current time, and the row is reloaded afterwards whether or not the call succeeded.

**Evidence** [work_order.js L1759–1775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1759-L1775) `<module>`; [work_order.js L1847–1876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1847-L1876) `<module>`; [work_order.js L1907–1954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1907-L1954) `<module>`

---

<a id="e-mfg-wo-092"></a>

### E-MFG-WO-092 · Elapsed time in the job card list

`calculation` · trigger `client` · applies to Job Card · confidence high

Displayed time is the server's `elapsed_seconds` plus, for each open log, the seconds since the row was fetched. It updates every second while a row has an open log and the list is visible.

**Formula**

total = elapsed_seconds + open_log_count * seconds since the fetch

**Evidence** [work_order.js L1825–1830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1825-L1830) `<module>`; [work_order.js L1884–1905](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1884-L1905) `<module>`

---

<a id="e-mfg-wo-093"></a>

### E-MFG-WO-093 · Persistent actions and search in the job card list

`report` · trigger `client` · applies to Job Card · confidence high

Cards in progress keep their action buttons visible; with none, only the first startable card does. A refreshed row that no longer matches the search over name, operation, workstation and status is removed.

**Evidence** [work_order.js L1742–1751](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1742-L1751) `<module>`; [work_order.js L1814–1823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1814-L1823) `<module>`; [work_order.js L1956–1972](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.js#L1956-L1972) `<module>`

---

<a id="e-mfg-wo-094"></a>

### E-MFG-WO-094 · Work order list and calendar views

`report` · trigger `client` · applies to Work Order · confidence high

The list hides Stopped orders by default and shows status Submitted as Not Started in orange, otherwise the status with its colour. The calendar and Gantt use planned start and end, progress as produced over `qty` times 100, and colour bars by status. The calendar colours Completed orders as success, In Process as warning and all others as danger. The Gantt view colours bars by status: Draft, Stopped and Not Started red, In Process and Stock Partially Reserved orange, Completed green, Stock Reserved blue and Cancelled gray; other statuses keep the default.

**Evidence** [work_order_list.js L1–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order_list.js#L1-L34) `<module>`; [work_order_calendar.js L4–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order_calendar.js#L4-L26) `<module>`; [work_order_calendar.js L50–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order_calendar.js#L50-L59) `<module>`; [work_order_calendar.js L18–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order_calendar.js#L18-L26) `<module>`; [work_order_calendar.js L50–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order_calendar.js#L50-L59) `<module>`

---

<a id="e-mfg-wo-095"></a>

### E-MFG-WO-095 · Job card form-load flags

`state` · trigger `onload` · applies to Job Card, Manufacturing Settings · confidence high

Opening a card sends the form: `job_card_excess_transfer` and `enforce_time_logs` from Manufacturing Settings, whether its work order is closed, whether a stock entry exists, the overproduction percentage (only when semi-finished goods are not tracked) and, for a draft only, `max_completable_qty`.

**Settings**

- Manufacturing Settings `job_card_excess_transfer` and `enforce_time_logs` (both off by default), and `overproduction_percentage_for_work_order`

**Evidence** [job_card.py L153–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L153-L164) `JobCard.onload`; [manufacturing_settings.json L185–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L185-L190) `<module>`; [manufacturing_settings.json L220–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L220-L225) `<module>`; [manufacturing_settings.json L95–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L95-L99) `<module>`

---

<a id="e-mfg-wo-096"></a>

### E-MFG-WO-096 · Stock entry existence check

`data-model` · trigger `onload` · applies to Job Card, Stock Entry · confidence high

A card counts as having a stock entry when any Stock Entry names it in `job_card` and is not cancelled, so drafts count too.

**Evidence** [job_card.py L169–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L169-L170) `JobCard.has_stock_entry`

---

<a id="e-mfg-wo-097"></a>

### E-MFG-WO-097 · Discarded card becomes Cancelled

`state` · trigger `on_discard` · applies to Job Card · confidence high

Discarding a draft card writes status Cancelled directly to the stored record.

**Edge cases**

- The framework's discard also sets the document status of the record to cancelled and needs write permission, so a discarded card drops out of the quantity, sibling and overlap queries that ignore cancelled cards.

**Evidence** [job_card.py L166–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L166-L167) `JobCard.on_discard`; [document.py L1696–1713](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1696-L1713) `Document.discard`

---

<a id="e-mfg-wo-098"></a>

### E-MFG-WO-098 · Warehouse and unit defaults before validation

`defaulting` · trigger `before_validate` · applies to Job Card, Company, Item · confidence high

Before validation an empty WIP warehouse takes the company's `default_wip_warehouse`, and the card's stock unit is set, overwriting any value, from the produced item when there is one.

**Evidence** [job_card.py L172–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L172-L174) `JobCard.before_validate`; [job_card.py L1813–1815](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1813-L1815) `JobCard.set_wip_warehouse`; [job_card.py L1817–1819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L1817-L1819) `JobCard.set_stock_uom`

---

<a id="e-mfg-wo-099"></a>

### E-MFG-WO-099 · Produced item of a card

`data-model` · trigger `validate` · applies to Job Card · confidence high

The item a card makes is its `finished_good` (the semi-finished good of the operation), otherwise the work order's `production_item`. It governs the stock unit and the quality inspection.

**Evidence** [job_card.py L320–323](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L320-L323) `JobCard.produced_item`

---

<a id="e-mfg-wo-100"></a>

### E-MFG-WO-100 · Order of card validation

`validation` · trigger `validate` · applies to Job Card · confidence high

Every save runs, in order: time logs, status, operation row id and index, component rows, hour rate, sequence check, sub operations, secondary item links, sub operation status, total completed from sub operations, hold state, pending quantity, work order closed check and employee list. The sequence check runs only for submission, when time logs exist or when process loss is non-zero. Submission adds the previous-operation input check and then the semi-finished goods check.

**Steps**

1. validate_time_logs then set_status and set_operation_id
2. reset_required_items and set_hour_rate
3. validate_sequence_id when due
4. sub operations and secondary item links
5. validate_on_hold, validate_pending_qty, validate_work_order, set_employees
6. on submit validate_input_from_previous_operations and validate_semi_finished_goods

**Evidence** [job_card.py L176–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L176-L199) `JobCard.validate`

---

<a id="e-mfg-wo-101"></a>

### E-MFG-WO-101 · Pending quantity limit

`validation` · trigger `validate` · applies to Job Card · confidence high

A positive `pending_qty` may not exceed `for_quantity` minus `total_completed_qty`, all compared at the precision of the total completed field. Process loss is not subtracted in this check.

**Refused when**

- Pending quantity exceeds what is left after the completed quantity.

**Edge cases**

- A zero or negative pending quantity is not checked by this rule.

**Formula**

remaining = for_quantity - total_completed_qty; require pending_qty &lt;= remaining when pending_qty &gt; 0

**Evidence** [job_card.py L201–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L201-L209) `JobCard.validate_pending_qty`

---

<a id="e-mfg-wo-102"></a>

### E-MFG-WO-102 · Hour rate of a normal card

`defaulting` · trigger `validate` · applies to Job Card, Work Order Operation, Workstation · confidence high

A non-corrective card with both a workstation and an operation row takes the work order operation's `hour_rate` when that row uses the same workstation and its rate is non-zero; otherwise the workstation's own rate. It is recomputed on every save, replacing manual values. Without workstation or operation row the rate is left alone.

**Evidence** [job_card.py L211–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L211-L225) `JobCard.set_hour_rate`

---

<a id="e-mfg-wo-103"></a>

### E-MFG-WO-103 · Hour rate of a corrective card

`defaulting` · trigger `validate` · applies to Job Card, Workstation · confidence high

A corrective card keeps its rate, including a manual one, until the workstation differs from the previously saved one. For a first save the previous workstation is that of the amended card, else of the card being corrected. On a change the new workstation's rate is taken.

**Evidence** [job_card.py L211–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L211-L214) `JobCard.set_hour_rate`; [job_card.py L227–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L227-L236) `JobCard.set_corrective_hour_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-mfg-wo-104"></a>

### E-MFG-WO-104 · Semi-finished goods card at submit

`validation` · trigger `submit` · applies to Job Card · confidence high

For a tracked, not subcontracted card: if it has components, does not skip material transfer and `transferred_qty` is zero, submission is refused. It is also refused when completed, process loss and pending quantities are all zero.

**Refused when**

- Raw materials have not been moved.
- No quantity has been completed, lost or left pending.

**Evidence** [job_card.py L238–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L238-L253) `JobCard.validate_semi_finished_goods`

---

<a id="e-mfg-wo-105"></a>

### E-MFG-WO-105 · Raw materials not moved message

`validation` · trigger `submit` · applies to Job Card, Stock Entry · confidence high

The refusal names the WIP warehouse and the card and lists every component whose transferred quantity is below required, with both quantities in the component's stock unit. It is raised by the semi-finished check at submit, and by the material transfer check that runs on submit, on starting a timer and on completing a job from the card.

**Refused when**

- Materials must be moved to WIP first.

**Evidence** [job_card.py L255–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L255-L272) `JobCard.throw_materials_not_moved`; [job_card.py L274–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L274-L275) `JobCard.get_rows_to_move`; [job_card.py L2247–2251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2247-L2251) `JobCard`; [job_card.py L2285–2291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2285-L2291) `JobCard`

---

<a id="e-mfg-wo-106"></a>

### E-MFG-WO-106 · Material shortage preview for a job card

`report` · trigger `api:JobCard.get_material_shortages; called-by:get_shortages_to_request; client (the Move Materials button)` · applies to Job Card, Bin · confidence high

The system lists the raw material rows of a Job Card that cannot be moved from their source warehouse with the stock on hand. It considers only rows whose transferred quantity is below the required quantity and that have a source warehouse (`source_warehouse`). It reads the actual quantity (`actual_qty`) of the stock balance records (Bin) whose item is one of those rows' items and whose warehouse is one of those rows' warehouses, then walks the rows in order. Each row sees the remaining quantity of its item and warehouse floored at zero and then consumes its own quantity to move, so later rows of the same item and warehouse compete for what is left. A row is reported when the available quantity is below the quantity to move. The method only reads: it writes nothing and returns the list.

**Conditions**

- The row has transferred quantity below required quantity.
- The row has a source warehouse.

**Steps**

1. Select the rows still to move that have a source warehouse.
2. Read the stock balances for those items and warehouses.
3. For each row in order, take available as the remaining balance floored at zero, then reduce the balance by the quantity to move.
4. Report the row when available is below the quantity to move.

**Edge cases**

- Rows without a source warehouse are never reported, even when they still need material.
- A missing stock balance record counts as zero stock; a negative balance is shown as zero.
- No rounding or precision is applied to any of the quantities.
- With no candidate rows no stock is read and the list is empty.
- Each reported entry carries the row name, item, warehouse, quantity to move, available quantity, shortage quantity and unit (the stock unit, else the row unit).
- Because nothing is rounded, a very small floating point remainder can be listed as a shortage.

**Porting notes**

- Decide the precision of the shortage comparison explicitly.

**Formula**

qty_to_move = required_qty - transferred_qty; available = max(remaining balance, 0); shortage_qty = qty_to_move - available

**Evidence** [job_card.py L274–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L274-L275) `JobCard.get_rows_to_move`; [job_card.py L277–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L277-L302) `JobCard.get_material_shortages`; [job_card.py L2515–2528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L2515-L2528) `get_actual_qty_map`; [job_card.js L350–359](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.js#L350-L359) `<module>`

**Tests cited** `TestJobCard.test_material_shortages_list_only_short_raw_materials`

---

<a id="e-mfg-wo-107"></a>

### E-MFG-WO-107 · Card quantity limit re-checked on every update

`validation` · trigger `on_update` · applies to Job Card, Work Order · confidence high

After each save of a non-corrective card with work order and operation row, the sum of `for_quantity` minus `pending_qty` over all non-cancelled, non-corrective cards of that row must not exceed the operation quantity increased by `overproduction_percentage_for_work_order`, compared at `for_quantity` precision.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order` (read as zero when blank): raises the allowed total

**Refused when**

- Card quantities exceed the work order quantity for the operation.

**Edge cases**

- Discarded cards are excluded because they are cancelled documents.
- Each card counts its quantity less the quantity it left pending.

**Formula**

allowed = operation_qty * (1 + percentage / 100)

**Evidence** [job_card.py L304–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L304-L305) `JobCard.on_update`; [job_card.py L352–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L352-L387) `JobCard.validate_job_card_qty`; [manufacturing_settings.json L95–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/manufacturing_settings/manufacturing_settings.json#L95-L99) `<module>`

---

<a id="e-mfg-wo-108"></a>

### E-MFG-WO-108 · Releasing the hold

`state` · trigger `validate` · applies to Job Card · confidence high

The paused flag stays only while the card has time logs and quantity left to make. Otherwise it is cleared and status and sub operation states are recomputed. Quantity is left when completed plus process loss is below `for_quantity` at precision.

**Evidence** [job_card.py L307–313](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L307-L313) `JobCard.validate_on_hold`; [job_card.py L315–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L315-L318) `JobCard.has_qty_left_to_make`

---

<a id="e-mfg-wo-109"></a>

### E-MFG-WO-109 · Manufactured quantity of a card

`calculation` · trigger `called-by:stock entry and subcontracting receipt` · applies to Job Card, Stock Entry, Subcontracting Receipt · confidence high

`manufactured_qty` is recomputed from submitted documents and stored: for normal cards the summed `transfer_qty` of finished item rows in Manufacture entries naming the card; for subcontracted cards the summed `qty` of submitted subcontracting receipt rows. Missing sums count as 0. Then semi-finished good totals are updated and status is stored. It runs when a Manufacture entry or a receipt with job card rows is submitted or cancelled.

**Evidence** [job_card.py L325–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L325-L350) `JobCard.set_manufactured_qty`; [stock_entry.py L3858–3866](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.py#L3858-L3866) `StockEntry.update_work_order`; [subcontracting_receipt.py L377–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.py#L377-L381) `SubcontractingReceipt.update_job_card`

---

<a id="e-mfg-wo-110"></a>

### E-MFG-WO-110 · Overproduction percentage and allowance

`calculation` · trigger `called-by:card checks` · applies to Job Card, Manufacturing Settings · confidence high

The card-level tolerance is `overproduction_percentage_for_work_order` (0 when unset); an allowed quantity is the quantity plus that percentage of it.

**Settings**

- Manufacturing Settings `overproduction_percentage_for_work_order`

**Formula**

allowed = qty + qty * percentage / 100

**Evidence** [job_card.py L389–393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L389-L393) `JobCard.overproduction_percentage`; [job_card.py L395–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L395-L396) `JobCard.get_qty_with_overproduction`

---

<a id="e-mfg-wo-111"></a>

### E-MFG-WO-111 · When over-completion is accepted

`validation` · trigger `called-by:submit and completion checks` · applies to Job Card · confidence high

An accounted quantity above `for_quantity` is accepted only when semi-finished goods are not tracked, there is no pending and no process loss quantity, and it is at most the quantity plus the overproduction allowance, all at total completed precision.

**Formula**

for_quantity &lt; accounted_qty &lt;= for_quantity * (1 + percentage / 100)

**Evidence** [job_card.py L398–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L398-L408) `JobCard.is_within_overproduction`; [job_card.py L395–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L395-L396) `JobCard.get_qty_with_overproduction`

---

<a id="e-mfg-wo-112"></a>

### E-MFG-WO-112 · Sub operations copied from the operation

`defaulting` · trigger `validate` · applies to Job Card, Operation · confidence high

A card with an operation and no sub operation rows copies the Operation's Sub Operation list in row order, each with status Pending.

**Evidence** [job_card.py L410–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L410-L421) `JobCard.set_sub_operations`

---

<a id="e-mfg-wo-113"></a>

### E-MFG-WO-113 · Work order quantity for the card's operation

`calculation` · trigger `called-by:card calculations` · applies to Job Card, Work Order · confidence high

The operation quantity is the work order's `qty`, except that when the order tracks semi-finished goods and the card's operation row has a non-zero `output_qty`, that output quantity is used. A missing work order yields 0.

**Evidence** [job_card.py L423–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L423-L434) `JobCard.get_work_order_qty_details`; [work_order.py L4097–4101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4097-L4101) `get_operation_qty`

---

<a id="e-mfg-wo-114"></a>

### E-MFG-WO-114 · Converting other operations to this operation's quantity

`calculation` · trigger `called-by:sequence checks` · applies to Job Card, Work Order Operation · confidence high

Quantities of other operations are rescaled into this operation's units in the ratio of operation quantities, rounded at total completed precision; rows whose operation quantity is zero or equal are left unchanged.

**Formula**

converted = value * this operation_qty / that operation_qty

**Evidence** [job_card.py L436–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L436-L445) `JobCard.convert_to_current_operation_qty`

---

<a id="e-mfg-wo-115"></a>

### E-MFG-WO-115 · Secondary items from the BOM

`defaulting` · trigger `called-by:job card creation from work order` · applies to Job Card, BOM, Work Order · confidence high

When a work order that tracks semi-finished goods creates a card, secondary rows come from `semi_fg_bom` or else `bom_no` without exploding sub assemblies. Without a semi-finished BOM the quantity is scaled from operation units to work order units. Each row's `stock_qty` is the BOM quantity minus its process loss quantity, rounded to field precision, and keeps a link to its BOM row. With neither BOM nothing is added.

**Formula**

qty = for_quantity * work order qty / operation_qty

**Evidence** [job_card.py L447–479](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L447-L479) `JobCard.set_secondary_items`; [work_order.py L4245–4246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/work_order/work_order.py#L4245-L4246) `<module>`

---

<a id="e-mfg-wo-116"></a>

### E-MFG-WO-116 · Linking hand-made secondary rows to the BOM

`defaulting` · trigger `validate` · applies to Job Card, BOM Secondary Item · confidence high

When the card has a BOM, any secondary row with no BOM row link, or whose item or type no longer matches the linked row, is re-linked to the BOM row with the same item and `secondary_item_type`, or unlinked when none matches. If no row has a link at all, all rows are processed.

**Edge cases**

- When the BOM lists the same item and type on more than one secondary row, the row read last wins.

**Evidence** [job_card.py L481–500](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L481-L500) `JobCard.link_secondary_items_to_bom`; [job_card.py L502–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L502-L520) `JobCard.get_secondary_items_without_bom_row`

---

<a id="e-mfg-wo-117"></a>

### E-MFG-WO-117 · Time totals of a card

`calculation` · trigger `validate` · applies to Job Card · confidence high

Every validation resets minutes and completed quantity to 0; with time logs, `total_time_in_mins` is the covered time of the logs (overlaps counted once) and `total_completed_qty` is the sum of log quantities when the card has no sub operations, both rounded to field precision. When called after time changes on a submitted card both totals are written directly.

**Evidence** [job_card.py L522–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L522-L538) `JobCard.validate_time_logs`; [job_card.py L618–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L618-L624) `JobCard.save_time_log_totals`; [job_card.py L549–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L549-L550) `JobCard.validate_time_log_row`

---

<a id="e-mfg-wo-118"></a>

### E-MFG-WO-118 · Time log row checks

`validation` · trigger `validate` · applies to Job Card, Job Card Time Log · confidence high

Per row: From Time later than To Time is refused, then overlap checks run, then minutes are set from the two times when both exist.

**Refused when**

- From time is later than to time.

**Formula**

time_in_mins = hours between from_time and to_time * 60

**Evidence** [job_card.py L540–550](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L540-L550) `JobCard.validate_time_log_row`

---

<a id="e-mfg-wo-119"></a>

### E-MFG-WO-119 · Workstation overlap for a time log

`validation` · trigger `validate` · applies to Job Card, Workstation · confidence high

After the employee check, a log with a From Time is compared with other cards' logs, running ones included, and, when the log has an employee, with scheduled slots of that employee's other draft cards on this workstation. An overlap that exceeds capacity is refused.

**Refused when**

- The time slot overlaps another job card.

**Edge cases**

- The overlap search can fill in an empty workstation on a card that has only a workstation type.

**Evidence** [job_card.py L552–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L552-L568) `JobCard.validate_overlap_in_time_log`

---

<a id="e-mfg-wo-120"></a>

### E-MFG-WO-120 · Employee double booking

`validation` · trigger `validate` · applies to Job Card, Employee · confidence high

A log with employee, From and To Time may not intersect another log of the same employee, first within this card, then on any other card that is not cancelled. The other card's number and times are shown only if the user may read it. Touching end points are not an overlap.

**Refused when**

- The employee is already working on a card at that time.

**Formula**

clash when other.from_time &lt; to_time and other.to_time &gt; from_time

**Evidence** [job_card.py L570–586](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L570-L586) `JobCard.validate_employee_time_overlap`; [job_card.py L588–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L588-L596) `JobCard.get_employee_clash_in_card`; [job_card.py L598–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/job_card/job_card.py#L598-L616) `JobCard.get_employee_clash_in_other_cards`

---
